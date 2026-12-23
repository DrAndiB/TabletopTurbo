"""Homework Hustle: what lies on the study desk. In table units (1 cm). Foot at y = 0 unless noted; writing on labels, pages, keys and rulers comes from the game."""
from vh_lib import *
from garden import mix, lay, step, wob, sheet, align, paint
from gingerbread import col, facet, bx as _bx
from toybox import cap, chain, extr, fuzz
from fouer import lit
from pinball import fluted
from watchmaker import loft, slab, at, screw
cos, sin = math.cos, math.sin
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .85) if sorted(size)[1] > 2.4 else p
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing, 35/36 wood along X / upright, 39 cork, 40 leather)
MAT.update(any=((1, 1, 1), .6, 0, 0, 0), gloss=((1, 1, 1), .28, 0, .7, 0), satin=((1, 1, 1), .5, 0, .2, 0), dyed=((1, 1, 1), .30, 0, .7, 1), dyedm=((1, 1, 1), .5, 0, 0, 1), blk=((.055, .055, .065), .34, 0, .5, 0), blkm=((.07, .07, .08), .6, 0, 0, 0), hole=((.02, .018, .017), .9, 0, 0, 0),
           stl=((.80, .82, .85), .24, .72, .2, 0), stld=((.48, .50, .54), .36, .65, 0, 0), brass=((.82, .64, .34), .26, .7, .2, 0), alu=((.68, .70, .73), .4, .6, 0, 0), lamp=((.15, .165, .18), .38, .45, .4, 0), cone=((.90, .74, .53), .75, 0, 0, 35), lead=((.17, .17, .185), .4, .15, 0, 0), rubb=((1, 1, 1), .8, 0, 0, 0),
           cloth=((1, 1, 1), .85, 0, 0, 33), canvasy=((1, 1, 1), .92, 0, 0, 0), page=((.93, .90, .81), .9, 0, 0, 0), glaze=((1, 1, 1), .22, 0, .8, 0), mint=((.55, .80, .71), .26, 0, .8, 0), cream=((.95, .91, .83), .34, 0, .5, 0), blade=((.62, .85, .91), .2, 0, .8, 0), inky=((.03, .07, .24), .06, 0, 1, 0))
YELLOW, G0 = (.95, .76, .11), np.eye(3)
XM = np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 1]], float)      # upright (Y) parts laid along X


# ------------------------------------------------------------------ pencils: axis along X at y = 0, flats up and down
def wood_pencil(x0, body, tip=6.6, R=.43):
    n = 12; a = np.array([PI / 6 + i * TAU / n - PI / 6 for i in range(n + 1)]); r = np.array([R if i % 2 else R * .895 for i in range(n + 1)]); rows = lambda x, k=1.: np.stack([np.full(n + 1, x) if np.isscalar(x) else x, r * k * np.cos(a), -r * k * np.sin(a)], 1)
    edge = tip + np.array([-.30 if i % 2 else .16 for i in range(n + 1)]); f = .60; p = [lit(grid_part([rows(x0), rows(edge)], body, 24), .92)]
    wr = lambda x: np.interp(x, [tip - .3, 8.5], [R, .125]); out = p + [lit(grid_part([rows(edge), np.stack([np.full(n + 1, 7.4), wr(7.4) * np.cos(a), -wr(7.4) * np.sin(a)], 1), np.stack([np.full(n + 1, 8.5), .125 * np.cos(a), -.125 * np.sin(a)], 1)], 'cone', 50), .95)]
    return out
def leadtip(mat): return [lit(lathe([(8.48, .13), (8.92, .022), (8.93, 0)], mat, 8, 'x', angle=60), .95)]
def pencil():
    fer = [(-7.95, .37), (-7.92, .43), (-7.7, .43), (-7.64, .395), (-7.58, .43), (-7.2, .43), (-7.14, .395), (-7.08, .43), (-6.8, .43), (-6.72, .455), (-6.6, .43)]
    return wood_pencil(-6.75, 'dyed') + leadtip('lead') + [lathe(fer, 'brass', 12, 'x', angle=35), lit(col(lathe([(-8.86, 0), (-8.84, .28), (-8.74, .37), (-7.9, .38)], 'rubb', 12, 'x', angle=50), (.90, .52, .57)), .95), lit(col(lathe([(-6.35, .437), (-6.35, .442), (-6.15, .442), (-6.15, .437)], 'gloss', 6, 'x', a0=PI / 6, a1=PI / 6 + TAU), (.16, .17, .20)), 1)]
def cpencil(): return wood_pencil(-8.6, 'dyed') + [lit(p.moved(G0), .95) for p in leadtip('dyedm')] + [lathe([(-8.75, 0), (-8.75, .32), (-8.6, .41)], 'dyed', 12, 'x', angle=40)]


