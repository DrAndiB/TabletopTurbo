"""Boxemännchen Bakery: the giant raw-dough man inside the road, rolling pin, egg-wash bowl and brush, flour sack, scoop, bench scraper on a tea towel, baking trays, mixing bowl, stand mixer, scales, cutters, raisins, paper bags. 1 unit = 1 cm."""
from slippers import *
import slippers
from xmas import U, RNG
MAT.update(dough=((.93, .79, .53), .62, 0, .10, 12), flour=((.97, .95, .90), .95, 0, 0, 31), pinw=((.86, .68, .44), .50, 0, .20, 35), pinh=((.74, .52, .30), .42, 0, .45, 35), glazeb=((.13, .34, .62), .10, 0, 1, 0), glazew=((.95, .93, .87), .12, 0, 1, 0), eggy=((.96, .68, .12), .06, 0, 1, 0), hair=((.90, .80, .58), .8, 0, 0, 0),
           cloth43=((.90, .85, .74), .95, 0, 0, 43), blade=((.80, .82, .84), .22, 1, .2, 0), towelg=((.97, .95, .92), .95, 0, 0, 18), towelw=((.95, .93, .89), .95, 0, 0, 0), sheetm=((.23, .23, .25), .42, .75, .1, 0), parch=((.93, .86, .72), .72, 0, 0, 0), bowls=((.80, .82, .85), .17, 1, .1, 0), redg=((.78, .05, .10), .12, 0, 1, 0), pearlw=((.95, .94, .90), .16, 0, 1, 0),
           lcd=((.60, 1, .55), .32, 0, 0, 20), lcdb=((.05, .10, .06), .15, 0, 1, 0), raisin2=((.15, .065, .045), .36, 0, .5, 0), choco=((.24, .12, .065), .22, 0, .8, 0), kraft=((.82, .68, .46), .85, 0, 0, 0), hazelm=((.62, .37, .17), .32, 0, .5, 35), eggsh=((.88, .66, .47), .55, 0, .15, 0), blackh=((.09, .09, .10), .40, 0, .4, 0))
OUTLINE = [(-132.7, -26.9), (-127.2, -28.2), (-120.6, -29), (-113.4, -29.3), (-105.7, -29.7), (-97.6, -30.5), (-90.6, -31.2), (-83.1, -31.8), (-75.1, -32.7), (-66.3, -34.5), (-56.8, -39.2), (-49.4, -46.2), (-44.3, -54.8), (-42, -66.6), (-43.7, -75.7), (-44.9, -81.5), (-44.6, -83.3), (-41.7, -87.1), (-37.3, -90.9), (-32.1, -94.1), (-27, -96.3), (-21.1, -97.5), (-14.4, -98.1), (-7.3, -98.3), (0.1, -98.3), (7.5, -98.3), (14.5, -98.1), (21.2, -97.5), (27.1, -96.2), (32.2, -94.1), (37.4, -90.8), (41.8, -87), (44.6, -83.2), (44.9, -81.4), (43.7, -75.5), (42, -66.3), (44.4, -54.7), (49.5, -46.1), (56.9, -39), (66.5, -34.5), (75.2, -32.6), (83.2, -31.8), (90.8, -31.2), (97.8, -30.5), (105.8, -29.7), (113.6, -29.3), (120.8, -28.9), (127.3, -28.2), (132.8, -26.8), (139.2, -24.3), (145, -21.4), (149.5, -18.3), (150.9, -16.7), (151, -13.1), (149.8, -7.9), (147.6, -3.4), (145.9, -1.6), (142.1, -0.8), (135.8, -0.7), (128.8, -1.2), (121.3, -1.8), (113.3, -2.2), (104.4, -1.9), (96.7, -0.7), (89.1, 0.5), (81, 2.2), (72.4, 5.1), (63.2, 11.1), (57, 19.9), (53.9, 28.9), (52.5, 37.8), (52.6, 47.5), (55.4, 57), (58.8, 64.3), (61.5, 70.3), (62.8, 75.8), (63.8, 82.6), (64.1, 88.4), (63.4, 91.5), (60.7, 94.4), (56.5, 97.2), (52.9, 98.4), (48.8, 97.8), (44.1, 95.8), (41.4, 93.7), (40.6, 90.8), (39.7, 83.8), (37.8, 74.5), (34, 66.2), (29.6, 59), (23.9, 51.8), (14.9, 45.4), (4.8, 42.6), (-5, 42.6), (-15.2, 45.5), (-24, 51.9), (-29.7, 59.1), (-34.1, 66.4), (-37.9, 74.8), (-39.7, 84), (-40.6, 90.9), (-41.4, 93.7), (-44.2, 95.8), (-48.9, 97.8), (-52.9, 98.4), (-56.6, 97.2), (-60.8, 94.4), (-63.4, 91.5), (-64.1, 88.3), (-63.8, 82.5), (-62.8, 75.6), (-61.4, 70.2), (-58.7, 64.1), (-55.3, 56.8), (-52.5, 47.2), (-52.5, 37.6), (-54, 28.7), (-57.1, 19.7), (-63.4, 10.9), (-72.6, 5), (-81.2, 2.1), (-89.3, 0.5), (-96.9, -0.7), (-104.7, -1.9), (-113.5, -2.2), (-121.5, -1.8), (-128.9, -1.1), (-136, -0.7), (-142.2, -0.8), (-146, -1.6), (-147.6, -3.5), (-149.8, -8), (-151, -13.2), (-150.9, -16.7), (-149.4, -18.4), (-144.9, -21.5), (-139.1, -24.4)]      # the sticky area of js/worlds/bakery.js: 2.2 inside the road all the way round
def H(x, z): return .80 + .07 * wob(x * .11, 0 * x, z * .11, 1.) + .05 * wob(x * .3, 0 * x, z * .3 + 4, 1.)      # top of the dough
def grid(p, d):      # cuts a flat part into squares, so that it can follow a curved surface
    for a in (0, 2):
        lo, hi = p.V[:, a].min(), p.V[:, a].max()
        for at in np.arange(math.ceil(lo / d) * d, hi, d): p = split(p, (lambda x, y, z: x) if a == 0 else (lambda x, y, z: z), at)
    return p
