"""Subway-style map of the two language-data journeys, as SVG.

Each stop is a pattern (and links to it); each line is a journey from src/data/journeys.ts.
Run with `npm run maps`. The output is committed, so the site build doesn't need Python.
If you change those journeys, update the stop lists below and run it again.
"""
import sys

BASE = sys.argv[2] if len(sys.argv) > 2 else '/pattern-life/patterns/'
A_COL, B_COL = '#1F7A5A', '#7A3FA0'
INK, MUTED, PAPER = '#1d1b17', '#5f5a50', '#ffffff'
W = 760
XA, XB = 270, 490          # left and right columns
XC = (XA + XB) / 2         # interchange column
D = XB - XC                # 45-degree diagonal: dx == dy == D
S = 58                     # vertical distance between stops
LINE_W = 11
FONT = 15
WRAP = 24                  # wrap labels longer than this onto two lines

A_BEFORE = [
    ('language-collection-inventory', 'Taking stock of the collection', False),
    ('raw-data-read-only', 'Keeping raw data read-only', True),
    ('elan-file-hygiene', 'Tidying ELAN files', False),
    ('archival-audio-files', 'Archival audio masters', False),
    ('consent-and-access-conditions', 'Consent and access conditions', False),
    ('licensing-language-data', 'Choosing licences', False),
]
A_DIAG = ('reproducible-curation-workflow', 'Curation workflow in code', False)
A_AFTER = [
    ('notebooks-in-git', 'Notebooks in git', True),
    ('choose-a-language-archive', 'Choosing a language archive', False),
    ('doi-for-language-collections', 'Getting a DOI', False),
    ('ldaca-portal-onboarding', 'Onboarding to the LDaCA portal', False),
]
B_BEFORE = [
    ('ldaca-role-skills-profile', 'Skills profile for the role', False),
    ('fair-and-care-principles', 'FAIR and CARE principles', False),
    ('shell-and-git-foundations', 'Shell, Git and GitHub', False),
    ('pin-the-environment', 'Pinning the environment', True),
    ('json-ld-foundations', 'JSON and JSON-LD', False),
    ('ro-crate-foundations', 'Understanding RO-Crate', False),
]
B_DIAG_IN = ('ldac-profile-and-vocabulary', 'The LDaCA metadata profile', False)
B_DIAG_OUT = ('ldaca-platform-stack', 'The LDaCA platform stack', False)
B_AFTER = [
    ('ldaca-access-control', 'LDaCA access control', False),
    ('ldaca-api-in-notebooks', 'The LDaCA API in notebooks', False),
    ('learn-on-a-real-collection', 'Learning on a real collection', False),
]
HUB = ('describe-collection-in-ro-crate', 'Describing the collection in RO-Crate with Crate-O')
TERMINI = {A_BEFORE[0][0], A_AFTER[-1][0], B_BEFORE[0][0], B_AFTER[-1][0]}

out = []
add = out.append

def wrap(text):
    if len(text) <= WRAP:
        return [text]
    mid = len(text) // 2
    spaces = [i for i, c in enumerate(text) if c == ' ']
    cut = min(spaces, key=lambda i: abs(i - mid))
    return [text[:cut], text[cut + 1:]]

# ---- Legend (top) ----
LEG_Y = 34
def legend():
    y = LEG_Y
    rows = [
        ('line', A_COL, '1', 'From ELAN recordings to an archived collection'),
        ('line', B_COL, '2', 'Joining LDaCA as a postdoc'),
        ('transfer', None, None, 'Transfer: pattern from the Jupyter notebook area'),
        ('hub', None, None, 'Interchange: on both journeys'),
    ]
    add(f'<g font-size="{FONT}" fill="{INK}">')
    for kind, col, n, text in rows:
        x = 40
        if kind == 'line':
            add(f'<rect x="{x}" y="{y - 7}" width="46" height="14" rx="7" fill="{col}"/>')
            add(f'<circle cx="{x + 23}" cy="{y}" r="11" fill="{col}"/>')
            add(f'<text x="{x + 23}" y="{y + 4.5}" text-anchor="middle" font-size="12" font-weight="700" '
                f'fill="{PAPER}">{n}</text>')
            add(f'<text x="{x + 60}" y="{y + 5}" font-weight="600">{text}</text>')
        elif kind == 'transfer':
            add(f'<rect x="{x + 13}" y="{y - 10}" width="20" height="20" rx="4" fill="{PAPER}" '
                f'stroke="{INK}" stroke-width="4"/>')
            add(f'<text x="{x + 60}" y="{y + 5}">{text}</text>')
        else:
            add(f'<circle cx="{x + 23}" cy="{y}" r="13" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
            add(f'<circle cx="{x + 23}" cy="{y}" r="4" fill="{INK}"/>')
            add(f'<text x="{x + 60}" y="{y + 5}">{text}</text>')
        y += 34
    add('</g>')
    return y

legend_end = LEG_Y + 34 * 4

# ---- Geometry ----
Y0 = legend_end + 60                         # first stop
ys_before = [Y0 + S * i for i in range(len(A_BEFORE))]
yd1 = ys_before[-1] + S * 0.75               # inbound diagonals start
yh = yd1 + D                                 # interchange
yd2 = yh + D                                 # outbound diagonals end
ys_after = [yd2 + S * 0.75 + S * i for i in range(len(A_AFTER))]
H = int(ys_after[-1] + 50)

add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" class="journey-map" '
    f'aria-labelledby="mapTitle mapDesc" font-family="\'Inter Tight Variable\', \'Inter Tight\', Inter, system-ui, sans-serif">')
