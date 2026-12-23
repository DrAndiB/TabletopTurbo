"""Garden table: pots and plants, flowers, stones, watering can, sprinkler, gnome, sandpit toys, snail, ladybird, jump. In table units (about 1 cm)."""
from vh_lib import *
RNG = np.random.default_rng(12); U = RNG.uniform
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 25 pebble in the instance's colour, 26 stone, 27 fired clay, 28 weathered wood along X, 29 sand)
MAT.update(peb=((1, 1, 1), .62, 0, .12, 25), stone=((.66, .63, .57), .9, 0, 0, 26), clay=((.76, .41, .25), .88, 0, 0, 27), brick=((.66, .29, .20), .92, 0, 0, 27), wood=((.62, .50, .37), .84, 0, 0, 28), sand=((.88, .76, .54), .97, 0, 0, 29),
           soil=((.20, .135, .09), .97, 0, 0, 27), leafy=((.30, .50, .17), .66, 0, .05, 0), stem=((.36, .54, .22), .6, 0, .1, 0), any=((1, 1, 1), .5, 0, .25, 1), anydry=((1, 1, 1), .8, 0, 0, 1), petal=((.97, .97, .95), .6, 0, .05, 0), eyeY=((.96, .72, .10), .7, 0, 0, 0),
           zinc=((.70, .73, .74), .40, .72, 0, 0), zincd=((.52, .55, .57), .46, .75, 0, 0), brass=((.80, .62, .28), .30, 1, 0, 0), hole=((.05, .04, .03), .9, 0, 0, 0), nail=((.36, .33, .31), .5, .8, 0, 0),
           green=((.13, .46, .20), .38, 0, .5, 0), yellow=((.96, .75, .14), .34, 0, .6, 0), orange=((.93, .36, .08), .38, 0, .5, 0), redp=((.87, .16, .11), .32, 0, .6, 0), bluep=((.12, .42, .84), .30, 0, .6, 0), greenp=((.14, .64, .32), .34, 0, .6, 0), blackp=((.07, .07, .075), .55, 0, .2, 0),
           coat=((.15, .37, .64), .40, 0, .7, 0), hat=((.80, .13, .10), .40, 0, .7, 0), skin=((.93, .71, .55), .45, 0, .6, 0), beard=((.95, .93, .88), .55, 0, .4, 0), boot=((.25, .15, .09), .42, 0, .6, 0), trouser=((.42, .36, .22), .6, 0, .4, 0), belt=((.14, .10, .07), .45, 0, .5, 0), eye=((.03, .03, .035), .12, 0, 1, 0), iron=((.13, .13, .14), .5, .6, 0, 0), flame=((1, .72, .30), .5, 0, 0, 20),
           slug=((.66, .57, .44), .30, 0, .8, 0), shell=((.70, .46, .24), .28, 0, .9, 0), lady=((.82, .06, .06), .18, 0, 1, 0), ladyb=((.05, .045, .045), .25, 0, .9, 0), ladyw=((.95, .95, .93), .3, 0, .6, 0), cream=((.93, .88, .78), .6, 0, .1, 0), gill=((.80, .70, .56), .8, 0, 0, 0))
mix = lambda a, b, t: np.array(a, float)[None] * (1 - np.clip(t, 0, 1))[:, None] + np.array(b, float)[None] * np.clip(t, 0, 1)[:, None]
lay = lambda c, b, t: c * (1 - np.clip(t, 0, 1))[:, None] + np.array(b, float)[None] * np.clip(t, 0, 1)[:, None]
step = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
_W = [(RNG.normal(size=3) * f, U(0, TAU)) for f in (.5, .5, .8, .8, 1.3, 1.3, 2, 2)]
def wob(x, y, z, f=1.): return sum(np.sin((k[0] * x + k[1] * y + k[2] * z) * f + p) for k, p in _W) / 4      # smooth irregularity, about -1 to 1
def grey(k): return np.repeat(np.asarray(k, float)[:, None], 3, 1)


def sheet(P, mat, tint=None, up=(0, 1, 0), angle=70):      # one-sided thin surface, front towards `up`; drawn with the two-sided material
    p = grid_part(P, mat, angle); n = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]).sum(0)
    if n @ np.array(up, float) < 0: p = grid_part(P, mat, angle, True)
    p.lit = .25
    if tint is not None: t = np.asarray(tint, float).reshape(-1, 3); p.C = np.clip(t[p.F], 0, 1)
    return p


def join(parts):      # one part out of several with the same material
    C = None if any(p.C is None for p in parts) else np.concatenate([p.C for p in parts]); F, off = [], 0
    for p in parts: F.append(p.F + off); off += len(p.V)
    q = Part(np.concatenate([p.V for p in parts]), np.concatenate(F), np.concatenate([p.N for p in parts]), parts[0].mat); q.C, q.lit = C, max(p.lit for p in parts); return q


def split(p, fn, at=0.):      # cuts the triangles along the line fn(x, y, z) = at, so that a colour can end there with a crisp edge; not at jumps of fn, where an area is only switched off
    v = fn(*p.V.T) - at; v = np.where(np.abs(v) < 1e-3, 0, v); S = v[p.F]; mixed = (S.min(1) < 0) & (S.max(1) > 0) & (np.ptp(S, 1) < 6); V, F, N, C, new = list(p.V), [], [], [], {}
    for t in np.flatnonzero(mixed):
        poly = []
        for j in range(3):
            k = (j + 1) % 3; a, b = p.F[t, j], p.F[t, k]; poly.append((a, v[a], p.N[t, j], None if p.C is None else p.C[t, j]))
            if v[a] * v[b] < 0:
                q = v[a] / (v[a] - v[b]); key = (min(a, b), max(a, b))
                if key not in new: new[key] = len(V); V.append(p.V[a] + q * (p.V[b] - p.V[a]))
                n = p.N[t, j] + q * (p.N[t, k] - p.N[t, j]); poly.append((new[key], 0., n / np.linalg.norm(n), None if p.C is None else p.C[t, j] + q * (p.C[t, k] - p.C[t, j])))
        for side in (1, -1):
            r = [c for c in poly if c[1] * side >= 0]
            for i in range(1, len(r) - 1): T = (r[0], r[i], r[i + 1]); F.append([c[0] for c in T]); N.append([c[2] for c in T]); C.append([c[3] for c in T])
    q = Part(np.array(V), np.concatenate([p.F[~mixed], np.array(F, int).reshape(-1, 3)]), np.concatenate([p.N[~mixed], np.array(N, float).reshape(-1, 3, 3)]), p.mat); q.lit = p.lit
    if p.C is not None: q.C = np.concatenate([p.C[~mixed], np.array(C, float).reshape(-1, 3, 3)])
    return q


def paint(p, base, layers):      # areas with crisp edges: (fn, colour) where fn > 0, or (fn, colour, w) for a line of half width w along fn = 0
    for l in layers:
        for at in ((0.,) if len(l) < 3 else (-l[2], l[2])): p = split(p, l[0], at)
    x, y, z = p.V[p.F].mean(1).T; c = np.tile(np.array(base, float), (len(x), 1))
    for l in layers: c[(l[0](x, y, z) > 0) if len(l) < 3 else (np.abs(l[0](x, y, z)) < l[2])] = l[1]
    p.C = np.repeat(c[:, None], 3, 1); return p


def area(p, fns, c):      # recolours the area where every fn > 0, cut out along each of them: no jagged corners; the part keeps its other colours
    for fn in fns: p = split(p, fn)
    x, y, z = p.V[p.F].mean(1).T; p.C[np.all([fn(x, y, z) > 0 for fn in fns], 0)] = c; return p


def cut_base(p, y):      # leaves out what lies in the ground
    k = p.V[p.F][:, :, 1].max(1) > y; q = Part(p.V, p.F[k], p.N[k], p.mat); q.C = None if p.C is None else p.C[k]; return q


