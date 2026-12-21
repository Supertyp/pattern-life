"""Subway-style map of the three language-data journeys, as SVG.

Each stop is a pattern (and links to it); each line is a journey from src/data/journeys.ts.
No lines cross: line 1 runs straight down the middle; line 3 runs beside it on the left where the two
share patterns and branches off to the left otherwise; line 2 has its own branch on the right and joins
the others at the Crate-O stop. Shared stops are capsule-shaped interchanges.
Run with `npm run maps`; the output is committed. If the journeys change, update the stop lists below.

Design rules for journey maps (decided with the site owner, December 2026):
- Vertical layout that scales to the page width: never a sideways scroll.
- Lines never cross. Where journeys visit the same patterns in a row, their lines run side by side
  through a capsule-shaped interchange stop.
- Each map uses its own line colours, different from the other maps'.
- Thick lines, a numbered roundel at the start of each line, and the end stops of each line in bold.
- Every stop (marker and label together) is a link to its pattern; the SVG is inlined in the page.
- Labels never touch a line: wrap them, or move the line, until they are clear. Check with
  `rsvg-convert -w 800 map.svg -o map.png` before committing.
- A legend at the top names every journey and every special stop shape.
"""
import sys

BASE = sys.argv[2] if len(sys.argv) > 2 else '/pattern-life/patterns/'
C1, C2, C3 = '#1F7A5A', '#7A3FA0', '#C27C0E'      # green, plum, ochre
N1 = 'From ELAN recordings to an archived collection'
N2 = 'Joining LDaCA as a postdoc'
N3 = 'Cleaning a legacy text corpus'
INK, PAPER = '#1d1b17', '#ffffff'
W = 830
XL, XC, XR = 265, 450, 560      # line 3 branch, line 1 (straight), line 2 branch
OFF = 14                        # distance between parallel lines
S = 58                          # distance between stops
LINE_W = 10
FONT = 16
WRAP = 22
DL = XC - OFF - XL              # 45-degree diagonal between line 3's branch and the trunk
D2 = XR - XC - OFF              # same for line 2

# Patterns that also appear in the Jupyter notebook area (drawn with square corners).
TRANSFER = {'raw-data-read-only', 'notebooks-in-git', 'pin-the-environment'}
T = {  # pattern id -> short label
    'language-collection-inventory': 'Taking stock of the collection',
    'raw-data-read-only': 'Keeping raw data read-only',
    'elan-file-hygiene': 'Tidying ELAN files',
    'archival-audio-files': 'Archival audio masters',
    'legacy-text-encodings': 'Converting legacy text to Unicode',
    'legacy-text-structure': 'Untangling the text structure',
    'orthography-normalisation': 'Normalising the orthography',
    'analysis-ready-text': 'Analysis-ready texts',
    'consent-and-access-conditions': 'Consent and access conditions',
    'licensing-language-data': 'Choosing licences',
    'describe-collection-in-ro-crate': 'Describing the collection in RO-Crate with Crate-O',
    'archive-with-paradisec': 'Archiving with PARADISEC',
    'reproducible-curation-workflow': 'Curation workflow in code',
    'notebooks-in-git': 'Notebooks in git',
    'choose-a-language-archive': 'Choosing a language archive',
    'doi-for-language-collections': 'Getting a DOI',
    'ldaca-portal-onboarding': 'Onboarding to the LDaCA portal',
    'ldaca-role-skills-profile': 'Skills profile for the role',
    'fair-and-care-principles': 'FAIR and CARE principles',
    'shell-and-git-foundations': 'Shell, Git and GitHub',
    'pin-the-environment': 'Pinning the environment',
    'json-ld-foundations': 'JSON and JSON-LD',
    'ro-crate-foundations': 'Understanding RO-Crate',
    'ldac-profile-and-vocabulary': 'The LDaCA metadata profile',
    'ldaca-platform-stack': 'The LDaCA platform stack',
    'ldaca-access-control': 'LDaCA access control',
    'ldaca-api-in-notebooks': 'The LDaCA API in notebooks',
    'learn-on-a-real-collection': 'Learning on a real collection',
}
TRUNK_START = ['language-collection-inventory', 'raw-data-read-only']            # lines 1 + 3
L1_SPLIT = ['elan-file-hygiene', 'archival-audio-files']
L3_SPLIT = ['legacy-text-encodings', 'legacy-text-structure', 'orthography-normalisation', 'analysis-ready-text']
TRUNK_MID = ['consent-and-access-conditions', 'licensing-language-data']          # lines 1 + 3
HUB = 'describe-collection-in-ro-crate'                                           # all three
L3_END = ['archive-with-paradisec']
L1_END = ['reproducible-curation-workflow', 'notebooks-in-git', 'choose-a-language-archive',
          'doi-for-language-collections', 'ldaca-portal-onboarding']
