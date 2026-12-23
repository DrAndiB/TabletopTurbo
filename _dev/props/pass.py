"""Switchback Pass: spruces, larches, dwarf pines, limestone blocks, the inn with its terrace, parked cars, chairlift, jetty and boat, viewpoint. In table units (1:100 diorama)."""
from vh_lib import *
from garden import mix, lay, step, wob, grey, sheet, join, cut_base, align
from gingerbread import col, facet, bx
from toybox import cap, chain, top, extr
cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 22 concrete, 25 stone in the instance's colour, 26 stone, 28 weathered wood along X, 37 needles in the instance's colour)
MAT.update(needle=((1, 1, 1), .95, 0, 0, 37), bark=((.30, .22, .16), .95, 0, 0, 0), lime=((1, 1, 1), .93, 0, 0, 25), larch=((.50, .33, .20), .82, 0, 0, 28), plank=((.62, .48, .34), .85, 0, 0, 28), shing=((.47, .42, .37), .92, 0, 0, 0), plast=((.93, .91, .86), .93, 0, 0, 0), stone=((.66, .63, .58), .95, 0, 0, 26),
           conc=((.70, .69, .66), .92, 0, 0, 22), green=((.15, .38, .21), .5, 0, .3, 0), white=((.94, .93, .90), .45, 0, .4, 0), glass=((.07, .10, .13), .08, 0, 1, 0), steel=((.62, .65, .68), .42, .7, 0, 0), roofm=((.33, .36, .40), .45, .5, .1, 0), red=((.78, .14, .11), .35, 0, .6, 0), dark=((.07, .07, .08), .6, 0, .2, 0),
           rub=((.06, .06, .065), .85, 0, 0, 0), petal=((.86, .13, .20), .6, 0, .1, 0), leaf=((.22, .42, .16), .8, 0, 0, 0), clay=((.70, .36, .24), .9, 0, 0, 0), beam=((.33, .21, .13), .8, 0, 0, 28), cpaint=((1, 1, 1), .24, 0, 1, 1), seat=((1, 1, 1), .42, 0, .5, 1), lampy=((1., .86, .55), .4, 0, .3, 0), brass=((.80, .60, .28), .35, .8, .2, 0), hair=((.30, .20, .13), .7, 0, .1, 0))


# ------------------------------------------------------------------ trees
def boughs(rg, V, F, N, C, c, ya, r, yt, nb, notch, bulge, dark, light, turn, jit=.14, keep=1.):      # one whorl: nb folded boughs from the stem at height ya to tips at yt, r away
    for i in range(nb):
        if rg.uniform() > keep: continue
        a = turn + (i + rg.uniform(-.18, .18)) / nb * TAU; h = PI / nb * rg.uniform(.92, 1.12); q = r * rg.uniform(1 - jit, 1 + jit); y = yt + rg.uniform(-.3, .3) * (ya - yt) * .5; rn = q * notch; P = lambda b, k, w: (c[0] + k * cos(b), c[1] + w, c[2] + k * sin(b)); o = len(V)
        yn = y + (ya - y) * (1 - notch) * .55
        V += [P(a, .05, ya + bulge), P(a, q, y), P(a - h, rn, yn), P(a + h, rn, yn)]; F += [[o, o + 1, o + 2], [o, o + 3, o + 1]]      # folded along its middle
        k = rg.uniform(.86, 1.08); C += [np.array(m, float) * k for m in (dark, light, mix3(dark, light, .30), mix3(dark, light, .30))]
        N += [(cos(a) * .3, 1, sin(a) * .3), (cos(a), .6, sin(a)), (cos(a - h), .1, sin(a - h)), (cos(a + h), .1, sin(a + h))]


def mix3(a, b, t): return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def needles(V, F, N, C):
    V, F, N, C = np.array(V, float), np.array(F), np.array(N, float), np.array(C, float); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); fl = fn[:, 1] < 0; F[fl] = F[fl][:, ::-1]; fn[fl] *= -1
    fn /= np.linalg.norm(fn, axis=1)[:, None] + 1e-9; n = N / np.linalg.norm(N, axis=1)[:, None]; m = n[F] * .75 + fn[:, None] * .45; p = Part(V, F, m / np.linalg.norm(m, axis=2, keepdims=True), 'needle'); p.C = np.clip(C[F], 0, 1); p.lit = .5; return p


def core(rg, n, y, r, k=.90, lo=.55):      # dark jagged cones inside the boughs: they alone cast the shadow, and nobody looks through the tree
    V, F, N, C = [], [], [], []
    for i in range(n - 1, -1, -2):
        q = r(i); o = len(V); m = 10; a0 = rg.uniform(0, TAU); V.append((0, min(19.6, y(i + 2.2)), 0)); N.append((0, 1, 0)); C.append((.16, .18, .17))
        for j in range(m): a = a0 + j / m * TAU; p = q * (k if j % 2 else lo) * rg.uniform(.9, 1.05); V.append((p * cos(a), y(i) - (.55 if j % 2 else .1) - .1 * q, p * sin(a))); N.append((cos(a), .4, sin(a))); C.append((.20, .22, .21))
        F += [[o, o + 1 + (j + 1) % m, o + 1 + j] for j in range(m)]
    return needles(V, F, N, C)


