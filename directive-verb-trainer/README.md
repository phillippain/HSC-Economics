# Directive Verb Trainer

A small writing tool for HSC Economics Section II. One skill: answering what the verb asks, at
the depth the marks need. It is the sixth of the writing skills tools (December 2026) and uses the
same pattern as the others: read, write, check, compare, then print or copy.

- **Write it**: one piece of content asked four ways, as a ladder: Outline (2 marks), Explain (4),
  Analyse (5), Assess (6). For the chosen verb the student sees a practice question, the NESA
  glossary definition, what the answer must do, the common mistake and a size guide; writes an
  answer with a live word count against the guide; ticks a four-point self-check for that verb;
  and compares with a model. "One verb up" says what the next verb would add, and a button moves
  to the same content with the next verb.
- **Match it**: the four model answers for one piece of content in mixed order. The student
  matches each to its verb. This part is marked by the tool.
- **My work**: answers, word counts and Match it scores, to print or copy for the teacher; paper
  worksheets (one page for each content set with lines sized to the marks, a one-page verb sheet,
  and teacher model answers).
- **The verbs**: the four definitions, and a table of how often each verb opens a Section II part,
  counted from the Question Finder at build time.

The tool does not mark writing. Feedback is the self-check, the model and the teacher.

## Content

`data/items.json` has the four verbs and three content sets for Topic 2 (a depreciation, tariffs
and protection, the current account deficit): twelve practice questions and twelve models.

- **The practice questions were written for this class in HSC style. They are not past HSC
  questions**, and the tool labels them so. Real past Section II questions on the same dot points
  and with the same verb are listed under each one (from the Question Finder, by the set's
  `codes`); some combinations have none.
- The verb definitions are the NESA glossary wording already used in the Extended Response
  Builder (`VERB` in `essay-builder/template.html`). Keep the two in step.
- `wordsPerMark` (15 to 28) is a rule of thumb for the word guide, not a NESA rule. Change it
  or remove the guide if it does not match what you tell students.
- Each set lists the Evidence Finder records its models rely on (`ev` and `has`); `build.py`
  stops if a figure no longer matches its record.

The models were written by Claude as teaching aids and should be read by a teacher.

## Build

    python3 directive-verb-trainer/build.py
    python3 directive-verb-trainer/build.py --check

Rebuild after editing `items.json` or `template.html`, and after a new paper is added to the
Question Finder (the past questions and the counts come from it).

## Links in

- `#set=<set id>&verb=<verb>` opens one question, for example `#set=cad&verb=assess`
- `#m=<set id>` opens a set in Match it
- `#view=match`, `#view=work` or `#view=guide`
- `?embed=1` hides the school line; print buttons become "open in a new tab" inside a frame.

Work is saved in the browser under `econ-directive-verb-trainer-v1`.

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
- Each topic has three content sets, each asked four ways.
