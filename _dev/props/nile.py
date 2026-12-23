"""Nile Cruise: school diorama of the Nile: temple with two colossi, quarry, mud-brick houses, feluccas, crocodiles, hippo, boulders, water plants, animals. In table units."""
from vh_lib import *
from garden import mix, lay, step, wob, grey, sheet, join, split, paint, cut_base, align
from gingerbread import col, facet, bx
from toybox import cap, chain, extr
from fouer import lit
import giza
cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 25 pebble times the instance's colour, 26 stone, 27 fired clay, 28 weathered wood along X, 34 skin)
MAT.update(any=((1, 1, 1), .8, 0, 0, 0), granite=((.84, .52, .44), .62, 0, 0, 25), rock=((.80, .66, .46), .9, 0, 0, 26), pink=((.72, .50, .44), .6, 0, 0, 26), adobe=((1, .93, .80), .95, 0, 0, 1), timber=((.50, .33, .19), .8, 0, 0, 28), plank=((.74, .55, .34), .75, 0, 0, 28), clay=((.71, .38, .22), .72, 0, 0, 27), pot=((1, 1, 1), .72, 0, 0, 1),
           paintc=((1, 1, 1), .55, 0, 0, 0), gilt=((.90, .68, .26), .30, 1, 0, 0), leafy=((.3, .5, .2), .7, 0, 0, 0), foliage=((1, 1, 1), .75, 0, 0, 1), sail=((.96, .93, .86), .85, 0, 0, 0), rope=((.76, .63, .42), .95, 0, 0, 0), croc=((.34, .46, .17), .42, 0, .45, 34), hippo=((.54, .45, .50), .42, 0, .45, 0), tooth=((.95, .93, .86), .35, 0, .4, 0),
           wet=((.80, .36, .40), .30, 0, .7, 0), dark=((.05, .045, .04), .35, 0, .5, 0), gloss=((1, 1, 1), .35, 0, .5, 1), wood=((.86, .70, .48), .75, 0, 0, 28), fur=((.30, .27, .26), .8, 0, 0, 33), feather=((.95, .95, .93), .8, 0, 0, 0))
SAND = np.array((.86, .72, .50)); BLUE, GOLD, RED, GREEN, CREAM = (.13, .30, .58), (.86, .66, .20), (.66, .22, .13), (.16, .46, .36), (.93, .87, .74)
nz = lambda f, a, k=1.7, s=0.: a * (wob(f.X * k + s, f.Y * k * 1.1, f.Z * k) + .5 * wob(f.X * k * 2.3, f.Y * k * 2.5 + s, f.Z * k * 2.3))


# ------------------------------------------------------------------ rocks
def granite(k):      # boulder worn round by the water, about 1 in radius, sitting at y = 0, with joints; wet at the foot
    rg = np.random.default_rng(20 + k); f = Field((-1.3, 1.3), (-.75, 1.05), (-1.3, 1.3), .055); d = None
    for i in range((3, 4, 3)[k]):
        a = i * 2.2 + k; r = .0 if i == 0 else .42; s = (.92, .74, .86) if i == 0 else (rg.uniform(.45, .62), rg.uniform(.42, .60), rg.uniform(.42, .60)); M = rot('y', a) @ rot('z', rg.uniform(-.3, .3)); P = np.stack(np.broadcast_arrays(f.X - r * cos(a), f.Y - (.02 if i == 0 else rg.uniform(-.1, .22)), f.Z - r * sin(a)), -1) @ M; q = (((np.abs(P) / s) ** 2.8).sum(-1) ** (1 / 2.8) - 1) * min(s); d = q if d is None else smin(d, q, .05)
    d = d + nz(f, .035, 2.4, k); d = np.maximum(d, -f.Y - .62)
    return [solid(f, d, 'granite', 300, sym=False, hard=62, longest=1.2).tint(lambda x, y, z: lay(np.tile((.86, .60, .53), (len(x), 1)) * (.92 + .12 * wob(x * 2, y * 2, z * 2))[:, None], (.40, .29, .26), .85 * step(.20, .04, y + .05 * wob(x * 3, 0, z * 3))))]


def block(k):      # squared sandstone, 2.5 x 1.05 x 1.7, chisel marks; middle at the origin
    f = Field((-1.42, 1.42), (-.68, .68), (-1.02, 1.02), .07); q = smax(smax(np.abs(f.X) - 1.24, np.abs(f.Z) - .84, .10), np.abs(f.Y) - .52, .10) + nz(f, .03, 2.0, k * 3); q = smax(q, -(f.ball((1.24 * (-1) ** k, .52, .84), .34) + nz(f, .05, 4)), .06)
    return [solid(f, q, 'rock', 170, sym=False, hard=40, longest=1.6).tint(lambda x, y, z: np.tile(SAND * (1, 1.04)[k], (len(x), 1)) * (.93 + .08 * np.sin((x + y * .5) * 7 + k))[:, None])]


def paving():      # temple forecourt, 72 x 14, slabs of different length; top at y = .3
    rg = np.random.default_rng(3); out = [col(bx((0, -.08, 0), (72, .5, 14), 'rock', skip=('-y',)), SAND * .62)]
    for j in range(5):
        x, z = -36, -5.6 + j * 2.8
        while x < 35.9:
            w = min(rg.uniform(3.0, 6.0), 36 - x); w = 36 - x if 36 - x - w < 1.6 else w; out.append(col(bx((x + w / 2, .02 + rg.uniform(0, .05), z), (w - .14, .5, 2.66), 'rock', skip=('-y',)), SAND * rg.uniform(.90, 1.10) * (1, rg.uniform(.97, 1.02), rg.uniform(.94, 1.04)))); x += w
    return out


def quarry():      # terraces 38 x 30, 8 high, with the unfinished obelisk in its trench; middle of the foot at the origin
    f = Field((-19.8, 19.8), (-.4, 8.8), (-15.8, 16.4), .26); X, Y, Z = f.X, f.Y, f.Z
    def bk(x0, x1, y1, z0, z1, r=.35): return smax(smax(np.abs(X - (x0 + x1) / 2) - (x1 - x0) / 2, np.abs(Z - (z0 + z1) / 2) - (z1 - z0) / 2, r), Y - y1, r)
    d = bk(-19, 19, 3.2, -15, 15)
    for q in ((-13, 17, 5.8, -13, 9), (2, 16, 8.0, -11, 1), (-19, -11, 1.7, 9, 15.6), (-10.4, -5, 4.4, 6, 11.6), (11, 18, 4.6, 6, 12), (-17.4, -12, 4.4, -12, -4), (8, 14, 6.9, -2, 3.4)): d = np.minimum(d, bk(*q))
    for q in ((-19.6, -16.4, 9, 2, 6), (4, 9, 9, 11.4, 16), (14.6, 20, 9, -4, 2.2), (-6, -1, 9, 13.4, 16)): d = smax(d, -np.maximum(bk(*q, .2), 1.5 - Y + (q[3] > 10) * .1), .15)
    for i in range(4): d = np.minimum(d, bk(-18 + i * 1.7, -12.2 + i * .9, .8 * (i + 1), 14.2 - i * 1.6, 16.2 - i * 1.6, .15))
    tr = smax(smax(np.abs(X + 1.0) - 11.8, np.abs(Z - 4.4) - 3.0, .5), 4.35 - Y, .2); d = smax(d, -tr, .12); d = d + nz(f, .07, .9) + .045 * np.sin(X * 3.1 + Y * 1.4) * (np.abs(np.sin(Z * .4)) > .3)
    def tc(x, y, z): c = np.tile(SAND, (len(x), 1)) * (.92 + .09 * np.sin(y * 4.2 + .8 * wob(x * .3, y * .4, z * .3)))[:, None]; c = lay(c, (.95, .84, .64), .5 * step(.2, .6, wob(x * .5, y, z * .5))); return lay(c, (.60, .46, .30), .7 * ((np.abs(x + 1) < 11.9) & (np.abs(z - 4.4) < 3.1) & (y > 3.8) & (y < 5.3)))
    out = [solid(f, np.maximum(d, -Y - .2), 'rock', 3000, sym=False, hard=40, longest=6).tint(tc)]
    ob = Part(*[getattr(lathe([(-10.6, 0), (-10.6, 2.35), (8.6, 1.65), (10.6, .05)], 'pink', 4, 'x', angle=20), a) for a in ('V', 'F', 'N')], 'pink').moved(rot('x', PI / 4)).moved(t=(-1, 5.65, 4.4)); out.append(ob.tint(lambda x, y, z: np.tile((.78, .54, .47), (len(x), 1))))
    for i in range(7): out.append(col(bx((-10 + i * 2.7, 5.62, 2.05 if i % 2 else 6.75), (.34, .5, .5), 'plank', rot('x', .3)), (.70, .50, .30)))      # wedges
    for i, (x, z) in enumerate(((-15, -9), (-14.4, -7.9), (6, 12.6), (12.4, 9.5), (13.4, 8.8), (-6.6, 9.8))): out.append(col(ball((x, (4.75, 4.75, 3.55, 4.95, 4.95, 4.75)[i], z), .42, 'pink', 8, 5), (.30, .30, .32)))      # pounding stones
    lad = [col(tube([(-4.0 + e, 3.2, 12.6), (-4.0 + e, 6.9, 8.9)], .10, 'plank', 5), (.62, .44, .27)) for e in (-.45, .45)] + [col(tube([(-4.45, 3.2 + 3.7 * t, 12.6 - 3.7 * t), (-3.55, 3.2 + 3.7 * t, 12.6 - 3.7 * t)], .07, 'plank', 4), (.62, .44, .27)) for t in np.linspace(.12, .92, 7)]
    return out + lad


