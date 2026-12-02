"""Live data for /travel: reads the RSVP tracker sheet and returns its rows as JSON.

    GET /api/travel  ->  {"file", "fetched", "sheets": [{"name", "rows"}]}

Rows are what SheetJS sheet_to_json(ws, {header: 1, raw: true}) gives (from column A / row 1, dates as
Excel serial numbers), so travel.html reads them with the same parser as the copy built into it. The
page asks for this on open and keeps its built-in copy when this fails.

The sheet is SHEET_URL below, or the TRAVEL_SHEET_URL environment variable when set. A Google Sheets link
shared as "Anyone with the link: Viewer" works as it is (it is turned into its .xlsx export link); so do a
"Publish to web" link, a Google Drive .xlsx link, a OneDrive "anyone" link, or any link that downloads an
.xlsx. Vercel's CDN keeps each answer for a minute (s-maxage), so a change in the sheet shows on the page
within about a minute. Like guest-travel/extract_raw.py, this drops the ticket list's Sex and Age columns.
Standard library only (Vercel's Python runtime; tools/serve.py runs it locally too).
"""
import datetime
import io
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from http.server import BaseHTTPRequestHandler

SHEET_URL = "https://docs.google.com/spreadsheets/d/13f1M_cD-HUxKfj72H7XPg_vhNJC1inIpkSd89wQRnm8/edit?usp=sharing"  # the tracker (Google Sheets, personal account)

M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def export_url(url):
    """Turn a share link into one that downloads the whole workbook as .xlsx."""
    m = re.match(r"https://docs\.google\.com/spreadsheets/d/e/([\w-]+)", url)  # File > Share > Publish to web
    if m:
        return f"https://docs.google.com/spreadsheets/d/e/{m.group(1)}/pub?output=xlsx"
    m = re.match(r"https://docs\.google\.com/spreadsheets/d/([\w-]+)", url)
    if m:
        return f"https://docs.google.com/spreadsheets/d/{m.group(1)}/export?format=xlsx"
    m = re.match(r"https://drive\.google\.com/(?:file/d/|open\?id=)([\w-]+)", url)  # an .xlsx kept in Drive
    if m:
        return f"https://drive.google.com/uc?export=download&id={m.group(1)}"
    if re.match(r"https://(1drv\.ms|onedrive\.live\.com|[\w-]+\.sharepoint\.com)/", url) and "download=1" not in url:
        return url + ("&" if "?" in url else "?") + "download=1"
    return url


def colnum(ref):
    n = 0
    for ch in re.match(r"[A-Z]+", ref).group(0):
        n = n * 26 + ord(ch) - 64
    return n - 1


def read_xlsx(data):
    z = zipfile.ZipFile(io.BytesIO(data))
    names = set(z.namelist())
    shared = []
    if "xl/sharedStrings.xml" in names:
        shared = ["".join(t.text or "" for t in si.iter(M + "t"))
                  for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(M + "si")]
    rels = {r.get("Id"): r.get("Target") for r in ET.fromstring(z.read("xl/_rels/workbook.xml.rels"))}
    sheets = []
    for sh in ET.fromstring(z.read("xl/workbook.xml")).iter(M + "sheet"):
        target = rels[sh.get(REL + "id")].lstrip("/")
        target = target if target.startswith("xl/") else "xl/" + target
        rows, rnum = {}, 0
        for row in ET.fromstring(z.read(target)).iter(M + "row"):
            rnum = int(row.get("r") or rnum + 1)
            col = -1
            for c in row.iter(M + "c"):
                col = colnum(c.get("r")) if c.get("r") else col + 1
                t, v = c.get("t"), c.find(M + "v")
                if t == "inlineStr":
                    val = "".join(x.text or "" for x in c.iter(M + "t"))
                elif v is None or v.text is None or t == "e":
                    continue
                elif t == "s":
                    val = shared[int(v.text)]
                elif t in ("str", "d"):
                    val = v.text
                elif t == "b":
                    val = v.text.strip() not in ("0", "false")
                else:
                    f = float(v.text)
                    val = int(f) if f.is_integer() else f
                rows.setdefault(rnum, {})[col] = val
        out = []
        for r in range(1, max(rows, default=0) + 1):
            cells = rows.get(r, {})
            out.append([cells.get(i) for i in range(max(cells) + 1)] if cells else [])
        drop = set()  # Sex / Age columns, wherever a ticket header row has them
        for row in out:
            if any(isinstance(x, str) and x.strip().lower() == "passenger name" for x in row):
                drop |= {i for i, x in enumerate(row) if isinstance(x, str) and x.strip().lower() in ("sex", "age")}
        for row in out:
            for i in drop:
                if i < len(row):
                    row[i] = None
        sheets.append({"name": sh.get("name"), "rows": out})
    return sheets


def payload():
    url = os.environ.get("TRAVEL_SHEET_URL") or SHEET_URL
    if not url:
        raise LookupError("No sheet is linked yet.")
    req = urllib.request.Request(export_url(url), headers={"User-Agent": "Mozilla/5.0 (wedding travel page)"})
    with urllib.request.urlopen(req, timeout=9) as r:
        data = r.read(10_000_000)
    if data[:2] != b"PK":
        raise ValueError("The sheet link didn't give an Excel file. Is the sheet shared as \"Anyone with the link\"?")
    return {"file": "RSVP sheet",
            "fetched": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
            "sheets": read_xlsx(data)}


def respond():
    """(status, body bytes, Cache-Control). Errors never echo the sheet's link."""
    try:
        body = json.dumps(payload(), ensure_ascii=False, separators=(",", ":"))
        return 200, body.encode("utf-8"), "public, max-age=0, s-maxage=60, stale-while-revalidate=300"
    except (LookupError, ValueError) as e:
        msg = str(e)
    except Exception as e:  # network, a bad workbook: the page keeps its built-in copy
        print("api/travel:", repr(e), file=sys.stderr)
        msg = "Couldn't read the sheet just now."
    return 502, json.dumps({"error": msg}).encode("utf-8"), "no-store"


class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        code, body, cache = respond()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", cache)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
