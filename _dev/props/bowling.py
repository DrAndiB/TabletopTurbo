"""Ten-Pin Drift: bowling balls with drilled holes, the rental shoe, wrist glove, towel, rosin bag, ball cup and pencil. In table units (1 unit = 1 cm)."""
from vh_lib import *
from garden import mix, lay, step, wob, grey, sheet, join, cut_base, split, paint
from gingerbread import col, facet, bx
from toybox import cap, chain, top
from butter import turned
cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 33 cloth, 38 marbled urethane in the instance's colour)
MAT.update(ure=((1, 1, 1), .16, 0, 1, 38), hole=((.012, .012, .016), .35, 0, .3, 0), hide=((.9, .86, .77), .46, 0, .45, 0), sole=((.30, .20, .13), .62, 0, .15, 0), lace=((.95, .93, .87), .85, 0, 0, 0), lining=((.30, .22, .17), .92, 0, 0, 0), brass=((.80, .62, .32), .32, .85, .2, 0),
           glove=((.10, .10, .11), .72, 0, .05, 0), strap=((.76, .13, .14), .60, 0, .15, 0), steel=((.74, .76, .79), .28, .85, .2, 0), terry=((.36, .16, .56), .97, 0, 0, 33), sack=((.93, .91, .86), .95, 0, 0, 0), string=((.72, .10, .12), .8, 0, 0, 0), rub=((.075, .075, .08), .8, 0, 0, 0),
           pith=((.9, .5, .5), .9, 0, 0, 0), wood=((.86, .68, .48), .8, 0, 0, 0), lead=((.12, .12, .13), .5, 0, 0, 0), yel=((.95, .74, .12), .35, 0, .6, 0), white=((.95, .94, .90), .4, 0, .4, 0))


def ball_():      # radius 10.9, middle at the origin; the three holes point up and a little towards +X
    R = 10.9; f = Field((-11.3, 11.3), (-11.3, 11.3), (-11.3, 11.3), .19); d = np.sqrt(f.X ** 2 + f.Y ** 2 + f.Z ** 2) - R; q = d
    H = [((sin(a) * cos(b), cos(a), sin(a) * sin(b)), r) for a, b, r in ((.30, .55, 1.28), (.30, -.55, 1.28), (.40, PI, 1.50))]
    for n, r in H: t = f.X * n[0] + f.Y * n[1] + f.Z * n[2]; l = np.sqrt(np.maximum(f.X ** 2 + f.Y ** 2 + f.Z ** 2 - t * t, 0)) - r; d = smax(d, -np.maximum(l, 5.5 - t), .30)
    p = solid(f, d, 'ure', 1500, sym=False, longest=4.2); lit = lambda x, y, z: np.sqrt(x * x + y * y + z * z) - R + .42; return [paint(p, (.05, .05, .05), [(lit, (1, 1, 1))])]