# ------------------------------------------------------------------ stones and bricks
def pebble(i):
    s = [(1.12, .62, .92), (1.0, .70, 1.0), (1.22, .52, .84)][i]; o = i * 7.3; f = Field((-1.5, 1.5), (-.5, 1), (-1.4, 1.4), .06); d = (np.sqrt((f.X / s[0]) ** 2 + ((f.Y - .12) / s[1]) ** 2 + (f.Z / s[2]) ** 2) - 1) * .7 + .09 * wob(f.X + o, f.Y, f.Z, 1.5)
    return [cut_base(solid(f, smax(d, -.32 - f.Y, .1), 'peb', 66, sym=False, longest=0, hard=70), -.25)]


def rock(i):
    o = i * 11.; rg = np.random.default_rng(40 + i); f = Field((-6, 6), (-.7, 3.9), (-5.2, 5.2), .085); d = (np.sqrt((f.X / 5) ** 2 + (f.Y / 3.0) ** 2 + (f.Z / 4.1) ** 2) - 1) * 3
    for k in range(9):
        a = k / 9 * TAU + rg.uniform(-.3, .3); el = rg.uniform(.05, .9); n = (math.cos(a) * math.cos(el), math.sin(el), math.sin(a) * math.cos(el)); r = rg.uniform(.80, .93) * math.sqrt(25 * n[0] ** 2 + 9 * n[1] ** 2 + 16.8 * n[2] ** 2)
        d = smax(d, f.X * n[0] + f.Y * n[1] + f.Z * n[2] - r, .7)
    lay_ = f.Y * 1.0 + .28 * f.X * (.4 if i else -.3) + .25 * wob(f.X + o, f.Y, f.Z, .5); d = d + .13 * wob(f.X + o, f.Y, f.Z, .9) + .05 * wob(f.X, f.Y + o, f.Z, 2.6) + .07 * np.exp(-((lay_ / 1.25 + .5) % 1 - .5) ** 2 / .004)
    def tc(x, y, z):
        c = mix((.64, .61, .55), (.46, .43, .38), .5 + .6 * wob(x + o, y, z, .8)); c = lay(c, (.72, .70, .63), .6 * (wob(x, y + o, z, 1.5) > .35)); c = lay(c, (.72, .66, .33), .75 * step(.35, .6, wob(x + 5, y, z + o, 1.1)) * (y > .9)); return lay(c, (.27, .37, .14), .8 * step(.45, -.2, y + .55 * wob(x, 0, z, 1.3)))
    return [cut_base(solid(f, smax(d * .8, -.5 - f.Y, .05), 'stone', 900, sym=False, longest=1.4).tint(tc), -.35)]


def brickpart(a, seed, tris, chips=4):
    rg = np.random.default_rng(seed); f = Field(*[(-k - .2, k + .2) for k in a], .11 if max(a) > 8 else .08); d = f.box((0, 0, 0), a, .28) + .05 * wob(f.X, f.Y + seed, f.Z, 1.1) + .03 * wob(f.X, f.Y, f.Z + seed, 3)
    for k in range(chips): p = [rg.choice([-1, 1]) * a[0] if k % 2 else rg.uniform(-a[0], a[0]), a[1], rg.choice([-1, 1]) * a[2]]; d = smax(d, -(f.ball(p, rg.uniform(.45, .95), (1.5, .7, 1)) + .12 * wob(f.X, f.Y, f.Z, 2.5)), .15)
    def tc(x, y, z): c = mix((.70, .33, .23), (.54, .22, .16), .5 + .6 * wob(x * .5, y, z + seed, .9)); c = lay(c, (.74, .42, .30), .5 * step(.2, .8, wob(x, y + seed, z, 1.4))); c = lay(c, (.33, .19, .16), .55 * step(.35, .75, wob(x * .4 + seed, y, z, .7))); return lay(c, (.76, .62, .52), .32 * step(.5, .9, wob(x * .6, y * .3 + 2, z + seed, 1.6)))
    return solid(f, d, 'brick', tris, sym=False, longest=2.6).tint(tc)
def brick(i): return [cut_base(brickpart((10.8, 5.1, 3.25), 3 + i * 5, 620, 7), -3)]


# ------------------------------------------------------------------ pots and what grows in them
def claytint(x, y, z):
    a = np.arctan2(z, x); c = mix((.80, .44, .27), (.68, .33, .19), .5 + .6 * wob(x * .5, y * .4, z * .5, .8)); c = lay(c, (.90, .74, .62), .60 * step(.15, .7, wob(x * .7, y * .25 + 3, z * .7, .9)) * step(9.5, 3, y)); c = lay(c, (.46, .25, .16), .55 * step(2.6, .2, y + 1.2 * np.sin(a * 3 + 1) * .5)); return lay(c, (.38, .42, .20), .5 * step(1.6, .1, y + .8 * wob(x, 0, z, 1)))


def potwall(floor):      # (height, radius) outside with a rolled rim, then down the inside
    return [(0, 0), (0, 3.45), (.25, 3.72), (4.4, 4.35), (8.35, 4.95), (8.5, 5.45), (8.75, 5.66), (10.5, 5.86), (10.85, 5.72), (10.95, 5.40), (10.7, 5.12), (floor, 4.95 if floor > 5 else 3.3), (floor, 0)]


def ridged(prof, mat, n):      # finer rows, so the tint has points to work with
    out = [prof[0]]
    for (a, r), (b, q) in zip(prof, prof[1:]): k = max(1, int(math.hypot(b - a, q - r) / 1.7)) if r > 1 and q > 1 else 1; out += [(a + (b - a) * j / k, r + (q - r) * j / k) for j in range(1, k + 1)]
    return lathe(out, mat, n, 'y', angle=42)


def pot():
    s = ball((0, 8.75, 0), 5.05, 'soil', 18, 3, (1, .16, 1), 0, PI / 2); return [ridged(potwall(8.7)[:-1], 'clay', 28).tint(claytint), s] + [ball((U(-3.6, 3.6), 9.35, U(-3, 3)), U(.22, .5), 'soil', 6, 4) for _ in range(9)]
def potempty(): return [ridged(potwall(.8), 'clay', 28).tint(claytint)]


def leafdisc(c, r, tilt, az, col, n=9, dark=None):      # round scalloped leaf with a darker ring
    P, T = [], []
    for k, (q, h) in enumerate(((0, 0), (.55, .16), (1., .10))): P.append([(q * r * (1 + (.05 if j % 2 else -.05) * (k == 2)) * math.cos(j / n * TAU), h * r, q * r * (1 + (.05 if j % 2 else -.05) * (k == 2)) * math.sin(j / n * TAU)) for j in range(n + 1)]); T.append([np.array(col) * ((1.0, .62 if dark else .95, 1.12)[k])] * (n + 1))
    return sheet(P, 'leafy', T).moved(rot('y', az) @ rot('z', tilt), c)


def floret(c, r, mat, col, n=5, tilt=(0, 0), cup=.25):
    a = np.arange(2 * n + 1) / (2 * n) * TAU; R = np.where(np.arange(2 * n + 1) % 2, r * .52, r); P = [np.zeros((2 * n + 1, 3)), np.c_[R * np.cos(a), np.where(np.arange(2 * n + 1) % 2, cup * r * .5, cup * r), R * np.sin(a)]]; T = [[np.array(col) * .72] * (2 * n + 1), [np.array(col)] * (2 * n + 1)]
    return sheet(P, mat, T).moved(rot('x', tilt[0]) @ rot('z', tilt[1]), c)


def geranium():      # grows from y = 0, the surface of the soil
    out = []; L = []
    for i in range(34): a = i * 2.4; d = 4.9 * math.sqrt((i + .5) / 34); h = 4.5 - .085 * d * d + U(-.4, .5); g = U(.8, 1.12); L.append(leafdisc((d * math.cos(a), h, d * math.sin(a)), U(1.25, 1.85), -.07 * d - U(0, .25), -a, (.33 * g, .56 * g, .20 * g), 9, True))
    for i in range(6):
        a = i * 1.05 + .3; d = (0.4, 2.6, 3.0, 2.2, 3.3, 2.7)[i]; c = np.array([d * math.cos(a), U(6.2, 7.6), d * math.sin(a)]); out.append(tube([(c[0] * .4, 1.5, c[2] * .4), c * [.8, .7, .8], c - [0, .5, 0]], .11, 'stem', 4, caps=False)); red = (.86, .10, .12) if i % 3 else (.93, .20, .17)
        F = []
        for k in range(12): z = 1 - 1.25 * (k + .5) / 12; r = math.sqrt(1 - z * z); t = k * 2.4; n = np.array([r * math.cos(t), z, r * math.sin(t)]); F.append(floret((0, 0, 0), .72, 'any', np.array([1, 1, 1]) * U(.85, 1), 5).moved(align(n), c + n * 1.0))
        q = join(F); q.C = np.clip(q.C * np.array(red), 0, 1); q.mat = 'petal'; out.append(q)
    return [join(L)] + out


