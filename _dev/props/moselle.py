"""Crémant Curves: vines, grapes, vine leaves, village houses, church, trees, boat, barrels, fountain, cheese, honey pot, loaf, Riesling pie, corks, corkscrew, napkin. In table units."""
from vh_lib import *
from garden import mix, lay, step, wob, grey, sheet, join, split, paint, cut_base, align, leaves
from gingerbread import col, facet, bx
from toybox import cap, chain, extr
cos, sin = math.cos, math.sin
RNG = np.random.default_rng(31); U = RNG.uniform
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 10 crumb, 12 pastry and crust, 25 pebble in the instance's colour, 26 stone, 28 weathered wood along X, 39 cork)
MAT.update(vleaf=((1, 1, 1), .62, 0, 0, 1), dkleaf=((.15, .25, .07), .95, 0, 0, 0), trunk=((.31, .235, .17), .95, 0, 0, 0), post=((.50, .42, .33), .9, 0, 0, 0), wire=((.62, .64, .66), .5, .5, 0, 0), berry=((.16, .07, .19), .38, 0, .35, 0), gberry=((.76, .78, .36), .32, 0, .45, 0),
           stalk=((.42, .36, .19), .8, 0, 0, 0), bleaf=((1, 1, 1), .58, 0, .12, 1), plast=((.95, .93, .87), .9, 0, 0, 0), sand=((.80, .70, .50), .88, 0, 0, 26), slate=((.33, .36, .41), .55, 0, 0, 0), glass=((.09, .13, .18), .10, 0, 0, 0), frame=((.95, .94, .90), .5, 0, 0, 0), shut=((.2, .4, .3), .6, 0, 0, 0),
           door=((.33, .19, .11), .6, 0, 0, 0), zinc=((.58, .61, .63), .45, .6, 0, 0), brickc=((.62, .32, .22), .9, 0, 0, 0), petal=((.85, .10, .18), .6, 0, 0, 0), leaf=((.24, .42, .14), .8, 0, 0, 0), gold=((.86, .66, .28), .26, 1, 0, 0), iron=((.09, .09, .10), .5, .3, 0, 0), lampy=((1, .86, .58), .4, 0, 0, 0),
           oak=((.55, .36, .20), .7, 0, 0, 36), hoop=((.30, .29, .29), .45, .8, 0, 0), water=((.30, .48, .56), .05, 0, 1, 0), pebb=((1, 1, 1), .82, 0, 0, 25), cork=((.80, .60, .38), .92, 0, 0, 39), stain=((.42, .07, .13), .8, 0, 0, 39), steel=((.80, .82, .84), .20, 1, 0, 0), handle=((.20, .11, .07), .36, 0, .6, 0),
           rind=((.96, .94, .89), .92, 0, 0, 0), paste=((.95, .87, .62), .40, 0, .2, 0), hard=((.93, .77, .36), .46, 0, .15, 0), blue=((.93, .90, .80), .55, 0, .1, 0), cracker=((.88, .70, .42), .8, 0, 0, 12), nut=((.66, .46, .27), .7, 0, 0, 12), pot=((.86, .62, .20), .22, 0, .9, 0), honey=((.86, .48, .05), .06, 0, 1, 0),
           crust=((.60, .33, .13), .74, 0, 0, 12), crumb=((.93, .84, .66), .95, 0, 0, 10), pastry=((.80, .52, .22), .42, 0, .35, 12), filling=((.72, .46, .36), .6, 0, .1, 0), jelly=((.93, .72, .25), .10, 0, .9, 0), porc=((.96, .95, .91), .2, 0, .8, 0), linen=((.94, .92, .87), .95, 0, 0, 0),
           hull=((.96, .96, .94), .3, 0, .6, 0), deck=((.72, .55, .36), .75, 0, 0, 28), navy=((.13, .30, .60), .4, 0, .4, 0), orange=((.93, .38, .08), .5, 0, .2, 0), wood=((.70, .53, .34), .75, 0, 0, 0))


# ------------------------------------------------------------------ vines
def jag(pts, rg):      # dark jagged ridge along X: it closes the row and alone casts the shadow. pts: (x, bottom, top, half width)
    P = [[(x, b, -w * .5), (x, (b + t) * .5, -w), (x, t, 0), (x, (b + t) * .5, w), (x, b, w * .5)] for x, b, t, w in pts]; p = grid_part(P, 'dkleaf', 30); q = grid_part(P, 'dkleaf', 30, True)
    n = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]); c = p.V[p.F].mean(1) - [0, 2, 0]; c[:, 0] = 0; p = p if (n * c).sum() > 0 else q; return facet(p, lambda x, y, z: np.array((.15, .25, .07)) * (.55 + .75 * step(1.2, 2.9, np.array([y]))[0] * rg.uniform(.7, 1.2)))


def vleaves(P, Nn, size, cols, rg, mat='vleaf'):      # three-pointed folded leaves, outward side up; two-sided material
    V, F, N, C = [], [], [], []
    for p, n in zip(P, Nn):
        d = np.asarray(n) * .8 + rg.normal(size=3) * .45 + [0, .25, 0]; d /= np.linalg.norm(d); M = align(d) @ rot('y', rg.uniform(0, TAU)); s = size * rg.uniform(.75, 1.25); o = len(V); g = np.array(cols[rg.integers(len(cols))]) * rg.uniform(.86, 1.14)
        q = np.array([(-.55, .0, 0), (.15, .20, .95), (.30, .02, .30), (1.05, -.12, 0), (.30, .02, -.30), (.15, .20, -.95)]) * s; V += list(q @ M.T + p); m = np.array(n, float) * .55 + d * .6; m /= np.linalg.norm(m)
        for t in ((0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5)): F.append([o + k for k in t]); N.append([m] * 3); C.append([g * k for k in (.72, 1.08, 1.0)])
    q = Part(np.array(V), F, np.array(N), mat); fn = np.cross(q.V[q.F[:, 1]] - q.V[q.F[:, 0]], q.V[q.F[:, 2]] - q.V[q.F[:, 0]]); bad = (fn * q.N[:, 0]).sum(1) < 0; q.F[bad] = q.F[bad][:, ::-1]; q.C = np.clip(np.array(C), 0, 1); q.C[bad] = q.C[bad][:, ::-1]; q.lit = .4; return q


GREENS = [(.38, .58, .17), (.45, .66, .20), (.52, .72, .25), (.35, .53, .18), (.41, .62, .22), (.48, .68, .24), (.64, .72, .24), (.80, .70, .22)]
def vine(seed, red):      # one bay of a trellis along X, 5.4 long: post, four vines, wires
    rg = np.random.default_rng(seed); xs = [-2.03, -.68, .68, 2.03]; pts = [(-2.72, 1.5, 1.7, .05)]
    for x in xs: pts += [(x - .36, 1.25 + rg.uniform(-.1, .2), 2.9 + rg.uniform(-.15, .3), .34), (x + .36, 1.2 + rg.uniform(-.1, .2), 2.75 + rg.uniform(-.2, .3), .30)]
    out = [jag(pts + [(2.72, 1.5, 1.7, .05)], rg)]; P, N = [], []
    for i in range(60): a = rg.uniform(-.35, PI + .35); x = rg.uniform(-2.75, 2.75); hh = 1.0 + .12 * sin(x * 4.6 + seed); y = 2.05 + 1.05 * hh * sin(a) - .15 * (abs(cos(a)) > .8); P.append((x, y, .58 * cos(a) * hh)); N.append((rg.uniform(-.3, .3), .25 + max(0, sin(a)), cos(a)))
    out.append(vleaves(P, N, .47, GREENS, rg)); out.append(bx((-2.7, 1.62, 0), (.24, 3.5, .24), 'post', skip=('-y',)).tint(lambda x, y, z: np.array((.50, .42, .33)) * (.8 + .4 * step(0, 3.4, y))[:, None]))
    for x in xs: q = rg.uniform(-.12, .12, 4); out.append(tube([(x, -.05, 0), (x + q[0], .65, q[1]), (x + .1, 1.5, 0)], [.16, .10, .08], 'trunk', 3, caps=False))
    out += [tube([(-2.7, y, .13), (2.7, y, .13)], .022, 'wire', 3, caps=False) for y in (1.25, 2.9)]
    G = []
    for i in range(7):
        s = 1 if i % 2 else -1; c = np.array([-2.35 + .72 * i + rg.uniform(-.2, .2), 1.28 + rg.uniform(-.1, .12), s * rg.uniform(.36, .46)]); k = rg.uniform(.85, 1.15)
        g = ball(c, .24 * k, 'berry' if red else 'gberry', 5, 2, (1, 1.55, 1), -.9, PI / 2); G.append(col(g, (.24, .10, .28) if red else (.72, .74, .30), lambda x, y, z: .8 + .3 * wob(x * 6, y * 6, z * 6, 1)))
    g = join(G); g.lit = .4; return out + [g]