# ------------------------------------------------------------------ rental shoe
def shoe():      # along X, toe at +14.6, on y = 0
    f = Field((-15.6, 15.8), (-.1, 11.6), (-6.4, 6.6), .15)
    P = [(-14.5, -1.5, 1.2), (-13.4, -3.1, 1.6), (-9, -3.9, 4), (-2, -3.9, 6), (5, -5.0, 5), (10.5, -4.6, 4), (13.9, -2.4, 2.4), (14.5, .2, 1.8), (12.6, 3.2, 3.5), (8, 5.0, 5), (3, 4.9, 6), (-3, 3.9, 8), (-9, 3.9, 4), (-13.4, 3.1, 1.6), (-14.5, 1.5, 1.2)]
    plan = f.plan(P); S = [(-14.6, .9, .1), (-14.6, 9.9, .7), (-12.6, 10.0, .9), (-9.4, 8.6, 3), (-5.4, 8.7, 2.5), (-2.6, 9.3, 1.2), (.6, 7.8, 5), (5.5, 6.1, 5), (10.5, 5.0, 5), (14.3, 3.6, 2.2), (14.9, .9, .1)]
    side = f.side(S); tap = .15 * np.maximum(f.Y - 2.5, 0) * np.clip((4 - f.X) / 8, 0, 1); body = smax(plan + tap, side, 3.2)
    cav = smax(plan + tap + .78, f.side([(-12.6, 2.4, 1.2), (-5, 2.4, 1), (-1.2, 4.2, 1), (-2.9, 9.0, .5), (-3.1, 13, .1), (-13.5, 13, .1)]), .7); d = smax(body, -cav, .40)
    slot = np.maximum(np.maximum(np.abs(f.Z) - (.95 + .04 * (5 - f.X)), -(body + .50)), np.maximum(f.X - 5.2, -3.2 - f.X)); d = smax(d, -slot, .16)
    look = lambda A: (A := np.broadcast_to(A, f.shape).astype(np.float32)) is not None and (lambda x, y, z: sample(A, f, np.stack([x, y, z], 1)))
    inner, gap = look(cav), look(slot); cream, red, navy, seam, thread = (.90, .85, .74), (.60, .09, .11), (.10, .15, .33), (.20, .13, .11), (.95, .91, .82)
    toe = lambda x, y, z: x - 8.4 + .11 * z * z; heelp = lambda x, y, z: np.where(x < 0, -x - 9.0 + .35 * (y - 4), -9.); st = lambda x, y, z: x + .85 * y - 7.6; bar = lambda x, y, z: np.minimum(1.3 - np.abs(st(x, y, z)), np.abs(z) - 1.9 + .0 * x)
    up = solid(f, d, 'hide', 1900, sym=False, longest=4); up.lit = .22
    out = [paint(up, cream, [(bar, navy), (lambda x, y, z: np.where(np.abs(z) > 1.8, np.abs(st(x, y, z)) - 1.42, 9.), thread, .10), (toe, red), (heelp, red), (toe, seam, .10), (heelp, seam, .10), (lambda x, y, z: toe(x, y, z) - .55, thread, .07), (lambda x, y, z: heelp(x, y, z) - .55, thread, .07), (lambda x, y, z: -.13 - gap(x, y, z), (.80, .76, .66)), (lambda x, y, z: .16 - inner(x, y, z), (.27, .19, .15))])]
    s = smax(plan - .36, np.abs(f.Y - .78) - .38, .22); heel = smax(smax(plan - .16, f.X + 5.4, .3), np.abs(f.Y - .32) - .34, .12); fore = smax(smax(plan - .16, -1.2 - f.X, 1.), np.abs(f.Y - .34) - .30, .12); s = np.minimum(np.minimum(s, heel), fore)
    out.append(solid(f, s, 'sole', 760, sym=False, longest=4).tint(lambda x, y, z: lay(lay(np.tile((.34, .22, .14), (len(x), 1)), (.85, .77, .62), step(1.02, 1.10, y)), (.09, .085, .08), (x < -5.2) & (y < .5))))
    g = lambda x: top(f, body, x); st_ = [(1.2, g(1.2) - .75, 1.05), (-.8, g(-.8) - .35, 1.3), (-2.6, 9.15, 1.75), (-3.9, 10.0, 2.05), (-4.9, 10.9, 1.95), (-5.3, 11.2, 1.3)]; G = []
    for i, (x, y, w) in enumerate(st_):      # tongue: a padded strip that comes out from under the laces
        a, b = st_[max(i - 1, 0)], st_[min(i + 1, 5)]; q = math.hypot(b[0] - a[0], b[1] - a[1]); nx_, ny_ = (b[1] - a[1]) / q, (a[0] - b[0]) / q; G.append([(x + nx_ * h, y + ny_ * h - .10 * v * v, v) for h, v in ((.22 * np.sign(sin(t)) * abs(sin(t)) ** .5, w * np.sign(cos(t)) * abs(cos(t)) ** .5) for t in np.linspace(0, TAU, 13))])
    t = grid_part(G, 'hide', 50); t = t if (t.N[..., 1] * np.sign(t.N[..., 1])).mean() and ((t.V[t.F].mean(1) - t.V.mean(0)) * t.N.mean(1)).sum() > 0 else grid_part(G, 'hide', 50, True); t.lit = .3; out.append(col(t, (.93, .90, .82)))
    X = np.linspace(-2.0, 4.4, 5); E = []
    for i, x in enumerate(X):
        w = 1.55 + .05 * (5 - x); y0 = g(x) - .035 * w * w; M = rot('z', -math.atan2(g(x - .5) - g(x + .5), 1.)); E += [lathe([(-.06, .40), (.07, .38), (.10, .28), (.02, .20)], 'brass', 9, 'y').moved(rot('x', e * .22) @ M, (x, y0 + .04, e * w)) for e in (-1, 1)]
        e = 1 if i % 2 else -1; t = tube([(x, y0 - .02, -w * e), (x - .1, y0 + .34, -.8 * w * e), (x - .35, g(x) + .36, 0), (x - .7, y0 + .40, .8 * w * e), (x - .85, y0 + .12, 1.02 * w * e)], .20, 'lace', 5); out.append(t)
        if i < 4: out.append(tube([(x, y0 + .06, w * e), (x + .6, g(x + .6) + .16, .5 * w * e), (x + 1.2, g(x + 1.2) + .16, -.5 * w * e), (x + 1.6, g(x + 1.6) - .06, -w * e)], .19, 'lace', 5))
    out.append(join(E)); return out


