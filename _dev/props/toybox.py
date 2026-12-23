"""Toy Box Mayhem: teddy, cat, dinosaurs, slippers, wooden train and town, marble run, toy chest, doll's house, books, small toys, sheepskin. In table units (about 1 cm)."""
from vh_lib import *
from garden import mix, lay, step, wob, grey, sheet, join, cut_base, align
from gingerbread import col, facet, bx, bow
RNG = np.random.default_rng(31); U = RNG.uniform; pick = lambda L: L[int(RNG.integers(len(L)))]
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing, 33 fur, 34 dinosaur skin, 35 toy wood along X, 36 toy wood upright)
MAT.update(beech=((.86, .67, .43), .48, 0, .25, 35), beechy=((.86, .67, .43), .48, 0, .25, 36), paint=((.9, .9, .9), .36, 0, .5, 0), plas=((.9, .9, .9), .24, 0, .85, 0), dino=((.9, .9, .9), .38, 0, .5, 34), fur=((.60, .39, .22), .95, 0, 0, 33), wool=((.94, .91, .85), .95, 0, 0, 33),
           any=((1, 1, 1), .30, 0, .7, 1), anyw=((1, 1, 1), .44, 0, .4, 1), anym=((1, 1, 1), .82, 0, 0, 1), black=((.05, .05, .055), .42, 0, .4, 0), rubber=((.06, .06, .065), .8, 0, 0, 0), eye=((.02, .02, .025), .08, 0, 1, 0), steel=((.80, .82, .85), .28, 1, 0, 0), brass=((.86, .65, .31), .28, 1, .2, 0),
           glow=((1, .80, .50), .40, 0, 0, 20), satin=((.80, .09, .11), .36, 0, .4, 0), thread=((.12, .07, .05), .8, 0, 0, 0), card=((.93, .90, .84), .62, 0, .15, 0), page=((.95, .93, .86), .85, 0, 0, 0), slime=((.27, .82, .11), .07, 0, 1, 0), dark=((.03, .03, .035), .95, 0, 0, 0), star=((1, 1, 1), .5, 0, .2, 0))
RD, BL, YE, GN, OR, VI, WH = (.86, .15, .13), (.14, .44, .82), (.96, .74, .14), (.18, .60, .27), (.96, .45, .10), (.52, .28, .74), (.95, .93, .88)


def cap(f, a, b, ra, rb=None):      # tapering bar between two points
    rb = ra if rb is None else rb; d = [b[i] - a[i] for i in range(3)]; t = np.clip(((f.X - a[0]) * d[0] + (f.Y - a[1]) * d[1] + (f.Z - a[2]) * d[2]) / sum(k * k for k in d), 0, 1); return np.sqrt((f.X - a[0] - t * d[0]) ** 2 + (f.Y - a[1] - t * d[1]) ** 2 + (f.Z - a[2] - t * d[2]) ** 2) - ra - (rb - ra) * t
def chain(f, P, k=1.): d = None; return __import__('functools').reduce(lambda u, v: smin(u, v, k), [cap(f, a[:3], b[:3], a[3], b[3]) for a, b in zip(P, P[1:])])
def top(f, d, x, z=0.): i, k = int(round((x - f.ax[0][0]) / f.h)), int(round((z - f.ax[2][0]) / f.h)); c = np.broadcast_to(d, f.shape)[i, :, k]; return f.ax[1][0] + f.h * np.flatnonzero(c < 0).max()      # height of the surface above x, z


def extr(P, z0, z1, mat, c=None, ang=20):      # flat convex outline (x, y), anticlockwise, from z0 to z1
    n = len(P); m = np.mean(P, 0); V = [(x, y, z0) for x, y in P] + [(x, y, z1) for x, y in P] + [(*m, z0), (*m, z1)]; F = []
    for i in range(n): j = (i + 1) % n; F += [[i, j, n + j], [i, n + j, n + i], [2 * n + 1, n + i, n + j], [2 * n, j, i]]
    p = smooth_part(V, F, mat, ang); p.lit = .5; return p if c is None else col(p, c)


def fuzz(p, n, size, w=.075, lean=.95, k=(.88, 1.12), where=None):      # short tufts lying on a part, in its colours; they break up the smooth outline
    V = p.V[p.F]; a = np.linalg.norm(np.cross(V[:, 1] - V[:, 0], V[:, 2] - V[:, 0]), axis=1)
    if where is not None: a = a * where(*V.mean(1).T)
    i = RNG.choice(len(a), n, p=a / a.sum()); b = RNG.dirichlet((1, 1, 1), n)[..., None]; P = (V[i] * b).sum(1); N = (p.N[i] * b).sum(1); N /= np.linalg.norm(N, axis=1)[:, None]; C = (p.C[i] * b).sum(1) if p.C is not None else np.tile(MAT[p.mat][0], (n, 1))
    t = RNG.normal(size=(n, 3)) * .6 + np.array([0, -.5, 0]); t -= N * (t * N).sum(1)[:, None]; t /= np.linalg.norm(t, axis=1)[:, None]; d = N * (1.25 - lean) + t * lean; s = size * RNG.uniform(.7, 1.3, n)[:, None]; e = np.cross(t, N) * w * s; Q = np.stack([P - e - N * .12 * s, P + e - N * .12 * s, P + d * s], 1); F = np.arange(3 * n).reshape(-1, 3); fn = np.cross(Q[:, 1] - Q[:, 0], Q[:, 2] - Q[:, 0]); bad = (fn * N).sum(1) < 0; F[bad] = F[bad][:, ::-1]
    q = Part(Q.reshape(-1, 3), F, np.repeat(N[:, None], 3, 1), p.mat); kk = np.array([k[0], k[0], k[1]]); q.C = np.clip(C[:, None] * np.where(bad[:, None], kk[::-1], kk)[..., None], 0, 1); q.lit = .45; return q


# ------------------------------------------------------------------ small things
def cone(): p = lathe([(.28, .98), (.72, .84), (1.12, .72), (1.16, .74), (1.62, .60), (1.66, .56), (2.02, .45), (2.06, .47), (2.40, .37), (2.44, .33), (2.92, .20), (3.0, .12), (3.0, 0)], 'plas', 14, 'y', angle=45); return [facet(p, lambda x, y, z: WH if 1.16 < y < 1.62 or 2.06 < y < 2.40 else (.97, .38, .07)), col(rbox((0, .15, 0), (2.5, .30, 2.5), .13, 'plas'), (.90, .33, .06))]


def crayon():      # along X, tip at +4.95; everything in the instance's colour
    n = 10; k = lambda v: (lambda x, y, z: np.full(len(x), v)); out = [col(lathe([(-3.7, 0), (-3.7, .34), (-3.6, .41), (-3.2, .42)], 'any', n, 'x'), (1, 1, 1), k(.86)), col(lathe([(2.75, .42), (3.55, .42), (3.72, .34), (4.75, .15), (4.92, .10), (4.95, 0)], 'any', n, 'x'), (1, 1, 1), k(.90))]
    w = lathe([(-3.25, .42), (-3.24, .465), (-2.75, .465), (-2.55, .465), (-2.35, .465), (-2.2, .465), (1.55, .465), (1.75, .465), (1.95, .465), (2.15, .465), (2.78, .465), (2.8, .42)], 'anym', n, 'x'); return [facet(w, lambda x, y, z: (.07,) * 3 if -2.75 < x < -2.55 or -2.35 < x < -2.2 or 1.55 < x < 1.75 or 1.95 < x < 2.15 else (1, 1, 1))] + out


def micro():      # little die-cast car along X, 3.3 long; paint in the instance's colour
    f = Field((-1.8, 1.8), (.1, 1.2), (-.95, .95), .035); d = smax(f.side([(-1.62, .30), (1.62, .30), (1.68, .70), (1.45, .90), (.7, .99), (-1.25, 1.02), (-1.62, .92)], .12), np.abs(f.Z) - .80 + .05 * (f.Y > .8), .14)
    for x in (-1.02, 1.05): d = smax(d, -np.maximum(f.cyl_z(x, .40, .47), .45 - np.abs(f.Z)), .04)
    out = [solid(f, d, 'any', 260, longest=2)]; out += [extr([(-1.12, .98), (.72, .98), (.30, 1.42), (-.78, 1.44)], -.66, .66, 'eye'), rbox((-.24, 1.45, 0), (1.06, .10, 1.26), .045, 'any')] + [extr([(a, .98), (a + .12, .98), (b + .12, 1.44), (b, 1.44)], *sorted((s * .60, s * .69)), 'any') for a, b in ((-1.10, -.80), (-.30, -.30), (.62, .20)) for s in (-1, 1)]
    for x in (-1.02, 1.05):
        for s in (-1, 1): M = np.diag([1., 1, s]); out += [lathe([(.52, .38), (.80, .40), (.84, .34), (.82, .24)], 'rubber', 12, 'z').moved(M, (x, .40, 0)), lathe([(.80, .25), (.83, .20), (.80, .10), (.86, 0)], 'steel', 8, 'z').moved(M, (x, .40, 0))]
    return out + [bx((1.62, .68, s * .52), (.12, .16, .26), 'steel', skip=('-x',)) for s in (-1, 1)] + [col(bx((-1.62, .72, s * .52), (.10, .15, .26), 'plas', skip=('+x',)), RD) for s in (-1, 1)] + [bx((s * 1.66, .42, 0), (.12, .12, 1.3), 'steel') for s in (-1, 1)]


def brick(nx): return [rbox((0, 0, 0), (.6 * nx, .9, 1.2), .05, 'any')] + [lathe([(.44, .20), (.62, .20), (.64, .17), (.64, 0)], 'any', 7, 'y', ((i - (nx - 1) / 2) * .6, 0, s * .3)) for i in range(nx) for s in (-1, 1)]      # building brick with two rows of knobs, middle at the origin


def puzzle():      # printed top, grey cardboard sides
    f = Field((-1.7, 2.2), (-.08, .5), (-2.1, 1.7), .055); d = f.look(fillet([(-1.5, -1.5), (1.5, -1.5), (1.5, 1.5), (-1.5, 1.5)], .1), f.X, f.Z); k = lambda x, z, r=.50: np.sqrt((f.X - x) ** 2 + (f.Z - z) ** 2) - r; d = np.minimum(d, smin(k(1.88, 0, .42), np.maximum(np.abs(f.Z) - .22, np.abs(f.X - 1.5) - .2), .25)); d = np.minimum(d, smin(k(0, -1.88, .42), np.maximum(np.abs(f.X) - .22, np.abs(f.Z + 1.5) - .2), .25)); d = np.maximum(d, -smin(k(-1.12, 0, .42), np.maximum(np.abs(f.Z) - .22, np.abs(f.X + 1.5) - .2), .2)); d = np.maximum(d, -smin(k(0, 1.12, .42), np.maximum(np.abs(f.X) - .22, np.abs(f.Z - 1.5) - .2), .2))
    p = cut_base(solid(f, smax(d, np.abs(f.Y - .20) - .19, .09), 'anyw', 300, sym=False, longest=0), .04); return [p.tint(lambda x, y, z: grey(np.where(y > .30, 1, .62)))]