def spruce(seed, n=8, R=5.0):      # 20 high, drooping boughs
    rg = np.random.default_rng(seed); V, F, N, C = [], [], [], []; y = lambda k: 1.5 + 18.4 * (min(k, n) / n) ** .94; rad = lambda k: R * (1 - k / n) ** .82 + .28
    for k in range(n - 1, -1, -1):      # from the top down, so that the upper ones hide the lower
        t = k / n; r = rad(k); boughs(rg, V, F, N, C, (0, 0, 0), min(20, y(k + 1.75)), r, y(k) - .35 * r * .3, max(5, round(10 - 4.6 * t)), .66, .10 * r, (.30, .34, .32), (.80 + .2 * t,) * 3, k * 2.4 + rg.uniform(0, 1))
    return [core(rg, n, y, rad), needles(V, F, N, C), lathe([(-.6, .5), (3.2, .4), (3.2, 0)], 'bark', 5, 'y')]


def larch(seed, n=9, R=4.3):      # looser, with gaps and upswept tips
    rg = np.random.default_rng(seed); V, F, N, C = [], [], [], []; y = lambda k: 3.2 + 16.7 * (min(k, n) / n) ** .98; rad = lambda k: R * (1 - k / n) ** .75 + .3
    for k in range(n - 1, -1, -1):
        t = k / n; r = rad(k) * rg.uniform(.86, 1.1); boughs(rg, V, F, N, C, (0, 0, 0), min(20, y(k + 1.15)), r, y(k) + .06 * r, max(5, round(8 - 3 * t)), .52, .04 * r, (.36, .33, .30), (.92 + .08 * t,) * 3, k * 2.1 + rg.uniform(0, 1), .24, .93)
    return [core(rg, n, y, rad, .80, .4), needles(V, F, N, C), lathe([(-.6, .42), (8, .3), (17, .1), (17, 0)], 'bark', 5, 'y')]


def latsche(seed):      # dwarf mountain pine: a low mat of many upswept shoots, 2.2 in radius
    rg = np.random.default_rng(seed); V, F, N, C = [], [], [], []
    for i in range(8):
        a = i * 2.4 + rg.uniform(-.3, .3); q = .30 + 1.25 * math.sqrt(i / 7.5); c = (q * cos(a), 0, q * sin(a)); h = 1.35 - .32 * q + rg.uniform(-.12, .16); k = rg.uniform(.8, 1.05); boughs(rg, V, F, N, C, c, h, rg.uniform(.72, .95), h * .30, 7, .60, .0, (.42 * k, .46 * k, .40 * k), (k, k, .92 * k), rg.uniform(0, 1), .2)
    return [needles(V, F, N, C)]


# ------------------------------------------------------------------ limestone
def block(seed, tris):      # angular block, about 3 in radius, y = 0 at the ground
    rg = np.random.default_rng(seed); o = seed * 9.1; f = Field((-3.7, 3.7), (-1.3, 3.5), (-3.5, 3.5), .11); s = (3.1, 2.75, 2.7); d = (np.sqrt((f.X / s[0]) ** 2 + ((f.Y - .5) / s[1]) ** 2 + (f.Z / s[2]) ** 2) - 1) * 2.7
    for k in range(10):
        a = k / 10 * TAU * 2 + rg.uniform(-.35, .35); el = rg.choice([rg.uniform(-.15, .25), rg.uniform(.7, 1.4)]); n = np.array((cos(a) * cos(el), sin(el), sin(a) * cos(el))); r = rg.uniform(.60, .82) * math.sqrt(sum((n[i] * s[i]) ** 2 for i in range(3))); d = smax(d, f.X * n[0] + (f.Y - .5) * n[1] + f.Z * n[2] - r, .07)
    bed = f.Y + .22 * f.X * (1 if seed % 2 else -1) + .18 * wob(f.X + o, f.Y, f.Z, .6); d = d + .07 * wob(f.X + o, f.Y, f.Z, 1.4) + .10 * np.exp(-((bed / 1.05 + .5) % 1 - .5) ** 2 / .003); d = smax(d, -f.Y - 1.1, .1)
    def tc(x, y, z):
        b = y + .22 * x * (1 if seed % 2 else -1) + .18 * wob(x + o, y, z, .6); c = grey(.84 + .16 * wob(x + o, y, z, .7)); c = lay(c, (.52, .51, .50), .55 * np.exp(-((b / 1.05 + .5) % 1 - .5) ** 2 / .006)); c = lay(c, (.86, .78, .58), .35 * step(.45, .85, wob(x, y + o, z, 1.1))); c = lay(c, (.50, .56, .34), .6 * step(.35, .8, wob(x + o, y, z + 3, .8)) * step(.8, 1.8, y)); return c * (.72 + .28 * step(-.4, 1.4, y))[:, None]
    p = cut_base(solid(f, d, 'lime', tris, sym=False, longest=4, hard=26).tint(tc), -.6); p.lit = .3; return [p]


