# What's New box (updates by itself)

The Home page box reads `whats-new.json` from the repo root each time the page opens
(`https://phillippain.github.io/HSC-Economics/whats-new.json`). The Google Site never needs editing for it.

To add an entry: put a new line at the top of `items` in `whats-new.json`, commit and push.

    {"date": "2026-11-20", "text": "New: Topic 3 revision quiz on the Tools page."}

- Newest first. Date as YYYY-MM-DD. The box shows the two newest; "Show older" opens up to twelve, scrolling inside the same box (`KEEP` and `ALL` in `home-whats-new.html`).
- Keep each text under about 110 characters, in plain words for students.
- If the file cannot be loaded, the box shows the five entries written into `home-whats-new.html`.

`home-start-here.html` is the "Start here" column that sits beside it.
Both are loaded by an iframe in the Google Site, so a push updates them without editing the Site. They sit side by side
(six columns each) on the Home page, about 0.4 as high as they are wide. In a short box Start here shows two columns of small
tiles, using the short text in `data-s`; in a tall box it shows the old single column. Phones show names only.

Site theme: custom theme "Cobalt and Gold" (#1C3FB0, #FFD24A, #122A7A, Manrope). The earlier
"HSC Economics" theme is still in the Themes panel.