def shape_leaf(seed, R=7.5):      # one big vine leaf lying on the table, stalk towards -X; colour times the instance's
    rg = np.random.default_rng(seed); n = 80; lob = [(0, 1.0, .60), (.95, .90, .50), (-.95, .90, .50), (1.95, .66, .52), (-1.95, .66, .52)]; q = np.linspace(0, 1, 8); P, T = [], []; ph = rg.uniform(0, 6, 4)
    for u in q:
        row, tr = [], []
        for k in range(n + 1):
            a = k / n * TAU - PI; h = max(l * max(0, 1 - (abs((a - b + PI) % TAU - PI) / w) ** 2 * .42) for b, l, w in lob); r = R * (.30 + .70 * h) * (1 + .045 * (abs((k * .5) % 1 - .5) * 4 - 1)); r *= 1 - .72 * math.exp(-((abs(a) - PI) / .20) ** 2)
            vein = max(math.exp(-(((a - b + PI) % TAU - PI) * (u * R) / .16) ** 2) * (u < l * 1.0) for b, l, w in lob); side = abs(sin(u * 17 + 5 * min(abs((a - b + PI) % TAU - PI) for b, l, w in lob))) ** 12
            y = .12 + u ** 2 * (.75 + .55 * sin(2 * a + ph[0]) + .35 * sin(5 * a + ph[1])) + .16 * sin(u * 9 + a * 5) * u; row.append((u * r * cos(a), max(.05, y) + .10 * vein, u * r * sin(a)))
            c = np.array((.74, .84, .58)) * (1 - .22 * (u > .97)) * (.92 + .10 * wob(u * r * cos(a), 3, u * r * sin(a), .6)); c = c + (np.array((1.0, 1.0, .80)) - c) * min(1, .8 * vein + .16 * side * (u > .15)); tr.append(c)
        P.append(row); T.append(tr)
    p = sheet(P, 'bleaf', T); p.lit = .5; s = tube([(-.4, .22, 0), (-2.4, .35, .2), (-4.6, .9, .9), (-5.6, 1.15, 1.7)], [.24, .17, .17, .24], 'bleaf', 6); return [p, col(s, (1.0, .90, .62))]


# ------------------------------------------------------------------ grapes
def berries(P, r, mat, base, dark, n=10, m=6, seed=0):      # with bloom on their upper side
    rg = np.random.default_rng(seed); out = []
    for p in P:
        k = rg.uniform(.92, 1.08); t = rg.uniform(); q = ball((0, 0, 0), r * k, mat, n, m, (1, 1.05, 1)).moved(align(rg.normal(size=3) + [0, 1, 0]), p); b = np.array(base) * (1 - .35 * t) + np.array(dark) * .35 * t; bl = np.array((.52, .50, .68)) if base[2] > base[1] else np.array((.90, .92, .70))
        out.append(q.tint(lambda x, y, z: lay(np.tile(b, (len(x), 1)), bl, .42 * step(-.2, 1.0, (y - p[1]) / r + .5 * wob(x * 1.3, y * 1.3, z * 1.3, 1.2)))))
    j = join(out); j.lit = .12; return j


def cluster(L, W, r, seed, up=.72):      # places of the berries of a bunch lying along +X on y = 0, relaxed until they touch without standing in each other
    rg = np.random.default_rng(seed); n = int(.30 * L * W * W / r ** 3); X = rg.uniform(0, 1, n) ** 1.25 * L; w = lambda x: W * np.clip(1 - (x / L), 0.02, 1) ** .62 + .2 * r; a = rg.uniform(0, TAU, n); q = np.sqrt(rg.uniform(0, 1, n)); P = np.c_[X, r + np.abs(np.sin(a)) * q * w(X) * up, np.cos(a) * q * w(X)]
    for _ in range(160):
        D = P[None] - P[:, None]; d = np.linalg.norm(D, axis=2) + np.eye(n) * 99; push = np.clip(1.90 * r - d, 0, None); P -= (D / d[..., None] * push[..., None]).sum(1) * .32; P[:, 1] = np.maximum(P[:, 1], r); P[:, 1] -= .02 * r; P[:, 2] *= .999; P[:, 0] = np.clip(P[:, 0], 0, L)
    P[:, 1] = np.maximum(P[:, 1], r * .98); return P


def seen(P, r):      # leaves out berries that are buried or lie underneath others
    k = [not (((np.hypot(P[:, 0] - p[0], P[:, 2] - p[2]) < 1.35 * r) & (P[:, 1] > p[1] + 1.1 * r)).sum() >= 4) for p in P]; return P[k]


def bunch(L, W, r, red, seed, n=10, m=6):
    P = seen(cluster(L, W, r, seed), r); b = berries(P, r, 'berry' if red else 'gberry', *(((.20, .08, .25), (.34, .07, .17)) if red else ((.74, .78, .34), (.82, .74, .34))), n, m, seed); h = P[P[:, 0] < L * .25][:, 1].max()
    s = [tube([(L * .3, h * .7, 0), (-.2, h * .85, 0), (-r * 1.7, h * 1.05, .3 * r), (-r * 3.2, h * 1.25, 1.0 * r)], [.10 * r, .20 * r, .22 * r, .28 * r], 'stalk', 6), tube([(-r * 3.4, h * 1.18, .1 * r), (-r * 3.2, h * 1.25, 1.0 * r), (-r * 3.3, h * 1.30, 2.0 * r)], .24 * r, 'trunk', 6)]
    s += [tube([(x, h * .6, 0), (x + r * .6, h * .95, e * r * 1.1)], [.12 * r, .06 * r], 'stalk', 4) for x, e in ((0, 1), (r * 1.3, -1))]; return [b] + s
def grape(red): b = berries([(0, 0, 0)], 1.05, 'berry' if red else 'gberry', *(((.20, .08, .25), (.34, .07, .17)) if red else ((.74, .78, .34), (.82, .74, .34))), 18, 12, 4); return [b, disc(.16, .10, 'stalk', 7, 'y', (0, 1.09, 0)), tube([(0, 1.05, 0), (.08, 1.42, .03)], [.09, .11], 'stalk', 5)]
PLATE = [(0, 5.2), (.28, 5.5), (.42, 6.6), (1.10, 8.3), (1.34, 8.44), (1.44, 8.30), (1.30, 8.05), (.80, 6.5), (.66, 5.4), (.64, 0)]
def plate(k=1., v=1.): return lathe([(h * v, r * k) for h, r in PLATE], 'porc', 40, 'y', angle=34)
def grapeplate(): return [plate()] + [p.moved(rot('y', .35), (-4.2, .62, 1.0)) for p in bunch(8.2, 2.7, .95, True, 5)]


# ------------------------------------------------------------------ village
def slates(w, z0, z1, rows, per, seed, M, t, mat='slate'):      # one roof half: w down the slope along +X from the ridge, z along the ridge; every slate its own shade
    rg = np.random.default_rng(seed); s = w / rows; b = (z1 - z0) / per; V, F, C = [], [], []
    for i in range(rows):
        for j in range(per + 1):
            a0 = z0 + (j - (i % 2) * .5) * b; a, e = max(z0, a0 + .025), min(z1, a0 + b - .025)
            if e - a < .1: continue
            x0, x1, h, o = i * s - .06, (i + 1) * s + .05, .13, len(V); V += [(x0, .02, a), (x0, .02, e), (x1, h, e), (x1, h, a), (x1, 0, e), (x1, 0, a)]; F += [[o, o + 1, o + 2], [o, o + 2, o + 3], [o + 3, o + 2, o + 4], [o + 3, o + 4, o + 5]]
            k = rg.uniform(.74, 1.22); q = np.array((.34, .37, .42)) * k + (np.array((.04, .02, .05)) if rg.uniform() < .18 else 0) + (np.array((.02, .05, .0)) if rg.uniform() < .08 else 0); C += [q * .85, q * .85, q * 1.05, q * 1.05, q * .35, q * .35]
    p = smooth_part(V, F, mat, 20); p.C = np.clip(np.array(C)[p.F], 0, 1); p.lit = .5; return p.moved(M, t)


def window(w, h, shut, box=False, seed=0, stone=True):      # facing +Z, centred on its middle; shut: colour of the shutters or None
    o = [facet(bx((0, 0, .01), (w, h, .04), 'glass', skip=('-z', '-x', '+x', '-y', '+y')), lambda x, y, z: (.10, .14, .20))]
    for y, k in ((-h * .30, (.16, .22, .30)), (h * .26, (.24, .32, .42))): o.append(col(bx((-w * .24, y, .035), (w * .36, h * .30, .02), 'glass', skip=('-z', '-x', '+x', '-y', '+y')), k))
    F = [((e * (w / 2 + .09), 0, .06), (.18, h + .36, .14), ('-z',)) for e in (-1, 1)] + [((0, h / 2 + .09, .06), (w, .18, .14), ('-z', '-x', '+x', '+y')), ((0, -h / 2 - .12, .12), (w + .5, .16, .26), ('-z', '-y'))]; o.append(join([bx(c, s, 'sand', skip=k) for c, s, k in F]))
    o.append(join([bx((0, 0, .05), (.09, h, .06), 'frame', skip=('-z', '-y', '+y')), bx((0, h * .16, .05), (w, .08, .06), 'frame', skip=('-z', '-x', '+x'))] + [bx((e * (w / 2 - .04), 0, .045), (.08, h, .05), 'frame', skip=('-z', '-y', '+y')) for e in (-1, 1)]))
    if shut is not None:
        for e in (-1, 1): x = e * (w / 2 + .18 + w * .27); p = [bx((x, 0, .09), (w * .50, h + .1, .08), 'shut', skip=('-z',))] + [col(bx((x, (k - 1.5) * h * .24, .135), (w * .36, h * .10, .03), 'shut', skip=('-z', '-x', '+x')), np.array(shut) * 1.25) for k in range(4)]; col(p[0], shut); o.append(join(p))
    if box:
        rg = np.random.default_rng(seed); o.append(col(bx((0, -h / 2 - .02, .34), (w + .2, .24, .28), 'door', skip=('-z', '-y')), (.36, .22, .13))); c = [(.86, .10, .17), (.93, .30, .45), (.95, .92, .90), (.80, .12, .30)][seed % 4]
        o.append(join([col(ball((x, -h / 2 + .19 + rg.uniform(-.04, .06), .36 + rg.uniform(-.05, .1)), .17 * rg.uniform(.85, 1.2), 'petal', 5, 3, (1, .8, 1)), c if i % 3 else (.22, .42, .14)) for i, x in enumerate(np.linspace(-w / 2, w / 2, 6))]))
    for q in o: q.lit = .6
    return o