def drape(p, top_, lift=.05, d=1.5): p = grid(p, d); V = p.V.copy(); V[:, 1] = top_(V[:, 0], V[:, 2]) + lift + (V[:, 1] - V[:, 1].min()); q = Part(V, p.F, p.N, p.mat); q.C, q.lit = p.C, max(p.lit, .9); return q
def topfn(f, d):      # height of a solid's surface as a function of x, z
    d = np.broadcast_to(d, f.shape); n = d.shape[1]; k = n - 1 - np.argmax((d < 0)[:, ::-1, :], 1); a = np.take_along_axis(d, k[:, None], 1)[:, 0]; b = np.take_along_axis(d, np.minimum(k + 1, n - 1)[:, None], 1)[:, 0]; T = f.ax[1][0] + f.h * (k + a / (a - b + 1e-9))
    def at(x, z): u = np.clip((np.asarray(x) - f.ax[0][0]) / f.h, 0, T.shape[0] - 1.01); v = np.clip((np.asarray(z) - f.ax[2][0]) / f.h, 0, T.shape[1] - 1.01); i, j = u.astype(int), v.astype(int); u, v = u - i, v - j; return (T[i, j] * (1 - v) + T[i, j + 1] * v) * (1 - u) + (T[i + 1, j] * (1 - v) + T[i + 1, j + 1] * v) * u
    return at
def blot(cx, cz, a, b, r=0., n=14): return [(cx + a * cos(t) * cos(r) - b * sin(t) * sin(r), cz + a * cos(t) * sin(r) + b * sin(t) * cos(r)) for t in np.linspace(0, TAU, n + 1)[:-1]]


def dough():      # the giant: a soft slab of raw dough with a plump rim, a cut smile, a nose, flour and a floury handprint
    from mathutils.geometry import delaunay_2d_cdt
    O = fillet(OUTLINE, 6, 5); sd = lambda x, z: poly_sd(O, np.asarray(x, float), np.asarray(z, float))
    def h(x, z): s = np.maximum(-sd(x, z), 0); return (H(x, z) + .30 * np.exp(-((s - 2.6) / 2.2) ** 2)) * np.sqrt(np.maximum(1 - (1 - np.minimum(s / 1.5, 1)) ** 2, 0)) + 1.15 * np.sqrt(np.maximum(1 - ((x / 3.0) ** 2 + ((z + 81) / 2.6) ** 2), 0)) - .02
    # points: the rim in five rows, then an even triangle grid inside
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.r_[O, O[:1]], axis=0), axis=1))]; t = np.linspace(0, L[-1], int(L[-1] / 2.6) + 1)[:-1]; C = np.r_[O, O[:1]]; E = np.stack([np.interp(t, L, C[:, 0]), np.interp(t, L, C[:, 1])], 1); T = np.roll(E, -1, 0) - np.roll(E, 1, 0); N = np.stack([-T[:, 1], T[:, 0]], 1) / np.linalg.norm(T, axis=1)[:, None]
    if np.mean(sd(*(E + N).T)) > 0: N = -N
    pts = [E]
    for d in (.35, .95, 1.9, 3.2): q = E + N * d; pts.append(q[np.abs(sd(*q.T) + d) < .12 * d])
    g = np.array([(x + (2.3 if j % 2 else 0), z) for j, z in enumerate(np.arange(-108, 110, 4.0)) for x in np.arange(-160, 160, 4.6)]); g = g[sd(*g.T) < -5.0]; ring = np.array([(r * cos(k * TAU / 14), -81 + r * sin(k * TAU / 14)) for r in (1.2, 2.2, 2.75, 3.1) for k in range(14)] + [(0, -81)]); g = g[np.hypot(g[:, 0], g[:, 1] + 81) > 4.6]; A = np.concatenate(pts + [g, ring]); n = len(E)
    V2, _, F, *_ = delaunay_2d_cdt([tuple(p) for p in A], [(k, (k + 1) % n) for k in range(n)], [], 1, 1e-4); V2 = np.array([tuple(v) for v in V2]); F = np.array(F); x, z = V2.T; V = np.stack([x, h(x, z), z], 1); e = .12; G = np.stack([-(h(x + e, z) - h(x - e, z)) / (2 * e), np.ones(len(x)), -(h(x, z + e) - h(x, z - e)) / (2 * e)], 1); out_ = sd(x, z) > -.05
    g2 = np.stack([sd(x + e, z) - sd(x - e, z), 0 * x, sd(x, z + e) - sd(x, z - e)], 1); g2 /= np.linalg.norm(g2, axis=1)[:, None] + 1e-9; G[out_] = g2[out_] + [0, .25, 0]; G /= np.linalg.norm(G, axis=1)[:, None]; f = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); F = np.where((f[:, 1] < 0)[:, None], F[:, ::-1], F)
    def tint(x, y, z): k = wob(x * .055 + 3, 0 * x, z * .055, 1.) + .5 * wob(x * .14, 0 * x, z * .14, 1.); q = lay(np.tile(MAT['dough'][0], (len(x), 1)), (.86, .67, .38), .42 * step(.1, -1.0, k)); return lay(q, (.99, .95, .85), .70 * step(.25, 1.0, k))
    p = Part(V, F, G[F], 'dough').tint(tint); p.lit = .75; out = [p]; top_ = h
    a = np.linspace(PI * .16, PI * .84, 25); rows = []; tr = []
    for w, lf, c in ((-1.5, .02, (.90, .74, .47)), (-.75, .24, (.95, .82, .58)), (-.32, .06, (.62, .40, .18)), (.32, .06, (.55, .34, .15)), (.75, .24, (.95, .82, .58)), (1.5, .02, (.90, .74, .47))):
        k = np.sin((a - a[0]) / (a[-1] - a[0]) * PI).clip(0) ** .45; x = np.cos(a) * (20 + w * k); z = -88 + np.sin(a) * (14 + w * k); rows.append(np.stack([x, top_(x, z) + lf * k + .01, z], 1)); tr.append([c] * 25)
    out.append(lit(sheet(rows, 'dough', tr), .8))
    for pts in [blot(-76, -13, 3.5, 3.7, 0, 18), blot(-80.6, -14.2, 2.4, .95, .75)] + [blot(-76 + dx, -13 + dz, l, .82, q) for dx, dz, l, q in ((-3.0, -6.2, 2.5, -1.95), (-1.0, -7.2, 2.9, -1.67), (1.1, -7.1, 2.8, -1.45), (3.1, -5.9, 2.2, -1.15))]: out.append(drape(lit(col(tri(pts, 0), (.965, .895, .73)), 1), top_, .03, 2))
    return out


