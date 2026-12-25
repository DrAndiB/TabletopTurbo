"""Findel Freight: the freighter, its hangar, loader, tug and dollies, control tower with its beacon, windsock, radar, containers, airfield lights, stop light, ramp, cone, parcel. In table units (about 1 cm); vehicles and the aircraft face +X."""
from xmas import *
import xmas
from slippers import tri
from toybox import extr
MAT.update(letter=((.10, .16, .34), .75, 0, 0, 0), skin=((.95, .955, .965), .24, 0, .8, 0), belly=((.70, .73, .78), .30, 0, .6, 0), wingm=((.80, .82, .86), .34, .2, .4, 0), tailm=((1, 1, 1), .24, 0, .8, 1), lipm=((.86, .88, .90), .20, 1, .3, 0), hotm=((.42, .38, .35), .38, 1, 0, 0), darkm=((.055, .058, .065), .55, .1, .1, 0), tyre=((.052, .052, .056), .86, 0, 0, 0), hub=((.76, .78, .81), .35, .8, 0, 0),
           yel=((.95, .72, .10), .34, 0, .6, 0), yeld=((.12, .12, .125), .5, .1, .2, 0), alu=((.68, .70, .73), .38, .9, 0, 0), panel=((.42, .47, .54), .50, .35, .1, 0), panell=((.60, .64, .70), .55, .2, 0, 0), redp=((.78, .08, .12), .36, 0, .5, 0), whitep=((.93, .94, .95), .40, 0, .4, 0), concr=((.74, .755, .78), .85, 0, 0, 22), lampw=((1, .88, .62), .42, 0, 0, 20), lampr=((1, .10, .05), .60, 0, 0, 20), lampg=((.10, 1, .35), .60, 0, 0, 20), screen=((.35, .75, 1), .30, 0, 0, 20),
           boxc=((1, 1, 1), .48, .1, .25, 1), rubber=((.07, .07, .075), .8, 0, 0, 0), conem=((.98, .33, .05), .42, 0, .3, 0), reflex=((.95, .95, .94), .35, 0, .3, 0), bandg=((.93, .72, .25), .28, .2, .6, 0), sockm=((.96, .40, .08), .7, 0, 0, 0), fabric=((.20, .24, .34), .9, 0, 0, 0), skinp_=((.90, .68, .54), .6, 0, 0, 0), wood=((.66, .46, .27), .8, 0, 0, 28), domeany=((1, 1, 1), .75, 0, 0, 42))


def cub(x, X, Y):      # smooth curve through points, without overshoot
    X, Y, x = np.array(X, float), np.array(Y, float), np.asarray(x, float); h = np.diff(X); d = np.diff(Y) / h; m = np.r_[d[0], np.where(d[:-1] * d[1:] > 0, 2 * d[:-1] * d[1:] / (d[:-1] + d[1:] + 1e-12), 0), d[-1]]; i = np.clip(np.searchsorted(X, x) - 1, 0, len(X) - 2); t = np.clip((x - X[i]) / h[i], 0, 1)
    return (1 + 2 * t) * (1 - t) ** 2 * Y[i] + t * (1 - t) ** 2 * h[i] * m[i] + t * t * (3 - 2 * t) * Y[i + 1] + t * t * (t - 1) * h[i] * m[i + 1]
def loft(rows, mat, angle=40):      # closed skin over rings of points, with both ends closed
    n = len(rows[0]); m = len(rows); V = np.concatenate([np.asarray(r, float) for r in rows] + [[np.mean(rows[0], 0)], [np.mean(rows[-1], 0)]]); F = []
    for i in range(m - 1):
        for j in range(n): k = (j + 1) % n; a, b, c, d = i * n + j, i * n + k, (i + 1) * n + k, (i + 1) * n + j; F += [[a, b, c], [a, c, d]]
    for j in range(n): k = (j + 1) % n; F += [[m * n, k, j], [m * n + 1, (m - 1) * n + j, (m - 1) * n + k]]
    F = np.array(F); W = V - V.mean(0); F = F if np.einsum('ij,ij->i', W[F[:, 0]], np.cross(W[F[:, 1]], W[F[:, 2]])).sum() > 0 else F[:, ::-1]; return smooth_part(V, F, mat, angle)
def plain(p, c=None): return p.tint(lambda x, y, z: np.tile(MAT[p.mat][0] if c is None else c, (len(x), 1)))
def bar(a, b, r, mat, n=6): return tube([a, b], r, mat, n)


# ------------------------------------------------------------------ the freighter: 41 long, 47 across, 18.8 high, nose towards +X; the fin in the instance's colour
def fus(x): return cub(x, [-20.7, -18, -14, -10, -6, 13, 20.6], [8.0, 7.55, 6.95, 6.45, 6.2, 6.2, 5.7]), np.where(x > 12, 3.5 * np.maximum(1 - np.clip((x - 12) / 8.55, 0, 1) ** 2.2, 0) ** .56, cub(x, [-20.7, -18, -14, -10, -6, 12], [.42, 1.25, 2.42, 3.15, 3.5, 3.5])), cub(x, [-2, 3.5, 13, 15.4, 18.4], [6.6, 8.35, 8.35, 7.75, 5.9]), cub(x, [-2, 3.5, 13, 15.4, 18.4], [2.3, 2.62, 2.62, 2.25, 1.3]) * np.clip((20.5 - x) / 3.5, 0, 1) * np.clip((x + 9) / 6, 0, 1)
def rim(x, a):      # distance of the skin from the axis in the direction a
    c, r, h, q = fus(x); d = h - c; k = q * q - (d * np.cos(a)) ** 2; return smax(r, np.where(k > 0, d * np.sin(a) + np.sqrt(np.maximum(k, 0)), 0), .4 * np.clip(np.min(r) / 2, .02, 1))
def side(x, y): a = np.linspace(-PI / 2, PI / 2, 121); c = float(fus(np.array(x))[0]); r = rim(np.full(121, float(x)), a); return float(np.interp(y, c + r * np.sin(a), r * np.cos(a)))
def onskin(x0, x1, y0, y1, s, mat, c, lift=.03, nx=2, ny=3): return lit(col(sheet([[(x, y, s * (side(x, y) + lift)) for x in np.linspace(x0, x1, nx)] for y in np.linspace(y0, y1, ny)], mat, up=(0, 0, s)), c), .7)
def door(x0, x1, y0, y1, s, c=(.50, .53, .58), w=.07): return [onskin(x0, x1, y, y + w, s, 'skin', c, ny=2, nx=3) for y in (y0, y1 - w)] + [onskin(x, x + w, y0, y1, s, 'skin', c, ny=6) for x in (x0, x1 - w)]
def pane(a0, a1, y0, y1):      # window of the cockpit, between two directions seen from above
    P = []
    for y in np.linspace(y0, y1, 4):
        row = []
        for a in np.linspace(a0, a1, 4):
            lo, hi = 0., 8.
            for _ in range(24): t = (lo + hi) / 2; x, z = 12.4 + t * cos(a), t * sin(a); c = float(fus(np.array(x))[0]); lo, hi = (t, hi) if math.hypot(y - c, z) < float(rim(np.array(x), math.atan2(y - c, abs(z)))) else (lo, t)
            row.append((12.4 + (lo + .035) * cos(a), y + .01, (lo + .035) * sin(a)))
        P.append(row)
    return lit(sheet(P, 'glassd', up=(1, .4, 0)), .8)
