"""Giza Sandpit: pyramids, sphinx and castles of moulded sand, camels, palms, papyrus, sand toys, shells, reels, paper boat, geranium. In table units."""
from vh_lib import *
from garden import mix, lay, step, wob, grey, sheet, join, split, paint, cut_base, align
from gingerbread import col, facet, bx
from toybox import cap, chain, extr
import moselle
from fouer import lit
cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 25 pebble times the instance's colour, 28/35 wood along X, 29 sand)
MAT.update(sand=((.88, .76, .54), .97, 0, 0, 29), plas=((.9, .9, .9), .26, 0, .8, 0), toy=((.9, .9, .9), .40, 0, .45, 0), any=((1, 1, 1), .8, 0, 0, 0), shell=((1, 1, 1), .38, 0, .5, 1), foliage=((1, 1, 1), .75, 0, 0, 1), leafy=((.3, .5, .2), .7, 0, 0, 0), beech=((.80, .62, .38), .62, 0, 0, 35), stick=((.86, .74, .54), .75, 0, 0, 28), paper=((.96, .94, .90), .85, 0, 0, 0),
           steel=((.80, .82, .85), .28, 1, 0, 0), brass=((.90, .70, .30), .28, 1, 0, 0), clay=((.76, .41, .25), .88, 0, 0, 27), dark=((.05, .045, .04), .5, 0, .3, 0), thread=((.91, .86, .75), .95, 0, 0, 0))
DRY, DAMP = np.array((.90, .78, .55)), np.array((.66, .52, .34))
def sandy(k=1., h=2.6): return lambda x, y, z: lay(np.tile(DRY * k, (len(x), 1)) * (.95 + .07 * wob(x * .7, y * .9, z * .7, 1.1))[:, None], DAMP, .75 * step(h, .1, y + .35 * wob(x, 0, z, .9)))


# ------------------------------------------------------------------ moulded sand
def pyramid(B, H, N, tris, seed):      # N steps, crumbled at one corner, an entrance pressed in with a finger towards +Z
    h = B / 40; f = Field((-B * 1.14, B * 1.14), (-.5, H + .6), (-B * 1.14, B * 1.14), h); X, Y, Z = np.abs(f.X), f.Y, np.abs(f.Z); d = None; e = .10 * wob(f.X * 1.3, f.Y * 1.7, f.Z * 1.3) + .06 * wob(f.X * 3.1, f.Y * 2.9, f.Z * 3.1); t = H / N
    for i in range(N): s = B * (1 - i / N) - .12 * (i % 2); q = smax(smax(X - s, Z - s, .9), Y - t * (i + 1) + .04, .45); d = q if d is None else np.minimum(d, q)
    d = d + e * .9; a = seed * 2.4; cx, cz = B * .93 * np.sign(cos(a)), B * .93 * np.sign(sin(a)); d = smax(d, -(f.ball((cx, H * .13, cz), B * .26) + e * 2), .5); g = np.hypot(f.X - cx * .98, f.Z - cz * .98); d = smin(d, smax(f.Y - B * .10 * np.clip(1 - g / (B * .30), 0, 1) + e * 1.5, g - B * .34, .3), .5)
    d = smin(d, f.Y + .02 + .13 * np.maximum(np.maximum(X, Z) - B, 0) + (np.maximum(X, Z) > B * 1.10) * 1., .5); w = B * .10; q = smax(np.abs(f.X) - w, f.Y - H * .16 + .5 * np.abs(f.X), .2); d = smax(d, -np.maximum(q, B * .80 - f.Z), .15); d = np.maximum(d, -f.Y - .3)
    p = solid(f, d, 'sand', tris, sym=False, hard=42, longest=B * .55); s = sandy(1, 2.4); p.tint(lambda x, y, z: lay(s(x, y, z) * (.97 + .05 * (np.floor(y / t) % 2))[:, None], (.40, .30, .18), .8 * ((np.abs(x) < w * .9) & (y < H * .15) & (z > B * .70) & (z < B * .97))))
    rg = np.random.default_rng(seed); return [p] + [ball((cx * rg.uniform(.92, 1.16), .15, cz * rg.uniform(.92, 1.16)), rg.uniform(.2, .55) * B / 14, 'sand', 6, 3, (1, .8, 1)) for _ in range(7)] + [q.moved(np.eye(3) * B / 15, (x * B, H / N * k + .1, B * (1 - (k - .5) / N) + .05)) for x, k in ((-.45, 1), (.45, 1)) for q in shellpart((.96, .90, .82))]


def shellpart(c):      # a shell pressed upright into the sand, facing +Z
    p = scallop(0)[0].moved(np.eye(3) * 1.0).moved(rot('x', PI / 2), (0, 1.0, 0)); p.mat = 'plas'; return [p.tint(lambda x, y, z: np.tile(c, (len(x), 1)))]


