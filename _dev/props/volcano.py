"""Eruption!: papier-mache lumps and boulder, craft sticks, and the things of a school science fair. Foot at y = 0 unless noted; glass, liquids, foam, labels and printed sheets come from the game."""
from vh_lib import *
from garden import mix, lay, step, wob, sheet, join, paint
from gingerbread import col, facet, bx as _bx
from toybox import cap, chain, extr
from fouer import lit
from pinball import fluted
from desk import wood_pencil, leadtip
from watchmaker import loft, slab, at
from watertable import two, cyl
from stage import face
from chemlab import dropper
cos, sin = math.cos, math.sin
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .85) if sorted(size)[1] > 2.4 else p
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 28 weathered wood X, 35/36 smooth wood along X / upright, 17 linen)
MAT.update(any=((1, 1, 1), .6, 0, .1, 0), mache=((1, 1, 1), .88, 0, 0, 1), rock=((.42, .37, .32), .86, 0, 0, 0), stick=((1, 1, 1), .74, 0, 0, 1), beam=((.80, .68, .47), .74, 0, 0, 0), gloss=((1, 1, 1), .26, 0, .6, 0), dyed=((1, 1, 1), .30, 0, .6, 1), matt=((1, 1, 1), .9, 0, 0, 0), dye=((1, 1, 1), .9, 0, 0, 1),
           black=((.05, .05, .058), .55, 0, .2, 0), steel=((.76, .78, .82), .28, .72, 0, 0), brass=((.87, .66, .30), .3, .7, 0, 0), gold=((.90, .68, .26), .32, .6, .2, 0), copper=((.85, .50, .28), .28, .65, .2, 0), paper=((.955, .95, .925), .95, 0, 0, 0), core=((.70, .54, .35), .92, 0, 0, 0), satin=((.10, .27, .74), .34, 0, .35, 0), satind=((.055, .16, .50), .36, 0, .3, 0),
           skin=((.66, .47, .27), .82, 0, 0, 0), hard=((.52, .33, .18), .75, 0, .1, 0), cone=((.86, .68, .46), .75, 0, 0, 0), sponge=((1, 1, 1), .97, 0, 0, 1), twig=((.38, .26, .17), .9, 0, 0, 0), hair=((.74, .56, .34), .85, 0, 0, 0), powder=((.965, .96, .94), .98, 0, 0, 0), box_=((.94, .72, .13), .72, 0, .1, 0), boxin=((.80, .72, .56), .92, 0, 0, 0))
G0 = np.eye(3); WHT, RED, ORA, YEL, BLU, GRN, DRK = (.96, .955, .93), (.84, .14, .10), (.93, .42, .09), (.95, .75, .10), (.16, .40, .84), (.15, .53, .21), (.075, .078, .09)
def chn(f, P, R): return chain(f, [(*p, r) for p, r in zip(P, R)], .3)
def tubec(P, r, c, mat='gloss', n=10, **k): return lit(col(tube(P, r, mat, n, **k), c), .95)


# ------------------------------------------------------------------ the volcano itself
def lump(k, tris=110, h=.12):      # crumpled paper glued over with strips, about 1 in radius, centre at the origin; brown in the instance's colour
    g = np.random.default_rng(60 + k); f = Field((-1.4, 1.4), (-1.3, 1.3), (-1.4, 1.4), h); d = f.ball((0, 0, 0), .97) + .15 * wob(f.X * 1.5 + k * 3, f.Y * 1.7, f.Z * 1.6)
    for i in range(10): v = g.normal(size=3); v /= np.linalg.norm(v); d = smax(d, v[0] * f.X + v[1] * f.Y + v[2] * f.Z - g.uniform(.72, .92), .07)
    p = solid(f, d, 'mache', tris, sym=False, hard=38, longest=1.4); nr = g.normal(size=(5, 3)); nr /= np.linalg.norm(nr, axis=1)[:, None]
    def tc(x, y, z):      # overlapping strips, a few with the print shining through the paint
        P = np.stack([x, y, z], 1); s = np.floor((P @ nr[0]) * 3.1 + 5).astype(int); t = np.array([1.0, .86, 1.12, .93, 1.05, .82, 1.1, .97, .9])[s % 9]; c = np.ones((len(x), 3)) * t[:, None]; return np.clip(c * (.80 + .24 * np.clip(y + .5, 0, 1.2))[:, None], 0, 1.15)
    return [lit(p.tint(tc), .8)]
def boulder():      # the rolling rock, 3.1 in radius
    f = Field((-3.8, 3.8), (-3.8, 3.8), (-3.8, 3.8), .16); g = np.random.default_rng(8); d = f.ball((0, 0, 0), 3.08) + .32 * wob(f.X * .6 + 3, f.Y * .7, f.Z * .62)
    for i in range(14): v = g.normal(size=3); v /= np.linalg.norm(v); d = smax(d, v[0] * f.X + v[1] * f.Y + v[2] * f.Z - g.uniform(2.55, 2.95), .14)
    for i in range(7): v = g.normal(size=3); v /= np.linalg.norm(v); d = smax(d, -f.ball(tuple(v * 3.2), g.uniform(.35, .75)), .1)
    v = np.array((.5, .7, .3)); v /= np.linalg.norm(v); l = v[0] * f.X + v[1] * f.Y + v[2] * f.Z + .2 * wob(f.X * .8, f.Y * .8, f.Z * .8); d = d + .10 * np.exp(-((np.mod(l * .75, 1) - .5) / .09) ** 2)
    p = solid(f, d, 'rock', 900, sym=False, hard=44, longest=1.8); B = np.array((.46, .40, .345))
    return [p.tint(lambda x, y, z: lay(np.tile(B, (len(x), 1)) * (1 + .22 * wob(x * .7, y * .8, z * .7, 1.6))[:, None], (.80, .30, .13), .55 * step(.35, .75, wob(x * .5 + 7, y * .5, z * .5, 1.2))))]