def housebody(w, d, h, rh, wall, seed):      # five-cornered prism with the ridge along X; plaster darker near the ground
    R = rot('y', PI / 2); prof = [(-d / 2, 0), (d / 2, 0), (d / 2, h), (0, h + rh), (-d / 2, h)]; sh = extr([(x * .96, y - (.12 if y > h else 0)) for x, y in prof], -w / 2 + .1, w / 2 - .1, 'plast').moved(R)
    b = extr(prof, -w / 2, w / 2, 'plast').moved(R); b = split(split(b, lambda x, y, z: y, .9), lambda x, y, z: y, h * .55); b.lit = .55; return sh, b.tint(lambda x, y, z: lay(np.tile(wall, (len(x), 1)) * (.95 + .06 * wob(x, y, z, .7))[:, None], (.66, .62, .52), .55 * step(1.0, 0, y)))


def roof(w, d, h, rh, seed, over=.55, rows=8, per=13):
    out = []; th = math.atan2(rh, d / 2); L = (d / 2 + over) / cos(th); hw = w / 2 + over
    for e in (-1, 1): M = rot('y', -PI / 2 * e) @ rot('z', -th); T = (0, h + rh + .10, 0); out += [col(bx((L / 2, -.10, 0), (L, .18, 2 * hw), 'door', skip=('-x',)), (.13, .14, .16)).moved(M, T), slates(L, -hw, hw, rows, per, seed + 5 + e, M, T)]
    y = h + rh + .10 - math.sin(th) * L; out.append(tube([(-hw, y - .06, d / 2 + over + .08), (hw, y - .06, d / 2 + over + .08)], .13, 'zinc', 6)); out += [tube([(hw - .75, y - .1, d / 2 + over + .05), (hw - .75, y - .5, d / 2 + .12), (hw - .75, .1, d / 2 + .12)], .07, 'zinc', 5, caps=False)]
    n = 9; out.append(join([col(lathe([(-w / n * .62, .20), (w / n * .62, .23)], 'slate', 6, 'x', ((i + .5) / n * 2 * hw - hw, h + rh + .08, 0)), np.array((.24, .26, .30)) * (.8 + .4 * ((i * 7) % 5) / 5)) for i in range(n)])); return out


def chimney(x, z, y0, y1): return [bx((x, (y0 + y1) / 2, z), (.95, y1 - y0, .95), 'brickc', skip=('-y',)).tint(lambda X, Y, Z: np.array((.60, .33, .24)) * (.85 + .25 * step(y0, y1, Y))[:, None]), bx((x, y1 + .08, z), (1.2, .18, 1.2), 'sand')] + [lathe([(0, .19), (.55, .16), (.6, .12), (.5, 0)], 'brickc', 7, 'y', (x + e, y1 + .16, z)) for e in (-.24, .24)]


def dormer(x, y, z, shut):      # gable dormer on the front slope: front face at z, sill at y
    out = [extr([(-.78, 0), (.78, 0), (.78, 1.15), (0, 1.75), (-.78, 1.15)], -2.6, 0, 'plast')]; out += [p.moved(t=(0, .72, .02)) for p in window(.72, .82, None)]
    for e in (-1, 1): out.append(bx((e * .62, .04, -1.2), (1.3, .14, 2.9), 'slate').moved(rot('z', -.66 * e), (0, 1.78, 0)))
    for p in out: p.lit = .6
    return [p.moved(t=(x, y, z)) for p in out]


def quoins(w, d, h):
    o = []
    for sx in (-1, 1):
        for i in range(int(h / .8)): a, b = (.62, .40) if i % 2 else (.40, .62); o.append(bx((sx * (w / 2 - a / 2 + .05), .4 + i * .8, d / 2 - b / 2 + .05), (a, .70, b), 'sand', skip=('-z', '-x' if sx > 0 else '+x', '-y')))
    o = [col(p, np.array((.80, .70, .50)) * U(.88, 1.10)) for p in o]; q = join(o); q.lit = .6; return q


def doorway(x, d, c):
    z = d / 2; o = [bx((x, 1.15, z + .02), (1.15, 2.3, .06), 'door', skip=('-z', '-y')), join([col(bx((x + k * .28, y, z + .07), (.42, hh, .04), 'door', skip=('-z',)), np.array(c) * 1.3) for k in (-1, 1) for y, hh in ((.62, .8), (1.55, .7))])]; col(o[0], c)
    o.append(join([bx((x + e * .68, 1.25, z + .06), (.22, 2.5, .16), 'sand', skip=('-z', '-y')) for e in (-1, 1)] + [bx((x, 2.46, z + .08), (1.7, .26, .22), 'sand', skip=('-z',)), bx((x, .1, z + .4), (1.7, .2, .8), 'sand', skip=('-z', '-y'))])); o.append(ball((x + .38, 1.15, z + .13), .07, 'gold', 6, 4)); o.append(rbox((x + 1.05, 2.05, z + .2), (.22, .36, .22), .04, 'lampy'))
    for p in o: p.lit = .6
    return o


def house(k):      # 9 x 7, eaves at 6.4, ridge along X at 10.6; front towards +Z
    w, d, h, rh = 9., 7., 6.4, 4.2; wall = [(.95, .93, .87), (.94, .85, .66), (.95, .90, .82), (.90, .76, .66)][k]; sc = [(.25, .44, .28), (.30, .43, .56), (.50, .17, .15), (.33, .38, .24)][k]; dr = [(.34, .20, .12), (.17, .28, .38), (.40, .12, .10), (.22, .27, .16)][k]
    sh, b = housebody(w, d, h, rh, wall, k); out = [sh, b, bx((0, .3, 0), (w + .12, .6, d + .12), 'sand', skip=('-y',)), quoins(w, d, h)] + roof(w, d, h, rh, 11 * k); xs = (-2.95, 0, 2.95); dx = xs[2 if k % 2 else 0]
    for i, x in enumerate(xs):
        if x != dx: out += [p.moved(t=(x, 1.85, d / 2)) for p in window(.95, 1.5, sc, k in (0, 2), i)]
        out += [p.moved(t=(x, 4.75, d / 2)) for p in window(.95, 1.4, sc, k in (0, 2, 3) and i % 2 == k % 2, i + 1 + k)]
    out += doorway(dx, d, dr)
    for e in (-1, 1): out += [p.moved(rot('y', e * PI / 2), (e * w / 2, 4.75, z)) for p in window(.9, 1.3, sc) for z in (-1.6, 1.6)] + [p.moved(rot('y', e * PI / 2), (e * w / 2, 1.85, 1.5)) for p in window(.9, 1.4, None)] + [p.moved(rot('y', e * PI / 2), (e * w / 2, 7.9, 0)) for p in window(.7, .9, None)]
    out += [p.moved(rot('y', PI), (x, y, -d / 2)) for p in window(.95, 1.3, None) for x in (-2.4, 2.4) for y in (1.85, 4.75)]
    if k % 2: out += chimney(w * .27, -.9, h + 1.4, h + rh + 1.5)
    else: out += [q for x in ((-2.2, 2.2) if k else (0,)) for q in dormer(x, h + .75, d / 2 - .55, sc)] + (chimney(-w * .3, -.8, h + 1.4, h + rh + 1.4) if k else [])
    if k == 2:      # vine climbing beside the door
        rg = np.random.default_rng(3); P = [(-1.45 + .5 * sin(t * 5) + rg.uniform(-.35, .35), .3 + 5.6 * t, d / 2 + .16 + rg.uniform(0, .12)) for t in rg.uniform(0, 1, 60)]; out += [vleaves(P, [(0, .2, 1)] * 60, .30, GREENS[:5], rg), tube([(-1.5, 0, d / 2 + .1), (-1.2, 2, d / 2 + .1), (-1.7, 4, d / 2 + .1), (-1.4, 5.8, d / 2 + .1)], .07, 'trunk', 4, caps=False)]
    return out


def winery():      # 13 x 8.5, eaves at 6.6, ridge at 11.4; the sign comes from the game (y 2.2 to 4.2 right of the gate)
    w, d, h, rh = 13., 8.5, 6.6, 4.8; sc = (.42, .13, .18); sh, b = housebody(w, d, h, rh, (.95, .91, .80), 9); out = [sh, b, bx((0, .3, 0), (w + .12, .6, d + .12), 'sand', skip=('-y',)), quoins(w, d, h)] + roof(w, d, h, rh, 70, per=18, rows=9); z = d / 2; gx = -4.2
    A = [(1.25 * cos(a), 1.9 + 1.25 * sin(a)) for a in np.linspace(0, PI, 9)]; g = extr([(-1.25, 0), (1.25, 0)] + A, -.05, .08, 'door').moved(t=(gx, 0, z)); out.append(facet(g, lambda x, y, zz: np.array((.42, .13, .18)))); out.append(join([bx((gx + x, 1.5, z + .10), (.05, 2.9, .03), 'iron', skip=('-z',)) for x in (-.8, -.4, 0, .4, .8)]))
    S = [bx((0, 0, 0), (.36, .50, .30), 'sand').moved(rot('z', a), (gx + 1.45 * cos(a), 1.9 + 1.45 * sin(a), z + .06)) for a in np.linspace(0, PI, 9)] + [bx((gx + e * 1.45, .3 + i * .55, z + .06), (.40, .50, .30), 'sand', skip=('-z',)) for e in (-1, 1) for i in range(3)]; q = join([col(p, np.array((.80, .70, .50)) * U(.86, 1.1)) for p in S]); q.lit = .6; out.append(q)
    for i, x in enumerate((-4.2, -1.4, 1.4, 4.2)): out += [p.moved(t=(x, 5.35, z)) for p in window(.95, 1.4, sc, True, i)]
    out += [p.moved(t=(x, 1.35, z)) for p in window(.9, .9, None) for x in (0.2, 3.4)]
    for e in (-1, 1): out += [p.moved(rot('y', e * PI / 2), (e * w / 2, 4.9, zz)) for p in window(.9, 1.3, sc) for zz in (-2, 2)] + [p.moved(rot('y', e * PI / 2), (e * w / 2, 1.85, 1.8)) for p in window(.9, 1.4, None)]
    out += [p.moved(rot('y', PI), (x, 4.75, -z)) for p in window(.95, 1.3, None) for x in (-4, 0, 4)]
    for x in (-3.4, 0, 3.4): out += dormer(x, h + .75, z - .55, sc)
    out += chimney(5.0, -1.0, h + 1.5, h + rh + 1.4)
    out += [tube([(6.35, 5.2, z), (6.35, 5.35, z + 1.6)], .05, 'iron', 4), ball((6.35, 4.75, z + 1.3), .42, 'gold', 9, 6, (.8, 1.25, .8))]      # golden grape as a sign
    return out