add('<title id="mapTitle">Journey map of the language data patterns</title>')
add('<desc id="mapDesc">A subway-style map. Line 1, in green, runs from raw ELAN recordings to an archived '
    'collection; line 2, in plum, covers joining LDaCA as a postdoc. The lines cross at the pattern on describing '
    'a collection in RO-Crate with Crate-O. Each stop links to its pattern.</desc>')
add('<style>.journey-map a .hit{fill:transparent}.journey-map a:hover text,.journey-map a:focus text'
    '{text-decoration:underline}.journey-map a:focus{outline:none}.journey-map a:focus-visible .hit'
    '{fill:rgba(31,122,90,.12)}</style>')
add(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
legend()

# ---- Lines: A starts left, crosses to the right; B starts right, crosses to the left ----
def path(points, col):
    d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in points)
    add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{LINE_W}" stroke-linecap="round" '
        'stroke-linejoin="round"/>')

top = Y0 - 42
path([(XA, top), (XA, yd1), (XC, yh), (XB, yd2), (XB, ys_after[-1] + 22)], A_COL)
path([(XB, top), (XB, yd1), (XC, yh), (XA, yd2), (XA, ys_after[len(B_AFTER) - 1] + 22)], B_COL)

def roundel(x, y, col, n):
    add(f'<circle cx="{x}" cy="{y}" r="17" fill="{col}"/>')
    add(f'<text x="{x}" y="{y + 6}" text-anchor="middle" font-size="18" font-weight="700" fill="{PAPER}">{n}</text>')
roundel(XA, top, A_COL, 1)
roundel(XB, top, B_COL, 2)

# ---- Stops ----
def marker(x, y, col, borrowed, hub=False):
    if hub:
        add(f'<circle cx="{x}" cy="{y}" r="17" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>')
        add(f'<circle cx="{x}" cy="{y}" r="5" fill="{INK}"/>')
    elif borrowed:
        add(f'<rect x="{x - 10}" y="{y - 10}" width="20" height="20" rx="4" fill="{PAPER}" '
            f'stroke="{INK}" stroke-width="4"/>')
    else:
        add(f'<circle cx="{x}" cy="{y}" r="9" fill="{PAPER}" stroke="{col}" stroke-width="5"/>')

def stop(pid, text, x, y, col, borrowed, side, hub=False):
    """side: 'left' or 'right' of the marker. The marker and label form one link."""
    lines = wrap(text)
    bold = hub or pid in TERMINI
    gap = 30 if hub else 22
    tx = x - gap if side == 'left' else x + gap
    anchor = 'end' if side == 'left' else 'start'
    ty = y + 5 - 9 * (len(lines) - 1)
    est = max(len(l) for l in lines) * FONT * 0.56 + gap + 14     # hit area width
    hx = x - est if side == 'left' else x - 14
    hh = 22 + 18 * (len(lines) - 1)
    add(f'<a href="{BASE}{pid}/" aria-label="{text}">')
    add(f'<rect class="hit" x="{hx:.0f}" y="{y - hh / 2 - 4:.0f}" width="{est:.0f}" height="{hh + 8}" rx="6"/>')
    marker(x, y, col, borrowed, hub)
    tsp = ''.join(f'<tspan x="{tx:.1f}"{"" if i == 0 else " dy=\"18\""}>{l}</tspan>' for i, l in enumerate(lines))
    add(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-size="{FONT}" '
        f'font-weight="{"700" if bold else "500"}" fill="{INK}">{tsp}</text>')
    add('</a>')

for y, (pid, t, b) in zip(ys_before, A_BEFORE):
    stop(pid, t, XA, y, A_COL, b, 'left')
for y, (pid, t, b) in zip(ys_before, B_BEFORE):
    stop(pid, t, XB, y, B_COL, b, 'right')
# diagonal stops, labelled outward
stop(B_DIAG_IN[0], B_DIAG_IN[1], XC + D / 2, yh - D / 2, B_COL, False, 'right')
stop(A_DIAG[0], A_DIAG[1], XC + D / 2, yh + D / 2, A_COL, False, 'right')
stop(B_DIAG_OUT[0], B_DIAG_OUT[1], XC - D / 2, yh + D / 2, B_COL, False, 'left')
stop(HUB[0], HUB[1], XC, yh, INK, False, 'right', hub=True)
for y, (pid, t, b) in zip(ys_after, A_AFTER):
    stop(pid, t, XB, y, A_COL, b, 'right')
for y, (pid, t, b) in zip(ys_after, B_AFTER):
    stop(pid, t, XA, y, B_COL, b, 'left')

add('</svg>')
open(sys.argv[1], 'w').write('\n'.join(out))
print('wrote', sys.argv[1], W, 'x', H)