def craft(k):      # ice-lolly stick across the bridge: 11.4 along Z, .22 thick, middle at the origin; wood in the instance's colour
    g = np.random.default_rng(k + 3); a = np.linspace(0, PI, 7); w = .5; L = 5.7; P = [(w * cos(t), L - w + w * sin(t)) for t in a] + [(-w * cos(t), -L + w - w * sin(t)) for t in a]; bow = lambda z: (.05, -.04, .02)[k] * (1 - (z / L) ** 2)
    p = loft([[(x * q, y, z * (1 - (1 - q) * .1)) for x, z in P] for y, q in ((-.11, .93), (-.07, 1), (.07, 1), (.11, .93))], 'stick', 45); p.V = p.V.copy(); p.V[:, 1] += bow(p.V[:, 2])
    def tc(x, y, z): s = .93 + .07 * np.sin(x * 21 + 2 * np.sin(z * .5 + k) + k * 2); c = np.array((.955, .83, .62)) * s[:, None]; return lay(c, (.80, .62, .42), .55 * np.exp(-((np.hypot(x - (.1, -.15, .05)[k], (z - (2., -2.8, .6)[k]) * .35) - .12) / .10) ** 2)) if k < 2 else lay(c, (.86, .30, .16), .55 * step(4.7, 5.3, z))
    return [p.tint(tc)]
def beacon():      # two craft sticks glued crosswise on a base, lamp socket on top; the bulb (.95) comes from the game at y = 3.7
    out = [lit(col(lathe([(0, 0), (0, 1.05), (.12, 1.12), (.5, 1.05), (.62, .8), (.62, 0)], 'gloss', 18, 'y', angle=35), DRK), .95)]
    for q in (0, PI / 2): out.append(lit(col(rbox((0, 1.75, 0), (.62, 2.6, .17), .05, 'any', 1, rot('y', q)), (.90, .76, .53)), .9))
    out += [lit(col(fluted([(2.78, 0, 0), (2.78, .62, 0), (2.9, .84, .05), (3.28, .92, .05), (3.36, 1.0, 0), (3.5, 1.0, 0), (3.5, .7, 0)], 'gloss', 32, 16), DRK), .95), lathe([(3.42, 1.0), (3.5, 1.05), (3.58, 1.0), (3.58, .8)], 'brass', 20, 'y', angle=50)]
    for s, c in ((1, RED), (-1, (.10, .10, .12))): out.append(tubec([(s * .55, 3.0, .5), (s * .9, 2.2, .7), (s * .62, 1.2, .5), (s * .95, .3, .8), (s * 1.5, .10, 1.5)], .085, c, n=6))
    return out


# ------------------------------------------------------------------ science fair
def towelroll():      # lying along X, 28 long, 6 in radius, axis at y = 6; the last sheet hangs down towards +Z
    out = [lit(lathe([(-14, 2.35), (-14, 5.75), (-13.75, 5.98), (13.75, 5.98), (14, 5.75), (14, 2.35)], 'paper', 48, 'x', (0, 6, 0), 40), .95)]
    def quilt(p): return p.tint(lambda x, y, z: np.tile(WHT, (len(x), 1)) * (1 - .10 * (np.abs(np.mod(x / 4.65 + .5, 1) - .5) > .46))[:, None])
    for s in (-1, 1): out += [lit(col(lathe([(s * 13.4, 1.95), (s * 14.12, 1.95), (s * 14.12, 2.35), (s * 14.0, 2.36)][::s], 'core', 28, 'x', (0, 6, 0), 30), (.70, .54, .35)), .95), lit(col(lathe([(s * 13.4, 0), (s * 13.4, 1.98)][::s], 'core', 24, 'x', (0, 6, 0)), (.14, .10, .07)), .9)]
    for s in (-1, 1):      # layers seen at the ends
        for r in (2.9, 3.5, 4.1, 4.7, 5.3): out.append(lit(col(lathe([(s * 14.005, r), (s * 14.03, r + .06), (s * 14.005, r + .12)][::s], 'paper', 36, 'x', (0, 6, 0), 60), (.84, .83, .79)), 1))
    nx, X = 25, np.linspace(-13.9, 13.9, 25); prof = [(6 + 6.06 * cos(t), 6.06 * sin(t)) for t in np.linspace(-.6, PI * .60, 10)] + [(3.0, 6.0), (1.3, 6.7), (.35, 7.6), (.16, 8.7), (.20, 9.8)]; rows = []
    for j, (y, z) in enumerate(prof): u = max(0, j - 9) / 5; rows.append([(x, max(.1, y + u * .22 * sin(x * .8 + j) * (1 if j > 11 else .4)), z + u * .35 * sin(x * .55 + 1)) for x in X])
    sh = two(np.array(rows), 'paper', WHT, (0, .035, .02), 60); return out + [quilt(p) for p in sh]
def towelsheet():      # torn sheet 22 x 24 lying crumpled, foam wiped up in the middle
    n = 19; R = np.random.default_rng(4); P = []
    for i in range(n):
        u = i / (n - 1) * 2 - 1; r = []
        for j in range(n): v = j / (n - 1) * 2 - 1; e = max(abs(u), abs(v)); y = .10 + .55 * abs(sin(u * 4 + v * 2.2)) * abs(cos(v * 3.4 - u)) * (.5 + .5 * e) + (1.5 * max(0, u * v - .55)); r.append((u * 11 + .25 * sin(v * 9), y, v * 12 + .25 * sin(u * 8)))
        P.append(r)
    p = face(P, 'paper', 40, (0, 1, 0), .95); return [p.tint(lambda x, y, z: lay(lay(np.tile(WHT, (len(x), 1)), (.93, .50, .40), .85 * step(4.6, 3.2, np.hypot(x - 1, z * .8 + 1) + .9 * wob(x * .4, y, z * .4, 1.))), (.80, .20, .13), .8 * step(2.4, 1.2, np.hypot(x - .3, z * .9 + .2) + .6 * wob(x * .6, y, z * .6, 1.))))]
