"""AT 1 Review page panels (Assessment > Assessment Tasks > AT 1 Review), December 2026.

Self-contained embeds for Google Sites (Insert > Embed > Embed code, paste the whole file):
  at1-cycles.html    flow chart: the three reflection cycles and which files to open in each
  at1-examples.html  heading + one card per cohort example, sitting above the row of Drive previews
  at1-kit.html       heading + self-marking path + one card per marking-kit file, above the second row

9 Dec 2026: the page now uses only at1-examples-heading.html and at1-kit-heading.html (a heading plus a button for each
PDF; the Drive previews were removed the same day). The fuller card versions are kept here in case they are wanted again.

Each is drawn 529 px wide (the width of a row of three Drive previews, 167 px each with 14 px gaps)
and zooms to fit the embed, so the cards line up with the previews below them.
Run: python3 build.py  (needs ../icons.py)
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from icons import ICON

W = 529
CSS = """<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;700;800&display=swap" rel="stylesheet"><style>
*{box-sizing:border-box}html,body{margin:0;background:#fff}body{font-family:Manrope,Arial,sans-serif;color:#0b1330;font-size:12px;line-height:1.38}
#p{width:%dpx;padding:2px 0}
.ic{display:inline-flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:8px;background:#1c3fb0;flex:none}
.ic svg{width:19px;height:19px}.ic.s{width:22px;height:22px;border-radius:6px}.ic.s svg{width:14px;height:14px}
.hd{display:flex;gap:10px;align-items:center;border-bottom:3px solid #ffd24a;padding-bottom:7px;margin-bottom:9px}
.hd .ic{width:40px;height:40px;border-radius:10px}.hd .ic svg{width:25px;height:25px}
.hd b{display:block;font-size:17px;font-weight:800;color:#1c3fb0;letter-spacing:.01em;line-height:1.15}
.hd div span{display:block;font-size:11.5px;font-weight:600;color:#3b4663;line-height:1.3;margin-top:2px}
.row{display:grid;grid-template-columns:167px 167px 167px;gap:14px}
.card{border:1px solid #c9d2e4;border-top:5px solid #1c3fb0;border-radius:9px;padding:8px 9px 9px;background:#fff;display:flex;flex-direction:column}
.card h3{margin:0;font-size:14px;font-weight:800;color:#0b1330;display:flex;align-items:center;gap:7px;line-height:1.15}
.pill{display:inline-block;font-size:10px;font-weight:800;color:#1c3fb0;background:#e8edfb;border-radius:20px;padding:2px 8px;margin:6px 0 5px;letter-spacing:.02em}
.lab{font-size:9.5px;font-weight:800;letter-spacing:.09em;text-transform:uppercase;color:#5a6580;margin:6px 0 3px}
ul{margin:0;padding:0;list-style:none}li{position:relative;padding-left:15px;margin:0 0 4px;font-size:11px;font-weight:600;line-height:1.32}
li:before{content:"";position:absolute;left:1px;top:3px;width:9px;height:5px;border-left:2px solid #1c8a4a;border-bottom:2px solid #1c8a4a;transform:rotate(-45deg)}
.look{margin-top:auto;background:#fff8d9;border:1px solid #f1d77a;border-radius:7px;padding:6px 7px;font-size:10.8px;font-weight:600;line-height:1.32}
.look b{display:flex;align-items:center;gap:5px;font-size:9.5px;font-weight:800;letter-spacing:.09em;text-transform:uppercase;color:#8a6400;margin-bottom:2px}
.look b svg{width:13px;height:13px}
.down{text-align:center;font-size:10px;font-weight:800;color:#5a6580;margin-top:6px;letter-spacing:.06em;text-transform:uppercase}
.down:after{content:" \\2193"}
/* flow chart */
.flow{display:grid;grid-template-columns:1fr 14px 1fr 14px 1fr;align-items:stretch}
.arr{display:flex;align-items:center;justify-content:center}.arr svg{width:14px;height:22px}
.st{border:1px solid #c9d2e4;border-radius:10px;overflow:hidden;display:flex;flex-direction:column;background:#fff}
.st .top{background:#1c3fb0;color:#fff;padding:7px 8px;display:flex;align-items:center;gap:7px}
.st .top .ic{background:#fff2;}
.st .top i{font-style:normal;display:block;font-size:9.5px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;color:#ffd24a}
.st .top b{display:block;font-size:13.5px;font-weight:800;line-height:1.1}
.st .bd{padding:7px 8px 8px;display:flex;flex-direction:column;gap:5px;flex:1}
.st p{margin:0;font-size:11px;font-weight:600;line-height:1.32}
.have{font-size:10.5px;color:#3b4663;font-weight:600}.have em{font-style:normal;font-weight:800;color:#0b1330}
.open{margin-top:auto;border-top:1px dashed #c9d2e4;padding-top:6px}
.chip{display:flex;align-items:center;gap:6px;font-size:10.8px;font-weight:700;margin-top:4px;line-height:1.2}
.chip .tg{font-size:8.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;border-radius:4px;padding:1px 4px;color:#fff;background:#1c3fb0}
.chip .tg.k{background:#0e8a8a}.chip .tg.e{background:#7c3aed}
.none{font-size:10.8px;font-weight:700;color:#5a6580;margin-top:4px}
.foot{display:flex;gap:14px;justify-content:center;margin-top:8px;font-size:10.5px;font-weight:700;color:#3b4663}
.foot span{display:flex;align-items:center;gap:5px}.foot s{display:inline-block;width:10px;height:10px;border-radius:2px;text-decoration:none}
/* self-marking path */
.path{display:flex;margin:0 0 10px}
.ps{flex:1;position:relative;background:#e8edfb;padding:6px 6px 6px 15px;font-size:10.3px;font-weight:700;line-height:1.25;clip-path:polygon(0 0,calc(100%% - 9px) 0,100%% 50%%,calc(100%% - 9px) 100%%,0 100%%,9px 50%%);margin-right:-5px}
.ps:first-child{clip-path:polygon(0 0,calc(100%% - 9px) 0,100%% 50%%,calc(100%% - 9px) 100%%,0 100%%);padding-left:8px;border-radius:7px 0 0 7px}
.ps:nth-child(even){background:#d4ddf7}.ps:last-child{background:#ffd24a;clip-path:none;border-radius:0 7px 7px 0;margin-right:0}
.ps b{display:block;font-size:9px;font-weight:800;letter-spacing:.09em;text-transform:uppercase;color:#1c3fb0}
.ps:last-child b{color:#6b4d00}
li.np{padding-left:0}li.np:before{display:none}
.meta{font-size:10px;font-weight:700;color:#5a6580;margin:4px 0 2px}
.when{display:inline-block;font-size:9.5px;font-weight:800;color:#fff;background:#0e8a8a;border-radius:4px;padding:1px 6px;margin-right:3px}
</style>""" % W
ZOOM = "<script>function z(){document.getElementById('p').style.zoom=innerWidth/%d}addEventListener('resize',z);z()</script>" % W

def icon(k, cls=''):
    return '<span class="ic %s">%s</span>' % (cls, ICON[k])

ARROW = '<svg viewBox="0 0 14 22"><path d="M2 3l9 8-9 8" fill="none" stroke="#1c3fb0" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
EYE = '<svg viewBox="0 0 24 24" fill="none" stroke="#8a6400" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M16 16l5 5"/></svg>'

def page(body):
    return '<!DOCTYPE html><meta charset="utf-8">' + CSS + '<div id="p">' + body + '</div>' + ZOOM

def chip(tag, cls, name):
    return '<div class="chip"><span class="tg %s">%s</span>%s</div>' % (cls, tag, name)

# ---------- 1. the three cycles ----------
CYCLES = [
    ('Cycle 1', 'The beforehand', 'Write',
     'Reflect on the task from memory and predict your mark range. Submit the Cycle 1 form.',
     'nothing yet', None),
    ('Cycle 2', 'The in-between', 'Worksheet',
     'Read your script and the marker&rsquo;s comments. Place yourself on the criteria. Submit the Cycle 2 form.',
     'your extended response script',
     [chip('Kit', 'k', 'Marking Criteria')]),
    ('Cycle 3', 'Afterwards', 'Practice',
     'Compare your result with your predictions, then set your next steps. Submit the Cycle 3 form.',
     'your full script and feedback sheet',
     [chip('Essays', 'e', 'Examples 1, 2 and 3'), chip('Kit', 'k', 'Answers Could Include'), chip('Kit', 'k', 'Notes from Marking Centre')]),
]

def cycles():
    parts = []
    for i, (n, t, ic, do, have, files) in enumerate(CYCLES):
        if i: parts.append('<div class="arr">%s</div>' % ARROW)
        opn = ''.join(files) if files else '<div class="none">No files yet &ndash; answer honestly first</div>'
        parts.append('<div class="st"><div class="top">%s<div><i>%s</i><b>%s</b></div></div><div class="bd"><p>%s</p>'
                     '<div class="have">You have: <em>%s</em></div><div class="open"><div class="lab" style="margin:0">Open from this page</div>%s</div></div></div>'
                     % (icon(ic), n, t, do, have, opn))
    head = ('<div class="hd">%s<div><b>Your path through the review</b><span>Three cycles, one form each. '
            'The files below are for Cycles 2 and 3.</span></div></div>' % icon('Tool'))
    foot = ('<div class="foot"><span><s style="background:#7c3aed"></s>Example essays &ndash; first row below</span>'
            '<span><s style="background:#0e8a8a"></s>Marking kit &ndash; second row below</span></div>')
    return page(head + '<div class="flow">' + ''.join(parts) + '</div>' + foot)

# ---------- 2. cohort example essays ----------
EXAMPLES = [
    ('Example 1', 'China &middot; Bangladesh', [
        'Separates growth from development in the introduction, then judges with Gini, HDI and poverty data',
        'Names and dates strategies for both economies: Open Door Policy (1978), export processing zones (1980), the girls&rsquo; school stipend (1994)',
        'Draws a Lorenz curve and a subsidy diagram, and explains what each shows',
     ], 'How most paragraphs end with a verdict (&ldquo;partially effective&rdquo;) and a cost, such as China&rsquo;s rising Gini.'),
    ('Example 2', 'China &middot; Cambodia', [
        'Gives both economies similar depth, in clear, legible writing',
        'Traces strategies through to living standards, e.g. the China&ndash;Swiss FTA &rarr; cheaper medicines &rarr; wider access to healthcare',
        'Uses domestic strategies (social protection, Made in China 2025) as well as trade and FDI, and concedes costs such as Cambodia&rsquo;s debt to China',
     ], 'The strategy &rarr; mechanism &rarr; living standards chain. Then ask: where is the verdict for each economy?'),
    ('Example 3', 'China &middot; Bangladesh', [
        'States a thesis in the first paragraph (effective for growth, uneven for development) and returns to it at the end',
        'Organised by measure: growth, income distribution, HDI, sustainability, comparing both economies in each',
        'Attributes its data (World Bank, UNDP, Our World in Data) and draws a Lorenz curve with Australia as a benchmark',
     ], 'How the conclusion separates &ldquo;extremely effective&rdquo; for growth from &ldquo;marginally effective&rdquo; for development.'),
]

def examples():
    head = ('<div class="hd">%s<div><b>Example responses from our cohort</b><span>Three AT 1 responses from this class, shared without names. '
            'Read them in Cycle 3 with the Marking Criteria beside you.</span></div></div>' % icon('Read'))
    cards = []
    for name, econ, good, look in EXAMPLES:
        cards.append('<div class="card" style="border-top-color:#7c3aed"><h3>%s%s</h3><span class="pill" style="color:#7c3aed;background:#f1eafe">%s</span>'
                     '<div class="lab">Does well</div><ul>%s</ul><div class="look"><b>%sRead it for</b>%s</div></div>'
                     % ('<span class="ic s" style="background:#7c3aed">%s</span>' % ICON['Write'],
                        name, econ, ''.join('<li>%s</li>' % g for g in good), EYE, look))
    return page(head + '<div class="row">' + ''.join(cards) + '</div><div class="down">Open each response</div>')

# ---------- 3. marking kit ----------
PATH = [('Step 1', 'Pick your mark range'), ('Step 2', 'Tick each element row'), ('Step 3', 'Check data and caps'),
        ('Step 4', 'Compare with the examples'), ('Step 5', 'Choose one next step')]
KIT = [
    ('Marking Criteria', 'Worksheet', '2 pages', ['Cycle 2', 'Cycle 3'],
     'Your Response Feedback sheet, blank: mark ranges, seven elements, data indicators and automatic caps.',
     'Find the mark range that fits, then aim for the row above yours.'),
    ('Answers Could Include', 'Notes', '2 pages', ['Cycle 3'],
     'What a response to this question could include, for any two economies. A guide, not a checklist.',
     'Highlight what you covered and find one strategy or measure you missed.'),
    ('Notes from the Marking Centre', 'Discuss', '4 pages', ['Cycle 3'],
     'What markers saw across the cohort, with weaker and stronger extracts and a checklist for next time.',
     'Pick one item from the checklist as your next step.'),
]

def kit():
    head = ('<div class="hd">%s<div><b>Marking kit</b><span>The tools markers used. Use them to mark your own response, '
            'in this order.</span></div></div>' % '<span class="ic" style="background:#0e8a8a">%s</span>' % ICON['Worksheet'])
    path = '<div class="path">' + ''.join('<div class="ps"><b>%s</b>%s</div>' % s for s in PATH) + '</div>'
    cards = []
    for name, ic, pages, when, what, use in KIT:
        cards.append('<div class="card" style="border-top-color:#0e8a8a"><h3><span class="ic s" style="background:#0e8a8a">%s</span>%s</h3>'
                     '<div class="meta">%s%s</div><ul style="margin-top:3px"><li class="np">%s</li></ul>'
                     '<div class="look"><b>%sHow to use it</b>%s</div></div>'
                     % (ICON[ic], name, ''.join('<span class="when">%s</span>' % w for w in when), pages, what, EYE, use))
    return page(head + path + '<div class="row">' + ''.join(cards) + '</div><div class="down">Open each file</div>')

# ---------- headings only (9 Dec 2026: teacher asked to restrain the page to headings) ----------
HCSS = """<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;700;800&display=swap" rel="stylesheet"><style>
*{box-sizing:border-box}html,body{margin:0;background:#fff}body{font-family:Manrope,Arial,sans-serif;color:#0b1330}
#p{width:529px;padding:2px 0}
.hd{display:flex;gap:10px;align-items:center;border-bottom:3px solid #ffd24a;padding-bottom:7px;margin-bottom:8px}
.ic{display:flex;align-items:center;justify-content:center;width:40px;height:40px;border-radius:10px;flex:none}.ic svg{width:25px;height:25px}
.hd b{font-size:19px;font-weight:800;letter-spacing:.01em}
.row{display:grid;grid-template-columns:167px 167px 167px;gap:14px}
.row a{font-size:13px;font-weight:800;line-height:1.2;padding:7px 10px;border-radius:9px;display:flex;align-items:center;gap:8px;min-height:48px;color:#fff;text-decoration:none;box-shadow:0 2px 0 rgba(11,19,48,.18);transition:transform .12s,box-shadow .12s,filter .12s}
.row a:hover{transform:translateY(-1px);box-shadow:0 4px 8px rgba(11,19,48,.22);filter:brightness(1.08)}
.row a span{flex:1}.row a svg{width:16px;height:16px;flex:none}
.row a i{display:block;font-style:normal;font-size:9.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;opacity:.85;margin-top:2px}
</style>"""
OPEN = '<svg viewBox="0 0 24 24" fill="none" stroke="#ffd24a" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>'
DRIVE = 'https://drive.google.com/file/d/%s/view'


def headings(title, icon_key, colour, labels):
    """labels: (title, Drive file id, page count). Each becomes a button that opens the PDF in a new tab."""
    btns = ''.join('<a href="%s" target="_blank" rel="noopener" style="background:%s"><span>%s<i>PDF &middot; %s</i></span>%s</a>'
                   % (DRIVE % fid, colour, l, pages, OPEN) for l, fid, pages in labels)
    # three files line up in 167 px columns; any other number shares the 529 px width equally
    grid = '' if len(labels) == 3 else ' style="grid-template-columns:repeat(%d,1fr);gap:10px"' % len(labels)
    return ('<!DOCTYPE html><meta charset="utf-8">' + HCSS + '<div id="p"><div class="hd"><span class="ic" style="background:%s">%s</span><b style="color:%s">%s</b></div><div class="row"%s>%s</div></div>'
            % (colour, ICON[icon_key], colour, title, grid, btns) + ZOOM)

def examples_head():
    return headings('Example responses from our cohort', 'Read', '#7c3aed', [
        ('Example 1', '1e3L6cZrL0rhZlB0Xd01IHDbY1N0QL_qg', '7 pages'),
        ('Example 2', '1tOqTatNqorTxVBoLwQ9gVUeHceOii4CI', '5 pages'),
        ('Example 3', '1Cok23KmFK2sZy_RTotOH10dHvXAntqNA', '7 pages')])

def kit_head():
    return headings('Marking kit', 'Worksheet', '#0e8a8a', [
        ('Marking Criteria', '1iucsZ6E0eXhJJKe1PNvEf0YErrFol3B4', '1 page'),
        ('Response Feedback', '1H4C719kn36R6H17vbn9i3PaYJvQL7Xyz', '2 pages'),
        ('Answers Could Include', '1JVL2NC9mcu8HlddOa4pRVaathlRS3xb0', '2 pages'),
        ('Notes from the Marking Centre', '1MVq7c8EgChymUvuYRokXqxe34iI3OjwR', '4 pages')])

if __name__ == '__main__':
    for fn, f in [('at1-cycles.html', cycles), ('at1-examples.html', examples), ('at1-kit.html', kit), ('at1-examples-heading.html', examples_head), ('at1-kit-heading.html', kit_head)]:
        open(os.path.join(HERE, fn), 'w').write(f())
        print('wrote', fn)