L2_BEFORE = ['ldaca-role-skills-profile', 'fair-and-care-principles', 'shell-and-git-foundations',
             'pin-the-environment', 'json-ld-foundations', 'ro-crate-foundations', 'ldac-profile-and-vocabulary']
L2_AFTER = ['ldaca-platform-stack', 'ldaca-access-control', 'ldaca-api-in-notebooks', 'learn-on-a-real-collection']
TERMINI = {TRUNK_START[0], L1_END[-1], L2_BEFORE[0], L2_AFTER[-1], L3_END[-1]}

def wrap(text, width=WRAP):
    """One line if short; otherwise two lines split at the space nearest the middle."""
    if len(text) <= width:
        return [text]
    mid = len(text) // 2
    cut = min((i for i, c in enumerate(text) if c == ' '), key=lambda i: abs(i - mid))
    return [text[:cut], text[cut + 1:]]

# ---------------- layout ----------------
LEG_Y = 34
TOP = LEG_Y + 34 * 4 + 64                     # roundels
stops = []        # (id, x_center, y, width_lines, lines_colours, side, label_x)
p1, p2, p3 = [], [], []

# line 1 and line 3 start side by side; line 2 on the right
p3 += [(XC - OFF - 17, TOP), (XC - OFF, TOP + 17)]
p1 += [(XC + 17, TOP), (XC, TOP + 17)]
p2 += [(XR, TOP)]

y = TOP + 70
for pid in TRUNK_START:
    stops.append((pid, [XC - OFF, XC], y, 'left'))
    y += S
y -= S
ya = y + 0.55 * S                              # line 3 leaves the trunk
p3 += [(XC - OFF, ya), (XL, ya + DL)]
yb = ya + DL + 0.55 * S
for i, pid in enumerate(L3_SPLIT):
    stops.append((pid, [XL], yb + i * S, 'left'))
for j, pid in enumerate(L1_SPLIT):              # spread over the same rows
    stops.append((pid, [XC], yb + (0.5 + 2 * j) * S, 'left'))
yc = yb + (len(L3_SPLIT) - 1) * S + 0.55 * S   # line 3 rejoins
p3 += [(XL, yc), (XC - OFF, yc + DL)]
y = yc + DL + 0.55 * S
for pid in TRUNK_MID:
    stops.append((pid, [XC - OFF, XC], y, 'left'))
    y += S
yh = y                                          # the interchange of all three
yj = yh - 0.55 * S - D2                         # line 2 joins
stops.append((HUB, [XC - OFF, XC, XC + OFF], yh, 'left'))
# line 2's first branch, spread from the top to where it joins
n = len(L2_BEFORE)
step = (yj - 0.55 * S - (TOP + 70)) / (n - 1)
for i, pid in enumerate(L2_BEFORE):
    stops.append((pid, [XR], TOP + 70 + i * step, 'right'))
p2 += [(XR, yj), (XC + OFF, yj + D2)]
ye = yh + 0.55 * S                              # everything leaves the interchange
p3 += [(XC - OFF, ye), (XL, ye + DL)]
yp = ye + DL + 0.55 * S
stops.append((L3_END[0], [XL], yp, 'left'))
p3 += [(XL, yp + 22)]
p2 += [(XC + OFF, ye), (XR, ye + D2)]
for i, pid in enumerate(L2_AFTER):
    stops.append((pid, [XR], ye + D2 + 0.55 * S + i * S, 'right'))
p2 += [(XR, ye + D2 + 0.55 * S + (len(L2_AFTER) - 1) * S + 22)]
y1 = yp + 0.75 * S                              # line 1 continues once line 3's diagonal is clear
for i, pid in enumerate(L1_END):
    stops.append((pid, [XC], y1 + i * S, 'left'))
end1 = y1 + (len(L1_END) - 1) * S + 22
p1 += [(XC, end1)]
H = int(end1 + 40)

COLOUR = {XL: C3, XR: C2, XC: C1}

# ---------------- drawing ----------------
out = []
add = out.append
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" class="journey-map" '
    'aria-labelledby="ldMapTitle ldMapDesc" '
    'font-family="\'Inter Tight Variable\', \'Inter Tight\', Inter, system-ui, sans-serif">')
add('<title id="ldMapTitle">Journey map of the language data patterns</title>')
add(f'<desc id="ldMapDesc">A subway-style map with three lines. Line 1, in green: {N1.lower()}. Line 2, in plum: '
    f'{N2.lower()}. Line 3, in ochre: {N3.lower()}. Where journeys share patterns, the lines run side by side '
    'through shared interchange stops; all three meet at describing the collection in RO-Crate with Crate-O. '
    'Each stop links to its pattern.</desc>')