def rosette():      # pleated satin ribbon in two rings with tails towards +Z; the gold disc (4 in radius, top at y = 1) comes from the game
    out = []
    for r0, r1, y, n, m, lift in ((3.4, 6.7, .34, 30, 'satin', .22), (3.2, 5.4, .60, 26, 'satind', .18)):
        a = np.linspace(0, TAU, n * 2 + 1); P = [[(r * cos(t + (.05 if i % 2 else 0)), y + (lift if i % 2 else 0) * (1 if q else .4) + .10 * q, r * sin(t + (.05 if i % 2 else 0))) for i, t in enumerate(a)] for q, r in ((0, r0), (.6, (r0 + r1) / 2), (0, r1))]; out += [lit(p, .95) for p in two(np.array(P), m, MAT[m][0], (0, .03, 0), 20)]
    for s, L, m in ((-1, 12.2, 'satin'), (1, 11.3, 'satind')):
        nz = 14; P = []
        for j in range(nz): v = j / (nz - 1); w = 1.75 + .35 * v; P.append([(u * w, .10 + .28 * (1 - v) + .35 * abs(sin(v * 6 + s)) * v * (1 - .3 * v), 1 + v * (L - (1 - abs(u)) * 2.3)) for u in (-1, -.5, 0, .5, 1)])
        out += [lit(p.moved(rot('y', s * .26), (s * 1.6, 0, 0)), .95) for p in two(np.array(P), m, MAT[m][0], (0, .03, 0), 45)]
    a = np.linspace(0, TAU, 45)[:-1]; return out + [lit(tube([((4.22 + .10 * (i % 2)) * cos(t), .82, (4.22 + .10 * (i % 2)) * sin(t)) for i, t in enumerate(a)], .30, 'gold', 7, closed=True), .95)]
def vcap():      # screw cap lying on its side, axis along Z, 1.6 long, 1.9 in radius, centre at the origin; open towards -Z
    return [col(fluted([(-.8, 1.5, 0), (-.8, 1.86, 0), (-.7, 1.9, .05), (.55, 1.88, .05), (.72, 1.74, 0), (.80, 1.4, 0), (.76, 0, 0)], 'gloss', 60, 30, 'z', ang=40), (.13, .50, .20)), lit(col(lathe([(-.8, 1.6), (.5, 1.55), (.55, 0)][::-1], 'gloss', 24, 'z', angle=40), (.07, .28, .11)), .8)]
def vneck():      # neck ring and thread of the vinegar bottle (axis Y, as in its group), and the ribbed foot
    return [lit(col(lathe([(24.6, 1.72), (24.7, 2.05), (24.95, 2.05), (25.05, 1.66)], 'gloss', 24, 'y', angle=30), (.13, .50, .20)), .95)] + [lit(col(lathe([(y, 1.62), (y + .1, 1.76), (y + .25, 1.62)], 'gloss', 22, 'y', angle=50), (.86, .90, .88)), .95) for y in (25.4, 25.85, 26.3)]
def sodabox():      # card box 12 x 17 x 6.5, opened at the top, powder inside; the printed front (z = 3.27) comes from the game
    t = .16; Y = MAT['box_'][0]; out = []
    for s in (-1, 1): out += [lit(col(_bx((0, 8.5, s * (3.25 - t / 2)), (12, 17, t), 'box_'), Y), .88), lit(col(_bx((s * (6 - t / 2), 8.5, 0), (t, 17, 6.5), 'box_'), Y), .88), lit(col(_bx((0, 14.9, s * (3.25 - t - .01)), (11.7, 4.2, .02), 'boxin'), MAT['boxin'][0]), .7), lit(col(_bx((s * (6 - t - .01), 14.9, 0), (.02, 4.2, 6.1), 'boxin'), MAT['boxin'][0]), .7)]
    for s in (-1, 1): out += [lit(col(_bx((s * 6.012, 15.4, 0), (.02, 3.2, 6.5), 'any'), RED), .95), lit(col(_bx((s * 6.012, 8.6, 0), (.02, 8.2, 5.0), 'any'), (.965, .92, .80)), .95)] + [lit(col(_bx((s * 6.025, 11.6 - k * .85, 0), (.02, .28, (3.9, 4.2, 3.5, 4.1, 2.6, 3.9, 3.1)[k]), 'any'), (.27, .27, .42)), .95) for k in range(7)]
    out.append(lit(col(_bx((0, 15.4, -3.262), (12, 3.2, .02), 'any'), RED), .95))
    def flap(w, h, M, c): return [lit(col(_bx((0, h / 2, 0), (w, h, .14), 'box_').moved(M, c), Y), .9), lit(col(_bx((0, h / 2, .08), (w - .1, h - .1, .02), 'boxin').moved(M, c), MAT['boxin'][0]), .85)]
    out += flap(11.8, 6.2, rot('x', -.62), (0, 17, -3.17)) + flap(6.1, 4.6, rot('y', PI / 2) @ rot('x', -1.15), (-5.9, 17, 0)) + flap(6.1, 4.6, rot('y', -PI / 2) @ rot('x', -.95), (5.9, 17, 0))
    n = 15; P = [[(x, 15.9 + .5 * math.exp(-((x - 1.2) ** 2 + z * z) / 9) - .7 * math.exp(-((x + 3) ** 2 + (z - 1) ** 2) / 3) + .10 * sin(x * 3) * cos(z * 4), z) for x in np.linspace(-5.8, 5.8, n)] for z in np.linspace(-3.05, 3.05, 9)]; return out + [face(P, 'powder', 60, (0, 1, 0), .9)]
