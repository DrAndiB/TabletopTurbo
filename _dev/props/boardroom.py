"""Quarterly Review: the things on a boardroom table. In table units (about 1 cm). Foot at y = 0 unless noted; printed faces come from the game."""
from vh_lib import *
from garden import lay, step, wob, sheet, join, split, paint, align
from gingerbread import col, facet, bx
from toybox import cap, chain, extr, top as surf
from fouer import lit
cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 12 crust, 22 concrete, 25 pebble, 40 leather)
MAT.update(any=((1, 1, 1), .72, 0, 0, 0), plastic=((1, 1, 1), .42, 0, .30, 0), satin=((1, 1, 1), .5, 0, 0, 0), dyed=((1, 1, 1), .16, 0, 1, 1), dyedm=((1, 1, 1), .55, 0, 0, 1), wirec=((1, 1, 1), .24, .55, 0, 1),
           porc=((.95, .94, .91), .12, 0, 1, 0), gilt=((.93, .72, .34), .22, .75, 0, 0), chrome=((.86, .88, .91), .16, .80, 0, 0), steel=((.74, .76, .79), .30, .70, 0, 0), alu=((.62, .64, .68), .38, .55, 0, 0), brass=((.86, .66, .32), .28, .75, 0, 0),
           resin=((.028, .028, .034), .10, 0, 1, 0), black=((.03, .03, .034), .6, 0, 0, 0), gloss=((.03, .03, .036), .10, 0, 1, 0), rubber=((.07, .07, .078), .8, 0, 0, 0), graph=((.12, .125, .14), .40, 0, .35, 0), leather=((.30, .155, .085), .46, 0, .25, 40), hide=((.17, .085, .05), .46, 0, .3, 40),
           paper=((.95, .93, .87), .92, 0, 0, 0), coffee=((.10, .042, .016), .05, 0, 1, 0), crust=((.32, .155, .065), .82, 0, 0, 12), choco=((.12, .05, .025), .30, 0, .5, 0), concrete=((.62, .61, .58), .9, 0, 0, 22), soil=((.16, .10, .06), 1, 0, 0, 0), stone=((1, 1, 1), .7, 0, 0, 0),
           leaf=((1, 1, 1), .46, 0, .35, 0), petal=((1, 1, 1), .55, 0, 0, 0), foil=((.95, .74, .34), .26, .6, 0, 0), mintm=((1, 1, 1), .16, 0, 1, 0), tort=((.20, .085, .025), .14, 0, 1, 0), ledg=((.10, .9, .35), .5, 0, 0, 20))
BLACK, WHITE, GREY = (.05, .05, .057), (.94, .93, .90), (.30, .31, .34)
E = lambda f, c, s: (np.sqrt(((f.X - c[0]) / s[0]) ** 2 + ((f.Y - c[1]) / s[1]) ** 2 + ((f.Z - c[2]) / s[2]) ** 2) - 1) * min(s)
flat = lambda f, d2, y, t, r=.12: smax(d2, np.abs(f.Y - y) - t, r)      # outline in the plan with thickness
def at(ps, x=0., y=0., z=0., ry=0., s=1., M=None): return [p.moved((np.eye(3) if M is None else M) @ rot('y', ry) * s, (x, y, z)) for p in ps]
def ground(ps, y=0.): m = min(p.V[:, 1].min() for p in ps); return [p.moved(t=(0, y - m, 0)) for p in ps]


# ------------------------------------------------------------------ china
def _saucer(): return [lathe([(0, 0), (0, 5.2), (.22, 5.5), (.34, 6.2), (.92, 8.6), (1.28, 9.12), (1.42, 9.10), (1.40, 8.86), (.98, 8.2), (.72, 6.6), (.60, 4.6), (.60, 3.5), (.50, 3.3), (.50, 0)], 'porc', 40, 'y'), lathe([(1.30, 9.13), (1.43, 9.13), (1.46, 8.98), (1.40, 8.80)], 'gilt', 40, 'y')]
def _ear(P, r): return tube(P, r, 'porc', 8, round_=1.1)
def spoon(L=9.):      # teaspoon, bowl at the origin, handle towards -X, lying on its bowl
    t = np.linspace(-1, 1, 9); s = np.linspace(-1, 1, 7); P, Q = [], []
    for v in s:
        w = [.95 * math.sqrt(max(0, 1 - a * a)) * (1 + .12 * a) + .02 for a in t]; P.append([(1.5 * a, .10 + .42 * (max(0, a * a) * .8 + v * v * .9 * (1 - a * a)), v * k) for a, k in zip(t, w)])
    b = grid_part(P, 'chrome', 60); b = b if b.N[:, :, 1].mean() > 0 else grid_part(P, 'chrome', 60, True); under = grid_part([[(x, y - .09, z) for x, y, z in r] for r in P], 'chrome', 60); under = under if under.N[:, :, 1].mean() < 0 else grid_part([[(x, y - .09, z) for x, y, z in r] for r in P], 'chrome', 60, True)
    X = np.linspace(-1.2, -L, 9); H = [(x, .46 + .55 * sin(min(1, (-x - 1.2) / (L - 1.2)) * 2.6), .20 + .30 * max(0, (-x - L * .55) / (L * .45))) for x in X]
    top = grid_part([[(x, y + (.09 if abs(k) < 1 else 0), k * w) for x, y, w in H] for k in (-1, -.4, .4, 1)], 'chrome', 60); top = top if top.N[:, :, 1].mean() > 0 else grid_part([[(x, y + (.09 if abs(k) < 1 else 0), k * w) for x, y, w in H] for k in (-1, -.4, .4, 1)], 'chrome', 60, True)
    low = grid_part([[(x, y - .08, k * w) for x, y, w in H] for k in (-1, 1)], 'chrome', 60); low = low if low.N[:, :, 1].mean() < 0 else grid_part([[(x, y - .08, k * w) for x, y, w in H] for k in (-1, 1)], 'chrome', 60, True)
    return [lit(p, .6) for p in (b, under, top, low)]
def choc(): return [rbox((0, .36, 0), (2.5, .70, 2.5), .18, 'dyedm', 1), lit(rbox((0, .40, 0), (2.62, .30, 1.1), .10, 'foil'), .7)]      # wrapped square of chocolate
def cup():      # saucer, cup with a drawn ear at +X, spoon, chocolate; the milk picture (r 4.85, y = 7.0) comes from the game
    c = lathe([(.60, 0), (.60, 2.35), (1.0, 2.50), (1.15, 2.42), (1.42, 2.75), (2.1, 3.55), (3.2, 4.22), (4.8, 4.78), (6.6, 5.18), (7.72, 5.36), (7.86, 5.30), (7.86, 5.16), (7.0, 4.90), (4.6, 4.55), (3.0, 3.9)], 'porc', 44, 'y')
    e = _ear([(4.9, 6.5, 0), (6.3, 7.05, 0), (7.75, 6.6, 0), (7.9, 5.2, 0), (6.8, 3.9, 0), (4.4, 3.3, 0)], [.46, .42, .40, .40, .42, .48]); g = lathe([(7.62, 5.37), (7.80, 5.39), (7.90, 5.28), (7.88, 5.14)], 'gilt', 44, 'y')
    return [join([c] + _saucer()[:1])] + [_saucer()[1], g, e] + at(spoon(), -.6, .92, 6.6, .16) + at(choc(), -6.7, .98, -1.9, .7)
