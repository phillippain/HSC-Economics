# Be the Marker

A small writing tool for HSC Economics. One skill: reading a response the way a marker does. It
is the fourth of the writing skills tools (December 2026).

- **Mark it**: the student opens the sample responses from the class Drive, finds a paragraph by
  its opening words, answers five questions about it (Question, Relationships, Terms, Evidence,
  Analysis: yes, partly or no), chooses an overall level (describes, explains, analyses), and
  writes a two-sentence marker's comment in the class style ("To strengthen your response, you
  could..."). After a self-check of the comment, the tool shows a suggested marking beside
  theirs, counts where they agree, and shows a suggested comment and one thing to notice.
- **My marking**: every paragraph marked, to print or copy for the teacher, a paper marking
  sheet, and a teacher sheet of the suggested marking.
- **How markers read**: describes, explains and analyses against NESA's wording; the five
  questions; how to write a comment.

## The samples are not in this tool

The sample responses stay on the class Drive (school accounts only), as decided in November 2026.
This tool and this repository hold only a pointer to each paragraph (its first few words), so
nothing from the samples is published on the public site. To use a different set of samples,
including de-identified student work, put the file on the Drive and add a set to
`data/items.json` with its Drive link.

## Content

One set: the two NESA sample responses to 2012 HSC Question 25 (balance of payments), eight
paragraphs. **The suggested gradings and comments were written by Claude. They are not NESA's
marks**, NESA's file gives no mark for either response, and a teacher should read and change
them before students rely on them.

The tool shows one set for each topic, chosen with the topic buttons (see Topics below).

## Build

    python3 be-the-marker/build.py
    python3 be-the-marker/build.py --check

The question, marks and NESA criteria are read from the Question Finder. Rebuild after editing
`items.json` or `template.html`.

## Links in

- `#p=<stop id>` opens a paragraph, for example `#p=s1-conclusion`
- `#view=work` or `#view=guide`
- `?embed=1` hides the school line; print buttons become "open in a new tab" inside a frame.

Work is saved in the browser under `econ-be-the-marker-v1`.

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
- In 2025 mode Focus area 3 has two sets (2012 Question 25 and 2017 Question 27), so a second row of buttons chooses the set.
- Each topic has one set of eight paragraphs: Topic 1 the 2017 HSC Question 27 samples published by NESA (Australia and China), Topic 2 the 2012 HSC Question 25 samples, Topic 3 two typed responses to 2025 HSC Question 26, and Topic 4 one typed exemplar on fiscal policy and the 2019-20 Budget.
- A set gives either `q` (a past HSC question: wording and NESA criteria come from the Question Finder) or `task` (`ref` and `text`, for a class task: no NESA criteria are shown). The Topic 4 exemplar has no question printed on it, so its `task` text states the question students should mark it against. Change that wording if the exemplar was written for a different question.
- Stop ids must be unique across all sets.
- In the 2017 file, one page of Sample 1 is too dark to read in the scan, so no stop points to the paragraph on that page.