def sodaheap():      # heap of powder 3.6 in radius with a measuring spoon pushed into it
    f = Field((-5.2, 5.2), (-.2, 2.6), (-5.2, 5.2), .15); r = np.sqrt((f.X * .9) ** 2 + f.Z ** 2) + .5 * wob(f.X * .5, f.Y * 0, f.Z * .5, 1.); d = (f.Y - 1.75 * np.exp(-(r / 2.1) ** 2) - .10 * step(4.4, 3.0, r) + .03 * wob(f.X * 2, f.Y, f.Z * 2)) * .7; d = np.maximum(d, r - 4.3); d = np.maximum(d, -f.Y)
    p = solid(f, d, 'powder', 700, sym=False, hard=70, longest=1.8); M = rot('y', .7) @ rot('z', .16)
    b = [col(lathe([(-1.0, 0), (-.95, .7), (-.6, 1.25), (0, 1.55), (.10, 1.62), (.10, 1.48), (-.5, 1.15), (-.85, .6), (-.88, 0)], 'gloss', 24, 'y', (0, 0, 0), 45), BLU), col(slab([(1.4, -.45), (6.6, -.38), (7.0, 0), (6.6, .38), (1.4, .45)], -.02, .14, 'gloss', .05), BLU), lit(col(ball((0, -.1, 0), 1.35, 'powder', 14, 8, (1, .55, 1)), WHT), .95)]; return [p] + [lit(q.moved(M, (1.4, 1.55, -.3)), .95) for q in b]
def goggles():      # safety goggles lying on their back, lenses up; seat of the lenses as in the game's group (tilt -1.25, y 1.2)
    M = rot('x', -1.25); out = []; E = lambda s, k, z, n=30: [(s * 4.2 + 3.4 * 1.15 * k * cos(t), 2.8 + 3.4 * .78 * k * sin(t) * (1 - .12 * s * cos(t)), z) for t in np.linspace(0, TAU, n + 1)[:-1]]
    for s in (-1, 1):
        R = [E(s, k, z) for k, z in ((.93, .0), (.95, .55), (1.06, .62), (1.16, .30), (1.18, -1.4), (1.24, -2.0), (1.16, -2.1), (1.04, -1.3), (.93, .0))]; R = [r + r[:1] for r in R]; p = face(R, 'gloss', 45, (0, 0, 0), .95)
        c = np.array((s * 4.2, 2.8, -.7)); q = p.V[p.F].mean(1); nn = np.cross(p.V[p.F][:, 1] - p.V[p.F][:, 0], p.V[p.F][:, 2] - p.V[p.F][:, 0]); outer = np.hypot((q[:, 0] - c[0]) / 1.15, (q[:, 1] - c[1]) / .78) > 3.4 * 1.10; v = q - c; v[:, 2] = 0
        if (nn[outer] * v[outer]).sum() < 0: p = lit(grid_part(R, 'gloss', 45, True), .95)
        out += [col(p, BLU)] + [lit(col(bx((s * 4.2 + x, 2.8 + 3.4 * .78 * 1.19 * (1 - (x / 5.4) ** 2) * .98, -.6), (.42, .10, .75), 'any'), (.05, .10, .25)), .9) for x in (-1.6, -.8, 0, .8, 1.6)]
        out.append(col(rbox((s * 8.35, 2.8, -1.0), (.75, 1.9, 1.3), .2, 'gloss', 1), DRK))
    out += [col(tube([(-.95, 3.9, -.2), (0, 4.3, 0), (.95, 3.9, -.2)], [.55, .5, .55], 'gloss', 9), BLU), col(tube([(-1.0, 1.7, -1.2), (0, 2.6, -1.0), (1.0, 1.7, -1.2)], .42, 'gloss', 8), (.55, .72, .95))]
    out = [lit(p.moved(M, (0, 1.2, 0)), .92) for p in out]; c = M @ np.array((8.6, 2.8, -1.0)) + (0, 1.2, 0)
    t = np.linspace(0, 1, 27); x = c[0] * np.cos(PI * t) * (1 + .10 * np.sin(PI * t)); z = c[2] - 5.6 * np.sin(PI * t) ** .8 + .5 * np.sin(5 * PI * t) * np.sin(PI * t); y = .62 + (c[1] - .62) * np.abs(np.cos(PI * t)) ** 6; return out + two(np.array([np.stack([x, y - .52, z], 1), np.stack([x, y + .52, z], 1)]), 'matt', DRK, (0, 0, .05), 50)
def magnifier():      # lens ring in the X-Z plane about the origin (the glass, 4.5, comes from the game), handle towards +X; axis at y = 0
    return [col(lathe([(-.42, 4.46), (-.45, 4.75), (-.25, 5.0), (.25, 5.0), (.45, 4.75), (.42, 4.46), (.12, 4.36), (-.12, 4.36), (-.42, 4.46)], 'steel', 48, 'y', angle=40), (.76, .78, .82)), lathe([(4.9, .30), (5.0, .52), (5.35, .52), (5.45, .36), (6.3, .36), (6.4, .62), (6.9, .66), (7.0, .56)], 'brass', 16, 'x', angle=30),
            col(lathe([(6.95, .5), (7.05, .66), (8.0, .80), (10.5, .66), (12.5, .72), (14.6, .92), (15.5, .86), (15.9, .5), (15.95, 0)], 'gloss', 18, 'x', angle=50), (.20, .085, .05))]