def sledge():      # wooden sledge on rollers with a block and its rope; ground at y = 0
    out = [lathe([(-2.0, .48), (2.0, .48)], 'plank', 10, 'z', (x, .48, 0)) for x in (-2.6, -.2, 2.2)]
    for s in (-1, 1): out.append(tube([(-3.7, 1.22, s * 1.1), (2.8, 1.22, s * 1.1), (3.7, 1.55, s * 1.05), (4.2, 2.1, s * 1.0)], .27, 'timber', 6))
    out += [rbox((x, 1.5, 0), (.5, .22, 2.9), .06, 'timber') for x in (-3.0, -1.0, 1.0, 2.7)] + [p.moved(np.diag([1.8, 2.0, 1.36]), (-.2, 2.68, 0)) for p in block(0)]
    for x in (-1.3, .9): out.append(tube([(x, 1.5, -1.42), (x, 3.74, -1.24), (x, 3.78, 1.24), (x, 1.5, 1.42)], .10, 'rope', 5))
    out += [tube([(4.2, 2.0, 0), (5.6, .9, .4), (6.6, .16, 1.2), (8.4, .12, .8), (9.6, .12, 1.8)], .11, 'rope', 5)] + [tube([((1.15 - .12 * k) * cos(a) - 5.2, .14 + .2 * k, (1.15 - .12 * k) * sin(a) + 2.4) for a in np.linspace(0, TAU, 15)[:-1]], .13, 'rope', 5, True) for k in range(3)]
    return out


# ------------------------------------------------------------------ temple
def cavetto(w, d, h, fl, n, y=0.):      # Egyptian cornice around a block w x d: roll, hollow with painted leaves, slab; middle at the origin, foot at y
    out = []; T = np.linspace(0, 1, 6); pr = [(fl * (1 - sqrt(max(0, 1 - t * t))), y + .35 + t * h) for t in T]
    cs = [BLUE, CREAM, GREEN, CREAM, RED, CREAM]
    for ax in range(4):
        L, D = (w, d) if ax % 2 == 0 else (d, w); m = max(4, round(n * L / w)); M = rot('y', ax * PI / 2)
        for i in range(m):
            u0, u1 = -1 + 2 * i / m, -1 + 2 * (i + 1) / m; P = np.array([[(u * (L / 2 + o), yy, D / 2 + o + .0) for u in (u0, u1)] for o, yy in pr]); q = grid_part(P, 'paintc', 50, False)
            if q.N[..., 2].mean() < 0: q = Part(q.V, q.F[:, ::-1], -q.N[:, ::-1], q.mat)
            out.append(col(q, cs[i % 6]).moved(M))
        out.append(col(tube([(-L / 2 - .1, y + .2, D / 2 + .05), (L / 2 + .1, y + .2, D / 2 + .05)], .26, 'paintc', 7), GOLD).moved(M))
    out.append(col(bx((0, y + .35 + h + .22, 0), (w + 2 * fl + .1, .44, d + 2 * fl + .1), 'rock'), SAND * 1.06)); return out


from math import sqrt
def tower():      # trim of one pylon tower: 16 x 7.5 at the foot, 13.1 x 5.85 at the top, 19 high; striped rolls on the edges, cornice, roof terrace, two niches for the masts
    out = cavetto(13.1, 5.85, 1.5, .85, 26, 18.9); out += [col(bx((0, 21.5, s * 3.35), (14.6, .7, .5), 'rock'), SAND) for s in (-1, 1)] + [col(bx((s * 7.05, 21.5, 0), (.5, .7, 6.4), 'rock'), SAND) for s in (-1, 1)]
    for sx in (-1, 1):
        for sz in (-1, 1):
            a, b = np.array((sx * 8.0, 0, sz * 3.75)), np.array((sx * 6.56, 19, sz * 2.92))
            for i in range(19): out.append(col(tube([a + (b - a) * i / 19, a + (b - a) * (i + 1) / 19], .30, 'paintc', 6, caps=False), (RED, CREAM, BLUE, CREAM)[i % 4]))
    for k in range(3): out.append(rbox((0, .25 - .0 * k, 0), (17.0, .6, 8.5), .15, 'rock'))if k == 0 else None
    out[-1] = col(out[-1], SAND * .92); return out + [col(rbox((-3.0, 21.75, .3), (3.0, 1.2, 2.2), .1, 'rock'), SAND * .97)]


def gate():      # trim of the gate: 6 wide, 13.5 high; cornice, jambs, half-open bronze doors, sun disc with wings; front at z = +3
    out = cavetto(6.0, 5.8, 1.1, .6, 12, 13.4)
    for s in (-1, 1):
        out += [col(rbox((s * 1.95, 4.4, 3.12), (.75, 8.8, .5), .08, 'rock'), SAND * 1.06), col(bx((s * 1.12, 4.1, 3.30), (1.15, 7.8, .16), 'timber', rot('y', -s * .55)), (.45, .28, .15))]
        out += [col(bx((s * 1.12, y, 3.36), (1.2, .34, .2), 'gilt', rot('y', -s * .55)), (.90, .68, .26)) for y in (1.2, 3.2, 5.2, 7.2)]
        for i in range(9):      # three rows of feathers
            a = -.10 - .085 * i; L = 2.9 - .16 * i; q = extr([(0, -.13), (L * .8, -.17), (L, 0), (L * .8, .17), (0, .13)], 0, .10 + .02 * (i % 2), 'paintc').moved(rot('z', a), (.42, 10.75 - .06 * i, 3.06)); q = q if s > 0 else Part(q.V * [-1, 1, 1], q.F[:, ::-1], q.N[:, ::-1] * [-1, 1, 1], q.mat); out.append(col(q, (BLUE, (.18, .56, .52), RED)[i % 3]))
    out += [col(rbox((0, 9.2, 3.12), (4.65, .9, .5), .08, 'rock'), SAND * 1.06), col(ball((0, 10.7, 3.15), .72, 'gilt', 14, 8, (1, 1, .45)), (.93, .60, .18)), bx((0, 4.1, 3.03), (3.2, 8.0, .06), 'dark')]
    return out


