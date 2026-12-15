"""Question Finder: choose questions by year (15 December 2026).

Two additions to hsc-question-finder-site/index.html, applied in place so the October restyle
and later fixes are kept:

1. A third picker tab, **Years**. It lists every paper, newest first, with its question count and
   a per-section tally. Choosing a year shows the whole paper, grouped by section as usual, and
   the worksheet, Select all, Copy list and Print list all work on it.
2. The "From" filter becomes a **From ... to ...** range listing every year, so any dot point,
   topic or skill can be narrowed to a run of years (or one year: same year in both boxes).

Every edit asserts its anchor first and the script refuses to run twice.
Run from the repo root:  python3 build/add_year_picker.py
"""
import pathlib, sys

P = pathlib.Path('hsc-question-finder-site/index.html')
s = P.read_text(encoding='utf-8')
if 'data-tab="yr"' in s:
    sys.exit('Year picker already added; nothing to do.')


def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'expected {count} of {old[:70]!r}, found {n}'
    s = s.replace(old, new)


# ---------- styles ----------
rep('</head>', '''<style id="yr-picker">
.yr-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:8px;padding:4px 2px 10px}
.yr-btn{display:flex;flex-direction:column;align-items:flex-start;gap:2px;border:1px solid var(--line);border-radius:10px;
  background:var(--surface);color:var(--ink);padding:8px 10px;cursor:pointer;font:inherit;text-align:left}
.yr-btn:hover{background:var(--surface-2)}
.yr-btn[aria-current="true"]{border-color:var(--accent);background:var(--accent-soft);box-shadow:inset 0 0 0 1px var(--accent)}
.yr-btn .y{font-weight:800;font-size:1.05rem;line-height:1.1}
.yr-btn .n{font-size:.74rem;color:var(--ink-2);font-weight:600}
.yr-btn .t{font-family:"IBM Plex Mono",monospace;font-size:.64rem;color:var(--ink-3);letter-spacing:.02em}
.yr-note{font-size:.78rem;color:var(--ink-3);margin:2px 2px 8px;line-height:1.4}
.yr-range{display:inline-flex;align-items:center;gap:6px}
</style>
</head>''')

# ---------- markup: the tab and the range ----------
rep('''      <button role="tab" data-tab="sk" aria-selected="false">Skills</button>''',
    '''      <button role="tab" data-tab="sk" aria-selected="false">Skills</button>
      <button role="tab" data-tab="yr" aria-selected="false">Years</button>''')

rep('''      <label class="tool" for="from">From
        <select id="from">
          <option value="0">all years</option>
          <option value="2009">2009</option>
          <option value="2016">2016</option>
          <option value="2021">2021</option>
        </select>
      </label>''',
    '''      <span class="tool yr-range"><label for="from">From</label>
        <select id="from" aria-label="Earliest year"><option value="0">all years</option></select>
        <label for="to">to</label>
        <select id="to" aria-label="Latest year"><option value="9999">latest</option></select>
      </span>''')

# ---------- state and the range test ----------
rep("secs: {I:true, II:true, III:true, IV:true}, from: 0, hideDone: false",
    "secs: {I:true, II:true, III:true, IV:true}, from: 0, to: 9999, hideDone: false")
rep("it.y >= state.from", "inRange(it)", count=4)
rep("let booted = false;",
    "const inRange = it => it.y >= state.from && it.y <= state.to;\nlet booted = false;")

# ---------- items for a year ----------
rep("  else if (sel.kind === 'ssk') out = bySsk[sel.key] || [];",
    "  else if (sel.kind === 'ssk') out = bySsk[sel.key] || [];\n"
    "  else if (sel.kind === 'year') out = byYear[sel.key] || [];")
rep("const byCode = {}, byPrac = {}, bySsk = {};",
    "const byCode = {}, byPrac = {}, bySsk = {}, byYear = {};")
rep("  if (it.p) (bySsk[it.p] = bySsk[it.p] || []).push(it);",
    "  if (it.p) (bySsk[it.p] = bySsk[it.p] || []).push(it);\n"
    "  (byYear[it.y] = byYear[it.y] || []).push(it);")

