"""Mëllerdall Icefall: sandstone towers and blocks under snow, the Schiessentümpel bridge with its frozen falls and pool, overhangs with icicles, falling ice, snow kicker, trail signs. In table units (about 1 cm)."""
from xmas import *
import xmas, gingerbread
from toybox import extr
RG = np.random.default_rng(77); R = RG.uniform
# 26 stone, 28 weathered wood along X, 31 sugar and snow
MAT.update(rockx=((.80, .62, .40), .92, 0, 0, 26), mortar=((.52, .44, .33), .95, 0, 0, 26), icex=((1, 1, 1), .13, 0, 1, 0), icem=((1, 1, 1), .30, 0, .6, 0), snowx=((.95, .97, 1.0), .80, 0, 0, 31), dye=((.16, .42, .78), .8, 0, 0, 0), signy=((.95, .73, .10), .40, 0, .5, 0), signk=((.09, .08, .08), .5, 0, .2, 0), signw=((.96, .95, .92), .45, 0, .4, 0), signr=((.80, .10, .12), .45, 0, .4, 0), postw=((.44, .29, .18), .85, 0, 0, 28), boardw=((.36, .22, .13), .7, 0, .15, 28), creamx=((.97, .90, .74), .6, 0, .1, 0), boltx=((.55, .55, .56), .4, .8, 0, 0))
SNOW, SHADE = np.array((.97, .985, 1.0)), np.array((.78, .86, .97))
SANDS = [(.82, .64, .40), (.74, .55, .33), (.87, .72, .49), (.68, .49, .30), (.79, .60, .36)]
ICE = [(.40, .69, .87), (.66, .86, .96), (.93, .98, 1.0)]


def snowed(p, lo=.50, hi=.78, k=1., where=None):      # snow on whatever faces up; where(x, y, z): less of it
    V, N = p.V[p.F].reshape(-1, 3), p.N.reshape(-1, 3); w = step(lo, hi, N[:, 1] + .10 * wob(*V.T, 1.1)) * k
    if where is not None: w = w * where(*V.T)
    p.C = lay(p.C.reshape(-1, 3), SNOW, w).reshape(-1, 3, 3); return p


def snowtint(x, y, z): return mix(SHADE, SNOW, .62 + .45 * wob(x, y, z, .7))