def pen(c, L=17.5):      # ballpoint pen standing point down with its cap upwards
    return [lit(col(lathe([(0, .42), (12.4, .42)], 'gloss', 10, 'y'), (.90, .92, .93)), .95), col(lathe([(12.4, .5), (12.6, .52), (16.6, .5), (16.9, .42), (17.0, 0)], 'gloss', 10, 'y', angle=40), c), col(rbox((.62, 14.4, 0), (.16, 3.6, .42), .06, 'gloss'), c), col(rbox((.5, 16.2, 0), (.4, .3, .42), .08, 'gloss'), c)]
def marker_(c): return [lit(col(lathe([(0, .75), (11.6, .75)], 'gloss', 12, 'y'), (.95, .95, .94)), .95), col(lathe([(11.6, .8), (11.8, .86), (15.2, .82), (15.5, .7), (15.5, .5), (16.3, .45), (16.4, 0)], 'gloss', 12, 'y', angle=35), c), lit(col(lathe([(10.6, .76), (10.6, .78), (11.2, .78), (11.2, .76)], 'gloss', 12, 'y'), c), 1)]
def penmug():      # speckled mug with pens, markers and pencils; handle towards +X; 4.4 radius, 9.75 high
    out = [lathe([(0, 3.3), (.12, 3.6), (.3, 3.9), (.9, 4.3), (1.5, 4.4)], 'glaze', 40, 'y', angle=50), lathe([(1.5, 4.4), (4.8, 4.45), (9.2, 4.4), (9.62, 4.34)], 'glaze', 40, 'y', angle=50), lathe([(9.62, 4.34), (9.8, 4.16), (9.62, 3.98), (9.2, 3.92), (8.2, 3.9)], 'glaze', 40, 'y', angle=60), lit(lathe([(8.2, 3.9), (4.0, 3.9), (3.9, 0)], 'glaze', 24, 'y', angle=60), .3)]
    g = np.random.default_rng(3)
    for p, c in zip(out, ((.62, .55, .44), (.12, .23, .37), (.94, .90, .82), (.94, .90, .82))): col(p, c)
    out[1].C = np.where((out[1].V[out[1].F][..., 1] > 9.0)[..., None], np.array((.62, .55, .44)), np.array((.12, .23, .37)))
    for i in range(70):
        a, y = g.uniform(0, TAU), g.uniform(1.8, 9.0); s = g.uniform(.05, .13); out.append(lit(col(disc(s, .02, 'glaze', 5, 'x').moved(rot('y', -a), (4.44 * cos(a), y, 4.44 * sin(a))), (.75, .80, .86) if i % 3 else (.05, .07, .10)), 1))
    out.append(col(tube([(4.1, 8.0, 0), (5.6, 8.3, 0), (7.0, 7.3, 0), (7.2, 5.4, 0), (6.4, 3.7, 0), (5.0, 2.9, 0), (4.1, 2.9, 0)], [.55, .5, .52, .55, .52, .5, .6], 'glaze', 10, round_=1.2), (.12, .23, .37)))
    PENS = [((.11, .31, .72), 0), ((.08, .08, .09), 0), ((.82, .23, .16), 0), ((1, .31, .63), 1), ((.17, .17, .18), 1), ((.48, .92, .24), 1)]
    for i in range(9):
        a = i / 9 * 6.28 + .3; t = .16 + (i % 3) * .05; M = rot('y', -a) @ rot('z', -t); c = np.array((1.6 * cos(a), 1.3, 1.6 * sin(a)))
        if i < 6: q = (marker_ if PENS[i][1] else pen)(PENS[i][0])
        else:
            q = pencil() if i != 7 else cpencil(); cc = (.23, .60, .29) if i == 7 else YELLOW; q = [col(p, tuple(np.array(cc) * (.8 if p.mat == 'dyedm' else 1))) if p.mat in ('dyed', 'dyedm') else p for p in q]; q = [p.moved(np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]], float), (0, 8.9, 0)) for p in q]
        for p in q: p.mat = {'dyed': 'gloss', 'dyedm': 'any'}.get(p.mat, p.mat); out.append(lit(p.moved(M, c), .95))
    return out