def sphinx():      # lion with a king's head, faces +X, 13.6 high; the pebble eyes come from the game at (8.55, 10.55, +-1)
    f = Field((-14.6, 16.2), (-.5, 14.4), (-7.0, 7.0), .165); A = np.abs(f.Z); X, Y = f.X, f.Y; e = .07 * wob(X * 1.5, Y * 1.9, f.Z * 1.5) + .04 * wob(X * 3.3, Y * 3.7, f.Z * 3.3); E = lambda c, s: (np.sqrt(((X - c[0]) / s[0]) ** 2 + ((Y - c[1]) / s[1]) ** 2 + ((A - c[2]) / s[2]) ** 2) - 1) * min(s)
    bx3 = lambda c, a, r: smax(smax(np.abs(X - c[0]) - a[0], np.abs(Y - c[1]) - a[1], r), np.abs(A - c[2]) - a[2], r)
    b = E((-2, 2.7, 0), (10.2, 4.3, 4.3)); b = smin(b, E((-8.6, 2.7, 2.3), (4.7, 3.9, 2.7)), .7); b = smin(b, bx3((-5.6, .8, 4.8), (3.4, .95, 1.05), 1.1), .35); b = smin(b, E((4.4, 4.3, 0), (3.7, 5.2, 4.1)), 1.0); b = smin(b, E((3.4, 3.6, 3.0), (2.6, 3.6, 1.7)), .5)
    leg = bx3((9.0, 1.15, 2.6), (5.9, 1.30, 1.30), 1.0)
    for k in (-1, 0, 1): leg = smin(leg, E((14.5, .82, 2.6 + k * .82), (.95, .82, .50)), .12)
    b = smin(b, leg, .30)
    for k in (-1, 0, 1): b = smin(b, E((-2.6, .60, 4.8 + k * .66), (.75, .62, .40)), .10)
    b = smin(b, chain(f, [(-11.8, 1.4, 1.5, .6), (-12.6, .6, 4.2, .52), (-10.2, .5, 5.7, .48), (-7.6, .6, 6.1, .60)], .2), .2); b = b - .10 * np.sin(Y * 3.4 + .5 * X) * np.clip((4.2 - np.abs(X + 3)) / 3, 0, 1) * (Y > 1.2)      # courses of the bedrock
    neck = np.hypot((X - 5.6) / 1.0, f.Z / 1.0) - 2.2; b = smin(b, np.maximum(neck, np.abs(Y - 7.4) - 2.0), .6); w = np.interp(Y, [6.9, 8, 10, 11.6, 12.7, 13.3], [4.35, 4.15, 3.45, 2.95, 2.25, 1.0]); th = np.interp(Y, [6.9, 12, 13.4], [1.7, 2.1, 1.2]); u = np.abs(((Y * 1.35 + A * .28) % 1) - .5) * 2
    n = smax(smax(A - w, np.abs(X - 4.7) - th, 1.1), np.maximum(6.9 - Y, Y - 13.3), .8) + .15 * (u > .5) - .05; lap = bx3((7.0, 6.3, 2.55), (.75, 2.2, .85), .5) + .12 * (((Y * 1.55) % 1) > .5) - .04; hd = E((6.5, 10.3, 0), (2.45, 2.95, 2.25)); hd = smin(hd, E((7.3, 8.7, 0), (1.55, 1.15, 1.55)), .5)
    hd = smin(hd, E((8.05, 9.35, 1.15), (.75, .75, .75)), .45); hd = smax(hd, -E((8.95, 10.6, 1.02), (.62, .42, .72)), .25); hd = smin(hd, chain(f, [(8.62, 11.1, 0, .30), (9.15, 9.85, 0, .42)], .1), .25); hd = smin(hd, E((8.95, 9.75, .38), (.35, .28, .28)), .15)
    lip = np.minimum(cap(f, (8.72, 9.02, -.62), (8.72, 9.02, .62), .20), cap(f, (8.66, 8.70, -.50), (8.66, 8.70, .50), .23)); hd = smin(hd, lip, .10); hd = smin(hd, E((8.35, 8.10, 0), (.60, .48, .75)), .3); hd = smin(hd, cap(f, (6.9, 10.9, -2.55), (6.9, 9.7, -2.45), .45, .32), .12); hd = smin(hd, cap(f, (6.9, 10.9, 2.55), (6.9, 9.7, 2.45), .45, .32), .12)
    br = smax(E((6.4, 11.9, 0), (2.62, 1.1, 2.55)), np.abs(Y - 12.05) - .36, .15); beard = cap(f, (8.35, 7.75, 0), (8.65, 5.9, 0), .46, .62) + .09 * (((Y * 1.9) % 1) > .5); cobra = chain(f, [(8.75, 12.0, 0, .34), (9.10, 12.7, 0, .42), (8.95, 13.35, 0, .26), (9.35, 13.45, 0, .18)], .08)
    d = smin(b, n, .25); d = smin(d, lap, .15)
    for q in (hd, br, beard, cobra): d = smin(d, q, .08)
    d = np.maximum(smin(d + e, Y + .02 + .10 * np.maximum(np.hypot(X * .42, f.Z) - 5.4, 0), .5) if False else d + e, -Y - .3); s = sandy(1.0, 2.0)
    def tc(x, y, z):
        c = s(x, y, z); a = np.abs(z); hood = (a < 4.6) & (x > 2.4) & (x < 7.4) & (y > 7.0) & ((a > 2.35) | (x < 5.8) | (y > 12.4)); c = lay(c, (.72, .56, .34), .75 * hood * (np.abs(((y * 1.35 + a * .28) % 1) - .5) * 2 > .5)); c = lay(c, (.74, .58, .36), .7 * ((np.abs(y - 6.3) < 2.2) & (x > 6.4) & (a > 1.6) & (a < 3.5) & (x < 8) & (((y * 1.55) % 1) > .5))); return lay(c, (.70, .53, .33), .5 * step(8.35, 8.0, x) * (np.abs(y - 10.6) < .5) * (np.abs(a - 1.0) < .8) * (x > 7.6))
    return [solid(f, d, 'sand', 6200, sym=False, hard=48, longest=2.2).tint(tc)]


def turret(k):      # bucket turret, radius 3.4, 8 high with ring grooves, battlements and holes poked with a finger; damp at the foot
    f = Field((-4.2, 4.2), (-.4, 9.6), (-4.2, 4.2), .16); r = np.hypot(f.X, f.Z); a = np.arctan2(f.Z, f.X) + k * .6; y = f.Y; e = .08 * wob(f.X * 1.6, y * 2 + k * 5, f.Z * 1.6) + .04 * wob(f.X * 3.5, y * 3.5, f.Z * 3.5); R = 3.35 - .42 * y / 8 + .10 * np.sign(np.sin(y * PI / 1.33)) * (y < 7.4) + .55 * np.exp(-np.maximum(y, 0) * 2.2) + .20 * (y > 7.2); t = 8.0 + .95 * (np.cos(a * 7) > -.15)
    d = smax(r - R, y - t, .22); d = smax(d, -np.maximum(r - 1.75, 7.75 - y), .2)
    for i in range(5): b = i / 5 * TAU + k; c = np.array((cos(b), 0, sin(b))) * 2.9; d = smax(d, -f.ball((c[0], 5.2 if i % 2 else 3.2, c[2]), .50, (1, 1.35, 1)), .15)
    p = solid(f, np.maximum(d + e, -y - .35), 'sand', 900, sym=False, hard=42, longest=2.4); s = sandy(1.03, 2.0)
    return [p.tint(lambda x, y, z: lay(s(x, y, z), (.45, .34, .21), .75 * step(2.95, 2.55, np.hypot(x, z)) * (y < 6.4) * (y > 2.2)))]