def star():      # glow-in-the-dark star, radius 1, puffy
    a = [PI / 2 + k * PI / 5 for k in range(10)]; r = lambda k, q: (q if k % 2 == 0 else q * .50); V = [(0, .30, 0)]; F = []
    for q, y in ((.52, .27), (.93, .17), (1.0, .06), (.98, 0)): V += [(r(k, q) * math.cos(t), y, r(k, q) * math.sin(t)) for k, t in enumerate(a)]
    for k in range(10):
        j = (k + 1) % 10; F.append([0, 1 + j, 1 + k])
        for m in range(3): u = 1 + m * 10; F += [[u + k, u + j, u + 10 + j], [u + k, u + 10 + j, u + 10 + k]]
    return [smooth_part(V, F, 'star', 32)]


def tree(k):      # turned and painted toy tree
    out = [lathe([(0, 1.35), (.28, 1.35), (.38, 1.25), (.42, .42), (2.6, .36)], 'beechy', 12, 'y')]
    if k: out.insert(0, lathe([(1.9, .5), (1.9, 2.2), (2.1, 2.32), (3.7, 1.25), (3.75, 1.75), (3.95, 1.85), (5.4, .85), (5.45, 1.25), (5.65, 1.32), (7.6, .16), (7.7, 0)], 'anyw', 16, 'y', angle=45).tint(lambda x, y, z: grey(.80 + .25 * step(1.9, 7, y))))
    else: out.insert(0, ball((0, 4.5, 0), 1, 'anyw', 18, 12, (2.25, 2.75, 2.25)).tint(lambda x, y, z: grey(.78 + .27 * step(1.8, 6.5, y)))); out.append(tube([(2.28 * math.cos(t), 4.3, 2.28 * math.sin(t)) for t in np.linspace(0, TAU, 19)[:-1]], .05, 'thread', 3, True))
    return out


# ------------------------------------------------------------------ wooden town, station, signals
def shingles(w, d, rows, mat, c=None):      # sloping roof half: ridge at the origin, going down along +X, on y = 0
    out = []
    for k in range(rows): p = bx((0, 0, 0), (w / rows + .18, .30, d), mat, rot('z', .10), ('-y',)).moved(t=((k + .5) * w / rows, .16, 0)); out.append(p if c is None else col(p, c)); out[-1].lit = .35
    return out


def house(kind):      # front towards +Z, 7 x 6, ridge along Z at 9.4; roof in the instance's colour
    wall = [(.95, .89, .78), (.90, .76, .58)][kind]; a = math.atan2(3.4, 3.5); out = [rbox((0, 3, 0), (7, 6, 6), .22, 'beech').tint(lambda x, y, z: mix(np.array(wall) * .80, wall, step(0, 1.6, y)))]; tri = extr([(-3.4, 5.9), (3.4, 5.9), (0, 9.2)], -2.9, 2.9, 'beech'); out.append(col(tri, wall)); L = math.hypot(3.5, 3.4) + .75
    for s in (1, -1): out += [q.moved(np.diag([s, 1., 1]) @ rot('z', -a), (0, 9.36, 0)) for q in shingles(L, 7.1, 4, 'anyw', (1, 1, 1))]
    out += [bx((0, 9.62, 0), (.7, .34, 7.2), 'anyw').tint(lambda x, y, z: grey(np.full(len(x), .8)))]
    def win(x, y, w, h, M=np.eye(3)): return [p.moved(M) for p in [bx((x, y, 3.03), (w, h, .06), 'glow', skip=('-z',)), col(bx((x, y, 3.08), (.12, h, .10), 'paint', skip=('-z',)), WH), col(bx((x, y, 3.08), (w, .12, .10), 'paint', skip=('-z',)), WH), col(rbox((x, y - h / 2 - .1, 3.15), (w + .4, .2, .42), .07, 'paint'), wall)] + [col(bx((x + e * (w / 2 + .24), y, 3.06), (.40, h + .1, .12), 'paint', skip=('-z',)), [RD, BL][kind]) for e in (-1, 1)]]
    arch = lambda w, h, z0, z1, c: extr([(-w, 0), (w, 0), (w, h)] + [(w * math.cos(t), h + w * math.sin(t)) for t in np.linspace(.4, PI - .4, 6)] + [(-w, h)], z0, z1, 'paint', c); out += win(-2.15, 3.5, 1.2, 1.4) + win(2.15, 3.5, 1.2, 1.4) + [arch(1.02, 1.75, 2.9, 3.10, WH), arch(.80, 1.72, 2.9, 3.18, [(.16, .40, .34), (.62, .16, .14)][kind]), ball((.5, 1.4, 3.24), .13, 'brass', 7, 5), rbox((0, .16, 3.5), (2.3, .32, 1.1), .1, 'beech')]
    for sd in (-1, 1): out += win(0, 3.3, 1.5, 1.5, rot('y', sd * PI / 2) @ np.diag([1, 1, 1.]) if False else np.array([[0, 0, sd * 3.53 / 3.03], [0, 1, 0], [-sd, 0, 0]], float))
    if kind:      # striped awning and a round window
        for k in range(8): out.append(col(bx((-1.75 + k * .5, 2.98, 3.62), (.5, .14, 1.35), 'paint', rot('x', .42), ('-y',)), RD if k % 2 == 0 else WH))
        out += [lathe([(2.92, .70), (3.06, .70), (3.08, .52)], 'paint', 14, 'z', (0, 7.1, 0)), lathe([(3.0, .54), (3.03, 0)], 'glow', 14, 'z', (0, 7.1, 0))]; out[-2] = col(out[-2], WH)
    return out + [col(rbox((1.9, 8.9, -1.3), (1.1, 2.6, 1.1), .1, 'paint'), (.78, .36, .28)), col(rbox((1.9, 10.2, -1.3), (1.4, .3, 1.4), .1, 'paint'), WH), bx((1.9, 10.37, -1.3), (.7, .04, .7), 'dark', skip=('-y',))]


def station():      # platform along Z, 6 x 22; the building stands at z = -4 on it
    out = [rbox((0, 1.2, 0), (6, 2.4, 22), .25, 'beech')]; out += [col(bx((x, 2.46, 0), (1.42, .22, 21.8), 'paint', skip=('-y',)), (.78, .24, .19)) for x in (-2.2, -.73, .73, 2.2)] + [col(bx((-2.92, 2.52, 0), (.22, .14, 21.8), 'paint'), WH)]; T = lambda q: [p.moved(t=(.4, 2.55, -4)) for p in q]
    wall = (.20, .44, .74); a = math.atan2(3, 2.6); q = [rbox((0, 3.5, 0), (5, 7, 9), .2, 'paint').tint(lambda x, y, z: mix(np.array(wall) * .75, wall, step(0, 2, y))), extr([(-2.45, 6.9), (2.45, 6.9), (0, 9.75)], -4.45, 4.45, 'paint', wall)]
    for s in (1, -1): q += [p.moved(np.diag([s, 1., 1]) @ rot('z', -a), (0, 9.95, 0)) for p in shingles(4.6, 10.6, 4, 'paint', RD)]
    q += [col(bx((0, 10.2, 0), (.6, .3, 10.7), 'paint'), (.6, .1, .09))]
    def win(y, z, w, h): return [bx((-2.52, y, z), (.06, h, w), 'glow', skip=('+x',)), col(bx((-2.56, y, z), (.1, h, .12), 'paint'), WH), col(bx((-2.56, y, z), (.1, .12, w), 'paint'), WH)] + [col(bx((-2.55, y, z + e * (w / 2 + .1)), (.12, h + .4, .2), 'paint'), WH) for e in (-1, 1)] + [col(bx((-2.55, y + e * (h / 2 + .1), z), (.12, .2, w + .3), 'paint'), WH) for e in (-1, 1)]
    q += win(4, -2.8, 1.4, 1.8) + win(4, 2.8, 1.4, 1.8) + [col(bx((-2.55, 2.1, 0), (.12, 4.2, 1.9), 'paint'), WH), col(bx((-2.60, 2.0, 0), (.12, 3.8, 1.5), 'paint'), (.55, .12, .10)), ball((-2.72, 2.0, .5), .13, 'brass', 6, 4), rbox((.6, 9.6, 2.6), (1, 2.8, 1), .1, 'beech')]
    q += [col(p.moved(np.diag([-1., 1, 1])), c) for p, c in ((lathe([(2.4, .95), (2.66, .95), (2.68, .80)], 'paint', 16, 'x', (0, 6.9, 0)), (.12, .12, .13)), (lathe([(2.62, .82), (2.64, 0)], 'paint', 16, 'x', (0, 6.9, 0)), WH))] + [bx((-2.68, 7.15, 0), (.05, .55, .10), 'black'), bx((-2.68, 6.9, .22), (.05, .10, .45), 'black')]
    q += [p.moved(np.diag([-1., 1, 1])) for p in win(4, -2.6, 1.4, 1.8) + win(4, 2.6, 1.4, 1.8)] + [p.moved(np.array([[0, 0, 1], [0, 1, 0], [-4.53 / 2.53, 0, 0]], float)) for p in win(4, 0, 1.6, 1.8)]
    out += T(q); out += [col(bx((-1.6, 2.55 + 1.1, 5.2 + .0), (1.1, .2, 3.6), 'beech'), (.80, .60, .36)), col(bx((-1.05, 4.6, 5.2), (.2, .8, 3.6), 'beech', rot('z', -.15)), (.80, .60, .36))] + [bx((-1.5, 3.0, 5.2 + e * 1.4), (.9, 1, .22), 'black') for e in (-1, 1)]
    return out + [lathe([(2.5, .55), (2.7, .5), (2.8, .16), (7.6, .13), (7.7, .3)], 'black', 8, 'y', (-1.9, 0, 9.2)), ball((-1.9, 8.3, 9.2), .72, 'glow', 10, 7), lathe([(8.75, .62), (8.95, .35), (9.1, 0)], 'black', 10, 'y', (-1.9, 0, 9.2)), lathe([(2.5, .7), (3.9, .7), (4.0, .5), (4.2, .5)], 'brass', 10, 'y', (1.6, 0, 8.6))]