# ------------------------------------------------------------------ lamp, books, notebook
def lampbase():      # round iron foot, 9.9 radius; two sprung arms going up and back out of the picture
    out = [lathe([(0, 9.4), (.2, 9.8), (1.6, 9.9), (2.1, 9.7), (2.5, 9.1), (2.9, 7.4), (3.3, 5.0), (3.7, 2.9), (4.2, 2.3), (4.6, 2.2), (4.6, 0)], 'lamp', 48, 'y', angle=40), lit(lathe([(1.62, 9.92), (1.75, 9.97), (1.95, 9.86)], 'brass', 48, 'y', angle=60), 1), lathe([(4.5, 1.9), (4.9, 2.0), (5.2, 1.6), (6.4, 1.5), (6.7, 1.9), (7.4, 1.95), (7.6, 1.5), (7.6, 0)], 'brass', 20, 'y', angle=35)]
    out += [p.moved(rot('y', -.6) @ rot('x', .10), (5.4, 2.95, 3.6)) for p in [lit(rbox((0, 0, 0), (2.6, .7, 1.7), .2, 'blk', 2), .95), lit(col(rbox((.35, .38, 0), (1.3, .5, 1.1), .16, 'gloss', 2, rot('z', .16)), (.80, .16, .12)), 1)]]
    d = np.array((-.095, 1, -.18)); d /= np.linalg.norm(d); s = np.array((0, 0, 1.)) - d * d[2]; s /= np.linalg.norm(s); u = np.cross(d, s); b = np.array((0, 7.4, 0.)); L = 82
    out += [lit(tube([b + s * e * 1.35, b + s * e * 1.35 + d * L], .62, 'lamp', 9), .95) for e in (-1, 1)] + [lathe([(-2.4, 0), (-2.4, 1.2), (-2.1, 1.5), (2.1, 1.5), (2.4, 1.2), (2.4, 0)], 'lamp', 16, 'z', (0, 7.9, 0), 35), lathe([(-2.7, 0), (-2.7, .7), (2.7, .7), (2.7, 0)], 'brass', 10, 'z', (0, 7.9, 0), 35)]
    q = np.linspace(0, 1, 113); h = b + d * 5; out += [lit(tube([h + d * 17 * t + (u * cos(t * TAU * 14) + s * sin(t * TAU * 14)) * .62 for t in q], .17, 'stl', 5), .95), lit(tube([b + d * 1.5, h], .17, 'stl', 5), .95), lit(tube([h + d * 17, h + d * 60], .15, 'stl', 5), .95)]
    out += [lit(tube([b + s * -1.9 + d * k, b + s * 1.9 + d * k], .45, 'brass', 9), 1) for k in (26, 60)]; return out
def book(w, t, d, c):      # closed hardcover, spine on the +Z side; boards, hollow back, page block with a hollow front edge
    bt = .24; c = np.array(c); R = t / 2; out = []
    for y in (bt / 2, t - bt / 2): out.append(col(rbox((0, y, -.15), (w, bt, d - .3), .09, 'satin', 2), c))
    a = np.linspace(-PI / 2, PI / 2, 11); back = [(R + (R - .02) * sin(q), d / 2 - .55 + 1.05 * cos(q)) for q in a]      # (y, z)
    out.append(col(lit(grid_part([[(x, y, z) for x in (-w / 2, w / 2)] for y, z in back], 'satin', 60), .95), c * .92))
    for x in (-w / 2, w / 2): out.append(lit(extr([(z, y) for y, z in back], 0, .02, 'any', c * .55).moved(np.array([[0, 0, 1.], [0, 1, 0], [1, 0, 0]]), (x - .01, 0, 0)), .8))
    out += [lit(col(tube([(x, R + (R - bt) * sin(q), d / 2 - .72 + .72 * cos(q)) for q in np.linspace(-1.2, 1.2, 7)], .10, 'any', 5), (.86, .80, .62) if k else (.70, .20, .18)), .9) for k, x in enumerate((-w / 2 + .34, w / 2 - .34))]
    n = 9; q = np.linspace(-1, 1, n); H = (t - 2 * bt) / 2; E = [(R + H * v, -d / 2 + .35 + .42 * (1 - v * v)) for v in q]      # hollow front edge
    P = page_block([(-w / 2 + .38, w / 2 - .38)], E, d / 2 - .6); out += P; return out
def page_block(xs, E, z1):
    out = []
    for x0, x1 in xs:
        F = grid_part([[(x, y, z) for x in (x0, x1)] for y, z in E], 'page', 60, True); out.append(lit(F, .95))
        for x, s in ((x0, True), (x1, False)): out.append(lit(grid_part([[(x, y, z) for y, z in E], [(x, y, z1) for y, z in E]], 'page', 30, s), .92))
    for p in out: g = np.random.default_rng(len(p.F)); p.tint(lambda x, y, z: np.array((.93, .90, .81)) * (1 - .10 * (np.sin(y * 21) > .2)[:, None] - .05 * (np.sin(y * 47 + 1) > 0)[:, None]))
    return out