# ------------------------------------------------------------------ wrist glove, back of the hand up, fingers towards +X
def glove():
    f = Field((-10.2, 12.2), (-.1, 4.4), (-7.4, 8.8), .135); palm = f.box((.2, 1.6, .1), (4.3, 1.45, 4.25), 1.35); d = palm
    for z, tip, k in ((3.25, 9.7, .02), (1.05, 10.9, .0), (-1.15, 10.2, -.02), (-3.3, 8.4, -.028)): d = smin(d, chain(f, [(3.2, 1.75, z, 1.12), (6.2, 2.15, z + k * 40, 1.04), (tip, 1.0, z + k * 85, .84)], .25), .45)
    d = smin(d, chain(f, [(-2.2, 1.5, 3.2, 1.35), (1.4, 1.65, 6.2, 1.16), (4.3, 1.15, 7.5, .92)], .3), .8)
    wr = np.sqrt(((f.Z + .1) / 2.15) ** 2 + (f.Y - 1.72) ** 2) - 1.62; wr = np.maximum(wr, 0) + np.minimum(wr, 0); cuff = smax(wr, np.maximum(-9.6 - f.X, f.X + 2.5), .25); d = smin(d, cuff, .9)
    d = smax(d, -np.maximum(wr + .42, f.X + 6.6), .15); d = smax(d, -f.Y + .02, .12); mesh = lambda u, v: .5 + .5 * np.sign(np.sin(u * 7.5) * np.sin(v * 7.5))
    WR = np.broadcast_to(wr, f.shape).astype(np.float32); wrist = lambda x, y, z: np.where(x < -6.8, -.22 - sample(WR, f, np.stack([x, y, z], 1)), -9.)
    back = lambda x, y, z: np.minimum(np.minimum(y - 1.75, x + 3.0), np.minimum(8.0 - x, 4.6 - np.abs(z))); piping = lambda k: (lambda x, y, z: np.where((x > 2.9) & (x < 5.6) & (y > 1.2), z - k, 9.))
    p = solid(f, d, 'glove', 1900, sym=False, longest=2.2); p.lit = .25; p = paint(cut_base(p, .06), (.085, .085, .095), [(back, (.23, .24, .28)), (lambda x, y, z: np.where(y > 1.6, x - 3.3, 9.), (.085, .085, .095), .16), (piping(2.15), (.78, .13, .14), .15), (piping(-.05), (.78, .13, .14), .15), (piping(-2.2), (.78, .13, .14), .15), (lambda x, y, z: -9.25 - x, (.78, .13, .14)), (wrist, (.02, .02, .025))]); out = [p]
    b = np.maximum(np.abs(wr - .16) - .16, np.abs(f.X + 6.4) - 1.55); b = smax(b, -f.Y + .03, .05); b2 = smax(np.maximum(np.abs(wr - .42) - .13, np.maximum(np.abs(f.X + 6.4) - 1.25, -(f.Z - .4))), -(f.Y - 1.0), .05)
    out += [paint(cut_base(solid(f, b, 'strap', 420, sym=False, longest=3), .06), (.74, .12, .13), [(lambda x, y, z: np.abs(x + 6.4) - 1.2, (.95, .92, .88), .09)]), solid(f, b2, 'glove', 160, sym=False, longest=3)]
    out += [rbox((.1, 3.22, -.1), (5.0, .34, 5.0), .16, 'steel', seg=2), rbox((.1, 3.40, -.1), (3.4, .10, 3.4), .04, 'strap')] + [lathe([(3.36, .34), (3.48, .30), (3.52, 0)], 'brass', 8, 'y', (.1 + a * 2.0, 0, -.1 + b_ * 2.0)) for a in (-1, 1) for b_ in (-1, 1)]; return out