def mast():      # flag mast, 26 high, long two-coloured ribbon towards +X; ribbon in the instance's colour
    out = [lathe([(0, .30), (.5, .30), (.6, .22), (24.8, .14), (24.9, 0)], 'timber', 7, 'y'), col(ball((0, 25.3, 0), .34, 'gilt', 8, 6, (1, 1.5, 1)), (.92, .70, .26))]
    for i in range(5): out.append(lathe([(3 + i * 4.4, .24), (3.3 + i * 4.4, .24)], 'gilt', 7, 'y'))
    for k, (y, L) in enumerate(((24.2, 5.2), (23.2, 4.0))):
        P = [[(.15 + L * u, y - .75 * v * (1 - .55 * u) - .5 * u * u, .30 * sin(u * 5.5 + k)) for u in np.linspace(0, 1, 7)] for v in (0, 1)]; a = sheet(P, 'foliage', up=(0, 0, 1)); b = Part(a.V, a.F[:, ::-1], -a.N[:, ::-1], 'foliage').moved(t=(0, 0, -.02)); a.lit = b.lit = .7; out += [col(q, (1, 1, 1) if k == 0 else (.95, .92, .84)) for q in (a, b)]
    return out


def colossus():      # seated king of painted clay, faces +Z, 12.8 high, on a plinth of 6.4 x 7.6
    f = Field((-3.2, 3.2), (1.2, 13.2), (-2.4, 4.3), .10); A = np.abs(f.X); X, Y, Z = f.X, f.Y, f.Z
    E = lambda c, s: (np.sqrt(((A - c[0]) / s[0]) ** 2 + ((Y - c[1]) / s[1]) ** 2 + ((Z - c[2]) / s[2]) ** 2) - 1) * min(s)
    def C(a, b, ra, rb):
        p, q = np.array(a), np.array(b); v = q - p; t = np.clip(((A - p[0]) * v[0] + (Y - p[1]) * v[1] + (Z - p[2]) * v[2]) / (v @ v), 0, 1); return np.sqrt((A - p[0] - v[0] * t) ** 2 + (Y - p[1] - v[1] * t) ** 2 + (Z - p[2] - v[2] * t) ** 2) - (ra + (rb - ra) * t)
    d = smin(E((0, 8.35, -.25), (1.75, 1.55, .95)), E((0, 6.6, -.2), (1.25, 1.5, .85)), .4); d = smin(d, E((1.55, 9.05, -.25), (.75, .62, .68)), .3); d = smin(d, E((.72, 8.75, .42), (.80, .48, .35)), .25)
    d = smin(d, C((2.0, 8.9, -.25), (2.12, 6.9, .15), .52, .44), .15); d = smin(d, C((2.12, 6.9, .15), (1.55, 6.15, 2.2), .44, .32), .15); d = smin(d, E((1.42, 6.12, 2.65), (.48, .22, .62)), .12)
    d = smin(d, C((1.22, 5.1, .2), (1.22, 5.25, 2.55), .82, .74), .2); d = smin(d, C((1.22, 5.1, 2.65), (1.18, 2.4, 2.5), .70, .42), .15); d = smin(d, C((1.22, 4.0, 2.25), (1.2, 3.2, 2.2), .52, .40), .2); d = smin(d, C((1.18, 1.75, 2.4), (1.22, 1.62, 3.85), .42, .32), .2)
    for k in range(4): d = smin(d, E((.90 + k * .21, 1.56, 4.02 - .05 * k), (.12, .14, .24)), .04)
    d = smin(d, C((0, 9.3, -.1), (0, 10.0, 0), .62, .62), .2); hd = E((0, 10.95, .12), (.98, 1.20, .98)); hd = smin(hd, E((0, 10.25, .45), (.62, .50, .55)), .25); hd = smin(hd, C((0, 11.25, 1.0), (0, 10.85, 1.22), .13, .19), .08); hd = smin(hd, E((.40, 10.72, .80), (.32, .28, .28)), .15); hd = smin(hd, E((0, 10.42, 1.0), (.36, .09, .16)), .05); hd = smin(hd, E((0, 10.27, .98), (.30, .09, .15)), .04)
    hd = smax(hd, -E((.40, 11.12, 1.10), (.27, .15, .22)), .08); hd = smin(hd, E((1.05, 10.95, .05), (.14, .34, .24)), .05); d = smin(d, hd, .12); d = np.maximum(d, 1.36 - Y); skin = np.array((.70, .37, .21))
    def tc(x, y, z):
        c = np.tile(skin, (len(x), 1)) * (.96 + .06 * wob(x, y, z))[:, None]; a = np.abs(x); r = np.hypot(x, z + .25); c = lay(c, GOLD, .95 * ((y > 8.85) & (y < 9.42) & (a < 1.4) & (z > .0) | (a > 1.6) & (np.abs(y - 8.1) < .16) & (z < .6) | (a > 1.0) & (np.abs(z - 1.85) < .14) & (y > 5.7) & (y < 6.9))); return lay(c, (.60, .20, .13), .8 * ((np.abs(y - 10.35) < .14) & (a < .34) & (z > .9)))
    out = [solid(f, d, 'paintc', 2600, sym=False, hard=75, longest=1.6).tint(tc)]
    g = Field((-2.5, 2.5), (4.0, 7.0), (-2.0, 3.8), .09); a = np.abs(g.X); k = smax(smax(a - 2.12, np.abs(g.Z - 1.0) - 2.42, .5), np.abs(g.Y - 5.18) - .98, .55); k = smin(k, g.ball((0, 6.15, -.2), 1, (1.42, .75, 1.05)), .3); pl = .05 * np.sin(g.X * 11 + g.Z * 1.3 * np.sign(g.X)); k = np.maximum(k + pl, -(np.maximum(a - .30, 4.9 - g.Y) * 0 + 9)); out.append(solid(g, k, 'paintc', 800, sym=False, hard=60, longest=1.6).tint(lambda x, y, z: lay(np.tile((.95, .91, .81), (len(x), 1)) * (.93 + .08 * np.sin(x * 11 + z * 1.3 * np.sign(x)))[:, None], GOLD, .95 * (np.abs(y - 6.55) < .20))))
    out += [col(extr([(-.30, 3.3), (.30, 3.3), (.42, 5.6), (-.42, 5.6)], 3.42, 3.56, 'paintc'), BLUE)] + [col(bx((0, y, 3.57), (.62, .14, .06), 'gilt'), (.90, .68, .26)) for y in (3.7, 4.3, 4.9)]
    # striped head cloth
    n = Field((-2.0, 2.0), (8.2, 13.0), (-1.7, 1.5), .085); a, Y, Z = np.abs(n.X), n.Y, n.Z; w = np.interp(Y, [8.4, 9.2, 10.4, 11.6, 12.2, 12.6], [1.75, 1.75, 1.58, 1.22, 1.0, .5]); q = smax(smax(a - w, np.abs(Z + .45) - np.interp(Y, [8.4, 9.6, 12, 12.6], [.45, .75, .95, .5]), .35), np.maximum(9.0 - Y, Y - 12.55), .35)
    cap_ = (np.sqrt((n.X / 1.18) ** 2 + ((Y - 11.35) / 1.25) ** 2 + ((Z - .05) / 1.22) ** 2) - 1) * 1.18; q = smin(q, np.maximum(cap_, 11.55 - Y), .1); lap = smax(smax(np.abs(a - 1.18) - .40, np.abs(Z - .62 + .1 * (Y - 9)) - .20, .12), np.abs(Y - 9.35) - 1.05, .12); q = smin(q, lap, .1); q = smax(q, -((np.sqrt((n.X / 1.02) ** 2 + ((Y - 10.85) / 1.28) ** 2 + ((Z - .7) / .98) ** 2) - 1) * .98), .05)
    R = solid(n, q, 'paintc', 560, sym=False, hard=55, longest=1.6); lv = np.arange(8.55, 12.5, .30)
    for y in lv: R = split(R, lambda x, yy, z: yy, y)
    out.append(facet(R, lambda x, y, z: GOLD if (y > 11.72 and z > .9) or y > 12.45 else (BLUE, GOLD)[int(np.floor((y - 8.25) / .30)) % 2]))
    out += [col(chainp([(0, 9.75, .95), (0, 8.6, 1.15), (0, 8.15, 1.45)], [.22, .28, .16]), BLUE), col(chainp([(0, 11.75, 1.15), (0, 12.25, 1.50), (0, 12.75, 1.30), (0, 12.9, 1.55)], [.16, .22, .14, .10]), (.90, .68, .26))]
    for s in (-1, 1): out += [col(ball((s * .40, 11.13, .98), .17, 'paintc', 8, 6, (1.35, .75, .6)), (.95, .93, .88)), ball((s * .39, 11.13, 1.08), .09, 'dark', 7, 5, (1, 1, .5)), col(tube([(s * .14, 11.30, 1.02), (s * .40, 11.40, 1.05), (s * .70, 11.28, .88)], .05, 'dark', 4), (.05, .05, .06))]
    # throne and plinth
    out += [col(rbox((0, .7, 0), (6.4, 1.4, 7.6), .12, 'rock'), SAND * .96), col(rbox((0, 3.0, -1.2), (5.0, 3.4, 4.6), .10, 'rock'), SAND * 1.04), col(rbox((0, 5.4, -2.75), (5.0, 7.6, 1.2), .15, 'rock'), SAND * 1.04)]
    for s in (-1, 1):
        for i, c in enumerate((BLUE, RED, GREEN)): out.append(col(bx((s * 2.52, 3.0, -1.2), (.06, 2.7 - i * .8, 3.9 - i * 1.0), 'paintc'), c) if i % 2 == 0 else col(bx((s * 2.54, 3.0, -1.2), (.06, 2.7 - i * .8, 3.9 - i * 1.0), 'paintc'), CREAM))
    for i in range(9): out.append(col(bx((-2.6 + i * .65, .7, 3.82), (.34, .8, .06), 'paintc'), (BLUE, RED, GREEN)[i % 3]))
    return out