def ribbon(): return [lit(col(sheet([[(x, y, z) for y, z in ((0, 0), (-.25, 1.2), (-1.0, 2.0), (-1.9, 2.4), (-2.3, 3.2))] for x in (-.3, .3)], 'satin'), (.60, .09, .14)), 1)]
def notebook():      # open spiral notebook 45.6 x 31, binding along Z; the written sheet comes from the game at y = 1.07
    PW, PH = 22, 30; out = [col(rbox((s * (PW / 2 + .45), .16, 0), (PW + 1.1, .28, PH + 1), .1, 'satin', 2), (.68, .19, .16)) for s in (-1, 1)]
    for s, n in ((-1, 5), (1, 7)):
        for i in range(n):
            y = .30 + (.74 - 0) * i / n; j = .16 * sin(i * 2.6 + s); out.append(lit(col(_bx((s * (PW / 2 + .40) + j * .5, y + .37 / n, j * .7), (PW - .1, .72 / n, PH - .1), 'any', skip=('-y',)), np.array((.95, .93, .87)) * (1 - .05 * (i % 2))), .92))
    for i in range(36):
        z = -PH / 2 + .6 + i * (PH - 1.2) / 35; q = np.linspace(-.5, TAU - .9, 11); out.append(lit(tube([(.62 * cos(t), .98 + .60 * sin(t), z + .17 * (t / TAU - .4)) for t in q], .085, 'stl', 5, caps=False), .95))
    return out


# ------------------------------------------------------------------ small things
def calc():      # pocket calculator 8.6 x 16 x 1.5: case with a raised display; keys and face print come from the game
    out = [col(rbox((0, .74, 0), (8.6, 1.42, 16), .42, 'satin', 3), (.17, .19, .215))]; out += [lit(col(rbox((0, 1.46, z), (8.0, .16, .22), .06, 'satin'), (.10, .11, .125)), .95) for z in (-2.4,)]
    fr = [(-3.95, -6.17), (3.95, -6.17), (3.95, -2.75), (-3.95, -2.75)]
    for (x0, z0), (x1, z1) in zip(fr, fr[1:] + fr[:1]): out.append(lit(col(rbox(((x0 + x1) / 2, 1.55, (z0 + z1) / 2), (abs(x1 - x0) + .2, .20, abs(z1 - z0) + .2), .06, 'gloss'), (.06, .06, .07)), 1))
    return out + [lit(rbox((s * 4.28, .75, z), (.14, .5, 2.6), .05, 'blk'), .95) for s in (-1, 1) for z in (-5,)]
def key(): return [col(loft([[(x * a, y, z * a2) for x, z in ((-1, -.72), (-.72, -1), (.72, -1), (1, -.72), (1, .72), (.72, 1), (-.72, 1), (-1, .72))] for y, a, a2 in ((-.2, .60, .42), (.10, .575, .39), (.19, .50, .32), (.15, .30, .18))], 'dyed', 40), (1, 1, 1))]
def phone():      # 7.3 x 15 x .8, rounded metal frame with side keys; the screen comes from the game at y = .81
    def out_(k, y, n=6): return [(sx * (3.65 - 1.0) + (1.0 - k) * cos(b), y, sz * (7.5 - 1.0) + (1.0 - k) * sin(b)) for sx, sz, a in ((1, 1, 0), (-1, 1, PI / 2), (-1, -1, PI), (1, -1, 1.5 * PI)) for b in np.linspace(a, a + PI / 2, n)]
    return [loft([out_(.25, 0), out_(0, .2), out_(0, .6), out_(.14, .78), out_(.24, .80)], 'alu', 35), lit(col(loft([out_(.22, .795), out_(.24, .806)], 'gloss', 30), (.015, .016, .02)), 1)] + [lit(rbox((3.70, .42, z), (.12, .26, l), .05, 'stld'), 1) for z, l in ((-2.4, 1.2), (-4.4, 2.2))]
def scissors():      # 17 long, blades towards +X, slightly open
    out = []
    for s in (-1, 1):
        M = rot('y', s * .09); y = .52 if s > 0 else .30; e = [(0, -.55), (4, -.42), (8.3, .10), (8.6, .22), (4, .62), (0, .78), (-1.4, .6), (-1.4, -.4)]; e = [(x, z * s) for x, z in e]
        out += [p.moved(M, (0, y, 0)) for p in [slab(e, 0, .16, 'stl', .05, 20)]] + [lit(p.moved(M, (0, y, 0)), 1) for p in [slab([(0, -.60 * s), (4, -.47 * s), (8.35, .06 * s), (4, -.18 * s), (0, -.28 * s)], .02, .175, 'alu', .02, 20)]]
        t = np.linspace(0, TAU, 25)[:-1]; ring = [(-3.7 + 2.25 * cos(a) * (1 + .10 * cos(a - PI)), .48, s * (1.72 + 1.32 * sin(a)) + .12 * s * cos(a)) for a in t]; out.append(col(tube(ring, .46, 'gloss', 9, closed=True), (.95, .38, .08)))
        out.append(col(loft([[(x, yy, zz) for yy, zz in ((.14, z - w), (.86, z - w), (.92, z), (.86, z + w), (.14, z + w))] for x, z, w in ((-2.1, s * 1.35, .55), (-1.3, s * .72, .50), (-.7, s * .36, .42), (-.35, s * .28, .26))], 'gloss', 50), (.95, .38, .08)))
    return out + [lathe([(.60, .52), (.78, .50), (.86, .36), (.87, 0)], 'stld', 12, 'y', angle=35), lit(_bx((0, .875, 0), (.8, .02, .13), 'hole', rot('y', .5)), 1)]