def cwall():      # wall between two turrets, 6 long, 3 high
    f = Field((-3.4, 3.4), (-.4, 3.6), (-1.5, 1.5), .11); y = f.Y; e = .07 * wob(f.X * 1.9, y * 2, f.Z * 2.1); d = smax(np.abs(f.X) - 3.1, np.abs(f.Z) - .82 - .35 * np.exp(-np.maximum(y, 0) * 2), .2); d = smax(d, y - 2.45 - .62 * (np.cos(f.X * TAU / 1.24) > 0), .16); d = smax(d, -np.minimum(np.hypot(f.X, y - .85) - .62, smax(np.abs(f.X) - .62, y - .85, .05)), .12)
    return [solid(f, np.maximum(d + e, -y - .35), 'sand', 500, sym=False, hard=42, longest=2).tint(sandy(1.0, 1.6))]


def pile(k):      # little heap of sand, radius 1, .5 high
    f = Field((-1.2, 1.2), (-.12, .8), (-1.2, 1.2), .05); r = np.hypot(f.X, f.Z); return [solid(f, np.maximum(f.Y - .5 * np.clip(1 - r, 0, 1) ** .9 + .04 * wob(f.X * 5 + k, 0, f.Z * 5) + .1 * (r > 1.08), -f.Y - .08), 'sand', 160, sym=False, hard=60, longest=.8).tint(lambda x, y, z: np.tile(DRY * 1.04, (len(x), 1)))]


# ------------------------------------------------------------------ camels and plants
def camel(k):      # wooden-looking toy camel, faces +X, 7 high, in stride
    c0 = [(.80, .59, .35), (.72, .50, .29), (.88, .70, .46)][k]; rug, tr = [((.76, .16, .13), (.93, .72, .26)), ((.12, .34, .66), (.95, .80, .36)), ((.12, .50, .40), (.95, .62, .20))][k]; f = Field((-3.3, 4.9), (-.06, 6.9), (-1.6, 1.6), .075); X, Y = f.X, f.Y
    d = smin(f.ball((-.9, 3.55, 0), 1, (1.45, 1.12, .92)), f.ball((.95, 3.60, 0), 1, (1.35, 1.05, .88)), .6); hump = f.ball((-.05, 4.75, 0), 1, (1.15, 1.05, .62)); d = smin(d, hump, .55); d = smin(d, chain(f, [(1.8, 3.75, 0, .58), (2.75, 3.55, 0, .44), (3.25, 4.35, 0, .34), (3.35, 5.35, 0, .29)], .25), .4); d = smin(d, chain(f, [(3.35, 5.55, 0, .36), (4.05, 5.45, 0, .27), (4.42, 5.25, 0, .22)], .15), .12)
    for s in (-1, 1): d = smin(d, cap(f, (3.12, 5.78, s * .22), (2.95, 6.10, s * .36), .10, .05), .04)
    G = [[(1.45, 3.1, .46, .40), (1.75, 1.85, .48, .22), (2.05, .40, .48, .15)], [(1.40, 3.1, -.46, .40), (1.25, 1.80, -.48, .22), (.75, .50, -.48, .15)], [(-1.55, 3.2, .46, .52), (-1.75, 1.80, .48, .23), (-2.35, .48, .48, .15)], [(-1.50, 3.2, -.46, .52), (-1.20, 1.80, -.48, .23), (-1.05, .40, -.48, .15)]]
    for q in G: d = smin(d, chain(f, q, .1), .18); x, y, z, _ = q[-1]; d = smin(d, f.ball((x + .10, max(.14, y - .28), z), .30, (1.15, .55, .95)), .08); d = smin(d, f.ball(q[1][:3], .27), .1)
    d = smin(d, chain(f, [(-2.2, 3.7, 0, .10), (-2.65, 3.0, 0, .08), (-2.70, 2.3, 0, .07)], .05), .1); d = smin(d, f.ball((-2.70, 2.15, 0), .17, (.8, 1.4, .8)), .05); d = np.maximum(d, .0 - Y)
    def tc(x, y, z): c = np.tile(c0, (len(x), 1)) * (.96 + .06 * wob(x, y, z, 1.4))[:, None]; c = lay(c, np.array(c0) * .62, np.maximum((y < .34), .8 * ((x < -2.5) & (y < 2.4)))); c = lay(c, np.array(c0) * .72, .6 * step(4.1, 4.5, x)); return lay(c, np.array(c0) * .72, .7 * step(5.3, 5.8, y) * (x < 1.5))
    out = [solid(f, d, 'toy', 1250, sym=False, hard=70, longest=1.6).tint(tc)]; r = smax(d - .13, np.abs(X + .05) - 1.02, .08); r = smax(r, 3.05 - Y, .05); r = smax(r, -(d - .02), .03); R = solid(f, r, 'any', 260, sym=False, hard=55, longest=2.4)
    for q in (-.88, -.68, -.24, .14, .58, .78): R = split(R, lambda x, y, z: x, q)
    R = split(R, lambda x, y, z: y, 3.38)
    for q in (3.75, 4.05, 4.4, 4.7, 5.05, 5.35): R = split(R, lambda x, y, z: y, q)
    out.append(facet(R, lambda x, y, z: tr if y < 3.38 or .68 < abs(x + .05 - .05) < .80 and x > 0 or -.88 < x < -.68 else (.96, .93, .86) if -.24 < x < .14 and (3.75 < y < 4.05 or 4.4 < y < 4.7 or 5.05 < y < 5.35) else rug))
    for s in (-1, 1): out += [col(lathe([(-.55, 0), (-.55, .24), (-.45, .30), (.45, .30), (.55, .24), (.55, 0)], 'any', 9, 'x', (-.05, 3.85, s * 1.16)), tr), *[lathe([(x - .05, .315), (x + .05, .315)], 'stick', 9, 'x', (-.05, 3.85, s * 1.16)) for x in (-.3, .3)]] + [col(ball((x, 2.96, s * .99), .10, 'any', 5, 3, (.8, 1.4, .8)), tr) for x in (-.85, -.3, .25, .8)] + [ball((3.62, 5.72, s * .27), .085, 'dark', 6, 4), lit(tube([(4.25, 5.35, s * .22), (3.4, 5.20, s * .33), (2.4, 4.45, s * .40), (1.0, 4.55, s * .30)], .035, 'any', 3), .5).tint(lambda x, y, z: np.tile(rug, (len(x), 1)))]
    out += [col(lathe([(-.05, .335), (.05, .335)], 'any', 8, 'x').moved(rot('z', 1.3), (3.30, 4.75, 0)), rug), ball((3.05, 4.2, 0), .01, 'brass', 3, 2), ball((3.62, 4.40, 0), .16, 'brass', 7, 5)]
    return [p.moved(np.eye(3) * 1.25) for p in out]