def edgesugar(i):      # lump of pearl sugar, about 1.1 across, middle at the origin
    n = [(8, 4), (7, 3), (6, 4)][i]; p = ball((0, 0, 0), .56, 'nib', *n); V = np.sign(p.V) * np.abs(p.V) ** .8 * [1.05, .82, .9]; V = V * (1 + .16 * wob(V[:, 0] * 3 + i * 5, V[:, 1] * 3, V[:, 2] * 3, 2.))[:, None]; return [lit(smooth_part(V, p.F, 'nib', 25), .6)]


def pin():      # barrel of the rolling pin along X, 36 long, radius 3.1, floury; turns about X
    w = lathe([(-18, 0), (-18, 2.55), (-17.75, 2.92), (-17.3, 3.1)] + [(x, 3.1) for x in np.linspace(-15, 15, 13)] + [(17.3, 3.1), (17.75, 2.92), (18, 2.55), (18, 0)], 'pinw', 30, 'x')
    return [w.tint(lambda x, y, z: lay(np.tile(MAT['pinw'][0], (len(x), 1)), (.97, .94, .88), .85 * step(-.05, .75, wob(x * .28, y * .55, z * .55, 1.) + .4 * wob(x * .9, y * 1.2, z, 1.) + .25 * (np.abs(x) < 12))))]
def pinhandle(): return [lathe([(-.3, 0), (-.3, 1.5), (0, 1.62), (.35, 1.5), (.36, .72), (2.3, .72)], 'steel', 16, 'x'), lathe([(2.2, 0), (2.2, .95), (2.5, 1.18), (4.2, 1.22), (6.6, 1.42), (9.2, 1.52), (10.9, 1.30), (11.7, .72), (11.85, 0)], 'pinh', 18, 'x')]      # sticks out along +X from the end of the barrel


def eggbowl():      # blue bowl, 8.6 in radius, 4.8 high, cream inside, with egg wash left in it
    band = lambda x, y, z: np.where((y > 3.9)[:, None], (.93, .90, .82), MAT['glazeb'][0]); out = [lathe([(0, 0), (0, 4.0), (.25, 4.3), (.55, 4.1), (.6, 5.6), (1.6, 7.2), (3.2, 8.2), (3.9, 8.45), (3.92, 8.45), (4.5, 8.62), (4.78, 8.55), (4.84, 8.35)], 'glazeb', 40, 'y', angle=30).tint(band), lathe([(4.84, 8.35), (4.6, 8.18), (3.4, 7.75), (2.0, 6.7), (1.2, 5.2), (1.0, 3.5), (1.0, 0)], 'glazew', 40, 'y')]; out[1].lit = .85
    def film(r, a): return float(np.interp(r, [0, 3.5, 5.2, 6.7, 7.75, 8.18, 8.4], [1.0, 1.0, 1.2, 2.0, 3.4, 4.6, 4.85])) + a
    P = []
    for t in np.linspace(PI * .60, PI * 1.40, 25): u = (t - PI) / (PI * .40); r0 = 2.4 + 5.0 * abs(u) ** 1.5 + .35 * sin(u * 8 + 1); P.append([(r * cos(t), film(r, .015 + .24 * min(1, 4 * k, 5 * (1 - abs(u)))), r * sin(t)) for k in np.linspace(0, 1, 11) for r in [r0 + (8.12 - r0) * k]])      # a tongue of egg running down to the lip
    out.append(lit(sheet(P, 'eggy'), .85)); return out
def brush():      # pastry brush along X, bristles at +X, 21 long, lying on y = 0
    f = Field((-9, 7), (-.1, 1.7), (-2.2, 2.2), .11); w = np.interp(f.X, [-9, -7.5, -5, 0, 4, 6.5], [.55, .85, .72, .62, 1.0, 1.75]); d = smax(np.abs(f.Z) - w, np.maximum(np.abs(f.Y - .8) - .52, np.abs(f.X + 1) - 7.6), .55); d = smax(d, -(np.hypot(f.X + 7.2, f.Z) - .32), .1); out = [solid(f, d, 'pinh', 420, longest=4)]
    out += [rbox((7.4, .8, 0), (2.6, 1.25, 3.7), .22, 'steel')] + [tube([(6.7 + k * 1.4, .8 + .64 * sin(t), 1.88 * cos(t) * 1.0) for t in np.linspace(0, TAU, 17)[:-1]], .08, 'steel', 4, True) for k in (0, 1)]
    for k in range(120): z = U(-1.65, 1.65); y = U(.35, 1.2); L = U(3.6, 4.6); c = np.array(MAT['hair'][0]) * U(.8, 1.1); q = tube([(8.6, y, z), (8.6 + L * .6, y - .05, z * 1.10), (8.6 + L, max(.12, y - .32), z * 1.2 + U(-.1, .1))], [.12, .12, .05], 'hair', 3, caps=False).tint(lambda x, y_, z_, c=c: lay(np.tile(np.clip(c, 0, 1), (len(x), 1)), (.96, .70, .16), .85 * step(10.6, 11.8, x))); q.lit = .5; out.append(q)
    return out