def align(n):      # turns +Y towards n
    n = np.asarray(n, float); n = n / np.linalg.norm(n); a = np.cross(n, [1, 0, 0] if abs(n[0]) < .9 else [0, 0, 1]); a /= np.linalg.norm(a); return np.stack([a, n, np.cross(a, n)], 1)


def leaves(P, Nn, size, col, soft=.6, out=None):      # many small folded leaves at points P with outward directions; shading follows the whole bush
    V, F, N, C = [], [], [], []
    for p, n in zip(P, Nn):
        d = n * .55 + RNG.normal(size=3) * .55; d /= np.linalg.norm(d); M = align(d) @ rot('y', U(0, TAU)); s = size * U(.75, 1.25); q = np.array([(-1, 0, 0), (0, .12, .46), (1.05, -.06, 0), (0, .12, -.46)]) * s @ M.T + p; k = len(V) * 4; V.append(q); g = U(.72, 1.18); base = np.array(col) * g + [U(-.02, .05), 0, 0]
        for t in ((0, 1, 2), (0, 2, 3)):
            fn = np.cross(q[t[1]] - q[t[0]], q[t[2]] - q[t[0]]); fn /= np.linalg.norm(fn) + 1e-9; t = t if fn @ n > 0 else t[::-1]; fn = fn if fn @ n > 0 else -fn; m = n * soft + fn * (1 - soft); F.append([k + j for j in t]); N.append([m / np.linalg.norm(m)] * 3); C.append([base * (.72 if j == 0 else 1.1 if j == 2 else 1) for j in t])
    p = Part(np.concatenate(V), F, N, 'leafy'); p.C, p.lit = np.clip(np.array(C), 0, 1), .30; return p


def sphere_pts(n, y0=-1.): k = np.arange(n) + .5; y = 1 - (1 - y0) * k / n; r = np.sqrt(np.maximum(1 - y * y, 0)); t = k * 2.39996; return np.stack([r * np.cos(t), y, r * np.sin(t)], 1)


def boxball():      # clipped box: a ball of small leaves, radius 5.6 around the origin
    n = sphere_pts(560, -.72); P = n * (5.35 + RNG.uniform(-.25, .3, (560, 1))); core = ball((0, 0, 0), 5.1, 'leafy', 14, 9).tint(lambda x, y, z: mix((.07, .14, .04), (.10, .19, .06), .5 + .5 * wob(x, y, z, 1))); return [leaves(P, n, .78, (.24, .43, .13)), core]


def hedge(side):      # 6 x 6 patch of the hedge's outside, facing +X (side) or up
    n = 104; q = RNG.uniform(-3.1, 3.1, (n, 2)); d = RNG.uniform(-.15, .55, n); P = np.c_[d, q[:, 0], q[:, 1]] if side else np.c_[q[:, 0], d, q[:, 1]]; return [leaves(P, np.tile([1., .25, 0] if side else [0, 1., 0], (n, 1)), .74, (.31, .53, .17), .5)]


def strap(c, az, L, w, lean, droop, col, mat='leafy', n=6, fold=.18):      # long leaf: base c, direction az, bending over
    P, T = [], []; x = y = 0; a = PI / 2 - lean
    for k in range(n + 1): t = k / n; ww = w * (math.sin(PI * min(1, .22 + .78 * t)) ** .7) * (1 - t ** 5) + .02; P.append([(x, y + fold * ww * abs(j), ww * j) for j in (-1, 0, 1)]); T.append([np.array(col) * (.72 + .38 * t) * (1.0 if j else 1.18) for j in (-1, 0, 1)]); x += math.cos(a) * L / n; y += math.sin(a) * L / n; a -= droop / n
    return sheet(P, mat, T).moved(rot('y', az), c)


def grasspot(): return [join([strap((U(-1.6, 1.6), -.2, U(-1.6, 1.6)), i * 2.4, U(8, 14), U(.20, .34), U(.05, .45), U(.5, 1.7), [(.42, .62, .22), (.55, .70, .30), (.66, .76, .42)][i % 3], n=5) for i in range(46)])]


def cushion():      # low alpine mound, radius 2; flowers in the instance's colour
    n = sphere_pts(120, .02); P = n * [2.1, 1.15, 1.8]; g = join([leaves(P, n, .34, (.34, .50, .20))]); m = sphere_pts(24, .25); F = [floret((0, 0, 0), .34, 'any', (1, 1, 1), 5).moved(align(k + [0, .5, 0]), k * [2.15, 1.25, 1.85] + [0, .12, 0]) for k in m]; return [g, ball((0, 0, 0), 1, 'leafy', 10, 4, (2.0, 1.05, 1.7), 0, PI / 2).tint(lambda x, y, z: mix((.12, .20, .07), (.16, .26, .09), x * 0)), join(F)]


# ------------------------------------------------------------------ flowers and leaves of the lawn
def tulip(i):      # 18 high; petals in the instance's colour
    lean = (.10, .05, -.06)[i]; top = np.array([18 * math.sin(lean), 15.2, (.3, -.6, .2)[i]]); out = [tube([(0, -.2, 0), (top[0] * .25, 7, top[2] * .5), top], [.30, .24, .22], 'stem', 5, caps=False)]; opening = (.62, .72, .54)[i]; F = []
    for k in range(6):
        a0 = k * PI / 3 + i; inner = k % 2; P, T = [], []; H = 3.5 - .15 * inner
        for t in np.linspace(0, 1, 6):
            r = .16 + (1.42 - .14 * inner) * math.sin(min(1, .06 + t * .98) * PI * opening) ** .85; w = 1.18 * math.sin(PI * (.13 + .80 * t)) ** .62 * (1 - .55 * t ** 6); row, tr = [], []
            for u in (-1, -.4, .4, 1): fi = a0 + u * w / max(r, .55) * .92; y = H * t - .30 * u * u * t * t; rr = r * (1 - .05 * u * u) + (.05 if abs(u) < .5 else 0); row.append((rr * math.cos(fi), y, rr * math.sin(fi))); v = (.74 + .24 * t) * (1 if abs(u) > .5 else .90); tr.append((v + .06 * (1 - t), v + .10 * (1 - t) ** 3, v * (1 - .25 * (1 - t) ** 3)))
            P.append(row); T.append(tr)
        F.append(sheet(P, 'any', T, (math.cos(a0), .3, math.sin(a0))))
    q = join(F); q.lit = .3; out.append(q.moved(rot('z', -lean * 1.4), top - [0, .1, 0])); out += [ball(top + [0, 1.2, 0], .30, 'stem', 6, 4, (1, 2.4, 1))] + [ball(top + [.62 * math.cos(b), 1.5, .62 * math.sin(b)], .16, 'blackp', 5, 3, (1, 2.2, 1)) for b in (0, 2.1, 4.2)]
    return out + [join([strap((0, 0, 0), i * 1.3 + k * 2.6 + .4, (11, 9.5)[k], (1.25, 1.05)[k], .16 + .12 * k, .75 + .3 * k, (.36, .55, .28), n=6, fold=.35) for k in (0, 1)])]


def daisyhead(n, r, mat='petal', eye='eyeY'):
    F = []
    for k in range(n): a = k / n * TAU + U(-.05, .05); L = r * U(.92, 1.05); w = r * .165; dr = U(-.02, .10); P = [[(q * L, .10 * r + dr * r * q * (1 - q) * 3 - .16 * r * q * q * dr * 6, w * m * j) for j in (-1, 1)] for q, m in ((.22, .5), (.72, 1.0), (1, .45))]; F.append(sheet(P, mat, [[(.86,) * 3] * 2, [(1,) * 3] * 2, [(.97,) * 3] * 2]).moved(rot('y', a)))
    return [join(F), ball((0, .06 * r, 0), r * .30, eye, 8, 3, (1, .62, 1), 0, PI / 2)]