add('<style>.journey-map a .hit{fill:transparent}.journey-map a:hover text,.journey-map a:focus text'
    '{text-decoration:underline}.journey-map a:focus{outline:none}.journey-map a:focus-visible .hit'
    '{fill:rgba(31,122,90,.12)}</style>')
add(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

# legend
add(f'<g font-size="{FONT}" fill="{INK}">')
for r, (col, num, name) in enumerate(((C1, 1, N1), (C2, 2, N2), (C3, 3, N3))):
    ly = LEG_Y + 34 * r
    add(f'<rect x="40" y="{ly - 7}" width="46" height="14" rx="7" fill="{col}"/>')
    add(f'<circle cx="63" cy="{ly}" r="11" fill="{col}"/>')
    add(f'<text x="63" y="{ly + 4.5}" text-anchor="middle" font-size="12" font-weight="700" fill="{PAPER}">{num}</text>')
    add(f'<text x="100" y="{ly + 5}" font-weight="600">{name}</text>')
ly = LEG_Y + 34 * 3
add(f'<rect x="43" y="{ly - 11}" width="40" height="22" rx="11" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
add(f'<text x="100" y="{ly + 5}">Interchange: on more than one journey</text>')
ly += 34
add(f'<rect x="53" y="{ly - 10}" width="20" height="20" rx="3" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
add(f'<text x="100" y="{ly + 5}">Square corners: also in the Jupyter notebook area</text>')
add('</g>')

def path(points, col):
    d = 'M ' + ' L '.join(f'{x:.1f} {yy:.1f}' for x, yy in points)
    add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{LINE_W}" stroke-linecap="round" '
        'stroke-linejoin="round"/>')
path(p2, C2)
path(p1, C1)
path(p3, C3)

for x, col, num in ((XC - OFF - 17, C3, 3), (XC + 17, C1, 1), (XR, C2, 2)):
    add(f'<circle cx="{x}" cy="{TOP}" r="16" fill="{col}"/>')
    add(f'<text x="{x}" y="{TOP + 6}" text-anchor="middle" font-size="17" font-weight="700" fill="{PAPER}">{num}</text>')

def stop(pid, xs, sy, side):
    text = T[pid]
    # labels of line 1's own stops sit in the narrow band between lines 3 and 1
    lines = wrap(text, 15 if xs == [XC] else WRAP)
    transfer = pid in TRANSFER
    multi = len(xs) > 1
    left_edge, right_edge = min(xs) - (14 if multi else 10), max(xs) + (14 if multi else 10)
    tx = left_edge - 14 if side == 'left' else right_edge + 14
    anchor = 'end' if side == 'left' else 'start'
    ty = sy + 5.5 - 9.5 * (len(lines) - 1)
    est = max(len(l) for l in lines) * FONT * 0.55 + 20
    hx = tx - est if side == 'left' else left_edge - 6
    hw = est + (right_edge - left_edge) + 20
    hh = 26 + 19 * (len(lines) - 1)
    add(f'<a href="{BASE}{pid}/" aria-label="{text}">')
    add(f'<rect class="hit" x="{hx:.0f}" y="{sy - hh / 2 - 4:.0f}" width="{hw:.0f}" height="{hh + 8}" rx="6"/>')
    if multi:
        add(f'<rect x="{left_edge}" y="{sy - 12}" width="{right_edge - left_edge}" height="24" '
            f'rx="{3 if transfer else 12}" fill="{PAPER}" stroke="{INK}" stroke-width="4.5"/>')
    elif transfer:
        add(f'<rect x="{xs[0] - 10}" y="{sy - 10}" width="20" height="20" rx="3" fill="{PAPER}" '
            f'stroke="{INK}" stroke-width="4"/>')
    else:
        add(f'<circle cx="{xs[0]}" cy="{sy}" r="9" fill="{PAPER}" stroke="{COLOUR[xs[0]]}" stroke-width="5"/>')
    tsp = ''.join(f'<tspan x="{tx:.1f}"{"" if k == 0 else " dy=\"19\""}>{l}</tspan>' for k, l in enumerate(lines))
    add(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-size="{FONT}" '
        f'font-weight="{"700" if pid in TERMINI else "500"}" fill="{INK}">{tsp}</text>')
    add('</a>')

for s in stops:
    stop(*s)

add('</svg>')
open(sys.argv[1], 'w').write('\n'.join(out))
print('wrote', sys.argv[1], W, 'x', H)