def chainp(P, r): return tube(P, r, 'paintc', 8, round_=.8)


def brazier():      # offering stand with a flame dish, 3.4 high
    fl = [lit(col(ball((0, 3.0 + .42 * i, 0), .52 - .15 * i, 'any', 8, 6, (1, 1.5, 1)), c), 1) for i, c in enumerate(((.95, .36, .08), (1.0, .62, .14), (1.0, .86, .40)))]
    return [col(lathe([(0, 0), (0, .95), (.25, .95), (.35, .62), (1.7, .46), (1.9, .62), (2.05, .62)], 'rock', 12, 'y', angle=35), SAND), lathe([(2.0, .3), (2.1, .75), (2.55, 1.15), (2.7, 1.12), (2.6, .95), (2.5, 0)], 'gilt', 14, 'y', angle=35)] + fl


# ------------------------------------------------------------------ village
def house(k):      # mud-brick house, 4.8 x 4.2, 3.5 high and a parapet, door towards +Z; plaster in the instance's colour
    f = Field((-2.75, 2.75), (-.25, 4.3), (-2.45, 2.45), .11); X, Y, Z = f.X, f.Y, f.Z; t = .045 * np.maximum(Y, 0); e = nz(f, .045, 1.1, k * 4); d = smax(smax(np.abs(X) - 2.42 + t, np.abs(Z) - 2.12 + t, .22), Y - 3.95 - .06 * wob(X * 1.5, k, Z * 1.5), .16); d = smax(d, -smax(smax(np.abs(X) - 1.98, np.abs(Z) - 1.68, .15), 3.42 - Y, .10), .08); dx = (-.9, .8, 0, .7)[k]
    d = smax(d, -np.maximum(smax(np.abs(X - dx) - .56, Y - 1.95, .18), 1.72 - Z), .05); W = [(q, y) for q, y in ((-dx * 1.15, 2.2), (dx, 2.75)) if abs(q) > .1] or [(-1.45, 2.2), (1.45, 2.2)]
    for q, y in W: d = smax(d, -np.maximum(np.maximum(np.abs(X - q) - .32, np.abs(Y - y) - .32), 1.80 - Z), .04)
    p = solid(f, np.maximum(d + e, -Y - .2), 'adobe', 520, sym=False, hard=40, longest=3); c = lambda x, y, z: lay(np.tile((1, .95, .84), (len(x), 1)) * (.93 + .09 * wob(x * 1.2, y * 1.4, z * 1.2, 1.2))[:, None], (.60, .50, .38), .55 * step(.7, 0, y + .3 * wob(x * 2, 0, z * 2)) + .35 * ((y > 3.2) & (y < 3.6) & (np.abs(x) < 1.95) & (np.abs(z) < 1.65)))
    out = [p.tint(c)]; dc = ((.12, .38, .62), (.10, .52, .50), (.55, .20, .12), (.20, .34, .22))[k]
    out += [col(bx((dx, .95, 1.80), (1.06, 1.95, .10), 'plank'), dc)] + [col(bx((dx + q, .95, 1.86), (.05, 1.9, .04), 'any'), np.array(dc) * .6) for q in (-.26, 0, .26)] + [bx((q, y, 1.86), (.60, .60, .06), 'dark') for q, y in W] + [col(bx((q + s * .0, y, 1.92), (.62, .06, .05), 'timber'), (.36, .23, .13)) for q, y in W for s in (0,)] + [col(bx((dx, 2.05, 2.10), (1.5, .20, .28), 'timber'), (.42, .28, .16))]
    for i in range(6): out.append(lathe([(-.0, .11), (.42, .10), (.42, 0)], 'timber', 6, 'z', (-1.85 + i * .74, 3.18, 1.93)))      # beam ends
    if k in (0, 3):      # painted Nubian band of triangles
        for i in range(9): s = extr([(-.24, 0), (.24, 0), (0, .40)], 0, .05, 'paintc').moved(t=(-2.0 + i * .5, 3.42, 1.985)); out.append(col(s, (.95, .92, .84) if i % 2 else dc))
    if k == 1:      # stairs up the side
        for i in range(6): out.append(lit(bx((2.62, .28 + i * .56 / 2, -1.75 + i * .60), (.80, .56 * (i + 1), .60), 'adobe', skip=('-y',)).tint(lambda x, y, z: np.tile((1, .95, .84), (len(x), 1))), .9))
    if k == 2: out += [lathe([(3.3, 1.62), (3.9, 1.55), (4.5, 1.22), (5.0, .70), (5.2, .25), (5.22, 0)], 'adobe', 16, 'y', angle=40).tint(lambda x, y, z: np.tile((1, .95, .84), (len(x), 1)) * (.95 + .06 * wob(x, y, z))[:, None]), col(ball((0, 5.35, 0), .17, 'gilt', 6, 4), (.90, .68, .26))]
    if k == 3: out += [q.moved(np.eye(3) * .33, (1.2, 3.45, -.9)) for q in pot(0)] + [col(bx((-.8, 3.50, -.2), (1.5, .06, 2.2), 'any', rot('y', .1)), (.80, .24, .18))] + [col(bx((-.8, 3.54, -.2 + z), (1.5, .04, .22), 'any', rot('y', .1)), CREAM) for z in (-.7, 0, .7)]
    if k == 0: out += [col(tube([(1.1 + e, 3.4, .4), (1.1 + e, 4.9, 1.62)], .06, 'plank', 4), (.62, .44, .27)) for e in (-.28, .28)] + [q.moved(np.eye(3) * .30, (-1.3, 3.45, -1.0)) for q in pot(1)] + [q.moved(np.eye(3) * .26, (-.6, 3.45, -1.15)) for q in pot(2)]
    if k == 1: out += [col(lathe([(0, .62), (.30, .68), (.34, .60), (.22, 0)], 'rope', 10, 'y', (-1.0, 3.42, .4)), (.78, .62, .38)), col(ball((-1.0, 3.68, .4), .50, 'any', 9, 5, (1, .5, 1)), (.72, .32, .10))]
    return out