def potato(s, seed):
    f = Field((-5.7, 5.7), (-3.5, 3.6), (-3.7, 3.7), .17); g = np.random.default_rng(seed); d = (np.sqrt((f.X / 4.75) ** 2 + ((f.Y - .12 * np.sin(f.X * .5)) / 2.8) ** 2 + ((f.Z - .25 * np.sin(f.X * .45 + s)) / 2.95) ** 2) - 1) * 2.7 + .30 * wob(f.X * .35 + seed, f.Y * .4, f.Z * .4) + .04 * wob(f.X * 1.7, f.Y * 1.7 + seed, f.Z * 1.7); ey = []
    for i in range(9): a, b = g.uniform(0, TAU), g.uniform(-.2, 1.2); v = np.array((4.75 * cos(a) * cos(b), 2.8 * sin(b), 2.95 * sin(a) * cos(b))); ey.append(v); d = smax(d, -f.ball(tuple(v * 1.05), .42, (1.5, .8, 1.5)), .16)
    d = np.maximum(d, -2.62 - f.Y); p = solid(f, d, 'skin', 700, sym=False, hard=70, longest=1.8); E_ = np.array(ey)
    def tc(x, y, z): P = np.stack([x, y, z], 1); m = np.min(np.linalg.norm(P[:, None] - E_[None], axis=2), 1); c = np.tile((.72, .53, .31), (len(x), 1)) * (1 + .14 * wob(x, y, z, 1.4))[:, None]; return lay(lay(c, (.40, .26, .15), .8 * step(.55, .2, m)), (.45, .31, .19), .5 * step(-1.2, -2.4, y))
    return [lit(p.tint(tc), .85)]
def croc(c, col_, M=G0): return [lit(p.moved(M, c), .95) for p in [col(rbox((0, .95, 0), (.55, 1.5, .62), .16, 'gloss', 1), col_), lit(rbox((-.16, -.05, 0), (.16, .9, .40), .05, 'steel', 1, rot('z', .10)), 1), lit(rbox((.16, -.05, 0), (.16, .9, .40), .05, 'steel', 1, rot('z', -.10)), 1)]]
def potclock():      # two potatoes with copper and zinc, leads, little clock at z = 9; its display (4.6 x 2.4) comes from the game at y = 1.82
    out = []
    for k, (dx, ry) in enumerate(((-5, .3), (5, -.4))):
        out += at(potato(k, 11 + k), dx, 2.7, 0, ry) + [lit(rbox((dx - 1.4, 5.6, .2), (.20, 3.4, 1.5), .06, 'copper', 1), .95), lit(lathe([(4.6, .20), (7.2, .20), (7.25, .52), (7.4, .52), (7.45, 0)], 'steel', 12, 'y', (dx + 1.4, 0, -.2), 30), .95)]
    out += croc((-6.4, 7.0, .2), RED) + croc((6.4, 7.1, -.2), DRK) + croc((-3.6, 7.1, -.2), DRK) + croc((3.6, 7.0, .2), RED)
    out += [tubec([(-6.4, 8.6, .2), (-7.4, 9.2, 1.0), (-9.4, 6.4, 4), (-7.6, 1.4, 7.4), (-5.2, .55, 8.8), (-3.0, .9, 9)], .20, RED), tubec([(-3.6, 8.7, -.2), (-2.4, 9.9, -.6), (0, 9.4, -.8), (2.4, 9.8, -.3), (3.6, 8.6, .2)], .20, DRK), tubec([(6.4, 8.7, -.2), (7.6, 9.1, .8), (9.3, 5.6, 4), (7.4, 1.0, 7.8), (5.0, .55, 9.0), (3.0, .9, 9)], .20, DRK)]
    out += [col(rbox((0, .9, 9), (6.4, 1.8, 4.4), .42, 'gloss', 3), (.20, .22, .26)), lit(col(tube([(-2.42, 1.80, 7.68), (2.42, 1.80, 7.68), (2.42, 1.80, 10.32), (-2.42, 1.80, 10.32)], .16, 'gloss', 7, closed=True), (.62, .65, .70)), 1)]
    return out + [lit(col(lathe([(1.76, .26), (1.95, .24), (1.98, 0)], 'gloss', 12, 'y', (2.85, 0, 8.4 + k * .75), 40), (RED, YEL, WHT)[k]), 1) for k in range(3)] + [lit(_bx((s * 3.22, .9, 9), (.10, .8, .7), 'brass'), .95) for s in (-1, 1)]