# ------------------------------------------------------------------ the inn
def shingles(w, z0, z1, rows, per, seed, M, t):      # one roof half: w down the slope along +X from the ridge, z along the ridge
    rg = np.random.default_rng(seed); out = []; s = w / rows; b = (z1 - z0) / per
    V, F, C = [], [], []
    for i in range(rows):
        for j in range(per + 1):
            a0 = z0 + (j - (i % 2) * .5) * b; a, e = max(z0, a0 + .035), min(z1, a0 + b - .035)
            if e - a < .12: continue
            x0, x1 = i * s - .12, (i + 1) * s + rg.uniform(-.05, .09); o = len(V); h = .16 + rg.uniform(-.02, .04); V += [(x0, .02, a), (x0, .02, e), (x1, h, e), (x1, h, a), (x1, h - .15, e), (x1, h - .15, a)]; F += [[o, o + 1, o + 2], [o, o + 2, o + 3], [o + 3, o + 2, o + 4], [o + 3, o + 4, o + 5]]
            k = rg.uniform(.72, 1.12); q = np.array((.47, .42, .37)) * k + (np.array((.10, .06, .0)) if rg.uniform() < .15 else 0); C += [q * .8, q * .8, q, q, q * .45, q * .45]
    p = smooth_part(V, F, 'shing', 20); p.C = np.clip(np.array(C)[p.F], 0, 1); p.lit = .5; return p.moved(M, t)


def small(c, size, mat, M=np.eye(3), skip=()): return bx((0, 0, 0), size, mat, skip=skip).moved(M, c)      # plain box about its own centre


def flowers(P, seed, out, r=.24):      # cushions of geraniums at points P
    rg = np.random.default_rng(seed); A = [ball(np.array(p) + rg.uniform(-.1, .1, 3), r * rg.uniform(.8, 1.2), 'petal' if i % 3 else 'leaf', 5, 3, (1, .8, 1)) for i, p in enumerate(P)]
    for m in ('petal', 'leaf'):
        q = [a for a in A if a.mat == m]
        if m == 'petal': [col(a, [(.84, .10, .18), (.92, .20, .32), (.95, .40, .52)][i % 3]) for i, a in enumerate(q)]
        if q: j = join(q); j.lit = .6; out.append(j)


def window(w, h, box=True, seed=0):      # facing +Z, centred on its middle
    o = [bx((0, 0, .01), (w, h, .06), 'glass', skip=('-z',))]; o += [bx((e * (w / 2 + .06), 0, .06), (.16, h + .3, .16), 'white', skip=('-z',)) for e in (-1, 1)] + [bx((0, e * (h / 2 + .06), .06), (w, .16, .16), 'white', skip=('-z',)) for e in (-1, 1)]
    o += [bx((0, 0, .06), (.08, h, .08), 'white', skip=('-z', '-y', '+y')), bx((0, h * .14, .06), (w, .07, .08), 'white', skip=('-z', '-x', '+x'))]
    for e in (-1, 1):
        x = e * (w / 2 + .16 + w * .27); o += [bx((x, 0, .10), (w * .52, h + .2, .09), 'green', skip=('-z',))] + [bx((x, k * h * .24, .155), (w * .38, h * .14, .05), 'green', skip=('-z',)) for k in (-1.4, -.47, .47, 1.4)]
    for q in o: q.lit = .55
    if box: o.append(bx((0, -h / 2 - .26, .26), (w + .3, .3, .36), 'beam', skip=('-z',))); flowers([(x, -h / 2 - .02, .28) for x in np.linspace(-w / 2, w / 2, 5)], seed, o, .2)
    return o


def inn_shadow(hw, hd, pitch, rise, slab):      # first part, hidden inside the others: a few boxes that cast the shadow of the whole house
    a, b = hw - .12, hd - .12; y = 9 + math.tan(pitch) * hw - .1; prof = [(-a, .2), (a, .2), (a, 8.9), (0, y), (-a, 8.9)]
    out = [extr(prof, -b, b, 'beam'), bx((0, 4.5, hd + .92), (17.4, .2, 1.8), 'beam'), bx((0, 5.95, hd + 1.77), (15.8, .3, .3), 'beam'), rbox((3.6, 11.9, -2.4), (1.4, 4.4, 1.4), .06, 'beam')]
    for e in (-1, 1): out.append(bx((slab / 2, -.12, 0), (slab - .1, .20, 15.1), 'beam').moved(rot('z', -pitch) if e > 0 else rot('y', PI) @ rot('z', -pitch), (0, 9 + rise + .12, 0)))
    return join(out)