def church(apse=True):      # middle of the nave at x = 2; tower at x = -7.6, apse at x = 10
    out = []; w, d, h, rh = 16., 9., 8., 5.5; R = rot('y', PI / 2); white = (.95, .93, .88); prof = [(-d / 2, 0), (d / 2, 0), (d / 2, h), (0, h + rh), (-d / 2, h)]
    sh = [extr([(x * .96, y - .15 * (y > h)) for x, y in prof], -7.9, 7.9, 'plast').moved(R, (2, 0, 0)), bx((-7.6, 7, 0), (5.4, 14, 5.4), 'plast'), lathe([(14, 3.6), (25.6, 0)], 'plast', 8, 'y', (-7.6, 0, 0)), lathe([(0, 4.0), (7, 4.0), (7.1, 4.4), (11.2, 0)], 'plast', 10, 'y', (10, 0, 0))]; out.append(join(sh))
    pl = lambda p: (setattr(p, 'lit', .55), p.tint(lambda x, y, z: lay(np.tile(white, (len(x), 1)) * (.95 + .06 * wob(x, y, z, .6))[:, None], (.66, .62, .52), .55 * step(1.3, 0, y))))[1]; cutl = lambda p: split(p, lambda x, y, z: y, 1.2)
    out += [pl(cutl(extr(prof, -8, 8, 'plast').moved(R, (2, 0, 0)))), pl(cutl(bx((-7.6, 7, 0), (5.6, 14, 5.6), 'plast', skip=('-y',)))), pl(lathe([(0, 4.2), (1.2, 4.2), (7, 4.2)], 'plast', 16, 'y', (10, 0, 0)))]
    out += [bx((2, .4, 0), (16.2, .8, 9.2), 'sand', skip=('-y',)), bx((-7.6, .4, 0), (5.9, .8, 5.9), 'sand', skip=('-y',)), lathe([(0, 4.32), (.8, 4.32), (.85, 4.2)], 'sand', 16, 'y', (10, 0, 0)), lathe([(6.8, 4.2), (6.85, 4.4), (7.1, 4.45)], 'sand', 16, 'y', (10, 0, 0))]
    th = math.atan2(rh, d / 2); L = (d / 2 + .5) / cos(th)
    for e in (-1, 1): M = rot('y', -PI / 2 * e) @ rot('z', -th); T = (2.4, h + rh + .10, 0); out += [col(bx((L / 2, -.10, 0), (L, .18, 16.6), 'door', skip=('-x',)), (.13, .14, .16)).moved(M, T), slates(L, -8.3, 8.3, 10, 20, 40 + e, M, T)]
    out.append(tube([(-5.8, h + rh + .12, 0), (10.7, h + rh + .12, 0)], .2, 'slate', 6))
    # cone roofs: slates in rings round the apse and the octagonal spire
    def rings(rows, n, r0, y0, y1, c, seed, sub=1, curve=1.):
        rg = np.random.default_rng(seed); V, F, C = [], [], []
        for i in range(rows):
            a, b = i / rows, (i + 1) / rows; ra, rb = r0 * (1 - a) ** curve, r0 * (1 - b) ** curve; ya, yb = y0 + (y1 - y0) * a, y0 + (y1 - y0) * b
            for j in range(n):
                p = [np.array([sin(q), 0, cos(q)]) for q in ((j + .02) / n * TAU, (j + .98) / n * TAU)]
                for s in range(sub):
                    u, v = p[0] + (p[1] - p[0]) * (s / sub + .01), p[0] + (p[1] - p[0]) * ((s + 1) / sub - .01); o = len(V); V += [u * (ra + .10) + [0, ya - .05, 0], v * (ra + .10) + [0, ya - .05, 0], v * rb + [0, yb, 0], u * rb + [0, yb, 0]]; F += [[o, o + 1, o + 2], [o, o + 2, o + 3]]; k = rg.uniform(.74, 1.22); q = np.array((.34, .37, .42)) * k; C += [q * .9, q * .9, q * 1.05, q * 1.05]
        p = smooth_part(V, F, 'slate', 12); p.C = np.clip(np.array(C)[p.F], 0, 1); p.lit = .6; return p.moved(t=c)
    out += [rings(6, 18, 4.8, 7.0, 11.3, (10, 0, 0), 3), rings(9, 8, 3.95, 14.3, 26.2, (-7.6, 0, 0), 4, 3, .92)]
    out += [bx((-7.6, 14.1, 0), (6.1, .5, 6.1), 'sand'), bx((-7.6, 9.0, 0), (5.85, .28, 5.85), 'sand'), ball((-7.6, 26.35, 0), .36, 'gold', 9, 6), bx((-7.6, 27.3, 0), (.14, 1.8, .14), 'gold'), bx((-7.6, 27.6, 0), (.14, .14, 1.0), 'gold')]
    def arch(w_, h_, mat, z=.02): return extr([(-w_ / 2, 0), (w_ / 2, 0)] + [(w_ / 2 * cos(a), h_ + w_ / 2 * sin(a)) for a in np.linspace(0, PI, 9)], 0, z, mat)
    def lancet(w_, h_):      # leaded window in a stone frame, facing +Z, foot at the origin
        g = col(arch(w_, h_, 'glass', .10), (.17, .25, .36)); o = [arch(w_ + .46, h_, 'sand', .06).moved(t=(0, -.1, 0)), g] + [bx((x, h_ * .55, .11), (.05, h_ * 1.35, .02), 'frame', skip=('-z',)) for x in (-w_ * .17, w_ * .17)] + [bx((0, y, .11), (w_ * .96, .05, .02), 'frame', skip=('-z',)) for y in np.linspace(.6, h_, 4)]; o.append(bx((0, -.15, .12), (w_ + .7, .2, .3), 'sand', skip=('-z',)))
        for p in o: p.lit = .6
        return o
    for x in (-3.2, .3, 3.8, 7.3): out += [p.moved(t=(x, 2.6, d / 2)) for p in lancet(1.3, 3.0)] + [p.moved(rot('y', PI), (x, 2.6, -d / 2)) for p in lancet(1.3, 3.0)[:2]]
    for x in (-1.45, 2.05, 5.55): out += [bx((x, 2.9, d / 2 + .35), (.7, 5.8, .8), 'plast', skip=('-y', '-z')), bx((0, 0, 0), (.84, .16, 1.25), 'slate').moved(rot('x', .75), (x, 6.0, d / 2 + .38))]
    for a in (.45, 1.25): out += [p.moved(rot('y', a), (10 + 4.16 * sin(a), 2.6, 4.16 * cos(a))) for p in lancet(1.1, 2.4)]
    for a, (nx, nz) in ((0, (0, 1)), (PI, (0, -1)), (-PI / 2, (-1, 0))):
        M = rot('y', a); at = lambda y, s=0: (-7.6 + nx * 2.8 + (s if nz else 0), y, nz * 2.8 + (s if nx else 0)); dial = lathe([(0, 1.25), (.10, 1.25), (.12, 1.12), (.12, 0)], 'navy', 24, 'z'); dial = facet(dial, lambda x, y, z: (.95, .92, .84) if math.hypot(x, y) < 1.05 and z > .1 else (.15, .20, .30)); dial.lit = .7; o = [dial]
        o += [bx((0, 0, 0), (.09, .22, .03), 'iron').moved(rot('z', t), (.86 * sin(-t), .86 * cos(t), .14)) for t in np.arange(12) / 12 * TAU] + [bx((0, .28, 0), (.10, .62, .03), 'iron').moved(rot('z', -1.05), (0, 0, .15)), bx((0, .40, 0), (.07, .86, .03), 'iron').moved(rot('z', .3), (0, 0, .16))]
        out += [p.moved(M, at(11.2)) for p in o]
        for s in (-1.1, 1.1): out += [p.moved(M, at(6.2, s)) for p in [arch(1.05, 1.6, 'sand', .05), col(arch(.72, 1.6, 'door', .08), (.14, .11, .09))] + [bx((0, .25 + .32 * k, .12), (.70, .09, .10), 'door', skip=('-z',)) for k in range(6)]]
    dz = 2.8; out += [arch(2.4, 2.5, 'sand', .12).moved(t=(-7.6, 0, dz)), col(arch(1.7, 2.4, 'door', .18), (.35, .20, .12)).moved(t=(-7.6, 0, dz)), bx((-7.6, 1.6, dz + .19), (.05, 3.1, .02), 'iron', skip=('-z',)), bx((-7.6, .12, dz + .6), (3.0, .24, 1.2), 'sand', skip=('-y',))]
    if not apse:
        for p in out:      # the choir is everything beyond the nave's gable
            k = p.V[p.F][..., 0].min(1) < 9.99; p.F, p.N, p.C = p.F[k], p.N[k], None if p.C is None else p.C[k]
        out = [p for p in out if len(p.F)]
    return out