def sand(w, h, seed, tris, ks, cap_=1., lean=0., sx=1., sz=1., clefts=1, holes=6, res=None, power=3.4):
    """A weathered sandstone tower: beds of rock one over the other with worn seams, clefts, honeycomb hollows, moss at the foot, snow on top."""
    rg = np.random.default_rng(seed); u = rg.uniform; m = max(ks) * 1.22; res = res or w / 34; f = Field((-w * m * sx - abs(lean) * h, w * m * sx + abs(lean) * h), (-.5, h + .30 * w), (-w * m * sz, w * m * sz), res); n = len(ks); th = np.array([u(.75, 1.3) for _ in ks]); yb = np.r_[0, np.cumsum(th)] / th.sum() * h
    ys, vs = [], []
    for i, k in enumerate(ks): ys += [yb[i] + .012 * h, yb[i + 1] - .012 * h]; vs += [k, k * u(.95, 1.04)]
    K = np.interp(f.Y, ys, vs); seam = sum(np.exp(-((f.Y - b) / (.018 * h + .10)) ** 2) for b in yb[1:-1]); ox = np.interp(f.Y, yb, [0] + [u(-.05, .05) * w for _ in range(n)]) + lean * f.Y; oz = np.interp(f.Y, yb, [0] + [u(-.05, .05) * w for _ in range(n)])
    X, Z = (f.X - ox) / sx, (f.Z - oz) / sz; c, s = cos(seed * 1.3), sin(seed * 1.3); a, b = X * c + Z * s, Z * c - X * s; r = (np.abs(a) ** power + np.abs(b * 1.12) ** power) ** (1 / power)
    o = seed * 3.7; side = r - w * K * (1 + .075 * wob(f.X * 5 / w + o, f.Y * 2.2 / w, f.Z * 5 / w, .8)) + .085 * w * seam
    for j in range(5): q = j / 5 * TAU + u(-.4, .4); side = smax(side, X * cos(q) + Z * sin(q) - w * K * u(.90, 1.02), .10 * w)
    side = side + .012 * w * np.sin((f.Y + .16 * f.X) * TAU / (.052 * h + .30)) + .016 * w * wob(f.X * 5 / w, f.Y * 5 / w + o, f.Z * 5 / w, 2.4)
    for j in range(clefts): q = u(0, PI); e = np.abs(X * cos(q) + Z * sin(q) - u(-.3, .3) * w + .05 * w * np.sin(f.Y * 4 / w)) - .035 * w; side = smax(side, -np.maximum(e, .60 * w * K - r), .04 * w)
    for j in range(holes): q = u(0, TAU); y0 = yb[min(n - 1, 1 + j % max(1, n - 1))] + .5 * th[min(n - 1, 1 + j % max(1, n - 1))] / th.sum() * h + u(-.08, .08) * h; rr = w * np.interp(y0, ys, vs) * .98; side = smax(side, -f.ball((rr * cos(q) * sx + lean * y0, y0, rr * sin(q) * sz), 1, (.13 * w * u(.7, 1.3), .10 * w * u(.7, 1.3), .13 * w * u(.7, 1.3))), .05 * w)
    topy = h + .03 * w * wob(f.X * 5 / w, f.Y * 0, f.Z * 5 / w + o, 1.0); d = smax(side * .85, f.Y - topy, .08 * w); d = np.maximum(d, -.3 - f.Y)
    def tc(x, y, z):
        i = np.clip(np.searchsorted(yb, y) - 1, 0, n - 1); c_ = np.array([SANDS[(j + seed) % 5] for j in range(n)])[i]; c_ = c_ * (1 + .09 * np.sin((y + .16 * x) * TAU / (.052 * h + .30)))[:, None]; c_ = lay(c_, (.40, .29, .19), .55 * sum(np.exp(-((y - b_) / (.03 * h)) ** 2) for b_ in yb[1:-1])); c_ = lay(c_, (.36, .27, .20), .40 * step(.30, .75, wob(x * 5 / w + o, y * .7 / w, z * 5 / w, 1.7)))
        return lay(c_, (.36, .42, .19), .72 * step(.22, .02, y / h + .10 * wob(x * 5 / w, y, z * 5 / w, 1.2)))
    out = [cut_base(snowed(solid(f, d, 'rockx', tris, sym=False, longest=w * .5, hard=60).tint(tc), .50, .80), -.12)]
    if cap_:
        t = cap_ * w; yh = h - .02 * w; sn = smax(side - .05 * w + .02 * w * wob(f.X * 5 / w, f.Y * 0, f.Z * 5 / w, 2.0), f.Y - (topy + .15 * t * (1 - .5 * np.clip(r / w / ks[-1], 0, 1.2) ** 3) + .022 * w * wob(f.X * 5 / w, f.Y * 0, f.Z * 5 / w + 3, 1.6)), .16 * t); sn = smax(sn, yh - f.Y, .04 * w); out.append(lit(solid(f, sn, 'snowx', int(tris * .28) + 60, sym=False, longest=w * .6).tint(snowtint), .5))
    return out


def icicle(x, y, z, L, r, lx=0., lz=0.):      # hanging from (x, y, z)
    p = tube([(x, y + .15, z), (x + lx * .3, y - L * .35, z + lz * .3), (x + lx * .7, y - L * .72, z + lz * .7), (x + lx, y - L, z + lz)], [r, r * .72, r * .40, .02], 'icex', 6, caps=False); return lit(p.tint(lambda a, b, c: mix(ICE[2], ICE[0], .15 + .55 * (y - b) / L)), .55)


def icetint(x, y, z): return lay(mix(ICE[0], ICE[1], .55 + .55 * wob(x, y * .4, z, 1.3)), ICE[2], .75 * step(.15, .75, wob(x + 4, y * .5, z, 2.1)))


def tower(k): return [lambda: sand(8., 22., 3, 2300, [1.04, .98, .82, 1.02, 1.12, .90], clefts=2, holes=9), lambda: sand(8., 22., 8, 2300, [1.10, .92, 1.0, .80, .96], clefts=2, holes=8, sz=.86), lambda: sand(8., 22., 14, 2300, [1.0, 1.10, .86, .78, 1.06, 1.14], clefts=1, holes=10, sx=.9)][k]()
def rock(k): return [lambda: sand(5.5, 8.5, 5, 1150, [1.08, .92, 1.0], clefts=1, holes=4), lambda: sand(5.5, 8.5, 11, 1150, [1.0, 1.12], clefts=1, holes=4, sz=.82), lambda: sand(5.5, 8.5, 21, 1150, [1.14, .98, .80], clefts=1, holes=3, sx=.88)][k]()