def inn():      # 17 x 12, its gable with the balcony towards +Z
    hw, hd = 8.5, 6.; pitch = .46; run = hw + 1.6; rise = math.tan(pitch) * run; slab = run / cos(pitch); rg = np.random.default_rng(5)
    g = rbox((0, 2.05, 0), (17, 4.3, 12), .12, 'plast').tint(lambda x, y, z: lay(np.tile((.93, .91, .86), (len(x), 1)), (.68, .64, .56), .8 * step(1.4, .0, y))); g.lit = .35; out = [inn_shadow(hw, hd, pitch, rise, slab), g]
    out += [bx((0, .35, 0), (17.24, .7, 12.24), 'stone', skip=('-y',))]
    q = [bx((sx * (hw - (.42 if i % 2 else .62) + .07), .95 + i * .56, sz * (hd - (.62 if i % 2 else .42) + .07)), ((.84 if i % 2 else 1.24), .50, (1.24 if i % 2 else .84)), 'stone') for sx in (-1, 1) for sz in (-1, 1) for i in range(6)]; out.append(join(q))
    # timber storey: squared beams with rounded edges, their ends crossing at the corners
    n = 9; hb = 4.9 / n; prof = []; [prof.extend([(4.15 + i * hb + .03, 0.), (4.15 + i * hb + .10, .13), (4.15 + (i + 1) * hb - .10, .13), (4.15 + (i + 1) * hb - .03, 0.)]) for i in range(n)]
    for M, L, off in ((np.eye(3), hw, hd), (rot('y', PI), hw, hd), (rot('y', PI / 2), hd, hw), (rot('y', -PI / 2), hd, hw)):
        w = grid_part([[(-L, y, off + d), (L, y, off + d)] for y, d in prof], 'larch', 30, True)
        if (w.N[:, :, 2].mean()) < 0: w = grid_part([[(-L, y, off + d), (L, y, off + d)] for y, d in prof], 'larch', 30)
        w = w.moved(M).tint(lambda x, y, z: np.array((.54, .35, .21)) * (.78 + .32 * np.random.default_rng(3).uniform(size=40)[(np.clip((y - 4.15) / hb, 0, 8.99)).astype(int)])[:, None]); w.lit = .45; out.append(w)
    out.append(join([bx((sx * (hw + .05), 4.15 + (i + .5) * hb, sz * (hd + .05)), (.55, hb - .08, .55), 'beam') for sx in (-1, 1) for sz in (-1, 1) for i in range(n)]))
    for sz in (-1, 1):      # gables: upright boards
        P = np.linspace(-hw, hw, 25); tris = []
        for a, b in zip(P, P[1:]):
            a, b = a + .03, b - .03; ya, yb = 9 + math.tan(pitch) * (hw - abs(a)), 9 + math.tan(pitch) * (hw - abs(b)); z = sz * (hd + .02); Q = [(a, 9, z), (b, 9, z), (b, yb, z), (a, ya, z)]; tris.append(smooth_part(Q, [[0, 1, 2], [0, 2, 3]] if sz > 0 else [[0, 2, 1], [0, 3, 2]], 'larch', 20))
        k = join(tris); k = facet(k, lambda x, y, z: np.array((.47, .30, .18)) * (.8 + .3 * abs(sin(round((x + 8.5) / .708) * 5.3)))); k.lit = .5; Q = [(-hw, 9, sz * hd), (hw, 9, sz * hd), (0, 9 + math.tan(pitch) * hw, sz * hd)]; g0 = col(smooth_part(Q, [[0, 1, 2]] if sz > 0 else [[0, 2, 1]], 'beam', 20), (.14, .09, .06)); g0.lit = .5; out += [g0, k, bx((0, 9.0, sz * (hd + .1)), (17.2, .3, .3), 'beam')]
        out += window(1.1, 1.3, sz > 0, 40) if False else [m.moved(rot('y', 0 if sz > 0 else PI), (0, 10.9, sz * (hd + .06))) for m in window(1.1, 1.2, False)]
    for e in (-1, 1):
        M = rot('z', -pitch) if e > 0 else rot('y', PI) @ rot('z', -pitch); T = (0, 9 + rise + .12, 0)
        out.append(bx((slab / 2, -.12, 0), (slab, .26, 15.2), 'beam').moved(M, T)); out.append(shingles(slab, -7.7, 7.7, 13, 17, 7 + e, M, (0, 9 + rise + .16, 0)))
        for k, zz in enumerate((-5.4, -1.8, 1.7, 5.3)): out.append(ball((0, 0, 0), .42, 'stone', 6, 4, (1, .55, .8)).moved(t=(slab * (.45 + .1 * (k % 2)), .34, zz)) if True else rbox((0, 0, 0), (.8, .42, .62), .18, 'stone', M=rot('y', k)).moved(M, T))
        for sz in (-1, 1): out.append(bx((slab / 2, -.16, sz * 7.72), (slab + .2, .55, .16), 'larch').moved(M, T))
    out += [bx((0, 9 + rise + .28, 0), (.55, .3, 15.6), 'beam'), rbox((3.6, 11.9, -2.4), (1.5, 4.2, 1.5), .06, 'stone'), rbox((3.6, 14.05, -2.4), (1.95, .28, 1.95), .06, 'conc'), rbox((3.6, 14.75, -2.4), (1.7, .16, 1.7), .05, 'conc')] + [bx((3.6 + a * .6, 14.4, -2.4 + b * .6), (.22, .5, .22), 'conc', skip=('-y', '+y')) for a in (-1, 1) for b in (-1, 1)]
    for i, x in enumerate((-5.6, -2.0, 4.6)): out += [m.moved(t=(x, 2.35, hd + .05)) for m in window(1.3, 1.5, True, i)]
    for x in (-5.6, -2.0, 2.0, 5.6): out += [m.moved(t=(x, 6.9, hd + .14)) for m in window(1.3, 1.5, False)]
    for e in (-1, 1):
        for i, z in enumerate((-3, 1.5)): out += [m.moved(rot('y', e * PI / 2), (e * (hw + .14), 6.8, z)) for m in window(1.3, 1.5, True, 9 + i)]
    for z in (-3, 1.5): out += [m.moved(rot('y', PI / 2), (hw + .05, 2.3, z)) for m in window(1.3, 1.5, True, 13)]
    # door in a stone arch, a lantern, a step
    A = [(1.0 * cos(a), 1.95 + 1.0 * sin(a)) for a in np.linspace(0, PI, 9)]; out += [extr([(-1.0, .3), (1.0, .3)] + A, 0, .1, 'larch').moved(t=(1.4, 0, hd))]
    out.append(join([small((1.4 + 1.2 * cos(a), 1.95 + 1.2 * sin(a), hd + .1), (.42, .47, .3), 'stone', rot('z', a)) for a in np.linspace(0, PI, 8)] + [small((1.4 + e * 1.2, .5 + k * .55, hd + .1), (.44, .5, .3), 'stone') for e in (-1, 1) for k in range(3)]))
    out += [rbox((1.4, .12, hd + .5), (2.6, .24, 1.0), .05, 'stone'), ball((1.4 + .7, 1.4, hd + .16), .08, 'brass', 8, 5), rbox((2.95, 2.9, hd + .4), (.3, .45, .3), .05, 'lampy'), rbox((2.95, 3.2, hd + .4), (.42, .12, .42), .04, 'dark'), bx((2.95, 3.3, hd + .2), (.07, .07, .45), 'dark')]
    # balcony with carved balusters and geraniums
    bz = hd + 1.75; out += [rbox((0, 4.5, hd + .92), (17.6, .26, 1.9), .05, 'plank')] + [bx((x, 4.2, hd + .85), (.32, .4, 1.7), 'beam') for x in np.linspace(-7.6, 7.6, 6)]
    B = [(-.2, 0), (.2, 0), (.2, .2), (.09, .36), (.2, .52), (.09, .68), (.2, .84), (.2, .98), (-.2, .98), (-.2, .84), (-.09, .68), (-.2, .52), (-.09, .36), (-.2, .2)]
    out.append(join([extr(B, 0, .07, 'larch').moved(t=(x, 4.66, bz - .04)) for x in np.linspace(-8.4, 8.4, 30)])); out += [bx((0, 5.7, bz), (17.7, .14, .26), 'beam'), bx((0, 4.7, bz), (17.7, .12, .16), 'beam')] + [bx((e * 8.72, 5.2, hd + .9), (.12, 1.0, 1.7), 'larch') for e in (-1, 1)]
    out += [bx((e * 4.3, 5.98, bz + .02), (7.6, .40, .44), 'beam') for e in (-1, 1)]; flowers([(x, 6.28 + .08 * (i % 2), bz + .1 * (-1) ** i) for i, x in enumerate(np.r_[np.linspace(-7.9, -.7, 17), np.linspace(.7, 7.9, 17)])], 21, out, .30)
    # firewood under the eaves on the east side
    W = [lathe([(-.45, 0), (-.45, .2), (.45, .2), (.45, 0)], 'bark', 6, 'x', (0, .25 + j * .36, i * .40 + (j % 2) * .2)) for j in range(5) for i in range(9 - j % 2)]
    for p in W: facet(p, lambda x, y, z: (.72, .56, .36) if abs(abs(x) - .45) < .01 else (.34, .25, .18))
    w = join(W); w.lit = .4; out.append(w.moved(t=(-hw - .55, 0, -1.6))); return out