def trex():      # moulded plastic, running towards +X; about 24 long, 16.5 high
    f = Field((-17, 13), (-.1, 17.6), (-4.6, 4.6), .20); X, Y, Z = f.X, f.Y, f.Z; ZA = np.abs(Z)
    d = f.ball((-.5, 8.9, 0), 1, (5.0, 3.2, 2.85)); d = smin(d, f.ball((2.9, 10.4, 0), 1, (3.4, 2.9, 2.35)), 1.3)
    d = smin(d, chn(f, [(-3.5, 8.6, 0), (-8, 8.3, .3), (-12, 9.0, .1), (-16, 10.6, -.9)], [2.6, 1.7, .95, .22]), 1.4); d = smin(d, chn(f, [(4.4, 11.3, 0), (6.0, 13.2, 0), (7.0, 14.6, 0)], [2.1, 1.65, 1.6]), .9)
    hd = f.box((8.6, 15.35, 0), (3.1, 1.15, 1.25), .85); hd = smin(hd, f.ball((6.9, 15.5, 0), 1, (1.7, 1.6, 1.6)), .7); hd = smin(hd, f.box((10.2, 15.0, 0), (1.5, .8, .95), .6), .5); hd = smin(hd, np.sqrt((X - 8.2) ** 2 + (Y - 16.45) ** 2 + (ZA - 1.0) ** 2) - .55, .4); d = smin(d, hd, .7)
    jaw = f.box((0, 0, 0), (1, 1, 1), .1) * 0 + 1; c, s = cos(-.32), sin(-.32); u, v = (X - 6.7) * c + (Y - 13.9) * s, -(X - 6.7) * s + (Y - 13.9) * c; q = np.maximum(np.maximum(np.abs(u - 2.0) - 2.3, np.abs(v) - .42), ZA - .95 + .10 * np.clip(u, 0, 4)); d = smin(d, q - .18, .45)
    for k, L in ((1, [(-1.2, 8.0), (1.6, 5.2), (-.6, 2.9), (.8, .75)]), (-1, [(-1.6, 7.6), (-2.6, 4.6), (-5.4, 3.6), (-6.4, 1.6)])):
        z = k * 2.3; P = [(x, y, z * (1 + .05 * i)) for i, (x, y) in enumerate(L)]; d = smin(d, chn(f, P, [2.15, 1.35, .75, .62]), .7); fx, fy = L[-1]; up = k < 0
        for t in (-.42, 0, .42): e = (fx + 2.5 * cos(t) * (.35 if up else 1), fy - (1.45 if up else .30) * (1 if up else 1), z * 1.15 + 2.3 * sin(t)); d = smin(d, cap(f, (fx, fy - (.1 if up else .15), z * 1.15), e, .55, .34), .35)
    for k in (-1, 1): d = smin(d, chn(f, [(4.6, 10.4, k * 1.9), (6.0, 9.1, k * 2.4), (7.3, 9.7, k * 2.1)], [.65, .42, .28]), .35)
    d = np.maximum(d, .03 - Y); d = d - .05 * np.sin(X * 2.1 + .6 * np.sin(Y)) * step(.0, 1.2, Y - 9) + .025 * wob(X * 2.2, Y * 2.2, Z * 2.2)
    p = solid(f, d, 'gloss', 3000, sym=False, hard=62, longest=2.4); G1, G2, BE = np.array((.31, .56, .17)), (.13, .30, .085), (.84, .80, .46)
    def tc(x, y, z):
        ln = np.interp(x, [-16, -8, 0, 5, 9], [9.6, 7.4, 7.2, 10.4, 13.9]); c = np.tile(G1, (len(x), 1)); c = lay(c, G2, .85 * step(.2, .62, np.sin(x * 1.45 + 1.1 * np.sin(y * .8)) - .35 * np.abs(z) / 2) * step(0, 1.4, y - ln - .8)); c = lay(c, BE, step(.5, -.3, y - ln) * step(2.3, 1.6, np.abs(z)) * (y > 5.6))
        mo = ((x > 7.0) & (np.abs(-(x - 6.7) * s + (y - 13.9) * cos(-.32) - .42) < .28) & (np.abs(z) < 1.0)); return lay(c, (.66, .13, .13), mo.astype(float))
    out = [p.tint(tc)]
    for k in (-1, 1):
        out += [lit(col(ball((8.35, 16.45, k * 1.42), .42, 'gloss', 12, 8), (1, .86, .30)), 1), lit(col(ball((8.50, 16.47, k * 1.74), .16, 'gloss', 8, 5), (.02, .02, .02)), 1), lit(col(ball((11.35, 15.65, k * .45), .16, 'gloss', 7, 4), (.10, .16, .05)), 1)]
        for i in range(6): x = 7.6 + i * .68; out.append(lit(col(lathe([(-.62, 0), (0, .20)], 'gloss', 6, 'y', (x, 14.42 - .03 * i, k * (1.12 - .05 * i)), 60), (.97, .95, .84)), 1))
        for i in range(4): x = 8.0 + i * .8; out.append(lit(col(lathe([(0, .17), (.5, 0)], 'gloss', 6, 'y', (x, 14.0 - .33 * (x - 6.7) + .28, k * (.80 - .05 * i)), 60), (.97, .95, .84)), 1))
    return out
def clipboard():      # hardboard 23 x 32 along Z with a sprung clip at -Z and a pencil; the sheet (21 x 28.8) comes from the game at y = .5
    def out_(k): return [(sx * (11.5 - 1.2 - k) + 1.2 * cos(b), sz * (16 - 1.2 - k) + 1.2 * sin(b)) for sx, sz, a in ((1, 1, 0), (-1, 1, PI / 2), (-1, -1, PI), (1, -1, 1.5 * PI)) for b in np.linspace(a, a + PI / 2, 5)]
    b = loft([[(x, y, z) for x, z in out_(k)] for y, k in ((0, .06), (.08, 0), (.36, 0), (.44, .08))], 'hard', 35); b.tint(lambda x, y, z: np.tile(MAT['hard'][0], (len(x), 1)) * (1 + .10 * wob(x * .8, y, z * .8, 1.7))[:, None])
    M = rot('x', -.17); P = [[(x, .46 + h, z) for x in (-w, -w * .5, 0, w * .5, w)] for w, h, z in ((4.7, .10, 1.5), (4.7, .22, 1.35), (4.6, .85, .7), (4.3, 1.25, -.2), (3.2, 1.55, -1.1), (2.6, 2.3, -1.9), (2.5, 2.55, -2.1))]; clip = [lit(p.moved(t=(0, 0, -14.0)), .95) for p in two(np.array(P), 'steel', MAT['steel'][0], (0, .05, .03), 45)]
    clip += [lit(p, .95) for p in (lathe([(-4.9, 0), (-4.9, .32), (4.9, .32), (4.9, 0)], 'steel', 12, 'x', (0, .85, -14.7), 30), rbox((0, .55, -14.4), (9.6, .24, 2.6), .08, 'steel', 1))] + [lit(lathe([(.62, .42), (.76, .34), (.80, 0)], 'brass', 10, 'y', (s * 4.1, 0, -13.7), 40), 1) for s in (-1, 1)]
    pc = [lit(col(lathe([(-8.9, 0), (-8.8, .40), (-7.6, .42)], 'gloss', 12, 'x', angle=40), (.88, .47, .45)), .95), lit(lathe([(-7.65, .45), (-7.5, .47), (-6.9, .47), (-6.75, .45)], 'brass', 12, 'x', angle=40), .95)] + [lit(col(q, YEL), .92) if i == 0 else q for i, q in enumerate(wood_pencil(-6.8, 'gloss'))] + leadtip('black')
    return [b] + clip + [p.moved(rot('y', 1.15), (6.2, .95, 2.2)) for p in pc]