def star2(R, r, n=5): return [((R if k % 2 == 0 else r) * sin(k * PI / n), (R if k % 2 == 0 else r) * cos(k * PI / n)) for k in range(2 * n)]
AIR = [(u, 5 * (.2969 * u ** .5 - .126 * u - .3516 * u * u + .2843 * u ** 3 - .1036 * u ** 4)) for u in (0, .012, .05, .13, .28, .48, .72, 1)]
def foil(secs, mat, place):      # wing through sections (distance along it, leading edge, trailing edge, thickness); place(x, off, s) -> point
    rows = []
    for s, le, te, t in secs: up = [place(le + (te - le) * u, k * t, s) for u, k in AIR]; rows.append(up + [place(le + (te - le) * u, -k * t, s) for u, k in AIR[-2:0:-1]])
    return loft(rows, mat, 45)
def wheel(c, r, w): return [lathe([(-w / 2, r * .52), (-w / 2, r * .86), (-w * .3, r), (w * .3, r), (w / 2, r * .86), (w / 2, r * .52)], 'tyre', 14, 'z', c), lit(lathe([(-w * .40, 0), (-w * .42, r * .54), (w * .42, r * .54), (w * .40, 0)], 'hub', 9, 'z', c), .4)]
def engine(x, z, wy):      # turbofan: middle x, z at y = 3.6, hanging from the wing at height wy
    Y = 3.6; at = lambda p: p.moved(t=(x, Y, z)); out = [lathe([(-2.05, 1.06), (-2.1, 1.14), (-1.2, 1.36), (.2, 1.48), (1.4, 1.50), (2.25, 1.42)], 'skin', 22, 'x', angle=60), lathe([(2.22, 1.42), (2.5, 1.36), (2.62, 1.27), (2.52, 1.17), (2.1, 1.10)], 'lipm', 22, 'x', angle=70)]
    wall = lathe([(1.2, 1.12), (2.15, 1.10)], 'alu', 24, 'x'); out += [Part(wall.V, wall.F[:, ::-1], -wall.N[:, ::-1], 'alu'), lit(lathe([(1.18, 1.14), (1.24, 0)], 'darkm', 24, 'x'), .3)]
    for k in range(20):
        a = k * TAU / 20; e, o = np.array((0, cos(a), sin(a))), np.array((0, -sin(a), cos(a))); out.append(lit(sheet([[tuple(e * r + o * (j * .13 + .10 * r) + np.array((1.42 + j * .10, 0, 0))) for j in (-1, 1)] for r in (.30, .72, 1.09)], 'alu', up=(1, 0, 0)), .55))
    sp = lathe([(1.30, .36), (1.62, .30), (1.95, .14), (2.05, 0)], 'yeld', 14, 'x'); out += [lit(sp, .5), lit(tube([(1.45 + .52 * t, (.36 - .27 * t) * cos(t * 7), (.36 - .27 * t) * sin(t * 7)) for t in np.linspace(0, 1, 10)], .04, 'whitep', 4), .9)]
    out += [lathe([(-3.25, .52), (-3.2, .60), (-2.4, .80), (-1.9, .86)], 'hotm', 16, 'x'), lit(lathe([(-2.0, 1.06), (-1.98, .5)], 'darkm', 16, 'x').moved(np.diag([1, 1, 1])), .2), lathe([(-3.95, 0), (-3.6, .20), (-3.0, .36)], 'hotm', 14, 'x')]
    py = lambda s: [(s0, a, b, t) for s0, a, b, t in ((4.7, 1.5, -2.2, .55), (wy + .05, -.7, -4.0, .50))]; out = [at(p) for p in out]; out.append(foil(py(0), 'skin', lambda u, k, s: (x + u, s, z + k))); return out