def tree(seed):      # plane tree, 4.6 high, crown in the instance's colour
    rg = np.random.default_rng(seed); B = [((0, 3.15, 0), 1.35)] + [((1.0 * cos(a), 2.75 + rg.uniform(-.2, .45), 1.0 * sin(a)), rg.uniform(.85, 1.05)) for a in np.arange(5) / 5 * TAU + seed]; core = join([ball(c, r * .86, 'dkleaf', 7, 5) for c, r in B]); P, N = [], []
    while len(P) < 250:
        c, r = B[rg.integers(len(B))]; n = rg.normal(size=3); n /= np.linalg.norm(n); p = np.array(c) + n * r
        if n[1] < -.55 or any(np.linalg.norm(p - np.array(q)) < s * .92 for q, s in B if q is not c): continue
        P.append(p); N.append(n * .7 + (p - [0, 2.7, 0]) * .35)
    N = [n / np.linalg.norm(n) for n in N]; L = vleaves(P, N, .34, [(.92, 1, .80), (.80, .92, .66), (1, 1, .82), (.70, .84, .60)], rg)
    return [core, L, tube([(0, -.05, 0), (.05, 1.1, .03), (0, 2.3, 0)], [.26, .18, .16], 'trunk', 6, caps=False)] + [tube([(0, 1.5, 0), (.8 * cos(a), 2.4, .8 * sin(a))], [.12, .07], 'trunk', 4, caps=False) for a in np.arange(3) / 3 * TAU + seed]


def barrel():      # oak barrel, 2.5 high
    B = [(0, 1.02), (.04, 1.07), (.5, 1.23), (1.25, 1.34), (2.0, 1.23), (2.46, 1.07), (2.5, 1.02), (2.5, .95), (2.36, .93), (2.36, 0)]; n = 22; b = lathe(B, 'oak', n, 'y', angle=30); b = facet(b, lambda x, y, z: np.array((.60, .39, .22)) * (.80 + .32 * abs(sin(int((math.atan2(z, x) % TAU) / TAU * n) * 2.7)))); b.lit = .3
    return [b] + [lathe([(y - .09, r), (y - .09, r + .035), (y + .09, r + .035 + s), (y + .09, r)], 'hoop', n, 'y') for y, r, s in ((.22, 1.13, .03), (.66, 1.27, .02), (1.84, 1.29, -.02), (2.28, 1.16, -.03))] + [disc(.13, .08, 'cork', 8, 'z', (0, 1.25, 1.36))]


def fountain():      # sandstone basin with a column, 5.4 across, water running from four spouts
    n = 24; s = lathe([(0, 2.6), (.12, 2.75), (.22, 2.6), (.70, 2.55), (.80, 2.78), (1.0, 2.80), (1.06, 2.7), (1.04, 2.35), (.9, 2.28), (.5, 2.24), (.5, 0)], 'sand', n, 'y', angle=35); c = lathe([(.4, .62), (.8, .62), (.95, .42), (2.1, .34), (2.2, .50), (2.45, .56), (2.6, .40), (2.8, .22), (3.1, .34), (3.35, .30), (3.6, .10), (3.7, 0)], 'sand', 12, 'y')
    w = lathe([(.80, 2.32), (.82, 1.5), (.80, .8), (.84, 0)], 'water', n, 'y'); w = Part(w.V, w.F[:, ::-1], -w.N[:, ::-1], 'water') if w.N[..., 1].mean() < 0 else w; w = w.tint(lambda x, y, z: lay(np.tile((.20, .36, .42), (len(x), 1)), (.62, .76, .78), .7 * step(1.75, 1.2, np.hypot(x, z))))
    out = [s, c, w]
    for a in np.arange(4) / 4 * TAU + .4: M = rot('y', a); out += [tube([(.35, 1.9, 0), (.75, 1.95, 0), (.85, 1.85, 0)], .06, 'iron', 5).moved(M), tube([(.85, 1.85, 0), (1.15, 1.55, 0), (1.3, .82, 0)], [.05, .07, .10], 'frame', 5, caps=False).moved(M)]
    return out


def pebble(i):      # low stone for the kerb, about 1 in radius
    rg = np.random.default_rng(60 + i); p = ball((0, 0, 0), 1, 'pebb', 6, 3, (1.08, .66, .90), -.45); d = {}; key = np.round(p.V, 4)
    k = np.array([d.setdefault(tuple(q), rg.uniform(.80, 1.12)) for q in key]); V = p.V * k[:, None]; q = smooth_part(V, p.F, 'pebb', 48); q.lit = .45; return [q.moved(t=(0, .15, 0))]


# ------------------------------------------------------------------ corks
def cork():      # along X, 4.4 long, wine-stained end at +X
    f = lathe([(-2.2, 0), (-2.2, 1.10), (-2.1, 1.2), (2.1, 1.2), (2.2, 1.10)], 'cork', 20, 'x', angle=40); e = lathe([(2.2, 1.10), (2.215, .5), (2.2, 0)], 'stain', 20, 'x'); return [f.tint(lambda x, y, z: lay(np.tile((.80, .60, .38), (len(x), 1)) * (.92 + .10 * wob(x, y, z, 1.2))[:, None], (.42, .10, .14), .7 * step(1.9, 2.25, x))), e]


def mush():      # crémant cork standing on its foot, 3.9 high, wire cage and gold cap
    b = lathe([(0, 0), (0, 1.0), (.08, 1.10), (.5, 1.06), (1.4, .94), (2.2, .93), (2.42, 1.12), (2.52, 1.42), (2.8, 1.55), (3.15, 1.52), (3.5, 1.36), (3.72, 1.05), (3.84, .55), (3.87, 0)], 'cork', 22, 'y', angle=40); out = [b, lathe([(3.72, 1.12), (3.90, 1.0), (3.95, .7), (3.99, 0)], 'gold', 18, 'y')]
    out.append(tube([(1.02 * cos(a), 1.75, 1.02 * sin(a)) for a in np.linspace(0, TAU, 17)[:-1]], .06, 'steel', 4, True)); out += [tube([(1.02 * cos(a), 1.75, 1.02 * sin(a)), (1.22 * cos(a), 2.38, 1.22 * sin(a)), (1.62 * cos(a), 2.85, 1.62 * sin(a)), (1.40 * cos(a), 3.55, 1.40 * sin(a)), (.98 * cos(a), 3.92, .98 * sin(a))], .055, 'steel', 4) for a in np.arange(4) / 4 * TAU]
    return out + [tube([(1.02, 1.75, 0), (1.5, 1.70, .1), (1.75, 1.45, .3), (1.6, 1.25, .5), (1.35, 1.35, .35)], .055, 'steel', 4)]


def corkscrew():      # waiter's friend lying along X with a cork on its worm; the worm points to (+.58, -.81) in x, z
    out = []; h = lambda s: extr([(-5.6, -.55), (-3, -.75), (2, -.62), (5.4, -.72), (5.8, 0), (5.4, .62), (2, .52), (-3, .62), (-5.6, .52), (-6, 0)], -.16, .16, 'handle').moved(rot('x', PI / 2), (0, s, 0))
    out += [h(.20), h(1.0)] + [extr([(-5.5, -.4), (5.4, -.5), (5.6, .45), (-5.5, .4)], -.24, .24, 'steel').moved(rot('x', PI / 2), (0, .60, 0))] + [disc(.17, .06, 'gold', 8, 'y', (x, 1.18, 0)) for x in (-4.4, 0, 4.4)]
    out += [bx((0, 0, 0), (4.4, .30, .55), 'steel').moved(rot('y', -.80), (6.6, .55, 1.4)), bx((0, 0, 0), (1.0, .34, .9), 'steel').moved(rot('y', -.80), (8.2, .55, 3.05))]      # lever, folded out
    d = np.array([.58, 0, -.81]); o = np.array([.4, .7, -.4]); s = np.cross(d, [0, 1, 0]); P = [o + d * t * 6.2 + (np.array([0, .30, 0]) * cos(t * TAU * 4.5) + s * .30 * sin(t * TAU * 4.5)) * min(1, t * 8) for t in np.linspace(0, 1, 46)]; out.append(tube(P, .105, 'steel', 5)); q = cork()
    M = rot('y', math.atan2(.81, .58)); return out + [p.moved(M, o + d * 5.6 + [0, .50, 0]) for p in q]


# ------------------------------------------------------------------ cheese board: radius 19 around the origin, on y = 0
def sector(prof, a0, a1, n, mat): return lathe(prof, mat, n, 'y', a0=a0, a1=a1, angle=40)      # piece of a turned shape between two angles (0 = +Z, positive towards +X), without the cut faces


def cutface(poly, a, mat, off=0.):      # flat face through the axis at angle a; poly: (radius, height); off > 0 lifts it towards rising angles
    c = np.mean(poly, 0); V = [(r, h, 0) for r, h in poly] + [(*c, 0)]; n = len(poly); F = [[i, (i + 1) % n, n] for i in range(n)]; p = smooth_part(V, F, mat); p.lit = .5; s = 1 if off >= 0 else -1; M = np.stack([[sin(a), 0, cos(a)], [0, 1, 0], [cos(a), 0, -sin(a)]], 1)
    p = p.moved(M, np.array([cos(a), 0, -sin(a)]) * off); want = np.array([cos(a), 0, -sin(a)]) * s; fn = np.cross(p.V[p.F[0, 1]] - p.V[p.F[0, 0]], p.V[p.F[0, 2]] - p.V[p.F[0, 0]])
    q = p if fn @ want > 0 else Part(p.V, p.F[:, ::-1], p.N[:, ::-1], mat); q.N = np.tile(want, (len(q.F), 3, 1)); q.lit = .5; return q


def brie():      # wheel with a wedge cut out towards +Z, the wedge moved out
    R, H = 6.4, 3.2; prof = [(0, R - .35), (.25, R - .05), (.8, R), (2.4, R), (2.95, R - .08), (H, R - .4), (H + .06, R * .72), (H + .02, R * .36), (H, 0)]; face = [(0, 0)] + [(r, h) for h, r in prof]; inner = [(.02, .16), (R - .42, .16), (R - .20, .6), (R - .18, 2.6), (R - .45, H - .16), (.02, H - .12)]; g = .40; out = []
    rt = lambda x, y, z: lay(np.tile((.965, .95, .91), (len(x), 1)) * (.93 + .10 * wob(x, y, z, 2.2))[:, None], (.80, .70, .50), .55 * (wob(x + 4, y, z, 1.7) > .55))
    for a0, a1, t in ((g, TAU - g, (0, 0, 0)), (-g, g, (1.6 , 0, 5.4))):
        q = [sector(prof, a0, a1, 44 if a1 > 1 else 8, 'rind').tint(rt)]
        for a, s in ((a0, -1), (a1, 1)): q += [cutface(face, a, 'rind', s * .001), cutface(inner, a, 'paste', s * .03).tint(lambda x, y, z: np.array((.96, .88, .62)) * (.95 + .05 * wob(x, y, z, 2))[:, None])]
        out += [p.moved(t=t) for p in q]
    return out