def _esp(res=False):      # small cup standing at y = 0, 4.6 high, ear at +X
    c = lathe([(0, 0), (0, 1.75), (.35, 1.9), (.5, 1.8), (.9, 2.45), (1.9, 2.95), (3.4, 3.24), (4.5, 3.38), (4.62, 3.33), (4.62, 3.20), (3.6, 3.02), (2.0, 2.66), (1.15, 1.9), (1.0, 0)], 'porc', 36, 'y'); e = _ear([(3.28, 3.95, 0), (4.1, 4.2, 0), (5.0, 3.7, 0), (4.9, 2.7, 0), (4.1, 2.0, 0), (2.9, 1.7, 0)], [.32, .29, .27, .27, .29, .33])
    return [c, lathe([(4.46, 3.39), (4.60, 3.41), (4.66, 3.32), (4.64, 3.18)], 'gilt', 36, 'y'), e]
def espresso():
    cr = lathe([(4.05, 3.08), (4.10, 2.9), (4.10, 2.2), (4.10, 0)], 'coffee', 28, 'y'); cr = paint(cr, (.10, .042, .016), [(lambda x, y, z: np.hypot(x, z) + .22 * wob(x * 1.5, y, z * 1.5) - 2.35, (.50, .27, .10))])
    return [join([_saucer()[0]])] + [_saucer()[1]] + at(_esp(), 0, .60, 0) + [lit(cr.moved(t=(0, .55, 0)), .8)] + at(spoon(7.6), -.4, .92, 6.0, .16) + at(choc(), -5.9, .98, -2.6, .5, .9)
def fallen():      # small cup on its side, mouth towards +Z, coffee left in it
    inn = lathe([(3.9, 3.02), (3.6, 2.96), (2.0, 2.58), (1.24, 1.84), (1.08, 0)], 'coffee', 24, 'y', a0=PI * .70, a1=PI * 1.30); ps = _esp() + [lit(inn, .6)]
    M = rot('y', .0) @ rot('x', PI / 2 - .26) @ rot('y', 1.9); return ground([p.moved(M) for p in ps])
def saucer(): return _saucer()


# ------------------------------------------------------------------ writing things
def pen():      # fountain pen along X, axis at y = .8, nib at +X 11.4; cap closed off with its own ring, in the instance's colour
    out = [lathe([(-7.0, 0), (-6.98, .36), (-6.6, .62), (-5.4, .80), (-1.2, .84), (-1.0, .84)], 'dyed', 18, 'x', (0, .8, 0)), lathe([(-1.0, .86), (-.9, .92), (-.55, .92), (-.45, .86), (-.35, .86), (-.25, .92), (-.05, .92), (.05, .84), (.05, .70)], 'gilt', 18, 'x', (0, .8, 0)),
           lathe([(.05, .72), (3.0, .76), (7.2, .66), (7.3, .60)], 'dyed', 18, 'x', (0, .8, 0)), lathe([(7.3, .66), (7.5, .66), (7.55, .52)], 'gilt', 18, 'x', (0, .8, 0)), lathe([(7.5, .55), (8.3, .47), (9.3, .43), (9.5, .50), (9.6, .40), (9.6, 0)], 'resin', 16, 'x', (0, .8, 0))]
    P = [[(9.5, .36, -.34), (9.5, .42, 0), (9.5, .36, .34)], [(10.1, .28, -.42), (10.1, .40, 0), (10.1, .28, .42)], [(10.9, .14, -.20), (10.9, .22, 0), (10.9, .14, .20)], [(11.6, .02, -.03), (11.6, .04, 0), (11.6, .02, .03)]]; n = sheet(P, 'gilt'); n2 = sheet([[(x, y - .06, z) for x, y, z in r] for r in P], 'gilt', up=(0, -1, 0)); out += [lit(q.moved(t=(0, .8 + .02, 0)), .9) for q in (n, n2)]
    out += [lit(bx((10.6, 1.02, 0), (1.5, .02, .035), 'black', rot('z', -.2)), .3), lit(tube([(-6.7, .8 + .55, 0), (-6.6, 1.78, 0), (-5.6, 1.84, 0), (-2.4, 1.70, 0)], [.18, .20, .17, .13], 'gilt', 6), .9), ball((-2.4, 1.68, 0), .20, 'gilt', 8, 6)]
    return out
def clip():      # paper clip, one bent wire, 4.4 long, lying flat; y = 0 is its underside
    K, c = .0172, (128, 32); arc = lambda x, y, r, a, b, n=4: [(x + r * cos(a + (b - a) * i / n), y + r * sin(a + (b - a) * i / n)) for i in range(n + 1)]
    P = [(40, 40)] + arc(226, 28, 12, PI / 2, -PI / 2) + arc(22, 32, 16, -PI / 2, -3 * PI / 2) + arc(200, 36, 12, PI / 2, -PI / 2) + [(60, 24)]; k = len(P)
    return [lit(tube([((x - c[0]) * K, .075 + (.10 if 6 <= i else 0) + (.04 if i > 11 else 0), (y - c[1]) * K) for i, (x, y) in enumerate(P)], .075, 'wirec', 4), .9)]
def clipbox():      # small carton on its side, open towards +X, 9 x 3.4 x 5.6; the print on top comes from the game
    B = (.16, .37, .80); D = (.11, .27, .62); t = .09; out = [col(bx((0, t / 2 + .02, 0), (9, t, 5.6), 'satin'), D), col(bx((0, 3.35, 0), (9, t, 5.6), 'satin'), B), col(bx((0, 1.7, 2.75), (9, 3.3, t), 'satin'), D), col(bx((0, 1.7, -2.75), (9, 3.3, t), 'satin'), D), col(bx((-4.45, 1.7, 0), (t, 3.3, 5.5), 'satin'), D)]
    out += [col(bx((5.6, 3.62, 0), (2.4, t, 5.4), 'satin', rot('z', .30)), B), col(bx((5.4, 1.75, 3.35), (2.1, 3.2, t), 'satin', rot('y', -.7)), (.80, .78, .72)), col(bx((5.4, 1.75, -3.35), (2.1, 3.2, t), 'satin', rot('y', .7)), (.80, .78, .72)), col(bx((5.7, .16, 0), (2.5, t, 5.4), 'satin', rot('z', -.03)), (.80, .78, .72))]
    c = clip()[0]; g = np.random.default_rng(4); return out + [col(c.moved(rot('y', g.uniform(-.35, .35) + PI * (i % 2)) @ rot('x', g.uniform(-.3, .3)), (g.uniform(-1.0, 3.4), .35 + g.uniform(0, 1.3), g.uniform(-1.3, 1.3))), ((.80, .82, .85), (.86, .66, .32))[i % 5 == 0]) for i in range(16)]