# ------------------------------------------------------------------ Schiessentümpel, in the bridge's own coordinates: X along it, falls towards +Z
AR, ar, SP, TOP = (-15.5, 0., 15.5), 5.5, 6., 15.5
def pillow(x0, x1, z0, z1, y, h, tris, seed=0., res=.17):      # snow lying on a ledge
    f = Field((x0 - .4, x1 + .4), (y - .25, y + h * 1.5), (z0 - .4, z1 + .4), res); cx, cz, a, b = (x0 + x1) / 2, (z0 + z1) / 2, (x1 - x0) / 2, (z1 - z0) / 2; e = smax(np.abs(f.X - cx) - a, np.abs(f.Z - cz) - b + .10 * wob(f.X + seed, 0 * f.Y, f.Z, 1.1), .3)
    d = smax(e, f.Y - y - h * (1 + .22 * wob(f.X * .8 + seed, 0 * f.Y, f.Z * .8, .9)), h * .9); return lit(solid(f, np.maximum(d, y - .12 - f.Y), 'snowx', tris, sym=False, longest=4).tint(snowtint), .6)


def stone_(P, z, dep=.16):      # dressed stone with a bevelled edge: outline (x, y) anticlockwise, face at z towards +Z
    P = np.array(P, float); m = P.mean(0); n = len(P); q = P + (m - P) / np.linalg.norm(m - P, axis=1)[:, None] * .20; V = [(x, y, z - dep) for x, y in P] + [(x, y, z) for x, y in q] + [(*m, z + .02)]; F = []
    for i in range(n): j = (i + 1) % n; F += [[i, j, n + j], [i, n + j, n + i], [n + i, n + j, 2 * n]]
    c = np.array(SANDS[RG.integers(5)]) * R(.90, 1.08); return lit(smooth_part(V, F, 'rockx', 18).tint(lambda x, y, z: np.tile(c, (len(x), 1)) * (.94 + .10 * step(0, 14, y))[:, None]), .62)