def signal():      # level crossing: post at the origin, front towards +Z; the lamps come from the game
    out = [lathe([(0, .9), (.3, .85), (.4, .36), (9.0, .30), (9.05, .42), (9.3, .36), (9.5, 0)], 'paint', 12, 'y')]; out[0] = facet(out[0], lambda x, y, z: WH); out += [col(bx((0, y, 0), (.80, .9, .80), 'paint'), RD) for y in (1.6, 3.4)]
    for s in (-1, 1): M = rot('z', s * .7); out += [col(rbox((0, 7.6, .34 + .07 * s), (5.2, .82, .18), .07, 'paint', M=M), WH)] + [col(bx(tuple(M @ np.array([e * 1.75, 0, 0]) + np.array([0, 7.6, .34 + .07 * s])), (.95, .84, .22), 'paint', M), RD) for e in (-1, 1)]
    return out + [rbox((0, 5.4, .42), (2.7, 1.4, .5), .15, 'black')] + [q for x in (-.65, .65) for q in (lathe([(.62, .60), (.68, .62), (.70, .50)], 'black', 12, 'z', (x, 5.4, 0)), lathe([(.68, .58), (1.25, .58), (1.26, .53)], 'black', 8, 'z', (x, 5.4, 0), a0=.1, a1=PI - .1))]


# ------------------------------------------------------------------ wooden train; along X, wheels on y = .1
def twheel(x, s): return [p.moved(np.diag([1., 1, s]), (x, 1.1, 0)) for p in (col(lathe([(1.60, .86), (1.62, .98), (2.02, .98), (2.10, .90), (2.08, .62), (1.98, .55)], 'paint', 16, 'z'), RD), col(lathe([(1.98, .56), (2.0, .2)], 'paint', 12, 'z'), (.60, .09, .08)), lathe([(1.98, .24), (2.14, .22), (2.2, 0)], 'beech', 8, 'z'))]
def tbase(L): return [rbox((0, 1.6, 0), (L - .4, 1.4, 3.3), .28, 'beech')] + [q for x in (-L * .3, L * .3) for s in (-1, 1) for q in twheel(x, s)] + [p.moved(np.diag([s, 1., 1])) for s in (-1, 1) for p in (lathe([(L / 2 - .3, .50), (L / 2 + .12, .50), (L / 2 + .2, .42), (L / 2 + .2, 0)], 'steel', 12, 'x', (0, 1.6, 0)), col(lathe([(L / 2 - .3, .66), (L / 2 - .1, .64), (L / 2 - .08, .5)], 'paint', 12, 'x', (0, 1.6, 0)), RD))]


def loco():
    L = 9.6; g = (.20, .58, .28); out = tbase(L); b = col(lathe([(-1.2, 1.55), (3.2, 1.55), (3.4, 1.45)], 'paint', 20, 'x', (0, 3.75, 0)), g); out += [b, col(lathe([(3.3, 1.62), (3.95, 1.62), (4.12, 1.45), (4.14, 1.05)], 'paint', 20, 'x', (0, 3.75, 0)), (.10, .10, .11)), col(lathe([(4.12, 1.06), (4.2, .9), (4.26, 0)], 'paint', 16, 'x', (0, 3.75, 0)), RD), ball((4.3, 4.15, 0), 1, 'glow', 10, 6, (.22, .42, .42))]
    out += [ball((4.24, 3.45, s * .42), .12, 'eye', 6, 4) for s in ()] + [facet(lathe([(x - .16, 1.56), (x - .14, 1.62), (x + .14, 1.62), (x + .16, 1.56)], 'paint', 20, 'x', (0, 3.75, 0)), lambda *a: YE) for x in (0, 1.9)]
    f = Field((-4.8, -1), (2.2, 7.2), (-1.8, 1.8), .07); d = f.box((-2.9, 4.65, 0), (1.72, 2.35, 1.66), .22); hole = np.minimum(smax(f.box((-2.9, 5.35, 0), (.98, .82, 9), .3), -9 + 0 * f.X, .01), f.box((-2.9, 5.35, 0), (9, .82, 1.05), .3)); out += [col(solid(f, smax(d, -hole, .06), 'paint', 520, longest=4), g), col(rbox((-2.9, 7.15, 0), (4.5, .42, 4.0), .18, 'paint'), RD), rbox((-2.9, 3.4, 0), (3.2, .3, 3.1), .05, 'dark')]
    return out + [lathe([(5.0, .70), (5.3, .62), (6.4, .56), (7.0, .92), (7.35, .95), (7.4, .72), (6.9, .55)], 'black', 14, 'y', (2.7, 0, 0)), lathe([(5.1, .62), (5.5, .58), (5.9, .38), (6.0, 0)], 'brass', 12, 'y', (.95, 0, 0)), col(rbox((4.6, 1.15, 0), (.5, .7, 3.5), .12, 'paint'), RD)]


def logcar():
    L = 8.2; out = tbase(L); bark = lambda s: (lambda x, y, z: mix((.42, .27, .15), (.56, .38, .22), .5 + .6 * wob(x * .4 + s, y * 2, z * 2, 1)))
    for k, (y, z) in enumerate(((3.2, -.95), (3.2, .95), (4.75, 0))): e = L / 2 - .8; out += [lathe([(-e, .90), (e, .90)], 'beech', 12, 'x', (0, y, z)).tint(bark(k * 7))] + [p for s in (-1, 1) for p in (lathe([(e, .91), (e + .05, .80), (e + .05, 0)], 'beech', 12, 'x').moved(np.diag([s, 1., 1]), (0, y, z)), col(lathe([(e + .02, .55), (e + .06, .5), (e + .06, .40), (e + .02, .36)], 'beech', 12, 'x').moved(np.diag([s, 1., 1]), (0, y, z)), (.68, .47, .27)))]
    return out + [col(lathe([(2.2, .24), (5.4, .22), (5.5, 0)], 'paint', 8, 'y', (x, 0, z)), YE) for x in (-2.4, 2.4) for z in (-1.85, 1.85)] + [tube([(x, 4.0, -1.86), (x, 5.75, -.05), (x, 4.0, 1.86)], .07, 'black', 4, round_=1) for x in (-2.4, 2.4)]


def coach():
    L = 8.2; f = Field((-3.9, 3.9), (2.1, 6.3), (-1.85, 1.85), .075); d = f.box((0, 4.2, 0), (3.65, 1.9, 1.68), .3); hole = 9 + 0 * f.X
    for x in (-2.35, 0, 2.35): hole = np.minimum(hole, np.maximum(f.box((x, 4.75, 0), (.80, .72, 9), .28), 1.45 - np.abs(f.Z)))
    out = tbase(L) + [col(solid(f, smax(d, -hole, .05), 'paint', 620, longest=5), BL)] + [bx((x, 4.75, s * 1.47), (1.7, 1.5, .02), 'glow', skip=('-x', '+x', '-y', '+y')) for x in (-2.35, 0, 2.35) for s in (-1, 1)] + [col(tube([(-3.5, 3.45, s * 1.70), (3.5, 3.45, s * 1.70)], .10, 'paint', 4), YE) for s in (-1, 1)]
    g = Field((-4.1, 4.1), (5.7, 7.1), (-2.1, 2.1), .09); return out + [col(solid(g, smax(smax(np.sqrt((g.Y - 3.6) ** 2 + g.Z ** 2) - 3.2, np.abs(g.X) - 3.95, .25), smax(np.abs(g.Z) - 2.0, 5.95 - g.Y, .1), .15), 'paint', 200, longest=5), WH)] + [col(lathe([(6.6, .35), (7.05, .35), (7.1, .45), (7.25, 0)], 'paint', 10, 'y', (x, 0, 0)), RD) for x in (-1.9, 1.9)]


# ------------------------------------------------------------------ marble run, night light, floor vent, slime tub
def gutter(a, b, r, th, c, n=8, mat='plas'):      # half pipe, open at the top
    a, b = np.array(a, float), np.array(b, float); t = (b - a) / np.linalg.norm(b - a); s = np.cross(t, [0, 1, 0]); s /= np.linalg.norm(s); u = np.cross(s, t); ph = np.linspace(0, PI, n + 1); O = [s * math.cos(p) * (r + th) - u * math.sin(p) * (r + th) for p in ph]; I = [s * math.cos(p) * r - u * math.sin(p) * r for p in ph][::-1]; sec = np.array(O + I + O[:1]); g = grid_part([sec + a, sec + b], mat, 40)
    k = np.cross(g.V[g.F[:, 1]] - g.V[g.F[:, 0]], g.V[g.F[:, 2]] - g.V[g.F[:, 0]])[0]; g = grid_part([sec + a, sec + b], mat, 40, True) if k @ (g.V[g.F[0]].mean(0) - (a + b) / 2 - t * ((g.V[g.F[0]].mean(0) - (a + b) / 2) @ t)) < 0 else g; out = [g]
    for e, sg in ((a, -1), (b, 1)): q = grid_part([[p + e for p in O], [p + e for p in I[::-1]]], mat, 40); w = np.cross(q.V[q.F[0][1]] - q.V[q.F[0][0]], q.V[q.F[0][2]] - q.V[q.F[0][0]]); out.append(q if w @ (t * sg) > 0 else grid_part([[p + e for p in O], [p + e for p in I[::-1]]], mat, 40, True))
    q = col(join(out), c); q.lit = .15; return q