def clicker():      # presenter's remote, 10 x 1.4 x 3, light at +X
    f = Field((-5.4, 5.4), (-.1, 1.7), (-1.8, 1.8), .1); d = smax(f.box((0, .72, 0), (5, .70, 1.45 - 0 * f.X), .6), np.abs(f.Z) - 1.5 + .012 * f.X ** 2, .3); out = [solid(f, d, 'graph', 420, hard=60, longest=4)]
    for x, r, c in ((2.0, .62, GREY), (0, .74, GREY), (-2.0, .62, (.62, .12, .09))): out += [col(lathe([(1.36, r), (1.50, r), (1.56, r - .12), (1.54, 0)], 'plastic', 14, 'y', (x, 0, 0)), c)]
    return out + [lathe([(4.7, .42), (5.12, .42), (5.12, .26), (5.0, 0)], 'steel', 12, 'x', (0, .75, 0)), col(bx((-3.6, 1.42, 0), (1.3, .02, .5), 'any'), WHITE)]
def stapler():      # 16 long, jaws at +X
    f = Field((-8.4, 8.4), (-.1, 5.2), (-1.9, 1.9), .12); d = smax(f.box((0, 3.3, 0), (7.7, 1.0, 1.25), .8), f.Y - (4.5 - .012 * (f.X + 2) ** 2), .5)
    out = [solid(f, d, 'gloss', 520, hard=60, longest=5), rbox((-.2, .38, 0), (15.8, .7, 3.0), .3, 'gloss', 2), lit(rbox((.6, 2.12, 0), (14.2, .55, 1.5), .08, 'chrome'), .7), rbox((7.2, 2.05, 0), (.9, .8, 1.7), .12, 'chrome'), rbox((6.6, .82, 0), (1.9, .16, 1.7), .06, 'chrome'), rbox((-6.6, 1.5, 0), (1.8, 2.2, 1.9), .3, 'gloss'), lathe([(-1.15, 0), (-1.15, .42), (1.15, .42), (1.15, 0)], 'chrome', 14, 'z', (-6.6, 2.0, 0))]
    return out + [col(bx((1.6, 4.36, 0), (4.0, .02, .7), 'any', rot('z', -.09)), (.75, .60, .30))]
def staple(): return [lit(tube([(-.55, .07, .45), (-.55, .07, 0), (.55, .07, 0), (.55, .07, .45)], .06, 'steel', 4), .9)]


# ------------------------------------------------------------------ machines
def speaker():      # conference phone, three arms (tips at r = 11.8), top at y = 5.6; display and lamps come from the game
    f = Field((-15.6, 15.6), (-.1, 6.4), (-15.6, 15.6), .3); A = [i / 3 * TAU for i in range(3)]; R = np.sqrt(f.X ** 2 + f.Z ** 2); a = None
    for t in A: u = np.clip(f.X * cos(t) + f.Z * sin(t), 0, 11.6); q = np.sqrt((f.X - u * cos(t)) ** 2 + (f.Z - u * sin(t)) ** 2) - 3.25; a = q if a is None else smin(a, q, 6.5)
    top = 5.55 + .5 * np.exp(-(R / 6.5) ** 4) - .022 * np.maximum(R - 6, 0) ** 1.6 * .8; body = smax(smax(a, f.Y - top, 1.3), 1.0 - f.Y, .5); out = [solid(f, body, 'graph', 1500, sym=False, hard=60, longest=6)]
    foot = smax(a + .9, np.maximum(f.Y - 1.3, .05 - f.Y), .1); out.append(solid(f, foot, 'black', 260, sym=False, longest=9))
    for t in A:
        M = rot('y', -t)      # +X out along the arm
        for i in range(7): x = 7.1 + i * .62; h = surf(f, body, x * cos(t), x * sin(t)) + .06; out.append(lit(bx(M @ np.array((x, h + .02, 0)), (.30, .16, 3.9 - .16 * i), 'black', M, skip=('-y',)), .5))
        N = rot('y', -t - PI / 3)
        for j, z in enumerate((-1.15, 1.15)): c = {0: (.62, .12, .09), 1: (.12, .46, .20)}.get(j if t == 0 else 9, GREY); out.append(col(lathe([(5.2, .82), (5.72, .82), (5.80, .68), (5.76, 0)], 'plastic', 14, 'y').moved(N, N @ np.array((7.0, 0, z))), c))
    return out + [lathe([(5.45, 6.4), (5.95, 6.25), (6.02, 6.05), (6.02, 5.7)], 'chrome', 44, 'y')]
def laptop():      # lower half, 36 x 1.4 x 25, hinge at -Z; the screen comes from the game
    out = [rbox((0, .74, 0), (36, 1.32, 25), .55, 'alu', 3), lit(bx((0, 1.402, -3.4), (31.4, .02, 11.6), 'black', skip=('-y',)), .4), lathe([(-14, 0), (-14, .55), (14, .55), (14, 0)], 'graph', 12, 'x', (0, 1.25, -12.2))]; KEY = (.075, .078, .088)
    rows = [(-8.45, 1.25, [2.0] * 15), (-6.75, 1.72, [2.0] * 13 + [3.6]), (-4.82, 1.72, [3.0] + [2.0] * 12 + [2.6]), (-2.89, 1.72, [3.5] + [2.0] * 11 + [4.1]), (-.96, 1.72, [4.6] + [2.0] * 10 + [5.0]), (.97, 1.72, [2.0, 2.0, 2.4, 10.6, 2.4, 2.0, 2.0, 2.0, 2.0])]
    for z, d, W in rows:
        k = 30.6 / sum(W); x = -15.3
        for w in W: out.append(lit(col(bx((x + w * k / 2, 1.47, z), (w * k - .26, .12, d - .24), 'satin', skip=('-y',)), KEY), .75)); x += w * k
    out += [lit(col(rbox((0, 1.40, 7.2), (12.6, .05, 8.0), .02, 'alu'), (.54, .56, .60)), .8)]
    for x in (-16.9, 16.9): out.append(lit(bx((x, 1.402, -3.4), (.9, .02, 11.2), 'black', skip=('-y',)), .5))
    return out + [bx((18.0, .72, z), (.04, .35, 1.1), 'black') for z in (-8, -5.6)] + [bx((-18.0, .72, z), (.04, .35, 1.1), 'black') for z in (-8, -5.6, -3.2)]
def plug():      # USB-C plug, cable at +X
    return [rbox((-.8, .45, 0), (1.9, .8, 1.3), .3, 'any', 2), bx((-2.0, .45, 0), (.9, .3, .85), 'steel'), lit(tube([(.1, .45, 0), (1.4, .45, 0)], [.42, .34], 'any', 8), .8)]
