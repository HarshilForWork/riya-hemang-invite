"""Local server for this site: Python's http.server plus the rewrites in vercel.json.

    python tools/serve.py [port] [--sheet <link or .xlsx path>]      (default 5182; works from any folder)

Like on Vercel, /riya and /riyaguests serve index.html (Riya's links: /riya has her family as the contacts,
/riyaguests has no RSVP and no contacts), /travel serves travel.html (the family's guest travel
dashboard; Vercel does this through "cleanUrls"), and a trailing slash redirects (/riya/ to /riya)
(vercel.json has "trailingSlash": false). /api/travel runs api/travel.py (the travel page's live sheet data, a
Vercel function there); --sheet points it at a sheet link or a local .xlsx for testing. Everything else is plain
http.server.
"""
import functools
import http.server
import importlib.util
import os
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REWRITES = {"/riya": "/index.html", "/riyaguests": "/index.html",  # keep in step with "rewrites" in vercel.json
            "/travel": "/travel.html"}                              # Vercel's "cleanUrls" does this one


class Handler(http.server.SimpleHTTPRequestHandler):
    def _route(self):
        """Apply the redirect/rewrite. Returns True when a redirect was sent."""
        url = urllib.parse.urlsplit(self.path)
        query = "?" + url.query if url.query else ""
        if url.path != "/" and url.path.endswith("/") and url.path.rstrip("/") in REWRITES:
            self.send_response(308)
            self.send_header("Location", url.path.rstrip("/") + query)
            self.end_headers()
            return True
        if url.path in REWRITES:
            self.path = REWRITES[url.path] + query
        return False

    def do_GET(self):
        if urllib.parse.urlsplit(self.path).path == "/api/travel":
            return self._api()
        if not self._route():
            super().do_GET()

    def _api(self):
        """Run api/travel.py fresh on each request, as Vercel would (minus its one-minute cache)."""
        spec = importlib.util.spec_from_file_location("travel_api", os.path.join(ROOT, "api", "travel.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        code, body, cache = mod.respond()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_HEAD(self):
        if not self._route():
            super().do_HEAD()


class Server(http.server.ThreadingHTTPServer):
    # On Windows, SO_REUSEADDR lets a second server bind a port that's already in use, and the two then
    # share requests at random. Fail with "address in use" instead.
    allow_reuse_address = sys.platform != "win32"


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--sheet" in args:
        i = args.index("--sheet")
        sheet = args[i + 1]
        os.environ["TRAVEL_SHEET_URL"] = sheet if "://" in sheet else "file:///" + os.path.abspath(sheet).replace(os.sep, "/")
        del args[i:i + 2]
    port = int(args[0]) if args else 5182
    server = Server(("", port), functools.partial(Handler, directory=ROOT))
    print(f"Serving {ROOT} on http://localhost:{port}/  (Riya's links: http://localhost:{port}/riya and /riyaguests)")
    server.serve_forever()
