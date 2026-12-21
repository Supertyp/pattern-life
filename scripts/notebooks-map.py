"""Subway-style map of the two notebook journeys, as SVG.

Each stop is a pattern (and links to it); each line is a journey from src/data/journeys.ts.
Where both journeys visit the same patterns in a row, the two lines run side by side through
capsule-shaped interchange stops. Run with `npm run maps`; the output is committed.
If you change those journeys, update SECTIONS below and run it again.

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
A_COL, B_COL = '#D4572A', '#2160A8'   # vermilion (researcher), blue (RSE)
A_NAME = 'Exploring your own dataset with notebooks'
B_NAME = 'Harvesting data from APIs with notebooks'
INK, PAPER = '#1d1b17', '#ffffff'
W = 760
XC = 380                   # trunk (shared stretch) centre
XA, XB = 295, 465          # branch columns: line 1 left, line 2 right
OFF = 7                    # half the distance between the parallel lines on the trunk
S = 58                     # vertical distance between stops
LINE_W = 10
FONT = 15
WRAP = 24

# The route, top to bottom. 'split' sections give each journey its own branch;
# 'trunk' sections are patterns that both journeys visit in a row.
SECTIONS = [
    ('split', [('notebook-project-layout', 'Laying out the project'),
               ('raw-data-read-only', 'Keeping raw data read-only')],
              [('api-keys-out-of-notebooks', 'API keys out of notebooks'),
               ('polite-api-harvesting', 'Harvesting politely'),
               ('resumable-api-harvests', 'Resumable harvests')]),
    ('trunk', [('data-provenance-notes', 'Data provenance notes')]),
    ('split', [('sensitive-data-in-notebooks', 'Sensitive data in notebooks'),
               ('notebook-as-narrative', 'The notebook as a narrative'),
               ('sample-before-full-run', 'Sample before the full run'),
               ('restart-and-run-all', 'Restart and run all')],
              [('functions-out-of-notebooks', 'Functions out of notebooks'),
               ('parameterised-notebooks', 'Parameterised notebooks')]),
    ('trunk', [('pin-the-environment', 'Pinning the environment'),
               ('notebooks-in-git', 'Notebooks in git')]),
    ('split', [],
              [('test-notebooks-in-ci', 'Testing notebooks automatically')]),
    ('trunk', [('binder-ready-repository', 'A Binder-ready repository'),
               ('archive-on-zenodo', 'Archiving on Zenodo')]),
]
D = XB - (XC + OFF)        # 45-degree diagonals between trunk and branches

first_a, first_b = SECTIONS[0][1][0][0], SECTIONS[0][2][0][0]
last_stop = SECTIONS[-1][1][-1][0]
TERMINI = {first_a, first_b, last_stop}

out = []
add = out.append

def wrap(text):
    if len(text) <= WRAP:
        return [text]
    mid = len(text) // 2
    cut = min((i for i, c in enumerate(text) if c == ' '), key=lambda i: abs(i - mid))
    return [text[:cut], text[cut + 1:]]

# ---- Layout pass: line paths and stop positions ----
LEG_Y = 34
Y0 = LEG_Y + 34 * 2 + 100
pa, pb = [(XA, Y0 - 42)], [(XB, Y0 - 42)]     # path points, starting at the roundels
stops = []                                     # (pid, text, x, y, kind, side)
y = Y0
on_trunk = False
for i, sec in enumerate(SECTIONS):
    if sec[0] == 'split':
        left, right = sec[1], sec[2]
        n = max(len(left), len(right))
        if on_trunk:   # leave the trunk diagonally
            if left:
                pa += [(XC - OFF, y), (XA, y + D)]
            if right:
                pb += [(XC + OFF, y), (XB, y + D)]
            y += D + 0.55 * S
        span = (n - 1) * S
        for side, items, x in (('left', left, XA), ('right', right, XB)):
            k = len(items)
            for j, (pid, text) in enumerate(items):
                if i == 0 or k == n:
                    sy = y + j * S
                else:      # spread fewer stops evenly over the section
                    sy = y + span * (j + 1) / (k + 1) if n > 1 else y
                stops.append((pid, text, x, sy, 'a' if side == 'left' else 'b', side))
        y += span + 0.55 * S
        # join the trunk diagonally
        if left or not on_trunk:
            pa += [(XA, y), (XC - OFF, y + D)]
        if right or not on_trunk:
            pb += [(XB, y), (XC + OFF, y + D)]
        y += D + 0.55 * S
        on_trunk = True
    else:
        for j, (pid, text) in enumerate(sec[1]):
            stops.append((pid, text, XC, y, 'hub', 'right'))
            if j < len(sec[1]) - 1:
                y += S
        y += 0.55 * S
end_y = y - 0.55 * S + 22
pa.append((XC - OFF, end_y))
pb.append((XC + OFF, end_y))
H = int(end_y + 40)

# ---- Drawing ----
add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" class="journey-map" '
    'aria-labelledby="nbMapTitle nbMapDesc" '
    'font-family="\'Inter Tight Variable\', \'Inter Tight\', Inter, system-ui, sans-serif">')
add('<title id="nbMapTitle">Journey map of the Jupyter notebook patterns</title>')
add(f'<desc id="nbMapDesc">A subway-style map. Line 1, in vermilion: {A_NAME.lower()}. Line 2, in blue: '
    f'{B_NAME.lower()}. Where both journeys use the same patterns, the lines run side by side through shared '
    'interchange stops. Each stop links to its pattern.</desc>')
add('<style>.journey-map a .hit{fill:transparent}.journey-map a:hover text,.journey-map a:focus text'
    '{text-decoration:underline}.journey-map a:focus{outline:none}.journey-map a:focus-visible .hit'
    '{fill:rgba(33,96,168,.12)}</style>')
add(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')

# Legend
add(f'<g font-size="{FONT}" fill="{INK}">')
for r, (col, n, text) in enumerate(((A_COL, 1, A_NAME), (B_COL, 2, B_NAME))):
    ly = LEG_Y + 34 * r
    add(f'<rect x="40" y="{ly - 7}" width="46" height="14" rx="7" fill="{col}"/>')
    add(f'<circle cx="63" cy="{ly}" r="11" fill="{col}"/>')
    add(f'<text x="63" y="{ly + 4.5}" text-anchor="middle" font-size="12" font-weight="700" fill="{PAPER}">{n}</text>')
    add(f'<text x="100" y="{ly + 5}" font-weight="600">{text}</text>')
ly = LEG_Y + 68
add(f'<rect x="43" y="{ly - 11}" width="40" height="22" rx="11" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
add(f'<text x="100" y="{ly + 5}">Interchange: on both journeys, where the lines run side by side</text>')
add('</g>')

def path(points, col):
    d = 'M ' + ' L '.join(f'{x:.1f} {yy:.1f}' for x, yy in points)
    add(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{LINE_W}" stroke-linecap="round" '
        'stroke-linejoin="round"/>')
path(pa, A_COL)
path(pb, B_COL)

for x, col, n in ((XA, A_COL, 1), (XB, B_COL, 2)):
    add(f'<circle cx="{x}" cy="{Y0 - 42}" r="17" fill="{col}"/>')
    add(f'<text x="{x}" y="{Y0 - 36}" text-anchor="middle" font-size="18" font-weight="700" fill="{PAPER}">{n}</text>')

def stop(pid, text, x, sy, kind, side):
    lines = wrap(text)
    bold = pid in TERMINI
    hub = kind == 'hub'
    gap = 34 if hub else 22
    tx = x - gap if side == 'left' else x + gap
    anchor = 'end' if side == 'left' else 'start'
    ty = sy + 5 - 9 * (len(lines) - 1)
    est = max(len(l) for l in lines) * FONT * 0.56 + gap + 16
    hx = x - est if side == 'left' else x - 22
    hh = 24 + 18 * (len(lines) - 1)
    add(f'<a href="{BASE}{pid}/" aria-label="{text}">')
    add(f'<rect class="hit" x="{hx:.0f}" y="{sy - hh / 2 - 4:.0f}" width="{est:.0f}" height="{hh + 8}" rx="6"/>')
    if hub:
        add(f'<rect x="{x - 21}" y="{sy - 12}" width="42" height="24" rx="12" fill="{PAPER}" '
            f'stroke="{INK}" stroke-width="4.5"/>')
    else:
        col = A_COL if kind == 'a' else B_COL
        add(f'<circle cx="{x}" cy="{sy}" r="9" fill="{PAPER}" stroke="{col}" stroke-width="5"/>')
    tsp = ''.join(f'<tspan x="{tx:.1f}"{"" if k == 0 else " dy=\"18\""}>{l}</tspan>' for k, l in enumerate(lines))
    add(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-size="{FONT}" '
        f'font-weight="{"700" if bold else "500"}" fill="{INK}">{tsp}</text>')
    add('</a>')

for s in stops:
    stop(*s)

add('</svg>')
open(sys.argv[1], 'w').write('\n'.join(out))
print('wrote', sys.argv[1], W, 'x', H)