def palm(seed):      # 15 high, bent towards +X, nine feathered fronds of about 7.6, dates
    rg = np.random.default_rng(seed); H, bend, n = 15., 2.2, 9; out = []; C = lambda t: np.array((bend * t * t, H * t, 0.))
    for i in range(n):
        a, b = C(i / n), C((i + 1) / n + .012); u = b - a; L = np.linalg.norm(u); r0, r1 = .80 - .34 * i / n, .80 - .34 * (i + 1) / n; q = lathe([(0, r0 * .86), (L * .82, r1 * 1.16), (L, r1 * 1.08), (L, 0)], 'any', 8, 'y', angle=35).moved(align(u / L), a); out.append(col(q, np.array((.52, .37, .22)) * (1 + .10 * (-1) ** i)))
    T = C(1); V, F, K = [], [], []
    for k in range(9):
        a = (k / 9) * TAU + (k % 2) * .25; L = 7.3 + (k % 3) * .55; lift = 2.5 - (k % 2) * 1.0; D, S = np.array((cos(a), 0, sin(a))), np.array((-sin(a), 0, cos(a))); m = 9; P = [T + D * L * t + np.array((0, .3 + lift * t - (lift + 3.4) * t * t, 0)) for t in np.linspace(0, 1, m + 1)]; g = np.array([(.34, .56, .20), (.42, .62, .22), (.30, .50, .18)][k % 3])
        for i in range(m):
            t = (i + .5) / m; w = 1.75 * sin(PI * min(1, t * .92 + .10)) * (1 - .25 * t) + .15; p0, p1 = P[i], P[i + 1]; f = p1 - p0
            for s in (-1, 1): o = len(V); tip = p0 + f * (.9 + .7 * t) + S * s * w + np.array((0, -.42 * w, 0)); V += [p0, p1, tip, (p0 + p1) / 2 + S * s * w * .5 + f * .15 + np.array((0, .02, 0))]; F += [[o, o + 1, o + 3], [o + 1, o + 2, o + 3], [o, o + 3, o + 2]]; K += [g * 1.25, g * 1.25, g * .82, g]
    V = np.array(V); p = smooth_part(V, F, 'leafy', 80); fn = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]); bad = fn[:, 1] < 0; p.F[bad] = p.F[bad][:, ::-1]; nn = np.tile((0., 1, 0), (len(p.F), 3, 1)) + (p.V[p.F] - T) * [.05, 0, .05]; p.N = nn / np.linalg.norm(nn, axis=2)[..., None]; p.C = np.clip(np.array(K)[p.F], 0, 1); p.lit = .55
    out += [p] + [lit(col(ball(T + (cos(q * 2.1) * .72, -.55, sin(q * 2.1) * .72), .52, 'any', 8, 5, (.9, 1.1, .9)), (.55, .30, .12)), .4) for q in range(3)]; return out


def papyrus(seed):      # five stems about 5 high with drooping tufts of rays
    rg = np.random.default_rng(seed); out = []; V, F, K = [], [], []
    for k in range(5):
        a = k * 1.3 + seed; d = .75 if k else 0; h = 4.1 + (k % 3) * .85; b = np.array((cos(a) * d, 0, sin(a) * d)); t = b * 1.9 + (0, h, 0); m = (b + t) / 2 + b * .25; out.append(lit(col(tube([b, m, t], [.12, .10, .07], 'leafy', 4, caps=False), (.36, .54, .21))))
        for i in range(16):
            q = i / 16 * TAU + rg.uniform(-.15, .15); r = rg.uniform(.95, 1.35); u = np.array((cos(q), 0, sin(q))); s = np.array((-sin(q), 0, cos(q))) * .085; o = len(V); y = rg.uniform(.25, .75); V += [t, t + u * r * .55 + (0, y, 0) - s, t + u * r * .55 + (0, y, 0) + s, t + u * r + (0, y * .5 - .25, 0)]; F += [[o, o + 1, o + 2], [o + 1, o + 3, o + 2]]; g = np.array((.52, .70, .25)) * rg.uniform(.8, 1.15); K += [g * .8, g, g, g * 1.25]
    p = smooth_part(np.array(V), F, 'leafy', 80); fn = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]); bad = fn[:, 1] < 0; p.F[bad] = p.F[bad][:, ::-1]; p.N = np.tile((0., 1, 0), (len(p.F), 3, 1)); p.C = np.clip(np.array(K)[p.F], 0, 1); p.lit = .6; return out + [p]


def lilypad(): p = lathe([(0, 1.45), (.10, 1.52), (.05, 1.40), (.03, .7), (.0, 0)][::-1], 'leafy', 14, 'y', a0=.25, a1=TAU - .25); n = p if p.N[..., 1].mean() > 0 else Part(p.V, p.F[:, ::-1], -p.N[:, ::-1], p.mat); n.lit = .7; return [n.tint(lambda x, y, z: mix((.42, .62, .26), (.20, .44, .16), np.clip(np.hypot(x, z) / 1.5, 0, 1) * (.7 + .3 * np.cos(np.arctan2(z, x) * 9))))]


def lotus():      # open blossom, .85 in radius
    V, F, K = [], [], []
    for r, y, n, o_, L in ((.12, .10, 8, 0, .80), (.08, .18, 8, .4, .66), (.04, .24, 6, .2, .48)):
        for i in range(n):
            a = i / n * TAU + o_; u, s = np.array((cos(a), 0, sin(a))), np.array((-sin(a), 0, cos(a))); o = len(V); V += [u * r + (0, y, 0), u * (r + L * .55) + s * L * .30 + (0, y + L * .30, 0), u * (r + L * .55) - s * L * .30 + (0, y + L * .30, 0), u * (r + L) + (0, y + L * .75, 0)]; F += [[o, o + 1, o + 2], [o + 1, o + 3, o + 2]]; K += [(.98, .86, .60), (.98, .74, .84), (.98, .74, .84), (.92, .42, .64)]
    p = smooth_part(np.array(V), F, 'leafy', 80); fn = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]); bad = fn[:, 1] < 0; p.F[bad] = p.F[bad][:, ::-1]; p.N = np.tile((0., 1, 0), (len(p.F), 3, 1)); p.C = np.array(K)[p.F]; p.lit = .8; return [p, col(ball((0, .28, 0), .16, 'any', 7, 4), (.96, .78, .20))]