def marblerun():      # middle at the origin, 41 high; the last chute runs to (14, 32)
    out = [lathe([(0, 1.7), (.35, 1.7), (.5, 1.5), (.55, .85), (40, .85), (40.2, 1.2), (41, 1.1), (41.4, 0)], 'plas', 12, 'y', (x, 0, z)) for x in (-9, 9) for z in (-5, 5)]; out = [col(join(out), (.95, .93, .89))]; cs = [RD, BL, YE, GN]
    for k in range(5):
        y = 34 - k * 6.5; d = 1 if k % 2 else -1; z = 3.5 if k % 2 else -3.5; t = math.tan(d * .18); out += [gutter((-9.6, y - 9.6 * t, z), (9.6, y + 9.6 * t, z), 1.55, .28, cs[k % 4])]; e = -d * 9.6; ye = y - 9.6 * abs(t)
        out += [col(bx((e - d * .14, ye - .3, z), (.28, 3.4, 3.6), 'plas'), cs[k % 4])] + [col(rbox((x, y + x * t - .6, 5 if z > 0 else -5), (2.5, 2.2, 2.5), .3, 'plas'), cs[(k + 2) % 4]) for x in (-9, 9)]
        if k < 4: out.append(gutter((e + d * 1.4, ye - 1.2, z), (e + d * 1.4, y - 6.5 + 9.6 * abs(t) - .3 - 1.6, -z), 1.35, .24, WH, 6))      # passes the marble to the next chute
    out += [col(lathe([(37.4, 1.3), (38.2, 1.5), (42.6, 6.8), (43.3, 7.3), (43.6, 7.1), (43.2, 6.5), (38.6, 1.2)], 'plas', 24, 'y'), (.95, .55, .68))] + [col(rbox((x, 39.6, 0), (.9, .9, 10), .2, 'plas'), WH) for x in (-9, 9)] + [col(rbox((0, 39.6, z), (18, .9, .9), .2, 'plas'), WH) for z in (-5, 5)]; [setattr(p, 'lit', .6) for p in out[-4:]]; out += []
    d = np.array([14, 0, 32.]); g = gutter((.4, 7.7, 1), (14, .9, 32), 1.65, .28, BL, 10); return out + [g, col(lathe([(0, 1.5), (.3, 1.4), (.4, .7), (4.3, .65)], 'plas', 10, 'y', tuple(d * .27)), (.95, .93, .89)), col(lathe([(0, 1.2), (.3, 1.1), (.4, .6), (2.2, .55)], 'plas', 10, 'y', tuple(d * .68)), (.95, .93, .89))]


def lampbase():      # turned foot of the night light; shade and bulb come from the game
    b = lathe([(0, 5.5), (.5, 5.85), (1.0, 5.7), (1.35, 5.0), (1.5, 4.2), (1.9, 3.2), (2.4, 2.4), (2.7, 1.5), (3.2, 1.15), (3.9, 1.5), (4.8, 1.95), (5.7, 1.7), (6.5, 1.05), (7.0, .85), (7.3, 1.1), (7.6, .9), (10.4, .7)], 'beechy', 28, 'y', angle=45); return [b] + [tube([(r * math.cos(t), y, r * math.sin(t)) for t in np.linspace(0, TAU, 33)[:-1]], .16, 'brass', 5, True) for r, y in ((7.8, 8.25), (5.2, 16.75))] + [lathe([(9.6, 1.0), (9.8, 1.15), (10.9, 1.1), (11, .8)], 'brass', 14, 'y')] + [tube([(0, 9.9, 0), (5.6 * math.cos(a), 13.2, 5.6 * math.sin(a))], .1, 'brass', 4) for a in (0, 2.1, 4.2)] + [tube([(2.2, 10.4, 2.6), (2.3, 6.6, 2.8)], .06, 'brass', 4), ball((2.3, 6.3, 2.8), .32, 'brass', 7, 5), tube([(-5.2, .35, -1.5), (-8, .3, -3), (-12, .3, -9), (-14, .3, -18)], .28, 'black', 6)]


def vent(): return [join([rbox((0, .22, s * 4.75), (12.4, .44, 1.3), .14, 'steel') for s in (-1, 1)] + [rbox((s * 5.65, .22, 0), (1.3, .44, 8.4), .14, 'steel') for s in (-1, 1)])] + [lathe([(.42, .32), (.52, .28), (.55, 0)], 'steel', 8, 'y', (sx * 5.65, 0, sz * 4.75)) for sx in (-1, 1) for sz in (-1, 1)] + [bx((s * 5.02, -.7, 0), (.05, 1.5, 8.3), 'steel') for s in (-1, 1)] + [bx((0, -.7, s * 4.12), (10.1, 1.5, .05), 'steel') for s in (-1, 1)]


def ventcover():
    out = [rbox((0, .28, s * 4.35), (12, .46, 1.1), .15, 'steel') for s in (-1, 1)] + [rbox((s * 5.45, .28, 0), (1.1, .46, 7.8), .15, 'steel') for s in (-1, 1)]; out = [join(out)] + [rbox((0, .30, -3.15 + k * .9), (10.2, .62, .16), .05, 'steel', M=rot('x', .75)) for k in range(8)] + [bx((x, .20, 0), (.3, .2, 7.8), 'steel') for x in (-2.6, 2.6)] + [bx((0, .03, 0), (10, .02, 7.6), 'dark', skip=('-y',))]
    return out + [lathe([(.46, .30), (.54, .10), (.50, 0)], 'dark', 7, 'y', (sx * 5.45, 0, sz * 4.35)) for sx in (-1, 1) for sz in (-1, 1)]


def tub():      # open towards +Y, 6 high, full of slime
    P_ = (.55, .26, .78); out = [col(lathe([(0, 0), (0, 3.9), (.35, 4.25), (.8, 4.3), (.85, 4.12), (4.6, 4.45), (4.7, 4.72), (4.95, 4.75), (5.0, 4.5), (5.35, 4.5), (5.4, 4.65), (5.6, 4.65), (5.65, 4.5), (6.0, 4.45), (6.05, 4.2), (5.0, 4.1), (4.4, 4.1)], 'plas', 32, 'y', angle=45), P_)]; f = Field((-5, 5), (3.6, 7.4), (-5, 5), .16); s = f.Y - 5.4 - .55 * wob(f.X, 0 * f.Y, f.Z, .5) - .8 * np.exp(-((f.X + 1.5) ** 2 + f.Z ** 2) / 8); out.append(solid(f, smax(np.sqrt(f.X ** 2 + f.Z ** 2) - 4.15, s, .5), 'slime', 320, sym=False, longest=0, hard=70))
    for k in range(16): a, b = k / 16 * TAU, (k + 1) / 16 * TAU; r = 4.33; out.append(col(grid_part([[(r * math.cos(t), 1.4, r * math.sin(t)) for t in (b, a)], [((r + .22) * math.cos(t), 4.1, (r + .22) * math.sin(t)) for t in (b, a)]], 'card'), YE if k % 4 < 2 else (.36, .84, .20)))
    return out


def lid(): return [col(lathe([(0, 4.6), (.04, 4.95), (.25, 5.05), (.9, 5.05), (1.05, 4.9), (1.1, 4.3), (.95, 4.1), (.95, 0)], 'plas', 32, 'y', angle=40), (.55, .26, .78)), col(lathe([(1.0, 3.2), (1.02, 3.1), (1.02, 0)], 'card', 24, 'y'), YE)] + [col(bx((5.05 * math.cos(a), .55, 5.05 * math.sin(a)), (.14, .8, .22), 'plas', rot('y', -a)), (.47, .20, .70)) for a in np.arange(24) / 24 * TAU]


# ------------------------------------------------------------------ books
def halfbook():      # 15 x 19 half of an open picture book: spine edge at x = 0, printed side on y = 0
    f = Field((-.3, 15.4), (-1.05, .05), (-9.8, 9.8), .13); cover = smax(f.look(fillet([(-.1, -9.75), (15.1, -9.75, .5), (15.1, 9.75, .5), (-.1, 9.75)], .1), f.X, f.Z), np.abs(f.Y + .78) - .12, .1); out = [col(solid(f, cover, 'plas', 240, longest=8), (.74, .16, .13))]
    rows = [-.66, -.55, -.55, -.44, -.44, -.33, -.33, -.22, -.22, -.11, -.11, -.012]
    for a, b, k in ((((0, 9.2), (14.7, 9.2)), 0, 0), (((14.7, 9.2), (14.7, -9.2)), 0, 0), (((14.7, -9.2), (0, -9.2)), 0, 0)):
        p0, p1 = a; q = grid_part([[(p0[0] - .05 * (j % 4 == 0), y, p0[1]), (p1[0], y, p1[1])] for j, y in enumerate(rows)], 'page'); n = np.cross(q.V[q.F[0][1]] - q.V[q.F[0][0]], q.V[q.F[0][2]] - q.V[q.F[0][0]]); m = np.array([(p0[0] + p1[0]) / 2 - 7, 0, (p0[1] + p1[1]) / 2])
        if n @ m < 0: q = grid_part([[(p0[0] - .05 * (j % 4 == 0), y, p0[1]), (p1[0], y, p1[1])] for j, y in enumerate(rows)], 'page', flip=True)
        q.lit = .5; out.append(facet(q, lambda x, y, z: np.array((.96, .93, .85)) * (1 if int((y + .66) / .11) % 2 else .80)))
    return out + [bx((7.35, -.03, 0), (14.7, .03, 18.4), 'page', skip=('-y', '-x', '+x', '-z', '+z'))]


def spine(): return [col(lathe([(-9.75, .4), (-9.75, .85), (9.75, .85), (9.75, .4)], 'plas', 12, 'z', a0=PI, a1=TAU), (.70, .13, .11))] + [lathe([(s * 9.3 - .3, .1), (s * 9.3 - .3, .55), (s * 9.3 + .3, .55), (s * 9.3 + .3, .1)], 'card', 8, 'z', (0, .25, 0)) for s in (-1, 1)]


def boardbook():      # closed board book, 13 x 18.5 x 1.1, spine at -X; the printed cover comes from the game
    out = []; O = [(-6.4, -9.2, .2), (6.5, -9.2, .9), (6.5, 9.2, .9), (-6.4, 9.2, .2)]
    for k, (y, h, g, c) in enumerate(((.13, .11, 0, (.20, .55, .27)), (.36, .10, .22, (.95, .92, .84)), (.57, .10, .22, (.93, .89, .80)), (.78, .10, .22, (.95, .92, .84)), (.985, .115, 0, (.20, .55, .27)))):
        f = Field((-6.8, 6.8), (y - .25, y + .25), (-9.5, 9.5), .1); P = [(q[0] - g * np.sign(q[0]), q[1] - g * np.sign(q[1]), q[2]) for q in O]; out.append(col(solid(f, smax(f.look(fillet(P, .2), f.X, f.Z), np.abs(f.Y - y) - h, .06), 'card', 90, longest=0), c)); out[-1].lit = .3
    return [out[-1]] + out[:-1] + [col(rbox((-6.45, .56, 0), (.75, 1.16, 18.55), .3, 'plas'), (.12, .40, .18))]