def freighter():
    xs = np.r_[np.linspace(-20.7, -18, 5), np.linspace(-17, 12, 20), 12 + 8.55 * np.sin(np.linspace(.10, PI / 2, 12))]; A = np.linspace(-PI / 2, 1.5 * PI, 39)[:-1]; rows = []
    for x in xs: c = float(fus(x)[0]); r = rim(np.full(len(A), x), A); rows.append(np.stack([np.full(len(A), x), c + r * np.sin(A), r * np.cos(A)], 1))
    B = plain(loft(rows, 'skin', 50)); cy = lambda x: fus(x)[0]
    B = area(B, [lambda x, y, z: cy(x) - 1.75 - y], MAT['belly'][0])
    for lo, hi, c in ((.62, 1.14, (.88, .12, .16)), (-.42, .10, (.06, .50, .80))): B = area(B, [lambda x, y, z, lo=lo: y - cy(x) - lo, lambda x, y, z, hi=hi: hi - y + cy(x), lambda x, y, z: 12.0 - x + .9 * (y - 6.2), lambda x, y, z: x + 19.4], c)
    out = [lit(B, .45), ball((-1.6, 3.75, 0), 1, 'belly', 22, 10, (8.6, 1.55, 3.75))]
    out += [pane(a - .19, a + .19, 9.20, 10.02) for a in (-1.28, -.80, -.26, .26, .80, 1.28)]
    for s in (-1, 1):
        out += [onskin(x, x + .42, 9.35, 9.88, s, 'glassd', (.05, .07, .09), nx=2, ny=2) for x in (5.0, 6.3, 7.6, 8.9, 10.2)] + door(12.0, 13.2, 5.7, 7.9, s) + door(4.6, 8.4, 5.2, 8.2, s) + door(-13.6, -9.4, 5.6, 8.3, s)
        t = text('KLEESCHEN FRET', 1.75, 'letter', (.10, .16, .34), 11.6)
        for h in (-.4, -.13, .13, .4): t = split(t, lambda x, y, z, h=h: y - h)      # cut across, to follow the round side
        V = t.V.copy(); X, Y = V[:, 0] * s - 3.0, V[:, 1] + 8.0; V = np.stack([X, Y, [s * (side(a, b) + .13) for a, b in zip(X, Y)]], 1); q = smooth_part(V, t.F, 'letter', 60); q.C, q.lit = t.C, .9; out.append(q)
        wy = lambda q: 4.7 + .07 * q
        W = plain(foil([(1.5, 5.4, -6.6, 1.25), (2.8, 4.5, -6.6, 1.15), (6, 2.35, -6.55, .95), (9.5, .1, -6.5, .75), (14, -2.75, -8.1, .58), (19, -5.95, -9.95, .44), (22.4, -8.1, -11.25, .34)], 'wingm', lambda x, k, q, s=s: (x, wy(q) + k, s * q)))
        le = lambda z: np.interp(np.abs(z), [2.8, 22.4], [4.5, -8.1]); te = lambda z: np.interp(np.abs(z), [2.8, 9.5, 22.4], [-6.6, -6.5, -11.25]); gap = lambda f, w: [lambda x, y, z: x - te(z) - f * (le(z) - te(z)) + w, lambda x, y, z: w - x + te(z) + f * (le(z) - te(z))]
        W = area(W, [lambda x, y, z: x - le(z) + .42], (.93, .94, .95)); W = area(W, gap(.26, .05), (.48, .50, .54)); W = area(W, gap(.10, .035) + [lambda x, y, z: np.abs(z) - 9.5], (.55, .57, .61)); out.append(W)
        out.append(plain(foil([(0, -8.05, -11.28, .34), (.5, -8.9, -11.6, .30), (1.4, -10.2, -12.1, .24), (2.9, -11.6, -12.8, .14)], 'skin', lambda x, k, q, s=s: (x, wy(22.4) + q * .96, s * (22.4 + min(q, .5) * 1.0 + .22 * max(q - .5, 0) + k))), (.86, .10, .15)))
        out.append(ball((-8.7, wy(22.4) + .08, s * 22.55), .20, 'lampg' if s > 0 else 'lampr', 8, 5, (1.6, 1, 1)))
        for q, c in ((5.8, 2.6), (11.8, 2.3), (17.4, 1.9)): out.append(ball((float(te(q)) + .5, wy(q) - .55, s * q), 1, 'wingm', 9, 5, (c, .30, .28)))      # flap tracks
        T = plain(foil([(.4, -12.2, -19.0, .7), (1.5, -12.5, -19.0, .62), (9.4, -18.4, -20.7, .26), (9.7, -19.0, -20.8, .10)], 'wingm', lambda x, k, q, s=s: (x, 7.45 + .1 * q + k, s * q))); g = lambda z: np.interp(np.abs(z), [1.5, 9.4], [-17.2, -20.1]); out.append(area(T, [lambda x, y, z: x - g(z) + .04, lambda x, y, z: g(z) + .04 - x], (.50, .52, .56)))
        out += engine(1.2, s * 8, wy(8)) + engine(-2.4, s * 15, wy(15))
        for x in (-2.0, -4.0): out += [w for z in (3.05, 4.15) for w in wheel((x, .95, s * z), .95, .62)] + [bar((x, .95, s * 2.8), (x, .95, s * 4.4), .16, 'alu')]
        out += [bar((-2.0, .95, s * 3.6), (-4.0, .95, s * 3.6), .22, 'alu'), bar((-3.0, .95, s * 3.6), (-3.0, 4.4, s * 3.2), .30, 'alu', 8), bar((-3.0, 1.9, s * 3.55), (-.9, 4.0, s * 3.0), .13, 'alu'), lit(rbox((-3.0, 3.1, s * 4.25), (2.6, 1.7, .12), .05, 'belly', M=rot('x', s * .25)), .3)]
    fin = lambda y: (np.interp(y, [8, 9.2, 18.4], [-9.4, -11.4, -18.3]), np.interp(y, [8, 18.4], [-19.7, -21.4])); th = lambda y: np.interp(y, [8, 18.4], [.95, .36])
    out.append(col(foil([(y, float(fin(y)[0]), float(fin(y)[1]), float(th(y))) for y in (7.6, 8.4, 9.2, 12, 15, 18.0)] + [(18.4, -18.7, -21.4, .30), (18.7, -19.6, -21.4, .10)], 'tailm', lambda x, k, q: (x, q, k)), (1, 1, 1)))
    for s in (-1, 1):
        P = [(-17.45 + s * a, 13.1 + b) for a, b in star2(1.75, .78)]; off = lambda x, y: float(np.interp((x - fin(y)[0]) / (fin(y)[1] - fin(y)[0]), [u for u, _ in AIR], [k for _, k in AIR]) * th(y)) + .05
        V = [(x, y, s * off(x, y)) for x, y in [(-17.45, 13.1)] + P]; F = [[0, 1 + (k + 1) % 10, 1 + k] for k in range(10)]; p = smooth_part(V, F, 'skin', 60); p = p if p.N[:, :, 2].sum() * s > 0 else smooth_part(V, [f[::-1] for f in F], 'skin', 60); out.append(lit(plain(p, (.97, .97, .96)), 1))
        y = np.linspace(8.6, 17.8, 10); u = .72; X = [float(fin(q)[0] + u * (fin(q)[1] - fin(q)[0])) for q in y]; out.append(lit(col(sheet([[(x + d, q, s * (off(x + d, q) - .02)) for d in (-.045, .045)] for x, q in zip(X, y)], 'tailm', up=(0, 0, s)), (.55, .55, .55)), .8))
    out += [w for z in (-.55, .55) for w in wheel((12.0, .85, z), .85, .5)] + [bar((12, .85, -.8), (12, .85, .8), .14, 'alu'), bar((12, .85, 0), (12.2, 3.4, 0), .24, 'alu', 8), bar((12.1, 1.8, 0), (13.6, 3.4, 0), .12, 'alu')] + [lit(rbox((12.6, 2.55, s * .75), (2.4, 1.2, .08), .03, 'belly'), .3) for s in (-1, 1)] + [lit(ball((12.5, 2.35, 0), .22, 'lampw', 8, 5), 1), lit(ball((2.45, 5.08, -6), .26, 'lampw', 8, 5), 1), lit(ball((2.45, 5.08, 6), .26, 'lampw', 8, 5), 1), ball((-20.75, 8.0, 0), .20, 'lampw', 8, 5), tube([(6, 10.9, 0), (5.6, 11.6, 0)], [.12, .05], 'whitep', 5), tube([(-3, 9.6, 0), (-3.5, 10.4, 0)], [.14, .05], 'whitep', 5)]
    return out


# ------------------------------------------------------------------ hangar: 62 x 40, open towards +Z, walls 24 high
def ribbed(w, h, step_=1.0, d=.28, mat='panel', y0=0.):      # trapezoidal sheet metal in the XY plane, facing +Z, w wide about x = 0
    n = int(round(w / step_)); X = []
    for i in range(n): a = -w / 2 + i * w / n; s = w / n; X += [(a, 0), (a + s * .42, 0), (a + s * .54, d), (a + s * .88, d)]
    X.append((w / 2, 0)); return lit(sheet([[(x, y, z) for x, z in X] for y in (y0, y0 + h)], mat, up=(0, 0, 1), angle=15), .35)