def leaf(seed):      # fallen leaf, 4.2 long along Z, a little curled, veins; instance colour
    n = 6; V, F, K = [], [], []; W = [.05, .55, .82, .78, .48, .16, .02]
    for i in range(n + 1):
        z = -2 + 4.2 * i / n; y = .05 + .22 * (i / n - .4) ** 2 * (1 + seed)
        for e, q in ((-1, .24), (-.5, .13), (0, .02), (.5, .13), (1, .24)): V.append((e * W[i], y + q * W[i] * 1.6 + .03 * (i % 2) * abs(e), z)); K.append((.74,) * 3 if e == 0 else (.92 + .1 * (i % 2),) * 3 if abs(e) < 1 else (.84,) * 3)
    for i in range(n):
        for j in range(4): a = i * 5 + j; F += [[a, a + 5, a + 1], [a + 1, a + 5, a + 6]]
    p = smooth_part(np.array(V), F, 'foliage', 50); p.C = np.clip(np.array(K)[p.F], 0, 1); p.lit = .7; return [p, lit(col(tube([(0, .1, 1.9), (.1, .06, 2.7)], .05, 'foliage', 3), (.7, .7, .7)))]


# ------------------------------------------------------------------ shells and pebbles
def upward(V, F, mat, ang):
    p = smooth_part(np.array(V, float), F, mat, ang)
    return smooth_part(np.array(V, float), [t[::-1] for t in F], mat, ang) if p.N[..., 1].mean() < 0 else p