# ------------------------------------------------------------------ soft toys
def teddy():      # sits on y = 0, faces +Z, 34 high
    f = Field((-14.2, 14.2), (-.2, 35.2), (-9.4, 15.6), .27); A = np.abs(f.X); g = lambda c, r, sc: (np.sqrt(((A - c[0]) / sc[0]) ** 2 + ((f.Y - c[1]) / sc[1]) ** 2 + ((f.Z - c[2]) / sc[2]) ** 2) - r) * min(sc)
    class B: pass
    m = B(); m.X, m.Y, m.Z = A, f.Y, f.Z; d = smin(f.ball((0, 10.2, 0), 9.2, (.98, 1.08, .90)), f.ball((0, 6.5, .5), 8.6, (1.05, .85, .95)), 1.5); head = smin(f.ball((0, 25.2, .6), 7.8, (1.08, .95, .94)), g((3.6, 23.2, 3.2), 4.0, (1, .9, 1)), 1.5); head = smin(head, f.ball((0, 23.2, 6.3), 3.6, (1.15, .86, .92)), .9)
    ear = smax(g((6.6, 31.0, -.3), 3.3, (1, 1, .55)), -g((6.8, 31.1, 2.1), 2.3, (1, 1, .75)), .5); d = smin(smin(d, head, 1.2), ear, .5); d = smin(d, smin(cap(m, (7.6, 17.0, .8), (10.6, 11.6, 4.6), 2.7, 2.9), g((10.9, 10.4, 5.6), 3.1, (.95, 1.05, 1)), .8), .45); leg = smin(cap(m, (5.0, 4.4, 2), (7.2, 3.9, 10.5), 4.1, 3.5), g((7.4, 4.7, 12.0), 4.0, (.92, 1.12, .62)), .7); d = smin(d, leg, .5)
    d = smax(d, -f.Y, .3)
    def tc(x, y, z):
        a = np.abs(x); c = mix((.50, .30, .15), (.66, .43, .24), .5 + .5 * wob(x, y, z, .7)); L = (.88, .73, .54); e = lambda q, r: 1 - np.sqrt((((np.stack([a, y, z]) - np.array(q)[:, None]) / np.array(r)[:, None]) ** 2).sum(0))
        c = lay(c, L, step(-.02, .10, e((0, 9.6, 8.6), (5.6, 6.6, 4.2)))); c = lay(c, L, step(-.02, .10, e((0, 23.1, 8.4), (3.7, 3.1, 3.2)))); c = lay(c, L, step(-.02, .10, e((6.8, 31.1, 1.6), (2.4, 2.4, 1.9)))); c = lay(c, L, step(0, .10, e((7.5, 4.7, 15.0), (3.0, 3.8, 2.2)))); return lay(c, L, step(0, .10, e((10.8, 9.2, 8.4), (2.2, 2.3, 2.4))))
    p = cut_base(solid(f, d, 'fur', 2700, sym=False, longest=3.2).tint(tc), .05); out = [p, fuzz(p, 1100, 1.15)]; out += [ball((s * 2.95, 26.7, 7.25), .98, 'eye', 12, 8, (1, 1, .7)) for s in (-1, 1)] + [ball((0, 24.55, 9.35), 1, 'thread', 12, 7, (1.45, .95, .75))]; out[-1].mat = 'black'
    out += [tube([(0, 23.8, 9.75), (0, 22.4, 9.62)], .13, 'thread', 4)] + [tube([(0, 22.45, 9.62), (s * .9, 21.85, 9.35), (s * 1.9, 22.0, 8.75)], .13, 'thread', 4) for s in (-1, 1)] + [tube([(s * (2.2 + 1.5 * t), 28.4 + .45 * (1 - (2 * t - 1) ** 2), 7.0 - .35 * t) for t in (0, .33, .66, 1)], .11, 'thread', 4) for s in (-1, 1)]
    out += [tube([(6.7 * math.cos(t), 17.9 + .5 * math.sin(t), 6.3 * math.sin(t) + .3) for t in np.linspace(0, TAU, 25)[:-1]], .85, 'satin', 7, True)] + [q.moved(rot('x', PI / 2 - .35) @ np.diag([1.5, 1.5, 1.5]), (0, 17.2, 7.0)) for q in bow(2.0, .95, 3.4)]
    out += [tube([(s * 7.4 + q[0], 4.7 + q[1], 14.62), (s * 7.4 + q[0] * .6, 4.7 + q[1] * .6, 14.7)], .10, 'thread', 3) for s in (-1, 1) for q in ((2.0 * math.cos(t), 2.7 * math.sin(t)) for t in np.arange(10) / 10 * TAU)]
    return out + [rbox((3.9, 9.4, 8.2), (2.9, 2.6, .24), .1, 'satin', M=rot('y', .42) @ rot('z', .2)).tint(lambda x, y, z: np.tile((.22, .43, .72), (len(x), 1)))]


GI, DK, CR = (.90, .56, .25), (.60, .27, .08), (.98, .91, .81)
def cat():      # curled up asleep around the origin, 32 across; the tail is separate (it starts at x = 15.5, z = 7)
    f = Field((-17, 18), (-.2, 14), (-17, 17.5), .30); d = None
    for t in np.linspace(0, 1, 12): a = .30 - t * 4.75; r = np.interp(t, [0, .2, .5, .8, 1], [6.9, 7.5, 7.3, 6.6, 5.0]); q = f.ball((8.2 * math.cos(a), .82 * r - .2, 8.2 * math.sin(a)), r, (1, .82, 1)); d = q if d is None else smin(d, q, 2.4)
    d = smin(d, f.ball((9.6, 5.0, 4.6), 6.4, (1, .84, 1.05)), 1.0); d = smin(d, f.ball((0, 2.6, 0), 4, (1.4, .8, 1.4)), 2); hind = smin(cap(f, (12.6, 1.9, 9.2), (9.2, 1.6, 13.6), 2.1, 1.7), f.ball((8.6, 1.6, 14.2), 1.9, (1.1, .85, 1.2)), .8); d = smin(d, hind, .8)
    for a, b in (((-6.5, 2.4, 9), (-.6, 1.7, 15.2)), ((-3, 2.4, 8), (4.2, 1.6, 15.6))): d = smin(d, smin(cap(f, a, b, 2.3, 1.7), f.ball((b[0] + .6, 1.6, b[2] + .5), 1.95, (1.15, .85, 1.15)), .6), .6)
    d = smax(d, -f.Y, .2)
    def tc(x, y, z):
        a = np.arctan2(z, x); r = np.hypot(x, z); s = np.sin(a * 10.5 + .9 * np.sin(r * .45) + .5 * wob(x, y, z, .5)); c = mix(GI, (.95, .66, .34), .5 + .5 * wob(x, y, z, .8)); c = lay(c, DK, .85 * step(.25, .70, s) * step(2.2, 5.5, y) * step(2.5, 5.5, r)); c = lay(c, DK, .75 * step(10.4, 11.6, y) * step(.9, .3, np.abs(r - 8.4))); return lay(c, CR, step(3.2, 1.2, y + .3 * wob(x, y, z, 1.3)))
    b = cut_base(solid(f, d, 'fur', 2300, sym=False, longest=3.6).tint(tc), .05); out = [b, fuzz(b, 1100, 1.05)]
    # head
    h = Field((-7, 7), (-5.4, 8.2), (-6, 7), .17); A = np.abs(h.X); g = lambda c, r, sc=(1, 1, 1): (np.sqrt(((A - c[0]) / sc[0]) ** 2 + ((h.Y - c[1]) / sc[1]) ** 2 + ((h.Z - c[2]) / sc[2]) ** 2) - r) * min(sc); hd = smin(h.ball((0, 0, 0), 5.2, (1.14, .90, 1)), g((3.4, -1.6, 1.6), 2.7), 1.2); hd = smin(hd, g((1.15, -1.75, 4.2), 1.75, (1, .85, 1)), .5); hd = smin(hd, h.ball((0, -2.9, 3.6), 1.5), .5); hd = smin(hd, h.ball((0, -.2, 4.4), 1.3), .8)
    tri = [(1.3, 2.4), (5.3, 1.4), (5.0, 7.6)]; ear = smax(h.look(fillet(tri, .45), A, h.Y), np.abs(h.Z + .5 + .10 * (h.Y - 3)) - .75, .5); ear = smax(ear, -smax(h.look(fillet([(2.3, 2.8), (4.7, 2.2), (4.75, 6.4)], .3), A, h.Y), -(h.Z + .25), .2), .3); hd = smin(hd, ear, .7)
    def th(x, y, z):
        a = np.abs(x); c = np.tile(GI, (len(x), 1)); m = np.maximum(step(.62, .38, a), np.maximum(step(.55, .3, np.abs(a - 1.75 - .12 * (y - 2))), step(.5, .3, np.abs(a - 3.1)) * (z < 2.5))) * step(1.7, 2.3, y) * (y < 5.2); m = np.maximum(m, step(.3, .7, np.sin(y * 3.2 + 1)) * step(4.1, 4.6, a) * (y < 1.6)); m = np.maximum(m, step(.2, .7, np.sin(y * 1.9 + z * 1.2)) * (z < -1.5) * (y < 3.5)); c = lay(c, DK, .85 * m)
        c = lay(c, CR, step(-.3, -.9, y + .25 * (a - 2)) * step(1.2, 2.6, z)); c = lay(c, (.95, .66, .60), (y > 2.5) * (z > -.85) * step(.05, .35, np.minimum(a - 1.9 - .5 * (y - 2.4) * .85, 5.0 - a)) * (z < 1.6) * (a > 2.2)); return lay(c, CR, .6 * step(1.35, 1.0, np.hypot(a - 2.2, y - .5)) * (z > 2.5))
    p = solid(h, hd, 'fur', 1500, sym=False, longest=1.5).tint(th); M = rot('y', .16) @ rot('x', -.22) @ rot('z', .10); T = lambda q: q.moved(M, (3.4, 7.2, 11.0)); zz = lambda x, y: 5.2 * math.sqrt(max(0, 1 - (x / 5.93) ** 2 - (y / 4.68) ** 2)) + .06
    q = [p, fuzz(p, 420, .75, where=lambda x, y, z: (z < 4.4) | (y > 1.5))] + [tube([(s * (2.35 + 1.15 * t), y, zz(2.35 + 1.15 * t, y)) for t in np.linspace(-1, 1, 7) for y in (.55 - .55 * (1 - t * t),)], .15, 'thread', 5) for s in (-1, 1)] + [tube([(s * 3.45, .55, zz(3.45, .55)), (s * 4.0, .85, zz(4.0, .85) + .05)], [.14, .05], 'thread', 4) for s in (-1, 1)]
    q += [col(ball((0, -.62, 5.75), 1, 'plas', 9, 6, (.72, .46, .40)), (.88, .45, .47)), tube([(0, -.95, 6.02), (0, -1.55, 6.05)], .09, 'thread', 4)] + [tube([(0, -1.55, 6.05), (s * .6, -2.0, 5.98), (s * 1.25, -1.85, 5.85)], .09, 'thread', 4) for s in (-1, 1)] + [col(tube([(s * 2.0, -1.5 - .35 * k, 5.5), (s * 5.0, -1.2 - .8 * k, 5.4), (s * 7.6, -1.5 - 1.25 * k, 4.6)], [.07, .05, .025], 'plas', 3), WH) for s in (-1, 1) for k in (0, 1, 2)]
    return out + [T(k) for k in q] + [tube([(x + dx, 1.9, z + 2.05), (x + dx, 1.0, z + 2.3)], .09, 'thread', 3) for x, z in ((0, 15.7), (4.8, 16.1)) for dx in (-.65, .65)]