def bridge():
    f = Field((-25.2, 25.2), (-.1, 13.9), (-3.45, 3.45), .19); d = np.maximum(np.maximum(np.abs(f.X) - 25, np.abs(f.Z) - 3.28), f.Y - 13.7)
    for c in AR: d = np.maximum(d, -np.where(f.Y > SP, np.hypot(f.X - c, f.Y - SP) - ar, np.abs(f.X - c) - ar))
    out = [solid(f, d, 'mortar', 1300, longest=5)]; nr = 10; hh = 13.4 / nr
    for j in range(nr):
        v0, v1 = j * hh + .05, (j + 1) * hh - .05; lev = max(v0, SP) if v1 > SP else SP; hc = math.sqrt(max(0, (ar + 1.35) ** 2 - (lev - SP) ** 2)); ed = [-25]
        for c in AR: ed += [c - hc, c + hc]
        ed.append(25)
        for a, b in zip(ed[::2], ed[1::2]):
            n = max(1, int(round((b - a) / 2.7))); cuts = np.linspace(a, b, n + 1); cuts[1:-1] += R(-.45, .45, n - 1) + (.6 if j % 2 else -.6) * (n > 2); out += [stone_([(p + .05, v0), (q - .05, v0), (q - .05, v1), (p + .05, v1)], 3.42 + R(-.05, .08)) for p, q in zip(cuts, cuts[1:]) if q - p > .35]
    for c in AR:      # rings of wedge stones with a proud keystone
        t = np.linspace(0, PI, 14)
        for i, (a, b) in enumerate(zip(t, t[1:])): k = i == 6; o = ar + (1.75 if k else 1.25); a, b = a + .012, b - .012; out.append(stone_([(c + ar * cos(a), SP + ar * sin(a)), (c + o * cos(a), SP + o * sin(a)), (c + o * cos(b), SP + o * sin(b)), (c + ar * cos(b), SP + ar * sin(b))], 3.95 if k else 3.68, .5))
        out += [lit(col(rbox((c + s * (ar + .55), SP - .28, 3.2), (1.5, .62, 1.3), .10, 'rockx'), SANDS[2]), .6) for s in (-1, 1)]
    out += [lit(col(rbox((0, 13.62, 0), (50.9, .62, 7.7), .14, 'rockx'), SANDS[1]), .55)]
    for s in (-1, 1):      # parapets out of upright blocks under a coping, snow on both
        ed = np.linspace(-25, 25, 18); out += [lit(col(rbox(((a + b) / 2, 14.75, s * 3.2), (b - a - .10, 1.75, .95), .12, 'rockx'), np.array(SANDS[RG.integers(5)]) * R(.92, 1.08)), .6) for a, b in zip(ed, ed[1:])]
        ed = np.linspace(-25.4, 25.4, 13); out += [lit(col(rbox(((a + b) / 2, 15.80, s * 3.2), (b - a - .08, .42, 1.4), .10, 'rockx'), np.array(SANDS[2]) * R(.94, 1.06)), .6) for a, b in zip(ed, ed[1:])]; out.append(pillow(-25.2, 25.2, s * 3.2 - .66, s * 3.2 + .66, 16.0, .62, 520, s * 5))
    deck = pillow(-25.3, 25.3, -2.7, 2.7, 13.9, .55, 420); deck.tint(lambda x, y, z: lay(snowtint(x, y, z), (.70, .78, .90), .55 * step(.9, .3, np.abs(np.abs(z + .3 * np.sin(x * .35)) - .5)) * step(-.2, .4, np.sin(x * 3.4)))); out.append(deck)
    up = np.array([[1., 0, 0], [0, 0, 1], [0, 1, 0]])      # x, z -> plan
    for px in (-7.75, 7.75):      # pointed piers against the current
        for j in range(6): c = np.array(SANDS[(j * 2) % 5]) * R(.92, 1.05); g = .06 * (j % 2); out.append(lit(col(extr([(px - 2.0 + g, 3.3), (px + 2.0 - g, 3.3), (px + 1.1, 5.0), (px, 5.75 - g), (px - 1.1, 5.0)][::-1], j * 1.42, j * 1.42 + 1.36, 'rockx').moved(up), c), .6))
        out.append(pillow(px - 1.9, px + 1.9, 3.3, 5.4, 8.5, 1.1, 220, px))
    # the falls, frozen: organ pipes of ice out of each arch, spreading into a mound at the foot, icicles from the crown
    for n, c in enumerate(AR):
        g = Field((c - 7.2, c + 7.2), (-.1, 11.6), (.4, 10.6), .165); d = None
        for i in range(9):
            dx = (i - 4) * 1.14 + R(-.18, .18); yt = min(10.9, SP + math.sqrt(max(.1, (ar - .3) ** 2 - dx * dx)) - .1) - R(0, .5); z1 = 5.3 + R(-.5, .9) + .10 * (4 - abs(i - 4)); t = np.clip((yt - g.Y) / yt, 0, 1); zc = 2.2 + (z1 - 2.2) * t ** 1.7; xc = c + dx * (1 + .22 * t); q = np.sqrt((g.X - xc) ** 2 + (g.Z - zc) ** 2) - (.62 + .55 * t + .10 * np.sin(g.Y * 2.4 + i * 1.9) + .05 * np.sin(g.Y * 5.3 + i)); q = smax(q, g.Y - yt, .8); d = q if d is None else smin(d, q, .45)
        for x, z, a, b, e in ((0, 6.6, 5.6, 2.0, 2.9), (-3.2, 8.0, 2.4, 1.2, 1.7), (3.4, 7.9, 2.6, 1.4, 1.8), (.6, 8.7, 2.0, .8, 1.3)): d = smin(d, g.ball((c + x, 0, z), 1, (a, b, e)), .9)
        d = d + .05 * wob(g.X + n * 5, g.Y * .5, g.Z, 2.2); ice = solid(g, np.maximum(d * .9, -g.Y), 'icex', 1600, sym=False, longest=2.6, hard=60); ice.tint(lambda x, y, z: lay(icetint(x + n * 7, y, z), ICE[2], .75 * step(2.4, .4, y) + .45 * step(8, 10.6, y))); out.append(lit(ice, .45))
        out += [icicle(c + dx, SP + math.sqrt(ar * ar - dx * dx) + .1, 3.75 + R(-.1, .15), L, .24 + .05 * L) for dx, L in ((-4.6, 1.6), (-3.7, 2.9), (-2.7, 1.5), (-1.6, 3.4), (-.5, 1.7), (.7, 2.3), (1.9, 3.7), (3.0, 1.8), (4.1, 2.6))]
    out += [icicle(x, 13.35, 3.72, R(.8, 2.4), .20 + R(0, .10)) for x in np.r_[np.linspace(-24, -21, 4), (-9.2, -8.1, -6.6, 7.0, 8.4, 9.1), np.linspace(21.2, 24, 4)]]
    return out