def terrace():      # parasol 3.7 high over a round table with two benches and beer
    n = 16; R = []
    for k in range(4): q = k / 3; R.append([(cos(a) * 1.95 * q * (1 - .03 * (i % 2)), 3.72 - .74 * q ** 1.25 - (.05 * (i % 2)) * q, sin(a) * 1.95 * q * (1 - .03 * (i % 2))) for i, a in enumerate(np.linspace(0, TAU, n + 1))])
    R.append([(p[0] * 1.01, p[1] - .22, p[2] * 1.01) for p in R[-1]]); c = sheet(R, 'red'); c = facet(c, lambda x, y, z: (.80, .13, .13) if int((math.atan2(z, x) % TAU) / TAU * 8) % 2 else (.95, .93, .88)); c.lit = .6
    out = [c, lathe([(0, .07), (3.7, .07), (3.95, .05), (3.95, 0)], 'white', 6, 'y'), lathe([(.86, 0), (.86, .98), (.98, 1.0), (1.0, .96), (1.0, 0)], 'plank', 18, 'y'), lathe([(0, .5), (.12, .48), (.14, .1), (.86, .1)], 'dark', 10, 'y')]
    for e in (-1, 1): out += [small((0, .52, e * 1.35 + k * .2), (1.9, .09, .17), 'plank') for k in (-1, 0, 1)] + [bx((x, .24, e * 1.35), (.12, .48, .5), 'dark') for x in (-.7, .7)]
    for x, z in ((.45, .35), (-.4, .5), (.3, -.5), (-.55, -.3)): out += [lathe([(1.0, 0), (1.0, .11), (1.26, .11), (1.26, 0)], 'brass', 8, 'y', (x, 0, z)), disc(.115, .1, 'white', 8, 'y', (x, 1.30, z))]
    return out