def hangar():
    W, D, H = 62., 40., 24.; z1 = D / 2; arch = lambda x: H - .6 + 3.4 * (1 - (x / (W / 2)) ** 2); out = []
    R = lambda s: rot('y', s * PI / 2); red = MAT['redp'][0]
    out += [ribbed(W, H - .5).moved(np.diag([-1., 1, -1]), (0, 0, -z1)), ribbed(W, H - .5, mat='panell').moved(t=(0, 0, -z1 + .1))]      # back wall, outside and inside
    for s in (-1, 1): out += [ribbed(D, H - .5).moved(R(s), (s * W / 2, 0, 0)), ribbed(D, H - .5, mat='panell').moved(R(-s), (s * (W / 2 - .1), 0, 0))]
    out += [rbox((s * (W / 2 - .1), H / 2 - .3, z), (1.1, H - .4, 1.1), .1, 'panell') for s in (-1, 1) for z in (-z1 + .3, z1 - .3)] + [rbox((0, .5, -z1 - .05), (W + .6, 1.0, .5), .1, 'concr')] + [rbox((s * (W / 2 + .05), .5, 0), (.5, 1.0, D + .4), .1, 'concr') for s in (-1, 1)]
    X = np.linspace(-W / 2 - 1.2, W / 2 + 1.2, 25)      # roof: arched, with snow on it
    for lift, up, m in ((.55, 1, 'panel'), (0, -1, 'panell')): out.append(lit(sheet([[(x, arch(min(abs(x), W / 2)) + lift, z) for x in X] for z in np.linspace(-z1 - 1.2, z1 + 1.6, 3)], m, up=(0, up, 0), angle=40), .4))
    out += [lit(sheet([[(x, arch(min(abs(x), W / 2)) + q, s * (z1 + (1.6 if s > 0 else 1.2))) for x in X] for q in (0, .55)], 'panel', up=(0, 0, s)), .5) for s in (-1, 1)]
    f = Field((-33.5, 33.5), (22.5, 29.5), (-22.5, 23.5), .33); base = arch(np.minimum(np.abs(f.X), W / 2)) + .5; th = 1.0 + .22 * wob(f.X * .35, 0 * f.Y, f.Z * .35, 1.) + .30 * np.exp(-((f.Z - 21) / 1.5) ** 2); d = smax(np.abs(f.Y - base - th / 2) - th / 2, np.maximum(np.abs(f.X) - 32.2 - .3 * np.sin(f.Z * .7) - .15 * np.sin(f.Z * 1.9), np.maximum(-21.1 - f.Z, f.Z - 21.7 - .35 * np.sin(f.X * .55) - .2 * np.sin(f.X * 1.45))), 1.0)
    out.append(lit(solid(f, d, 'snow', 2200, sym=False, longest=6, hard=60).tint(lambda x, y, z: mix((.80, .87, .97), (.97, .99, 1), step(-.2, 1.0, y - arch(np.minimum(np.abs(x), W / 2))))), .5))
    F = [[(x, 19.6 if k == 0 else arch(x) + .05, z1 + .35) for x in np.linspace(-W / 2, W / 2, 21)] for k in (0, 1)]; out += [lit(plain(sheet(F, 'redp', up=(0, 0, 1))), .5), lit(plain(sheet([[(x, y, z1 - .35) for x, y, z in r] for r in F], 'panell', up=(0, 0, -1))), .3), rbox((0, 19.6, z1), (W, .7, 1.3), .12, 'whitep')]
    out += [rbox((0, 22.6, z1 + .7), (36, 3.6, .8), .2, 'yeld'), lit(col(rbox((0, 22.6, z1 + 1.0), (34.6, 2.8, .4), .1, 'lampw'), (1, .90, .66)), 1), lit(text('HAL 1  ·  LOFTFRACHT', 2.9, 'yeld', (.10, .08, .07), 32).moved(t=(0, 22.6, z1 + 1.24)), 1)]
    for s in (-1, 1):      # sliding doors pushed to the sides
        for k in range(3):
            c = np.array((s * (28.2 - k * 1.1), 9.75, z1 + .9 + k * .55)); out += [ribbed(5.2, 19.2, .65, .14, 'whitep', -9.6).moved(t=c + [0, 0, .06]), bx(c, (5.4, 19.4, .16), 'panel')] + [lit(col(bx(c + [q, 5.4, .2], (1.5, 2.0, .12), 'lampw'), (1, .74, .40)), .9) for q in (-1.3, 1.3)]
            out += [bx(c + [0, -9.0, .16], (5.4, .9, .12), 'yeld')]
        out += [rbox((s * 27.5, 19.5, z1 + 1.5), (8.6, .4, 2.2), .1, 'alu'), lathe([(16.4, .15), (16.5, .75), (17.3, .35), (17.5, .15)], 'yeld', 12, 'y', (s * 31.4, 0, z1 + 1.8)), lit(ball((s * 31.4, 16.4, z1 + 1.8), .42, 'lampw', 10, 6), 1), bar((s * 31.4, 17.4, z1 + 1.8), (s * 31.0, 18.0, z1 + .2), .12, 'yeld')]
    for z in (-13., 0., 13.):      # columns and roof trusses, lamps between them
        out += [rbox((s * (W / 2 - .8), 11.6, z), (1.0, 23.2, .8), .06, 'alu') for s in (-1, 1)]; q = np.linspace(-W / 2 + .8, W / 2 - .8, 13); lo = lambda x: arch(x) - 2.6 - .4 * (1 - (x / 31) ** 2)
        out += [tube([(x, arch(x) - .35, z) for x in q], .22, 'alu', 5), tube([(x, lo(x), z) for x in q], .22, 'alu', 5)] + [bar((q[i], (lo if i % 2 else (lambda x: arch(x) - .35))(q[i]), z), (q[i + 1], (lo if i % 2 == 0 else (lambda x: arch(x) - .35))(q[i + 1]), z), .12, 'alu', 4) for i in range(12)]
        for x in (-18., 0., 18.): out += [lathe([(-1.0, 1.25), (-.9, 1.32), (.1, .40), (.6, 0)], 'yeld', 10, 'y', (x, 21.8, z + 4.5)), lit(lathe([(0, 1.2), (.02, 0)], 'lampw', 10, 'y').moved(np.diag([1., -1, 1]), (x, 20.95, z + 4.5)), 1), bar((x, 22.3, z + 4.5), (x, arch(x), z + 4.5), .06, 'yeld', 4)]
    out += [lit(col(bx((0, .07, 0), (.5, .02, D), 'yel', skip=('-y',)), MAT['yel'][0]), .8), lit(col(bx((0, .04, 0), (W - 1.2, .06, D), 'concr', skip=('-y',)), (.52, .54, .57)), .35)]
    cols = [(.70, .10, .12), (.16, .32, .60), (.90, .66, .14), (.72, .52, .33), (.20, .44, .28), (.78, .60, .40)]      # shelves with goods, workbench
    for s in (-1, 1):
        for x in (12.5, 18.5, 24.5, 28.9): out += [rbox((s * x, 5.5, z), (.35, 11, .35), .04, 'yel') for z in (-18.9, -16.2)]
        for k in range(3):
            y = 1.2 + k * 3.4; out.append(rbox((s * 20.7, y, -17.5), (16.8, .25, 3.0), .05, 'alu'))
            for i in range(7): w = U(1.3, 2.0); h = U(1.2, 2.5); out.append(lit(col(bx((s * (13.6 + i * 2.35), y + .12 + h / 2, -17.5), (w, h, 2.0), 'cloths'), cols[(i * 5 + k * 2 + (s > 0)) % 6]), .4))
    out += [ball((x, 0, z), 1, 'snow', 12, 4, (a, 1.1, b), 0) for x, z, a, b in ((-31.8, -8, 1.6, 9), (32.0, 4, 1.7, 10), (-12, -20.6, 12, 1.3), (16, -20.8, 9, 1.5), (-31.6, 15, 1.2, 4), (32.0, -14, 1.3, 5))]
    out += [lit(lathe([(0, .13), (-float(U(.8, 2.4)), .015)][::-1], 'glassi', 5, 'y'), .8).moved(t=(float(x), arch(min(abs(x), 31.)) - .0, z1 + 1.62)) for x in np.linspace(-31.5, 31.5, 34) + U(-.5, .5, 34)] + [lit(ball((s * 31, 24.6, z1 + 1.2), .38, 'lampr', 8, 5), 1) for s in (-1, 1)]
    return out


# ------------------------------------------------------------------ ground vehicles
def loader():      # cargo loader with its platform up at 5.5, 10 x 4.6; the end at -X touches the aircraft
    out = [rbox((0, 1.45, 0), (9.6, .9, 3.6), .15, 'yel', 2), rbox((0, .95, 0), (8.4, .5, 2.8), .1, 'yeld'), rbox((3.9, 2.3, 0), (1.6, 1.0, 3.2), .15, 'yel', 2)] + [w for x in (-3.4, 3.2) for s in (-1, 1) for w in wheel((x, .75, s * 1.95), .75, .6)]
    for s in (-1, 1):
        z = s * 1.55; out += [rbox((.1, 3.45, z), (6.6, .36, .24), .05, 'yeld', M=rot('z', k * .46)) for k in (-1, 1)] + [lathe([(-.35, 0), (-.35, .30), (.35, .30), (.35, 0)], 'alu', 12, 'z', (.1, 3.45, z))] + [lathe([(-.25, 0), (-.25, .2), (.25, .2), (.25, 0)], 'alu', 10, 'z', (x, y, z)) for x, y in ((-2.85, 2.0), (3.0, 2.0), (-2.85, 4.9), (3.0, 4.9))]
        out += [rbox((0, 5.15, s * 2.15), (10, .6, .3), .08, 'yel'), lit(plain(bx((0, 5.0, s * 2.31), (9.4, .16, .02), 'yeld')), .6)]
    out += [bar((-1.4, 2.0, .7), (1.2, 4.8, .7), .20, 'alu', 8), bar((-1.4, 2.0, -.7), (1.2, 4.8, -.7), .20, 'alu', 8), rbox((0, 4.98, 0), (9.8, .26, 4.2), .05, 'yeld')] + [tube([(x, 5.32, -1.95), (x, 5.32, 1.95)], .17, 'alu', 8) for x in np.linspace(-4.7, 4.7, 21)]
    P = [(2.7, 1.9), (4.75, 1.9), (4.75, -1.9), (2.7, -1.9)]; out += [bar((x, 5.4, z), (x, 7.2, z), .08, 'yel') for x, z in P] + [tube([(x, y, z) for x, z in P], .08, 'yel', 6) for y in (6.4, 7.2)] + [rbox((4.4, 6.4, .9), (.5, .9, 1.0), .08, 'yeld'), lit(ball((4.75, 7.45, 1.9), .24, 'lampr', 8, 5), 1), lit(ball((4.75, 7.45, -1.9), .24, 'lampr', 8, 5), 1)]
    return out + [lit(rbox((4.72, 2.35, s * 1.1), (.14, .4, .5), .04, 'lampw'), 1) for s in (-1, 1)] + [tube([(-4.6, 1.5, 1.2), (-5.0, .5, 1.2)], .16, 'alu', 6), tube([(-4.6, 1.5, -1.2), (-5.0, .5, -1.2)], .16, 'alu', 6)]
