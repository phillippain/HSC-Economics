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

The Topic 2 content is in `data/items.json` (see Topics below for the other topics): six rounds for Topic 2 (2009 syllabus sections 2A to 2D).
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
- Each topic has six rounds.