def pot(k):      # water jar, 2.3 high, 1.1 in radius; clay in the instance's colour, painted bands
    pr = [[(0, .45), (.1, .55), (.6, 1.02), (1.05, 1.12), (1.45, .98), (1.8, .60), (2.0, .44), (2.2, .48), (2.32, .60), (2.36, .52), (2.1, .32), (2.0, 0)], [(0, .55), (.1, .65), (.5, 1.0), (.9, 1.10), (1.3, .92), (1.5, .74), (1.62, .80), (1.74, .92), (1.80, .82), (1.6, .62), (1.5, 0)], [(0, .35), (.1, .45), (.7, .82), (1.3, .95), (1.8, .72), (2.05, .40), (2.5, .34), (2.7, .46), (2.76, .38), (2.5, .22), (2.4, 0)]][k]
    b = lathe(pr, 'pot', 14, 'y', angle=40).tint(lambda x, y, z: lay(np.ones((len(x), 3)) * (.95 + .06 * wob(x * 2, y * 2, z * 2))[:, None], (.16, .13, .12), .95 * (np.hypot(x, z) < .3)))
    r = lambda y: float(np.interp(y, [q[0] for q in pr[:7]], [q[1] for q in pr[:7]])); out = [b] + [col(lathe([(y - .05, r(y - .05) + .012), (y + .05, r(y + .05) + .012)], 'any', 14, 'y', angle=60), c) for y, c in ((((1.30, CREAM), (1.55, (.30, .16, .10))), ((.95, BLUE),), ((1.05, (.30, .16, .10)), (1.45, CREAM)))[k])]
    if k != 1: out += [tube([(s * (r(1.75) - .06), 1.75, 0), (s * .92, 2.0 + .25 * (k > 0), 0), (s * (pr[7 - (k > 0)][1] - .04), pr[7 - (k > 0)][0] + .02, 0)], .09, 'pot', 5) for s in (-1, 1)]
    return out


def jar():      # amphora drifting in the river, 2.2 high, 1.15 in radius
    b = lathe([(0, 0), (.02, .35), (.35, .85), (.9, 1.15), (1.35, 1.08), (1.75, .68), (1.9, .50), (2.15, .50), (2.25, .64), (2.32, .56), (2.2, .40), (2.1, 0)], 'clay', 22, 'y', angle=40); out = [b.tint(lambda x, y, z: lay(np.tile((.76, .40, .23), (len(x), 1)), (.20, .12, .08), .9 * (np.hypot(x, z) < .4) * (y > 1.8)))]
    out += [col(lathe([(y - w, r0), (y + w, r1)], 'any', 22, 'y', angle=60), c) for y, w, r0, r1, c in ((1.0, .05, 1.165, 1.165, CREAM), (1.42, .05, 1.07, .99, BLUE), (1.18, .03, 1.15, 1.135, (.30, .15, .09)))]
    return out + [tube([(s * .80, 1.62, 0), (s * 1.22, 1.95, 0), (s * .95, 2.28, 0), (s * .56, 2.18, 0)], .11, 'clay', 6) for s in (-1, 1)]


# ------------------------------------------------------------------ boats
def hull(L, B, D, S, cols, n=16):      # open planked boat, bow towards +X; middle of the hull at y = 0
    def st(u, k):
        fw = (sin(PI * (.07 + .93 * u))) ** .55; hb = B / 2 * fw; top = D * .5 + S * (abs(u - .42) / .58) ** 2.2; ke = -D * .5 * (.35 + .65 * fw); a = k * PI / 2; return hb * cos(a), top + (ke - top) * sin(a)
    U = np.linspace(0, .985, n + 1); m = 6; out = []
    for s in (-1, 1):
        for j in range(m):
            rows = []
            for k, o in ((j / m, .0), ((j + 1) / m, .045 * B / 2)): rows.append([((u - .5) * L, st(u, k)[1], s * (st(u, k)[0] + (o if j < m - 1 else 0))) for u in U])
            q = grid_part(np.array(rows), 'paintc', 50, False)
            if (q.N[..., 2] * s).mean() < 0: q = Part(q.V, q.F[:, ::-1], -q.N[:, ::-1], q.mat)
            out.append(col(q, cols[0] if j == 0 else cols[2] if j >= 4 else cols[1]))
        rows = [[((u - .5) * L * .98, max(st(u, k)[1] + .07 * D, -D * .28 if k > .4 else -9), s * st(u, k)[0] * .93) for u in U] for k in (0, .35, .65, 1)]; q = grid_part(np.array(rows), 'plank', 50, False)
        if (q.N[..., 2] * s).mean() > 0 and q.N[..., 1].mean() < 0 or q.N[..., 1].mean() < 0: q = Part(q.V, q.F[:, ::-1], -q.N[:, ::-1], q.mat)
        out.append(lit(q, .5).tint(lambda x, y, z: np.tile((.62, .45, .28), (len(x), 1)) * (.86 + .16 * (np.sin(x * 9) > 0))[:, None])); out.append(tube([((u - .5) * L, st(u, 0)[1], s * st(u, 0)[0] * .975) for u in U], .035 * B, 'timber', 5))
    h0, t0 = st(0, 0); y1 = st(0, 1)[1]; out.append(col(extr([(-h0, t0), (-h0 * .75, y1 * .6), (0, y1), (h0 * .75, y1 * .6), (h0, t0)], -.05, .05, 'paintc').moved(rot('y', PI / 2), (-L / 2, 0, 0)), cols[1]))
    return out + [tube([(L * .485, st(.985, 0)[1] + .06 * D, 0), (L * .475, st(.93, 1)[1], 0)], .035 * B, 'timber', 5)]


def eyes(x, y, z, s, a=.3): return [q for e in (-1, 1) for q in (col(disc(s, .03, 'any', 10, 'z').moved(rot('y', e * a) @ np.diag([1.5, 1, e]), (x, y, e * z)), CREAM), disc(s * .5, .05, 'dark', 8, 'z').moved(rot('y', e * a) @ np.diag([1, 1, e]), (x, y, e * z)))]


def rowboat(k):      # fishing boat, 4.6 long, with seats, oars and a net
    c = [[(.18, .48, .72), CREAM, (.42, .23, .14)], [(.22, .60, .35), (.94, .85, .38), (.42, .23, .14)], [(.78, .29, .16), CREAM, (.16, .32, .55)], [(.91, .75, .25), (.18, .44, .69), (.42, .23, .14)]][k]; out = hull(4.6, 1.7, .95, .35, c, 12)
    out += [bx((x, .26, 0), (.36, .08, w), 'plank') for x, w in ((-1.25, 1.36), (.15, 1.5), (1.3, 1.0))]
    for s in (-1, 1): out += [tube([(-1.9, .42, s * .28), (1.0, .50, s * .42)], .05, 'plank', 5), col(bx((1.35, .51, s * .44), (.85, .05, .24), 'plank', rot('y', -s * .06)), c[0])]
    return out + [col(ball((-.75, -.02, .1), .44, 'rope', 7, 4, (1, .55, 1.1)), (.55, .62, .52)), lathe([(-.1, .2), (.18, .26), (.2, 0)], 'pot', 8, 'y', (.75, .0, -.2))]


def felucca():      # hull with mast, thwarts, tiller, 8.8 long; mast foot at x = 1.6
    out = hull(8.8, 2.9, 1.5, .9, [(.16, .42, .69), CREAM, (.55, .21, .13)], 18); out += [bx((x, .42, 0), (.42, .11, w), 'plank') for x, w in ((-2.9, 2.0), (-1.4, 2.4), (.2, 2.6), (2.4, 1.9))]
    out += [col(sheet([[((u - .5) * 8.8, .62 + .9 * (abs(u - .42) / .58) ** 2.2, s * 1.32 * sin(PI * (.07 + .93 * u)) ** .55) for u in np.linspace(.76, .97, 5)] for s in (1, -1)], 'plank'), (.80, .60, .38)), lathe([(.0, .20), (9.0, .11), (9.05, 0)], 'timber', 8, 'y', (1.6, -.3, 0)).moved(np.eye(3)), tube([(-4.55, -.55, 0), (-4.62, 1.45, 0)], .10, 'timber', 5), bx((-4.75, -.2, 0), (.5, 1.1, .10), 'timber'), tube([(-4.6, 1.42, 0), (-3.1, 1.05, .25)], .07, 'plank', 5)]
    out += [q.moved(np.eye(3) * .36, (-.55, .1, .5)) for q in pot(0)] + [col(rbox((-2.1, .25, -.45), (.9, .5, .7), .10, 'any'), (.80, .30, .18)), tube([(.55 * cos(a) + 3.0, 1.05, .42 * sin(a)) for a in np.linspace(0, TAU, 11)[:-1]], .09, 'rope', 5, True)] + eyes(3.35, .72, .92, .17, .42)
    for s in (-1, 1): out.append(tube([(1.6, 8.0, 0), (.6, .72, s * 1.36)], .035, 'rope', 3))
    return out