def tug():      # tow tractor, 5 long
    out = [rbox((0, 1.30, 0), (5.0, 1.15, 3.3), .28, 'yel', 2), rbox((1.65, 2.05, 0), (1.6, .6, 2.7), .22, 'yel', 2), rbox((0, .75, 0), (4.4, .4, 2.6), .1, 'yeld'), rbox((2.52, 1.1, 0), (.25, .5, 3.0), .1, 'rubber', 2), rbox((-2.52, 1.1, 0), (.25, .5, 3.0), .1, 'rubber', 2)] + [w for x, r in ((1.55, .62), (-1.45, .78)) for s in (-1, 1) for w in wheel((x, r, s * 1.55), r, .55)]
    out += [rbox((-1.0, 2.15, s * .72), (1.1, .5, 1.1), .16, 'yeld', 2) for s in (-1, 1)] + [rbox((-1.62, 2.75, s * .72), (.28, 1.0, 1.1), .12, 'yeld', 2, rot('z', .12)) for s in (-1, 1)]
    out += [bar((x, 1.8, s * 1.42), (x + q, 4.35, s * 1.35), .10, 'yeld') for x, q in ((.85, -.25), (-2.1, .1)) for s in (-1, 1)] + [rbox((-.7, 4.45, 0), (3.3, .2, 3.1), .1, 'whitep', 2), lit(ball((-.7, 4.5, 0), 1, 'snow', 12, 3, (1.4, .28, 1.2), 0), .7), lit(ball((-1.7, 4.72, 1.0), .24, 'lampr', 8, 5), 1)]
    out += [lit(bx((.72, 3.4, 0), (.04, 1.7, 2.6), 'glassd', rot('z', .10)), .5), tube([(.62 + .1 * sin(t), 2.75 + .35 * cos(t), .72 + .35 * sin(t)) for t in np.linspace(0, TAU, 13)[:-1]], .05, 'darkm', 5, True), bar((.9, 2.2, .72), (.62, 2.75, .72), .06, 'darkm')]
    out += [lit(ball((2.45, 1.75, s * 1.05), .26, 'lampw', 9, 5, (.5, 1, 1)), 1) for s in (-1, 1)] + [lit(rbox((-2.5, 1.6, s * 1.2), (.1, .25, .5), .04, 'lampr'), 1) for s in (-1, 1)] + [bar((-2.5, .85, 0), (-3.05, .85, 0), .14, 'darkm'), rbox((2.44, 1.72, 0), (.14, .42, 1.3), .05, 'yeld')] + [rbox((2.50, 1.60 + .12 * k, 0), (.06, .05, 1.2), .02, 'alu') for k in range(3)]
    return out
def dolly():      # baggage cart, deck 4.4 x 3.2 at 1.3, drawbar towards +X
    out = [rbox((0, 1.14, 0), (4.4, .26, 3.2), .06, 'alu'), rbox((0, .88, 0), (3.6, .26, .5), .05, 'yeld')] + [w for x in (-1.4, 1.4) for s in (-1, 1) for w in wheel((x, .48, s * 1.2), .48, .36)] + [bar((x, .48, -1.2), (x, .48, 1.2), .09, 'yeld') for x in (-1.4, 1.4)]
    out += [bar((1.9, .85, 0), (2.95, .85, 0), .10, 'yeld'), tube([(2.95 + .16 * cos(t), .85, .16 * sin(t)) for t in np.linspace(0, TAU, 9)[:-1]], .05, 'darkm', 4, True)] + [tube([(x, 1.2, -1.5), (x, 2.0, -1.5), (x, 2.0, 1.5), (x, 1.2, 1.5)], .08, 'yel', 6, round_=.3) for x in (-2.1, 2.1)] + [lit(plain(bx((x, 1.14, s * 1.61), (.7, .14, .02), 'lampr'), (.9, .12, .08)), .8) for x in (-1.6, 1.6) for s in (-1, 1)]
    return out