def daisy(): return [p.moved(rot('z', -.16), (.25, 3.0, 0)) for p in daisyhead(14, 1.6)] + [tube([(0, -.2, 0), (.05, 1.6, 0), (.25, 3.05, 0)], .10, 'stem', 3, caps=False)]
def lawndaisy(): return [p.moved(t=(0, 1, 0)) for p in daisyhead(11, .78)]
def dandelion():
    F = []
    for ring, (n, r, h) in enumerate(((13, .98, 0), (10, .72, .16), (7, .42, .28))):
        for k in range(n): a = (k + ring * .5) / n * TAU; w = .15; F.append(sheet([[(.05, .1 + h, -.05), (.05, .1 + h, .05)], [(r, .16 + h, -w), (r * 1.0, .16 + h, w)]], 'petal', [[(.92, .58, .02)] * 2, [(1, .82, .12)] * 2]).moved(rot('y', a)))
    return [join(F).moved(t=(0, 1, 0))]


def fallen(kind):      # about 2.2 long at scale 1, curled; the instance's colour
    P, T = [], []
    if kind < 2:
        n = 9 if kind == 0 else 15
        for k in range(n + 1):
            t = k / n; w = .60 * math.sin(PI * min(1, .03 + .95 * t ** .9)) ** .85 * (1 if kind == 0 else 1 + .34 * math.cos(t * TAU * 3.5)); row, tr = [], []
            for u in (-1, -.5, 0, .5, 1) if kind == 0 else (-1, 0, 1): row.append((-1.1 + 2.2 * t, .10 + .30 * (2 * t - 1) ** 2 + .42 * (abs(u) * w) ** 1.3 + .05 * math.sin(t * 9 + u * 2) * abs(u), u * w)); v = .72 if u == 0 else .98 - .16 * abs(u) + .07 * math.sin(t * 22); tr.append((v,) * 3)
            P.append(row); T.append(tr)
    else:      # five-lobed maple
        n = 40
        for q in (0, .5, 1.):
            row, tr = [], []
            for k in range(n + 1): a = k / n * TAU; lob = [(0, 1.15, .62), (.98, 1.05, .56), (-.98, 1.05, .56), (1.98, .75, .55), (-1.98, .75, .55)]; b = (a + PI) % TAU - PI; R = .36 + max(h * max(0, 1 - abs(b - c) / s) ** .85 for c, h, s in lob) * .82; R *= 1 + .06 * math.sin(k * PI); x, z = q * R * math.cos(b), q * R * math.sin(b); row.append((x - .1, .10 + .22 * (x * x) + .28 * z * z, z)); vein = max(math.exp(-((b - c) / .10) ** 2) for c, _, _ in lob); v = .98 - .22 * vein * (q < .9) - .10 * (q == 1); tr.append((v,) * 3)
            P.append(row); T.append(tr)
    x0 = P[0][0][0] if kind < 2 else -.35; s = [[(x0 - .75 * t, .10 + (.40 if kind < 2 else .02) * (1 - t) + .25 * t, j * .035) for j in (-1, 1)] for t in (0, .5, 1)]; return [sheet(P, 'anydry', T), sheet(s, 'anydry', [[(.6,) * 3] * 2] * 3)]


def hosta():      # the ladybird's leaf, 16 long
    P, T = [], []; n = 16
    for k in range(n + 1):
        t = k / n; w = 5.0 * math.sin(PI * min(1, .02 + .97 * t ** .85)) ** .72; row, tr = [], []
        for j in range(-6, 7): u = j / 6; rib = math.cos(u * PI * 6) * .10 * (abs(u) < .98); row.append((-8 + 16 * t, .22 + .62 * abs(u) ** 1.2 * w / 5 + .30 * math.sin(t * PI) + rib - .7 * t ** 3 - .25 * (abs(u) < .05), u * w * (1 - .06 * math.sin(t * 15)))); k_ = abs(u); c = np.array((.36, .58, .20)) * (1 + .9 * rib); c = c * (1 - .0) if k_ < .84 else np.array((.80, .84, .55)); tr.append(c if k_ > .05 else (.70, .80, .42))
        P.append(row); T.append(tr)
    return [sheet(P, 'leafy', T), sheet([[(-8 - 3.4 * t, .25 - .1 * t, j * (.30 - .05 * t)) for j in (-1, 0, 1)] for t in (0, .5, 1)], 'leafy', [[(.55, .68, .32)] * 3] * 3)]


def shroom(kind):      # 2.1 to the cap; 0 brown cap in the instance's colour, 1 fly agaric
    cap = [(1.55, 1.18), (1.62, 1.36), (1.85, 1.42), (2.25, 1.22), (2.62, .74), (2.78, .30), (2.80, 0)] if not kind else [(1.80, 1.30), (1.82, 1.46), (2.0, 1.48), (2.35, 1.28), (2.68, .80), (2.83, .34), (2.86, 0)]; y = cap[0][0]
    out = [lathe([(-.1, .52), (.3, .46), (1.0, .33), (y + .25, .30)], 'cream', 9, 'y'), lathe(cap, 'any' if not kind else 'hat', 16, 'y').tint((lambda x, y, z: grey(.78 + .22 * step(1.6, 2.7, y) + .04 * np.sin(np.arctan2(z, x) * 5))) if not kind else (lambda x, y, z: mix((.70, .09, .06), (.86, .16, .09), step(1.8, 2.8, y)))), lathe([(y + .30, .25), (y, cap[0][1])], 'gill', 16, 'y', angle=5).moved(np.diag([1., 1, 1]))]
    g = out[-1]; out[-1] = Part(g.V, g.F[:, ::-1], -g.N[:, ::-1], 'gill') if g.N[..., 1].mean() > 0 else g
    if kind: out += [lathe([(1.30, .62), (1.42, .30)], 'cream', 9, 'y')] + [ball((r * math.cos(a), h, r * math.sin(a)), s, 'cream', 6, 3, (1, .5, 1), 0, PI / 2) for r, a, h, s in [(.25, 0, 2.80, .20)] + [(.78, k * 1.257, 2.64, .19) for k in range(5)] + [(1.22, k * .9 + .5, 2.36, .15) for k in range(7)]]
    return out


# ------------------------------------------------------------------ birdbath, watering can, sprinkler, nozzle
def bath():
    f = Field((-9.1, 9.1), (-.1, 14.1), (-9.1, 9.1), .10); r = np.hypot(f.X, f.Z); t = np.arctan2(f.Z, f.X); P = mf([(0, 0), (5.3, 0, .3), (5.4, 1.0, .5), (4.0, 1.7, .5), (3.6, 2.4, .4), (2.2, 3.1, .5), (1.75, 6.5, 3), (2.1, 9.4, .6), (2.9, 9.7, .3), (2.9, 10.3, .3), (6.6, 11.2, 1.5), (8.7, 12.6, .7), (8.85, 13.7, .4), (8.0, 13.8, .3), (7.2, 12.8, 1.0), (0, 12.3)]); flute = .13 * np.cos(12 * t) * step(3.0, 3.8, f.Y) * step(9.3, 8.6, f.Y) + .16 * np.cos(16 * t) * step(10.6, 11.4, f.Y) * step(13.2, 12.6, f.Y) * (r > 5)
    def tc(x, y, z): r = np.hypot(x, z); c = mix((.72, .70, .64), (.56, .54, .48), .5 + .6 * wob(x, y, z, .6)); c = lay(c, (.42, .41, .36), .6 * step(.2, .7, wob(x * 2, y * .25, z * 2, .8)) * (y > 2)); c = lay(c, (.30, .38, .15), .8 * step(1.6, .1, y + .9 * wob(x, 0, z, .9))); c = lay(c, (.70, .66, .36), .6 * step(.45, .7, wob(x, y + 9, z, 1.1))); return lay(c, (.33, .36, .28), .7 * (r < 7.6) * (y > 12))
    return [cut_base(solid(f, f.look(fillet(P, .2), r + flute, f.Y) + .035 * wob(f.X, f.Y, f.Z, 2), 'stone', 2600, sym=False, longest=1.7).tint(tc), .06)]