def grommet():      # ring of a cable hole, r 3.3, with a brush; the black below comes from the game
    out = [lathe([(.02, 4.3), (.44, 4.05), (.50, 3.5), (.42, 3.36), (.02, 3.32)], 'steel', 40, 'y', angle=60)]; g = np.random.default_rng(3); V, F = [], []
    for i in range(96): a, r = i / 96 * TAU, g.uniform(.9, 2.2); u = g.uniform(-.10, .10); k = len(V); V += [(3.36 * cos(a - .034), .20, 3.36 * sin(a - .034)), (3.36 * cos(a + .034), .20, 3.36 * sin(a + .034)), (r * cos(a + u), .12, r * sin(a + u))]; F.append((k, k + 2, k + 1))
    p = smooth_part(V, F, 'black', 5); p = p if p.N[:, :, 1].mean() > 0 else Part(p.V, p.F[:, ::-1], -p.N, 'black'); p.lit = .4; return out + [col(p, (.08, .08, .09))]
def outlet():      # closed floor box in the table: brushed lid with two flaps, cable leaves at +Z
    return [rbox((0, .10, 0), (11, .24, 11), .08, 'steel'), lit(rbox((0, .22, -2.5), (9.6, .16, 4.4), .06, 'alu'), .8), lit(rbox((0, .22, 2.3), (9.6, .16, 4.4), .06, 'alu'), .8), lit(bx((0, .31, 4.0), (2.2, .02, .9), 'black'), .4), lit(bx((0, .31, -4.0), (2.2, .02, .9), 'black'), .4), lit(bx((0, .24, -.1), (9.6, .02, .26), 'black'), .4)] + [lit(disc(.34, .05, 'brass', 10, 'y', (x, .24, z)), .7) for x in (-5.05, 5.05) for z in (-5.05, 5.05)]


# ------------------------------------------------------------------ paper
def report():      # comb-bound report, 30 x 1 x 21 (stretched in height), binding at -X, cover in the instance's colour
    g = np.random.default_rng(8); pg = facet(rbox((.2, .5, 0), (29.2, .84, 20.6), .02, 'paper'), lambda x, y, z: (.93, .91, .85)); out = [pg]
    for i in range(6): y = .16 + i * .13; out.append(lit(col(bx((.2 + g.uniform(-.1, .1), y, g.uniform(-.1, .1)), (29.36, .05, 20.76), 'paper', skip=('-y', '+y')), (.78, .75, .68)), .7))
    out += [bx((0, .035, 0), (30, .07, 21), 'dyedm'), bx((0, .965, 0), (30, .07, 21), 'dyedm')]
    for i in range(22): z = -9.6 + i * .914; out.append(lit(tube([(-14.2, 1.0, z), (-14.5, 1.14, z), (-15.1, 1.05, z), (-15.35, .5, z), (-15.1, -.02, z), (-14.6, .02, z)], .13, 'steel', 4), .8))
    return out
def rampbook():      # the same as a ramp: 15 along X, 27 across, 1.6 thick, top at y = 0
    g = np.random.default_rng(9); out = [bx((0, -.80, 0), (14.7, 1.4, 26.6), 'paper')]
    for i in range(8): out.append(lit(col(bx((g.uniform(-.06, .06), -1.42 + i * .17, g.uniform(-.06, .06)), (14.84, .07, 26.76), 'paper', skip=('-y', '+y')), (.78, .75, .68)), .7))
    out += [col(bx((0, y, 0), (15, .10, 27), 'satin'), (.085, .13, .24)) for y in (-.05, -1.55)]
    for i in range(16): x = -6.8 + i * .907; out.append(lit(tube([(x, -.02, 12.9), (x, .14, 13.3), (x, 0, 13.75), (x, -.8, 13.95), (x, -1.6, 13.75), (x, -1.6, 13.2)], .14, 'gilt', 4), .8))
    return out
def case():      # glasses case lying across under the ramp, 6 x 2.6 x 17
    f = Field((-3.4, 3.4), (-.1, 2.9), (-9, 9), .14); d = smax(cap(f, (0, 1.32, -5.9), (0, 1.32, 5.9), 2.75), np.abs(f.Y - 1.3) - 1.3, .9); return [solid(f, d, 'leather', 420, hard=60, longest=5), bx((3.0, 1.3, 0), (.3, .10, 10), 'gilt')]
def binder():      # lever-arch file standing, 8 x 30 x 24, spine at +Z in the instance's colour; the label comes from the game (z = 12.02)
    g = np.random.default_rng(6); out = [rbox((0, 15, 11.8), (8.0, 30, .42), .10, 'dyedm')] + [rbox((s * 3.82, 15, -.1), (.34, 30, 23.6), .08, 'dyedm') for s in (-1, 1)] + [lit(bx((0, 14.6, -.6), (6.0, 28.4, 20.6), 'paper'), .8)]
    for i in range(7): out.append(lit(col(bx((-2.7 + i * .9, 28.82 + g.uniform(-.05, .12), -.6 + g.uniform(-.2, .2)), (.10, .12, 20.6), 'paper'), (.76, .73, .66)), .8))
    for i in range(4): out.append(lit(col(bx((-1.9 + i * 1.3, 29.3, 4.4 - i * 3.6), (.10, 1.4, 3.0), 'any'), ((.86, .30, .22), (.95, .75, .25), (.30, .60, .40), (.28, .48, .80))[i]), .9))
    out += [lathe([(12.0, 1.96), (12.18, 1.90), (12.26, 1.72), (12.10, 1.22), (12.0, 1.10)], 'chrome', 24, 'z', (0, 6.56, 0)), lit(disc(1.10, .04, 'black', 20, 'z', (0, 6.56, 12.02)), .4)]
    return out + [rbox((s * 3.82, .22, 0), (.46, .44, 23.9), .05, 'steel') for s in (-1, 1)] + [lit(tube([(-1.4, 29.3, 8.6), (-1.4, 30.2, 8.4), (1.4, 30.2, 8.4), (1.4, 29.3, 8.6)], .16, 'chrome', 6), .9)]
def portfolio():      # leather folder 32 x .9 x 24 with a legal pad on the right (its page comes from the game at y = .95)
    out = [rbox((0, .36, 0), (32, .70, 24), .32, 'hide', 2), lit(rbox((-8.3, .74, 0), (14.6, .14, 22.6), .06, 'leather'), .8), lit(rbox((-8.3, .84, 4.6), (14.6, .12, 13.2), .05, 'hide'), .8), lit(rbox((6.4, .80, 1.28), (14.4, .24, 20.5), .03, 'paper'), .9), lit(col(rbox((6.4, .97, -8.4), (14.5, .10, 1.4), .04, 'any'), (.45, .14, .08)), .9)]
    S = [];
    for (x0, z0), (x1, z1) in (((-15.4, -11.4), (15.4, -11.4)), ((15.4, -11.4), (15.4, 11.4)), ((15.4, 11.4), (-15.4, 11.4)), ((-15.4, 11.4), (-15.4, -11.4))):
        n = int(math.hypot(x1 - x0, z1 - z0) / 1.5)
        for i in range(n): t = (i + .5) / n; al = abs(x1 - x0) > 1; S.append(lit(col(bx((x0 + (x1 - x0) * t, .725, z0 + (z1 - z0) * t), (.8 if al else .11, .03, .11 if al else .8), 'any', skip=('-y',)), (.80, .66, .42)), .9))
    return out + S + [lit(col(bx((-12 + i * .55, .935 + i * .06, .2 - i * .35), (7.8, .05, 5.0), 'any', skip=('-y',)), c), .9) for i, c in enumerate(((.93, .92, .88), (.80, .86, .92)))]