def car():      # small hatchback along X, front +X, 4 long; paint in the instance's colour
    f = Field((-2.2, 2.2), (.1, 2.1), (-1.1, 1.1), .045); d = f.side([(-1.95, .32, .1), (-2.0, .85, .2), (-1.86, 1.16, .15), (.78, 1.18, .2), (1.72, 1.0, .25), (1.99, .74, .2), (1.94, .32, .1)]); w = .93 - .10 * np.clip((np.abs(f.X) - 1.2) / .8, 0, 1) ** 2 - .05 * np.clip(f.Y - .8, 0, 1); d = smax(d, np.abs(f.Z) - w, .22)
    for x in (-1.24, 1.26): d = smax(d, -np.maximum(f.cyl_z(x, .38, .47), .55 - np.abs(f.Z)), .05)
    g = f.side([(-1.72, 1.05, .05), (-1.42, 1.80, .2), (.08, 1.82, .3), (.95, 1.08, .05)]); tw = .80 - .20 * np.clip((f.Y - 1.1) / .75, 0, 1); gl = smax(g, np.abs(f.Z) - tw, .12); rf = smax(smax(f.side([(-1.50, 1.70, .04), (-1.42, 1.86, .1), (.06, 1.88, .15), (.24, 1.72, .04)]), np.abs(f.Z) - .66, .12), -f.Y + 1.7, .02)
    pil = [cap(f, (-1.66, 1.1, e * .76), (-1.42, 1.78, e * .60), .075) for e in (-1, 1)] + [cap(f, (.92, 1.1, e * .76), (.12, 1.80, e * .60), .05) for e in (-1, 1)] + [cap(f, (-.42, 1.1, e * .795), (-.42, 1.80, e * .61), .045) for e in (-1, 1)]; rf = np.minimum(rf, np.minimum.reduce(pil))
    out = [solid(f, d, 'cpaint', 460, longest=1.2), solid(f, gl, 'glass', 130, longest=2), solid(f, rf, 'cpaint', 300, longest=1.6)]
    for x in (-1.24, 1.26):
        for e in (-1, 1): out += [disc(.38, .26, 'rub', 12, 'z', (x, .38, e * .80), .05), disc(.23, .06, 'steel', 8, 'z', (x, .38, e * .93), .02)]
    out += [small((1.93, .78, e * .60), (.14, .18, .34), 'lampy') for e in (-1, 1)] + [small((-1.95, .88, e * .66), (.12, .26, .20), 'red') for e in (-1, 1)] + [small((1.97, .44, 0), (.12, .16, 1.5), 'dark'), small((-1.98, .44, 0), (.12, .16, 1.5), 'dark'), bx((-2.03, .66, 0), (.02, .14, .55), 'white'), bx((2.04, .48, 0), (.02, .13, .55), 'white')] + [small((.62, 1.16, e * .98), (.16, .14, .2), 'cpaint') for e in (-1, 1)]
    return out


def bollard(): b = lathe([(0, .27), (.08, .27), (.12, .22), (.88, .20), (1.02, .14), (1.08, 0)], 'white', 10, 'y'); return [facet(b, lambda x, y, z: (.94, .93, .90)), lathe([(.62, .2), (.62, .235), (.84, .23), (.84, .2)], 'red', 10, 'y')]


# ------------------------------------------------------------------ the chairlift
def chair():      # two-seater; hangs from the origin, seat in the instance's colour, faces +X
    s = [small((.0 + k * .22, -2.62 + .02 * k, 0), (.19, .07, 1.5), 'seat') for k in range(4)] + [small((-.28 - .035 * k, -2.42 + k * .25, 0), (.07, .20, 1.5), 'seat') for k in range(3)]
    return [join(s), tube([(0, .08, 0), (0, -.2, 0), (-.42, -.7, 0), (-.42, -1.65, 0)], .055, 'steel', 4, round_=.25), tube([(-.42, -1.65, -.78), (-.42, -1.65, .78)], .05, 'steel', 4)] + [tube([(-.42, -1.65, e * .78), (-.32, -2.66, e * .78), (.70, -2.66, e * .78)], .045, 'steel', 4, round_=.2) for e in (-1, 1)] + [tube([(-.36, -2.0, e * .70), (.72, -2.12, e * .70), (.86, -3.02, e * .70)], .035, 'steel', 3, round_=.2) for e in (-1, 1)] + [tube([(.72, -2.12, -.7), (.72, -2.12, .7)], .04, 'steel', 3), tube([(.86, -3.02, -.7), (.86, -3.02, .7)], .045, 'dark', 3), small((0, .08, 0), (.34, .22, .2), 'dark')]


