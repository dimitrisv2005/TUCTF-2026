import re, sys
import matplotlib.pyplot as plt

fn = sys.argv[1]
show_travel = len(sys.argv) > 2 and sys.argv[2] == "travel"

x = y = z = e = 0.0
extr, trav = {}, {}
for line in open(fn, errors="ignore"):
    line = line.split(';')[0].strip()
    if line.startswith('G92'):
        m = re.search(r'E(-?[\d.]+)', line)
        if m: e = float(m[1])
        continue
    if not re.match(r'G[01]\b', line):
        continue
    def g(ax):
        m = re.search(ax + r'(-?[\d.]+)', line)
        return float(m[1]) if m else None
    nx, ny, nz, ne = g('X'), g('Y'), g('Z'), g('E')
    X = x if nx is None else nx
    Y = y if ny is None else ny
    if nz is not None: z = nz
    E = e if ne is None else ne
    if nx is not None or ny is not None:
        key = round(z, 2)
        if line.startswith('G1') and ne is not None and E > e:
            extr.setdefault(key, []).append((x, y, X, Y))
        else:
            trav.setdefault(key, []).append((x, y, X, Y))
    x, y, e = X, Y, E

print("extrusion layers:", sorted(extr))

def draw(ax, segs, style):
    for a, b, c, d in segs:
        ax.plot([a, c], [b, d], style, lw=1.5)
    ax.set_aspect('equal')

# overlay of everything
fig, ax = plt.subplots(figsize=(16, 5))
for s in extr.values(): draw(ax, s, 'k-')
if show_travel:
    for s in trav.values(): draw(ax, s, 'r-')
fig.savefig(fn + "_all.png", dpi=200)

# one image per layer
for zz, s in sorted(extr.items()):
    fig, ax = plt.subplots(figsize=(16, 5))
    draw(ax, s, 'k-')
    if show_travel and zz in trav: draw(ax, trav[zz], 'r-')
    ax.set_title(f"Z={zz}")
    fig.savefig(f"{fn}_z{zz}.png", dpi=100)
    plt.close(fig)