def sachet():      # paper sachet 4 x .5 x 2.4 with pinched ends
    U = [(-2.0, .03), (-1.6, .05), (-1.5, .10), (-.9, .27), (0, .32), (.9, .27), (1.5, .10), (1.6, .05), (2.0, .03)]; P = [[(x, .06 + h * s * (1 - .75 * abs(v) ** 3) + .0, v * 1.2) for x, h in U] for v in (-1, -.55, 0, .55, 1) for s in (1,)]; top = grid_part(P, 'dyedm', 40); top = top if top.N[:, :, 1].mean() > 0 else grid_part(P, 'dyedm', 40, True)
    return [lit(top.moved(t=(0, .05, 0)), .9), bx((0, .05, 0), (4.0, .09, 2.4), 'dyedm')] + [lit(col(bx((s * 1.74, .17, 0), (.07, .03, 2.36), 'any'), (.55, .50, .42)), .9) for s in (-1, 1)] + [lit(col(bx((0, .385, 0), (1.5, .02, .9), 'any'), (.62, .20, .12)), .9), lit(col(bx((0, .40, 0), (1.1, .02, .14), 'any'), WHITE), .9)]
def readers():      # reading glasses lying folded, lenses towards +Z; y = 0 is the table
    out = []
    for s in (-1, 1):
        a = np.linspace(0, TAU, 19)[:-1]; out.append(tube([(s * 3.55 + 2.75 * cos(t), 2.15 + 1.95 * np.sign(sin(t)) * abs(sin(t)) ** .85, 0) for t in a], .30, 'tort', 6, closed=True)); out.append(lit(tube([(s * 6.4, 3.0, 0), (s * 6.7, 2.95, -.6), (s * 5.6, 2.5 + .25 * s, -1.4 - .35 * (s > 0)), (-s * 3.6, 1.6 + .25 * s, -1.7 - .35 * (s > 0)), (-s * 5.6, .6, -1.8 - .35 * (s > 0))], [.30, .28, .24, .24, .32], 'tort', 6), .9))
        out.append(ball((s * 6.5, 3.0, -.15), .24, 'gilt', 8, 6))
    return out + [tube([(-.95, 2.9, 0), (0, 3.25, .05), (.95, 2.9, 0)], .28, 'tort', 6)]
def watch():      # steel wristwatch lying open on its band, 7 long; dial with hands at ten past ten
    out = [lathe([(.25, 1.7), (.3, 2.0), (.8, 2.1), (1.0, 1.95), (1.06, 1.72), (.98, 1.66)], 'chrome', 32, 'y'), lit(col(disc(1.68, .06, 'plastic', 32, 'y', (0, .92, 0)), (.035, .07, .16)), .8), lathe([(-.3, .26), (.3, .26), (.32, 0)], 'chrome', 10, 'x', (2.35, .62, 0))]
    for i in range(12): a = i / 12 * TAU; out.append(lit(bx((1.38 * sin(a), .985, -1.38 * cos(a)), (.09, .03, .30 if i % 3 else .42), 'gilt', rot('y', -a)), 1))
    for a, L, w in ((TAU * 10.2 / 12, .85, .13), (TAU / 6, 1.25, .09)): out.append(lit(bx((L / 2 * sin(a), 1.01, -L / 2 * cos(a)), (w, .03, L), 'gilt', rot('y', -a)), 1))
    for s in (-1, 1):
        for i in range(9): z = s * (2.35 + i * .62); y = .52 - .035 * i; w = 2.0 - .055 * i; out += [lit(rbox((0, max(.2, y), z), (w * .42, .30, .56), .10, 'chrome'), .8)] + [lit(bx((q * w * .36, max(.2, y), z), (w * .28, .26, .54), 'steel'), .8) for q in (-1, 1)]
    return out + [rbox((0, .24, 7.9), (1.5, .34, 1.3), .12, 'chrome')]


# ------------------------------------------------------------------ to eat
def mint(n=24):      # swirl mint: red bands that turn towards the middle; centre at y = 0
    prof = [(-.33, 1.0), (-.18, 1.22), (.18, 1.22), (.33, 1.0), (.36, .55), (.35, .0)]; tw = [0, 0, 0, .10, .42, 1.0]; P = [[(r * cos(i / n * TAU + t), y, r * sin(i / n * TAU + t)) for i in range(n + 1)] for (y, r), t in zip(prof, tw)]
    p = grid_part(P, 'mintm', 50); c = p.V[p.F].mean(1); p = p if (p.N.mean(1) * (c * (1, .4, 1))).sum(1).mean() > 0 else grid_part(P, 'mintm', 50, True); T = np.repeat(np.arange(len(P)), n + 1); k = np.tile(np.arange(n + 1), len(P)); F = p.F; col3 = np.zeros((len(F), 3))
    m = np.array([min(k[f] % (n + 1)) if max(k[f]) - min(k[f]) <= 1 else n for f in F]) if len(p.V) == len(k) else (np.round((np.arctan2(c[:, 2], c[:, 0]) - np.interp(np.hypot(c[:, 0], c[:, 2]), [0, .55, 1.0, 1.22], [1.0, .42, .10, 0])) / TAU * n - .5).astype(int))
    col3[:] = (.95, .94, .91); col3[m % 3 == 0] = (.80, .07, .09); p.C = np.repeat(col3[:, None], 3, 1); p.lit = .6; return [p]