def station():      # lift station, the line leaves towards +X; bull wheel at (1, 6.6), roof on posts
    out = [rbox((-1.6, 1.8, 0), (7, 3.6, 6), .10, 'conc'), bx((-1.6, 3.66, 0), (7.2, .14, 6.2), 'plank', skip=('-y',))]
    out += [bx((-3.75, 3.72 + .28 * i + .14, 0), (2.5, .26, 4.6), 'larch', skip=('-y', '+y')) for i in range(10)] + [bx((-3.75, 6.58, 0), (2.8, .16, 4.9), 'plank')]; W = window(1.2, 1.1, False)[:7]
    out += [m.moved(rot('y', PI / 2), (-2.49, 5.4, z)) for m in W for z in (-1.3, 1.3)] + [m.moved(rot('y', 0 if e > 0 else PI), (-3.75, 5.4, e * 2.32)) for m in W for e in (-1, 1)]
    for e in (-1, 1): out += [tube([(x, 0, e * 3.2), (x, 8.3, e * 3.2)], .17, 'steel', 8) for x in (-4.6, 2.2)] + [bx((-1.2, 8.05, e * 3.2), (8.2, .34, .22), 'steel'), tube([(2.2, 6.9, e * 3.2), (1.0, 8.0, e * 3.2)], .08, 'steel', 6), tube([(-4.6, 6.9, e * 3.2), (-3.4, 8.0, e * 3.2)], .08, 'steel', 6)]
    # standing-seam roof, slightly pitched
    for e in (-1, 1):
        M = rot('x', e * .16); out.append(bx((0, 0, e * 1.95), (8.8, .14, 3.95), 'roofm').moved(M, (-1.3, 8.95, 0))); out += [bx((x, .11, e * 1.95), (.09, .10, 3.95), 'roofm', skip=('-y',)).moved(M, (-1.3, 8.95, 0)) for x in np.linspace(-4.2, 4.2, 9)]
    out += [bx((-1.3, 9.02, 0), (8.9, .14, .4), 'roofm'), bx((-1.2, 8.25, 0), (8.0, .4, .5), 'steel')]
    # bull wheel with spokes, its shaft and the drive in a red housing
    out += [lathe([(6.42, 1.45), (6.42, 1.80), (6.55, 1.82), (6.60, 1.70), (6.65, 1.82), (6.78, 1.80), (6.78, 1.45), (6.42, 1.45)], 'red', 28, 'y', (1, 0, 0)), lathe([(6.35, 0), (6.35, .36), (6.85, .36), (6.85, .2), (8.2, .2)], 'steel', 12, 'y', (1, 0, 0))] + [bx((.95, 6.6, 0), (1.5, .18, .2), 'red').moved(rot('y', a), (1, 0, 0)) for a in np.linspace(0, TAU, 7)[:-1]]
    out += [rbox((-.9, 7.45, 0), (1.9, 1.1, 1.5), .15, 'red'), rbox((-.9, 8.03, 0), (1.5, .12, 1.1), .05, 'dark')]
    out += [bx((1.86, .45 + k * .5, 0), (.3, .12, 1.4), 'steel') for k in range(0)] + [bx((-1.6 + .7 * k, .3 + .55 * k, 3.45), (.72, .14, 1.0), 'conc') for k in range(6)] + [tube([(-2.0, 1.2, 3.95), (2.3, 4.6, 3.95)], .05, 'steel', 5)] + [bx((-1.3 + k * 1.5, 4.2, -2.95), (.09, 1.0, .09), 'steel') for k in range(3)] + [bx((.2, 4.72, -2.95), (3.2, .1, .1), 'red')]; return out


def brighten(parts, k=.3):      # joints and undersides, where corners lie inside other parts
    for p in parts: p.lit = max(p.lit, k)
    return parts


def pylon(): p = lathe([(0, .62), (.03, .62), (.03, .56), (.5, .50), (1.0, .42), (1.0, 0)], 'steel', 12, 'y'); return [p]      # height 1, stretched
def pylonfoot(): return [lathe([(-.4, .98), (.34, .92), (.42, .84), (.42, 0)], 'conc', 14, 'y'), lathe([(.42, .80), (.52, .80), (.52, 0)], 'steel', 14, 'y')] + [small((.70 * cos(a), .56, .70 * sin(a)), (.13, .2, .13), 'dark') for a in np.linspace(0, TAU, 9)[:-1]]


def pylonhead():      # crossarm with roller trains, y = 0 at the rope's height
    out = [small((0, .55, 0), (.42, .42, 5.0), 'steel'), small((0, .55, 0), (.9, .7, .9), 'steel')]
    for e in (-1, 1):
        out += [small((0, .12, e * 1.75), (2.5, .20, .12), 'dark'), bx((0, .34, e * 1.75), (.2, .4, .2), 'steel')] + [disc(.19, .14, 'rub', 8, 'z', (x, -.03, e * 1.75), .03) for x in (-1.05, -.35, .35, 1.05)]
        out += [bx((0, .82, e * 2.0), (1.1, .06, .8), 'steel')] + [tube([(x, .84, e * 1.62), (x, 1.62, e * 1.62)], .035, 'steel', 4) for x in (-.5, .5)] + [tube([(-.5, 1.62, e * 1.62), (.5, 1.62, e * 1.62)], .04, 'red', 4)]
    return out


# ------------------------------------------------------------------ lake and viewpoint
def jetty():      # 2.4 wide, runs from z = -.6 to 7.4
    rg = np.random.default_rng(4); out = [small((rg.uniform(-.04, .04), .17 + rg.uniform(-.012, .012), -.3 + i * .515), (2.4, .12, .47), 'plank', rot('y', rg.uniform(-.02, .02))) for i in range(15)]; [col(p, np.array((.60, .47, .33)) * rg.uniform(.78, 1.1)) for p in out]; out = [join(out)]
    out += [bx((e * .9, .02, 3.4), (.16, .18, 7.8), 'beam') for e in (-1, 1)] + [lathe([(-1.6, .15), (.62, .15), (.70, .10), (.70, 0)], 'beam', 8, 'y', (e * 1.18, 0, z)) for e in (-1, 1) for z in (.4, 3.6, 6.9)]
    out.append(tube([(1.18, .5, 6.9), (1.5, .16, 6.3), (1.18, .5, 3.6)], .035, 'white', 5, round_=.4)); return out