def gluebottle():      # school glue, 3 in radius, 14 high; the label sleeve (3.04) comes from the game between 2.9 and 7.1
    return [col(lathe([(0, 0), (0, 2.6), (.2, 2.9), (.6, 3.0), (9.0, 3.0), (9.7, 2.85), (10.4, 2.35), (10.9, 1.7), (11.2, 1.5)], 'gloss', 36, 'y', angle=45), (.97, .965, .94)), col(fluted([(11.0, 1.62, 0), (11.1, 1.74, .04), (12.2, 1.66, .04), (12.35, 1.45, 0), (12.6, 1.0, 0), (13.7, .55, 0), (13.9, .42, 0), (13.92, .2, 0)], 'gloss', 48, 16, ang=40), ORA), lit(col(ball((0, 13.95, 0), .32, 'gloss', 10, 6, (1, .7, 1)), (.97, .965, .94)), 1), lit(col(tube([(0, 13.9, .35), (.05, 13.2, .72), (.02, 12.4, 1.52), (.1, 11.6, 1.80)], [.14, .15, .17, .22], 'gloss', 7), (.97, .965, .94)), 1)]
def jarbrush(k):      # brush standing in the water jar: bristles from -1.9 at the bottom, handle up to 15.2
    C = (RED, BLU)[k]; P = ((.20, .50, .85), (.95, .45, .10))[k]; f = Field((-.7, .7), (-2.3, .1), (-.7, .7), .07); u = np.clip((-f.Y) / 2.1, 0, 1); r = .36 + .18 * np.sin(u * 2.7) - .44 * u ** 2.5; d = np.maximum((np.hypot(f.X, f.Z * 1.2) - r) * .8, np.maximum(f.Y, -2.15 - f.Y)); b = solid(f, d, 'hair', 160, sym=False, hard=70, longest=1)
    b.tint(lambda x, y, z: lay(np.tile((.70, .52, .30), (len(x), 1)), P, step(-.7, -1.2, y))); return [lit(b, .95), lit(lathe([(-.15, .36), (-.05, .41), (.5, .39), (.58, .34), (.66, .39), (1.5, .36), (1.6, .3)], 'steel', 14, 'y', angle=35), .95), col(lathe([(1.5, .32), (2.4, .40), (4.2, .46), (7, .36), (11, .24), (14.6, .20), (15.1, .13), (15.2, 0)], 'gloss', 14, 'y', angle=50), C), lit(col(lathe([(12.4, .245), (12.45, .27), (13.0, .26), (13.05, .225)], 'gloss', 14, 'y'), YEL), 1)]
def palette():      # plastic palette 14 x 9 with a thumb hole, wells and used paint; a brush across it
    a = np.linspace(0, TAU, 41)[:-1]; O = [(6.9 * cos(t) * (1 + .05 * cos(3 * t)), 4.5 * sin(t) * (1 + .06 * sin(2 * t + .6)) - (1.1 * math.exp(-((cos(t) - .82) / .16) ** 2) * (sin(t) > 0))) for t in a]; H = [(4.9 + .62 * cos(t), 1.2 + .85 * sin(t)) for t in a]
    f = Field((-7.6, 7.6), (-.1, 1.0), (-5.2, 5.2), .11)
    d2 = (np.sqrt((f.X / 6.9) ** 2 + (f.Z / 4.5) ** 2) - 1) * 4.7; d2 = smax(d2, -(np.sqrt((f.X - 5.6) ** 2 + ((f.Z - 4.3)) ** 2) - 1.5), .5); d2 = np.maximum(d2, -(np.sqrt(((f.X - 4.6) / .8) ** 2 + ((f.Z - .9) / 1.1) ** 2) - 1) * .8); y = f.Y; d = np.maximum(d2, np.maximum(y - .42, .02 - y)); rim = np.sqrt((d2 + .16) ** 2 + (y - .42) ** 2) - .17; d = smin(d, rim, .08)
    p = col(solid(f, d, 'gloss', 1100, sym=False, hard=48, longest=2.4), (.965, .96, .945)); out = [p]; g = np.random.default_rng(5)
    for c, x, z, r in (((.80, .14, .09), -4.2, -1.8, 1.25), ((.93, .42, .08), -1.4, -2.7, 1.2), ((.96, .76, .10), 1.6, -2.6, 1.15), ((.34, .52, .16), 4.2, -1.7, 1.1), ((.30, .20, .15), -4.4, 1.3, 1.2), ((.97, .97, .96), -.6, .2, 1.35)):
        h = Field((-1.9, 1.9), (-.05, .85), (-1.9, 1.9), .10); q = np.sqrt(h.X ** 2 + h.Z ** 2) + .22 * wob(h.X * .9 + x, h.Y * 0, h.Z * .9 + z, 1.) + .10 * np.sin(np.arctan2(h.Z, h.X) * 3 + 6 * np.sqrt(h.X ** 2 + h.Z ** 2)); b = (h.Y - .52 * np.clip(1 - (q / r) ** 2, -1, 1)) * .7; out.append(lit(col(solid(h, np.maximum(b, -h.Y), 'gloss', 150, sym=False, hard=70, longest=1), c).moved(t=(x, .42, z)), .97))
    for c, x, z, sx, a_ in (((.88, .38, .12), -1.6, 2.6, 1.9, .25), ((.62, .50, .20), 1.7, 1.9, 1.3, -.4)): out.append(lit(col(ball((0, 0, 0), 1, 'gloss', 16, 5, (sx, .06, .75), lo=0), c).moved(rot('y', a_), (x, .425, z)), .97))
    B = [q.moved(rot('z', -PI / 2 - .055) , (0, 0, 0)) for q in jarbrush(1)]; return out + [q.moved(rot('y', .55), (-3.0, 1.0, 1.6)) for q in B]