def eggshell(i):      # broken half of an egg shell, 5.4 across
    f = lambda t: 2.7 + (.32 * sin(t * 7 + i) + .20 * sin(t * 11 + i * 2)); P = [[(2.35 * sin(k) * cos(t), 2.7 - 2.7 * cos(k) * (1.0 if i else 1.12), 2.35 * sin(k) * sin(t)) for t in np.linspace(0, TAU, 23)] for k in np.linspace(.01, PI / 2, 7)]; P.append([(2.35 * cos(t), 2.7 + .28 * sin(t * 7 + i) + .30 * sin(t * 11 + 2 * i), 2.35 * sin(t)) for t in np.linspace(0, TAU, 23)]); P = np.array(P)
    a = grid_part(P, 'eggsh', 60); n = (np.cross(a.V[a.F[:, 1]] - a.V[a.F[:, 0]], a.V[a.F[:, 2]] - a.V[a.F[:, 0]]) * (a.V[a.F].mean(1) - [0, 2.7, 0])).sum(); a = grid_part(P, 'eggsh', 60, n < 0); b = col(grid_part((P - [0, 2.7, 0]) * [.95, .96, .95] + [0, 2.7, 0], 'glazew', 60, not n < 0), (.97, .94, .88)); return [p.moved(rot('x', .5 + .3 * i), (0, .15, 0)) for p in (lit(a, .5), lit(b, .5))]


def floursack():      # 25 kg of flour lying along X, 48 long, 18 high; the corner at -X is torn and flour runs out
    f = Field((-26, 26), (-.2, 19.2), (-15, 15), .42); x = np.clip(np.abs(f.X) / 24.2, 0, 1); w = 13.4 * (1 - x ** 7) ** .5 * (1 - .10 * x ** 2) + .4; t = 9.6 * (1 - x ** 3.4) ** .55 + .5; yc = 8.3 - 2.2 * x ** 3
    d = ((np.abs(f.Z) / w) ** 2.9 + (np.abs(f.Y - yc) / t) ** 2.3 + 1e-9) ** (1 / 2.5) - 1; d = d * np.minimum(w, t) * .72; fold = .55 * np.exp(-((np.abs(f.X) - 20) / 4.5) ** 2) * np.sin(f.Z * 1.15 + 1.3 * np.sin(f.Y * .5)) + .30 * wob(f.X * .3, f.Y * .4, f.Z * .3, 1.) + .30 * np.exp(-((np.abs(f.X) - 11) / 5) ** 2) * np.sin(f.X * .9 + f.Z * .35); d = smax(d - fold * .8, .02 - f.Y, 1.6)
    whole = d; mouth = f.ball((-22.5, 8.0, 3.5), 6.6, (1, .9, 1.15)) + .5 * wob(f.X, f.Y, f.Z, 1.1); d = smax(d, -mouth, .3); p = solid(f, d, 'cloth43', 3400, sym=False, longest=5, hard=65); inside = lambda x, y, z: (((x + 22.5) ** 2 + ((y - 8.0) / .9) ** 2 + ((z - 3.5) / 1.15) ** 2) ** .5 < 7.4) & (x > -25)
    base = np.array(MAT['cloth43'][0]); p.tint(lambda x, y, z: base[None] * (.80 + .24 * step(0, 8, y))[:, None]); C = p.C; m = np.array([inside(*q.T).all() for q in p.V[p.F]]); body = Part(p.V, p.F[~m], p.N[~m], 'cloth43'); body.C = C[~m]; inn = Part(p.V, p.F[m], p.N[m], 'flour'); inn.lit = .55; body.lit = .15; out = [body, inn]; T = topfn(f, whole)
    # stitched hem at the other end, a tuft of string
    e = [[(23.4 + 3.4 * k, 6.0 + .5 * sin(z * .8) * (.4 + k) + dy, z * (1 - .05 * k)) for z in np.linspace(-9.6, 9.6, 17)] for k in (0, .5, 1)
         for dy in (0,)]; out += [lit(sheet([[(a, b + s * .16, c) for a, b, c in r] for r in e], 'cloth43', up=(0, s, 0)), .5) for s in (-1, 1)] + [lit(tube([(25.2 + .25 * (k % 2), 6.35 + .5 * sin(z * .8) * .9, z) for k, z in enumerate(np.linspace(-9.4, 9.4, 33))], .15, 'cope', 4), .8), lit(tube([(25.3, 6.3, 9.2), (25.9, 5.2, 10.6), (25.5, 3.0, 11.3)], .15, 'cope', 4), .8)]
    # print: name, type, an ear of wheat and a red frame line; read from the south
    R = rot('x', -PI / 2); red = (.62, .10, .10); pr = lambda q, x, z: drape(q.moved(R, (x, 0, z), mat='cloth43'), T, .07, 1.6); out += [pr(text('MIEL', 10.2, 'cloth43', red, 20), 3.0, -2.4), pr(text('TYPE 550', 2.9, 'cloth43', red), 3.0, 3.4), pr(text('25 KG', 3.4, 'cloth43', (.16, .24, .42)), 3.0, 6.9)]
    ear = [blot(-11.5 + s * .85, -4.6 + k * 1.5, .62, 1.05, s * .5, 9) for k in range(5) for s in (-1, 1)] + [blot(-11.5, -6.4, .6, 1.1, 0, 9), [(-11.65, 2.2), (-11.35, 2.2), (-11.3, 8.2), (-11.7, 8.2)]]; out += [drape(col(tri(q, 0), (.80, .52, .14)), T, .07, 2.4) for q in ear]; [setattr(q, 'mat', 'cloth43') for q in out[-len(ear):]]
    # the flour on the bench
    g = Field((-39, -15), (-.1, 6.8), (-10, 16), .4); hp = g.ball((-26.5, 0, 4.5), 9.0, (1.05, .52, 1.0)); hp = smin(hp, smin(g.ball((-32, 0, 7), 5.4, (1, .34, 1)), g.ball((-20.5, 4.0, 3.6), 4.2, (1.3, .9, 1.1)), 2), 2.4) + .28 * wob(g.X * .6, g.Y, g.Z * .6, 1.); hp = smax(hp, .02 - g.Y, .2); out.append(lit(solid(g, hp, 'flour', 520, sym=False, longest=3, hard=70).tint(lambda x, y, z: mix((.90, .87, .80), (1, .985, .95), step(0, 2.6, y))), .6)); return out
def heapf(i): return [q.moved(mat='flour').tint(lambda x, y, z: mix((.92, .89, .82), (1, .985, .95), step(0, .55, y))) for q in xmas.heap(i)]