# ------------------------------------------------------------------ control tower: 33.6 to the top of the roof; the glass (27.95 to 32.7) and the turning beacon come from the game
def tower():
    n = 40; out = [lathe([(0, 4.75), (.5, 4.7), (.9, 4.45), (24.2, 3.45), (25.4, 3.7), (26.9, 5.6), (27.6, 6.5), (28.0, 6.7), (28.25, 6.6)], 'concr', n, 'y', angle=30), lathe([(28.2, 6.65), (28.3, 0)], 'fabric', n, 'y')]
    for k in range(8): a = k * TAU / 8; e = lambda y, r: (r * cos(a), y, r * sin(a)); out.append(rbox((0, 0, 0), (.42, 23.4, .55), .1, 'whitep').moved(rot('z', .043), (4.02, 12.4, 0)).moved(rot('y', -a)))      # ribs
    for k in range(6):      # staircase windows winding up
        a = k * .82 + .6; y = 4.6 + k * 3.3; r = 4.45 - (y - .9) * .0429; M = rot('y', -a); out += [lit(col(rbox((r + .02, y, 0), (.22, 1.7, .95), .06, 'lampw'), (1, .76, .42)).moved(M), 1), rbox((r - .02, y - .98, 0), (.40, .22, 1.3), .05, 'whitep').moved(M), rbox((r - .02, y + .98, 0), (.40, .22, 1.3), .05, 'whitep').moved(M)]
    M = rot('y', -PI / 2); out += [p.moved(M) for p in (rbox((4.45, 1.9, 0), (.5, 3.6, 2.3), .08, 'whitep'), rbox((4.62, 1.8, 0), (.3, 3.2, 1.7), .06, 'redp'), rbox((5.1, 4.0, 0), (1.9, .28, 3.0), .08, 'whitep'), lit(ball((5.0, 4.16, 0), 1, 'snow', 10, 3, (.9, .3, 1.4), 0), .7), lit(ball((4.95, 3.75, 0), .22, 'lampw', 8, 5), 1), ball((4.85, 1.8, .55), .10, 'gilt', 6, 4))]
    P = [(8.05 * cos(k * TAU / 24), 8.05 * sin(k * TAU / 24)) for k in range(24)]; out += [lathe([(26.6, 5.5), (26.7, 8.2), (26.95, 8.25), (27.0, 5.6)], 'alu', n, 'y')] + [bar((x, 26.9, z), (x, 28.6, z), .06, 'yel', 4) for x, z in P] + [tube([(x, y, z) for x, z in P], .07, 'yel', 5, True) for y in (27.8, 28.6)]      # gallery with a rail
    for k in range(12): a = k * TAU / 12; out.append(bar((6.62 * cos(a), 28.1, 6.62 * sin(a)), (7.35 * cos(a), 32.8, 7.35 * sin(a)), .15, 'whitep', 5))
    out += [lathe([(32.65, 6.9), (32.7, 7.7), (33.0, 8.0), (33.35, 7.95), (33.5, 7.6), (33.55, 0)], 'whitep', n, 'y', angle=30), lit(lathe([(0, 7.4), (.02, 0)], 'whitep', n, 'y').moved(np.diag([1., -1, 1]), (0, 32.66, 0)), .4), lathe([(33.5, 0)][:0] + [(33.45, 7.5), (33.75, 7.1), (33.95, 5.2), (34.02, 2.0), (34.0, 0)], 'snow', 30, 'y').tint(lambda x, y, z: mix((.82, .89, .98), (.98, .99, 1), step(33.4, 33.9, y + .06 * wob(x, y, z, 1.))))]
    out += [lit(lathe([(0, .9), (.02, 0)], 'lampw', 14, 'y').moved(np.diag([1., -1, 1]), (x, 32.6, z)), 1) for x, z in ((0, 0), (3.6, 2.2), (-3.6, 2.2), (0, -4.2))]      # ceiling lamps
    out += [lathe([(28.3, 5.7), (30.0, 5.7), (30.15, 5.5), (30.15, 4.5), (28.3, 4.3)], 'yeld', 24, 'y', angle=30)]      # desks round the wall, screens, chairs, two controllers
    for k in range(12): a = k * TAU / 12 + .26; out.append(lit(col(rbox((0, 0, 0), (.12, .85, 1.5), .04, 'screen'), [(.35, .75, 1), (.30, 1, .55), (1, .72, .30)][k % 3]).moved(rot('z', -.15), (5.05, 30.66, 0)).moved(rot('y', -a)), 1))
    for a, c in ((1.1, (.20, .30, .55)), (2.5, (.72, .72, .70)), (4.4, (.55, .14, .16))): x, z = 3.2 * cos(a), 3.2 * sin(a); out += [col(lathe([(28.9, .5), (29.4, .62), (30.6, .55), (31.0, .2), (31.05, 0)], 'fabric', 12, 'y', (x, 0, z)), c), ball((x, 31.45, z), .42, 'skinp_', 10, 7), ball((x - .06 * cos(a), 31.55, z - .06 * sin(a)), .44, 'yeld', 10, 5, lo=.15), rbox((x, 28.7, z), (.9, .2, .9), .08, 'yeld'), bar((x, 28.3, z), (x, 28.7, z), .12, 'alu')]
    out += [lathe([(33.8, .8), (34.0, .75), (34.05, 0)], 'yeld', 14, 'y'), bar((4.6, 33.5, 1.6), (4.6, 38.6, 1.6), .11, 'whitep'), bar((-3.8, 33.5, -3.2), (-3.8, 37.4, -3.2), .10, 'whitep')] + [tube([(4.6 + s * .9, y, 1.6) for s in (-1, 1)], .05, 'whitep', 4) for y in (36.6, 37.3, 38.0)] + [lit(ball((4.6, 38.75, 1.6), .24, 'lampr', 8, 5), 1), ball((-4.4, 34.6, 2.8), 1.15, 'whitep', 16, 10), lathe([(33.4, .7), (34.0, .6)], 'alu', 12, 'y', (-4.4, 0, 2.8))]
    return out + [ball((x, 0, z), 1, 'snow', 12, 4, (a, .7, b), 0) for x, z, a, b in ((-4.2, -2, 1.6, 3), (3.6, -3.6, 2.4, 1.6), (4.6, 1.8, 1.1, 2.0))]
def beacon():      # turning lamp around the origin, white towards +X, green towards -X
    return [lathe([(-1.5, .82), (-1.4, .95), (1.4, .95), (1.5, .82)], 'yeld', 20, 'x'), rbox((0, -.45, 0), (.9, .7, 1.2), .1, 'alu'), lit(ball((1.42, 0, 0), .80, 'lampw', 14, 8, (.45, 1, 1)), 1), lit(ball((-1.42, 0, 0), .80, 'lampg', 14, 8, (.45, 1, 1)), 1)] + [lathe([(x - .06, .97), (x, 1.02), (x + .06, .97)], 'alu', 20, 'x') for x in (-1.0, 0, 1.0)]


# ------------------------------------------------------------------ windsock and radar
def windpole(): return [lathe([(0, 1.5), (.5, 1.45), (.6, 1.3), (.62, 0)], 'concr', 20, 'y'), lathe([(.5, .34), (10.9, .22), (11.0, 0)], 'whitep', 12, 'y')] + [lathe([(y, .31), (y + 1.4, .295)], 'redp', 12, 'y') for y in (1.4, 4.4, 7.4)] + [lathe([(10.2, .30), (10.6, .30)], 'alu', 12, 'y'), lit(ball((0, 11.3, 0), .30, 'lampr', 10, 6), 1), ball((.3, .1, .2), 1, 'snow', 12, 3, (2.0, .38, 1.8), 0)]
def sock():      # around the ring's middle at the origin of the pole's top, blown towards +X, drooping a little
    n, m = 20, 26; P, c = [], []
    for i in range(m): t = i / (m - 1); x = .35 + 6.6 * t; r = 1.28 - .66 * t; dy = -1.05 * t ** 2; P.append([(x, dy + r * (1 + .05 * sin(3 * a + 8 * t) * t) * cos(a), r * (1 + .05 * sin(3 * a + 8 * t) * t) * sin(a)) for a in np.linspace(0, TAU, n + 1)])
    p = sheet(P, 'sockm', angle=60); mid = p.V[p.F].mean(1); out = p.N.mean(1); ctr = np.stack([mid[:, 0], -1.05 * ((mid[:, 0] - .35) / 6.6) ** 2, 0 * mid[:, 0]], 1)
    if (out * (mid - ctr)).sum() < 0: p = sheet([r[::-1] for r in P], 'sockm', angle=60)
    p.C = np.repeat(np.where((np.floor((p.V[p.F].mean(1)[:, 0] - .35) / 6.6 * 5) % 2 == 0)[:, None], (.97, .36, .06), (.95, .95, .93))[:, None], 3, 1); p.lit = .5
    return [p, tube([(.35, 1.28 * cos(a), 1.28 * sin(a)) for a in np.linspace(0, TAU, 21)[:-1]], .09, 'alu', 5, True), bar((0, 0, 0), (.35, 1.28, 0), .06, 'alu', 4), bar((0, 0, 0), (.35, -1.28, 0), .06, 'alu', 4), lathe([(-.5, .30), (.5, .30)], 'alu', 10, 'y')]
