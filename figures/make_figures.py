"""Draw the guide's vector figures. The tern7_*.jpg renders come from code/render_figures.py.

    uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon

HERE = Path(__file__).parent
BLUE, ORANGE, INK, GRAY, PALE = "#2563eb", "#ea580c", "#0f172a", "#64748b", "#dbe5fb"
plt.rcParams.update({"svg.fonttype": "none", "font.family": "sans-serif", "font.size": 11, "text.color": INK,
                     "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"], "svg.hashsalt": "tern7"})


def axes(n, w=6.6, h=3.3, **kw):
    fig, ax = plt.subplots(1, n, figsize=(w, h), **kw)
    for a in np.atleast_1d(ax):
        a.set_aspect("equal")
        a.axis("off")
    return fig, ax


def save(fig, name):
    fig.savefig(HERE / name, bbox_inches="tight", pad_inches=0.05, metadata={"Date": None})
    plt.close(fig)


def poly(ax, pts, **kw):
    kw = {"facecolor": PALE, "edgecolor": INK, "lw": 1.3, "closed": True} | kw
    ax.add_patch(Polygon(pts, **kw))


def arrow(ax, a, b, color=INK, lw=1.8, ls="-", style="-|>"):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle=style, color=color, lw=lw, ls=ls, shrinkA=0, shrinkB=0,
                                          mutation_scale=13))


def mesh_anatomy():
    fig, ax = plt.subplots(2, 2, figsize=(6.6, 5.6))
    ax = ax.ravel()
    for a in ax:
        a.set_aspect("equal")
        a.axis("off")
    q = np.array([[0, 0], [2.4, .3], [2.7, 1.9], [.3, 1.7]])
    a = ax[0]
    poly(a, q)
    a.plot(*q.T, "o", color=BLUE, ms=8)
    a.plot(*q[[1, 2]].T, color=ORANGE, lw=4, solid_capstyle="round", zorder=1.5)
    a.text(1.3, .62, "face", ha="center")
    a.text(2.72, 1.0, "edge", color=INK)
    a.text(-.1, 1.85, "vertex", ha="right")
    c = q.mean(0)
    arrow(a, c, c + [-.15, 1.75], BLUE)
    a.text(c[0] + .02, c[1] + 1.6, "normal: which way is out", ha="left")
    a.set(xlim=(-1.2, 3.6), ylim=(-.5, 2.9))
    a.set_title("A. The parts", fontsize=11, loc="left")
    a = ax[1]
    for k, (x0, order, label) in enumerate(((0, (0, 1, 2, 3), "counterclockwise:\nyou see the front"),
                                            (2.7, (3, 2, 1, 0), "clockwise:\nyou see the back"))):
        s = np.array([[0, 0], [1.7, 0], [1.7, 1.7], [0, 1.7]]) + [x0, 0]
        poly(a, s, facecolor=PALE if k == 0 else "white", hatch=None if k == 0 else "///", edgecolor=GRAY if k else INK)
        for i, v in enumerate(order):
            p = s[v]
            a.text(*(p + (s.mean(0) - p) * .28), str(i + 1), ha="center", va="center", weight="bold",
                   bbox=dict(boxstyle="circle,pad=.18", fc="white", ec=INK, lw=.8))
        a.text(x0 + .85, -.2, label, ha="center", va="top", fontsize=10)
    a.set(xlim=(-.3, 4.7), ylim=(-1.1, 2.3))
    a.set_title("B. Winding order", fontsize=11, loc="left")
    a = ax[2]
    f1, f2 = np.array([[0, 0], [1.3, -.35], [1.3, 1.15], [0, 1.5]]), np.array([[1.3, -.35], [2.6, 0], [2.6, 1.5], [1.3, 1.15]])
    poly(a, f1)
    poly(a, f2)
    a.plot([1.3, 1.3], [-.35, 1.15], color=BLUE, lw=4)
    a.text(1.3, -.65, "solid line: 2 faces share it", ha="center", va="top", fontsize=10)
    a.plot([2.6, 2.6], [0, 1.5], color=ORANGE, lw=3, ls=(0, (3, 1.6)))
    a.text(2.72, .75, "dashed line:\nonly 1 face,\nso it's open", va="center", fontsize=10)
    a.set(xlim=(-.3, 4.5), ylim=(-1.1, 1.8))
    a.set_title("C. Shared edge, open edge", fontsize=11, loc="left")
    a = ax[3]
    poly(a, f1)
    poly(a, f2)
    poly(a, np.array([[1.3, -.35], [1.75, .75], [1.75, 2.2], [1.3, 1.15]]), facecolor="white", hatch="///", edgecolor=GRAY)
    a.plot([1.3, 1.3], [-.35, 1.15], color=ORANGE, lw=4)
    a.text(1.3, -.65, "3 faces on one edge: no real\nsolid can do this", ha="center", va="top", fontsize=10)
    a.set(xlim=(-.3, 4.0), ylim=(-1.3, 2.3))
    a.set_title("D. Non-manifold edge", fontsize=11, loc="left")
    fig.tight_layout(h_pad=1.2)
    save(fig, "mesh_anatomy.svg")


def poles():
    fig, ax = axes(4, 6.8, 2.5)

    def patch(a, n, sub=3):
        ang = np.pi / 2 + 2 * np.pi * np.arange(n) / n
        rim = np.c_[np.cos(ang), np.sin(ang)]
        for i in range(n):
            mid0, mid1 = (rim[i - 1] + rim[i]) / 2, (rim[i] + rim[(i + 1) % n]) / 2
            c = [np.zeros(2), mid0, rim[i], mid1]
            for u in range(sub):
                for v in range(sub):
                    def p(s, t):
                        s, t = s / sub, t / sub
                        return (1 - s) * (1 - t) * c[0] + s * (1 - t) * c[1] + s * t * c[2] + (1 - s) * t * c[3]
                    poly(a, [p(u, v), p(u + 1, v), p(u + 1, v + 1), p(u, v + 1)], lw=.9)
            a.plot([0, mid1[0]], [0, mid1[1]], color=BLUE, lw=2.6)
        a.plot(0, 0, "s" if n != 4 else "o", color=ORANGE if n != 4 else INK, ms=9)
        a.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1))
    for a, n, t in zip(ax, (4, 3, 5), ("regular\n4 edges meet", "3-pole", "5-pole")):
        patch(a, n)
        a.set_title(t, fontsize=11)
    a = ax[3]
    s = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]]) * .86
    ang = np.linspace(0, 2 * np.pi, 13)[:-1]
    c = .38 * np.c_[np.cos(ang), np.sin(ang)]
    poly(a, s)
    poly(a, c, facecolor="white")
    a.plot([c[4, 0], s[3, 0]], [c[4, 1], s[3, 1]], color=INK, lw=1.2)
    a.plot([c[10, 0], s[1, 0]], [c[10, 1], s[1, 1]], color=INK, lw=1.2)
    a.set(xlim=(-1.1, 1.1), ylim=(-1.1, 1.1))
    a.set_title("two n-gons\naround a flat hole", fontsize=11)
    save(fig, "poles.svg")


def bspline(p, levels=6):
    """Cubic B-spline subdivision of a closed polygon: what Catmull-Clark does to a long bar's cross-section."""
    for _ in range(levels):
        prev, nxt = np.roll(p, 1, 0), np.roll(p, -1, 0)
        out = np.empty((2 * len(p), 2))
        out[0::2] = (prev + 6 * p + nxt) / 8
        out[1::2] = (p + nxt) / 2
        p = out
    return p