def tail(L, r0, r1, phase, tip):      # along +X from the origin
    P = []; n = int(L / .95)
    for i in range(n + 1): t = i / n; r = r0 + (r1 - r0) * t; r *= math.sqrt(max(.0, (1 - t) / .16)) if tip and t > .84 else 1; P.append((t * L, r))
    p = lathe(([(-.9, 0), (-.7, r0 * .7)] if phase else [(-1.2, 0)]) + P, 'fur', 12, 'x'); p = p.tint(lambda x, y, z: lay(mix(GI, (.95, .66, .34), .5 + .5 * wob(x, y, z, .9)), DK, .9 * step(.1, .55, np.sin((x + phase) * 1.12))));
    if tip: C = p.C.reshape(-1, 3); x = p.V[p.F].reshape(-1, 3)[:, 0]; p.C = lay(C, CR, step(L - 2.8, L - 1.6, x)).reshape(-1, 3, 3)
    return [p, fuzz(p, int(L * 22), .95)]


def slipper():      # bunny slipper along X, 25 long, nose at +X
    f = Field((-12.8, 13.2), (-.2, 13.6), (-6.4, 6.4), .2); A = np.abs(f.Z); g = lambda c, r, sc=(1, 1, 1): (np.sqrt(((f.X - c[0]) / sc[0]) ** 2 + ((f.Y - c[1]) / sc[1]) ** 2 + ((A - c[2]) / sc[2]) ** 2) - r) * min(sc); d = smin(f.ball((-3, 3.3, 0), 4.6, (1.95, .92, 1.02)), f.ball((6, 3.4, 0), 5, (1.15, .84, 1.06)), 2.0); d = smax(d, -f.ball((-5.2, 7.0, 0), 4.0, (1.45, 1.05, .82)), .6); d = smin(d, f.ball((8.6, 5.0, 0), 3.8, (1, .98, 1.06)), 1.0); d = smin(d, g((11.3, 4.3, 1.0), 1.35), .5)
    class B: pass
    m = B(); m.X, m.Y, m.Z = f.X, f.Y, A; ear = np.maximum(smin(cap(m, (7.6, 8.0, 1.5), (4.6, 10.8, 2.6), 1.15, 1.5), cap(m, (4.6, 10.8, 2.6), (.6, 11.6, 3.6), 1.5, .9), .4), -9); d = smin(d, ear, .5); d = smax(d, .0 - f.Y, .3)
    def tc(x, y, z):
        c = mix((.90, .52, .66), (.97, .66, .77), .5 + .5 * wob(x, y, z, .7)); a = np.abs(z); c = lay(c, (.99, .95, .95), step(0, .12, 1 - np.sqrt(((x - 10.5) / 3.9) ** 2 + ((y - 4.6) / 3.6) ** 2 + (z / 3.9) ** 2))); c = lay(c, (.99, .88, .91), (y > 8.6) * step(.65, .35, np.abs(a - 1.5 - (7.6 - x) * .33)) * (x > .8) * step(0, .5, y - 9.4 - (7 - x) * .22)); c = lay(c, (.46, .20, .32), step(.5, 1.0, np.minimum(6.0 - y, 1.0 * (1 - np.hypot((x + 5.2) / 5.3, z / 3.1)) * 4 + .5)) * (y > 1) * (np.hypot((x + 5.2) / 5.3, z / 3.0) < 1)); return lay(c, (.80, .74, .70), step(.55, .3, y))
    p = cut_base(solid(f, d, 'fur', 1700, longest=3).tint(tc), .05); rim = tube([(-5.0 + 4.9 * math.cos(t), 6.0 + .55 * math.cos(t), 3.2 * math.sin(t)) for t in np.linspace(0, TAU, 25)[:-1]], .95, 'fur', 8, True).tint(lambda x, y, z: mix((.94, .90, .90), (1, .98, .97), .5 + .5 * wob(x, y, z, 2)))
    return [p, rim, fuzz(rim, 420, .55, .2, 1.08), fuzz(p, 650, .7, where=lambda x, y, z: (y > .8) & ~((np.hypot((x + 5.2) / 5.6, z / 3.3) < 1) & (y < 7)))] + [ball((11.55, 6.5, s * 1.65), .52, 'eye', 9, 6) for s in (-1, 1)] + [col(ball((12.55, 5.0, 0), 1, 'plas', 9, 6, (.42, .42, .60)), (.96, .40, .55))] + [tube([(12.6, 4.6, 0), (12.62, 4.1, 0), (12.45, 3.8, s * .55), (12.1, 3.9, s * 1.05)], .09, 'thread', 4) for s in (-1, 1)]


def sock():      # child's sock lying flat, 10 long
    P = [(-5.2, 0), (-4.7, 0), (-3.7, .05), (-2.7, 0), (-1.7, -.05), (-.7, -.1), (.3, -.1), (1.4, .05), (2.4, .4), (3.1, 1.1), (3.4, 2.0), (3.5, 2.9), (3.45, 3.8), (3.4, 4.5)]; R = [1.55, 1.66, 1.6, 1.55, 1.55, 1.6, 1.7, 1.85, 1.95, 1.85, 1.65, 1.6, 1.45, .7]; p = tube([(x, 0, z) for x, z in P], R, 'fur', 12)      # one ring per stripe
    ring = lambda x, y, z: int(np.argmin([math.hypot(x - (a[0] + b[0]) / 2, z - (a[1] + b[1]) / 2) for a, b in zip(P, P[1:])])); facet(p, lambda x, y, z: (.24, .42, .70) if (k := ring(x, y, z)) < 1 or k == 8 or k > 10 else [(.96, .92, .86), (.85, .28, .40)][k % 2]); return [p.moved(np.diag([1, .42, 1]), (.6, .66, -1.2))]


# ------------------------------------------------------------------ dinosaurs, along X, front +X
def longneck():
    f = Field((-25, 20), (-.2, 30), (-6.6, 7.4), .29); A = np.abs(f.Z)
    class B: pass
    m = B(); m.X, m.Y, m.Z = f.X, f.Y, A; d = smin(f.ball((-.3, 9.4, 0), 5.9, (1.5, 1, .90)), chain(f, [(4.5, 11.0, 0, 4.0), (9.2, 15.4, 0, 2.7), (12.0, 21.2, 0, 1.95), (13.7, 26.3, 0, 1.6)], 1.2), 2.2); d = smin(d, chain(f, [(-5.5, 9.4, 0, 4.2), (-12.5, 7.0, .2, 2.6), (-18.5, 3.8, 1.8, 1.45), (-24.0, 1.1, 5, .55)], 1.2), 2.2); hd = smin(cap(f, (13.6, 27.1, 0), (17.3, 26.7, 0), 1.85, 1.30), f.ball((14.5, 28.0, 0), 1.6), .6); d = smin(d, hd, .7); d = smax(d, -np.maximum(np.maximum(np.abs(f.Y - 26.35 - .05 * (f.X - 16)) - .09, 15.9 - f.X), A - 9), .08)
    for x, r, q in ((4.9, 2.4, .5), (-5.2, 2.8, .3)): leg = smin(cap(m, (x, 7.8, 3.2), (x + q, 2.0, 3.6), r + .5, r - .45), f.X * 0 + 9, .1); leg = smin(leg, (np.sqrt(((f.X - x - q - .3) / 1.15) ** 2 + ((f.Y - .9) / .62) ** 2 + (A - 3.6) ** 2) - 2.25) * .62, .6); d = smin(d, leg, 1.1)
    body = d; d = smax(d, -f.Y, .2)
    def tc(x, y, z):
        c = mix((.17, .47, .21), (.33, .66, .31), .5 + .55 * wob(x, y, z, .55)); back = step(9.5, 14, y) * (x < 8) * (x > -12); c = lay(c, (.10, .33, .17), .75 * back * step(.0, .3, np.sin(x * 1.05 + 1.5 * np.sin(z * .5)))); c = lay(c, (.10, .33, .17), .7 * (x > 8) * step(.3, .6, np.sin(y * 1.25)) * step(1, -.6, x - np.interp(y, [15, 21, 26], [9.2, 12, 13.7])))
        c = lay(c, (.86, .88, .55), .85 * step(7.6, 4.8, y + .06 * x * x * .15) * (np.abs(x) < 9) * step(4.4, 2.8, np.abs(z)) * (y > 2.5)); return lay(c, (.86, .88, .55), .8 * (x > 8.5) * (y < 26) * step(.5, 1.5, x - np.interp(y, [12, 15, 21, 26], [6.8, 9.6, 12.2, 13.9])))
    p = cut_base(solid(f, d, 'dino', 2900, sym=False, longest=3).tint(tc), .05); out = [p]
    for x in np.linspace(-14, 5.5, 9): y = top(f, body, x, .2 if x < -8 else 0); s = .75 + .55 * math.exp(-((x + 2) / 6) ** 2); out.append(col(lathe([(-.4, .95 * s), (.5 * s, .72 * s), (1.9 * s, .08), (1.92 * s, 0)], 'dino', 6, 'y').moved(np.diag([1, 1, .5]), (x, y, .2 if x < -8 else 0)), YE))
    for s in (-1, 1): out += [col(ball((15.4, 28.0, s * 1.32), .62, 'plas', 10, 7, (1, 1, .6)), (.98, .95, .82)), ball((15.62, 28.05, s * 1.58), .33, 'eye', 8, 5, (1, 1, .6)), ball((18.3, 27.25, s * .55), .15, 'thread', 5, 4)] + [col(ball((x + q, .55, s * (3.6 + z)), 1, 'plas', 6, 4, (.42, .42, .36)), (.92, .88, .70)) for x in (5.2 + 2.3, -5.2 + 2.2 + .4) for q, z in ((.2, 0), (-.25, 1.25), (-.25, -1.25))]
    return out