def radarbase():      # hut in the red and white squares of an airfield, 4.4 x 3.8, with the pedestal of its aerial; low enough for a wing to pass over
    out = [rbox((0, 1.15, 0), (4.4, 2.1, 3.8), .08, 'whitep'), rbox((0, .08, 0), (4.8, .16, 4.2), .04, 'concr'), rbox((0, 2.26, 0), (4.8, .20, 4.2), .06, 'redp')]
    for ax, w in ((0, 4.4), (1, 3.8)):
        n = 6 if ax == 0 else 5; c = w / n
        for s in (-1, 1):
            for i in range(n):
                for k in range(3):
                    if (i + k) % 2: continue
                    a, b = -w / 2 + i * c, -w / 2 + (i + 1) * c; d = s * ((3.8 if ax == 0 else 4.4) / 2 + .02); y0, y1 = .16 + k * .67, .16 + (k + 1) * .67; q = (lambda u, y: (u, y, d)) if ax == 0 else (lambda u, y: (d, y, u)); out.append(lit(plain(sheet([[q(a, y), q(b, y)] for y in (y0, y1)], 'redp', up=(0, 0, s) if ax == 0 else (s, 0, 0))), .6))
    out += [rbox((-.6, .98, 1.95), (1.0, 1.7, .10), .03, 'panel'), ball((-.25, .95, 2.05), .07, 'gilt', 6, 4), lit(rbox((1.1, 1.35, 1.95), (.9, .6, .10), .03, 'lampw'), 1), lit(ball((-.6, 1.98, 2.1), .13, 'lampw', 8, 5), 1), lathe([(2.3, .75), (2.45, .7), (3.0, .45), (3.25, .42), (3.3, 0)], 'yeld', 14, 'y')]
    f = Field((-2.6, 2.6), (2.2, 3.0), (-2.3, 2.3), .10); th = .34 + .10 * wob(f.X * 1.2, 0 * f.Y, f.Z * 1.2, 1.); d = smax(np.abs(f.Y - 2.36 - th / 2) - th / 2, np.maximum(np.abs(f.X) - 2.36 - .06 * np.sin(f.Z * 3), np.maximum(np.abs(f.Z) - 2.06 - .06 * np.sin(f.X * 3.1), .8 - np.hypot(f.X, f.Z))), .35)
    return out + [lit(solid(f, d, 'snow', 420, sym=False, longest=1.4, hard=60).tint(lambda x, y, z: mix((.82, .89, .98), (.98, .99, 1), step(2.35, 2.7, y))), .5), lit(ball((2.15, 2.55, 1.85), .16, 'lampr', 8, 5), 1), lit(ball((-2.15, 2.55, -1.85), .16, 'lampr', 8, 5), 1)] + [ball((x, 0, z), 1, 'snow', 10, 3, (a, .4, b), 0) for x, z, a, b in ((-2.3, -.4, .7, 1.7), (1.2, -2.0, 1.6, .7), (2.3, 1.0, .6, 1.2))]
def radardish():      # turning aerial around the origin, 9 wide, looking towards +Z
    dep = lambda x, y: .055 * x * x + .16 * y * y - 1.0; out = []; X = np.linspace(-4.5, 4.5, 17); hh = lambda x: 1.3 * (1 - .35 * (abs(x) / 4.5) ** 3)
    for s in (1, -1): out.append(lit(col(sheet([[(x, v * hh(x), dep(x, v * hh(x)) + s * .03) for x in X] for v in np.linspace(-1, 1, 7)], 'whitep', up=(0, 0, s)), (.84, .86, .89) if s > 0 else (.62, .65, .70)), .5))
    for v in np.linspace(-1, 1, 7): out.append(tube([(x, v * hh(x), dep(x, v * hh(x)) + .05) for x in X], .055 if abs(v) < 1 else .11, 'whitep' if abs(v) < 1 else 'redp', 4 if abs(v) < 1 else 6))
    for x in np.linspace(-4.5, 4.5, 7): out.append(tube([(x, v * hh(x), dep(x, v * hh(x)) - .12) for v in (-1, -.5, 0, .5, 1)], .09, 'redp' if abs(x) > 4 else 'alu', 5))
    return out + [tube([(0, -1.2, -.8), (0, -1.5, .6), (0, -.5, 2.0)], .10, 'alu', 6, round_=.5), rbox((0, -.25, 2.1), (.8, .6, .5), .1, 'redp'), lathe([(-1.0, .55), (-.4, .5), (-.3, .3), (0, 0)], 'yeld', 14, 'y', (0, 0, -.9)), bar((0, -.4, -.9), (0, -1.0, -.2), .3, 'alu', 8), rbox((0, .1, -1.5), (1.4, .9, .9), .12, 'panel')]


# ------------------------------------------------------------------ freight container: 16 x 6.4 x 6.4 in the instance's colour; the snow on top is a model of its own
def container():
    L, H = 16., 6.4; out = [lit(bx((0, H / 2, 0), (L - .9, H - .5, H - 1.1), 'boxc'), .3)]      # (this plain box alone casts the shadow)
    for s in (-1, 1):
        r = lit(col(ribbed(L - 1.0, H - 1.1, .60, .20, 'boxc', .55), (.96, .96, .96)), .4); out.append(r.moved(np.diag([1., 1, 1]) if s > 0 else np.diag([-1., 1, -1]), (0, 0, s * (H / 2 - .26))))
        out += [lit(col(rbox((0, y, s * (H / 2 - .16)), (L, .5, .32), .06, 'boxc'), (.80, .80, .80)), .55) for y in (.3, H - .27)] + [lit(col(rbox((x, H / 2, s * (H / 2 - .22)), (.5, H - .1, .44), .06, 'boxc'), (.80, .80, .80)), .55) for x in (-L / 2 + .25, L / 2 - .25)]
        out += [lit(text('FRET', 2.9, 'cloths', (.95, .95, .94), 5.4).moved(np.eye(3) if s > 0 else rot('y', PI), (s * -2.9, 3.5, s * (H / 2 + .02))), .9), lit(col(bx((s * 5.4, 4.7, s * (H / 2 - .04)), (2.6, 1.3, .06), 'cloths'), (.93, .93, .92)), .9)] + [lit(col(bx((s * (5.4 - .2 * k), 5.05 - .35 * k, s * (H / 2 - .02)), (2.1 - .4 * k, .16, .06), 'cloths'), (.15, .16, .18)), .9) for k in range(3)]
        out += [bx((x, y, s * (H / 2 - .2)), (.62, .5, .5), 'alu', skip=()) for x in (-L / 2 + .28, L / 2 - .28) for y in (.25, H - .24)]
    out += [lit(col(ribbed(H - .9, H - 1.0, .6, .18, 'boxc', .5), (.92, .92, .92)), .4).moved(rot('y', -PI / 2), (-L / 2 + .22, 0, 0)), lit(col(rbox((0, H - .15, 0), (L - .3, .2, H - .3), .04, 'boxc'), (.9, .9, .9)), .7), rbox((0, .22, 0), (L - .4, .3, H - .4), .04, 'yeld')]
    for s in (-1, 1): out += [lit(col(rbox((L / 2 - .22, H / 2, s * 1.5), (.22, H - .9, 2.85), .05, 'boxc'), (.92, .92, .92)), .6)] + [lit(col(bx((L / 2 - .10, y, s * 1.5), (.10, .10, 2.7), 'boxc'), (.70, .70, .70)), .5) for y in (1.7, 3.2, 4.7)] + [tube([(L / 2 + .06, .45, s * z), (L / 2 + .06, H - .45, s * z)], .08, 'alu', 4) for z in (.7, 2.2)] + [bx((L / 2 + .10, 2.6, s * (z + .3)), (.10, .14, .8), 'alu') for z in (.7, 1.6)] + [lit(col(rbox((L / 2 - .2, y, 0), (.4, .5, H), .05, 'boxc'), (.80, .80, .80)), .55) for y in ((.3,) if s < 0 else (H - .27,))]
    return out
def boxsnow():
    f = Field((-8.6, 8.6), (6.2, 7.6), (-3.7, 3.7), .13); th = .72 + .20 * wob(f.X * .6, 0 * f.Y, f.Z * .6, 1.) + .1 * wob(f.X * 1.5, 0 * f.Y, f.Z * 1.5, 1.); d = smax(np.abs(f.Y - 6.38 - th / 2) - th / 2, np.maximum(np.abs(f.X) - 7.95 - .12 * np.sin(f.Z * 1.7), np.abs(f.Z) - 3.18 - .13 * np.sin(f.X * 1.2) - .08 * np.sin(f.X * 2.7)), .7); return [lit(solid(f, d, 'snow', 420, sym=False, longest=3, hard=60).tint(lambda x, y, z: mix((.82, .89, .98), (.98, .99, 1), step(6.3, 7.0, y))), .5)]