def wedgefield(L, a, H, f):      # pointed wedge along +X from the origin, opening angle 2a, height H
    n = (sin(a), cos(a)); d = smax(-f.X * n[0] + f.Z * n[1], -f.X * n[0] - f.Z * n[1], .1); d = smax(d, np.hypot(f.X, f.Z) - L, .25); return smax(smax(d, f.Y - H, .25), -f.Y, .12)


def hardcheese():      # wedge 11 long with holes, yellow rind
    f = Field((-.3, 11.4), (-.2, 5.4), (-3.9, 3.9), .10); d = wedgefield(11, .32, 5., f); rg = np.random.default_rng(6)
    for i in range(26): x = rg.uniform(2.5, 10); e = rg.choice([-1, 1]); top = i % 3 == 0; c = (x, 5.0, rg.uniform(-.8, .8) * x * .3) if top else (x, rg.uniform(.7, 4.3), e * x * math.tan(.32)); r = rg.uniform(.28, .72); d = smax(d, -f.ball(c, r), .08)
    def tc(x, y, z): c = np.tile((.95, .80, .42), (len(x), 1)) * (.95 + .07 * wob(x, y, z, .9))[:, None]; e = np.minimum(np.abs(np.abs(z) * cos(.32) - x * sin(.32)), np.abs(5 - y)); c = lay(c, (.78, .55, .18), .8 * step(.06, .5, e)); return lay(c, (.66, .38, .12), step(10.75, 10.9, np.hypot(x, z)))
    return [solid(f, d, 'hard', 1500, sym=False, longest=1.6).tint(tc)]


def bluecheese():      # wedge 8 long with blue veins
    f = Field((-.3, 8.4), (-.2, 4.4), (-3.4, 3.4), .10); p = solid(f, wedgefield(8, .36, 4., f) + .05 * wob(f.X, f.Y, f.Z, 1.6), 'blue', 700, sym=False, longest=1.); v = lambda x, y, z: wob(x * 1.1, y * 1.6, z, 1.7) - .42 - .5 * (np.hypot(x, z) > 7.6); v2 = lambda x, y, z: wob(x + 9, y * 1.5, z + 4, 2.4) - .55
    return [paint(p, (.94, .91, .81), [(lambda x, y, z: np.hypot(x, z) - 7.7, (.84, .76, .58)), (lambda x, y, z: v(x, y, z) + .13, (.62, .70, .70)), (v2, (.50, .56, .56)), (v, (.26, .34, .40))])]


def cracker(): return [lathe([(0, 0), (0, 2.15), (.14, 2.3), (.26, 2.25), (.33, 1.9), (.36, 0)], 'cracker', 20, 'y').tint(lambda x, y, z: lay(np.tile((.90, .73, .45), (len(x), 1)), (.70, .43, .18), .9 * step(1.7, 2.3, np.hypot(x, z))))] + [lathe([(.35, .11), (.385, 0)], 'crust', 4, 'y', (r * cos(a), 0, r * sin(a))) for r, k in ((0, 1), (.85, 5), (1.55, 9)) for a in np.arange(k) / k * TAU]


def walnut(k):
    f = Field((-1.4, 1.4), (-.1, 2.3), (-1.7, 1.7), .07); c = (f.X, f.Y - 1.05, f.Z); d = (np.sqrt((c[0] / 1.08) ** 2 + (c[1] / 1.05) ** 2 + (c[2] / 1.32) ** 2) - 1) * 1.05; d = d - .09 * np.exp(-(c[0] / .10) ** 2) + .07 * wob(f.X + k * 5, f.Y, f.Z, 3.2)
    return [solid(f, d, 'nut', 240, sym=False, longest=1.).tint(lambda x, y, z: lay(np.tile((.72, .52, .32), (len(x), 1)), (.46, .29, .15), .8 * step(-.1, .6, wob(x + k * 5, y, z, 3.2))))]


def honeypot():      # yellow glazed pot, 8.9 high, full of honey, dipper standing in it, some honey down the side towards +X
    n = 30; p = turned_([(0, 3.1), (.12, 3.4), (.6, 4.15), (1.6, 4.75), (3, 5.0), (4.6, 5.02), (5.9, 4.72), (6.9, 4.15), (7.5, 3.72), (7.8, 3.62), (8.2, 3.82), (8.6, 3.95), (8.85, 3.8), (8.8, 3.45), (8.3, 3.2), (7.6, 3.2)], 'pot', n)
    p = p.tint(lambda x, y, z: lay(np.tile((.90, .68, .26), (len(x), 1)), (.55, .27, .08), np.maximum(.9 * step(6.6 - .9 * np.abs(np.sin(np.arctan2(z, x) * 3.5)), 7.5 - .5 * np.abs(np.sin(np.arctan2(z, x) * 3.5)), y), .5 * step(.9, 0, y)))); out = [p]
    h = lathe([(7.75, 3.3), (7.95, 2.6), (7.98, 0)], 'honey', 24, 'y'); out.append(h.tint(lambda x, y, z: lay(np.tile((.88, .52, .07), (len(x), 1)), (.62, .28, .02), step(1.2, 3.2, np.hypot(x, z)))))
    f = Field((2.6, 6.2), (-.1, 9.5), (-1.7, 1.7), .10); rr = np.hypot(f.X, f.Z); wall = np.interp(f.Y, [0, .6, 1.6, 3, 4.6, 5.9, 6.9, 7.5, 8.2, 8.8, 9.5], [3.4, 4.15, 4.75, 5, 5.02, 4.72, 4.15, 3.72, 3.85, 3.9, 3.7]); w = .30 + .30 * np.clip((f.Y - 5) / 4, 0, 1) + .28 * np.exp(-((f.Y - 1.6) / .8) ** 2)
    d = smax(smax(np.abs(f.Z - .1 * np.sin(f.Y)) - w, rr - wall - .26, .35), wall - rr - .20, .1); d = smax(d, smax(1.0 - f.Y, f.Y - 8.95, .3), .4); out.append(solid(f, d, 'honey', 420, sym=False, longest=1.4))
    M = rot('z', -.50); s = [(0, 0), (0, .5)]; [s.extend([(y, .52), (y + .06, r), (y + .36, r), (y + .42, .52)]) for y, r in zip(np.arange(.1, 3.3, .55), (.8, 1.0, 1.08, 1.05, .95, .75))]; out.append(lathe(s + [(3.5, .30), (11.6, .30), (12.0, .44), (12.4, .42), (12.6, 0)], 'wood', 12, 'y').moved(M, (-.6, 5.0, -.4)))
    return out


def turned_(prof, mat, n): return lathe(prof, mat, n, 'y', angle=48)
def cheeseknife(): return [extr([(0, -.35), (6.0, -.75), (7.4, -1.1), (6.9, -.2), (6.0, .45), (0, .35)], -.07, .07, 'steel').moved(rot('x', PI / 2)), lathe([(-5.4, 0), (-5.3, .42), (-4.4, .56), (-2, .44), (-.3, .46), (-.2, .36), (.1, .36), (.1, 0)], 'handle', 10, 'x'), disc(.52, .3, 'steel', 10, 'x', (-.1, 0, 0))]


def cheeses():      # everything on the board except the honey pot; +Z towards the player
    at = lambda q, a, t: [p.moved(rot('y', a), t) for p in q]; out = at(brie(), .15, (-7.0, 0, -5.2)); out += at(bluecheese(), .35, (-15.2, 0, 7.0)); out += at(hardcheese(), -.42, (1.6, 0, 1.2)); out += at(bunch(8.6, 2.7, .95, False, 8, 9, 6), .18, (.8, 0, 13.0))
    for i in range(6): out += [p.moved(rot('z', .12 * (i > 0)) @ rot('y', i * .5), (1.9 + i * .95, .02 + i * .27, -13.2 + i * .45)) for p in cracker()]
    for i, (x, z) in enumerate(((-4.6, 13.8), (-2.0, 15.6), (-6.6, 15.9))): out += at(walnut(i), i * 1.3, (x, 0, z))
    return out + at(cheeseknife(), .35, (-9.0, .55, -13.6))


# ------------------------------------------------------------------ bread
def flourrings(x, y, z, o=0.):      # marks of the proving basket
    r = np.hypot(x, z); return .75 * step(.25, .8, np.sin(r * 4.4 + .7 * wob(x + o, y, z, .5))) * step(9.6, 8.2, r) * (.75 + .35 * wob(x, y + o, z, .9))


def loaf():      # round country loaf, radius 10.3, 7.4 high, scored with a cross that has opened
    f = Field((-10.9, 10.9), (-.1, 8.1), (-10.9, 10.9), .13); r = np.hypot(f.X, f.Z); o = .16 * wob(f.X, f.Y, f.Z, .45); d = (np.sqrt((r / 10.2) ** 2 + (np.where(f.Y > 2.6, (f.Y - 2.6) / 4.9, (f.Y - 2.6) / 3.6)) ** 2) - 1) * 6 + o
    cr = 9 + r * 0
    for a in (.35, .35 + PI / 2): u, v = f.X * cos(a) + f.Z * sin(a), f.Z * cos(a) - f.X * sin(a); cr = np.minimum(cr, np.abs(v + .5 * np.sin(u * .5)) / np.maximum(.95 * np.clip(1 - (u / 8.4) ** 2, 0, 1), .35) - 1 + 4 * step(6.6, 8.6, np.abs(u)))
    d = d + .55 * np.clip(-cr, 0, 1) - .22 * np.exp(-((cr - .25) / .28) ** 2); d = smax(d, -f.Y, .5)
    def tc(x, y, z):
        c = mix((.62, .36, .15), (.43, .21, .07), .5 + .6 * wob(x, y, z, .55)); c = lay(c, (.93, .87, .76), flourrings(x, y, z)); k = 9 + x * 0
        for a in (.35, .35 + PI / 2): u, v = x * cos(a) + z * sin(a), z * cos(a) - x * sin(a); k = np.minimum(k, np.abs(v + .5 * np.sin(u * .5)) / np.maximum(.95 * np.clip(1 - (u / 8.4) ** 2, 0, 1), .35) - 1 + 4 * step(6.6, 8.6, np.abs(u)))
        c = lay(c, (.86, .64, .36), step(.05, -.25, k)); return lay(c, (.36, .17, .06), .8 * step(.10, .3, k) * step(.55, .3, k))
    return [solid(f, d, 'crust', 3800, sym=False, longest=1.6).tint(tc)]