def scoop():      # flour scoop of sheet steel along X, open towards +X, wooden handle, flour in it; lies on y = 0
    n = 15; a = np.linspace(-PI * .62, PI * .62, n); L = lambda t: 5.6 - 3.4 * (abs(t) / (PI * .62)) ** 1.7; P = [[(-3.2 + (L(t) + 3.2) * k, 3.0 - 3.0 * cos(t), 3.0 * sin(t)) for t in a] for k in (0, .5, 1)]; b = [[(x, 3.0 - (3.0 - y) * .95, z * .95) for x, y, z in r] for r in P]
    s1 = grid_part(P, 'blade', 60); o = (np.cross(s1.V[s1.F[:, 1]] - s1.V[s1.F[:, 0]], s1.V[s1.F[:, 2]] - s1.V[s1.F[:, 0]]) * (s1.V[s1.F].mean(1) - [0, 3, 0])).sum() < 0; out = [lit(grid_part(P, 'blade', 60, o), .5), lit(grid_part(b, 'blade', 60, not o), .5), tube([(L(t), 3.0 - 2.92 * cos(t), 2.92 * sin(t)) for t in a], .11, 'blade', 5), disc(3.02, .3, 'blade', 24, 'x', (-3.2, 3.0, 0)), lathe([(-4.4, 0), (-4.4, .75), (-3.3, .95), (-3.2, 0)], 'blade', 12, 'x', (0, 3.6, 0))]
    out.append(lathe([(-11.2, 0), (-11.1, .75), (-10.4, 1.05), (-8, .92), (-5.6, .78), (-4.4, .82), (-4.4, 0)], 'pinh', 14, 'x', (0, 3.6, 0))); f = Field((-3.2, 5.0), (.1, 3.6), (-2.9, 2.9), .16); d = smax(np.hypot(f.Y - 3.0, f.Z) - 2.84, f.Y - 2.5 + .10 * (f.X + 1) + .25 * wob(f.X, f.Y, f.Z, 1.2), .4); d = smax(d, np.abs(f.X - .6) - 3.7 + .8 * (f.Z / 2.8) ** 2, .5); out.append(lit(solid(f, d, 'flour', 220, longest=2), .7)); return out


def scraper():      # the jump: bench scraper on a folded tea towel; rises from 0 at x = -4 to 2.1 at x = 4, 16.5 wide, handle under the high edge
    L, h, W = 8., 2.1, 16.5; a = math.atan2(h, L); ls = math.hypot(L, h); M = rot('z', a); out = [rbox((0, 0, 0), (ls + .9, .16, W), .05, 'blade').moved(M, (.12, h / 2 - .02, 0))]
    out += [tube([(4.75, 1.18, -W / 2 - .15), (4.75, 1.18, W / 2 + .15)], .92, 'pinh', 14), lathe([(-W / 2 - .3, .5), (-W / 2 - .3, .94), (-W / 2 + .5, .98)], 'blade', 14, 'z', (4.75, 1.18, 0)), lathe([(W / 2 - .5, .98), (W / 2 + .3, .94), (W / 2 + .3, .5)], 'blade', 14, 'z', (4.75, 1.18, 0))]
    out += [ball((4.75, 2.08, z), .17, 'steel', 7, 4, (1, .5, 1)) for z in (-6, 0, 6)] + [lit(col(bx((0, 0, 0), (.95 if k % 5 == 0 else .5, .02, .09), 'blackh', skip=('-y',)).moved(M, (-3.55 + (.95 if k % 5 == 0 else .5) / 2, h / 2 + (-3.55 + (.95 if k % 5 == 0 else .5) / 2) * h / L + .10, -W / 2 + 1 + k * .5)), (.10, .10, .12)), 1) for k in range(30)]
    # towel: three folds, thicker towards the high side
    D = 21.; e = lambda x, z: .10 * sin(z * .55 + x) + .06 * sin(z * 1.7 + 2 * x)
    for k in range(3):
        x0, x1, t0, t1 = -3.4 + k * .5, 9.4 - k * .55, .10 + .02 * k, .52; f = Field((x0 - .6, x1 + .6), (-.1, 2.4), (-D / 2 - .6, D / 2 + .6), .11); mid = np.clip((f.X + 4) / 8, 0, 1) * h * (k + .5) / 3 * .86; th = np.clip((f.X + 4) / 8, .16, 1) * h / 3 * .80; low = np.clip((4.15 - f.X) / .7, 0, 1); mid = mid * low + (1 - low) * (.05 + .095 * k); th = th * low + (1 - low) * .09; q = np.maximum(np.abs(f.Y - mid) - th / 2, np.maximum(np.abs(f.X - (x0 + x1) / 2) - (x1 - x0) / 2 - .10 * np.sin(f.Z * .9 + k), np.abs(f.Z) - D / 2 + .25 * k + .08 * np.sin(f.X * 1.4 + k))); q = smax(q, .01 - f.Y, .02)
        out.append(lit(solid(f, q, 'towelg', 420, sym=False, longest=3.5, hard=60), .45))
    return out


def tray():      # black steel baking tray 46 x 32, rolled rim, baking paper on it
    f = Field((-23.6, 23.6), (-.05, 1.8), (-16.6, 16.6), .2); d = f.box((0, .75, 0), (23.2, .75, 16.2), .7); d = smax(d, -f.box((0, 1.2, 0), (22.5, .9, 15.5), .8), .15); out = [lit(solid(f, d, 'sheetm', 700, longest=9, hard=40), .5)] + [tube([(sx * 22.3, 1.42, sz * 16.1) if k == 0 else (sx * 23.1, 1.42, sz * 15.3) for sx, sz, o in ((1, 1, 0), (1, -1, 1), (-1, -1, 0), (-1, 1, 1)) for k in ((0, 1) if o == 0 else (1, 0))], .24, 'sheetm', 6, True)]
    X_, Z_ = np.linspace(-21.6, 21.6, 25), np.linspace(-14.6, 14.6, 17); P = [[(x + .15 * sin(z * 1.1), .42 + .07 * sin(x * .8 + z * .5) * sin(z * .7) + .95 * max(0, abs(x) - 19.6) ** 1.5 * .18 + .9 * max(0, abs(z) - 13.2) ** 1.4 * .20 * (1 + .5 * sin(x * .7)), z + .12 * sin(x * .9)) for z in Z_] for x in X_]
    out.append(lit(sheet(P, 'parch', [[np.array(MAT['parch'][0]) * (1.04 - .16 * step(.5, .9, max(abs(x) / 22, abs(z) / 15))) * (1 - .10 * max(0, sin(x * .42 + 1) * sin(z * .39 + 2))) for z in Z_] for x in X_]), .7)); return out