def support_loops():
    fig, ax = axes(3, 6.8, 2.7)
    for a, d, t in zip(ax, (None, .5, .14), ("no support loops", "loops far from\nthe corners", "loops close to\nthe corners")):
        if d is None:
            cage = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]], float)
        else:
            e = 1 - d
            cage = np.array([[-1, -1], [-e, -1], [e, -1], [1, -1], [1, -e], [1, e], [1, 1], [e, 1], [-e, 1], [-1, 1],
                             [-1, e], [-1, -e]])
        s = bspline(cage)
        a.fill(*s.T, facecolor=PALE, edgecolor=BLUE, lw=2.4)
        a.plot(*np.r_[cage, cage[:1]].T, "--", color=GRAY, lw=1.2)
        a.plot(*cage.T, "s", color=ORANGE, ms=5)
        a.set_title(t, fontsize=11)
        a.set(xlim=(-1.15, 1.15), ylim=(-1.15, 1.15))
    save(fig, "support_loops.svg")


def normals():
    prof = np.array([[0, 0], [5, 0], [6, -1], [6, -6]], float)
    seg = np.diff(prof, axis=0)
    ln = np.hypot(*seg.T)
    fn = np.c_[-seg[:, 1], seg[:, 0]] / ln[:, None]
    unit = lambda v: v / np.linalg.norm(v)
    light = unit(np.array([-.35, 1.0]))

    def vert(kind):
        out = []
        for i in range(3):
            pair = []
            for end in (0, 1):
                j = i + end
                if kind == "flat" or j in (0, 3):
                    pair.append(fn[i])
                else:
                    w = ln if kind == "weighted" else np.ones(3)
                    # Blender's Weighted Normal at weight 50 uses face area; long faces win.
                    pair.append(unit(fn[j - 1] * w[j - 1] ** 2 + fn[j] * w[j] ** 2))
            out.append(pair)
        return out
    fig, ax = plt.subplots(2, 3, figsize=(6.8, 3.9), height_ratios=(5, 1))
    for k, (kind, t) in enumerate((("flat", "flat"), ("smooth", "smooth, plain average"), ("weighted", "smooth + weighted"))):
        a, b = ax[0, k], ax[1, k]
        a.set_aspect("equal")
        a.axis("off")
        a.fill(np.r_[prof[:, 0], 0], np.r_[prof[:, 1], -6], color=PALE)
        a.plot(*prof.T, color=INK, lw=2)
        vn = vert(kind)
        for i in range(3):
            for end in (0, 1):
                j = i + end
                if j in (0, 3):
                    continue
                arrow(a, prof[j], prof[j] + 1.9 * vn[i][end], BLUE if kind != "smooth" else ORANGE)
        a.set(xlim=(-.2, 8.3), ylim=(-6.1, 2.2))
        a.set_title(t, fontsize=11)
        shade = []
        for i in range(3):
            for s in np.linspace(0, 1, int(40 * ln[i])):
                n = unit(vn[i][0] * (1 - s) + vn[i][1] * s)
                shade.append(.25 + .75 * max(0, n @ light))
        b.imshow(np.array(shade)[None], cmap="gray", vmin=0, vmax=1, aspect="auto", extent=(0, ln.sum(), 0, 1))
        for x in np.cumsum(ln)[:2]:
            b.axvline(x, color=ORANGE, lw=1, ls="--")
        b.set_yticks([])
        b.set_xticks([2.5, 5.7, 8.9], ["top", "bevel", "side"], fontsize=10)
        b.tick_params(length=0)
    save(fig, "normals.svg")