def cliff():      # the ledge the brook comes down from, behind the bridge: two rocks and the frozen brook between them; origin as the bridge
    A = [p.moved(np.eye(3), (-17.5, 0, -12.5)) for p in sand(8.2, 19.5, 31, 2600, [1.06, .96, 1.08, .90, 1.04], sx=1.42, sz=.96, clefts=2, holes=8, res=.30)]; B = [p.moved(np.eye(3), (18.5, 0, -12.8)) for p in sand(8.2, 17., 36, 2400, [1.04, 1.10, .92, 1.02], sx=1.34, sz=.94, clefts=2, holes=8, res=.30)]
    C = [p.moved(np.eye(3), (.5, 0, -13.2)) for p in sand(8., 13.2, 40, 1300, [1.0, 1.05, .98], sx=1.25, sz=.88, clefts=0, holes=0, cap_=0, res=.32)]
    g = Field((-9.5, 10.5), (12.2, 15.2), (-21, -4.0), .2); w = 2.3 + .5 * np.sin(g.Z * .8); mid = .6 * np.sin(g.Z * .45); bed = np.abs(g.X - mid) - w; d = smax(smax(np.abs(g.X - .5) - 8.6, np.abs(g.Z + 12.6) - 7.2 + .3 * wob(g.X, 0 * g.Y, g.Z, .8), 1.2), g.Y - (13.2 + 1.0 * step(0, 2.2, bed) + .25 * wob(g.X, 0 * g.Y, g.Z, .7)), .7); sn = solid(g, np.maximum(d, 12.8 - g.Y), 'snowx', 900, sym=False, longest=3).tint(snowtint); out = A + B + C + [lit(sn, .55)]
    z = np.linspace(-19.6, -5.2, 13); out.append(lit(sheet([[(.6 * sin(q * .45) + s * (2.3 + .5 * sin(q * .8)), 13.42, q) for s in np.linspace(-1, 1, 7)] for q in z], 'icex', [[np.array(ICE[0]) * .9 if abs(s) < .5 else ICE[1] if abs(s) < .9 else ICE[2] for s in np.linspace(-1, 1, 7)] for q in z]), .7)); return out


