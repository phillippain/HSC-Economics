# Cause and Effect Writer

(Called "Chain to Prose" until 25 December 2026. The teacher renamed it because "prose" was unfamiliar to
the class. The folder and web address are still `chain-to-prose/`, and so is the storage key, so links
already shared and work already saved keep working.)

A small writing tool for HSC Economics. One skill: writing a cause and effect chain as linked
sentences with no step skipped. It is the fifth of the writing skills tools (December 2026) and
uses the same pattern as the others: read, write, check, compare, then print or copy.

- **Write the chain**: a past HSC question and one channel of a Chain Builder chain, shown as
  numbered steps. The student writes it as sentences. "Check my chain" looks for each step by key
  words and ticks the ones it finds; a step it cannot see is flagged, and the student either adds
  it or ticks it if it is there in other words. It also lists the linking words found. Then a
  model with one sentence for each step.
- **Find the gap**: the model explanation with one step left out. The student picks the missing
  step. This part is marked by the tool.
- **My work**: the student's chains, the step counts and the Find the gap score, to print or copy
  for the teacher, and the paper worksheets (Write the chain, Find the gap, teacher answers).
- **How to explain**: three rules and a bank of linking words.

The step finder is a key-word search, not marking. It can miss a step written in other words and
it can be fooled by a word used out of order, so the student's own tick is what counts.

## Content

`data/items.json` has nine rounds for Topic 2. Each names a chain and a strand in
`chain-builder/data/chains.json`; the links (what changes, which way, and why) are read from
there at build time, so the chains live in one place. A round adds the HSC question, where the
chain should arrive, the model sentences (the trigger, then one for each link), the key words
for each link, and which link Find the gap leaves out. The model sentences were written by Claude
as teaching aids and should be read by a teacher.

## Build

    python3 chain-to-prose/build.py
    python3 chain-to-prose/build.py --check

**Rebuild after editing `chain-builder/data/chains.json`**, as well as after editing `items.json`
or `template.html`. If a chain gains or loses a link, the build stops and names the round whose
model needs a sentence added or removed.

## Links in

- `#r=<round id>` opens a chain in Write the chain, for example `#r=tot-bop`
- `#g=<round id>` opens the same chain in Find the gap
- `#sec=2C` shows the chains for one part of the topic
- `#view=gap`, `#view=work` or `#view=guide`
- `?embed=1` hides the school line; print buttons become "open in a new tab" inside a frame.

Work is saved in the browser under `econ-chain-to-prose-v1`.
