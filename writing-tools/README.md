# Writing tools (hub page)

The page behind the **Writing tools** row of the Other tools menu. It lists the six writing tools
and the Extended Response Builder, in three stages (Sentences, Paragraphs, Whole answers), with a
"Start with your feedback" list that sends a student from a comment on their work to the tool
that practises it. Each card shows how many rounds the student has finished in this browser.

- The tools' names, one-line descriptions, folders and icons come from `HUB` in
  `build/build_sitemenu.py`, so the menu and this page cannot disagree.
- `data/hub.json` holds the card text (what you practise, the feedback line, the stage) and where
  each tool keeps its saved work (its browser storage key and the field that marks a finished
  round). If a tool's storage changes, change it here too.
- The number of rounds on each card is counted from that tool's `data/items.json`.

## Build

    python3 writing-tools/build.py
    python3 writing-tools/build.py --check

Rebuild after editing `hub.json`, after changing `HUB` in `build/build_sitemenu.py`, and after
adding rounds to any writing tool. The menu and the Analytics tag are written into
`template.html` by `build/build_sitemenu.py` and `build/build_analytics.py`.

## Adding a writing tool

1. Add it to `HUB` and `PAGES` in `build/build_sitemenu.py` and run that script.
2. Add its card text to `data/hub.json`.
3. If its rounds are not in `rounds` (and `conclusions`) of its `items.json`, add a line to
   `total()` in `build.py`.
4. Run `python3 build/build_analytics.py` and `python3 writing-tools/build.py`.
