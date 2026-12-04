# Riya & Hemang — short invite (lite-site)

> **22 Nov 2026: no FAQ and no hashtag on any of the three sites** (Hemang: "I don't need Q&A… there's no hashtag").
> Removed everywhere: the FAQ section and its nav link, the #RiyaSangHemang card and pop-up, the footer tag, and the hashtag in
> the page description. On the full site and the short invite the "Reach out to …" contact link moved under the RSVP button
> (Riya's family on `/riya`, none on `/riyaguests`); the Sangeet site's contacts stay in its Sangeet pop-up. The story photos'
> handwritten "firsts" tags (#FirstHotChocolate…) are a different thing and stay. Older notes below that mention the FAQ or
> the hashtag describe what was there before.

A lighter copy of the main wedding site (`../site/`, live at hemang-riya.vercel.app) for guests who
don't need the whole story. Same look, code, languages (EN / ગુજ / Mix) and RSVP (Google Form);
much less to read. Read `../site/CONTEXT.md` and `docs/` for how the code works: they still apply.
`docs/` here is a snapshot of the main site's docs from 18 Nov 2026. For anything that changes later, the main repo's
docs (`HarshilForWork/Hemang-riya`) are the up-to-date version; this file lists what's specific to the short invite.

## Who gets which link (three sites, six links)

The couple sends each group of guests **one** link. There are **three separate copies** of the code; each is its own git repo with its own `CONTEXT.md`. This one is the short invite (rows 2, 3 and 4).

| Guests | Link to send | What they see | RSVP | Repo · folder |
|---|---|---|---|---|
| **Close guests**, invited to both events | https://hemang-riya.vercel.app | The whole story (5 chapters, 30 photos), Sangeet + Wedding, Travel & Stay | The couple's main Google Form (asks about the wedding) | `HarshilForWork/Hemang-riya` (public) · `site/` |
| **Most guests**, invited to both events | https://riya-hemang-invite.vercel.app | The same look and both events (Travel & Stay too), much less to read: one-chapter story | The same main Google Form | `HarshilForWork/riya-hemang-invite` (private) · `lite-site/` |
| **Riya's guests**, invited to both events | **https://riya-hemang-invite.vercel.app/riya** | The same short invite, but the contacts (the "Reach out to…" link under the RSVP button) are Riya's family: Dharmesh Raval (her dad) and Kunj Raval (her brother) | The same main Google Form (its description and thank-you still name Hemang and Harsh) | Same repo and page; the path switches the contacts |
| **Riya's guests** who get the invite with no RSVP | **https://riya-hemang-invite.vercel.app/riyaguests** | The same short invite as `/riya` (both events, Travel & Stay, the Ravals first in the countdown line), but **no contacts at all**: no "Reach out to…" link, no names or numbers | **None**: no RSVP button, section, card or FAQ | Same repo and page; the path switches RSVP and the contacts off |
| **Sangeet-only guests** (Hemang's friends) | https://heya-sangeet.vercel.app | Only the Sangeet (Fri 22 Jan 2027, Nerul, Navi Mumbai). **Never the wedding** | Its own Sangeet-only Google Form, in English: name, coming?, how many (made 19 Nov 2026 from the script in that repo's `tools/forms/`; remade without the hashtag 22 Nov 2026) | `HarshilForWork/Hemang-riya-sangeet` (public) · `sangeet-site/` |
| **Riya's friends** who won't come but should still get the invite | **https://heya-sangeet.vercel.app/riya** | The same Sangeet page, with Riya's family as the contacts (Dharmesh and Kunj Raval) | **None**: no RSVP button, section, card or FAQ | Same repo and page; the path switches RSVP off and the contacts |

- **Contacts** (19 Nov 2026): the `/` links give Hemang (+91 97693 33516) and Harsh (+91 83698 94213). Both `/riya` links (rows 3 and 6) give Riya's family instead, Dharmesh Raval (her dad, +91 99988 70158) and Kunj Raval (her brother, +91 70169 06401), so her guests reach her family and Hemang's guests reach his. Out of respect her dad is always written **Mr. Dharmesh Kumar Raval** (શ્રી ધર્મેશકુમાર રાવલ) on the sites, and the FAQ link reads "Reach out to Mr. Dharmesh Kumar Raval and Kunj" (Hemang, 19 Nov 2026). `/riyaguests` (row 4) names no one: no contacts, no RSVP.
- **Never send a Sangeet-only guest (rows 5–6) any of the first four links**: they show the wedding. Never put wedding details on the Sangeet site.
- The copies don't share code. A fix or content change (RSVP link, contacts, photos, wording, bug fixes) reaches only the site you change. Ask which sites it applies to, then update, test and push each one.
- Folders: on Hemang's Mac the repos sit side by side as `site/`, `lite-site/`, `sangeet-site/` (the docs use these names); on the Windows laptop they are `Hemang-riya/`, `riya-hemang-invite/`, `Hemang-riya-sangeet/`.

### Working on another laptop

1. Clone all three side by side, with the Mac folder names: `git clone https://github.com/HarshilForWork/Hemang-riya.git site`, `git clone https://github.com/HarshilForWork/riya-hemang-invite.git lite-site`, `git clone https://github.com/HarshilForWork/Hemang-riya-sangeet.git sangeet-site` (or use the SSH alias `github-personal` where it's set up). This repo is private, so sign in to GitHub as HarshilForWork.
2. In each repo, set the commit identity locally (never the global work identity): `git config user.name HarshilForwork` and `git config user.email "$(git log -1 --format=%ae)"` (the same email as the earlier commits).
3. Run `git pull` before starting: the sites have been edited from more than one laptop (19 Nov 2026).
4. The main RSVP form's Apps Script (`rsvp-form/CreateRsvpForms.gs`) is **not in any repo**; it sits next to the sites on the Windows laptop. The form itself lives in Hemang's Google account, so it keeps working either way.
5. The test harness (`tools/test/cdp-test.mjs`) finds Chrome on macOS, Windows and Linux; set `CHROME=/path/to/chrome` if it's somewhere else.

## What's different from the main site (as of 18 Nov 2026)

- Story: one short chapter with no heading of its own (the section title "our love story" is enough; Hemang, 23 Nov 2026), 5 photos (1, 22 "Fall colours, up north", 17 "Off-roading, birthday edition", 7 "Niagara Falls", 32 with #SheSaidYes; 22, 17, 7 replaced 16 "Adventures, together" on 23 Nov 2026),
  instead of 5 chapters and 30 photos. Its line (23 Nov 2026, Hemang chose option C; no hot chocolate, "not a milestone"): "A concert in Toronto brought us together. One year and many adventures later, he asked, and she said yes." (ટોરોન્ટોના એક કોન્સર્ટે અમને મેળવ્યા. એક વર્ષ અને ઘણાં સાહસો પછી, તેણે પૂછ્યું અને તેણે હા પાડી.)
- No big "Two very different people…" text block (the `#vision` section is removed).
- Detail cards: all six, same as the main site (Sangeet, Wedding, Travel & Stay, RSVP, #RiyaSangHemang,
  More to come). Hemang first had them trimmed to two, then asked for all of them back.
- No closing quote section ("from a concert in Toronto to a mandap in Nadiad"): the `#footer` section
  is removed; the page ends with the FAQ's "We cannot wait to celebrate with you."
- FAQ: 3 questions (RSVP, travel from Mumbai, hashtag). The dietary-needs question was removed.
- Couple photos not used here were removed from `assets/rh/` (hero 37, 68, 54, 52, 5; story 1, 22, 17, 7, 32);
  `PHOTOS` regenerated.
- `tools/test/test-audit.js` checks whichever detail cards exist.
- Page length on a phone: about 12 screens (main site: about 29).

## Riya's link (`/riya`), 19 Nov 2026

**https://riya-hemang-invite.vercel.app/riya** is the same page for the guests Riya invites. Hemang: "she'll be sending the
link to her guests, so we don't want their guests to reach out to us, and vice versa." The differences are the contacts and the order of the two families in the countdown line:

| | `/` | `/riya` |
|---|---|---|
| Countdown line (`UI.*.eventLead`, from `FAMILIES`) | so please join the Bhanushalis & the Ravals... (તો ભાનુશાલી અને રાવલ પરિવાર સાથે જરૂર પધારજો...) | so please join the Ravals & the Bhanushalis... (તો રાવલ અને ભાનુશાલી પરિવાર સાથે જરૂર પધારજો...) |
| FAQ link under "Can't find the answer here?" | Reach out to Hemang or Harsh → calls Hemang | Reach out to Mr. Dharmesh Kumar Raval and Kunj (શ્રી ધર્મેશકુમાર રાવલ અને કુંજનો સંપર્ક કરો) → calls him |
| "How do I RSVP?" answer, last line | Hemang (+91 97693 33516) or Harsh (+91 83698 94213) | Mr. Dharmesh Kumar Raval (+91 99988 70158) or Kunj Raval (+91 70169 06401) |
| `CONTACTS` (also the on-site form's "Prefer to call?", unused while `RSVP_FORM_URL` is set) | Hemang, Harsh | Mr. Dharmesh Kumar Raval (Riya's dad), Kunj Raval (Riya's brother) |

Everything else is the same, RSVP included: every RSVP button opens the same main Google Form. That form's own
description and thank-you message still name Hemang and Harsh (they come from `rsvp-form/CreateRsvpForms.gs`, outside the repos).
`RSVP_WHATSAPP` (where the unused on-site form would send answers) is still Hemang on both links.

How it works: `vercel.json` rewrites `/riya` to `/` (not `/index.html`: with `cleanUrls` that redirects and the rewrite 404s),
`trailingSlash: false` sends `/riya/` to `/riya`. In `app.js`, `RIYA` (top of CONTENT) picks the `CONTACTS` list and
`UI.*.faqLink`; the FAQ's RSVP answer is built from `CONTACTS` (`CALL_US`), and the FAQ link calls `CONTACTS[0]`.
A new text that names a contact must use `CONTACTS`, or have a `/riya` version. `tools/test/test-contacts.js` checks both links,
including the family order in the countdown line.

The countdown line (19 Nov 2026): Hemang asked for "something like with the Ravals and the Bhanushalis" and picked it in the big
line (over a small line above it or a sign-off under the countdown). Each link names its own side first, like each family's own
kankotri. Plural with no apostrophe: "the Ravals" is the Raval family ("Raval's" would mean "belonging to Raval").
The page source's fallback text is the `/` order. The Gujarati needs a native speaker's proofread.

## Riya's guests with no RSVP (`/riyaguests`), 19 Nov 2026

**https://riya-hemang-invite.vercel.app/riyaguests** is `/riya` with no RSVP and no contacts. Hemang asked for "one more link
like /riyaguests or something which has no rsvp link and button and has no contact us option with riyas dads and brothers details".
Like `/riya`, it names the Ravals first in the countdown line. On top of that, `NO_RSVP` (top of CONTENT in `app.js`) takes out:

| Piece | `/riyaguests` |
|---|---|
| Nav RSVP button | removed; on phones the whole nav is hidden (it showed only RSVP, and a bare "FAQ" would float there) |
| RSVP section (`#rsvp-callout-section`) | removed |
| RSVP card in Details | removed: five cards, the short last row centred (`html[data-rsvp="off"]` in `styles.css`) |
| "RSVP now" in the Travel & Stay pop-up | removed |
| FAQ "How do I RSVP?" (with the contacts' numbers) | removed in both languages, so two FAQs |
| FAQ "travelling from Mumbai" answer | no longer points to the RSVP form: "…and we've planned a stay in Nadiad for guests coming from Mumbai." |
| Stay text in Travel & Stay (`FORM.*.stayPlan`) | no "tell us how many of you need a room": "…and we'll share the details with you closer to the date." |
| "Can't find the answer here?" + "Reach out to…" under the FAQ title | removed |

`vercel.json` rewrites `/riyaguests` to `/` (like `/riya`), and `tools/serve.py` does the same locally.
A new RSVP or contact piece must also be switched off on this link. `tools/test/test-no-rsvp.js` checks it in English, Gujarati
and Mix, on the page and in every pop-up: no RSVP words, no contact names or numbers, no `tel:`, WhatsApp or form links,
five cards, two FAQs, the Ravals first, the last row centred, and no nav on phones.

## Guest travel dashboard (`/travel`), 1 Dec 2026

**https://riya-hemang-invite.vercel.app/travel** is the family's planning page, not for guests: who arrives and leaves when
(check-in and check-out bar charts with filters), rooms, the 56-seat bus at Nadiad station, and a room board. Nothing on the
invite links to it. Hemang wanted it here so his brother could open it on an iPhone without Claude (the private Claude artifact
can only be shared inside Hemang's work organization). **It has no password, by Hemang's choice**: anyone who opens `/travel` sees every guest's
name, travel and room. Moves on the room board are saved only in that phone's browser, so they aren't shared between people.

- `travel.html` (repo root; `cleanUrls` serves it at `/travel`) is generated: don't edit it. Its source is `guest-travel/`
  (`template.html`, `build.py`, `extract_raw.py`), which `.git/info/exclude` keeps out of the repo.
- **Live data (2 Dec 2026):** on open, the page asks `/api/travel` (`api/travel.py`, a Vercel Python function, stdlib only)
  for the tracker's rows. The function downloads the sheet named by `SHEET_URL` in that file (or the `TRAVEL_SHEET_URL`
  env var) as .xlsx and drops the ticket list's Sex/Age columns. Vercel's CDN caches each answer for 60 s, so sheet edits
  show within a minute or two; the page asks again when it comes back to the screen, and (3 Dec 2026) once a minute while
  it stays open, skipping a check while people are picked to move, a drag is on, or a family's details are open. If the call fails (no sheet linked,
  sheet not shared "Anyone with the link", offline), the page keeps the copy built into it and says "From the RSVP
  tracker, saved <date>" instead of "Live from the RSVP sheet". The sheet link stays in the private repo, never in the page.
- Locally: `python tools/serve.py 5182 --sheet "<sheet link or .xlsx path>"` runs `/api/travel` too.
- The built-in copy only matters when the live sheet can't be read. To refresh it: `cd guest-travel` and
  `python -I build.py "<path to the tracker .xlsx>"`. It writes `guest-travel/index.html`, `guest-travel/artifact.html`
  (the private Claude artifact, which can't reach `/api/travel`) and `travel.html`. Commit and push `travel.html` only.
- **Rooms to book (2 Dec 2026):** the first section of "Rooms & bus planner" (`#need`) works out the rooms needed from the
  sheet's dates, live, on **Hemang's plan**: the family sleeping at Vadtal on both nights (26th and 27th) moves to the
  venue's rooms at **8 AM on the 27th** and sleeps there that night (at least 40 of them); **a Vadtal room is held for 24
  hours from check-in** (the 26th's train gets in at 5:30 PM, so until about 5:30 PM on the 27th, just before the 6 PM
  wedding), so the Vadtal rooms they leave at 8 AM go to the guests who come for the day. Four cards: the night of 26 Jan
  (Vadtal), 27 Jan daytime at Vadtal (day guests, plus any "no stay" family whose notes ask for a room, against the rooms the
  movers free; the 5:30 AM arrivals either wait until 8 or check into a 27th room on arrival), 27 Jan venue rooms (the
  both-nights families, biggest first, a family never split; then anyone arriving on the 27th to stay), and the night of
  27 Jan at Vadtal (whoever isn't at the venue). Under them, "What to ask Vadtal": move rooms from the 27th's booking to the
  26th when the 26th is short and the 27th has room to spare. Room sizes, from Hemang:
  **a Vadtal Mandir room sleeps 3, or 4 with an extra bedding; a banquet (venue) room sleeps 4, or 5 to 6 for one family.**
  Each family gets rooms of its own (families aren't mixed), split evenly, with the extra bedding used only where it saves a
  whole room: rooms = max(1, ceil((guests − spare beds) / sleeps)), with sleeps 3 and 1 spare bed at Vadtal, sleeps 4 and
  2 spare beds at the venue (`roomsFor` in `template.html`). Bookings as Hemang gave them: 10 Vadtal rooms for the
  26th, 32 Vadtal rooms for the 27th, and 10 venue rooms for the 27th only (ready at 8 AM, check-out 8 to 9 AM next day;
  room 10 sleeps 2 and is held for the one or two photographers, so 9 rooms are for family). Families with no dates, no count, or "no stay" are listed under the
  numbers, not counted in them. A per-family table sits in the fold under it.
- **Room allotment tab (2 Dec 2026):** the family added a **"Room Allotment 26th"** tab to the RSVP sheet, with columns
  `names | family | Room | needs extra bedding`. Each person is a row, a blank row ends a room, and the Room column on a
  room's first row is how many rooms that group takes (1), not a room number. The day comes from the tab's name; the header
  is found by a "names" column plus a "bedding" column (`parseAllot` in `template.html`). Here families share rooms, so when
  the tab exists it **wins over the per-family maths for the 26th**: the night-of-26th card counts its rooms (20 for 64
  people, 6 with extra bedding, on 2 Dec), and "What to ask Vadtal" uses that number. The day card's freed rooms are only
  the allotment rooms where everyone moves to the venue at 8 AM. A room with anyone staying on, or leaving after the wedding,
  is kept. A new section, `#allot` ("Room allotment · 26 Jan", after `#need`), shows one tile per room, numbered in the
  tab's order. Each tile says what happens to the room on the 27th ("Free from 8 AM", "Kept till the wedding", "Kept for
  the night of the 27th", or "Check the dates"), and the four can be tapped to filter. Above the tiles, "Worth fixing in
  the tab" lists count mismatches with the RSVP sheet, family names not in it, people allotted who aren't there on the
  26th, RSVP families for the 26th with no room, anyone listed in two rooms, and rooms over 4 or with 4 and no extra
  bedding. Family names match loosely (case, spaces and punctuation ignored). The family card shows that family's
  allotment rooms in place of the tracker's older "Stay on 26th" numbers. Without the tab, the section hides and the
  cards go back to the per-family numbers.
- **27th and same-day tabs (3 Dec 2026):** two more tabs. **"Room Allotment 27th"** has the 26th tab's columns plus a
  comment column. A one-cell row naming a place ("Wedding venue", "Vadtal …") starts a section, so each room is a venue
  room or a Vadtal room for the night. A group with a blank Room column is "no room yet" (`pending`), not a room. A Room
  value of 0 counts the same way. **"Same Day leaving rooms - requir…"** (the export cuts tab names at 31 characters) has
  `family | people | rooms | extra bedding | comment`, one row per family. Rooms 0 means they share the rooms freed at 8 AM.
  A label naming two families ("Chandra & Suni") matches both (`famsOf`). `parseDayUse` finds it by a "people" plus a
  "bedding" column.
  - When the 27th tab exists, the movers are families with a venue room and none at Vadtal. A 26th room is "kept for
    the night of the 27th" when a 27th Vadtal room has at least half the same people.
  - The cards read all three tabs: the 26th, day rooms (own rooms from the same-day tab, the rest sharing the freed
    rooms at 4 a room), venue rooms and the Vadtal night. "What to ask Vadtal" counts the 27th as night rooms plus
    no-number groups plus own day rooms.
  - A new section, `#acct` ("Is everyone in a room?"), checks the RSVP sheet against the tabs night by night. It shows
    tiles ("66 of 68") and lists for "Not in a room", "Counts that don't match the RSVP sheet" and "To fill in or fix in
    the RSVP sheet". `#allot` has a day switcher (Night of 26 / 27 Jan · day / Night of 27), and the per-family table
    shows room numbers per tab.
  - The family card's Stay row has one line per tab.
  - **"Stay in same room as they were staying on 26th"** in the 27th tab's comment column (Hemang, 3 Dec) marks the
    families at Vadtal on both nights: that Vadtal room keeps its 26th room number ("same room as the 26th"), matched on
    anyone in it. Without the comment a room still matches when half its people or more were in one 26th room.
  - **A family label with two names is not two families.** "Naresh Bhuj & dhamu" is Naresh's group of 2, and "rupal,
    parul, dhammu family" is 2 more; dhamu is named only to tie them to the "dhamu" row (Hemang, 3 Dec). Nobody is counted
    twice, so the page has no double-count check. An exact family name always wins over splitting a label (`famsOf`).
- **Room board and follow-up note (3 Dec 2026):** Hemang had already allotted most rooms in the tabs and wanted them
  kept, shown by name, with a way to move people. `#allot` is now a **room board** for each view (Night of 26 / 27 Jan ·
  day / Night of 27): every person is a chip in their room, coloured by family (the family's row in the RSVP sheet
  stepped round the colour wheel, `hueOf`), and a "Not in a room yet" tray comes first. When the RSVP sheet counts more
  people than a tab names, the extra ones show as italic "guest" chips, so the board always adds up to the sheet. The
  same-day view seats day guests from the same-day tab: own rooms first, then the rooms freed at 8 AM, 4 to a room.
  - Tap a chip (or a family's name for all of them), then **Move here** on a room or **Another room** for a new one; on a
    computer, drag. Escape cancels. A tile warns when a room is over its beds or needs an extra bedding.
  - The family list above the board puts problems first (not in a room, counts that differ from the sheet, follow-up).
    Tapping a family lights up its rooms, with Pick all, See their card and Show everyone.
  - Moves are docs `moves/<view>~<person>` (`{view, person, room}`). On Vercel they live only in that browser
    (localStorage `gt-planner-v1`); only the private Claude artifact shares them through its db. "Your moves" lists them
    with Put back, Put all back, and **Copy the list** so someone can update the sheet's tab. The tab stays the record.
  - The old planner (adding whole families to rooms, editing room counts) is gone. Bookings are fixed in `template.html`
    ("rooms booked"): 10 Vadtal rooms on the 26th, 32 on the 27th, 10 venue rooms.
  - A **red "To follow up" note** (`#follow`) opens the plan view. It lists families still to confirm: no arrival or
    leaving date, "Stay required" not filled in, or no guest count, with travel not known or car not confirmed added
    (`followUps`). Families who said no stay ("Stay Required: No") are always left out, even when a room tab lists them (4 Dec: Damji Bhai Valley and Naresh Bhuj & dhamu come and go the same day). They get a red ! on the board.
- **Clutter removed, final counts (4 Dec 2026).** Hemang: "now that everything is finalized… remove all the clutter… no other
  text". Much of the above is gone from the page; the code for it is still in `template.html` but nothing calls it.
  - **Guests & travel** is now the filters, the tiles, the arriving/leaving chart with its list, and the families table
    (open, sortable). Removed: "Rooms and nights", "Needs a look", "Tickets booked", "Train options", the captions, and
    the source line in the header (still in the page, hidden).
  - **Rooms** (the tab was "Rooms & bus planner") is only the room board: the day switcher, one button per family (tap to
    light up its rooms), and the rooms. Removed: the follow-up note, "Rooms to book", "Is everyone in a room?", the bus,
    the board's summaries, checks and key, room notes and "what happens on the 27th" labels, the "Another room" tile
    (it shows only while people are picked), and the "Everyone is in a room" line. Moving people still works the same.
  - **Room numbers come from the tabs' "Room No" / "Room no" column** (the 27th's sits on the row above its header), so
    the rooms read 1–22, 101–103 and the venue's 1–10, as in the sheet. The same-day tab's "Room no" column places each
    family (Gamai over 5–10, evenly). The "guest" chips that topped families up to the RSVP count are gone: the tabs are the record.
  - **Extra rooms, in red:** the 26th tab's "Note: … 23,24,25,26,27,28" row lists them, on both nights. Hemang, 4 Dec:
    "for 26th there will be 3 photographer, and there are 10 people w photographer for the wedding day (the 3 from 26th
    are included)" and "will divide the rooms in 4 and 2". So the first 2 (23–24) are Photographer 1–3 on the 26th and
    1–10 on the 27th (`PHOTOGRAPHERS = { 26: 3, 27: 10 }`); the other 4 (25–28) are Friend 1–20, 5 each (the
    "Hemang friend" count). Five to a room is fine ("its manageable"), so these rooms show "5 people", never "too full".
    They're placeholders until the names come.
  - **Families table:** "Room (26th)", "Traveling 26th" and "Notes" are gone ("we dont need these columns here").
  - **Rooms page summary** (`renderSum`), above the day switcher, worked out from the boards: Vadtal rooms used on the
    26th only (17: 1–14, 17, 18, 21), the 27th only, day or night (5: 29, 30, 101–103), both days (11: 15, 16, 19, 20,
    22–28), the Vadtal total (33), and the venue's rooms on the 27th (10). Under it, in red, `PENDING`: ask Riya's father
    whether 101–103 (5:30 AM on the 27th to 7 AM on the 28th) count as one day or two, and whether the 26th's rooms can
    be kept until 11 PM on the 27th; the friends' names, dates and travel; the photographers' names. Edit the list in
    `template.html` as things are settled.
  - Bookings in the config now match the final plan: Vadtal 28 rooms on the 26th, 14 on the 27th; venue 10, none held.

## Repo, hosting, preview

- Repo: `HarshilForWork/riya-hemang-invite` (**private**, branch `main`), remote `git@github-personal:HarshilForWork/riya-hemang-invite.git` on Hemang's Mac (`https://github.com/HarshilForWork/riya-hemang-invite` on the Windows laptop), local git identity `HarshilForwork` (as on the main site; never the global work identity). Created 18 Nov 2026.
- Live: **https://riya-hemang-invite.vercel.app**, a Vercel project Hemang imported himself (preset Other, no build command). Every push to `main` deploys. `vercel.json`, `robots.txt` and `.vercelignore` are the main site's (noindex; docs, tools and Markdown files are not served).
- Preview locally: `python tools/serve.py 5182` (http.server plus the `/riya`, `/riyaguests` and `/travel` routes; plain `python3 -m http.server 5182` works for `/` only). Then open http://localhost:5182/?lang=en and Riya's link http://localhost:5182/riya?lang=en.
- Cache-busting: `styles.css?v=19`, `app.js?v=20` in `index.html` as of 19 Nov 2026. Bump on every change.

## Keeping it in step with the main site

This is a copy, not shared code. When the main site changes (RSVP link, contacts, photos, wording, bug fixes), ask Hemang whether the short invite should change too, and apply it here by hand. Keep what's deliberately different (listed above). Test with the same harness, pointing at port 5182 or the live URL:
```bash
node tools/test/cdp-test.mjs "https://riya-hemang-invite.vercel.app/?lang=en" 390 664 1 tools/test/test-story.js   # expect 5 photos, 1 hashtag, 1 chapter
node tools/test/cdp-test.mjs "https://riya-hemang-invite.vercel.app/?lang=en" 390 664 1 tools/test/test-rsvp.js    # all RSVP buttons open the Google Form
node tools/test/cdp-test.mjs "https://riya-hemang-invite.vercel.app/riya?lang=en" 390 664 1 tools/test/test-contacts.js   # Riya's family, no Hemang/Harsh; on / the reverse
```