def trex():
    f = Field((-23, 15), (-.2, 23), (-7.4, 7.4), .25); A = np.abs(f.Z)
    class B: pass
    m = B(); m.X, m.Y, m.Z = f.X, f.Y, A; d = smin(cap(f, (-2.2, 10.4, 0), (3.6, 13.2, 0), 4.9, 3.6), cap(f, (4.2, 14.4, 0), (6.6, 17.6, 0), 3.2, 2.6), 1.8); d = smin(d, chain(f, [(-4.6, 10.0, 0, 4.3), (-11, 7.9, 0, 2.7), (-17, 5.0, 1, 1.5), (-22, 2.4, 3, .5)], 1.2), 2)
    P = [(4.2, 15.8, 1), (4.9, 20.0, 1), (7.4, 21.3, .8), (9.2, 20.7, .5), (12.6, 19.6, .8), (13.6, 18.0, .6), (13.0, 17.0, .4), (8.8, 16.7, .4), (8.0, 15.9, .5), (12.1, 13.9, .4), (12.0, 12.9, .4), (10.4, 12.6, .6), (6.2, 13.9, 1)]; w = 2.65 - .13 * np.clip(f.X - 6.5, 0, 9); d = smin(d, smax(f.look(fillet(P, .4), f.X, f.Y), np.abs(f.Z) - w, 1.0), .8); d = smin(d, (np.sqrt((f.X - 8.3) ** 2 + ((f.Y - 20.7) / .7) ** 2 + ((A - 1.7) / .8) ** 2) - .95) * .7, .5)
    th = (np.sqrt(((f.X + .9) / 1.05) ** 2 + ((f.Y - 7.8) / 1.2) ** 2 + ((A - 3.4) / .68) ** 2) - 3.7) * .68; leg = smin(th, chain(m, [(-1.6, 5.4, 3.7, 2.0), (-2.2, 3.6, 3.8, 1.35), (-.3, 1.2, 3.8, 1.15)], .5), .8)
    for q in (-1.35, 0, 1.35): leg = smin(leg, cap(m, (-.4, .95, 3.8 + .3 * q), (2.9 - .3 * abs(q), .55, 3.8 + q), 1.0, .62), .4)
    d = smin(d, leg, .9); arm = smin(cap(m, (4.6, 12.2, 2.7), (6.6, 10.9, 3.4), 1.0, .72), cap(m, (6.6, 10.9, 3.4), (8.0, 11.7, 3.2), .70, .55), .4); d = smin(d, arm, .5); body = d; d = smax(d, -f.Y, .2)
    def tc(x, y, z):
        c = mix((.74, .27, .11), (.92, .46, .20), .5 + .55 * wob(x, y, z, .6)); ax = np.interp(x, [-22, -11, -2, 4, 7], [2.4, 7.9, 10.6, 13.6, 18.5]); c = lay(c, (.40, .12, .07), .85 * step(.15, .55, np.sin(x * 1.25 + .8 * np.sin(y * .7))) * step(-.5, 1.8, y - ax) * (x < 7.5)); c = lay(c, (.98, .84, .58), .9 * step(-.8, -2.6, y - ax) * step(3.4, 2.2, np.abs(z)) * (x < 6.8) * (x > -13) * (y > 4)); c = lay(c, (.98, .84, .58), .85 * (x > 6) * step(14.6, 13.6, y))
        k = np.interp(x, [8, 13], [16.75, 17.1]); lo = np.interp(x, [8, 12.1], [15.9, 13.95]); return lay(c, (.62, .10, .12), (x > 7.6) * (x < 13.4) * (y < k + .12) * (y > lo - .10) * step(2.25, 1.9, np.abs(z)))
    p = cut_base(solid(f, d, 'dino', 3100, sym=False, longest=2.6).tint(tc), .05); out = [p]; iv = (.99, .96, .86)
    for s in (-1, 1):
        for k in range(6): x = 8.9 + k * .78; z = s * (2.65 - .13 * (x - 6.5) - .55); out.append(col(lathe([(0, 0), (.05, .02), (.85 + .25 * (k % 2), .27)], 'plas', 5, 'y').moved(t=(x, 16.1 - .1 * (k % 2) + .06 * k, z)), iv))
        for k in range(4): x = 9.3 + k * .78; z = s * (2.65 - .13 * (x - 6.5) - .6); y = 15.2 - (x - 9.3) * .50; out.append(col(lathe([(-.3, .24), (.62, .02), (.65, 0)], 'plas', 5, 'y', (x, y, z)), iv))
        out += [col(ball((9.0, 19.7, s * 2.05), .72, 'plas', 10, 7, (1, 1, .55)), YE), ball((9.25, 19.72, s * 2.38), .36, 'eye', 8, 5, (.7, 1, .5)), ball((13.0, 18.9, s * .7), .20, 'thread', 5, 4)] + [col(lathe([(0, .5), (.7, .25), (1.15, .04), (1.17, 0)], 'plas', 6, 'x').moved(rot('z', -.3), (3.0 - .3 * abs(q), .58, s * (3.8 + q))), iv) for q in (-1.35, 0, 1.35)] + [col(lathe([(0, .26), (.75, .03), (.76, 0)], 'plas', 5, 'x').moved(rot('z', .2), (8.2, 11.8 + dy, s * (3.2 + dy))), iv) for dy in (-.3, .3)]
    for x in np.linspace(-15, 3.5, 9): y = top(f, body, x, .5 if x < -13 else 0); s = .7 + .4 * math.exp(-((x + 1) / 6) ** 2); out.append(col(lathe([(-.4, .8 * s), (1.5 * s, .06), (1.52 * s, 0)], 'dino', 5, 'y').moved(np.diag([1, 1, .55]), (x, y, .5 if x < -13 else 0)), (.44, .14, .08)))
    return out


# ------------------------------------------------------------------ spinning top, toy chest, doll's house, sheepskin
def spintop():      # tin top on its point; turns about Y
    prof = [(0, 0), (.25, .5), (.6, .85), (1.4, 1.6), (2.8, 3.6), (4.2, 5.7), (4.75, 6.25), (4.95, 6.55), (5.35, 6.55), (5.55, 6.25), (6.0, 5.3), (6.5, 3.9), (6.62, 3.6), (6.95, 2.2), (7.1, 1.3), (7.3, 1.05)]; cs = [RD, YE, BL, WH]
    def c(x, y, z):
        a = (math.atan2(z, x) % TAU) / TAU; r = math.hypot(x, z)
        if y > 4.8 and y < 5.5 and r > 6.2: return (.90, .72, .30)
        if y > 5.5 and r > 3.88: return cs[int(a * 8) % 4]
        if y > 5.5 and r > 3.58: return WH if int(a * 48) % 2 else RD
        if y > 5.5: return cs[int(a * 8 + .5) % 4 if r > 2.18 else 1]
        return cs[int(a * 16) % 2 * 2] if y > 2.6 else (.88, .88, .90)
    p = facet(lathe(prof, 'plas', 48, 'y', angle=40), c); return [p, tube([(6.42 * math.cos(t), 5.15, 6.42 * math.sin(t)) for t in np.linspace(0, TAU, 49)[:-1]], .22, 'brass', 5, True), lathe([(7.2, 1.0), (7.5, .95), (7.7, .5), (10.0, .42)], 'steel', 12, 'y'), tube([(.44 * math.cos(t), 7.6 + t * .19, .44 * math.sin(t)) for t in np.linspace(0, 12, 40)], .10, 'steel', 4), col(lathe([(9.8, .6), (10.0, 1.05), (10.8, 1.35), (11.5, 1.1), (11.8, .5), (11.85, 0)], 'paint', 16, 'y'), RD)]


def rabbit():      # head and shoulders of a plush rabbit, looks towards +Z
    f = Field((-5.6, 5.6), (-5, 17), (-5, 6), .24); A = np.abs(f.X)
    class B: pass
    m = B(); m.X, m.Y, m.Z = A, f.Y, f.Z; g = lambda c, r, sc=(1, 1, 1): (np.sqrt(((A - c[0]) / sc[0]) ** 2 + ((f.Y - c[1]) / sc[1]) ** 2 + ((f.Z - c[2]) / sc[2]) ** 2) - r) * min(sc); d = smin(f.ball((0, 1.5, 0), 4.7, (1, 1, .95)), g((1.0, .3, 4.0), 1.5), .7); d = smin(d, chain(m, [(1.7, 5, -.5, 1.2), (2.6, 10, -1.0, 1.6), (3.6, 15, -.5, .9)], .5), .7); d = smin(d, f.ball((0, -4, 0), 4.2), 1); L = (.97, .74, .76)
    p = solid(f, d, 'fur', 900, longest=2.4).tint(lambda x, y, z: lay(mix((.86, .80, .72), (.96, .92, .86), .5 + .5 * wob(x, y, z, 1)), L, (y > 6.8) * (z > -.3) * step(.9, .5, np.abs(np.abs(x) - 2.0 - (y - 6) * .16)))); return [p, fuzz(p, 380, .9)] + [ball((s * 1.95, 2.6, 4.05), .62, 'eye', 9, 6) for s in (-1, 1)] + [col(ball((0, 1.25, 5.2), 1, 'plas', 8, 5, (.55, .38, .35)), (.92, .45, .52)), tube([(0, 1.0, 5.4), (0, .2, 5.5)], .08, 'thread', 4)]