def pond():      # its pool, frozen over: 48 x 26, dark in the middle, cracks, snow blown onto it, stones round the shore
    K_ = lambda a: 1 + .055 * np.sin(3 * a + 1) + .04 * np.sin(5 * a + 2) + .02 * np.sin(9 * a); A, B = 23.4, 12.4; n = 56; P, T = [], []
    for q in np.linspace(0, 1.02, 13): a = np.linspace(0, TAU, n + 1); k = K_(a) * q; x, z = A * k * np.cos(a), B * k * np.sin(a); P.append(np.stack([x, np.full(n + 1, .10), z], 1)); T.append(lay(lay(mix((.16, .38, .52), (.33, .58, .72), .5 + .7 * wob(x, 0 * x, z, .35)), (.70, .87, .95), np.full(n + 1, step(.55, .98, q))), (.92, .97, 1.), .8 * step(.35, .9, wob(x + 9, 0 * x, z, .42))))
    out = [lit(sheet(P, 'icex', T), .85)]; rg = np.random.default_rng(5)
    for j in range(9):      # cracks
        x, z = rg.uniform(-14, 14), rg.uniform(-6, 7); q = rg.uniform(0, TAU); L = []
        for _ in range(9): L.append((x, z)); q += rg.uniform(-.5, .5); x, z = x + 1.7 * cos(q), z + 1.4 * sin(q)
        L = np.array([p for p in L if (p[0] / A) ** 2 + (p[1] / B) ** 2 < .80])
        if len(L) > 2: d = np.gradient(L, axis=0); m = np.stack([-d[:, 1], d[:, 0]], 1); m /= np.linalg.norm(m, axis=1)[:, None]; w = np.linspace(.13, .03, len(L))[:, None]; out.append(lit(col(sheet([[(*(p + e)[[0]], .125, (p + e)[1]) for p, e in zip(L, m * w * s)] for s in (-1, 1)], 'snowx'), (.84, .94, 1.)), .9))
    a = np.linspace(0, TAU, 57)[:-1]; ring = []
    for k_, y, dy in ((1.0, .08, 0), (1.05, .62, 1), (1.13, .85, 1), (1.23, .55, 1), (1.33, -.02, 0)): k = K_(a) * k_; x, z = (A + (k_ - 1) * 14) * K_(a) * np.cos(a), (B + (k_ - 1) * 14) * K_(a) * np.sin(a); w = dy * .35 * wob(x, 0 * x, z, .6); ring.append(np.stack([x, y + w, z], 1)[np.r_[0:56, 0]])
    out.append(lit(sheet(ring, 'snowx', [snowtint(*q.T) for q in ring]), .8))
    for j in range(19):
        q = j / 19 * TAU + rg.uniform(-.12, .12)
        if -2.2 < q - TAU < -.95: continue      # the falls come in here
        s = rg.uniform(.55, 1.25); k = float(K_(np.array(q))) * 1.07; o = rg.uniform(0, 50); p = ball((0, 0, 0), 1, 'rockx', 10, 6, (1.5 * s, 1.0 * s, 1.15 * s)); V = p.V * (1 + .13 * wob(p.V[:, 0] * 1.4 + o, p.V[:, 1] * 1.4, p.V[:, 2] * 1.4, 1.))[:, None]; p = smooth_part(V, p.F, 'rockx', 50); c = np.array(SANDS[j % 5]) * .92; out.append(lit(snowed(col(p, c), .35, .6), .5).moved(rot('y', rg.uniform(0, 6)), (A * k * cos(q), .35, B * k * sin(q))))
    return out


# ------------------------------------------------------------------ the run
def overhang():      # rock leaning over the run towards +X, icicles and an ice sheet on its lip
    out = sand(4.7, 15., 26, 2300, [1.02, .84, .80, 1.14, 1.20], lean=.09, clefts=1, holes=6, sz=1.0, res=.17); g = Field((3.2, 8.0), (8.4, 13.4), (-4.2, 4.2), .15)
    d = None
    for i in range(7): z = (i - 3) * 1.05; q = cap_y(g, 6.30 - .10 * (i - 3) ** 2, z, 12.4 - .25 * abs(i - 3), 9.4 + .3 * (i % 3), .62, .30); d = q if d is None else smin(d, q, .45)
    ice = lit(solid(g, d + .04 * wob(g.X, g.Y, g.Z, 2.), 'icex', 700, sym=False, longest=0, hard=60).tint(icetint), .5); out.append(ice)
    return out + [icicle(6.25 - .10 * (i - 3) ** 2 + R(-.2, .1), 9.7 + .2 * (i % 2), (i - 3) * 1.05 + R(-.2, .2), L, .26) for i, L in enumerate((1.6, 2.6, 3.4, 2.2, 3.8, 2.4, 1.5))]
def cap_y(f, x, z, y1, y0, r1, r0): t = np.clip((y1 - f.Y) / (y1 - y0), 0, 1); return np.sqrt((f.X - x) ** 2 + (f.Z - z) ** 2 + (f.Y - (y1 + (y0 - y1) * t)) ** 2) - (r1 + (r0 - r1) * t)


def iceblock():      # broken chunk of ice, 6.6 across, snow frozen onto one side
    rg = np.random.default_rng(9); f = Field((-3.6, 3.6), (-3.6, 3.6), (-3.6, 3.6), .10); d = f.ball((0, 0, 0), 3.6, (1, .98, 1))
    for k in range(15): n = rg.normal(size=3); n /= np.linalg.norm(n); d = smax(d, f.X * n[0] + f.Y * n[1] + f.Z * n[2] - rg.uniform(2.05, 2.95), .10)
    p = solid(f, d + .03 * wob(f.X, f.Y, f.Z, 2.5), 'icex', 1000, sym=False, longest=0, hard=40); p.tint(lambda x, y, z: lay(lay(icetint(x * 1.2, y * 2.4, z * 1.2), (.24, .52, .76), .55 * step(.2, .8, wob(x + 9, y, z, 1.1))), (.97, 1, 1), .85 * step(.03, .0, np.abs((x * .5 + y * .8 + z * .2 + .5 * wob(x, y, z, .6)) % 1.9 - .9) * .5)))
    s = smax(d - .16, 1.5 - (f.Y * .92 + f.X * .30 + .35 * wob(f.X, f.Y, f.Z, 1.3)), .3); return [lit(p, .5), lit(solid(f, s, 'snowx', 380, sym=False, longest=0).tint(snowtint), .6)]