def phouse(k):      # cardboard cottage 5 x 4, painted by children: 0 to 3; roof ridge at 6.9, door towards +Z
    W = ((.91, .84, .68), (.84, .89, .95), (.95, .78, .62), (.91, .88, .78))[k]; R = ((.68, .22, .15), (.22, .29, .43), (.56, .23, .13), (.65, .26, .12))[k]; g = np.random.default_rng(k); lean = (.03, -.04, .02, -.02)[k]
    P = [(-2.5, 0), (2.5, 0), (2.5, 3.9), (0, 6.35), (-2.5, 3.9)]; body = lit(loft([[(x + lean * y, y, z) for x, y in P] for z in (2.0, -2.0)], 'matt', 20), .9); body.tint(lambda x, y, z: np.tile(W, (len(x), 1)) * (.90 + .10 * np.clip(y / 3, 0, 1))[:, None]); out = [body]
    for s in (-1, 1):
        L = math.hypot(3.15, 3.09); A = math.atan2(3.09, 3.15); M = rot('z', -s * A); c = (s * 1.45 + lean * 5.4, 5.10, 0); out.append(lit(col(rbox((0, 0, 0), (L, .22, 5.0), .06, 'matt', 1).moved(M, c), R), .9))
        out += [lit(col(_bx((-L / 2 + (i + .5) * L / 6, .13, 0), (.10, .07, 4.96), 'matt').moved(M, c), tuple(np.array(R) * .74)), 1) for i in range(1, 6)]
    out += [lit(col(rbox((0, 1.0, 2.03), (1.25, 2.0, .12), .04, 'matt', 1), (.36, .21, .13)), .95), lit(col(ball((.38, 1.0, 2.12), .10, 'gloss', 6, 4), YEL), 1)]
    for x, y, w, h in ((-1.55, 2.15, .95, .95), (1.55, 2.15, .95, .95), (0, 4.25, .75, .75)): x += lean * y; out += [lit(col(_bx((x, y, 2.02), (w + .24, h + .24, .06), 'matt'), WHT), .95), lit(col(_bx((x, y, 2.055), (w, h, .04), 'gloss'), (.30, .46, .62)), 1), lit(col(_bx((x, y, 2.085), (.09, h, .03), 'matt'), WHT), 1), lit(col(_bx((x, y, 2.085), (w, .09, .03), 'matt'), WHT), 1)]
    return out + [lit(col(rbox((1.35 + lean * 6, 6.1, -.8), (.8, 1.9, .8), .06, 'matt', 1), (.62, .30, .22)), .9), lit(col(rbox((1.35 + lean * 6, 7.05, -.8), (1.0, .2, 1.0), .05, 'matt', 1), (.80, .76, .70)), .95)]
def trunk(): return [lit(lathe([(-.5, .52), (-.42, .36), (0, .31), (.5, .24)], 'twig', 8, 'y', angle=60), .85)]      # 1 high, middle at the origin
def sponge(k):      # torn piece of sponge, 1 in radius, centre at the origin; in the instance's colour
    g = np.random.default_rng(20 + k); f = Field((-1.35, 1.35), (-1.3, 1.3), (-1.35, 1.35), .085); d = f.ball((0, 0, 0), .98, (1.05, .88, 1.05)) + .17 * wob(f.X * 1.6 + k * 5, f.Y * 1.7, f.Z * 1.6)
    for i in range(24): v = g.normal(size=3); v /= np.linalg.norm(v); d = smax(d, -f.ball(tuple(v * 1.0), g.uniform(.12, .25)), .03)
    p = solid(f, d, 'sponge', 260, sym=False, hard=60, longest=1.2); return [lit(p.tint(lambda x, y, z: np.ones((len(x), 3)) * np.clip(.50 + .62 * (np.sqrt(x * x + y * y + z * z) - .62) / .42 + .10 * y, .42, 1.12)[:, None]), .9)]
def grit(k):      # crushed stone for the edge of the road, 1 in radius, in the instance's colour
    g = np.random.default_rng(90 + k); f = Field((-1.25, 1.25), (-1.1, 1.1), (-1.25, 1.25), .15); P = np.stack(np.broadcast_arrays(f.X, f.Y, f.Z), -1); d = f.ball((0, 0, 0), 1.05)
    for i in range(9): v = g.normal(size=3); v /= np.linalg.norm(v); d = np.maximum(d, (P * v).sum(-1) - g.uniform(.62, .88))
    p = solid(f, d, 'mache', 28, sym=False, hard=25, longest=2); return [lit(p.tint(lambda x, y, z: np.ones((len(x), 3)) * (.9 + .25 * np.clip(y, -.6, 1))[:, None]), .85)]


PROPS = dict(lump0=lambda: lump(0), lump1=lambda: lump(1), lump2=lambda: lump(2), boulder=boulder, craft0=lambda: craft(0), craft1=lambda: craft(1), craft2=lambda: craft(2), beacon=beacon, towelroll=towelroll, towelsheet=towelsheet, rosette=rosette, vcap=vcap, vneck=vneck, sodabox=sodabox, sodaheap=sodaheap, goggles=goggles, magnifier=magnifier,
             potclock=potclock, trex=trex, clipboard=clipboard, dropper=dropper, gluebottle=gluebottle, jarbrush0=lambda: jarbrush(0), jarbrush1=lambda: jarbrush(1), palette=palette, phouse0=lambda: phouse(0), phouse1=lambda: phouse(1), phouse2=lambda: phouse(2), phouse3=lambda: phouse(3), trunk=trunk, sponge0=lambda: sponge(0), sponge1=lambda: sponge(1), grit0=lambda: grit(0), grit1=lambda: grit(1), grit2=lambda: grit(2))