def muffin():      # chocolate muffin in its paper case on a plate, dessert fork beside it
    out = [lathe([(0, 0), (0, 6.6), (.25, 7.0), (.40, 7.6), (.95, 10.0), (1.25, 10.45), (1.38, 10.40), (1.34, 10.1), (.86, 8.6), (.62, 7.0), (.58, 0)], 'porc', 52, 'y'), lathe([(1.22, 10.46), (1.38, 10.48), (1.42, 10.30), (1.36, 10.08)], 'gilt', 52, 'y')]
    n = 60; P = [[((r + (.13 if i % 2 else -.07)) * cos(i / n * TAU), y, (r + (.13 if i % 2 else -.07)) * sin(i / n * TAU)) for i in range(n + 1)] for y, r in ((.6, 3.35), (3.4, 4.05), (5.6, 4.55))]; c = grid_part(P, 'any', 12); q = c.V[c.F].mean(1); c = c if (c.N.mean(1) * q * (1, 0, 1)).sum(1).mean() > 0 else grid_part(P, 'any', 12, True); c.lit = .7; c = facet(c, lambda x, y, z: np.array((.80, .60, .36)) * (.90 + .14 * (int(round(math.atan2(z, x) / TAU * n * 2)) % 2)))
    f = Field((-6.4, 6.4), (3.6, 9.8), (-6.4, 6.4), .12); X, Y, Z = f.X, f.Y, f.Z; R = np.sqrt(X ** 2 + Z ** 2); a = np.arctan2(Z, X); d = E(f, (0, 5.6, 0), (5.45, 3.35, 5.45)) + .10 * np.sin(5 * a + 1); d = smax(d, 4.7 - Y - .10 * np.sin(6 * a), .8); n1 = wob(X * .62, Y * .62, Z * .62); n2 = wob(X * 1.5 + 5, Y * 1.5, Z * 1.5); cr = np.abs(wob(X * .38 + 9, Y * .3, Z * .38)); d = d - .26 * n1 - .11 * n2 + .55 * np.exp(-(cr / .10) ** 2) * np.clip((Y - 6.4) / 1.4, 0, 1)
    top = solid(f, d, 'crust', 1500, sym=False, hard=70, longest=1.4, relax=2); out += [c, top]; g = np.random.default_rng(21)
    for i in range(20): a, r = g.uniform(0, TAU), 4.7 * math.sqrt(g.uniform(.01, 1)); y = 5.6 + 3.35 * math.sqrt(max(0, 1 - (r / 5.45) ** 2)); N = align((r * cos(a) / 5.45 ** 2, (y - 5.6) / 3.35 ** 2, r * sin(a) / 5.45 ** 2)); s = g.uniform(.7, 1.2); out.append(lit(rbox((0, 0, 0), (.95 * s, .62 * s, .75 * s), .16, 'choco', 1, N @ rot('y', g.uniform(0, 3))).moved(t=(r * cos(a), y + .05, r * sin(a))), .8))
    # fork at the back of the plate
    H = [(-6.6, .34, .42), (-5.2, .30, .40), (-2.0, .24, .24), (1.8, .22, .20), (2.8, .20, .52), (3.6, .22, .66), (4.3, .28, .68)]; up = [[(x, y + (.07 if abs(k) < 1 else 0), k * w) for x, y, w in H] for k in (-1, -.35, .35, 1)]; fk = [sheet(up, 'chrome'), sheet([[(x, y - .10, k * w) for x, y, w in H] for k in (-1, 1)], 'chrome', up=(0, -1, 0))] + [tube([(4.25, .28, z), (5.4, .42, z), (6.4, .36, z)], [.13, .11, .05], 'chrome', 5) for z in (-.54, 0, .54)]
    return [top, *out[:3]] + [p for p in out[4:]] + [lit(p.moved(rot('y', .12), (-.5, 1.16, -8.1)), .9) for p in fk]
def crumb(): return [facet(ball((0, .25, 0), 1, 'crust', 6, 4, (.42, .30, .36)), lambda x, y, z: (.30, .15, .065))]


# ------------------------------------------------------------------ glass things
def lemons():      # slices of lemon and a sprig of mint inside the carafe; foot of the carafe at y = 0
    out = []
    for (x, y, z), ax, sp in (((-2.0, 4.6, 1.4), (.5, 1, .3), .3), ((1.8, 7.2, 1.6), (-.5, .8, .5), 1.4), ((-.4, 10.2, -1.2), (.2, .9, -.6), 2.2), ((1.6, 12.9, .8), (.6, .7, .4), .8), ((-1.9, 12.2, .6), (-.3, 1, .2), 2.9)): out += [p.moved(align(ax) @ rot('y', sp), (x, y, z)) for p in slice_()]
    g = np.random.default_rng(5)
    for i in range(9): a = i * 2.4; L = g.uniform(1.0, 1.7); p = grid_part([[(u * L, .25 * math.sin(u * 2.6), v * .42 * L * math.sin(PI * min(.98, u + .04))) for u in np.linspace(0, 1, 5)] for v in (-1, 0, 1)], 'leaf', 60); out.append(lit(col(p, (.16, .42, .16)).moved(rot('y', a) @ rot('z', .5), (.2 * cos(a), 11.4 + i * .35, .2 * sin(a))), .9))
    return out
def slice_(R=2.1):      # lemon slice, flat in the plan
    Y, P, S = (.93, .74, .10), (.97, .94, .76), (.96, .82, .28); out = [col(lathe([(-.16, R - .05), (-.10, R), (.10, R), (.16, R - .05)], 'leaf', 26, 'y'), Y)]
    for s in (1, -1):
        out.append(lit(col(lathe([(.16 * s, R - .05), (.162 * s, 0)][::1 if s > 0 else 1], 'leaf', 26, 'y'), P), .9))
        for i in range(9): a, b = i / 9 * TAU + .06, (i + 1) / 9 * TAU - .06; Q = [(.22 * cos((a + b) / 2), .175 * s, .22 * sin((a + b) / 2)), *[((R - .32) * cos(t), .175 * s, (R - .32) * sin(t)) for t in np.linspace(a, b, 4)]]; q = smooth_part(Q, [(0, j + 1, j) if s > 0 else (0, j, j + 1) for j in range(1, 4)], 'leaf', 20); n = q.N[:, 0, 1].mean() * s; q = q if n > 0 else smooth_part(Q, [(0, j, j + 1) if s > 0 else (0, j + 1, j) for j in range(1, 4)], 'leaf', 20); out.append(lit(col(q, S), .95))
    return out
def stopper():      # pouring lid of the carafe; foot at y = 0 on the rim (r 3.1)
    return [lathe([(-1.6, 0), (-1.6, 2.35), (-.1, 2.45), (0, 3.2), (.5, 3.35), (.9, 3.2), (1.2, 2.4), (1.5, 1.0), (1.6, 0)], 'chrome', 32, 'y'), ball((0, 2.2, 0), .8, 'chrome', 16, 10)]
def wedge(): return [p.moved(rot('x', PI / 2)) for p in slice_(1.9)]      # upright slice for the rim of a tumbler


# ------------------------------------------------------------------ things at the window
def jug():      # insulated coffee jug, 29 high, spout at +X, handle at -X
    out = [lathe([(0, 0), (0, 5.9), (.25, 6.3), (1.1, 6.55), (1.3, 6.45), (1.5, 6.6), (15.5, 6.62), (18.6, 6.35), (21.4, 5.55), (23.4, 4.65), (24.2, 4.45)], 'steel', 48, 'y'), lathe([(24.1, 4.5), (24.3, 4.72), (25.6, 4.72), (25.9, 4.5)], 'chrome', 40, 'y'), lathe([(25.8, 4.45), (27.4, 4.2), (28.6, 3.5), (29.0, 2.2), (29.0, 0)], 'gloss', 36, 'y')]
    f = Field((1.5, 8.8), (23.6, 28.4), (-2.4, 2.4), .14); d = smax(f.side([(2, 24.4, .3), (5.2, 24.6, .6), (8.2, 27.0, .5), (8.0, 27.7, .3), (2, 27.6, .4)], .3), np.abs(f.Z) - 1.9 + .17 * np.maximum(f.X - 3, 0), .7); out.append(solid(f, d, 'gloss', 260, hard=50, longest=4))
    out += [lit(tube([(-4.2, 26.6, 0), (-7.0, 27.3, 0), (-10.4, 25.8, 0), (-11.6, 20, 0), (-11.0, 12.5, 0), (-8.8, 9.2, 0), (-6.3, 8.8, 0)], [.95, 1.0, 1.05, 1.05, 1.0, .95, .9], 'gloss', 10, round_=2.6), .7), lit(rbox((-1.6, 29.35, 0), (3.6, .8, 2.4), .32, 'gloss', 2), .8), lit(col(disc(.45, .1, 'any', 12, 'y', (-1.0, 29.74, 0)), (.85, .25, .15)), .9)]
    return out
