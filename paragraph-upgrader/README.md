# Paragraph Upgrader

A small writing tool for HSC Economics. One skill: lifting a paragraph from **describing**
(Level 1) to **explaining** (Level 2) to **analysing and judging** (Level 3). It is the second
of the writing skills tools (December 2026), after the Judgement Trainer, and uses the same
pattern: read, write, check, compare, then print or copy for the teacher.

- **Upgrade it**: a past HSC question and a Level 1 paragraph, already in the writing box. The
  student upgrades it to Level 2 (explain how, use terms, add evidence), ticks a self-check and
  compares with a model in which the added parts are coloured. Then the same again to Level 3
  (refer to a diagram, make the figures do work, link and judge).
- **Rank it**: three versions of the same paragraph in mixed order; the student gives each a
  level and sees what each level adds. A quick warm-up.
- **My work**: the student's Level 2 and Level 3 paragraphs, to print or copy for the teacher,
  and the paper worksheets (one round to a page, and a teacher sheet of all three levels).
- **The three levels**: what each level does, and the booklet's economics paragraph.

The tool does not mark writing. Feedback is the self-check, the model and the teacher.

## Content

Everything is in `data/items.json`: six rounds for Topic 2 (2009 syllabus sections 2A to 2D).
Each round has the Level 1 text and the Level 2 and Level 3 models as parts, `[move, text]`,
where the move is P (point), X (explain), D (diagram), E (evidence) or L (link and judge), with
`+` added when the part is new at that level. The paragraphs were written by Claude as teaching
aids and should be read by a teacher.

- Question wording and marks are read from the Question Finder by year, section and label.
- Each figure names its Evidence Finder record (`ev`) and the text that must still be in it
  (`has`). `build.py` stops if a figure no longer matches its record.

## Build

    python3 paragraph-upgrader/build.py
    python3 paragraph-upgrader/build.py --check

Rebuild after editing `items.json` or `template.html`. The menu and the Analytics tag are written
into `template.html` by `build/build_sitemenu.py` and `build/build_analytics.py`.

## Links in

- `#r=<round id>` opens a round in Upgrade it, for example `#r=cad-investment`
- `#k=<round id>` opens the same round in Rank it
- `#sec=2B` shows the rounds for one part of the topic
- `#view=rank`, `#view=work` or `#view=guide`
- `?embed=1` hides the school line; print buttons become "open in a new tab" inside a frame.

Work is saved in the browser under `econ-paragraph-upgrader-v1`.