def can():      # stands on y = 0, spout towards +X; radius 7.2, height 15
    def zt(x, y, z): c = mix((.74, .77, .78), (.60, .64, .66), .5 + .55 * wob(x * 1.2, y * 1.2, z * 1.2, 1.1)); c = lay(c, (.80, .82, .82), .5 * (wob(x, y + 4, z, 2.3) > .4)); c = lay(c, (.47, .36, .27), .65 * step(1.6, .3, y + .7 * wob(x, 0, z, 1.2)) * step(5.6, 7, np.hypot(x, z))); return lay(c, (.50, .42, .34), .35 * step(.5, .8, wob(x, y * .3, z, .9)))
    R = 7.2; prof = [(0, 0), (0, 6.5), (.12, 6.95), (.5, 7.2), (.95, 7.2), (1.1, 7.42), (1.45, 7.42), (1.6, 7.2)] + [(y, 7.2) for y in (3.2, 4.8, 6.4)] + [(7.9, 7.2), (8.05, 7.42), (8.4, 7.42), (8.55, 7.2)] + [(y, 7.2) for y in (10, 11.5, 13)] + [(14.3, 7.2), (14.45, 7.45), (14.85, 7.48), (15.1, 7.3), (15.05, 7.0), (14.6, 6.95)]
    out = [lathe(prof, 'zinc', 40, 'y', angle=30).tint(zt), lathe([(14.7, 6.95), (8, 6.95), (1, 6.95), (1, 0)], 'zincd', 28, 'y')]
    f = Field((-.8, 7.3), (13.6, 16.2), (-7.2, 7.2), .09); hood = smax(smax(np.hypot(f.X, f.Z) - 6.98, np.abs(f.Y - 14.75 - .85 * np.clip(1 - (np.hypot(f.X, f.Z) / 7) ** 2, 0, 1)) - .10, .05), -f.X - .2, .05); out.append(solid(f, np.minimum(hood, smax(np.abs(np.hypot(f.X + .2, f.Y - 15.55 + .017 * f.Z ** 2) - 0) - .20, np.abs(f.Z) - 6.9, .1)), 'zinc', 420, longest=2.4).tint(zt))
    d = np.array([math.sin(.95), math.cos(.95), 0]); c = np.array([R + 5.5, 15 * .55, 0]); a, tip = c - d * 9.5, c + d * 9.5; M = rot('z', -.95)
    out += [lathe([(0, 1.62), (4.5, 1.40), (9, 1.18), (14, .95), (18.2, .80)], 'zinc', 14, 'y').tint(zt).moved(M, a), lathe([(2.2, 1.55), (2.45, 1.95), (2.8, 1.95), (3.05, 1.5)], 'zincd', 14, 'y').moved(M, a), lathe([(17.2, .85), (17.3, 1.02), (18.0, 1.02), (18.1, .82)], 'zincd', 12, 'y').moved(M, a)]
    out += [lathe([(-1.1, .82), (-.8, 1.05), (.45, 2.25), (.62, 2.52), (.90, 2.55), (1.02, 2.38), (1.25, 1.4), (1.34, 0)], 'brass', 22, 'y').moved(M, tip)] + [lathe([(0, .15), (0, 0)], 'hole', 5, 'y').moved(M, tip + M @ np.array([r * math.cos(t), 1.36 - .062 * r * r, r * math.sin(t)])) for r, n in ((0, 1), (.75, 6), (1.45, 11), (2.05, 16)) for t in np.arange(n) / n * TAU]
    arc = lambda p, q, b, n=10: [np.array(p) * (1 - t) + np.array(q) * t + np.array(b) * 4 * t * (1 - t) for t in np.linspace(0, 1, n)]; band = np.diag([1, 1, 1.9]); grip = lambda P, r=.34: tube([(x, y, 0) for x, y, _ in P], r, 'zincd', 8).moved(band)
    out += [grip(arc((5.9, 14.9, 0), (-6.9, 14.6, 0), (0, 6.4, 0), 14)), grip(arc((-7.1, 13.2, 0), (-7.1, 3.6, 0), (-4.9, .6, 0), 12)), tube([(7.1, 13.6, 0), tuple(a + d * 11.5 + [0, .9, 0])], .24, 'zincd', 6), tube(arc((3.2, 20.2, 0), (-4.2, 20.1, 0), (0, .72, 0), 6), .55, 'wood', 8)]
    return out + [disc(.33, .3, 'zincd', 7, 'x', (-7.25, y, z)) for y in (13.0, 3.8) for z in (.35, -.35)]


def spraybase():      # sled of the lawn sprinkler
    f = Field((-3, 3), (0, 2.6), (-3, 3), .05); r = np.hypot(f.X, f.Z); t = np.arctan2(f.Z, f.X); P = mf([(0, 0), (2.75, 0, .2), (2.7, .65, .4), (1.9, 1.35, .7), (1.35, 2.0, .4), (1.3, 2.4, .1), (0, 2.4)]); d = f.look(fillet(P, .1), r - .07 * np.cos(8 * t) * step(.5, .9, f.Y) * step(1.9, 1.5, f.Y), f.Y); out = [cut_base(solid(f, d, 'green', 900, sym=False, longest=1.2), .06)]
    for a in (.35, .35 + PI / 2):
        s = [(-3.95, .75), (-3.7, .30), (-3.1, .18), (3.1, .18), (3.7, .30), (3.95, .75)]; out += [tube([(x, y, 0) for x, y in s], .26, 'green', 7).moved(rot('y', a) @ np.diag([1, 1, 1.8]))]
    return out + [disc(1.1, .5, 'brass', 12, 'x', (-2.35, .95, -.5)).moved(rot('y', .15))]


def sprayhead():      # turns about Y; long arm towards +X (14), short one towards -X (3.6)
    out = [disc(1.12, .35, 'blackp', 16, 'y', (0, 2.35, 0)), lathe([(2.5, 0), (2.5, 1.0), (2.62, 1.14), (3.45, 1.05), (3.95, .72), (4.15, .35), (4.18, 0)], 'yellow', 18, 'y'), disc(.36, .3, 'redp', 8, 'y', (0, 4.25, 0)), rbox((0, 2.95, 0), (2.7, .62, .9), .2, 'yellow')]
    for L, s in ((14, 1), (3.6, -1)):
        q = [(.8, 2.92, 0), (L * .45, 2.62, 0), (L - 1.2, 2.32, 0), (L - .3, 2.34, 0), (L, 2.40, .35), (L, 2.52, 1.25)]; M = np.diag([s, 1, s]).astype(float)
        out += [tube(q, [.62, .52, .46, .44, .42, .40], 'yellow', 9).moved(M), lathe([(0, .30), (.10, .46), (.75, .42), (.85, .30), (1.1, .24), (1.1, .12)], 'brass', 10, 'y').moved(M @ align((0, .35, 1)), M @ np.array([L, 2.5, 1.1])), disc(.62, .5, 'greenp', 10, 'x', (L - 1.0, 2.33, 0)).moved(M)]
        if s > 0: out += [disc(.58, .28, 'greenp', 10, 'x', (x, 2.92 - .043 * x + .05, 0)).moved(M) for x in (4.6, 8.8)]
    return out


def nozzle():      # hose end: rubber sleeve, brass body and tip along +X
    return [lathe([(-.4, .74), (-.3, .98)] + [(.0 + .28 * k, (1.02, .90)[k % 2]) for k in range(9)] + [(2.35, .8)], 'blackp', 14, 'x'), lathe([(2.2, .72), (2.3, .98), (2.7, .98), (2.85, .72), (4.0, .64), (5.2, .82), (5.4, .92), (6.0, .92), (6.15, .75), (6.2, .5), (5.6, .30), (5.6, 0)], 'brass', 16, 'x')] + [rbox((2.5, 0, 0), (.34, .14, 2.02), .05, 'brass', M=rot('x', k * PI / 5)) for k in range(5)]