TK, PKK, CL = np.array((3.2, 1.2)), np.array((-5.2, 11.6)), np.array((-4.6, 1.15))
def felsail(furled=False):      # yard, boom and lateen sail; origin at the mast foot; the sail bellies towards +Z
    u = (PKK - TK) / np.linalg.norm(PKK - TK); a, b = TK - u * .5, PKK + u * .5; yard = tube([(a[0], a[1], 0), tuple((a + b) / 2) + (0,), (b[0], b[1], 0)], [.13, .15, .07], 'timber', 6)
    if furled:
        P = [tuple(TK + (PKK - TK) * t + np.array((-.24, -.12))) + (0,) for t in np.linspace(.05, .95, 13)]; return [yard, tube(P, [.30 + .05 * (-1) ** i for i in range(13)], 'sail', 8)] + [tube([(p[0] + .0 + .36 * cos(q) * u[1], p[1] - .36 * cos(q) * u[0], .36 * sin(q)) for q in np.linspace(0, TAU, 9)[:-1]], .05, 'rope', 3, True) for p in P[1::2]]
    out = [yard, tube([(3.3, 1.08, 0), (-4.8, 1.08, 0)], .08, 'timber', 6)]; n = 9; G = []
    for i in range(n + 1):
        v = i / n; r = []
        for j in range(n + 1): w = j / n; p = (PKK * (1 - v) + (TK * (1 - w) + CL * w) * v); wa, wb, wc = 1 - v, v * (1 - w), v * w; r.append((p[0], p[1], .02 + .75 * 27 * wa * wb * wc * .9))
        G.append(r)
    for i in range(n):
        s = sheet(G[i:i + 2], 'sail', up=(0, 0, 1)); q = Part(s.V, s.F[:, ::-1], -s.N[:, ::-1], 'sail').moved(t=(0, 0, -.03)); s.lit = q.lit = .75; c = (.80, .25, .16) if i == 0 else (.16, .42, .69) if i == 2 else (.97, .94, .87) if i % 2 else (.93, .89, .80); out += [col(s, c), col(q, np.array(c) * .94)]
    e = [G[i][n] for i in range(n + 1)]; return out + [tube(e, .045, 'rope', 3), col(sheet([[(-5.45 - 1.7 * t, 12.0 - .5 * w * (1 - t) - .25 * t, .16 * sin(t * 6)) for t in np.linspace(0, 1, 5)] for w in (0, 1)], 'any', up=(0, 0, 1)), RED)]


# ------------------------------------------------------------------ animals
def croc():      # back, tail, legs and lower jaw of a toy crocodile, snout towards +X, hinge of the jaw at (-.1, .15)
    f = Field((-10.2, 2.75), (-1.0, 1.25), (-2.05, 2.05), .08); A = np.abs(f.Z); X, Y = f.X, f.Y; w = np.interp(X, [-10, -8, -6, -5, -3, -1.4, -.6, .2], [.05, .28, .62, .92, 1.18, .88, .80, .72]); h = np.interp(X, [-10, -8, -6, -5, -3, -1.4, -.6, .2], [.12, .36, .52, .66, .74, .62, .56, .44])
    b = (np.sqrt((f.Z / w) ** 2 + ((Y + .08) / h) ** 2) - 1) * np.minimum(w, h) * .8; b = smax(b, X - .35, .3); b = smax(b, -10 - X, .1); jw = np.interp(X, [-.2, .6, 1.5, 2.2, 2.55], [.78, .62, .50, .56, .40]); j = smax(smax(A - jw, np.abs(Y + .20) - .17, .14), np.abs(X - 1.1) - 1.5, .2); d = smin(b, j, .15)
    for x, s in ((-1.7, 1), (-4.4, -1)): d = smin(d, np.minimum(capA(f, (x, -.10, .8), (x - .35 * s, -.25, 1.55), .32, .22), capA(f, (x - .35 * s, -.25, 1.55), (x + .45, -.42, 1.85), .20, .16)), .12)
    d = smin(d, capA(f, (-.25, .32, .40), (-.02, .42, .42), .30, .26), .12); r = np.interp(X, [-9.8, -8, -5, -1, -.6], [.10, .26, .30, .22, 0]); sc = np.interp(np.abs(((X * 1.55) % 1) - .5), [0, .5], [1, .0])
    for q in (.0, .38, .74): z0 = q * np.interp(X, [-10, -7.4, -5, -1], [.0, .25, 1, .9]); top = h * np.sqrt(np.clip(1 - (z0 / np.maximum(w, .06)) ** 2, 0, 1)) - .08; d = np.minimum(d, np.maximum(np.maximum(np.abs(A - z0) - .10, Y - top - r * sc * (1 if q < .1 else .7)), top - .25 - Y) + (X > -.7) * 1. + (X < -9.8))
    def tc(x, y, z): c = mix((.40, .52, .19), (.22, .34, .13), np.clip((y + .1) / .8, 0, 1) * (.75 + .4 * (np.sin(x * 2.4 + 1.2 * np.abs(z)) > .2))); c = lay(c, (.80, .74, .44), .95 * step(-.12, -.38, y) * (np.abs(z) < 1.25)); return lay(c, (.80, .36, .38), .95 * ((x > .15) & (y > -.10) & (y < .02) & (np.abs(z) < .42) & (x < 2.3)))
    out = [solid(f, d, 'croc', 2300, sym=False, hard=48, longest=1.5).tint(tc)]
    for s in (-1, 1):
        out += [col(ball((.02, .60, s * .42), .27, 'tooth', 10, 7), (.96, .80, .16)), ball((.19, .64, s * .44), .13, 'dark', 8, 6, (.8, 1.35, .6)), col(ball((-.05, .70, s * .42), .30, 'croc', 9, 5, (1.05, .65, 1.05), lo=.15) if False else ball((-.08, .72, s * .42), .27, 'croc', 9, 5, (1.05, .62, 1.05)), (.26, .38, .14))]
        for i in range(7): out.append(lathe([(0, .065), (.20, 0)], 'tooth', 5, 'y', (.55 + i * .28, -.06, s * (np.interp(.55 + i * .28, [.6, 1.5, 2.2, 2.55], [.55, .43, .49, .34])))))
    return out
def capA(f, a, b, ra, rb):      # capsule on both sides of z = 0
    p, q = np.array(a), np.array(b); v = q - p; A = np.abs(f.Z); t = np.clip(((f.X - p[0]) * v[0] + (f.Y - p[1]) * v[1] + (A - p[2]) * v[2]) / (v @ v), 0, 1); return np.sqrt((f.X - p[0] - v[0] * t) ** 2 + (f.Y - p[1] - v[1] * t) ** 2 + (A - p[2] - v[2] * t) ** 2) - (ra + (rb - ra) * t)


def crocjaw():      # upper jaw, closed position
    f = Field((-.4, 2.85), (-.15, .85), (-.95, .95), .055); A = np.abs(f.Z); X, Y = f.X, f.Y; w = np.interp(X, [-.2, .6, 1.5, 2.2, 2.6], [.74, .64, .50, .58, .42]); t = np.interp(X, [-.2, .5, 1.4, 2.1, 2.6], [.55, .42, .30, .36, .26]); d = smax(smax(A - w, Y - t, .22), smax(np.abs(X - 1.15) - 1.5, .02 - Y, .06), .10); d = smin(d, capA(f, (2.28, .34, .18), (2.34, .40, .20), .15, .13), .08); d = smax(d, -capA(f, (2.42, .52, .20), (2.5, .6, .22), .06, .05), .03); d = smin(d, capA(f, (.3, .36, .0), (1.9, .26, .0), .10, .06), .08)
    out = [solid(f, d, 'croc', 620, sym=False, hard=48, longest=.9).tint(lambda x, y, z: lay(mix((.40, .52, .19), (.24, .36, .13), np.clip(y / .45, 0, 1) * (.8 + .3 * (np.sin(x * 5) > .3))), (.80, .36, .38), .95 * (y < .05) * (np.abs(z) < .45)))]
    for s in (-1, 1):
        for i in range(8): out.append(lathe([(-.24, 0), (0, .07)], 'tooth', 5, 'y', (.42 + i * .28, .05, s * (np.interp(.42 + i * .28, [.6, 1.5, 2.2, 2.6], [.58, .45, .52, .36])))))
    return out


