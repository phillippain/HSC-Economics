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

The Topic 2 content is in `data/items.json` (see Topics below for the other topics): eight rounds and eight fix-it sentences for Topic 2 (2009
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
- Each topic has eight rounds and eight fix-it sentences. A fix-it sentence has no section, so it carries `"top": "T3"` (left out, it is Topic 2).