# ------------------------------------------------------------------ the jump: boards on a brick
def jump():      # ramp around the origin, rising towards +X from 0 to 4 over 13; 9.4 wide
    a = math.atan2(4., 13.); out = []; M = rot('z', a)
    for k, (z, L, x) in enumerate(((-3.18, 14.7, .1), (0, 14.9, -.05), (3.16, 14.6, .15))): g = (.92, 1.05, .98)[k]; out.append(ridge_board(L, .72, 3.02).tint(lambda X, Y, Z, g=g: np.clip(mix((.66, .54, .40), (.52, .43, .33), .5 + .6 * wob(X * .2, Y, Z * 2 + g * 30, 1)) * g, 0, 1)).moved(M, M @ np.array([x, -.36, z]) + [0, 2, 0]))
    for x in (-5.4, 4.6): out.append(rbox((0, 0, 0), (1.5, .5, 8.6), .08, 'wood').tint(lambda X, Y, Z: mix((.50, .41, .31), (.42, .34, .26), Z * 0 + .5)).moved(M, M @ np.array([x, -.97, 0]) + [0, 2, 0]))
    out += [disc(.20, .10, 'nail', 8, 'y', M @ np.array([x + dx, .03, z + dz]) + [0, 2, 0]) for x in (-5.4, 4.6) for z in (-3.18, 0, 3.16) for dx, dz in ((-.35, -.8), (.35, .8))]
    b = brickpart((1.75, 1.25, 5.3), 21, 420, 5); return out + [b.moved(rot('y', .05), (5.15, 1.02, .1))]


def ridge_board(L, h, w):      # board with slightly rounded, uneven edges and rows of points along it
    n = 9; P = []
    for k in range(n + 1): x = -L / 2 + L * k / n; e = .05 * math.sin(k * 2.1); o = [(h / 2, -w / 2 + .10), (h / 2, w / 2 - .10), (h / 2 - .12, w / 2), (-h / 2 + .1, w / 2), (-h / 2, w / 2 - .1), (-h / 2, -w / 2 + .1), (-h / 2 + .1, -w / 2), (h / 2 - .12, -w / 2)]; P.append([(x, y, z + e) for y, z in o + o[:1]])
    c0, c1 = [np.tile(np.mean(P[i][:-1], 0), (9, 1)) for i in (0, -1)]; p = grid_part([c0] + P + [c1], 'wood', 40); fn = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]); return p if (fn * p.V[p.F].mean(1)).sum() > 0 else grid_part([c0] + P + [c1], 'wood', 40, True)


# ------------------------------------------------------------------ gnome (looks towards +X)
def gnome():
    f = Field((-4.2, 5), (1.0, 18.2), (-4.6, 4.6), .075); az = np.abs(f.Z); out = []
    st = Field((-4.2, 4.2), (0, 1.4), (-4.2, 4.2), .08); r = np.hypot(st.X, st.Z); out.append(cut_base(solid(st, smax(r - 3.75 + .12 * wob(st.X, st.Y, st.Z, .9), np.abs(st.Y - .6) - .6, .35) + .03 * wob(st.X, st.Y, st.Z, 2.5), 'stone', 420, sym=False, longest=1.6).tint(lambda x, y, z: lay(mix((.60, .58, .53), (.48, .46, .41), .5 + .5 * wob(x, y, z, 1)), (.30, .40, .16), .8 * step(.2, .6, wob(x, 0, z, 1.1) + .35 - .2 * y))), .05))
    b = (np.sqrt(((f.X - .75) / 1.65) ** 2 + ((f.Y - 1.75) / .78) ** 2 + ((az - 1.28) / 1.0) ** 2) - 1) * .75; b = smin(b, smax(np.hypot(f.X + .1, az - 1.25) - .98, np.abs(f.Y - 2.4) - .9, .2), .3); b = smax(b, 1.18 - f.Y, .05); out.append(solid(f, b, 'boot', 620, longest=1.1).tint(lambda x, y, z: lay(mix((.27, .16, .09), (.20, .12, .07), .5 + .5 * wob(x, y, z, 1)), (.13, .08, .05), 1.0 * (y < 1.42))))
    out.append(solid(f, smax(np.sqrt((f.X / 1.0) ** 2 + ((az - 1.2) / 1.0) ** 2) - 1.22, np.abs(f.Y - 3.5) - .75, .3), 'trouser', 260, longest=1.2))
    t = np.arctan2(f.Z, f.X); rr = np.hypot(f.X, f.Z); belly = f.ball((.25, 5.55, 0), 2.85, (.96, .98, 1.02)); chest = f.ball((-.05, 7.1, 0), 2.05, (.9, .85, 1.1)); skirt = smax(rr - (2.95 + .32 * (4.9 - f.Y) + .11 * np.cos(7 * t + 1) * np.clip(4.8 - f.Y, 0, 1.4)), np.abs(f.Y - 4.35) - .95, .18); body = smin(smin(belly, chest, .8), skirt, .45)
    def cap(p, q, r0, r1): p, q = np.array(p), np.array(q); d = q - p; h = np.clip(((f.X - p[0]) * d[0] + (f.Y - p[1]) * d[1] + (az - p[2]) * d[2]) / d.dot(d), 0, 1); return np.sqrt((f.X - p[0] - h * d[0]) ** 2 + (f.Y - p[1] - h * d[1]) ** 2 + (az - p[2] - h * d[2]) ** 2) - (r0 + (r1 - r0) * h)
    sl = smin(cap((-.1, 7.35, 1.95), (.45, 5.5, 3.15), .98, .92), cap((.45, 5.5, 3.15), (2.35, 5.45, 2.9), .92, .98), .25); body = smin(body, sl, .28); seam = np.maximum(np.abs(f.Z) - .05, -f.X); body = np.maximum(body, -np.maximum(seam, -(body + .07)))
    out.append(solid(f, body, 'coat', 1900, longest=1.3).tint(lambda x, y, z: lay(mix((.17, .41, .70), (.11, .30, .55), .5 + .5 * wob(x, y, z, .7)), (.09, .22, .40), .5 * step(4.0, 3.4, y))))
    out.append(solid(f, smax(np.abs(smin(belly, chest, .8) - .05) - .13, np.abs(f.Y - 5.05) - .38, .1), 'belt', 500, longest=1.2)); out += [rbox((3.16, 5.05, 0), (.26, 1.1, 1.3), .1, 'brass'), rbox((3.24, 5.05, 0), (.26, .66, .8), .05, 'belt')] + [ball((x, y, 0), .24, 'brass', 8, 5) for x, y in ((3.12, 6.2), (3.05, 4.1))]
    out.append(solid(f, smin(smax(np.sqrt((f.X - 3.05) ** 2 + (f.Y - 5.45) ** 2 + (az - 2.88) ** 2) - .74, -9 + f.Y * 0, .1), np.sqrt((f.X - 3.5) ** 2 + (f.Y - 5.85) ** 2 + (az - 2.45) ** 2) - .32, .25), 'skin', 320, longest=.9)); out.append(solid(f, smax(np.abs(np.sqrt((f.X - 1.95) ** 2 * .3 + (f.Y - 5.45) ** 2 + (az - 2.95) ** 2) - .92) - .16, np.abs(f.X - 1.72) - .26, .1), 'beard', 260, longest=.9))
    head = f.ball((.15, 9.35, 0), 1.72, (.98, .96, 1)); head = smin(head, f.ball((1.15, 8.95, 0), .72, (1, .8, 1.5)), .5); head = smin(head, np.sqrt((f.X - .1) ** 2 / .4 + (f.Y - 9.35) ** 2 + ((az - 1.78) / .8) ** 2) - .48, .15); head = smin(head, np.sqrt((f.X - 1.98) ** 2 + (f.Y - 9.25) ** 2 + (f.Z / 1.08) ** 2) - .56, .14)
    out.append(solid(f, head, 'skin', 1100, longest=.9).tint(lambda x, y, z: lay(mix((.94, .73, .57), (.89, .65, .49), .5 + .5 * wob(x, y, z, 1)), (.86, .40, .33), .75 * np.maximum(step(.75, .2, np.hypot(y - 8.95, np.abs(z) - 1.05)), step(.75, .35, np.sqrt((x - 2.1) ** 2 + (y - 9.2) ** 2 + z * z))) * (x > .6))))
    y = f.Y; w = np.interp(y, [4.0, 4.6, 6.0, 7.6, 8.6, 9.6], [.25, .75, 1.55, 1.95, 1.85, 1.75]).astype(np.float32); xc = np.interp(y, [4.0, 5.2, 7, 8.4, 9.6], [3.75, 3.30, 2.35, 1.35, .55]).astype(np.float32); hair = .10 * np.sin(f.Z * 5.5 + 1.2 * np.sin(y * 1.1) + .5) + .05 * np.sin(f.Z * 11 + y * 2); be = smax(np.sqrt((f.Z / w) ** 2 + ((f.X - xc) / .95) ** 2) * .9 - .9 + hair * .8, np.maximum(4.1 - y + .25 * np.cos(f.Z * 4), y - 9.5 + .6 * np.clip(1.3 - az, 0, 1.3) * 1.25), .35); mo = (np.sqrt(((f.X - 2.0) / .5) ** 2 + ((y - 8.62 + .30 * az ** 1.6 * .5) / .34) ** 2 + ((az - .72) / .92) ** 2) - 1) * .33 + .04 * np.sin(az * 9)
    out.append(solid(f, smin(be, mo, .08), 'beard', 1500, longest=.9).tint(lambda x, y, z: mix((.97, .95, .91), (.84, .80, .73), .5 + .5 * np.sin(z * 5.5 + 1.2 * np.sin(y * 1.1) + .5))))
    out += [p for s in (1, -1) for p in (ball((1.70, 9.98, s * .62), .20, 'eye', 8, 6, (.7, 1.15, 1)), ball((1.80, 10.42, s * .66), .22, 'beard', 7, 5, (.8, .7, 2.0)))]
    k = np.clip((y - 10.65) / 6.6, 0, 1.05); cx = .10 - 2.3 * k ** 2.2; cy = 0; R = 2.02 * np.clip(1 - k, 0, 1) ** .82 + .16; fold = .13 * np.sin(y * 3.1 + 1.5 * np.cos(np.arctan2(f.Z, f.X - cx))) * (k > .12) * np.clip(1 - k, .2, 1); h = smax((np.sqrt((f.X - cx) ** 2 + (f.Z - .25 * np.sin(k * 3)) ** 2) - R - fold) * .8, np.maximum(10.65 - y, y - 17.25), .3); brim = np.hypot(np.sqrt((f.X - .10) ** 2 + f.Z ** 2) - 1.88, (y - 10.92 + .12 * f.X) * .9) - .42
    out.append(solid(f, smin(h, brim, .10), 'hat', 1300, sym=False, longest=1.2).tint(lambda x, y, z: lay(mix((.84, .15, .11), (.70, .09, .08), .5 + .5 * wob(x, y, z, .7)), (.90, .34, .24), .35 * (y > 16)))); out.append(ball((-2.35, 17.35, .05), .42, 'beard', 9, 6))
    L = np.array([3.5, 3.2, 2.8]); out += [lathe([(-1.05, 0), (-1.05, .95), (-.85, 1.02), (-.75, .8)], 'iron', 6, 'y', L), lathe([(-.72, .62), (.72, .62)], 'flame', 6, 'y', L), lathe([(.72, .80), (.82, 1.05), (1.0, 1.02), (1.55, .38), (1.7, .2), (1.72, 0)], 'iron', 6, 'y', L), tube([L + [0, 1.6, -.3], L + [0, 2.05, -.25], L + [0, 2.15, .1], L + [0, 1.6, .3]], .07, 'iron', 5)] + [tube([L + [.80 * math.cos(a), -.8, .80 * math.sin(a)], L + [.80 * math.cos(a), .8, .80 * math.sin(a)]], .09, 'iron', 4, caps=False) for a in np.arange(6) / 6 * TAU]
    return out


