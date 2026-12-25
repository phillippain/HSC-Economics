# Using the Stimulus

The tool was first called the Stimulus Weaver and lived at `stimulus-weaver/` for a day. That address now holds only a page that forwards to this one. Only the menu key `stim` keeps the old name. The storage key changed with the address, so anything typed in the first day under the old address is not carried over.

A student tool for one skill: using the stimulus in a Section III answer ("In your answer, refer to
the information provided"). It is the seventh writing tool and follows the same pattern as the others:
read, choose, write, check yourself, compare with a model, then print or copy for the teacher. It does
not mark writing.

- **Page:** `index.html` (built, do not edit by hand). Published at `/using-the-stimulus/`.
- **Menu:** listed under Writing in the Other tools menu, and on the Writing tools page.
- **Links in:** `#r=<round id>`, `#f=<sentence id>`, `#top=T3`, `#sec=2B`, `#view=fix|work|guide`,
  `?embed=1`. Storage key `econ-using-the-stimulus-v1`.

## What the student does

| Tab | Task |
|---|---|
| Weave it | Reads a past Section III question and a set of stimulus (a table, a chart and an extract). For a given paragraph point, chooses the part of the stimulus that supports it (a reason is shown for each choice), sees a sentence that only copies the stimulus, then writes two or three sentences. Self-check: Refer, Figure or phrase, What it shows, Beyond, Question. The model is marked in five parts: Claim, Refer, Figure or phrase, What it shows, Beyond the stimulus. |
| Spot the problem | Reads a sentence that uses the stimulus badly and picks the main problem: copies, ignores, misreads, or stops at the stimulus. Marked by the tool, with a repaired sentence. |
| My work | Print or copy for the teacher. Paper worksheets: the stimulus and question on one page and the three tasks on the next, a Spot the problem sheet, and teacher answers. |
| How to use stimulus | The five parts, four ways to read a table or graph, and four ways to lose the marks. |

## The stimulus is made for this class

**The stimulus is not from HSC papers.** The questions are real past Section III questions (wording
read from the Question Finder), but NESA's stimulus is not reproduced. Each set was made from class
resources, and the page says so above every set:

- **Tables and charts** use figures from the Evidence Finder. Every row and bar names its record
  (`ev`) and the text that must still be in it (`has`).
- **Extracts** are word for word from class-written text: an Evidence Finder record's lede or
  summary (this includes the class explainers), or a story lead or edition summary in
  The Economy This Week.

`build.py` checks all of these and stops, naming the set, if a figure or an extract no longer
matches its source. Rebuild after evidence is edited.

## Content

Sixteen sets, four for each topic, each with three rounds and two sentences to check
(48 rounds, 32 sentences). The second eight were added on 25 December 2026 from earlier
editions of The Economy This Week:

| Topic | Set | Question |
|---|---|---|
| 1 | China (`china`) | 2009 Q26 |
| 1 | The global economy and Australian industry (`global`) | 2012 Q26 |
| 2 | Balance of payments (`bop`) | 2012 Q25 |
| 2 | Exchange rate (`xr`) | 2020 Q25 |
| 3 | Inflation (`inflation`) | 2014 Q26 |
| 3 | Distribution of income and wealth (`inequality`) | 2025 Q26 |
| 4 | Fiscal policy (`fiscal`) | 2026 Q25 |
| 4 | Monetary policy (`monetary`) | 2011 Q26 |
| 1 | Protection (`protect`) | 2006 Q25 |
| 1 | The international business cycle (`cycle`) | 2017 Q25 |
| 2 | Trade in goods (`trade`) | 2023 Q25 |
| 2 | The Australia–EU free trade agreement (`fta`) | 2018 Q25 |
| 3 | Unemployment (`unemp`) | 2003 Q25 |
| 3 | Economic growth (`growth`) | 2015 Q26 |
| 4 | Labour market policy (`labour`) | 2016 Q25 |
| 4 | Conflicting objectives (`objectives`) | 2016 Q26 |

All models, reasons and repaired sentences were written by Claude in December 2026 and should be
read by the teacher before students rely on them.

## Data

Topic 2 is in `data/items.json`; Topics 1, 3 and 4 are in `data/topic1.json`, `topic3.json` and
`topic4.json`, joined at build. The second eight sets are in
`topic1b.json`, `topic2b.json`, `topic3b.json` and `topic4b.json` (any `data/topic*.json` file is
joined). The `_how_to` note at the top of `items.json` describes the shapes.
Topic and section names are shared with the other writing tools in `build/writing_topics.py`.

A chart is a set of horizontal bars drawn by the page from the numbers in the data (`v` is the
length, `t` the label shown). Values must be positive.

## Syllabus

- **2025 syllabus switch.** The buttons at the top right of the page switch between the 2009 syllabus (HSC to 2027) and the 2025 syllabus (HSC from 2028). In 2025 mode the same content is grouped under the three Year 12 focus areas and their sections. The mapping from 2009 sections is `SEC25` in `build/writing_topics.py`: it follows the class crosswalk, except that the China case study (1E) sits under International economic development. The questions are still past HSC questions set on the 2009 syllabus. The choice is remembered on the device for all the writing tools (`econ-writing-fw`); `?fw=y12`, `#top=Y2` and `#sec=Y3c` open the 2025 view.

## Build

```
python3 using-the-stimulus/build.py           # write index.html
python3 using-the-stimulus/build.py --check   # change nothing; fail if index.html is out of date
```

`template.html` started as a copy of the Evidence into Sentences template. The menu and the
Analytics tag are written into it by `build/build_sitemenu.py` and `build/build_analytics.py`.
