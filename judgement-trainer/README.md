# Judgement Trainer

A small writing tool for HSC Economics. One skill: turning a sentence that **describes** into
writing that **judges**. It is the first of the writing skills tools (December 2026).

- **Judge it**: a past HSC question, a sentence that only describes, three choices (judge it
  against, evidence, verdict), then the student writes three or four sentences, ticks a
  five-point self-check and compares with a model marked Verdict, Reason, Evidence, Limit.
- **Write a conclusion**: four boxes (Answer, Because, However, So), a self-check and a model.
- **My work**: everything written, to print or copy for the teacher, and the paper worksheets
  (rounds, conclusions, and a teacher sheet of model answers).
- **How to judge**: the four moves, verdict words and the four-sentence conclusion.

The tool does not mark writing. Feedback is the self-check, the model and the teacher.

## Content

Everything is in `data/items.json`: nine rounds and three conclusions for Topic 2 (2009 syllabus
sections 2A to 2D). To add a topic, add rounds with a new `sec` and add the section names to
`topics`. The models were written by Claude as teaching aids and should be read by a teacher.

- Question wording and marks are read from the Question Finder by year, section and label.
- Each figure names its Evidence Finder record (`ev`) and the text that must still be in it
  (`has`). `build.py` stops if a figure no longer matches its record.

## Build

    python3 judgement-trainer/build.py
    python3 judgement-trainer/build.py --check

Rebuild after editing `items.json` or `template.html`. The menu and the Analytics tag are written
into `template.html` by `build/build_sitemenu.py` and `build/build_analytics.py`.

## Links in

- `#r=<round id>` opens a round, for example `#r=cad-factors`
- `#c=<conclusion id>` opens a conclusion, for example `#c=c-xr`
- `#sec=2C` shows the rounds for one part of the topic
- `#view=work` or `#view=guide`
- `?embed=1` hides the school line; print buttons become "open in a new tab" inside a frame.

Work is saved in the browser under `econ-judgement-trainer-v1`.