def mixbowl():      # steel bowl, 19.6 in radius, 15 high, with a big lump of dough and a wooden spoon
    out = [lathe([(0, 0), (0, 10.5), (.3, 11.2), (2, 13.4), (5, 16), (9, 18.0), (12, 18.9), (14.4, 19.2), (14.6, 19.6), (15.0, 19.75), (15.35, 19.45), (15.2, 19.0)], 'bowls', 56, 'y', angle=30), lit(lathe([(15.2, 19.0), (14.5, 18.8), (12, 18.5), (9, 17.6), (5, 15.5), (2, 12.9), (.8, 10.8), (.6, 0)], 'bowls', 56, 'y'), .35)]
    f = Field((-18, 18), (1, 14.2), (-18, 18), .45); a = np.arctan2(f.Z, f.X); r = np.hypot(f.X, f.Z); d = f.ball((0, 4.6, 0), 15.6, (1, .56, 1)) + .5 * wob(f.X * .25, f.Y * .4, f.Z * .25, 1.) ; fold = np.abs(((a + r * .16) % 2.09) - 1.045) * np.maximum(r, 2); d = d + .75 * np.exp(-(fold / 1.1) ** 2) * np.clip((13 - r) / 5, 0, 1) * np.clip(r / 3, 0, 1); d = smax(smax(d, r - np.interp(f.Y, [1, 2, 5, 9, 12], [11.2, 12.4, 15.1, 17.2, 18.1]), .5), 1.6 - f.Y, .3); T = topfn(f, d)
    out.append(lit(solid(f, d, 'dough', 1300, sym=False, longest=4, hard=65).tint(lambda x, y, z: lay(mix((.84, .66, .38), (.95, .82, .57), step(5, 11.5, y)), (.99, .96, .88), .8 * step(.2, .8, wob(x * .35, y * .2, z * .35, 1.)) * step(8, 11, y))), .4))
    g = Field((-6, 6), (-1.2, 1.2), (-3, 3), .14); hd = smax(g.ball((0, 0, 0), 3.4, (1.35, .30, .80)), -g.ball((0, .75, 0), 3.0, (1.3, .26, .76)), .2); A, B = np.array((-1.6, 11.0, -4.3)), np.array((21.6, 23.4, 8.3)); u = (B - A) / np.linalg.norm(B - A); v = np.cross((0, 0, 1), u); v /= np.linalg.norm(v); M = np.stack([u, v, np.cross(u, v)], 1)
    out += [solid(g, hd, 'pinh', 300, longest=3).moved(M, A), tube([A + u * 3.8, A + u * 14, B], [.75, .62, .85], 'pinh', 11), ball(B, .85, 'pinh', 11, 6), ball(A + u * .5 + (0, -.4, 0), 1, 'dough', 10, 6, (3.2, 1.1, 2.4))]; out[-1].lit = .5; return out


def mixer():      # retro stand mixer, 46 high, front +Z, red enamel; steel bowl with dough under the head
    f = Field((-11.6, 11.6), (-.1, 47), (-16.2, 19.6), .36); ft = np.interp(f.Z, [-15, -10, 0, 8, 15], [7.0, 7.4, 8.4, 10.2, 9.0]); base = smax(smax(np.abs(f.X) - ft, np.abs(f.Z + .2) - 14.8, 4.5), np.maximum(-f.Y, f.Y - np.interp(f.Z, [-15, -4, 2, 15], [6.6, 6.0, 4.2, 3.6])), 1.2)
    zc = -9.2 + .9 * np.sin(np.clip((f.Y - 5) / 30, 0, 1) * PI); hw, hd = np.interp(f.Y, [4, 14, 26, 36], [6.6, 4.9, 4.5, 5.2]), np.interp(f.Y, [4, 14, 26, 36], [6.0, 4.9, 4.7, 5.6]); colm = smax((np.abs(f.X / hw) ** 2.6 + np.abs((f.Z - zc) / hd) ** 2.6 + 1e-9) ** (1 / 2.6) * 4.8 - 4.8, np.maximum(3 - f.Y, f.Y - 38), .5)
    rr = np.interp(f.Z, [-15.5, -14, -9, 0, 9, 15, 18.2], [.35, .66, .96, 1.0, .97, .86, .58]); head = (np.abs(f.X / (7.0 * rr)) ** 2.4 + np.abs((f.Y - 40.6) / (5.9 * rr)) ** 2.4 + 1e-9) ** (1 / 2.4); head = smax((head - 1) * 5.2 * rr, np.abs(f.Z - 1.4) - 16.6, 2.2); d = smin(smin(base, colm, 4.5), head, 3.0); out = [solid(f, d, 'redg', 3000, sym=False, longest=8, hard=55)]
    out += [lathe([(-.5, 5.2), (0, 5.35), (1.6, 5.35), (2.0, 5.0)], 'chrome', 30, 'z', (0, 40.6, 14.3)).moved(np.diag([1.18, 1, 1])), lathe([(17.4, 2.6), (18.6, 2.6), (18.9, 2.3), (18.9, 1.1), (19.5, 1.0), (19.6, 0)], 'chrome', 22, 'z', (0, 40.6, 0)), lathe([(29.6, 0), (29.6, 2.4), (30.2, 3.4), (32.6, 3.7), (35.4, 4.4), (35.6, 0)], 'chrome', 26, 'y', (0, 0, 5.4))]
    for s in (-1, 1): out += [rbox((s * 7.02, 40.6, -1), (.24, 1.1, 21), .1, 'chrome'), lit(text('SCHEFFELCHEN' if False else 'TURBO MIX', 2.7, 'chrome', None, 15).moved(rot('y', s * PI / 2), (s * 6.95, 43.0, -1)), 1)]
    out += [lathe([(0, .5), (1.6, .5), (1.7, 1.0), (3.0, 1.05), (3.2, .7), (3.2, 0)], 'blackh', 14, 'x', (6.4, 37.6, -8.0)), lathe([(-3.2, 0), (-3.2, .7), (-3.0, 1.05), (-1.7, 1.0), (-1.6, .5), (0, .5)], 'blackh', 14, 'x', (-6.4, 37.6, -8.0))]
    # bowl with handle, hook, dough
    c = (0, 0, 5.4); out += [lathe([(4.0, 0), (4.0, 5.4), (4.5, 5.7), (5.6, 5.0), (6.2, 5.6), (7.4, 7.4), (10, 8.6), (14, 9.1), (19.6, 9.3), (20.0, 9.55), (20.3, 9.3), (20.1, 8.95)], 'bowls', 40, 'y', c, angle=30), lit(lathe([(20.1, 8.95), (14, 8.75), (10, 8.2), (7.8, 7.0), (7.2, 5), (7.0, 0)], 'bowls', 40, 'y', c), .4), tube([(8.9, 18.2, 5.4), (11.4, 18.0, 5.4), (11.5, 11.6, 5.4), (8.7, 11.0, 5.4)], .52, 'bowls', 8, round_=1.6)]
    out += [tube([(1.5 * sin(t * 1.0) * (t / 9), 30 - t * 1.75, 5.4 + (.3 + 2.6 * min(1, t / 6)) * cos(t * .85)) for t in np.linspace(0, 9.5, 24)], .62, 'bowls', 9), lit(ball((0, 11.2, 5.4), 1, 'dough', 20, 7, (8.3, 3.4, 8.3), 0).tint(lambda x, y, z: mix((.86, .69, .42), (.95, .82, .57), step(11, 14.4, y))), .5)]
    return out + [disc(1.3, .5, 'blackh', 12, 'y', (s * 7, .1, z)) for s in (-1, 1) for z in (-11, 11)]