def hippo():      # back and head of the hippo, faces +X; the lower jaw hangs at (.7, .1)
    f = Field((-7.7, 3.65), (-2.5, 2.45), (-2.85, 2.85), .12); A = np.abs(f.Z); X, Y = f.X, f.Y; E = lambda c, s: (np.sqrt(((X - c[0]) / s[0]) ** 2 + ((Y - c[1]) / s[1]) ** 2 + ((A - c[2]) / s[2]) ** 2) - 1) * min(s)
    d = E((-3.4, -.45, 0), (4.1, 2.05, 2.6)); d = smin(d, E((-.6, .10, 0), (2.0, 1.55, 1.75)), .8); d = smin(d, E((.6, .75, 0), (1.5, 1.05, 1.35)), .5); d = smin(d, E((2.2, .72, .42), (1.35, .72, 1.0)), .4); d = smin(d, E((2.65, 1.08, .62), (.62, .42, .52)), .25); d = smax(d, -np.maximum(np.maximum(.14 - Y - 9 * 0, Y - .14) * 0 + (.10 - Y) * -1, .9 - X), .10) if False else smax(d, np.minimum(.12 - Y, .75 - X) * 1. * -1 if False else np.where(X > .8, .14 - Y, -9), .08)
    d = smin(d, E((.25, 1.62, .78), (.42, .40, .38)), .15); d = smin(d, capA(f, (-.45, 1.60, 1.0), (-.62, 2.05, 1.18), .24, .20), .12); d = smax(d, -E((-.42, 2.05, 1.14), (.14, .20, .16)), .05); d = smax(d, -E((3.05, 1.42, .62), (.20, .14, .20)), .05)
    for q in (-6.2, -.9): d = d - .05 * np.exp(-((X - q) / .25) ** 2) * (Y > 0)
    def tc(x, y, z): a = np.abs(z); c = np.tile((.53, .43, .49), (len(x), 1)) * (.94 + .10 * wob(x * .8, y, z * .8))[:, None]; c = lay(c, (.80, .56, .56), .75 * np.maximum(step(1.6, 3.2, x) * step(1.2, .3, y), step(.2, -1.0, y) * (x < .6))); c = lay(c, (.86, .45, .48), .97 * ((x > .8) & (y < .22) & (a < 1.25) & (x < 3.3))); return lay(c, (.12, .07, .08), .9 * (np.hypot(x - 3.1, a - .62) < .2) * (y > 1.1))
    out = [solid(f, d, 'hippo', 2100, sym=False, hard=70, longest=1.8).tint(tc)]
    for s in (-1, 1): out += [col(ball((.42, 1.74, s * .86), .24, 'tooth', 9, 6), (.96, .94, .86)), ball((.58, 1.78, s * .93), .13, 'dark', 8, 5), col(ball((.36, 1.88, s * .84), .27, 'hippo', 9, 5, (1, .6, 1)), (.48, .38, .44)), lathe([(-.24, 0), (-.22, .05), (.18, .12)], 'tooth', 6, 'y', (2.9, 0, s * .82))]
    return out


def hippojaw():      # lower jaw with tongue and tusks
    f = Field((-.1, 3.6), (-1.05, .3), (-1.5, 1.5), .085); A = np.abs(f.Z); X, Y = f.X, f.Y; w = np.interp(X, [0, 1.2, 2.4, 3.2], [1.05, .98, 1.18, .85]); d = smax(smax(A - w, np.abs(X - 1.65) - 1.55, .5), np.abs(Y + .32) - .42 + .10 * np.clip(1.4 - X, 0, 2), .28); d = smax(d, -smax(smax(A - w + .25, np.abs(X - 1.65) - 1.25, .4), -.12 - Y, .1), .08)
    out = [solid(f, d, 'hippo', 620, sym=False, hard=65, longest=1.2).tint(lambda x, y, z: lay(lay(np.tile((.53, .43, .49), (len(x), 1)), (.80, .56, .56), .7 * step(1.4, 3.0, x)), (.86, .42, .46), .97 * ((y > -.2) & (np.abs(z) < np.interp(x, [0, 1.2, 2.4, 3.2], [.9, .84, 1.02, .66])) & (x < 2.98))))]
    out += [col(ball((1.5, -.10, 0), .62, 'wet', 10, 6, (1.9, .28, 1)), (.84, .34, .40))]
    for s in (-1, 1): out += [tube([(2.55, -.05, s * .86), (2.62, .40, s * .92), (2.50, .72, s * .88)], [.17, .14, .05], 'tooth', 7), lathe([(-.05, .10), (.28, .04), (.3, 0)], 'tooth', 6, 'y', (2.85, .0, s * .32))] + [ball((.5 + .4 * i, .02, s * .80), .13, 'tooth', 6, 4) for i in range(4)]
    return out


def egret(k):      # white heron, 2.4 high, faces +X
    f = Field((-1.5, .95), (.7, 2.75), (-.5, .5), .045); d = f.ball((-.25, 1.12, 0), 1, (.72, .34, .33), rot('z', .28)) if False else smin(cap(f, (.12, 1.28, 0), (-.95, .98, 0), .32, .10), cap(f, (-.1, 1.2, 0), (-.5, 1.1, 0), .33, .28), .1); d = smin(d, chain(f, [(.15, 1.35, 0, .17), (.42, 1.62, 0, .10), (.22, 1.98, 0, .085), (.36, 2.32, 0, .09)], .05), .10) if k == 0 else smin(d, chain(f, [(.15, 1.35, 0, .17), (.50, 1.45, 0, .10), (.62, 1.75, 0, .085), (.70, 1.95, 0, .09)], .05), .10); H = np.array((.42, 2.36, 0) if k == 0 else (.76, 1.98, 0)); d = smin(d, f.ball(H, 1, (.17, .12, .11)), .05)
    out = [solid(f, d, 'feather', 340, sym=False, hard=80, longest=.8).tint(lambda x, y, z: lay(np.ones((len(x), 3)) * .97, (.80, .82, .84), .6 * (x < -.6)))]; out += [lathe([(0, .055), (.55, 0)], 'any', 5, 'x', H + (.13, 0, 0)).moved(np.eye(3)).tint(lambda x, y, z: np.tile((.93, .66, .14), (len(x), 1)))] + [ball(H + (.09, .03, s * .10), .025, 'dark', 4, 3) for s in (-1, 1)]
    return out + [q for s in (-1, 1) for q in (lit(col(tube([(-.15, .95, s * .13), (-.20 + .1 * s, .50, s * .13), (-.12 + .1 * s, 0, s * .13)], .035, 'any', 4), (.15, .14, .13)), .8), lit(col(bx((.02 + .1 * s, .02, s * .13), (.34, .03, .2), 'any', skip=('-y',)), (.15, .14, .13)), .8))]