def bake_cage():
    fig, ax = axes(1, 6.6, 2.9)
    low = np.array([[0, 0], [8, 0], [9, -1], [9, -3]], float)
    ax.fill(np.r_[low[:, 0], 0], np.r_[low[:, 1], -3], color=PALE)
    t = np.linspace(0, np.pi / 2, 20)
    high = np.r_[[[0, .05]], [[2.4, .05], [2.7, -.55], [3.5, -.55], [3.8, .05]], [[5.2, .05], [5.3, .35], [6.5, .35], [6.6, .05]],
                 np.c_[7.95 + 1.1 * np.sin(t), -1.05 + 1.1 * np.cos(t)], [[9.05, -3]]]
    ax.plot(*high.T, color=BLUE, lw=2.6)
    ax.plot(*low.T, color=INK, lw=1.6)
    cage = np.array([[0, 1.0], [8.45, 1.0], [10, -.55], [10, -3]])
    ax.plot(*cage.T, color=ORANGE, lw=2, ls="--")
    for x, y in ((1.2, .05), (3.1, -.55), (5.9, .35), (7.4, .05)):
        arrow(ax, (x, 1.0), (x, y), GRAY, 1.3)
    arrow(ax, (9.3, .15), (8.68, -.32), GRAY, 1.3)
    arrow(ax, (10, -2), (9.05, -2), GRAY, 1.3)
    ax.text(.1, 1.15, "cage: rays start here (dashed)")
    ax.text(3.1, -.85, "groove in the high-poly", ha="center", va="top")
    ax.text(5.9, -.12, "raised detail", ha="center", va="top")
    ax.text(8.7, -2.6, "low-poly surface\n(thin line)", ha="right", va="center")
    ax.text(10.15, -1.7, "high-poly\n(thick line)", va="center")
    ax.set(xlim=(-.1, 12), ylim=(-3.1, 1.7))
    save(fig, "bake_cage.svg")