def gluestick():      # lying along X, radius 1.4, axis at y = 0, open end at +5.2
    P = (.48, .25, .75); return [col(lathe([(-4.4, 1.38), (-4.3, 1.42), (4.0, 1.42), (4.15, 1.34), (4.15, 1.2)], 'gloss', 24, 'x', angle=35), (.96, .96, .95)), col(fluted([(-5.7, 0, 0), (-5.7, 1.1, 0), (-5.6, 1.28, .025), (-4.5, 1.3, .025), (-4.4, 1.2, 0)], 'gloss', 48, 16, 'x', ang=50), P), lit(col(lathe([(4.1, 1.22), (4.4, 1.24), (4.9, 1.2), (5.0, 1.05)], 'gloss', 20, 'x', angle=40), P), .95), lit(col(lathe([(4.6, 1.02), (5.35, 1.0), (5.6, .82), (5.62, 0)], 'any', 16, 'x', angle=45), (.96, .95, .88)), .98)]
def gluecap(): return [col(fluted([(-1.6, 0, 0), (-1.6, 1.3, 0), (-1.4, 1.52, .012), (1.5, 1.56, .012), (1.62, 1.5, 0), (1.62, 1.3, 0)], 'gloss', 60, 20, 'x', ang=50), (.48, .25, .75)), lit(col(lathe([(1.61, 1.32), (-.8, 1.28), (-.9, 0)], 'any', 16, 'x', angle=50), (.20, .10, .33)), .6)]
def eraser():      # pink and blue, worn at one corner; 6 x 1.3 x 2.3
    f = Field((-3.2, 3.2), (-.1, 1.5), (-1.35, 1.35), .09); d = f.box((0, .65, 0), (3.0, .65, 1.15), .16); d = smax(d, (f.X * -.62 + f.Y * .62 + f.Z * .42) - 2.35, .25); d = d + .02 * np.sin(f.X * 5) * np.sin(f.Z * 4)
    p = solid(f, d, 'rubb', 420, sym=False, longest=1.6, hard=50); p = paint(p, (.93, .50, .52), [(lambda x, y, z: x + z * .35 - 1.0, (.30, .42, .68)), (lambda x, y, z: -x * .62 + y * .62 + z * .42 - 2.22, (.66, .38, .41))]); return [p]
def hiliter():      # text marker in the instance's colour, along X from -8.4 to 5.9, axis at y = 0; the label comes from the game
    def hx(x, k): a = np.linspace(0, TAU, 19)[:-1]; q = np.maximum(np.abs(np.cos(a)) * 1.0, 0); R = lambda t: 1 / max(max(abs(cos(t - i * PI / 3 - PI / 6)) for i in range(6)), 1e-6) * .87; return [(x, .80 * k * R(t) * sin(t), 1.28 * k * R(t) * cos(t)) for t in a]
    out = [loft([hx(-4.8, 1.0), hx(3.6, 1.0), hx(4.0, .92), hx(4.3, .62), hx(4.9, .54)], 'dyed', 35), loft([hx(-8.2, .85), hx(-8.05, 1.02), hx(-4.9, 1.08), hx(-4.75, 1.02)], 'dyed', 35), rbox((-6.3, .98, 0), (3.2, .22, .62), .08, 'dyed'), rbox((-7.75, .86, 0), (.36, .36, .62), .08, 'dyed')]
    return out + [lit(loft([[(4.8, -.26, -.42), (4.8, .26, -.42), (4.8, .26, .42), (4.8, -.26, .42)], [(5.4, -.26, -.42), (5.4, .26, -.42), (5.4, .26, .42), (5.4, -.26, .42)], [(5.9, -.26, -.40), (5.5, .24, -.40), (5.5, .24, .40), (5.9, -.26, .40)]], 'dyedm', 25), .95)]
