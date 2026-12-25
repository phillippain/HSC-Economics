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

The Topic 2 content is in `data/items.json` (see Topics below for the other topics): nine rounds and three conclusions for Topic 2 (2009 syllabus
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

## Topics

The tool covers all four HSC topics (2009 syllabus). Students choose a topic with the buttons at the
top of each tab, and the section buttons, counts, worksheets and model answers all follow that
choice. "My work" keeps work from every topic together.

- Topic 2 content is in `data/items.json`. Topics 1, 3 and 4 are in `data/topic1.json`,
  `data/topic3.json` and `data/topic4.json`, which hold the same lists and are joined to
  `items.json` when the page is built. Add or change content in the file for its topic.
- An item's topic comes from its section code (`"3C"` is Topic 3). The topic names, the section
  names and the topic a new visitor sees first are in `build/writing_topics.py`, shared by all six
  writing tools. To open on a different topic, change `DEFAULT` there and rebuild the six tools.
- A link can open a topic: add `#top=T3` to the address. A link to a round, such as `#r=...`,
  opens the right topic by itself.
- Topic 1 uses China as its case study.
- **2025 syllabus switch.** The buttons at the top right of the page switch between the 2009 syllabus (HSC to 2027) and the 2025 syllabus (HSC from 2028). In 2025 mode the same content is grouped under the three Year 12 focus areas and their sections. The mapping from 2009 sections is `SEC25` in `build/writing_topics.py`: it follows the class crosswalk, except that the China case study (1E) sits under International economic development. The questions are still past HSC questions set on the 2009 syllabus. The choice is remembered on the device for all the writing tools (`econ-writing-fw`); `?fw=y12`, `#top=Y2` and `#sec=Y3c` open the 2025 view.
- Each topic has nine rounds and three conclusions.