# ------------------------------------------------------------------ sandpit
def castle():
    f = Field((-3.7, 3.7), (-.2, 6.6), (-3.7, 3.7), .06); r = np.hypot(f.X, f.Z); t = np.arctan2(f.Z, f.X); d = f.look(fillet(mf([(0, -.3), (2.95, -.3, .1), (2.35, 3.7, .1), (2.55, 3.8, .12), (2.6, 4.3, .15), (0, 4.3)]), .1), r, f.Y); mer = smax(np.maximum(np.abs(r - 2.05) - .46, np.abs(f.Y - 4.6) - .55), (np.abs(((t / TAU * 6 + .5) % 1) - .5) * 2 - .56) * 1.1, .12)
    d = smin(d, mer, .12); door = smax(np.maximum(np.abs(f.Z) - .62, f.Y - 1.35), -f.X + 1.4, .05); door = np.minimum(door, np.maximum(np.hypot(f.Z, f.Y - 1.35) - .62, 1.4 - f.X)); d = smax(d, -door, .08)
    for a in (1.05, -1.05, 2.4, -2.4): x, z = f.X * math.cos(a) + f.Z * math.sin(a), f.Z * math.cos(a) - f.X * math.sin(a); d = smax(d, -np.maximum(np.maximum(np.abs(z) - .24, np.abs(f.Y - 2.6) - .48), 1.9 - x), .06)
    slump = f.look(fillet(mf([(0, -.3), (3.6, -.3, .1), (2.6, .75, .6), (0, .9)]), .2), r + .30 * np.sin(5 * t + 1) + .16 * np.sin(11 * t), f.Y); d = smin(d, slump, .35) + .035 * wob(f.X, f.Y, f.Z, 3.0)
    return [cut_base(solid(f, d, 'sand', 1700, sym=False, longest=1.2).tint(lambda x, y, z: mix((.90, .78, .56), (.76, .62, .41), .5 + .35 * wob(x, y, z, 1) + .4 * step(1.4, .1, y))), -.1)]


def bucket():
    out = [lathe([(0, 0), (0, 2.25), (.12, 2.42), (5.5, 3.32), (5.6, 3.55), (5.95, 3.60), (6.15, 3.72), (6.3, 3.6), (6.25, 3.36), (5.4, 3.18), (.35, 2.28), (.3, 0)], 'bluep', 26, 'y')]; P = [(math.cos(k * PI / 5 + PI / 2) * (1.15, .50)[k % 2], math.sin(k * PI / 5 + PI / 2) * (1.15, .50)[k % 2]) for k in range(10)]
    for s in (1, -1): V = [(0, 0, .16)] + [(x, y, .05) for x, y in P] + [(x * 1.0, y * 1.0, -.5) for x, y in P]; F = [(0, 1 + k, 1 + (k + 1) % 10) for k in range(10)] + [t for k in range(10) for t in ((1 + k, 11 + k, 1 + (k + 1) % 10), (1 + (k + 1) % 10, 11 + k, 11 + (k + 1) % 10))]; q = smooth_part(V, F, 'yellow', 20); q = q.moved(rot('x', .165), (0, 3.0, 2.92)); out.append(q.moved(rot('y', 0 if s > 0 else PI)))
    return out + [tube([(3.72 * math.cos(a), 5.75 + .62 * math.sin(a) * 3.4 * .55, 1.6 * math.sin(a)) for a in np.linspace(0, PI, 12)], .17, 'yellow', 6)] + [disc(.42, .5, 'yellow', 9, 'x', (s * 3.65, 5.75, 0)) for s in (1, -1)]