def marker():      # thick black marker along X, cap at +X, axis at y = 0
    return [col(lathe([(-5.6, 0), (-5.6, .62), (-5.45, .78), (-5.0, .85), (4.8, .85)], 'gloss', 20, 'x', angle=35), (.09, .09, .10)), lit(col(lathe([(-3.2, .855), (-3.18, .87), (-.8, .87), (-.78, .855)], 'any', 20, 'x'), (.90, .90, .89)), 1), lit(col(lathe([(-2.5, .875), (-2.5, .88), (-2.1, .88), (-2.1, .875)], 'any', 20, 'x'), (.80, .14, .12)), 1), col(fluted([(4.9, .85, 0), (5.0, .94, 0), (7.6, .93, .02), (8.6, .92, .02), (8.8, .85, 0), (9.0, .6, 0), (9.0, 0, 0)], 'gloss', 40, 10, 'x', ang=50), (.06, .06, .07)), col(rbox((6.4, 1.06, 0), (3.0, .16, .5), .06, 'gloss'), (.06, .06, .07))]
def sharpener():      # metal wedge sharpener 3.5 long, hole towards +X, scaled as it lies on the desk
    L = [(-1.75, -.92), (1.75, -.92), (1.75, .92), (-1.75, .92)]; b = [loft([[(x, y, z * k) for x, y in ((-1.75, 0), (1.75, 0), (1.75, 1.3), (1.05, 2.05), (-1.75, 2.05))] for z, k in ((-.95, 1), (.95, 1))], 'alu', 20)]
    b += [lit(slab([(-1.55, -.62), (1.5, -.80), (1.5, .55), (-1.55, .70)], 0, .11, 'stl', .04, 20).moved(rot('z', -.09), (-.1, 2.08, 0)), 1)] + [lit(p, 1) for p in screw(-.55, 2.22, .02, .34, .7, 'brass')] + [lit(col(lathe([(1.74, .72), (1.80, .70), (1.80, .58), (1.55, .50), (1.5, 0)], 'hole', 16, 'x', (0, 1.02, 0), 50), (.10, .10, .11)), 1)]
    return b + [lit(_bx((-1.15 + i * .30, .95, s * .98), (.13, 1.5, .10), 'stld'), .95) for i in range(5) for s in (-1, 1)]
def inkcap(): return [col(fluted([(0, 1.35, 0), (.08, 1.5, .02), (1.35, 1.48, .02), (1.55, 1.35, 0), (1.6, 0, 0)], 'gloss', 60, 20, 'y', ang=50), (.08, .08, .095)), lit(col(lathe([(1.601, 1.0), (1.63, .95), (1.63, .7), (1.601, .65)], 'gloss', 24, 'y'), (.55, .45, .25)), 1)]
def inkneck(): return [lathe([(5.45, 1.32), (5.6, 1.42), (5.75, 1.32), (5.9, 1.42), (6.05, 1.32), (6.2, 1.40), (6.4, 1.38), (6.45, 1.2), (6.3, 1.1)], 'alu', 20, 'y', angle=40)]      # metal thread of the ink bottle, upright
def gluebottle():      # white glue, lying along X from the foot at 0 to the open spout at 14.4; axis at y = 0, radius 2.7; label from the game
    O = (.93, .40, .11); return [col(lathe([(0, 0), (.25, 1.6), (0, 2.2), (.15, 2.55), (.5, 2.7), (1.6, 2.7), (1.75, 2.62), (1.9, 2.7), (8.2, 2.7), (8.9, 2.55), (9.6, 2.1), (10.1, 1.55), (10.3, 1.3)], 'gloss', 32, 'x', angle=45), (.96, .96, .93)), col(fluted([(10.2, 1.5, 0), (10.3, 1.62, .03), (11.6, 1.58, .03), (11.8, 1.4, 0)], 'gloss', 48, 16, 'x', ang=50), O), col(lathe([(11.8, 1.4), (12.6, .95), (13.6, .55), (14.3, .36), (14.4, .26), (14.2, .16)], 'gloss', 18, 'x', angle=45), O), lit(col(disc(.17, .02, 'gloss', 8, 'x', (14.25, 0, 0)), (.98, .97, .93)), 1)]