def scales():      # kitchen scales 22 x 18, pan 9 in radius, a ball of dough, display towards +Z
    f = Field((-11.3, 11.3), (-.1, 4.6), (-9.3, 9.3), .22); d = smax(f.plan([(-11, -9), (11, -9), (11, 9), (-11, 9)], 2.6), np.maximum(.5 - f.Y, f.Y - 4.0 + .42 * np.maximum(f.Z - 3.2, 0)), .9); out = [solid(f, d, 'pearlw', 520, sym=False, longest=8)] + [disc(1.2, .7, 'blackh', 12, 'y', (sx * 8.6, .3, sz * 6.6)) for sx in (-1, 1) for sz in (-1, 1)]
    out += [p.moved(np.diag([.82, 1, .82]), (0, 0, -1.9)) for p in (lathe([(3.8, 2.2), (4.6, 2.0), (4.7, 7.6), (4.95, 9.0), (5.35, 9.25), (5.5, 9.05)], 'bowls', 40, 'y'), lit(lathe([(5.5, 9.05), (5.15, 8.8), (4.98, 7.6), (4.95, 0)], 'bowls', 40, 'y'), .5))]; a = math.atan(.42); M = rot('x', a); at = lambda x, z, l=0: (x, 4.0 - .42 * max(z - 3.2, 0) + l, z)
    out += [lit(rbox(at(0, 7.2, .02), (9.6, .3, 3.0), .14, 'lcdb', 1, M), .8), lit(text('550 g', 2.7, 'lcd', None, 7).moved(M @ rot('x', -PI / 2), at(0, 7.2, .22)), 1)] + [lit(rbox(at(s * 7.4, 7.2, .05), (2.2, .34, 1.5), .16, 'redg' if s > 0 else 'blackh', 1, M), .7) for s in (-1, 1)]
    g = Field((-7.6, 7.6), (4.7, 13), (-7.6, 7.6), .24); q = g.ball((0, 8.2, 0), 7.0, (1, .60, 1)) + .30 * wob(g.X * .5, g.Y * .5, g.Z * .5, 1.); q = q + .5 * np.exp(-((g.Z - .4 * g.X) / .5) ** 2) * (g.Y > 9) * np.clip((5.5 - np.abs(g.X)) / 2, 0, 1); q = smax(q, 4.98 - g.Y, .6); out.append(lit(solid(g, q, 'dough', 620, sym=False, longest=3, hard=65).tint(lambda x, y, z: lay(mix((.84, .66, .38), (.95, .82, .57), step(5, 10, y)), (.99, .96, .88), .8 * step(.1, .8, wob(x * .6, y * .4, z * .6, 1.)) * step(8, 11, y))).moved(np.diag([.88, .92, .88]), (0, .42, -1.9)), .4)); return out


def cutter(P, h=1.9):      # tin cutter: a strip along the outline (x, z), rolled upper edge
    q = fillet(P, .35, 5); q = np.r_[q, q[:1]]; return [lit(grid_part([[(a, y, b) for a, b in q] for y in (.05, h)], 'blade', 40), .5), lit(tube([(a, h, b) for a, b in q[:-1]], .13, 'blade', 5, True), .6)]
def cutstar(): return cutter([((5 if k % 2 == 0 else 2.4) * cos(k * PI / 5 + .3), (5 if k % 2 == 0 else 2.4) * sin(k * PI / 5 + .3)) for k in range(10)])
def cutman(): return [p.moved(np.diag([1.05, 1, 1.05])) for p in cutter(mirrored([(4.7, 0), (4.35, 1.25, .8), (3.1, 1.8, .9), (1.95, 1.05), (1.55, 1.75), (.9, 3.7, .6), (-.25, 3.6, .6), (-.35, 1.9), (-2.1, 1.75), (-4.5, 2.6, .6), (-5.0, 1.2, .5), (-2.7, .45), (-2.6, 0)]))]


