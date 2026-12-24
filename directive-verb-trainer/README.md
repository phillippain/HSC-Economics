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