def pencilcase():      # soft case along X, 20 long, zip open towards +X with a dark inside
    f = Field((-10.6, 10.6), (-.2, 5.2), (-3.9, 3.9), .2); X = f.X; r = np.sqrt(((f.Y - 2.25) / .84) ** 2 + (f.Z / 1.25) ** 2); d = np.sqrt(np.maximum(np.abs(X) - 7.3, 0) ** 2 + r ** 2) - 2.7; d = d + .09 * np.sin(X * 1.7 + 1.2 * np.sin(f.Z)) * np.clip(1.2 - np.abs(X) / 11, 0, 1) + .06 * np.sin(f.Z * 2.3 + X * .6)
    slot = np.maximum(np.maximum(3.2 - X, np.abs(f.Z) - .30 - .34 * np.clip(X - 3.2, 0, 4.6)), 2.2 - f.Y); mouth = np.sqrt(((X - 10.0) / 3.0) ** 2 + ((f.Y - 2.2) / 1.6) ** 2 + (f.Z / 2.35) ** 2) - 1; d = smax(d, -np.minimum(slot, mouth * 1.4), .15); d = np.maximum(d, .02 - f.Y)
    T = np.array((.145, .37, .43)); p = solid(f, d, 'canvasy', 1900, sym=False, longest=2.4, hard=60)
    def tc(x, y, z): rr = np.sqrt(np.maximum(np.abs(x) - 7.3, 0) ** 2 + ((y - 2.25) / .84) ** 2 + (z / 1.25) ** 2); c = np.tile(T, (len(x), 1)) * (1 + .12 * wob(x, y, z, 2.))[:, None]; c = lay(c, (.09, .24, .28), .8 * step(.12, .0, np.abs(np.abs(x) - 7.4) - .06)); return lay(c, (.035, .05, .055), step(2.42, 2.1, rr) * step(2.4, 3.6, x))
    out = [p.tint(tc)]
    for s in (-1, 1):
        zz = lambda x: s * (.16 + .34 * max(0, min(4.6, x - 3.2)) + (.22 if x > 3.2 else 0)); xs = np.arange(-7.4, 7.6, .36); top = lambda x, z: 2.25 + .84 * math.sqrt(max(.01, 2.7 ** 2 - (z / 1.25) ** 2)) + .02
        out += [lit(_bx((x, top(x, zz(x)) + .06, zz(x) + s * .02), (.2, .16, .30), 'brass'), 1) for x in xs]; out.append(lit(col(sheet([[(x, top(x, zz(x) + s * w) + .015, zz(x) + s * w) for x in np.linspace(-7.6, 7.5, 22)] for w in (0, .5)], 'any', up=(0, 1, 0)), (.05, .08, .09)), .95))
    return out + [lit(p, 1) for p in [rbox((3.2, 4.62, 0), (.9, .3, .62), .1, 'stl'), rbox((4.4, 4.70, .5), (1.9, .12, .5), .05, 'stl', 1, rot('y', -.4))]] + [col(rbox((-9.85, 2.6, 0), (1.0, .34, 1.5), .14, 'canvasy'), (.09, .24, .28))]
def compass():      # drawing compass lying along X, needle and lead to 12.2
    out = []
    for s in (-1, 1): M = rot('y', -s * .12); out += [p.moved(M, (0, .62, s * .55)) for p in [loft([[(x, y * h, z * w) for y, z in ((-1, -.8), (-.8, -1), (.8, -1), (1, -.8), (1, .8), (.8, 1), (-.8, 1), (-1, .8))] for x, h, w in ((-.2, .42, .42), (2, .40, .36), (6.5, .32, .27), (8.2, .30, .26))], 'stl', 25), lathe([(7.9, .30), (8.0, .46), (9.0, .46), (9.1, .3)], 'stld', 12, 'x', angle=30)] + ([lathe([(9.0, .16), (10.6, .13), (12.3, .015)], 'stl', 8, 'x')] if s < 0 else [lathe([(9.0, .28), (10.8, .26), (10.9, .13)], 'stl', 10, 'x', angle=30), lathe([(10.8, .13), (11.6, .13), (12.2, .02)], 'lead', 8, 'x', angle=50)])]
    out += [lathe([(.05, 1.25), (.15, 1.4), (1.05, 1.4), (1.2, 1.25), (1.2, 0)], 'stl', 24, 'y', (-.1, 0, 0), 30)] + screw(-.1, 1.2, 0, .55, .5) + [fluted([(-3.9, 0, 0), (-3.9, .32, 0), (-3.7, .44, .05), (-1.9, .44, .05), (-1.7, .34, 0), (-1.3, .34, 0)], 'blk', 32, 8, 'x', (0, .62, 0), 50)]
    return out + [lit(tube([(4.6, .62, -1.55), (4.6, .62, 1.55)], .12, 'brass', 7), 1), lathe([(-.18, .62), (-.12, .72), (.12, .72), (.18, .62), (.18, 0)], 'brass', 16, 'z', (4.6, .66, 0), 30), lit(disc(.62, .1, 'brass', 16, 'z', (4.6, .66, -.16)), .9)]
