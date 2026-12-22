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

The tool shows one set. The data file allows more (`sets` is a list), but a set picker is not
built yet.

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