def shard():      # splinter of it, about 2 long
    V = np.array([(1, 0, 0), (-.9, .1, .1), (0, .55, .1), (.1, -.35, .55), (0, -.3, -.6)], float); F = [(0, 2, 3), (0, 3, 4), (0, 4, 2), (1, 3, 2), (1, 4, 3), (1, 2, 4)]; p = smooth_part(V, F, 'icex', 5); p.C = np.repeat(np.array([ICE[k % 3] for k in range(6)])[:, None], 3, 1); return [lit(p, .8)]


def kicker():      # groomed snow ramp: rises 2.4 over 9 along X, 15.6 wide; blue dye at the lip and arrows on the slope
    X = np.linspace(-4.5, 4.5, 28); Z = np.linspace(-7.8, 7.8, 79); H = lambda x: (x + 4.5) / 9 * 2.4; P = [[(x, H(x), z) for z in Z] for x in X]
    s = sheet(P, 'snowx', [[SNOW * (1. if i % 2 else .90) for i, z in enumerate(Z)] for x in X]); chev = lambda x0: (lambda x, y, z: .42 - np.abs(x - x0 + .55 * np.abs(z))); blue = (.18, .46, .84)
    for x0 in (.4, 2.6): s = area(s, [chev(x0), lambda x, y, z: 2.6 - np.abs(z)], blue)
    s = area(s, [lambda x, y, z: x - 4.02], blue); out = [lit(s, .9)]
    lee = [[(4.5 + .8 * t + .10 * sin(z * 2.1) * t * (1 - t) * 4, 2.4 * (1 - t), z) for z in Z[::2]] for t in (0, .33, .66, 1)]; out.append(lit(sheet(lee, 'snowx', [[mix(SHADE, SNOW, np.array([.2 + .3 * sin(z * 1.7)]))[0] for z in Z[::2]] for t in range(4)], up=(1, .3, 0)), .55))
    for sd in (-1, 1): V = np.array([(-4.5, 0, sd * 7.8), (4.5, 0, sd * 7.8), (5.3, 0, sd * 7.8), (4.5, 2.4, sd * 7.8)]); F = [(0, 1, 3), (1, 2, 3)]; out.append(lit(smooth_part(V, F if sd > 0 else [q[::-1] for q in F], 'snowx', 20).tint(snowtint), .6))
    return out + [icicle(4.62, 2.32, z, R(.5, 1.3), .13, .10) for z in np.linspace(-7.2, 7.2, 13)]


def snowball():      # radius 1
    p = ball((0, 0, 0), 1, 'snowx', 18, 11); V = p.V * (1 + .045 * wob(p.V[:, 0] * 2, p.V[:, 1] * 2, p.V[:, 2] * 2, 1.4))[:, None]; q = smooth_part(V, p.F, 'snowx', 60); q.lit = .7; return [q.tint(lambda x, y, z: mix((.80, .87, .97), (.99, 1, 1), .5 + .7 * wob(x * 2, y * 2, z * 2, 1.1)))]


def pinecone():      # fir cone standing, centred, radius .85 and height 2.5
    out = [ball((0, 0, 0), 1, 'nutx', 10, 7, (.62, 1.12, .62))]; S = []
    for k in range(64):
        t = (k + .5) / 64; a = k * 2.399963; y = -1.12 + 2.2 * t; r = .92 * math.sin(PI * (.17 + .77 * t)) ** .75; w = .34 * (1 - .45 * t); q = [[(r * .45, -.02, -w * .5), (r * .45, .02, 0), (r * .45, -.02, w * .5)], [(r * .88, .09, -w), (r * .92, .14, 0), (r * .88, .09, w)], [(r * 1.04, .20, -w * .45), (r * 1.08, .23, 0), (r * 1.04, .20, w * .45)]]; tip = SNOW if (k * 7) % 5 == 0 else (.78, .58, .38)
        S.append(sheet(q, 'nutx', [[(.26, .15, .08)] * 3, [(.50, .31, .17)] * 3, [tip] * 3], angle=30).moved(rot('y', -a), (0, y, 0)))
    j = join(S); j.lit = .5; return out + [j, tube([(0, -1.05, 0), (.05, -1.38, .03)], .12, 'nutx', 6)]