# ------------------------------------------------------------------ microfibre towel: a sheet that is pushed together and settles on the floor
def towel():
    nx, nz = 38, 28; L, W = 25., 18.; rg = np.random.default_rng(8); a, b = L / (nx - 1), W / (nz - 1); X, Z = np.meshgrid(np.linspace(-L / 2, L / 2, nx), np.linspace(-W / 2, W / 2, nz), indexing='ij')
    n1 = lambda u, v, s: np.sin(u * .50 * s + 1.3 * np.sin(v * .31 * s + 1)) * np.sin(v * .43 * s + .9 * np.sin(u * .37 * s))
    P = np.stack([X, 1.9 + 1.5 * n1(X, Z, 1.) + .5 * n1(X + 5, Z, 2.1), Z], 2); T = P.copy(); r = np.hypot(X / (L / 2), Z / (W / 2)); ang = np.arctan2(Z, X); k = .76 + .05 * np.sin(3 * ang + 1) + .05 * np.sin(5 * ang) - .10 * (1 - r) * np.sin(2 * ang); goal = np.stack([X * k, Z * k], 2); v = np.zeros_like(P); pin = (r > .97) & (rg.uniform(size=r.shape) < .30)
    for i, j in ((9, 8), (17, 19), (28, 9), (30, 20), (12, 22), (21, 5)): pin[i, j] = True
    def fix(P, sl1, sl2, rest, stiff, only_far=False):
        D = P[sl2] - P[sl1]; l = np.linalg.norm(D, axis=-1, keepdims=True) + 1e-9; e = (l - rest) / l * .5 * stiff; e = np.where(l < rest, e, 0) if only_far else e; P[sl1] += e * D; P[sl2] -= e * D
    s = slice; pairs = [((s(0, -1), s(None)), (s(1, None), s(None)), a, .9), ((s(None), s(0, -1)), (s(None), s(1, None)), b, .9), ((s(0, -1), s(0, -1)), (s(1, None), s(1, None)), math.hypot(a, b), .5), ((s(1, None), s(0, -1)), (s(0, -1), s(1, None)), math.hypot(a, b), .5)]
    for it in range(900):
        q = min(1, it / 260); v *= .965; v[..., 1] += .030 * np.maximum(n1(X, Z, 1.) + .5 * n1(X + 5, Z, 2.1), 0) - .012 if it < 320 else -.012; old = P.copy(); P = P + v
        aim = np.stack([X, Z], 2) * (1 - q) + goal * q
        for _ in range(7):
            for A, B, rest, st in pairs: fix(P, A, B, rest, st)
            fix(P, (s(0, -2), s(None)), (s(2, None), s(None)), 2 * a * .86, .22, True); fix(P, (s(None), s(0, -2)), (s(None), s(2, None)), 2 * b * .86, .22, True)
            for ax, ch in ((0, 0), (2, 1)): P[..., ax][pin] = aim[..., ch][pin]
            P[..., 1][pin] = np.minimum(P[..., 1][pin], .3); low = P[..., 1] < .16; P[..., 1] = np.maximum(P[..., 1], .16)
        P[low, 0] = old[low, 0] + .35 * (P[low, 0] - old[low, 0]); P[low, 2] = old[low, 2] + .35 * (P[low, 2] - old[low, 2]); v = np.clip(P - old, -.4, .4)
    print('towel', P[..., 1].max(), np.ptp(P[..., 0]), np.ptp(P[..., 2])); G = P
    from vh_lib import grid_part as gp
    p = gp(G, 'terry', 80); p = p if p.N[..., 1].mean() > 0 else gp(G, 'terry', 80, True); V = p.V
    flat = np.stack([X, Z], 2).reshape(-1, 2); base = G.reshape(-1, 3)      # which spot of the flat towel a vertex is
    def tc(x, y, z):
        i = np.array([np.argmin(((base - q) ** 2).sum(1)) for q in np.stack([x, y, z], 1)]); u, w = flat[i].T; c = mix((.33, .14, .52), (.45, .22, .66), .5 + .5 * wob(x, y, z, .8)); e = np.minimum(L / 2 - np.abs(u), W / 2 - np.abs(w)); return lay(lay(c, (.96, .34, .68), (e < .75) * .9), (.96, .34, .68), .8 * (np.abs(np.abs(u) - L / 2 + 2.9) < .4))
    p.tint(tc); p.lit = .25; edge = np.concatenate([G[:, 0], G[-1, 1:], G[-2::-1, -1], G[0, -2:0:-1]]); return [p, col(tube([tuple(q - (0, .05, 0)) for q in edge[::1]], .15, 'terry', 4, True), (.90, .30, .62))]