def _leaf(L, w, bend, th, tipc, basec, lift=.0, n=6):      # fat pointed leaf from the origin along +X, bending up by `bend`
    P, C = [], []
    for i in range(n):
        u = i / (n - 1); W = w * (math.sin(PI * min(1, .12 + u * .88) ** 1.25) ** .8) * (1 if u < .99 else .02) + .02; x, y = L * (u - .10 * bend * u * u), L * bend * u * u * .55 + lift * u; T = th * (1 - .75 * u); r = []
        for a in np.linspace(0, TAU, 7): r.append((x, y + T * sin(a) * (1 if sin(a) < 0 else .15) + .16 * W * abs(cos(a)) ** 2, W * cos(a)))
        P.append(r); C.append([np.array(basec) * (1 - u ** 3) + np.array(tipc) * u ** 3] * 7)
    p = grid_part(P, 'leaf', 62); c = p.V[p.F].mean(1); up = c[:, 1] > np.interp(c[:, 0], [q[0][0] for q in P], [q[0][1] for q in P]); s = (p.N.mean(1)[:, 1] * np.where(up, 1, -1)).mean(); p = p if s > 0 else grid_part(P, 'leaf', 62, True); t = np.array(C, float).reshape(-1, 3)
    if len(p.V) == len(t): p.C = np.clip(t[p.F], 0, 1)
    else: p.tint(lambda x, y, z: np.outer(1 - np.clip(x / L, 0, 1) ** 3, basec) + np.outer(np.clip(x / L, 0, 1) ** 3, tipc))
    p.lit = .8; return p
def rosette(R, rows, w, th, basec, tipc, seed=0):      # leaves in rings, outer ones flat, inner ones upright
    g = np.random.default_rng(seed); out = []; k = 0
    for j, m in enumerate(rows):
        q = j / max(1, len(rows) - 1)
        for i in range(m): k += 1; a = k * 2.39996 + g.uniform(-.08, .08); L = R * (1 - .66 * q) * g.uniform(.94, 1.06); out.append(_leaf(L, w * L / R * (1 + .25 * q), .15 + .35 * q, th * (1 - .4 * q), tipc, np.array(basec) * (1 - .10 * q + g.uniform(-.05, .05)), n=5).moved(rot('y', a) @ rot('z', .10 + 1.02 * q), (0, .25 + .55 * q * R * .28, 0)))
    return out
def succulents():      # concrete bowl r 14.2, 7.2 high, five plants, gravel
    out = [lathe([(0, 0), (0, 8.6), (.3, 9.0), (1.4, 11.6), (4.0, 13.5), (6.9, 14.2), (7.2, 14.05), (7.2, 13.3), (6.2, 13.0)], 'concrete', 52, 'y'), lathe([(5.9, 13.2), (6.25, 11.0), (6.35, 5.0), (6.4, 0)], 'soil', 30, 'y')]; g = np.random.default_rng(12); B = [(-5.2, -3.4, 4.6), (4.6, -4.4, 4.1), (2.4, 5.2, 4.6), (-6.2, 5.6, 3.4), (9.4, 2.0, 2.9)]
    A = rosette(4.9, (9, 8, 7, 5, 3), 1.35, .42, (.44, .62, .50), (.78, .45, .46), 1), rosette(4.3, (12, 11, 9, 6), .62, .34, (.36, .55, .30), (.52, .20, .16), 2), rosette(5.0, (8, 8, 6, 5, 3), 1.55, .50, (.56, .68, .66), (.80, .58, .66), 3), rosette(3.6, (8, 7, 5, 3), 1.05, .40, (.60, .54, .66), (.62, .34, .50), 4)
    for (x, z, r), ps in zip(B, A): out += [p.moved(rot('y', x) @ rot('x', .06), (x, 6.3, z)) for p in ps]
    # aloe with pale teeth at the right
    for i in range(11): a = i * 2.4; L = 4.6 - .16 * i; out.append(_leaf(L, .52, .5, .34, (.40, .50, .26), (.30, .50, .26), n=5).moved(rot('y', a) @ rot('z', .55 + .07 * i), (B[4][0], 6.4, B[4][1])))
    for i in range(74):
        a, r = g.uniform(0, TAU), 12.4 * math.sqrt(g.uniform(.02, 1)); x, z = r * cos(a), r * sin(a)
        if any(math.hypot(x - bx_, z - bz_) < br * .72 for bx_, bz_, br in B): continue
        k = g.uniform(.45, .95); out.append(lit(col(ball((0, 0, 0), k, 'stone', 7, 4, (1, .55, .8)), np.array(((.93, .91, .86), (.84, .82, .76), (.70, .67, .61), (.60, .55, .50))[i % 4])).moved(rot('y', a * 3), (x, 6.42, z)), .8))
    return out
def _petal(L, w, cup_, c0, c1, nu=5, nv=5):      # one petal along +X, facing +Y
    P, C = [], []
    for v in np.linspace(-1, 1, nv):
        r = []
        for u in np.linspace(0, 1, nu): W = w * math.sin(PI * (.10 + .86 * u) ** .85) ** .75; r.append((L * u, cup_ * (v * v * W * .5 - u * u * L * .16) + .10 * math.sin(v * 5 + u * 3), v * W)); C.append(np.array(c0) * (1 - u) + np.array(c1) * u)
        P.append(r)
    return sheet(P, 'petal', np.array(C))
def bloom(seed=0, s=1.):      # orchid flower facing +Y: three narrow sepals, two wide petals, lip
    W, K, PK = (.97, .95, .96), (.93, .80, .88), (.72, .10, .42); out = [_petal(3.1, 1.0, .5, K, W).moved(rot('y', a), (0, -.12, 0)) for a in (PI / 2, PI / 2 + 2.25, PI / 2 - 2.25)] + [_petal(3.4, 1.85, .55, K, W, 6, 6).moved(rot('y', a), (0, .06, 0)) for a in (.18, PI - .18)]
    out += [_petal(1.5, .75, -.9, PK, (.86, .30, .58), 4, 4).moved(rot('y', -PI / 2) @ rot('z', .35), (0, .15, .1)), _petal(1.0, .5, 1.4, PK, (.80, .20, .50), 3, 3).moved(rot('y', -PI / 2 + 1.1) @ rot('z', .9), (0, .12, 0)), _petal(1.0, .5, 1.4, PK, (.80, .20, .50), 3, 3).moved(rot('y', -PI / 2 - 1.1) @ rot('z', .9), (0, .12, 0))]
    return [p.moved(np.eye(3) * s) for p in out]