def bread(k):      # slice lying flat, 17 x 11.6, 1.3 thick
    f = Field((-8.9, 8.9), (-.1, 1.5), (-6.4, 6.4), .09); e = f.plan([(-8.4, -4.2, 2.6), (8.4, -4.2, 2.6), (8.2, 1.2, 4), (4.2, 5.4, 4), (-4.2, 5.4, 4), (-8.2, 1.2, 4)], .5) + .10 * wob(f.X + 7 * k, 0, f.Z, .9); d = smax(e, np.abs(f.Y - .65) - .62 + .05 * wob(f.X, k, f.Z, 1.3), .25); rg = np.random.default_rng(k)
    for i in range(30): d = smax(d, -f.ball((rg.uniform(-7, 7), 1.3, rg.uniform(-3.4, 4)), rg.uniform(.18, .55), (1.5, .8, 1)), .08)
    def inside(x, z):
        P = np.stack([x, z], 1); from_ = fillet([(-8.4, -4.2, 2.6), (8.4, -4.2, 2.6), (8.2, 1.2, 4), (4.2, 5.4, 4), (-4.2, 5.4, 4), (-8.2, 1.2, 4)], .5); Q = np.array(from_)[:, :2]; A, B = Q, np.roll(Q, -1, 0); t = np.clip(((P[:, None] - A) * (B - A)).sum(2) / ((B - A) ** 2).sum(1), 0, 1); return np.linalg.norm(P[:, None] - A - t[..., None] * (B - A), axis=2).min(1)
    def tc(x, y, z): q = inside(x, z); c = mix((.95, .87, .70), (.88, .76, .54), .5 + .6 * wob(x + k, y, z, 1.4)); c = lay(c, (.70, .55, .33), .7 * (y < .95) * (y > .3) * (q > .9)); return lay(c, (.44, .22, .08), step(.62, .34, q))
    return [solid(f, d, 'crumb', 1500, sym=False, longest=1.4).tint(tc)]


def slices(): return [p.moved(rot('y', a) @ rot('x', t), (x, y, z)) for k, (x, y, z, a, t) in enumerate(((-.6, 0, -1.2, .10, 0), (.3, .80, .5, -.06, .12), (.9, 1.62, 2.0, -.24, .14))) for p in bread(k)]


def breadknife():      # serrated blade along +X, 17 long, wooden handle to -9
    e = [(x, -1.05 - (.12 if i % 2 else 0)) for i, x in enumerate(np.linspace(.2, 15.5, 45))]; V2, F2 = [], []
    for i in range(44): a, b = e[i], e[i + 1]; o = len(V2); V2 += [(a[0], .02, -a[1]), (b[0], .02, -b[1]), (b[0], .10, .55), (a[0], .10, .55), (b[0], .10, -.95), (a[0], .10, -.95)]; F2 += [[o, o + 1, o + 2], [o, o + 2, o + 3], [o + 3, o + 2, o + 4], [o + 3, o + 4, o + 5]]
    o = len(V2); V2 += [(15.5, .02, 1.05), (16.6, .05, .6), (17, .10, -.3), (16.7, .10, -.95), (15.5, .10, -.95)]; F2 += [[o, o + 1, o + 2], [o, o + 2, o + 3], [o, o + 3, o + 4]]; b = smooth_part(V2, F2, 'steel', 25); b.lit = .5
    h = [lathe([(-9.2, 0), (-9.1, .5), (-8.6, .72), (-6.5, .66), (-3.5, .60), (-1.2, .66), (-.2, .62), (0, .5), (.1, 0)], 'handle', 12, 'x').moved(np.diag([1, .8, 1.25]))] + [disc(.18, .05, 'gold', 8, 'y', (x, .53, 0)) for x in (-7.2, -4.6, -2)]; return [b.moved(t=(0, .05, 0)), bx((.2, 0, 0), (.6, .8, 1.7), 'steel')] + h


# ------------------------------------------------------------------ Riesling pie
PIE = [(0, 7.1), (.35, 7.45), (2.4, 7.75), (2.9, 7.9), (3.35, 7.75), (3.55, 7.2), (3.95, 6.4), (4.35, 4.6), (4.55, 2.6), (4.62, 1.45), (4.45, 1.15), (4.05, 1.05)]
def pie(a0, a1, n):      # pastry with a crimped rim, leaves on the lid and a hole for the jelly; angles from +Z
    t = np.linspace(a0, a1, n + 1); rows = []
    for h, r in PIE: k = np.exp(-((h - 2.9) / .55) ** 2) * (r > 6.8); q = np.abs(np.sin(t * 22)); rows.append(np.stack([(r + .30 * k * (q - .5)) * np.sin(t), h + .22 * k * (q - .4) + .06 * wob(r * np.sin(t), h, r * np.cos(t), .9), (r + .30 * k * (q - .5)) * np.cos(t)], 1))
    p = grid_part(rows, 'pastry', 60)
    def tc(x, y, z):
        r, t = np.hypot(x, z), np.arctan2(x, z); c = mix((.84, .56, .25), (.64, .35, .12), .5 + .7 * wob(x, y, z, .8)); c = lay(c, (.52, .25, .07), .8 * step(2.5, 3.1, y) * step(6.9, 7.8, r) * np.abs(np.sin(t * 22))); c = lay(c, (.90, .70, .40), .8 * step(2.2, .6, y)); return lay(c, (.50, .24, .07), .7 * step(2.1, 1.3, r))
    out = [p.tint(tc)]; m = int(round((a1 - a0) / TAU * 8)) or 1
    for i in range(m):      # pastry leaves
        a = a0 + (i + .5) / m * (a1 - a0); L = []
        for u in np.linspace(0, 1, 6): w = .62 * math.sin(PI * min(1, .06 + .92 * u)) ** .8; r = 3.0 + 3.1 * u; h = np.interp(r, [2.6, 4.6, 6.4, 7.2], [4.55, 4.35, 3.95, 3.55]); L.append([(j * w, h + (.22 if j == 0 else .06), r) for j in (-1, -.5, 0, .5, 1)])
        q = sheet(L, 'pastry'); q.lit = .5; out.append(q.tint(lambda x, y, z: lay(np.tile((.90, .62, .28), (len(x), 1)), (.58, .30, .10), step(.35, .0, np.abs(x)) * .55)).moved(rot('y', a)))
    if a1 - a0 < TAU - .01:
        outer = [(0, .02)] + [(r, h) for h, r in PIE[:-1]] + [(1.1, 4.0), (0, 4.0)]; meat = [(0, .5), (6.85, .5), (7.2, 2.3), (6.9, 3.0), (6.2, 3.35), (4.4, 3.65), (1.2, 3.72), (0, 3.72)]; jel = [(0, 3.45), (4.4, 3.38), (6.1, 3.1), (6.85, 2.75), (6.9, 3.0), (6.2, 3.35), (4.4, 3.65), (0, 3.75)]
        for a, s in ((a0, -1), (a1, 1)):
            f = cutstrip(meat, a, 'filling', s * .03); f = paint_spots(f, a, 17 + s); out += [cutstrip(outer, a, 'pastry', s * .002).tint(lambda x, y, z: np.tile((.90, .72, .44), (len(x), 1))), f, cutstrip(jel, a, 'jelly', s * .05)]
    return out


def cutstrip(P, a, mat, off):      # like cutface, for outlines that are not convex but whose radius grows and falls once: fine triangles for spots
    q = np.array(P, float); A, B = q, np.roll(q, -1, 0); area = lambda i, j, k: (q[j][0] - q[i][0]) * (q[k][1] - q[i][1]) - (q[j][1] - q[i][1]) * (q[k][0] - q[i][0]); idx = list(range(len(q))); F = []; sgn = 1 if sum(A[:, 0] * B[:, 1] - B[:, 0] * A[:, 1]) > 0 else -1
    while len(idx) > 3:      # ear clipping
        for t in range(len(idx)):
            i, j, k = idx[t - 1], idx[t], idx[(t + 1) % len(idx)]
            if area(i, j, k) * sgn > 1e-9 and not any(min(area(i, j, m) * sgn, area(j, k, m) * sgn, area(k, i, m) * sgn) > -1e-9 for m in idx if m not in (i, j, k)): F.append([i, j, k]); idx.pop(t); break
        else: break
    F.append(idx[:3]); M = np.stack([[sin(a), 0, cos(a)], [0, 1, 0], [cos(a), 0, -sin(a)]], 1); want = np.array([cos(a), 0, -sin(a)]) * (1 if off >= 0 else -1); V = np.c_[q, np.zeros(len(q))] @ M.T + np.array([cos(a), 0, -sin(a)]) * off; F = np.array(F)
    if np.cross(V[F[0, 1]] - V[F[0, 0]], V[F[0, 2]] - V[F[0, 0]]) @ want < 0: F = F[:, ::-1]
    p = Part(V, F, np.tile(want, (len(F), 3, 1)), mat); p.lit = .5; return p