# ---------- the Years tab in the picker ----------
YEARS_FN = '''
const YEARS = Object.keys(byYear).map(Number).sort((a, b) => b - a);
function yearBtn(y) {
  const g = byYear[y] || [];
  const cur = state.sel && state.sel.kind === 'year' && +state.sel.key === y;
  const tally = ['I','II','III','IV'].map(s => s + '&nbsp;' + g.filter(i => i.s === s).length).join(' · ');
  return `<button class="yr-btn" aria-current="${cur}" data-act="year" data-key="${y}"
    data-title="${y} HSC Economics paper" data-sub="Whole paper"
    aria-label="${y} paper, ${g.length} questions"><span class="y">${y}</span>
    <span class="n">${g.length} questions</span><span class="t">${tally}</span></button>`;
}
function skillBtn('''
rep("\nfunction skillBtn(", YEARS_FN)

rep('''  if (state.tab === 'syl') {
    if (state.level === 0) {''',
    '''  if (state.tab === 'yr') {
    html += `<div class="heading"><span>HSC papers, newest first</span></div>
      <p class="yr-note">Choose a year to see every question in that paper. To narrow a dot point or skill
      to certain years instead, use the From / to boxes above the questions.</p>
      <div class="yr-grid">${YEARS.map(yearBtn).join('')}</div>`;
    tree.innerHTML = html;
    return;
  }
  if (state.tab === 'syl') {
    if (state.level === 0) {''')

# search: on the Years tab, typing 2019 (or 201) finds the matching papers
rep('''    if (!hits) html += `<p class="nomatch">''',
    '''    if (state.tab === 'yr') {
      const ym = YEARS.filter(y => String(y).includes(q));
      if (ym.length) { hits += ym.length; html += `<div class="yr-grid">${ym.map(yearBtn).join('')}</div>`; }
    }
    if (!hits) html += `<p class="nomatch">''')

# ---------- results heading for a year ----------
rep('''  if (!all.length) {
    notes = `<div class="note warn"><b>Never examined.</b>''',
    '''  if (sel && sel.kind === 'year') {
    const y = +sel.key, pl = nesa(y), ml = mgLink(y);
    notes = `<div class="note info">Every question in the ${y} paper, by section.
      ${pl ? `<a href="${pl}" target="_blank" rel="noopener">Open the ${y} paper</a>` : ''}
      ${ml ? ` · <a href="${ml}" target="_blank" rel="noopener">Marking guidelines (PDF)</a>` : ''}</div>`;
  } else if (!all.length) {
    notes = `<div class="note warn"><b>Never examined.</b>''')

# ---------- events ----------
rep("document.getElementById('from').addEventListener('change', e => { state.from = +e.target.value; renderResults(); });",
    '''function syncRange() { document.getElementById('from').value = state.from; document.getElementById('to').value = state.to; }
document.getElementById('from').addEventListener('change', e => {
  state.from = +e.target.value; if (state.to < state.from) state.to = 9999; syncRange(); renderResults(); });
document.getElementById('to').addEventListener('change', e => {
  state.to = +e.target.value; if (state.from > state.to) state.from = 0; syncRange(); renderResults(); });''')

# choosing a paper outside the current range clears the range, so the paper is never hidden
rep("    else pick(act, b.dataset.key, b.dataset.title, b.dataset.sub);",
    "    else { if (act === 'year' && !inRange({y: +b.dataset.key})) { state.from = 0; state.to = 9999; syncRange(); }\n"
    "      pick(act, b.dataset.key, b.dataset.title, b.dataset.sub); }")

# the year lists in the range boxes, built from the data so a new paper appears by itself
rep("  document.getElementById('m-y').textContent = ys[0] + '–' + ys[ys.length - 1];",
    """  document.getElementById('m-y').textContent = ys[0] + '–' + ys[ys.length - 1];
  document.getElementById('from').insertAdjacentHTML('beforeend', ys.map(y => `<option value="${y}">${y}</option>`).join(''));
  document.getElementById('to').insertAdjacentHTML('beforeend', ys.slice().reverse().map(y => `<option value="${y}">${y}</option>`).join(''));""")

P.write_text(s, encoding='utf-8')
print('Year picker added:', P, len(s), 'chars')