def axis_figure():
    fig, ax = axes(2, 6.6, 3.0)
    up, right, near, far = np.array([0, 1.5]), np.array([1.5, 0]), np.array([-.8, -.62]), np.array([.8, .62])
    for a, title, names in ((ax[0], "Blender: Z is up", (("X", right, "-"), ("Z", up, "-."), ("Y", far * 1.45, "--"))),
                            (ax[1], "glTF: Y is up", (("X", right, "-"), ("Y", up, "-."), ("Z", near, "--")))):
        w, h, dv = np.array([.75, 0]), np.array([0, .5]), far * .35
        o = np.zeros(2)
        poly(a, [o, o + w, o + w + h, o + h], facecolor=PALE, lw=1)
        poly(a, [o + h, o + w + h, o + w + h + dv, o + h + dv], facecolor="white", lw=1)
        poly(a, [o + w, o + w + dv, o + w + h + dv, o + w + h], facecolor="#b9c9ee", lw=1)
        a.text(.375, .25, "front", ha="center", va="center", fontsize=10)
        for n, v, ls in names:
            arrow(a, (0, 0), v, ORANGE if n == names[1][0] else BLUE, 2.2, ls)
            a.text(*(v * 1.13), "+" + n, ha="center", va="center", weight="bold", fontsize=13)
        a.set_title(title, fontsize=12)
        a.set(xlim=(-1.2, 2), ylim=(-1, 1.9))
    save(fig, "axes.svg")


def uv_layout():
    faces = json.load(open(HERE / "data" / "tern7_uv.json"))
    fig, ax = axes(1, 5.2, 5.2)
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, fill=False, ec=INK, lw=1.5))
    from matplotlib.collections import PolyCollection
    ax.add_collection(PolyCollection(faces, facecolor=PALE, edgecolor=BLUE, lw=.35))
    for x, y, s in ((.16, .47, "front"), (.425, .22, "back"), (.12, .815, "grille"), (.70, .22, "side"),
                    (.86, .31, "bumpers"), (.222, .535, "display"), (.95, .955, "dial")):
        ax.text(x, y, s, ha="center", va="center", fontsize=10, weight="bold",
                bbox=dict(boxstyle="round,pad=.15", fc="white", ec=INK, lw=.6))
    ax.set(xlim=(-.01, 1.01), ylim=(-.01, 1.01))
    save(fig, "tern7_uv.svg")


if __name__ == "__main__":
    for f in (mesh_anatomy, poles, support_loops, normals, bake_cage, axis_figure, uv_layout):
        f()
        print("wrote", f.__name__)