def rosin():      # cloth bag tied with a string, neck towards +X, 2.7 high
    f = Field((-4.2, 3.4), (-.1, 3.2), (-3.2, 3.2), .09); a = np.arctan2(f.Z, f.Y - 1.25); w = .09 * np.sin(9 * a) * np.clip((f.X + .5) / 2.4, 0, 1) + .07 * wob(f.X, f.Y, f.Z, 1.5); d = smin(f.ball((-.9, 1.22, 0), 2.45, (1.18, .60, 1.12)), cap(f, (1.4, 1.35, 0), (2.7, 1.5, 0), .95, .50), 1.0) + w; d = smax(d, -f.Y + .02, .5)
    ruff = turned([(0, .42), (.35, .60), (.9, 1.02), (1.25, 1.30), (1.22, 1.22), (.7, .72), (.2, .2), (.1, 0)], 'sack', 36, lambda h, r, t: 1 + .22 * np.clip(h, 0, 1) * np.cos(9 * t), 70).moved(rot('z', -PI / 2 + .12), (2.72, 1.52, 0)).tint(lambda x, y, z: grey(.92 - .12 * step(.9, .2, np.abs(y - 1.5) + np.abs(z))))
    ring = [tube([(2.72 + q, 1.50 + .60 * cos(t), .60 * sin(t)) for t in np.linspace(0, TAU, 13)[:-1]], .12, 'string', 5, True) for q in (-.1, .1)]; return [paint(cut_base(solid(f, d, 'sack', 620, sym=False, longest=1.6), .05), (.93, .915, .87), [(lambda x, y, z: x + 1.95, (.17, .30, .60), .17), (lambda x, y, z: x + .05, (.17, .30, .60), .17)]), ruff] + ring + [tube([(2.7, 1.5, .62), (2.9, .8, 1.3), (2.6, .14, 2.0), (3.4, .12, 2.7), (4.6, .12, 2.5)], .11, 'string', 5, round_=.45), tube([(2.7, 1.7, .62), (3.4, .9, 1.1), (4.0, .14, 1.2), (5.2, .12, .8)], .11, 'string', 5, round_=.45)]


def cup(): return [lathe([(0, 5.7), (0, 6.9), (.35, 7.1), (1.5, 6.75), (2.35, 6.1), (2.55, 5.6), (2.35, 5.15), (1.2, 4.6), (0, 4.6)], 'rub', 28, 'y', angle=40)]


def pencil():      # short score pencil along X, tip at +X
    return [lathe([(-4.4, 0), (-4.4, .30), (-4.25, .38), (3.0, .38)], 'yel', 6, 'x', angle=20), lathe([(3.0, .38), (4.5, .13)], 'wood', 9, 'x'), lathe([(4.5, .13), (4.95, 0)], 'lead', 7, 'x'), lathe([(-3.6, .40), (-3.6, .41), (-3.2, .41), (-3.2, .40)], 'white', 6, 'x', angle=20)]


PROPS = dict(ball=ball_, shoe=shoe, glove=glove, towel=towel, rosin=rosin, cup=cup, pencil=pencil)