MAT.update(nutx=((.40, .24, .13), .72, 0, .06, 0))


def lettered(t, size, w, mat, M, at, spacing=1.): return [text(t, size, mat, None, w, .0, spacing).moved(M, at)]
def trailsign():      # yellow board 26 x 5.4 on two posts, centre 7 high, leaning back; the red M of the Mullerthal Trail on it
    M = rot('x', -.42); at = lambda x, y, z: tuple(M @ np.array([x, y, z]) + np.array([0, 7., 0])); out = [rbox(at(0, 0, 0), (26, 5.4, .40), .12, 'signy', M=M)]; out += [rbox(at(0, s * 2.38, .22), (25.2, .20, .10), .04, 'signk', M=M) for s in (-1, 1)] + [rbox(at(s * 12.5, 0, .22), (.20, 4.9, .10), .04, 'signk', M=M) for s in (-1, 1)]
    out += lettered('MËLLERDALL', 3.7, 18.4, 'signk', M, at(2.6, .02, .235)) + [rbox(at(-9.6, 0, .24), (3.7, 3.7, .14), .05, 'signw', M=M)] + lettered('M', 3.9, 2.9, 'signr', M, at(-9.6, 0, .33))
    out += [lathe([(0, .52), (.4, .46), (8.6, .42), (8.9, .30), (9.0, 0)], 'postw', 9, 'y', (s * 9.36, 0, -1.7)) for s in (-1, 1)] + [disc(.17, .10, 'boltx', 8, 'z').moved(M, at(s * 9.36, y, .25)) for s in (1,) for y in (-2.0, 2.0)]
    top_ = pillow(-13.1, 13.1, -.75, .55, 0, .85, 420).moved(rot('x', -.12), at(0, 2.72, -.05)); return out + [top_] + [lit(ball((s * 9.36, 0, -1.7), 1, 'snowx', 12, 5, (1.7, .75, 1.5), 0), .7) for s in (-1, 1)] + [lit(ball((s * 9.36, 9.0, -1.7), 1, 'snowx', 10, 4, (.62, .42, .62), -.2), .7) for s in (-1, 1)]


def namesign():      # long wooden board with the name of the falls, 50 x 6.4, on three posts
    M = rot('x', -.62); at = lambda x, y, z: tuple(M @ np.array([x, y, z]) + np.array([0, 4.4, 0])); out = []
    for j in range(3): y = (j - 1) * 2.12; e = R(-.4, .4); out.append(lit(col(rbox(at(e, y, 0), (50, 2.05, .5), .12, 'boardw', M=M), np.array(MAT['boardw'][0]) * R(.88, 1.14)), .7))
    out += lettered('SCHIESSENTÜMPEL', 5.4, 46, 'creamx', M, at(0, .02, .285), 1.04) + [lathe([(0, .62), (.4, .55), (5.4, .5), (5.6, .36), (5.7, 0)], 'postw', 9, 'y', (x, 0, -1.9)) for x in (-20, 0, 20)] + [disc(.2, .12, 'boltx', 8, 'z').moved(M, at(x, y, .29)) for x in (-24.2, 24.2) for y in (-2.1, 0, 2.1)]
    return out + [pillow(-25.1, 25.1, -.8, .5, 0, .8, 620, 3.).moved(rot('x', -.2), at(0, 3.25, -.05))] + [lit(ball((x, 0, -1.6), 1, 'snowx', 12, 5, (2.0, .8, 1.7), 0), .7) for x in (-20, 0, 20)]


PROPS = {**{f'tower{k + 1}': (lambda k=k: tower(k)) for k in range(3)}, **{f'rock{k + 1}': (lambda k=k: rock(k)) for k in range(3)}, 'bridge': bridge, 'cliff': cliff, 'pond': pond, 'overhang': overhang, 'iceblock': iceblock, 'shard': shard, 'kicker': kicker, 'snowball': snowball, 'pinecone': pinecone, 'trailsign': trailsign, 'namesign': namesign}