def scallop(k):      # ribbed fan, about 1 in radius, .5 high; instance colour
    n = 11; R = [0, .35, .72, 1.0]; V, F, K = [(0, .10, .72)], [], [(.86, .80, .78)]; A = np.linspace(-1.12, 1.12, n) + PI / 2 * 3
    for j in range(1, 4):
        for i, a in enumerate(A): rib = i % 2; r = R[j] * (1.62 + .07 * rib) * (1 - .10 * abs(i - n // 2) / (n // 2)); q = R[j]; V.append((r * cos(a) * .95, .52 * sin(PI * min(1, .14 + q * .84)) * (1 - .7 * (abs(i - n // 2) / (n // 2)) ** 2) + .06 * rib * (j > 1) + .01, .72 + r * sin(a))); K.append(np.array((1, .97, .95)) * (.80 + .20 * rib) * ((.90 if j == 2 else 1.0)))
    F += [[0, 1 + i, 2 + i] for i in range(n - 1)] + [t for j in range(2) for i in range(n - 1) for a in [1 + j * n + i] for t in ([a, a + n, a + 1], [a + 1, a + n, a + n + 1])]
    p = upward(V, F, 'shell', 32); p.C = np.clip(np.array(K)[p.F], 0, 1); p.lit = .5; return [p, lit(col(bx((0, .13, .74), (.62, .16, .16), 'shell', skip=('-y',)), (.88, .82, .80)))]


def cockle():      # rounder shell, closed
    n, m = 12, 4; V, F, K = [(0, .52, -.05)], [], [(.92, .86, .82)]
    for j in range(1, m + 1):
        for i in range(n): a = i / n * TAU; q = j / m; r = q * (1 + .07 * (i % 2)); V.append((r * cos(a) * 1.0, .52 * math.sqrt(max(0, 1 - q * q)) + .02 * (i % 2), -.05 + .18 * (1 - q) * 0 + r * sin(a) * .88)); K.append(np.array((1, .96, .92)) * ((.84, 1.0)[i % 2]) * ((1, .86, 1, .92)[j - 1]))
    F += [[0, 1 + i, 1 + (i + 1) % n] for i in range(n)] + [t for j in range(m - 1) for i in range(n) for a, b in [(1 + j * n + i, 1 + j * n + (i + 1) % n)] for t in ([a, a + n, b], [b, a + n, b + n])]
    p = upward(V, F, 'shell', 32); p.C = np.clip(np.array(K)[p.F], 0, 1); p.lit = .5; return [p]


def whelk():      # pointed spiral shell lying along X, 2.4 long
    prof = [(-1.25, 0), (-1.0, .22), (-.55, .50), (-.10, .60), (.05, .48), (.35, .47), (.45, .36), (.68, .34), (.76, .24), (.95, .21), (1.20, 0)]; p = lathe(prof, 'shell', 9, 'x', (0, .42, 0), 32); p.tint(lambda x, y, z: lay(np.tile((1, .96, .92), (len(x), 1)), (.76, .56, .44), .7 * (np.sin(x * 9 + np.arctan2(z, y - .42)) > .3))); p.lit = .4; return [p]


# ------------------------------------------------------------------ sand toys
TQ, YE, RD, BU, OR, PK = (.07, .62, .60), (.96, .76, .16), (.87, .18, .14), (.14, .37, .78), (.95, .47, .12), (.90, .28, .54)
def wateringcan():      # spout along +X, 13 high, rose at (15.7, 11.7)
    Q = np.diag([1.28, 1, 1.]); b = lathe([(0, 0), (0, 5.4), (.3, 5.65), (1.2, 5.65), (1.5, 5.45), (4.2, 5.3), (4.4, 5.5), (5.0, 5.5), (5.2, 5.25), (9.4, 5.0), (9.7, 5.2), (10.2, 5.2), (10.5, 4.9), (11.2, 3.9), (11.7, 2.2), (11.8, 0)], 'plas', 40, 'y', angle=30).moved(Q); out = [col(b, TQ)]
    out += [col(tube([(5.2, 2.6, 0), (8.2, 4.4, 0), (11.6, 8.2, 0), (15.0, 11.2, 0)], [1.45, 1.1, .85, .75], 'plas', 12, round_=2., caps=False), TQ)]; M = rot('z', -.86); T = (15.0, 11.2, 0); r = [col(lathe([(-.3, .85), (.3, 1.1), (1.2, 2.2), (1.55, 2.3), (1.75, 2.1), (1.9, 1.2), (1.95, 0)], 'plas', 24, 'y', angle=35).moved(M, T), YE)]
    r += [col(disc(.17, .03, 'dark', 6, 'y', (q * cos(a), 1.87 + .05 * (1 - q / 2) if q < 1.3 else 1.80, q * sin(a))).moved(M, T), (.35, .24, .03)) for q, n in ((.0, 1), (.75, 6), (1.45, 11)) for a in np.arange(n) / n * TAU]
    out += r + [col(tube([(-5.6, 3.2, 0), (-8.8, 4.6, 0), (-9.2, 8.6, 0), (-6.2, 13.0, 0), (-1.0, 14.6, 0), (3.2, 13.0, 0), (4.3, 10.3, 0)], .72, 'plas', 10, round_=2.2, caps=False), YE), col(lathe([(10.8, 1.9), (12.2, 1.95), (12.35, 1.8), (12.2, 1.65), (11.2, 1.6)], 'plas', 20, 'y', (-3.6, 0, 0), 35), YE)]
    for s in (-1, 1):      # a daisy on each side
        for a in np.arange(8) / 8 * TAU: out.append(col(ball((1.25 * cos(a) + .2, 7.2 + 1.25 * sin(a), 0), .66, 'plas', 8, 5, (1, 1, .28)), (.97, .96, .92)).moved(t=(0, 0, s * 5.12)))
        out.append(col(ball((.2, 7.2, s * 5.2), .72, 'plas', 10, 6, (1, 1, .4)), YE))
    return out


def spade():      # plastic spade along X: grip at -10.8, tip of the blade at 19.4
    f = Field((8.4, 20), (-.1, 2.2), (-5, 5), .11); b = f.plan([(9.6, -4.0, .8), (15.6, -4.35, 2), (19.5, 0, 2.6), (15.6, 4.35, 2), (9.6, 4.0, .8)] if False else [(9.6, -4.1), (15.4, -4.4), (18.2, -2.9), (19.5, 0), (18.2, 2.9), (15.4, 4.4), (9.6, 4.1)], .6); y = .32 + .055 * f.Z ** 2 + .025 * np.maximum(14 - f.X, 0) ** 1.5; d = smax(b, np.abs(f.Y - y) - .15, .12)
    d = smin(d, smax(b + .5, np.abs(f.Z) - .32 + .02 * (f.X - 9), .1) + np.maximum(np.abs(f.Y - y - .15) - .16, 0), .12); out = [col(solid(f, d, 'plas', 1100, hard=60, longest=2.5), RD), col(lathe([(7.4, .78), (7.6, 1.0), (10.4, .95), (11.4, .5), (11.6, 0)], 'plas', 14, 'x', (0, .95, 0)), RD)]
    out += [col(lathe([(-7.4, .72), (-7.2, .80), (-6.6, .80), (-6.4, .68), (7.5, .68)], 'plas', 14, 'x', (0, .95, 0)), BU)] + [col(lathe([(x - .16, .69), (x - .1, .80), (x + .1, .80), (x + .16, .69)], 'plas', 14, 'x', (0, .95, 0)), BU) for x in (4.6, 5.4, 6.2)]
    return out + [col(tube([(-7.0, .95, 0), (-8.0, .95, 1.7), (-9.2, .95, 2.6), (-10.8, .95, 2.4), (-11.0, .95, 0), (-10.8, .95, -2.4), (-9.2, .95, -2.6), (-8.0, .95, -1.7)], .62, 'plas', 10, True), BU)]


def roller():      # wooden toy roller: drum across Z at the origin, handle towards +X
    d = lathe([(-4.05, 0), (-4.05, 2.0), (-3.9, 2.2), (-3.2, 2.2), (-3.1, 2.12), (-2.95, 2.12), (-2.85, 2.2), (2.85, 2.2), (2.95, 2.12), (3.1, 2.12), (3.2, 2.2), (3.9, 2.2), (4.05, 2.0), (4.05, 0)], 'any', 32, 'z', (0, 2.2, 0)).tint(lambda x, y, z: np.array((.80, .60, .37)) * (.90 + .12 * wob(x * .8, y * .8, z * 3.0, 1.0) + .06 * np.sin(np.hypot(x, y - 2.2) * 9 * (np.abs(z) > 4)))[:, None]); out = [d]
    for s in (-1, 1): out += [rbox((4.2, 3.55, s * 4.55), (9.4, .95, .52), .16, 'beech', M=rot('z', .32)), lathe([(0, .42), (.22, .42), (.30, .25), (.30, 0)], 'steel', 8, 'z').moved(np.diag([1, 1, s]), (0, 2.2, s * 4.78))]
    return out + [lathe([(-4.9, .45), (4.9, .45)], 'beech', 12, 'z', (8.3, 4.92, 0)), col(lathe([(-2.6, .46), (-2.4, .66), (2.4, .66), (2.6, .46)], 'plas', 12, 'z', (8.3, 4.92, 0)), RD), lit(lathe([(-4.6, .26), (4.6, .26)], 'beech', 8, 'z', (4.4, 3.64, 0)), .6)]


def mouldp():      # the pyramid mould: stepped, hollow, opening at y = 0 with a rim, corners on the axes; apex at 12.4
    N = 7; o = [(0, 12.4), (.55, 12.4), (.55, 11.7)]
    for i in range(N): r0 = 11.5 - i * 1.5; o += [(.55 + i * 1.62, r0 + .35), (.55 + (i + 1) * 1.62 - .25, r0 - .25), (.55 + (i + 1) * 1.62, r0 - .75)]
    o += [(12.4, 1.0), (12.4, 0)]; q = lathe([(0, 11.2), (11.6, .4), (11.6, 0)], 'plas', 4, 'y', angle=20); q = Part(q.V, q.F[:, ::-1], -q.N[:, ::-1], 'plas') if (q.N[..., 1].mean() > 0) else q
    ps = [col(lathe(o, 'plas', 4, 'y', angle=20), OR), col(q, np.array(OR) * .75)]; return ps if abs(ps[0].V[:, 0]).max() > 12.2 else [p.moved(rot('y', PI / 4)) for p in ps]


def mould(kind):      # little sand mould lying flat, about 1.7 high
    H = 1.75
    if kind[0] == 's' and kind[1] == 't':
        P = [((2.75 if k % 2 == 0 else 1.32) * cos(a), (2.75 if k % 2 == 0 else 1.32) * sin(a)) for k in range(10) for a in [k * PI / 5 - PI / 2]]; f = Field((-3.2, 3.2), (-.1, 2.1), (-3.2, 3.2), .075); q = f.plan(P, .28); top = 1.0 + .75 * np.clip(-q / 1.0, 0, 1) ** .8
    elif kind[0] == 's':
        P = [(0, 2.45), (-.75, 1.9)] + [(2.65 * cos(a) * 1.03, 2.65 * sin(a) + .2) for a in np.linspace(-PI * .85, -PI * .15, 13)][::1] + [(.75, 1.9)]; f = Field((-3.2, 3.2), (-.1, 2.2), (-3.0, 3.0), .075); q = f.plan(P[::-1], .22); an = np.arctan2(f.X, 2.3 - f.Z); q = q - .10 * np.cos(an * 13) * (f.Z < 1); top = .85 + .75 * np.clip(-q / 1.1, 0, 1) ** .7 + .13 * np.cos(an * 13) * (f.Z < 1.7)
    else:
        P = [(2.9, 0), (1.9, 1.05), (.5, 1.35), (-.9, .75), (-1.6, .35), (-2.9, 1.65), (-2.45, 0), (-2.9, -1.65), (-1.6, -.35), (-.9, -.75), (.5, -1.35), (1.9, -1.05)]; f = Field((-3.4, 3.4), (-.1, 2.1), (-2.2, 2.2), .07); q = f.plan(P, .20); top = .95 + .75 * np.clip(-q / .8, 0, 1) ** .7; tail = f.X < -1.5; top = np.where(tail, 1.05 + .12 * np.cos(f.Z * 7), top + .07 * np.cos(f.X * 5.5) * np.cos(f.Z * 5.5) * (f.X < 1.4)); top = top - .35 * np.clip(1 - np.hypot(f.X - 1.95, np.abs(f.Z) - .40) / .25, 0, 1); top = top - .22 * (np.abs(f.X - 1.35 + .25 * f.Z ** 2) < .09)
    d = smax(q, f.Y - top, .22); d = smin(d, smax(q - .30, f.Y - .34, .12), .06); d = np.maximum(d, -f.Y); return [col(solid(f, d, 'plas', 620, sym=False, hard=55, longest=1.4), {'star': BU, 'starp': PK, 'shell': (.93, .36, .58), 'shellt': (.18, .70, .64), 'fish': YE}[kind])]


def pail():      # little yellow bucket full of sand, 5.6 high with the heap, red handle
    b = lathe([(0, 0), (0, 1.9), (.12, 2.05), (.5, 2.1), (.55, 2.02), (1.6, 2.2), (1.7, 2.32), (1.95, 2.36), (2.05, 2.26), (3.9, 2.58), (4.0, 2.90), (4.25, 3.0), (4.6, 3.0), (4.68, 2.85), (4.55, 2.68), (3.9, 2.5), (3.7, 0)], 'plas', 30, 'y', angle=32); s = lathe([(3.95, 2.56), (4.35, 2.1), (4.9, 1.2), (5.15, .5), (5.2, 0)], 'sand', 18, 'y', angle=70)
    return [col(b, YE), s.tint(lambda x, y, z: np.tile(DRY, (len(x), 1)) * (.94 + .1 * wob(x * 2, y * 2, z * 2))[:, None]), col(tube([(2.9 * cos(a), 4.55 + 2.0 * sin(a) * .30, 3.15 * sin(a)) for a in np.linspace(0, PI, 11)], .17, 'plas', 6), RD)] + [col(lathe([(-.2, .34), (.2, .34), (.24, 0)], 'plas', 8, 'x').moved(np.diag([e, 1, 1]), (e * 2.95, 4.45, 0)), RD) for e in (-1, 1)] + [q.moved(np.eye(3) * .55, (.5, 4.85, .5)) for q in cockle()][:0] + [col(q, (.97, .90, .84)).moved(np.eye(3) * .62, (-.5, 4.92, .5)) for q in [mk('plas', cockle()[0])]]
def mk(m, p): p.mat = m; return p


def reel():      # cotton reel, 2.9 high, thread radius 2.1
    w = lathe([(.1, 0), (.1, 2.55), (.2, 2.7), (.42, 2.7), (.55, 2.55), (.85, 1.9), (2.15, 1.9), (2.45, 2.55), (2.58, 2.7), (2.8, 2.7), (2.9, 2.55), (2.92, .55), (2.6, .45), (2.6, 0)], 'any', 28, 'y', angle=32).tint(lambda x, y, z: np.array((.82, .62, .38)) * (.90 + .14 * wob(x * 1.2, y * .4, z * 1.2, 1.3))[:, None])
    P = [(.80, 1.8)] + [q for i in range(8) for q in ((.86 + i * .165, 2.05), (.94 + i * .165, 2.16))] + [(2.2, 1.8)]; return [w, lathe(P, 'thread', 24, 'y', angle=60).tint(lambda x, y, z: np.tile((.92, .87, .76), (len(x), 1)) * np.where(np.hypot(x, z) > 2.1, 1, .78)[:, None])]
def crank(): s = extr([(-.5, -.5), (4.4, -.5), (4.9, 0), (4.4, .5), (-.5, .5), (-1, 0)], 2.98, 3.22, 'stick').moved(rot('x', -PI / 2), (0, 0, 0)); return [s, lathe([(2.9, .35), (3.4, .35), (3.5, .22), (3.5, 0)], 'steel', 8, 'y'), col(lathe([(3.2, .42), (3.4, .52), (5.0, .56), (5.3, .42), (5.35, 0)], 'plas', 12, 'y', (4.0, 0, 0)), RD)]


def boat():      # folded paper boat with a sail, 5.6 long, floats at y = 0
    W = (.97, .96, .92); V = [(-2.9, 1.35, 0), (2.9, 1.35, 0), (-1.7, -.45, 0), (1.7, -.45, 0), (0, 1.05, 1.05), (0, -.45, .55), (0, 1.05, -1.05), (0, -.45, -.55), (0, 2.35, 0), (-1.5, .45, .0), (1.5, .45, 0)]
    F = [(0, 2, 5), (0, 5, 4), (1, 4, 5), (1, 5, 3), (0, 6, 7), (0, 7, 2), (1, 7, 6), (1, 3, 7), (2, 7, 5), (3, 5, 7)]; h = smooth_part(np.array(V, float), F, 'paper', 10); inner = smooth_part(np.array(V, float) * [.94, 1, .9] + [0, .02, 0], [t[::-1] for t in F[:8]], 'paper', 10); hat = [lit(extr([(-1.35, .3), (1.35, .3), (0, 2.45)], -.05, .05, 'paper'), .6)]
    for p in (h, inner): p.lit = .55
    fn = np.cross(h.V[h.F[0, 1]] - h.V[h.F[0, 0]], h.V[h.F[0, 2]] - h.V[h.F[0, 0]])
    if fn[2] < 0: h, inner = smooth_part(np.array(V, float), [t[::-1] for t in F], 'paper', 10), smooth_part(np.array(V, float) * [.94, 1, .9] + [0, .02, 0], F[:8], 'paper', 10); h.lit = inner.lit = .55
    s = sheet([[(-.05 - 3.1 * u * (1 - v), 1.2 + 4.4 * v, .42 * sin(PI * u) * (1 - v)) for u in np.linspace(0, 1, 5)] for v in np.linspace(0, .97, 5)], 'paper', up=(0, 0, 1)); b = Part(s.V, s.F[:, ::-1], -s.N[:, ::-1], 'paper').moved(t=(0, 0, -.03)); s.lit = b.lit = .6
    st = lambda p: split(split(p, lambda x, y, z: y, 2.2), lambda x, y, z: y, 2.75); cc = lambda x, y, z: BU if 2.2 < y < 2.75 else W; return [facet(h, lambda x, y, z: W), col(inner, np.array(W) * .8), *[col(p, W) for p in hat], facet(st(s), cc), facet(st(b), cc), tube([(0, .5, 0), (0, 5.9, 0)], .08, 'stick', 5)]


def pennon():      # paper flag on a toothpick for a castle, 4 high
    s = sheet([[(u * 2.3, 3.9 - (1.35 * v + .3 * u * (1 - 2 * v) * -1 if False else v * 1.3 * (1 - u) + .65 * u), .16 * sin(u * 5)) for u in np.linspace(0, 1, 6)] for v in (0, 1)], 'any', up=(0, 0, 1)); b = Part(s.V, s.F[:, ::-1], -s.N[:, ::-1], 'any').moved(t=(0, 0, -.02)); s.lit = b.lit = .6; return [col(s, RD), col(b, RD), tube([(0, -.6, 0), (0, 4.0, 0)], .07, 'stick', 4)]


def geranium():      # clay pot, 15.6 high, with a geranium up to 25
    rg = np.random.default_rng(4); pot = lathe([(0, 0), (0, 6.9), (.4, 7.3), (12.6, 9.5), (12.9, 10.7), (13.3, 10.9), (15.2, 11.0), (15.6, 10.7), (15.5, 9.9), (14.4, 9.7), (14.3, 0)], 'clay', 36, 'y', angle=35).tint(lambda x, y, z: lay(np.tile((.78, .43, .27), (len(x), 1)), (.90, .74, .62), .35 * np.clip(wob(x * .3, y * .35, z * .3), 0, 1))); out = [pot, col(lathe([(14.45, 9.7), (14.9, 6), (15.1, 0)], 'any', 18, 'y', angle=60), (.22, .15, .10))]; V, F, K = [], [], []
    for i in range(46):
        a = i * 2.4; r = 8.6 * math.sqrt((i + .5) / 46); y = 21.0 - 4.6 * (r / 8.6) ** 2 + rg.uniform(-.7, .7); u = np.array((cos(a) * r * .11, 1, sin(a) * r * .11)) + rg.normal(size=3) * .16; M = align(u / np.linalg.norm(u)) @ rot('y', rg.uniform(0, 6)); o = len(V); s = rg.uniform(1.9, 2.6); c = np.array((.24, .47, .16)) * rg.uniform(.85, 1.2); V.append(np.array((cos(a) * r, y - .25, sin(a) * r))); K.append(c * 1.2)
        for j in range(11): t = .28 + j / 10 * (TAU - .56); q = s * (1.05 if j % 2 else .90); V.append(M @ np.array((q * cos(t), .28 * (j % 2), q * sin(t))) + (cos(a) * r, y, sin(a) * r)); K.append(c * (.72 if j % 2 else .92))
        F += [[o, o + j + 2, o + j + 1] for j in range(10)]
    p = upward(V, F, 'leafy', 40); p.C = np.clip(np.array(K)[p.F], 0, 1); p.lit = .5; out.append(p)
    for x, z, y in ((-2.2, 1.8, 25.2), (2.6, -1.6, 24.6), (4.6, 3.4, 23.2), (-4.8, -3.0, 23.4), (.4, 5.4, 23.8)):
        out.append(lit(col(tube([(x * .6, 16, z * .6), (x, y - 1.3, z)], .16, 'any', 4, caps=False), (.38, .56, .22))))
        for i in range(13): t = i * 2.4; h = 1 - i / 13 * 1.3; q = math.sqrt(max(0, 1 - h * h)); out.append(lit(col(ball((x + 1.35 * q * cos(t), y + 1.0 * h - .3, z + 1.35 * q * sin(t)), .58, 'any', 5, 3, (1, .7, 1)), np.array((.88, .14, .16)) * rg.uniform(.85, 1.12)), .5))
    return out


PROPS = {'pyramid1': lambda: pyramid(15, 22, 11, 3600, 1), 'pyramid2': lambda: pyramid(12, 17, 9, 2900, 2), 'pyramid3': lambda: pyramid(8.5, 12, 7, 2100, 3), 'sphinx': sphinx, 'turret1': lambda: turret(0), 'turret2': lambda: turret(1), 'cwall': cwall, 'pile': lambda: pile(1),
         **{f'camel{k}': (lambda k=k: camel(k)) for k in range(3)}, 'palm1': lambda: palm(1), 'palm2': lambda: palm(2), 'papyrus1': lambda: papyrus(1), 'papyrus2': lambda: papyrus(2), 'lilypad': lilypad, 'lotus': lotus, 'leaf1': lambda: leaf(0), 'leaf2': lambda: leaf(2),
         'scallop': lambda: scallop(0), 'cockle': cockle, 'whelk': whelk, 'pebble1': lambda: moselle.pebble(0), 'pebble2': lambda: moselle.pebble(1), 'can': wateringcan, 'spade': spade, 'roller': roller, 'mouldp': mouldp, **{f'm{k}': (lambda k=k: mould(k)) for k in ('star', 'starp', 'shell', 'shellt', 'fish')}, 'pail': pail,
         'reel': reel, 'crank': crank, 'boat': boat, 'pennon': pennon, 'geranium': geranium}
