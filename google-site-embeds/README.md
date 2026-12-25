# Google Sites embeds

HTML pasted into the class Google Site (Insert > Embed > Embed code). Google Sites keeps
its own copy, so after editing a file here, open the embed on the site (pencil icon) and
paste the new code in.

- `tools.html`: the launcher on the Tools page, listing 18 student tools, three games and the Writing tools page, which leads to the seven writing tools (card added 25 Dec 2026). Since 25 Dec 2026 the embed on the site is an iframe that loads this file from GitHub Pages, like the topic pages, so a push updates it and nothing needs pasting. The Worksheet Maker is for teachers only for now (27 Nov 2026) and is not listed.
- `topic-1.html` to `topic-4.html`: the resource cards on the four topic pages, written by `build_topic_embeds.py` (Drive file IDs and tool links are listed in that script).
- `handouts/`: source for the three notes-and-activities PDFs (external stability, labour market policies, limitations of economic policies) and the teacher answers. `python3 build.py` writes the PDFs with headless Chrome; the PDFs themselves live in the Shared Drive.
- Not kept here: the All past papers page cards and the Home page quick links. Their code can be copied from each embed on the site (select the embed, pencil icon).
- All card blocks use two fixed columns so the height set in Google Sites fits every screen width.
- **What to do first (25 Dec 2026):** each tool card on the topic pages has a one-line instruction from the `HOW` list in `build_topic_embeds.py`. Cards with a fourth item (`'page'`) appear on the topic page only, so the related-resources strips on the explainer pages keep their height.