def raisin(r=1.1, big=False, n=(13, 8)):      # wrinkled, middle at the origin
    n = (26, 15) if big else n; p = ball((0, 0, 0), 1, 'raisin2', *n); V = p.V; a = np.arctan2(V[:, 1], V[:, 2]); k = 1 - .13 * np.abs(np.sin(a * 3 + 1.6 * wob(V[:, 0] * 2, V[:, 1] * 2, V[:, 2] * 2, 1.) + V[:, 0] * 1.4)) ** .7 + .06 * wob(V[:, 0] * 4, V[:, 1] * 4, V[:, 2] * 4, 1.); s = [1, .52, .92] if big else [1.3, .8, 1.02]; q = smooth_part(V * k[:, None] * s * r, p.F, 'raisin2', 60); g = np.repeat((.55 + .75 * (k - k.min()) / np.ptp(k))[p.F][..., None], 3, 2); q.C = np.clip(np.array([.17, .075, .05]) * g, 0, 1); return [q]
def hazel():      # hazelnut, radius 1.6, middle at the origin, the pale scar on one side
    p = lathe([(-1.55, 0), (-1.5, .55), (-1.25, 1.0), (-.7, 1.42), (0, 1.58), (.6, 1.46), (1.15, 1.02), (1.5, .46), (1.72, .12), (1.76, 0)], 'hazelm', 18, 'y', angle=75).tint(lambda x, y, z: lay(np.tile((.60, .35, .16), (len(x), 1)) * (.94 + .09 * np.sin(np.arctan2(z, x) * 9))[:, None], (.84, .72, .52), step(-1.05, -1.3, y))); return [p.moved(rot('z', 1.25))]
def raisinbowl():      # little porcelain bowl, 5.8 in radius, 3.2 high, full of raisins
    out = [lathe([(0, 0), (0, 3.0), (.3, 3.2), (.5, 3.1), (.9, 4.2), (2.0, 5.3), (3.0, 5.75), (3.2, 5.65)], 'glazew', 30, 'y', angle=30), lit(lathe([(3.2, 5.65), (2.9, 5.4), (1.9, 4.8), (1.2, 3.6), (1.0, 0)], 'glazew', 30, 'y'), .5), lit(lathe([(2.55, 5.58), (2.72, 5.70)], 'glazeb', 30, 'y').moved(np.diag([1.006, 1, 1.006])), .9), lit(col(disc(4.6, .3, 'raisin2', 18, 'y', (0, 2.0, 0)), (.07, .035, .025)), .6)]
    for k in range(52): r = 4.45 * (k / 52) ** .5; a = k * 2.4; out += [lit(q.moved(rot('y', U(0, 3)) @ rot('z', U(-.5, .5)), (r * cos(a), 2.35 + .75 * (1 - (r / 4.6) ** 2) + U(-.1, .3), r * sin(a))), .35) for q in raisin(.80, n=(9, 6))]
    return out
def button():      # chocolate button, 5.6 in radius, with a star pressed into it; bottom at y = 0
    out = [lathe([(0, 5.55), (.35, 5.7), (1.5, 5.4), (2.15, 4.85), (2.3, 4.4), (2.1, 4.05), (2.0, 3.9), (2.0, 0)], 'choco', 34, 'y', angle=45)]; s = [((3.4 if k % 2 == 0 else 1.45) * sin(k * PI / 5), (3.4 if k % 2 == 0 else 1.45) * cos(k * PI / 5)) for k in range(10)]; V = [(0, 2.75, 0)] + [(a, 2.05, b) for a, b in s]; F = [[0, 1 + k, 1 + (k + 1) % 10] for k in range(10)]; p = smooth_part(V, F, 'choco', 10); out.append(lit(p, .8)); return out
def bags():      # stack of paper bags for the shop, 30 x 16, 2.4 high, zigzag openings, printed
    out = []; k_ = np.array(MAT['kraft'][0])
    for i in range(6):
        y = .2 + i * .38; ox, oz, a = U(-.4, .4), U(-.3, .3), U(-.02, .02) if i < 5 else .035; n = 31; zz = lambda j: .22 * (j % 2); P = [[(x, y + .17 * (1 - ((abs(x) / 15.2) ** 8)) + .02 * sin(x + z), z) for x in np.linspace(-15, 15, 11)] for z in np.linspace(-7.9, 7.9, 7)]; s = lit(sheet(P, 'kraft'), .5 if i < 5 else .9); s.C = np.tile(np.clip(k_ * (.90 + .05 * (i % 2) + .10 * (i == 5)), 0, 1), (len(s.F), 3, 1)); q = lit(rbox((0, y - .02, 0), (30, .30, 15.8), .08, 'kraft'), .35); teeth = [tri([(15 - .02, -7.9 + j * .79), (15.55, -7.5 + j * .79), (15 - .02, -7.11 + j * .79)], y + .12) for j in range(20)]; teeth = [col(lit(t, .8), k_ * .95) for t in teeth]; [setattr(t, 'mat', 'kraft') for t in teeth]; out += [p.moved(rot('y', a), (ox, 0, oz)) for p in [s, q] + teeth]
    R = rot('y', .035) @ rot('x', -PI / 2); y = .2 + 5 * .38 + .23; pr = lambda t, s, c, x, z, w: lit(text(t, s, 'kraft', c, w).moved(R, (x, y, z)), 1); red = (.74, .08, .13)
    out += [pr('B\u00c4CKEREI', 5.2, red, 0, -1.6, 22), pr('FR\u00cbSCH ALL MOIEN', 2.1, (.36, .20, .10), 0, 3.0, 22)] + [lit(col(bx((0, 0, 0), (25, .01, .22), 'kraft', skip=('-y',)), red).moved(rot('y', .035), (0, y, z)), 1) for z in (-5.6, 5.4)]; return out


PROPS = dict(dough=dough, nib1=lambda: edgesugar(0), nib2=lambda: edgesugar(1), nib3=lambda: edgesugar(2), pin=pin, pinhandle=pinhandle, eggbowl=eggbowl, brush=brush, eggshell1=lambda: eggshell(0), eggshell2=lambda: eggshell(1), floursack=floursack, flour1=lambda: heapf(0), flour2=lambda: heapf(1), flour3=lambda: heapf(2), scoop=scoop, scraper=scraper, tray=tray, mixbowl=mixbowl, mixer=mixer, scales=scales,
             cutstar=cutstar, cutman=cutman, raisin=raisin, bigraisin=lambda: raisin(4.2, True), hazel=hazel, raisinbowl=raisinbowl, button=button, bags=bags)