def boat():      # rowing boat along Z, bow +Z, 4.8 long
    f = Field((-1.15, 1.15), (-.25, .9), (-2.5, 2.5), .05); t = np.clip(f.Z / 2.35, -1, 1); w = .92 * (1 - np.where(t > 0, np.abs(t) ** 2.4, .35 * np.abs(t) ** 3)); sh = .58 + .16 * t ** 2; keel = -.12 + .30 * np.clip(t, 0, 1) ** 3
    hull = lambda g: np.maximum(np.maximum((np.sqrt((f.X / np.maximum(w - g, .02)) ** 2 + np.clip((sh + .1 - f.Y) / np.maximum(sh + .1 - keel - g, .05), 0, 9) ** 3.2) - 1) * np.maximum(w - g, .05) * .6, np.abs(f.Z) - 2.35 + g), keel + g - f.Y)
    d = np.maximum(np.maximum(hull(0), -hull(.085)), f.Y - sh); p = solid(f, d, 'white', 900, longest=1.2).tint(lambda x, y, z: lay(np.tile((.93, .91, .86), (len(x), 1)), (.16, .33, .52), step(.47, .50, y - .16 * (z / 2.35) ** 2) * 1.)); p.lit = .35
    out = [p] + [rbox((0, .38, z), (1.62 - .1 * abs(z), .07, .34), .02, 'plank') for z in (-1.35, .1)] + [rbox((0, .02, -.2), (.9, .05, 3.0), .02, 'plank')]
    for e in (-1, 1): out += [tube([(e * .72, .70, -1.5), (e * .60, .70, 1.0)], .045, 'plank', 6), rbox((e * .58, .70, 1.45), (.2, .035, .95), .01, 'plank')]
    return out


def view():      # flagstones, railing over the gorge at z = -2, telescope and bench; 9 x 4.2
    rg = np.random.default_rng(8); S = []
    for i in range(3):
        x = -4.5
        while x < 4.4: w = min(rg.uniform(1.0, 1.9), 4.5 - x); S.append(col(small((x + w / 2, .05, -1.4 + i * 1.4), (w - .08, .14, 1.32), 'stone', skip=('-y',)), np.array((.70, .67, .61)) * rg.uniform(.82, 1.08))); x += w
    out = [join(S)] + [tube([(x, 0, -2.0), (x, 1.12, -2.0)], .06, 'dark', 6) for x in np.linspace(-4.2, 4.2, 6)] + [tube([(-4.3, y, -2.0), (4.3, y, -2.0)], r, 'dark', 6) for y, r in ((1.14, .075), (.75, .035), (.42, .035))]
    out += [lathe([(.1, .34), (.2, .32), (.24, .14), (1.2, .12), (1.25, .2), (1.35, .2), (1.35, 0)], 'green', 12, 'y', (2, 0, -1.0)), lathe([(-.62, 0), (-.62, .16), (-.5, .2), (.35, .27), (.42, .33), (.62, .33), (.62, 0)], 'green', 14, 'z').moved(rot('x', PI - .18), (2, 1.62, -1.05)), rbox((2, 1.05, -.85), (.26, .34, .12), .03, 'brass')]
    out += [small((-2, .55, -.62 + k * .21), (2.6, .08, .18), 'plank') for k in range(3)] + [small((-2, .82 + k * .24, -.78 - .05 * k), (2.6, .19, .07), 'plank') for k in range(2)] + [tube([(-2 + e, 1.2, -.86), (-2 + e, .5, -.72), (-2 + e, .5, -.1), (-2 + e, .08, -.1)], .05, 'dark', 5, round_=.1) for e in (-1.05, 1.05)] + [bx((-2 + e, .28, -.72), (.09, .46, .09), 'dark') for e in (-1.05, 1.05)]; return out


# ------------------------------------------------------------------ on the workbench
def tinlid():      # lid of an enamel tin with a drip, radius 1.82, in the instance's colour
    l = lathe([(-.16, 1.80), (-.12, 1.86), (.10, 1.86), (.16, 1.76), (.03, 1.56), (.02, 1.25), (.07, 1.18), (.07, 0)], 'seat', 22, 'y'); return [l, ball((1.80, -.3, .3), .16, 'seat', 7, 5, (.7, 2.4, 1)), ball((1.70, -.15, .75), .13, 'seat', 7, 5, (.7, 1.6, 1)), lathe([(-.34, 1.76), (-.30, 1.83), (-.24, 1.83), (-.20, 1.76)], 'steel', 30, 'y')]


def brush():      # along X, hairs at +X, handle 17 long in the instance's colour
    return [lathe([(-17, 0), (-16.8, .13), (-14, .17), (-6, .30), (-2, .36), (0, .26), (0, 0)], 'seat', 12, 'x'), lathe([(-.1, .27), (0, .31), (.5, .30), (.55, .33), (.7, .33), (.75, .30), (1.9, .27), (1.9, 0)], 'brass', 12, 'x'), lathe([(1.8, .25), (2.4, .31), (3.0, .24), (3.6, .03)], 'hair', 10, 'x').tint(lambda x, y, z: mix((.34, .24, .16), (.62, .64, .66), step(2.7, 3.2, x)))]


PROPS = dict(spruce1=lambda: spruce(1), spruce2=lambda: spruce(2, 9, 4.6), spruce3=lambda: spruce(3, 8, 5.4), larch1=lambda: larch(4), larch2=lambda: larch(5, 8, 4.7), latsche1=lambda: latsche(6), latsche2=lambda: latsche(7), block1=lambda: block(1, 230), block2=lambda: block(2, 230), block3=lambda: block(3, 230), lump1=lambda: block(4, 60), lump2=lambda: block(5, 60),
             inn=lambda: brighten(inn()), terrace=terrace, car=car, bollard=bollard, chair=chair, station=lambda: brighten(station()), pylon=pylon, pylonfoot=pylonfoot, pylonhead=pylonhead, jetty=jetty, boat=boat, view=view, tinlid=tinlid, brush=brush)