# ------------------------------------------------------------------ small things on the airfield
def fieldlight(): return [lathe([(0, .52), (.10, .50), (.16, .33), (.40, .36)], 'yel', 8, 'y'), lit(lathe([(.38, .34), (.66, .32), (.86, .16), (.90, 0)], 'domeany', 8, 'y', angle=80), 1)]
def stoplight():      # guard light where aircraft cross, facing +X, low enough for engines to pass over; its two lamps (at .92) come from the game
    out = [rbox((0, .10, 0), (1.9, .24, 3.2), .08, 'concr'), rbox((-.05, .92, 0), (.9, 1.05, 2.7), .14, 'yel', 2)] + [bar((-.05, .2, z), (-.05, .5, z), .16, 'yeld', 8) for z in (-.9, .9)]
    for z in (-.66, .66): out += [lathe([(.36, 0), (.38, .54), (.46, .54), (.47, .44)], 'yeld', 18, 'x', (0, .92, z)), lit(sheet([[(x, .92 + .56 * cos(a), z + .56 * sin(a)) for a in np.linspace(-1.5, 1.5, 11)] for x in (.40, .95)], 'yeld', up=(0, 1, 0), angle=60), .3), lit(sheet([[(x, .92 + .53 * cos(a), z + .53 * sin(a)) for a in np.linspace(-1.5, 1.5, 11)] for x in (.40, .95)], 'darkm', up=(0, -1, 0), angle=60), .3), lathe([(1.42, .40), (1.52, .38), (1.53, 0)], 'yeld', 12, 'y', (-.10, 0, z))]
    return out + [ball((-.9, 0, .4), 1, 'snow', 12, 3, (.7, .35, 1.5), 0), ball((.2, .05, -1.6), 1, 'snow', 10, 3, (.9, .3, .4), 0)]
def taxisign():      # lit board beside the taxiway, 3.6 wide, 2 high, read from +Z
    return [rbox((0, .08, 0), (4.0, .18, 1.0), .05, 'concr'), rbox((0, 1.15, 0), (3.7, 1.6, .55), .08, 'yeld'), lit(col(rbox((0, 1.15, .27), (3.4, 1.3, .06), .02, 'lampw'), (1, .72, .10)), 1), lit(col(rbox((0, 1.15, -.27), (3.4, 1.3, .06), .02, 'lampw'), (1, .72, .10)), 1), lit(text('HAL 1', 1.15, 'yeld', (.05, .05, .05), 2.1).moved(t=(-.45, 1.15, .315)), 1)] + [lit(p, 1) for p in [col(extr([(1.55, 0), (1.1, .42), (1.1, -.42)], 0, .02, 'yeld'), (.05, .05, .05)).moved(t=(0, 1.15, .30)), col(bx((.92, 1.15, .31), (.40, .22, .02), 'yeld'), (.05, .05, .05))]] + [lit(ball((0, 1.95, 0), 1, 'snow', 12, 3, (1.7, .16, .24), 0), .7), ball((.3, 0, -.5), 1, 'snow', 12, 3, (1.8, .3, .5), 0)]
def loadramp():      # steel ramp: 0 at x = -4.5 to 2.4 at 4.5, then down over .8; 17 wide
    s = 2.4 / 9; M = rot('z', math.atan(s)); L = math.hypot(9, 2.4); P = lambda pts, y, c, m='yeld': (lambda p: lit(col(p, c), 1))((lambda q: (setattr(q, 'mat', m), q)[1])(tri(pts, y)).moved(M, (-4.5, 0, 0))); W = 8.5
    out = [lit(col(sheet([[(x, (x + 4.5) * s, z) for z in np.linspace(-W, W, 9)] for x in np.linspace(-4.5, 4.5, 5)], 'yeld'), (.21, .215, .23)), 1), lit(col(sheet([[(4.5, 2.4, z) for z in (-W, W)], [(5.3, 0, z) for z in (-W, W)]], 'yel', up=(1, .3, 0)), MAT['yel'][0]), .6)]
    for q in (-1, 1): out.append(lit(plain(sheet([[(-4.5, 0, q * W), (4.5, 0, q * W), (5.3, 0, q * W)], [(-4.5, 0, q * W), (4.5, 2.4, q * W), (5.3, 0, q * W)]], 'yel', up=(0, 0, q))), .6))
    for i in range(15):      # raised tread, in pairs turned against each other
        for j in range(25):
            x, z = .75 + i * .56, -6.35 + j * .53; k = .7 if (i + j) % 2 else -.7; u, v = np.array((cos(k), sin(k))) * .19, np.array((-sin(k), cos(k))) * .045; out.append(P([tuple(np.array((x, z)) + a * u + b * v) for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1))][::-1], .035, (.46, .47, .50)))
    for q in (-1, 1):      # warning stripes along both sides
        z0, z1 = q * 6.75, q * W; out.append(P([(0, min(z0, z1)), (0, max(z0, z1)), (L, max(z0, z1)), (L, min(z0, z1))], .03, MAT['yel'][0], 'yel'))
        for i in range(7): x = .1 + i * 1.32; out.append(P([(x, z0), (min(x + .66, L), z0), (min(x + 1.26, L), z1), (x + .60, z1)][::q], .05, (.09, .09, .095)))
    for x0 in (3.1, 5.9): out += [P([(x0 + 1.6, 0), (x0 + .1, 0), (x0 - 2.0, k * 3.7), (x0 - .5, k * 3.7)][::k], .06, MAT['yel'][0], 'yel') for k in (-1, 1)]
    return out + [tube([(-4.52, .10, -W), (-4.52, .10, W)], .13, 'alu', 7), tube([(4.55, 2.40, -W), (4.55, 2.40, W)], .13, 'alu', 7)] + [lit(ball((4.6, 2.55, q * (W - .1)), .24, 'lampr', 8, 5), 1) for q in (-1, 1)]
def cone():      # 3.4 high on a foot 2.6 wide
    return [rbox((0, .17, 0), (2.6, .34, 2.6), .14, 'rubber', 2), lathe([(.30, 1.16), (.42, 1.02), (1.25, .76), (1.27, .77), (2.0, .54), (2.02, .55), (2.75, .32), (3.25, .17), (3.38, .14), (3.4, 0)], 'conem', 24, 'y', angle=50), lathe([(1.32, .772), (1.95, .580)], 'reflex', 24, 'y'), lathe([(2.35, .465), (2.75, .345)], 'reflex', 24, 'y')]
def golden(p): p.C = p.C * np.array(MAT['bandg'][0]) / max(float(p.C.max()), .01); return p
def parcel(): return xmas.gift() + [p.moved(mat='bandg') for p in xmas.ribbon()] + [golden(p.moved(t=(0, 4, 0), mat='bandg')) for p in xmas.bowm()]      # present in one piece, 5 x 4 x 5, paper in the instance's colour


PROPS = dict(taxisign=taxisign, freighter=freighter, hangar=hangar, loader=loader, tug=tug, dolly=dolly, tower=tower, beacon=beacon, windpole=windpole, sock=sock, radarbase=radarbase, radardish=radardish, container=container, boxsnow=boxsnow, fieldlight=fieldlight, stoplight=stoplight, loadramp=loadramp, cone=cone, parcel=parcel)