def paint_spots(p, a, seed):      # bits of lean and fat in the filling
    f1 = lambda x, y, z: wob(x * 2.2 + seed, y * 2.6, z * 2.2, 1.5) - .38; f2 = lambda x, y, z: wob(x * 2.4, y * 2.6 + seed, z * 2.4, 1.7) - .50
    for ax in range(11): p = split(p, lambda x, y, z, k=ax: (x * sin(a) + z * cos(a) - .6 * (k + 1)) * .1)
    for k in range(5): p = split(p, lambda x, y, z, k=k: y - .5 * (k + 2))
    return paint(p, (.74, .47, .37), [(f1, (.58, .31, .24)), (f2, (.92, .80, .70))])


def wholepie():      # on its plate, a slice missing towards +Z
    pl = lathe([(h * 1.05, r * 1.24) for h, r in PLATE], 'porc', 46, 'y', angle=34); return [pl] + [p.moved(t=(0, .68, 0)) for p in pie(.42, TAU - .42, 100)]


def pieslice():      # small plate with the piece and a fork, tip of the piece towards +X
    out = [plate(.76, .8)]; q = pie(-.40, .40, 14); out += [p.moved(rot('y', -PI / 2 - .25), (3.9, .52, .6)) for p in q]; T = [bx((0, 0, 0), (2.0, .10, .13), 'steel').moved(t=(-1.2, .05, z)) for z in (-.36, 0, .36)]
    F = T + [bx((.1, .02, 0), (.8, .12, .86), 'steel'), tube([(.4, .03, 0), (1.4, .10, 0), (3, .22, 0), (6.4, .10, 0)], [.16, .13, .16, .26], 'steel', 6).moved(np.diag([1., .7, 1.6]))]; return out + [p.moved(rot('y', .12), (-1.0, 1.0, 4.1)) for p in F]


def pencil(): return [col(lathe([(-8.4, 0), (-8.4, .36), (-7.7, .38)], 'cracker', 10, 'x'), (.90, .52, .50)), lathe([(-7.7, .42), (-6.8, .42)], 'gold', 10, 'x'), col(lathe([(-6.8, .43), (6.6, .43)], 'handle', 6, 'x', angle=20), (.16, .40, .22)), lathe([(6.6, .43), (8.0, .14)], 'wood', 10, 'x'), col(lathe([(8.0, .14), (8.5, 0)], 'iron', 8, 'x'), (.12, .12, .13))]


# ------------------------------------------------------------------ linen and boat
def napkin():      # folded linen, 15 x 15, blue stripes along two edges
    f = Field((-8, 8), (0, 1.6), (-8, 8), .085); d = None
    for k, (dx, dz, a) in enumerate([(0, 0, 0), (.22, .16, .012), (-.14, .34, -.016)]):
        x, z = f.X * cos(a) + f.Z * sin(a) - dx, f.Z * cos(a) - f.X * sin(a) - dz; y = f.Y - (.20 + .32 * k + .07 * wob(f.X * .35, k * 3, f.Z * .35) + .14 * k * np.clip((z - 4) / 3, 0, 1) ** 2); q = smax(np.abs(x) - 7.3, np.abs(z) - 7.2, .7); e = smax(q, np.abs(y) - .14, .22); d = e if d is None else np.minimum(d, e)
    fold = np.maximum(np.hypot((f.Z + 7.0) * .8, f.Y - .52) - .48, np.abs(f.X) - 7.2); p = solid(f, smin(d, smax(fold, f.Z + 6.6, .1), .10), 'linen', 1100, sym=False, longest=3.); B = (.20, .36, .68)
    return [paint(p, (.95, .93, .88), [(lambda x, y, z: x - 5.6, B, .32), (lambda x, y, z: x - 4.75, B, .10), (lambda x, y, z: z - 5.5, B, .32), (lambda x, y, z: z - 4.65, B, .10)])]


def boat():      # excursion boat along X, bow +X, 16.6 long, stands on y = 0
    f = Field((-8.6, 8.8), (-.1, 2.5), (-2.8, 2.8), .08); t = np.clip((f.X - 3.2) / 5.2, 0, 1); sh = 1.72 + .5 * t ** 2; w = (2.42 * (1 - t ** 2.3) + .02) * (.86 + .14 * np.clip(f.Y / 1.4, 0, 1)); st = np.clip((-f.X - 7) / 1.3, 0, 1); d = smax(np.abs(f.Z) - w * (1 - .22 * st ** 2), np.maximum(f.Y - sh, -f.Y), .12); d = smax(smax(d, -f.X - 8.1 + .1 * f.Z ** 2 * .3, .3), f.X - 8.32, .05)
    d = smax(d, -smax(smax(np.abs(f.Z) - w + .16, 1.62 - f.Y, .02), -f.X - 7.8, .02), .03); h = solid(f, d * .8, 'hull', 1700, longest=2.); h = paint(h, (.96, .96, .94), [(lambda x, y, z: .42 - y, (.48, .11, .12)), (lambda x, y, z: y - 1.18 - .3 * np.clip((x - 3.2) / 5.2, 0, 1) ** 2, (.14, .32, .62), .14)])
    out = [h, bx((-1.0, 1.66, 0), (13.4, .06, 4.4), 'deck', skip=('-y',)), extr([(5.6, -2.0), (7.6, -.9), (8.0, 0), (7.6, .9), (5.6, 2.0)], -.03, .03, 'deck').moved(rot('x', PI / 2), (0, 1.72, 0))]
    def cabin(x0, x1, y0, y1, hw, n):
        o = [rbox(((x0 + x1) / 2, (y0 + y1) / 2, 0), (x1 - x0, y1 - y0, 2 * hw), .12, 'hull')]; b = (x1 - x0 - .3) / n
        for e in (-1, 1): o += [bx((x0 + .15 + (i + .5) * b, y0 + (y1 - y0) * .56, e * hw), (b * .80, (y1 - y0) * .52, .06), 'glass', skip=('-z' if e > 0 else '+z',)).tint(lambda x, y, z: mix((.10, .16, .24), (.34, .46, .56), step(y0, y1, y))) for i in range(n)]
        return o + [bx((x1, y0 + (y1 - y0) * .56, z), (.06, (y1 - y0) * .52, hw * .56), 'glass', skip=('-x',)).tint(lambda x, y, zz: mix((.10, .16, .24), (.34, .46, .56), step(y0, y1, y))) for z in (-hw * .62, 0, hw * .62)]
    out += cabin(-5.8, 4.2, 1.68, 3.45, 1.85, 9) + [rbox((-.8, 3.52, 0), (10.6, .14, 4.15), .05, 'hull')] + cabin(1.9, 4.1, 3.58, 4.95, 1.4, 2) + [rbox((3.0, 5.02, 0), (2.7, .14, 3.2), .05, 'navy')]
    for e in (-1, 1):
        out += [tube([(-6.0, y, e * 1.98), (1.8, y, e * 1.98)], .035, 'hull', 4) for y in (3.9, 4.25)] + [tube([(x, 3.55, e * 1.98), (x, 4.25, e * 1.98)], .035, 'hull', 4) for x in np.linspace(-6.0, 1.8, 7)] + [tube([(5.0, 2.0, e * 1.95), (5.0, 2.55, e * 1.95), (6.8, 2.7, e * 1.35), (8.1, 2.85, 0)], .035, 'hull', 4)]
        for k in range(5): out += [bx((-5.0 + k * 1.35, 3.88, e * 1.0), (.42, .08, 1.3), 'navy'), bx((-5.24 + k * 1.35, 4.10, e * 1.0), (.07, .40, 1.3), 'navy')]
        r = tube([(2.4 + .40 * cos(a), 2.4 + .40 * sin(a), e * 1.94) for a in np.linspace(0, TAU, 13)[:-1]], .11, 'orange', 5, True); out.append(facet(r, lambda x, y, z: (.96, .95, .92) if abs(math.atan2(y - 2.4, x - 2.4) % (PI / 2) - PI / 4) > .55 else (.92, .32, .08)))
    out += [tube([(-6.0, 4.25, -1.98), (-6.0, 4.25, 1.98)], .035, 'hull', 4), lathe([(3.55, .5), (4.4, .46), (4.6, .46), (4.75, .42), (4.75, .3)], 'navy', 12, 'y', (-7 + 6.6, 0, 0)), tube([(-7.6, 1.7, 0), (-7.9, 3.7, 0)], .05, 'hull', 5), tube([(3.0, 5.05, 0), (3.0, 6.3, 0)], .04, 'hull', 4), ball((3.0, 6.3, 0), .09, 'lampy', 6, 4), rbox((6.6, 1.98, 0), (.5, .35, .7), .08, 'iron')]
    for p in out[1:]: p.lit = max(p.lit, .45)
    core = rbox((-.4, 1.7, 0), (13.6, 3.2, 3.5), .2, 'hull'); return [join([core, bx((3, 4.2, 0), (2.0, 1.4, 2.6), 'hull')])] + out


PROPS = dict(vineg1=lambda: vine(1, False), vineg2=lambda: vine(2, False), viner1=lambda: vine(3, True), viner2=lambda: vine(4, True), leaf1=lambda: shape_leaf(1), leaf2=lambda: shape_leaf(2), bunch=lambda: bunch(13.2, 4.4, 1.05, True, 3, 9, 5), grapeplate=grapeplate, graper=lambda: grape(True), grapew=lambda: grape(False),
             house1=lambda: house(0), house2=lambda: house(1), house3=lambda: house(2), house4=lambda: house(3), winery=winery, church=church, tree1=lambda: tree(1), tree2=lambda: tree(2), barrel=barrel, fountain=fountain, peb1=lambda: pebble(1), peb2=lambda: pebble(2), peb3=lambda: pebble(3),
             cork=cork, mush=mush, corkscrew=corkscrew, cheeses=cheeses, honeypot=honeypot, loaf=loaf, slices=slices, breadknife=breadknife, pie=wholepie, pieslice=pieslice, napkin=napkin, pencil=pencil, boat=boat)
