# Writing tools (hub page)

The page behind the **Writing tools** row of the Other tools menu. It is one list: a row for each
of the seven writing tools and one for the Extended Response Builder. Each row has the tool's name,
its one-line description, and "Use it when:" followed by the kind of feedback that points to it,
so a student can go from a comment on their work to the right tool.

(The first version, 25 December 2026, had a separate feedback list, cards in three stages with
progress counts, and a "how every tool works" panel. The teacher chose this simpler layout the
same day from four mock-ups.)

- The tools' names, descriptions, folders, icons and order come from `HUB` in
  `build/build_sitemenu.py`, so the menu and this page cannot disagree.
- `data/hub.json` holds the "Use it when" line for each tool (`when`, written to the student as
  "you...") and the extra row for the Extended Response Builder.

## Build

    python3 writing-tools/build.py
    python3 writing-tools/build.py --check

Rebuild after editing `hub.json` or after changing `HUB` in `build/build_sitemenu.py`. The menu
and the Analytics tag are written into `template.html` by `build/build_sitemenu.py` and
`build/build_analytics.py`.

## Adding a writing tool

1. Add it to `HUB` and `PAGES` in `build/build_sitemenu.py` and run that script.
2. Add its `when` line to `data/hub.json`.
3. Run `python3 build/build_analytics.py` and `python3 writing-tools/build.py`.