def _stems():      # curves of the two flower stems; foot of the pot at y = 0
    return [[(dx + sin(t * 1.6) * ln * 14 * t, 11 + t * h - (5.5 * max(0, t - .72) ** 1.3 * 2.2), t * 3 + 2.5 * max(0, t - .6)) for t in np.linspace(0, 1, 13)] for dx, h, ln in ((-1, 40, .55), (1.2, 33, -.45))]
def orchid():      # white pot with a moth orchid: pot, leaves, stems, sticks, buds
    pot = lathe([(0, 0), (0, 4.9), (.3, 5.2), (1.0, 5.3), (9.6, 6.5), (10.0, 6.75), (11.3, 6.85), (11.5, 6.7), (11.4, 6.3), (10.2, 6.1), (10.0, 5.9)], 'porc', 44, 'y'); moss = lathe([(10.1, 6.1), (10.7, 4.5), (11.0, 0)], 'any', 22, 'y'); moss = facet(moss, lambda x, y, z: np.array((.30, .36, .14)) * (.8 + .5 * abs(math.sin(x * 3.1 + z * 4.7)))); out = [pot, moss]
    for a, L, b in ((.2, 13, -.10), (2.9, 14, -.02), (1.55, 10, .35), (4.4, 11.5, .10), (5.4, 9, .5)):
        P = []
        for v in (-1, -.5, 0, .5, 1): P.append([(L * u * (1 - .10 * u), .9 + 3.2 * math.sin(u * 2.4 + b) * (.75 + b) + .55 * abs(v) * math.sin(PI * min(1, u + .1)), v * (2.3 * math.sin(PI * (.08 + .86 * u) ** .8) ** .6)) for u in np.linspace(0, 1, 8)])
        for up_, dy in (((0, 1, 0), 0), ((0, -1, 0), -.16)): q = sheet([[(x, y + dy, z) for x, y, z in r] for r in P], 'leaf', up=up_, angle=80); out.append(lit(col(q, (.15, .34, .11) if dy == 0 else (.24, .42, .18)).moved(rot('y', a), (0, 10.4, 0)), .8))
    for S, (sx, sh) in zip(_stems(), ((-1.6, 30), (1.9, 24))):
        out.append(lit(col(tube(S, [.36] * 6 + [.32, .30, .28, .26, .24, .22, .18], 'leaf', 6), (.34, .46, .18)), .8)); out += [col(tube([(sx, 10, .2), (sx * 1.5, 11 + sh, .9)], .16, 'any', 5), (.62, .46, .26))]
        for k in range(3): p = S[-1]; out.append(lit(col(ball((p[0] + (.5 + k * .55) * np.sign(sx) * -1, p[1] - .2 - k * .75, p[2] + .5), .72 - .16 * k, 'leaf', 9, 6, (1, 1.2, 1)), (.72, .78, .52)), .9))
    return out
def flowers():      # the open flowers on the stems, turned towards the room; drawn from both sides
    g = np.random.default_rng(15); out = []
    for k, S in enumerate(_stems()):
        S = np.array(S)
        for f in range(6):
            u = 6.4 + f * .98; i = int(u); p = S[i] * (1 - u + i) + S[min(12, i + 1)] * (u - i); s = 1.18 - .07 * f; side = 1 if (f + k) % 2 else -1; n = np.array((side * .42 + g.uniform(-.12, .12), .12, 1.0)); n /= np.linalg.norm(n); up_ = np.array((0, 1., 0)) - n * n[1]; up_ /= np.linalg.norm(up_); M = np.stack([np.cross(n, -up_), n, -up_], 1); M = M if np.linalg.det(M) > 0 else np.stack([-M[:, 0], M[:, 1], M[:, 2]], 1)
            out += [q.moved(M, p + n * .9 + np.array((side * 1.5, .1, 0))) for q in bloom(f, s)]
    return out
def chair():      # executive chair, floor at y = 0, looking towards +Z, top at 102
    f = Field((-28, 28), (36, 54), (-28, 28), .7); d = f.box((0, 45.5, 1), (25.5, 5.2, 24.5), 4.6) - .5 * np.exp(-((f.X / 20) ** 2 + ((f.Z - 1) / 20) ** 2) * 2) + 1.0 * np.exp(-((f.Y - 45.2) / .5) ** 2) * .5; seat = solid(f, d, 'leather', 420, hard=60, longest=26)
    g = Field((-27, 27), (44, 104), (-8, 8), .7); y = g.Y; q = smax(g.box((0, 74, 0), (24.5, 28, 4.4), 4.2), np.abs(g.X) - 25 + .0045 * np.maximum(y - 78, 0) ** 2, 2); q = q + .70 * np.exp(-(((y + 2) % 8.4 - 4.2) / .55) ** 2) * (np.abs(g.X) < 21) * (g.Z > 0) - .8 * np.exp(-((y - 62) / 9) ** 2) * (g.Z > 0); back = solid(g, q, 'leather', 1050, hard=60, longest=30).moved(rot('x', -.14), (0, 8.2, -16.5))
    out = [back, seat, rbox((0, 39.6, 1), (40, 1.6, 36), .5, 'black'), lit(rbox((0, 39.4, -20), (12, 1.4, 22), .5, 'chrome'), .8), *[lit(tube([(s * 4.5, 39.6, -14), (s * 4.5, 40.4, -27), (s * 4.5, 50, -33.5), (s * 5.5, 73, -31.6)], 1.25, 'chrome', 8, round_=7), .8) for s in (-1, 1)]]
    for s in (-1, 1): out += [lit(tube([(s * 22, 41, 12), (s * 26.8, 42, 12), (s * 27.4, 61.5, 13), (s * 27.4, 62, -14), (s * 26.5, 55, -19), (s * 23.8, 54, -20)], 1.25, 'chrome', 6, round_=3.5), .8), rbox((s * 27.4, 64, 0), (4.4, 2.8, 29), 1.2, 'leather', 2)]
    out += [lathe([(9, 0), (9, 3.4), (22, 3.4), (22.4, 2.4), (39, 2.4), (39, 0)], 'chrome', 16, 'y')]
    for i in range(5):
        a = i / 5 * TAU + .3; M = rot('y', -a); out += [lit(tube([(1, 10.5, 0), (14, 9.2, 0), (29, 6.6, 0)], [2.4, 1.9, 1.3], 'chrome', 8), .8).moved(M)]
        for z in (-1.6, 1.6): out.append(lathe([(-.9, 0), (-.9, 2.7), (.9, 2.7), (.9, 0)], 'rubber', 10, 'z', (30, 2.75, z)).moved(M))
    return out


PROPS = dict(cup=cup, espresso=espresso, fallen=fallen, saucer=saucer, pen=pen, clip=clip, clipbox=clipbox, clicker=clicker, stapler=stapler, staple=staple, speaker=speaker, laptop=laptop, plug=plug, grommet=grommet, outlet=outlet, report=report, rampbook=rampbook, case=case, binder=binder, portfolio=portfolio, sachet=sachet, readers=readers, watch=watch, mint=mint, muffin=muffin, crumb=crumb, lemons=lemons, stopper=stopper, wedge=wedge, jug=jug, succulents=succulents, orchid=orchid, flowers=flowers, chair=chair)