def chest():      # 60 x 34 x 25 around the origin, front towards +Z, lid open against the wall; the printed panel comes from the game
    bl, cr = (.45, .68, .80), (.95, .92, .85); out = [col(join([bx((0, 17, 11.9), (58.4, 34, 1.0), 'paint'), bx((0, 17, -11.9), (60, 34, 1.2), 'paint'), bx((-29.4, 17, 0), (1.2, 34, 25), 'paint'), bx((29.4, 17, 0), (1.2, 34, 25), 'paint')]), bl)]; out[0].lit = .8; R = lambda c, s, r=.35: col(rbox(c, s, r, 'paint'), cr)
    out += [R((0, 1.6, 12.35), (61.4, 3.2, 1.7), .5), R((0, 32.7, 12.3), (61, 2.6, 1.4)), R((0, 1.6, 0), (62, 3.2, 25), .5), R((0, 34.0, 12.0), (61.6, .7, 2.0), .25)] + [R((s * 28.4, 17, 12.3), (3.4, 29, 1.2)) for s in (-1, 1)] + [R((s * 29.9, 34.0, 0), (1.8, .7, 25), .25) for s in (-1, 1)] + [bx((0, 24.5, 0), (58, .2, 23), 'dark', skip=('-y',))]
    M = rot('x', -.06); out += [col(rbox((0, 47, -12.6), (61, 26, 1.4), .4, 'paint', M=M), bl)]; out[-1].lit = .7; out += [] + [col(rbox((0, 47 + s * 12, -11.7 + (0 if s < 0 else -.8)), (61, 2.4, .7), .25, 'paint', M=M), cr) for s in (-1, 1)] + [col(rbox((s * 29.2, 47, -11.9), (2.4, 25, .7), .25, 'paint', M=M), cr) for s in (-1, 1)]
    out += [p for x in (-29.6, 29.6) for p in (rbox((x, 31.8, 12.9), (3.6, 4.2, .35), .12, 'brass'), rbox((x, 2.2, 13.2), (3.6, 4.2, .35), .12, 'brass'))] + [tube([(-3.2, 31.6, 13.1), (-3.2, 30.0, 14.0), (3.2, 30.0, 14.0), (3.2, 31.6, 13.1)], .4, 'brass', 6, round_=1.2)]
    b = facet(ball((-16, 35.5, 2.5), 7, 'plas', 24, 14), lambda x, y, z: [RD, WH, YE, WH, BL, WH][int((math.atan2(z - 2.5, x + 16) % TAU) / TAU * 6)] if y < 41.6 else WH); out += [b.moved(rot('z', .0))] + [p.moved(rot('y', -.2), (13, 38, 3.5)) for p in rabbit()]
    out += [p.moved(rot('z', -.45) @ rot('x', .12), (1, 25, 0)) for p in (lathe([(0, .9), (14, 1.0), (24, 1.6), (26, 1.5), (26.8, .8), (27, 0)], 'beechy', 12, 'y'),)] + [col(rbox((x, y, z), (6, 6, 6), .5, 'paint', M=rot('y', a) @ rot('z', t)), c) for x, y, z, a, t, c in ((24, 32, 4, .5, .3, YE), (-4.5, 31.5, 6, .3, .2, GN), (-25, 31, -4, .8, .4, OR), (4, 31, -5, 1, .2, VI))]
    return out + [p.moved(rot('z', .35) @ rot('x', -.2), (23.5, 32, -5)) for p in (col(lathe([(0, 4.2), (6, 4.2)], 'paint', 20, 'y'), RD), lathe([(6, 4.4), (6.2, 4.5), (7, 4.5), (7.1, 4.2)], 'brass', 20, 'y'), lathe([(6.8, 4.25), (6.85, 0)], 'card', 20, 'y'))]


def dollhouse():      # 35 wide, 46 to the eaves, front at z = 14
    W, D, H = 17.5, 14., 46.; wall = (.96, .86, .78); out = [col(bx((0, H / 2, -.2), (35, H, 27.4), 'paint', skip=('+z',)), wall)]; n = 22; rows = []
    for k in range(n): y = 2.4 + k * (H - 2.4) / n; rows += [[(-W, y, D + .22), (W, y, D + .22)], [(-W, y + (H - 2.4) / n, D - .12), (W, y + (H - 2.4) / n, D - .12)]]
    q = grid_part(rows, 'paint', 20); q = q if np.cross(q.V[q.F[0][1]] - q.V[q.F[0][0]], q.V[q.F[0][2]] - q.V[q.F[0][0]])[2] > 0 else grid_part(rows, 'paint', 20, True); q.lit = .8; out[0].lit = .8; out += [col(q, wall)]; C = lambda c, s, r, k=WH, M=np.eye(3): col(rbox(c, s, r, 'paint', M=M), k); out += [C((0, 1.2, D), (35.6, 2.6, 1.4), .3, (.62, .55, .52)), C((0, 25, D + .3), (35.4, 1.1, .9), .25)] + [C((s * 16.9, 24, D + .15), (1.3, 45, .9), .25) for s in (-1, 1)]
    for x, y in ((-9.6, 33), (8.4, 33), (-9.6, 12.8)):
        w, h = 7.5, 10.8; z = D + .15; out += [bx((x, y, z), (w, h, .3), 'glow', skip=('-z', '-x', '+x', '-y', '+y')).tint(lambda X, Y, Z: mix((1, .78, .48), (1, .92, .70), (Y - y) / h + .5)), C((x, y, z + .35), (.5, h, .4), .1), C((x, y + .6, z + .35), (w, .5, .4), .1), C((x, y + h / 2 + .4, z + .4), (w + 1.8, 1.0, 1.1), .3), C((x, y - h / 2 - .3, z + .6), (w + 1.6, .7, 1.7), .25)] + [C((x + s * (w / 2 + .3), y, z + .3), (.7, h, .7), .15) for s in (-1, 1)] + [C((x + s * (w / 2 + 1.75), y, z + .15), (2.1, h + .4, .5), .15, (.36, .53, .62)) for s in (-1, 1)] + [col(bx((x + s * (w / 2 + 1.75), y + k * 1.5, z + .48), (1.5, .4, .2), 'paint', rot('x', .5)), (.28, .43, .52)) for s in (-1, 1) for k in range(-3, 4)]
        out += [C((x, y - h / 2 - 1.5, z + 1.4), (w + .8, 1.7, 2.0), .3, (.78, .36, .40))] + [ball((x + (k - 3.5) * .95, y - h / 2 - .5 + .3 * (k % 2), z + 1.4 + .4 * (k % 3 - 1)), .72, 'paint', 6, 4).tint(lambda X, Y, Z, c=[(.90, .22, .30), (.30, .55, .24), (.96, .80, .30), (.30, .55, .24)][k % 4]: np.tile(c, (len(X), 1))) for k in range(8)]
    x, z = 8.4, D; out += [C((x, 9.6, z + .2), (9.6, 17.8, 1.0), .3), C((x, 9.2, z + .55), (7.2, 15.6, .8), .15, (.44, .26, .56))] + [C((x + s * 1.75, y, z + 1.0), (2.5, h, .35), .15, (.52, .33, .64)) for s in (-1, 1) for y, h in ((5.2, 5.2), (12.2, 6.4))] + [ball((x + 2.9, 8.6, z + 1.4), .5, 'brass', 9, 6), bx((x, 12.6, z + 1.3), (.9, .9, .3), 'brass'), C((x, 19.4, z + 1.6), (11.4, .9, 4.2), .3), C((x, .9, z + 3), (10, 1.8, 5), .3, (.62, .55, .52)), C((x, .45, z + 5.5), (11.5, .9, 4), .3, (.70, .63, .60))] + [lathe([(16.0, .35), (16.3, .9), (18.0, 1.0), (18.3, .4)], 'glow', 8, 'y', (x - 6.2, 0, z + 1.4)), lathe([(18.2, 1.2), (19.0, .3), (19.1, 0)], 'black', 8, 'y', (x - 6.2, 0, z + 1.4))]
    a = math.atan2(16, 19.5); out += [extr([(-17.4, H - .1), (17.4, H - .1), (0, H + 14.4)], -13.6, 13.7, 'paint', wall)]
    for s in (1, -1): out += [p.moved(np.diag([s, 1., 1]) @ rot('z', -a), (0, H + 15.6, 0)) for p in shingles(26.6, 31, 7, 'paint', (.74, .27, .22))]
    return out + [lathe([(13.6, 2.7), (14.4, 2.7), (14.5, 2.1)], 'paint', 20, 'z', (0, H + 5.6, 0)), lathe([(14.0, 2.2), (14.05, 0)], 'glow', 20, 'z', (0, H + 5.6, 0))]


def sheepskin():      # 17 to the edge, curly wool about 1 high
    rg = np.random.default_rng(8); pts = []
    while len(pts) < 330:
        p = rg.uniform(-20, 20, 2)
        if np.hypot(*p) < 20 and all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 2.4 for q in pts[-9999:]): pts.append(p)
        elif rg.random() < .0004: break
    f = Field((-20.4, 20.4), (-.1, 1.5), (-20.4, 20.4), .17); x, z = f.X[:, 0, :] if f.X.ndim == 3 and f.X.shape[1] else f.X, None; gx = f.ax[0][0] + f.h * np.arange(f.shape[0]); gz = f.ax[2][0] + f.h * np.arange(f.shape[2]); X, Z = np.meshgrid(gx, gz, indexing='ij'); D1 = np.full(X.shape, 9.)
    for k, (a, b) in enumerate(pts): t = rg.uniform(0, PI); u, v = (X - a) * math.cos(t) + (Z - b) * math.sin(t), -(X - a) * math.sin(t) + (Z - b) * math.cos(t); D1 = np.minimum(D1, np.sqrt((u / 1.25) ** 2 + (v / .95) ** 2 + .0))
    dome = np.sqrt(np.clip(1 - (D1 / 1.28) ** 2, 0, 1)); an = np.arctan2(Z, X); R = np.hypot(X, Z); rim = 17 * (1 + .05 * np.sin(an * 5) + .03 * np.sin(an * 9 + 1)) + 1.0; h = (.34 + .66 * dome) * np.sqrt(np.clip((rim + .5 * dome - R) / 1.6, 0, 1)); d = np.maximum((f.Y - h[:, None, :].astype(np.float32)) * .62, -.05 - f.Y); d = np.where(h[:, None, :] <= .001, np.maximum(d, .12), d)
    p = cut_base(solid(f, d, 'wool', 7600, sym=False, longest=0, hard=75).tint(lambda x, y, z: mix((.66, .60, .52), (.99, .97, .92), step(.15, .95, y + .06 * wob(x, y, z, 1.5)))), .03); return [p, fuzz(p, 1500, .62, .22, 1.08, (.90, 1.05))]


PROPS = dict(cone=cone, crayon=crayon, micro=micro, brick1=lambda: brick(4), brick2=lambda: brick(2), puzzle=puzzle, star=star, tree1=lambda: tree(0), tree2=lambda: tree(1), house1=lambda: house(0), house2=lambda: house(1), station=station, signal=signal, loco=loco, logcar=logcar, coach=coach, marblerun=marblerun, lampbase=lampbase, vent=vent, ventcover=ventcover,
             tub=tub, lid=lid, halfbook=halfbook, spine=spine, boardbook=boardbook, teddy=teddy, cat=cat, tail1=lambda: tail(17.5, 2.3, 1.95, 0, False), tail2=lambda: tail(10.5, 1.95, 1.55, 17.5, True), slipper=slipper, sock=sock, longneck=longneck, trex=trex, spintop=spintop, chest=chest, dollhouse=dollhouse, sheepskin=sheepskin)
def lit(fn):      # lamps and window panes are never dark, wherever their corners lie
    def go():
        P = fn(); [setattr(p, 'lit', 1.) for p in P if p.mat == 'glow']; return P
    return go
PROPS = {k: lit(f) for k, f in PROPS.items()}