def buffalo(k):      # grey water buffalo, 3.1 long, 2.2 high, faces +X; the second one grazes
    f = Field((-2.1, 2.55), (-.05, 2.45), (-.95, .95), .06); d = smin(f.ball((-.55, 1.35, 0), 1, (1.15, .62, .62)), f.ball((.55, 1.40, 0), 1, (.85, .66, .55)), .3); H = np.array((1.85, 1.72, 0) if k == 0 else (1.80, .72, 0)); d = smin(d, cap(f, (1.0, 1.55, 0), H, .42, .28), .2); d = smin(d, cap(f, H, H + (.46, -.24, 0) if k == 0 else H + (.22, -.42, 0), .27, .17), .1)
    for x, z in ((-1.25, .32), (-1.05, -.34), (.75, .30), (.95, -.32)): d = smin(d, chain(f, [(x, 1.1, z, .25), (x - .06, .58, z, .14), (x + .02, .12, z, .13)], .04), .10)
    d = smin(d, cap(f, (-1.65, 1.5, 0), (-1.80, .7, 0), .07, .05), .06); d = np.maximum(d, -f.Y); out = [solid(f, d, 'fur', 900, sym=False, hard=75, longest=.9).tint(lambda x, y, z: lay(np.tile((.40, .36, .34), (len(x), 1)), (.16, .14, .13), .8 * np.maximum(y < .16, (x > H[0] + .3) * 1.)))]
    for s in (-1, 1): out += [tube([H + (-.05, .20, s * .16), H + (-.25, .30, s * .52), H + (-.62, .52, s * .60), H + (-.78, .74, s * .36)], [.10, .09, .06, .02], 'any', 6).tint(lambda x, y, z: np.tile((.20, .18, .17), (len(x), 1))), col(ball(H + (-.18, .02, s * .38), .17, 'any', 6, 4, (.5, .45, 1.2)), (.28, .24, .23)), ball(H + (.12, .08, s * .22), .05, 'dark', 5, 4)]
    return out


# ------------------------------------------------------------------ plants
def frond():      # dry palm leaf on the ground, about 4 long along X
    V, F, K = [], [], []; n = 9; c = np.array((.74, .62, .36))
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n; p0, p1 = np.array((4 * t0, .12 + .5 * sin(PI * t0), 0)), np.array((4 * t1, .12 + .5 * sin(PI * t1), 0)); w = 1.0 * sin(PI * min(1, t0 * .9 + .14))
        for s in (-1, 1): o = len(V); V += [p0, p1, p0 + (.55, -.25 - .1 * (i % 3), s * w), (p0 + p1) / 2 + (.18, .02, s * w * .5)]; F += [[o, o + 1, o + 3], [o + 1, o + 2, o + 3], [o, o + 3, o + 2]]; K += [c, c, c * .72, c * (.9 + .1 * (i % 2))]
    p = giza.upward(V, F, 'leafy', 80); p.C = np.clip(np.array(K)[p.F], 0, 1); fn = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]); bad = fn[:, 1] < 0; p.F[bad] = p.F[bad][:, ::-1]; p.C[bad] = p.C[bad][:, ::-1]; p.N = np.tile((0., 1, 0), (len(p.F), 3, 1)); p.lit = .7; return [p]


def hyacinth(k):      # rosette of water hyacinth, 1 in radius; the second one in flower
    V, F, K = [], [], []; rg = np.random.default_rng(k + 5)
    for i in range(9):
        a = i * 2.4; r = .28 + .62 * (i / 9); u, s = np.array((cos(a), 0, sin(a))), np.array((-sin(a), 0, cos(a))); y = .62 - .42 * i / 9; g = np.array((.28, .54, .18)) * rg.uniform(.85, 1.2); o = len(V); w = .24 + .06 * (i % 2)
        V += [u * r * .4 + (0, y * .5, 0), u * r + s * w + (0, y + .06, 0), u * r - s * w + (0, y + .06, 0), u * r + (0, y - .03, 0), u * (r + .30) + (0, y + .10, 0)]; F += [[o, o + 1, o + 3], [o, o + 3, o + 2], [o + 1, o + 4, o + 3], [o + 3, o + 4, o + 2]]; K += [g * .6, g * 1.1, g, g * .8, g * 1.35]
    p = giza.upward(V, F, 'leafy', 70); fn = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]); bad = fn[:, 1] < 0; p.F[bad] = p.F[bad][:, ::-1]; p.C = np.clip(np.array(K)[p.F], 0, 1); p.N = np.tile((0., 1, 0), (len(p.F), 3, 1)); p.lit = .7; out = [p]
    if k: out += [lit(col(tube([(0, .1, 0), (.05, 1.0, .02)], .05, 'any', 4), (.40, .62, .28)), .8)] + [lit(col(ball((.17 * cos(i * 2.4) * (1 - i / 16), .72 + .09 * i, .17 * sin(i * 2.4) * (1 - i / 16)), .15, 'any', 5, 3, (1, .8, 1)), ((.66, .52, .88), (.76, .64, .95), (.56, .42, .82))[i % 3]), .8) for i in range(9)]
    return out


def tuft(k):      # grass, 1 high, in the instance's colour
    V, F, K = [], [], []; rg = np.random.default_rng(k)
    for i in range(6):
        a = i * TAU / 6 + rg.uniform(-.3, .3); l = rg.uniform(.22, .48); h = rg.uniform(.7, 1.1); b = np.array((cos(a), 0, sin(a))) * .10; s = np.array((-sin(a), 0, cos(a))) * .055; m = b + np.array((cos(a) * l * .45, h * .62, sin(a) * l * .45)); t = b + np.array((cos(a) * l, h, sin(a) * l)); o = len(V); V += [b - s, b + s, m - s * .8, m + s * .8, t]; F += [[o, o + 1, o + 2], [o + 1, o + 3, o + 2], [o + 2, o + 3, o + 4]]; K += [(.55,) * 3] * 2 + [(.95,) * 3] * 2 + [(1.25,) * 3]
    p = smooth_part(np.array(V), F, 'foliage', 80); p.C = np.clip(np.array(K)[p.F], 0, 1); p.N = np.tile((0., 1, 0), (len(p.F), 3, 1)); p.lit = .8; return [p]


def blue(ps):      # the lotus in sky blue
    ps[0].C = ps[0].C[..., [2, 1, 0]] * [.80, .92, 1.0]; return ps


def pencil(): return [col(lathe([(-8.5, 0), (-8.5, .36), (-8.35, .45), (8.5, .45)], 'gloss', 6, 'x', angle=20), (1, 1, 1)), lathe([(8.5, .45), (10.5, .14)], 'wood', 12, 'x'), col(lathe([(10.5, .14), (11.0, 0)], 'gloss', 8, 'x'), (.9, .9, .9))]


def eraser(): return [col(rbox((0, 0, 0), (5, 1.6, 2.6), .22, 'any'), (.93, .56, .64)), col(rbox((-.9, 0, 0), (3.0, 1.68, 2.68), .10, 'any'), (.18, .36, .66)), col(bx((-.9, .86, 0), (3.02, .03, .5), 'any'), CREAM)]


PROPS = {**{f'granite{k + 1}': (lambda k=k: granite(k)) for k in range(3)}, 'block1': lambda: block(0), 'block2': lambda: block(1), 'paving': paving, 'quarry': quarry, 'sledge': sledge, 'tower': tower, 'gate': gate, 'mast': mast, 'colossus': colossus, 'brazier': brazier, **{f'house{k + 1}': (lambda k=k: house(k)) for k in range(4)}, **{f'pot{k + 1}': (lambda k=k: pot(k)) for k in range(3)}, 'jar': jar,
         **{f'rowboat{k}': (lambda k=k: rowboat(k)) for k in range(4)}, 'felucca': felucca, 'felsail': felsail, 'felroll': lambda: felsail(True), 'croc': croc, 'crocjaw': crocjaw, 'hippo': hippo, 'hippojaw': hippojaw, 'egret1': lambda: egret(0), 'egret2': lambda: egret(1), 'buffalo1': lambda: buffalo(0), 'buffalo2': lambda: buffalo(1), 'camel': lambda: giza.camel(0),
         'palm1': lambda: giza.palm(1), 'palm2': lambda: giza.palm(2), 'palm3': lambda: giza.palm(5), 'papyrus1': lambda: giza.papyrus(1), 'papyrus2': lambda: giza.papyrus(2), 'lilypad': giza.lilypad, 'lotus1': giza.lotus, 'lotus2': lambda: blue(giza.lotus()), 'leaf1': lambda: giza.leaf(0), 'leaf2': lambda: giza.leaf(2), 'frond': frond, 'hyacinth1': lambda: hyacinth(0), 'hyacinth2': lambda: hyacinth(1), 'tuft1': lambda: tuft(1), 'tuft2': lambda: tuft(2), 'pencil': pencil, 'eraser': eraser}