def spade():      # blade down, handle up
    f = Field((-2, 2), (-.1, 5.6), (-.9, .9), .05); w = np.interp(f.Y, [0, 1.6, 4.2, 4.6], [.95, 1.72, 1.85, 1.6]).astype(np.float32); y0 = .55 * (f.X / 1.8) ** 2; d = smax(np.sqrt(np.maximum(np.abs(f.X) - w + .4, 0) ** 2) - .4 + np.minimum(np.abs(f.X) - w + .4, 0), np.abs(f.Z - y0 + .2) - .13, .1); d = smax(d, np.maximum(-f.Y, f.Y - 4.45), .25); d = smin(d, smax(np.hypot(f.X, f.Z + .1) - .30 - .05 * (f.Y - 2), np.maximum(1.6 - f.Y, f.Y - 5.5), .2), .25); out = [solid(f, d, 'redp', 620, sym=False, longest=1.2)]
    return out + [lathe([(4.9, .42), (5.2, .52), (5.5, .42), (12.6, .36), (13.0, .50), (13.3, .42)], 'redp', 9, 'y'), tube([(0, 13.1, 0), (-.95, 13.9, 0), (-1.15, 15.1, 0), (-.6, 15.75, 0), (.6, 15.75, 0), (1.15, 15.1, 0), (.95, 13.9, 0), (0, 13.1, 0)], .30, 'redp', 7)]


def rake():      # lies along X, teeth at +X end pointing down
    out = [lathe([(-5.6, 0), (-5.6, .28), (-5.4, .40), (-3.6, .40), (-3.4, .27), (4.4, .26), (5.0, .42), (5.3, .42)], 'greenp', 8, 'x'), disc(.30, .7, 'yellow', 8, 'x', (-5.7, 0, 0)), rbox((5.6, 0, 0), (.75, .55, 5.4), .18, 'greenp')]; return out + [tube([(5.7, 0, z), (6.35, -.05, z), (6.6, -.75, z)], [.24, .22, .13], 'greenp', 5) for z in (-2.3, -1.15, 0, 1.15, 2.3)]


# ------------------------------------------------------------------ snail and ladybird
def snailbody():      # towards +X, foot on y = 0
    f = Field((-4.4, 4.2), (-.1, 3.2), (-1.4, 1.4), .05); x = f.X; w = np.interp(x, [-4.2, -2.5, 0, 2, 3.1], [.06, .55, .85, .78, .4]).astype(np.float32); h = np.interp(x, [-4.2, -2, 0, 2, 3.1], [.12, .55, .85, .95, .5]).astype(np.float32); ft = (np.sqrt((f.Z / w) ** 2 + (f.Y / h) ** 2) - 1) * np.minimum(w, h) * .8; ft = smax(ft, np.maximum(-4.2 - x, x - 3.05), .3); sk = smax(np.sqrt((f.Z / (w + .28 + .02 * np.sin(x * 5))) ** 2 + (f.Y / .22) ** 2) * .25 - .25, np.maximum(-4.2 - x, x - 3.2), .2)
    p, q = np.array([1.6, .8]), np.array([3.1, 2.05]); d = q - p; t = np.clip(((x - p[0]) * d[0] + (f.Y - p[1]) * d[1]) / d.dot(d), 0, 1); nk = np.sqrt((x - p[0] - t * d[0]) ** 2 + (f.Y - p[1] - t * d[1]) ** 2 + f.Z ** 2) - (.74 - .16 * t); s = smin(smin(ft, sk, .15), nk, .45) + .025 * np.sin(x * 9 + f.Y * 4) * np.sin(f.Z * 9 + f.Y * 7); s = smax(s, .02 - f.Y, .04)
    out = [cut_base(solid(f, s, 'slug', 1100, longest=.8).tint(lambda x, y, z: mix((.75, .67, .53), (.52, .43, .31), .35 + .4 * y / 2 + .4 * wob(x, y, z, 1.8))), .05)]
    return out + [p for s in (1, -1) for p in (tube([(3.1, 2.25, s * .25), (3.55, 3.2, s * .5), (3.85, 3.95, s * .62)], [.15, .11, .10], 'slug', 6), ball((3.88, 4.05, s * .63), .17, 'eye', 7, 5), tube([(3.45, 1.75, s * .25), (3.95, 1.55, s * .38)], [.10, .07], 'slug', 5))]


def snailshell():      # coil in the XY plane around the origin, outer radius about 2
    f = Field((-2.3, 2.3), (-2.3, 2.3), (-1.25, 1.25), .045); n = 110; A = 3.4 * TAU; d = None
    for i in range(n): t = i / (n - 1); a = A * t; k = math.exp(-.10 * (A - a)); c = 1.33 * k; q = np.sqrt((f.X - c * math.cos(a + 2.9)) ** 2 + (f.Y - c * math.sin(a + 2.9)) ** 2 + (f.Z * .72) ** 2) - .62 * k; d = q if d is None else np.minimum(d, q)
    def tc(x, y, z): r = np.hypot(x, y); a = np.arctan2(y, x) - 2.9; ph = np.log(np.maximum(r, .05) / 1.6) / .10; k = (ph - a) / TAU; c = mix((.80, .58, .32), (.56, .33, .15), .5 + .5 * np.sin(k * TAU)); c = lay(c, (.36, .19, .08), .7 * step(.55, .95, np.sin(k * TAU + 2.4))); return lay(c, (.90, .74, .50), .35 * step(.3, .9, np.sin(a * 17 + r * 3)))
    return [solid(f, d, 'shell', 1700, longest=.55, hard=60).tint(tc)]


def ladybird():      # towards +X, belly near y = 0
    f = Field((-1.6, 1.4), (-.15, 1.2), (-1.4, 1.4), .035); d = np.sqrt((f.X / 1.36) ** 2 + (f.Y / 1.05) ** 2 + (f.Z / 1.22) ** 2) - 1; d = smax(d, .08 - f.Y, .08); d = np.maximum(d, .92 - 0 - (f.X * -1 + 1.75)); d = np.maximum(d, -np.maximum(np.abs(f.Z) - .025, -(d + .06))); out = [solid(f, d, 'lady', 700, longest=.6)]
    P = lambda x, z: (x, 1.05 * math.sqrt(max(0, 1 - (x / 1.36) ** 2 - (z / 1.22) ** 2)), z); N = lambda p: np.array([p[0] / 1.85, p[1] / 1.1, p[2] / 1.49])
    for x, z, r in ((.45, .52, .20), (-.25, .72, .24), (-.80, .42, .20), (.02, .28, .15)): out += [ball((0, 0, 0), r, 'ladyb', 9, 3, (1, .22, 1), 0, PI / 2).moved(align(N(P(x, s * z))), P(x, s * z)) for s in (1, -1)]
    out += [ball((1.02, .34, 0), .62, 'ladyb', 12, 7, (.75, .8, 1.15)), ball((1.42, .28, 0), .36, 'ladyb', 9, 6, (.9, .8, 1.1)), disc(1.1, .16, 'ladyb', 14, 'y', (-.1, .06, 0))] + [ball((1.22, .58, s * .42), .19, 'ladyw', 7, 4, (1, .6, .8)) for s in (1, -1)]
    return out + [tube([(x, .1, s * .9), (x + dx * .6, .16, s * 1.35), (x + dx, -.12, s * 1.62)], .055, 'ladyb', 4) for s in (1, -1) for x, dx in ((.6, .35), (0, 0), (-.6, -.35))] + [tube([(1.65, .4, s * .15), (1.95, .62, s * .38)], .035, 'ladyb', 4) for s in (1, -1)]


PROPS = dict(pebble1=lambda: pebble(0), pebble2=lambda: pebble(1), pebble3=lambda: pebble(2), rock1=lambda: rock(0), rock2=lambda: rock(1), brick1=lambda: brick(0), brick2=lambda: brick(1), pot=pot, potempty=potempty, geranium=geranium, boxball=boxball, hedgeside=lambda: hedge(True), hedgetop=lambda: hedge(False), grasspot=grasspot, cushion=cushion,
             tulip1=lambda: tulip(0), tulip2=lambda: tulip(1), tulip3=lambda: tulip(2), daisy=daisy, lawndaisy=lawndaisy, dandelion=dandelion, leaf1=lambda: fallen(0), leaf2=lambda: fallen(1), leaf3=lambda: fallen(2), hosta=hosta, shroom=lambda: shroom(0), agaric=lambda: shroom(1),
             bath=bath, can=can, spraybase=spraybase, sprayhead=sprayhead, nozzle=nozzle, jump=jump, gnome=gnome, castle=castle, bucket=bucket, spade=spade, rake=rake, snailbody=snailbody, snailshell=snailshell, ladybird=ladybird)
