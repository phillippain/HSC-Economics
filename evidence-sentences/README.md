# Evidence into Sentences

A small writing tool for HSC Economics. One skill: choosing the figure that supports a point and
making it do work in a sentence. It is the third of the writing skills tools (December 2026) and
uses the same pattern as the Judgement Trainer and the Paragraph Upgrader: read, write, check,
compare, then print or copy for the teacher.

- **Write it in**: a past HSC question and the point a paragraph is making. The student chooses
  which of three figures supports the point (the tool says why each does or does not), sees the
  figure "dropped in", writes one or two sentences, ticks a five-point self-check and compares
  with a model marked Claim, Figure, When and source, What it shows.
- **Fix it**: eight sentences, each with one main problem (no figure, no date, no unit, dropped
  in, does not match the point). The student picks the problem and sees the repaired sentence.
  This part is marked by the tool, so it works as a quick warm-up.
- **My work**: the student's sentences and Fix it score, to print or copy for the teacher, and
  the paper worksheets (Write it in, Fix it, and a teacher sheet of answers).
- **How to use evidence**: the four parts, four ways to make a figure mean something, and how
  to choose a figure.

The tool does not mark writing. Feedback is the self-check, the model and the teacher.

## Content

Everything is in `data/items.json`: eight rounds and eight fix-it sentences for Topic 2 (2009
syllabus sections 2A to 2D). The models were written by Claude as teaching aids and should be
read by a teacher.

- Question wording and marks are read from the Question Finder by year, section and label.
- Each figure names its Evidence Finder record (`ev`) and the text that must still be in it
  (`has`). `build.py` stops if a figure no longer matches its record.

## Build

    python3 evidence-sentences/build.py
    python3 evidence-sentences/build.py --check

Rebuild after editing `items.json` or `template.html`. The menu and the Analytics tag are written
into `template.html` by `build/build_sitemenu.py` and `build/build_analytics.py`.

## Links in

- `#r=<round id>` opens a round in Write it in, for example `#r=debt-stock`
- `#f=<fix-it id>` opens a Fix it sentence
- `#sec=2B` shows the rounds for one part of the topic
- `#view=fix`, `#view=work` or `#view=guide`
- `?embed=1` hides the school line; print buttons become "open in a new tab" inside a frame.

Work is saved in the browser under `econ-evidence-sentences-v1`.