def tack(): return [lathe([(0, 0), (0, .5), (.05, .56), (.10, .5)], 'dyed', 14, 'y', angle=50), lit(lathe([(.09, .50), (.09, .10), (.16, .06)], 'dyed', 14, 'y', angle=30), .9), lit(lathe([(.1, .055), (.75, .05), (1.02, 0)], 'stl', 6, 'y', angle=60), 1)]
# ------------------------------------------------------------------ the fan
def fanbase():      # foot 5.7 radius with three keys, stem up to the joint at y = 13
    out = [lathe([(0, 5.3), (.2, 5.65), (.5, 5.7), (1.0, 5.6), (1.5, 5.1), (2.0, 4.2), (2.5, 2.6), (2.9, 1.7), (3.6, 1.2), (3.8, 0)], 'mint', 44, 'y', angle=50), lit(lathe([(.52, 5.71), (.62, 5.76), (.78, 5.72)], 'stl', 44, 'y', angle=60), 1), lit(lathe([(3.5, .78), (3.8, .74), (12.0, .64)], 'stl', 16, 'y', angle=40), .9), lathe([(3.5, 1.25), (3.8, 1.3), (4.1, 1.15), (4.2, .7)], 'stl', 16, 'y', angle=40), lathe([(11.4, .9), (11.7, 1.2), (12.9, 1.3), (13.3, 1.0), (13.4, 0)], 'mint', 18, 'y', angle=45)]
    return out + [lit(p.moved(rot('x', .50), (0, 1.95, 4.35)), .98) for p in [rbox((0, -.1, 0), (4.3, .5, 1.8), .16, 'stld')] + [rbox((-1.3 + i * 1.3, .28 - .12 * (i == 1), .05), (1.1, .62, 1.4), .16, 'cream', 2) for i in range(3)]] + [lit(col(disc(.16, .05, 'gloss', 8, 'y').moved(rot('x', .5), (2.75, 1.98, 3.5)), (.3, .95, .45)), 1)]
def fanmotor():      # motor housing along Z (wind blows towards +Z), centre of the head at the origin
    out = [lathe([(-5.7, 0), (-5.6, 1.2), (-5.2, 2.0), (-4.4, 2.6), (-3.2, 2.92), (-.9, 2.92), (-.2, 2.6), (.3, 2.0), (.6, 1.0), (.7, 0)], 'mint', 32, 'z', angle=50), lit(lathe([(-2.3, 2.93), (-2.2, 2.99), (-1.8, 2.99), (-1.7, 2.93)], 'stl', 32, 'z', angle=50), 1), lit(lathe([(.5, .55), (2.9, .5)], 'stl', 12, 'z'), .9), lathe([(2.7, 0), (2.75, .7), (2.95, .95), (3.2, .95)], 'cream', 14, 'y', (0, 0, -3.3), 40), lathe([(3.1, .4), (3.9, .4), (4.1, .62), (4.6, .62), (4.8, .4), (4.8, 0)], 'cream', 12, 'y', (0, 0, -3.3), 40)]
    return out + [lit(_bx((2.0 * cos(a), 2.0 * sin(a), -5.02), (.9, .18, .5), 'hole', rot('z', a)), .9) for a in np.linspace(0, TAU, 9)[:-1]]
def rotor():      # four broad curved blades round Z, hub in the middle
    out = [lathe([(-.5, .95), (.35, .95), (.65, .75), (.8, 0)], 'cream', 20, 'z', angle=45)]
    for k in range(4):
        P = []
        for r in np.linspace(.8, 5.7, 7):
            u = (r - .8) / 4.9; w0 = -.55 - 1.0 * sin(min(1, u * 1.5) * PI / 2); w1 = .55 + 1.35 * sin(u * PI * .62); tw = .62 - .34 * u; row = []
            for v in np.linspace(0, 1, 7): a = w0 + (w1 - w0) * v; e = 1 - .12 * (u > .9) * (2 * v - 1) ** 2; row.append((r * e, a * cos(tw), -a * sin(tw) + .16 * sin(v * PI)))
            P.append(row)
        s = [sheet(P, 'blade', up=(0, 0, 1)), sheet([[(x, y, z - .05) for x, y, z in r_] for r_ in P], 'blade', up=(0, 0, -1))]; out += [lit(p.moved(rot('z', k * PI / 2)), .95) for p in s]
    return out


PROPS = dict(pencil=pencil, cpencil=cpencil, penmug=penmug, lampbase=lampbase, book0=lambda: book(26, 3.4, 19, (.48, .12, .14)), book1=lambda: book(24, 2.8, 17, (.12, .25, .42)), book2=lambda: book(22, 3.1, 16, (.18, .35, .23)), book3=lambda: book(19, 2.2, 14, (.78, .60, .16)), ribbon=ribbon,
             notebook=notebook, calc=calc, key=key, phone=phone, scissors=scissors, gluestick=gluestick, gluecap=gluecap, eraser=eraser, hiliter=hiliter, marker=marker, sharpener=sharpener, inkcap=inkcap, inkneck=inkneck, gluebottle=gluebottle, pencilcase=pencilcase, compass=compass, tack=tack, fanbase=fanbase, fanmotor=fanmotor, rotor=rotor)
