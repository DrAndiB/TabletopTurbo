"""The Big Cheese: rind, party flags, olives, grapes, crackers, cheese knife, walnut, mousetrap and its bar, the cat's paw, camembert, baguette, fig, cheese cubes, pear, salami."""
from topsy import *
import xmas

SLAB = (-133, 133, -93, 58); UP = 10
MAT.update(tch=((1, 1, 1), .42, 0, .25, 0), tcr=((1, 1, 1), .85, 0, 0, 12), tbr=((1, 1, 1), .90, 0, 0, 10))
WAX = (.80, .47, .10)


def rind():      # wax rim round the slab and beside the ramp's opening; the world's origin, y = 0 on the upper floor
    x0, x1, z0, z1 = SLAB; m = 1.6; P = [(x0 + m, z0 + 9), (x0 + 9, z0 + m), (x1 - 9, z0 + m), (x1 - m, z0 + 9), (x1 - m, z1 - 9), (x1 - 9, z1 - m), (x0 + 9, z1 - m), (x0 + m, z1 - 9)]; g = np.random.default_rng(5); out = []
    def bar(pts, r, closed=False):
        Q = []
        for i, a in enumerate(pts if closed else pts[:-1]): b = pts[(i + 1) % len(pts)]; n = max(1, int(math.hypot(b[0] - a[0], b[1] - a[1]) / 6)); Q += [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n)]
        if not closed: Q.append(pts[-1])
        R = [r * g.uniform(.93, 1.07) for _ in Q]; p = tube([(x, .5 + g.uniform(-.06, .06), z) for x, z in Q], R, 'tg', 12, closed=closed); p.lit = .8; return p.tint(lambda x, y, z: mix((.70, .36, .06), (.90, .58, .15), .5 + .5 * wob(x * .22, y * .5, z * .22, 1.3)))
    out.append(bar(P, 1.5, True)); e, f, zc, zb = -83, -35.5, -75.5, 10.; return out + [bar([(e, zc - zb), (f, zc - zb), (f, zc + zb), (e, zc + zb)], .9)]


def flag():      # party stick, its paper flag in the colour given in the game, stick 15 high
    out = [col(lathe([(0, .20), (.6, .34), (14.4, .34)], 'twu', 9, 'y'), (.88, .72, .46))]; w = lambda x: .35 * sin(x * 1.1); P = lambda s: [[(x, 14.0 - 4.2 * j + (.0 if x < 5.6 else 0), w(x) + s * .03) for j in (0, .5, 1)] for x in np.linspace(.2, 6.6, 9)]
    for s in (1, -1):
        p = sheet(P(s), 'im', up=(0, 0, s)); p.lit = .85; out.append(p); q = sheet([[(x, 14.0 - 4.2 * j, w(x) + s * .06) for j in (.40, .60)] for x in np.linspace(.4, 6.6, 9)], 'tm', up=(0, 0, s)); out.append(lit(col(q, (.98, .97, .92)), .85))
    return out + [ball((0, 14.7, 0), .85, 'ig', 14, 9), lathe([(9.6, .36), (9.7, .46), (14.1, .46), (14.2, .36)], 'im', 10, 'y')]


def olive():      # green olive, 7.5 long, pimento at +x
    p = lathe([(-3.75, 0), (-3.6, .9), (-2.9, 1.95), (-1.6, 2.75), (0, 3.0), (1.6, 2.8), (2.8, 2.1), (3.35, 1.45), (3.45, 1.05), (3.2, .85)], 'tg', 26, 'x', (0, 2.6, 0), angle=60).tint(lambda x, y, z: lay(mix((.40, .50, .10), (.56, .63, .20), .5 + .5 * wob(x * .8, y * .8, z * .8, .9)), (.30, .36, .08), .5 * step(-2.4, -3.6, x)))
    return [p, col(ball((3.15, 2.6, 0), .92, 'tg', 14, 8, (.7, 1, 1)), (.88, .16, .06)), col(ball((3.62, 2.75, .2), .35, 'tg', 8, 5, (.6, 1, 1)), (.94, .26, .10))]


def bunch(n=15, r=2.1):      # grapes with stalk and leaf, about 13 across
    g = np.random.default_rng(12); B = [(-3.7, 0, -2.9), (0, 0, -3.5), (3.7, 0, -2.9), (-4.4, 0, .9), (-.2, 0, .5), (3.9, 0, .9), (-2.2, 0, 4.2), (2.0, 0, 4.3), (-1.9, 2.9, -1.5), (1.9, 2.9, -1.5), (-2.1, 2.9, 1.9), (1.8, 2.9, 2.1), (0, 4.9, .2)]; out = []
    for x, y, z in B: k = g.uniform(.8, 1.2); c = np.array((.30, .11, .34)) * k + np.array((.06, 0, 0)) * g.uniform(); out.append(ball((x + g.uniform(-.2, .2), y + r, z + g.uniform(-.2, .2)), r * g.uniform(.95, 1.07), 'tg', 14, 9, (1, 1.05, 1)).tint(lambda X, Y, Z, c=c: lay(np.tile(c, (len(X), 1)), (.56, .46, .62), .30 * step(-.2, .8, wob(X, Y, Z, 1.2)))))
    st = [rod([(0, 5.6, -.6), (.3, 7.6, -3.0), (1.6, 7.9, -6.0)], [.34, .34, .46], 'tm', (.44, .40, .16), 7, round_=.8)]
    P, T = [], []
    for k, (q, h) in enumerate(((0, 0), (.5, .35), (1, -.05))): P.append([(q * 4.2 * (.74 + .26 * cos(5 * a) + .05 * cos(15 * a)) * sin(a), h + .10 * cos(5 * a) * q, -q * 4.2 * (.74 + .26 * cos(5 * a) + .05 * cos(15 * a)) * cos(a)) for a in np.linspace(0, TAU, 31)]); T.append([np.array((.30, .50, .14)) * (1.15, .95, 1.05)[k]] * 31)
    lf = sheet(P, 'leafy', T).moved(rot('z', -.3) @ rot('y', -.6), (-2.6, 7.0, -4.6)); lf.lit = .8; bk = Part(lf.V - [0, .05, 0], lf.F[:, ::-1], -lf.N[:, ::-1], lf.mat); bk.C = lf.C[:, ::-1]; bk.lit = .8; return out + st + [lf, bk]


def grape(): return [ball((0, 1.7, 0), 1.7, 'tg', 16, 10, (1, 1.02, 1)).tint(lambda x, y, z: lay(np.tile((.33, .12, .36), (len(x), 1)), (.58, .48, .64), .32 * step(-.2, .8, wob(x, y, z, 1.4)))), col(ball((0, 3.42, 0), .22, 'tm', 7, 4, (1, .5, 1)), (.40, .32, .14))]


def cracker():      # crisp cracker, 13 square, 1.2 thick, scalloped edge and pricked holes
    f = Field((-7.0, 7.0), (-.1, 1.5), (-7.0, 7.0), .13); e = np.maximum(np.abs(f.X) - 6.35 - .16 * np.cos(f.Z * TAU / 1.6), np.abs(f.Z) - 6.35 - .16 * np.cos(f.X * TAU / 1.6)); th = .52 + .10 * np.sin(f.X * 1.1 + 1) * np.sin(f.Z * 1.2) + .05 * wob(f.X, f.Y, f.Z, 1.5); d = smax(e, np.abs(f.Y - .6) - th, .35)
    for i in range(5):
        for j in range(5):
            if (i + j) % 2 == 0: d = smax(d, .27 - np.hypot(f.X - (i - 2) * 2.5, f.Z - (j - 2) * 2.5), .12)
    def tc(x, y, z): e = np.maximum(np.abs(x), np.abs(z)); c = mix((.86, .60, .28), (.95, .76, .44), .5 + .5 * wob(x * .8, y, z * .8, 1.)); c = lay(c, (.62, .34, .12), .75 * step(5.2, 6.5, e)); h = np.min([np.hypot(x - (i - 2) * 2.5, z - (j - 2) * 2.5) for i in range(5) for j in range(5) if (i + j) % 2 == 0], 0); return lay(c, (.50, .27, .10), .8 * step(.75, .25, h))
    g = np.random.default_rng(4); return [solid(f, d, 'tcr', 2600, sym=False, longest=1.4).tint(tc)] + [col(rbox((g.uniform(-5.4, 5.4), 1.2, g.uniform(-5.4, 5.4)), (.26, .20, .24), .06, 'tg', 1, rot('y', g.uniform(0, 3))), (.98, .97, .95)) for _ in range(16)]


def knife():      # cheese knife along x, forked tip at +33, handle at -x, 66 long
    f = Field((-13.4, 33.8), (-.1, 1.1), (-4.4, 4.4), .16); P = fillet([(-13, -2.2, .4), (20, -2.8, 6), (28, -2.6, 4), (33.4, -3.9, .3), (31.2, -1.0, 1.4), (33.0, .9, .3), (27, 2.9, 5), (10, 3.0, 9), (-13, 2.4, .4)], .3); d = smax(f.plan(P), np.abs(f.Y - .5) - (.10 + .24 * np.clip((3.0 - f.Z) / 5, 0, 1)), .1)
    for x, w in ((-4, 3.0), (4.5, 3.2), (13, 3.0)): d = smax(d, -smax(np.abs(f.X - x) - w, np.abs(f.Z - .1) - 1.15, 1.0), .15)
    h = Field((-33.6, -11.6), (-.1, 2.9), (-3.2, 3.2), .18); w = 1.75 + .35 * np.cos((h.X + 31) / 21 * TAU); q = ((np.abs(h.Z / w) ** 2.6 + np.abs((h.Y - 1.35) / 1.3) ** 2.6) ** (1 / 2.6) - 1) * 1.4; q = smax(q, np.abs(h.X + 22.8) - 10.2, .9)
    return [col(solid(f, d, 'tk', 1600, sym=False, longest=4), (.92, .93, .95)), solid(h, q, 'tw', 900, sym=False, longest=4).tint(lambda x, y, z: mix((.26, .13, .07), (.40, .22, .12), .5 + .5 * wob(x * .3, y * 2, z * 2, .9))), col(rbox((-12.4, 1.2, 0), (1.6, 2.3, 4.6), .4, 'tk', 2), (.96, .78, .36))] + [turned([(2.45, .55), (2.68, .5), (2.72, 0)], 'tk', (.96, .78, .36), 12, c0=(x, 0, 0)) for x in (-17, -22.8, -28.6)]


def walnut():
    l = xmas.walnut(); l = l if isinstance(l, list) else [l]
    for p in l: p.C = p.C * (.62, .50, .40)      # darker than the board it lies on
    return at(l, 0, 0, 0, 0, 2.05)


def trap():      # the mousetrap's board, 12 x 8, bait at +x; the snapping bar is a model of its own, hinged at x = 0, y = 0.8
    out = [col(rbox((0, .12, 0), (12, .56, 8), .12, 'tw', 2), (.88, .66, .38)), lying(flatword('SNAP', 2.3, .05, 'tm', (.74, .12, .09), 5.6)).moved(rot('y', -PI / 2), (-3.9, .38, 0))]
    for s in (-1, 1): a = np.linspace(0, TAU * 6, 61); out += [rod(np.c_[.46 * np.cos(a), .82 + .46 * np.sin(a), s * (.9 + 2.0 * a / a[-1])], .13, 'tk', (.80, .82, .84), 5), rod([(0, .8, s * 3.6), (0, .4, s * 3.6)], .22, 'tk', STEEL, 6), rod([(.42, .82, s * 1.0), (2.0, .55, s * 1.0)], .12, 'tk', (.80, .82, .84), 5)]
    out += [rod([(0, .8, -3.75), (0, .8, 3.75)], .2, 'tk', STEEL, 8), rod([(-5.4, .55, 0), (-3.6, .75, .1), (-1.0, .72, .1), (1.6, .75, .0)], .11, 'tk', STEEL, 5), col(slab(fillet([(1.3, -1.5, .3), (4.0, -1.2, .5), (4.0, 1.2, .5), (1.3, 1.5, .3)], .3), .55, .78, 'tk', .06), (.95, .74, .30))]
    f = Field((1.5, 3.9), (.6, 2.5), (-1.2, 1.2), .07); d = f.look(fillet([(1.75, -.95), (3.75, -.7), (3.6, .85), (1.85, .8)], .1), f.X, f.Z); d = smax(d, np.abs(f.Y - 1.4) - .66, .12)
    for x, y, z, r in ((2.2, 2.05, .3, .30), (3.1, 2.1, -.3, .24), (3.75, 1.3, .1, .32), (2.6, 1.3, .9, .26), (1.75, 1.5, -.2, .28)): d = smax(d, -f.ball((x, y, z), r), .06)
    return out + [col(solid(f, d, 'tch', 520, sym=False, longest=.8), (.99, .76, .16))]


def trapbar(): return [rod([(0, 0, -3.4), (4.86, 0, -3.4), (4.86, 0, 3.4), (0, 0, 3.4)], .24, 'tk', (.90, .92, .94), 8, round_=.55)]


def paw():      # a ginger cat's fore leg reaching in along +z, toes at +z, arm back to z = -28
    f = Field((-3.7, 3.7), (-3.3, 3.2), (-28.4, 4.4), .19); d = chain(f, [(0, 0, -30, 3.1), (0, .2, -14, 2.55), (0, 0, -4, 2.25), (0, -.15, 0, 2.55)], 1.0); d = smin(d, f.ball((0, -.35, .6), 1, (2.85, 2.1, 2.4)), .6)
    for k in (-1.5, -.5, .5, 1.5): d = smin(d, f.ball((k * 1.28, -.45, 2.5 - abs(k) * .45), 1, (.86, 1.15, 1.35)), .28)
    d = smax(d, -28 - f.Z, .1); d = d + .05 * wob(f.X * 2, f.Y * 2, f.Z, 1.8)
    def tc(x, y, z): st = np.sin(z * 1.42 + .5 * np.cos(np.arctan2(y, x) * 2) + .4 * wob(x, y, z, .6)); c = mix((.80, .42, .13), (.93, .60, .26), .5 + .5 * wob(x, y, z, .9)); c = lay(c, (.60, .27, .07), .85 * step(.35, .7, st) * (z < -3)); return lay(c, (.98, .95, .89), step(-3.2, -1.6, z + .3 * wob(x * 2, y * 2, z, 1.)))
    out = [solid(f, d, 'tf', 3200, sym=False, longest=1.9).tint(tc)]
    for k in (-1.5, -.5, .5, 1.5): out.append(rod([(k * 1.28, -.55, 3.4 - abs(k) * .45), (k * 1.34, -.72, 4.15 - abs(k) * .45), (k * 1.36, -1.15, 4.6 - abs(k) * .45)], [.20, .13, .03], 'tg', (.97, .95, .90), 6))
    return out + [col(ball((0, -2.25, .3), 1.1, 'tp', 12, 6, (1.1, .4, .9)), (.94, .55, .55))]


def camembert():      # a whole one with a slice taken out, radius 17, 6 high, on its paper
    f = Field((-17.8, 17.8), (-.1, 6.5), (-17.8, 17.8), .42); r = np.hypot(f.X, f.Z); a = np.arctan2(f.Z, f.X); d = smax(r - 17 - .15 * wob(f.X * .3, f.Y, f.Z * .3, 1.), np.abs(f.Y - 3.1) - 3.0 - .10 * wob(f.X * .4, 0 * f.Y, f.Z * .4, 1.), 1.4); w = .42; cut = np.maximum(np.abs(np.arctan2(np.sin(a - .9), np.cos(a - .9))) - w, -9) * np.maximum(r, 2); d = smax(d, -cut, .25)
    p = solid(f, d, 'tcr', 2600, sym=False, longest=4); inside = lambda x, y, z: np.minimum(np.minimum(.12 - np.abs(np.abs(np.arctan2(np.sin(np.arctan2(z, x) - .9), np.cos(np.arctan2(z, x) - .9))) - w) * np.hypot(x, z), 16.2 - np.hypot(x, z)), np.minimum(y - .55, 5.55 - y))
    def tc(x, y, z): c = mix((.93, .90, .82), (.99, .98, .95), .5 + .5 * wob(x * .5, y, z * .5, 1.)); c = lay(c, (.84, .70, .44), .4 * step(.4, .9, wob(x * .7, y, z * .7 + 9, .9))); return lay(c, (.98, .87, .52), step(-.15, .10, inside(x, y, z)))
    return [turned([(-.05, 19.5), (.05, 19.5), (.08, 0)], 'tm', (.96, .95, .90), 40), p.tint(tc)]


def baguette():      # 62 long along x, cut end at +x, slices beside it
    f = Field((-32, 25.4), (-.1, 8.6), (-5.6, 5.6), .33); u = f.X / 31; w = 4.9 * np.sqrt(np.clip(1 - np.clip(-u, 0, 1) ** 3.2, 0, 1)); n = np.zeros(f.shape)
    d = (np.sqrt((f.Z / np.maximum(w, .1)) ** 2 + ((f.Y - 3.4) / np.maximum(w * .88, .1)) ** 2) - 1) * np.maximum(w, .3) * .85; d = smax(d, -f.Y, .8)
    sl = [-23, -13.5, -4, 5.5, 15]
    for x0 in sl: q = (f.X - x0) * .5 + f.Z * .86; v = (f.X - x0) * .86 - f.Z * .5; d = d - .75 * np.exp(-(v / .9) ** 2) * np.exp(-(q / 3.4) ** 4) * (f.Y > 4) * -1. if False else d + .62 * np.exp(-(v / 1.0) ** 2) * np.exp(-(q / 3.6) ** 4) * np.clip(f.Y - 4, 0, 1)
    d = np.maximum(d, f.X - 25 - .12 * wob(0 * f.X, f.Y, f.Z, 2.))
    def tc(x, y, z):
        c = mix((.72, .42, .15), (.87, .60, .28), .5 + .5 * wob(x * .3, y * .6, z * .6, 1.)); k = np.max([np.exp(-(((x - s) * .86 - z * .5) / 1.2) ** 2) * np.exp(-(((x - s) * .5 + z * .86) / 3.8) ** 4) for s in sl], 0) * (y > 3.6); c = lay(c, (.95, .84, .62), .9 * k); return lay(c, (.98, .93, .80), step(24.4, 24.8, x) * (np.hypot(z / 4.5, (y - 3.4) / 3.9) < 1))
    out = [solid(f, d, 'tcr', 2400, sym=False, longest=5).tint(tc)]
    for x, z, a, t in ((31.5, .5, .3, .0), (35.5, 3.4, -.4, .16)): out += [q.moved(rot('y', a) @ rot('z', t), (x, .9 + t * 4, z)) for q in (turned([(-.8, 4.4), (-.7, 4.7), (.7, 4.7), (.8, 4.4)], 'tcr', (.76, .47, .18), 26), col(turned([(.62, 4.45), (.84, 4.3), (.84, 0)], 'tbr', (1, 1, 1), 26), (.97, .91, .76)))]
    return out


def cube():      # a cube of cheese on a stick, 4.6 wide
    f = Field((-2.6, 2.6), (-.1, 4.8), (-2.6, 2.6), .1); d = f.box((0, 2.3, 0), (2.3, 2.3, 2.3), .22); g = np.random.default_rng(8)
    for i in range(11): k = i % 3; u, v = g.uniform(-1.7, 1.7, 2); s = g.choice((-1, 1)); c = ((s * 2.3, 2.3 + u, v), (u, 4.55, v), (u, 2.3 + v, s * 2.3))[k]; d = smax(d, -f.ball(c, g.uniform(.35, .75)), .08)
    return [solid(f, d, 'tch', 1000, sym=False, longest=1.6).tint(lambda x, y, z: mix((.96, .70, .18), (.99, .80, .32), .5 + .5 * wob(x, y, z, .8))), col(lathe([(2, .16), (8.6, .16), (9.0, .02)], 'twu', 7, 'y'), (.88, .72, .46)), col(ball((0, 9.0, 0), .5, 'tg', 10, 6), (.84, .16, .10))]


def salami():      # three slices, radius 5
    out = []; g = np.random.default_rng(3)
    for i, (x, z, t) in enumerate(((-5.2, 0, .05), (0, .8, .12), (5.0, -.3, .14))):
        M = rot('z', t); q = [turned([(0, 4.9), (.12, 5.05), (.42, 5.05), (.5, 4.9)], 'tm', (.86, .78, .66), 34), turned([(.46, 4.92), (.52, 4.85), (.54, 0)], 'tp', (.66, .17, .14), 34)]
        for k in range(34): r = 4.5 * math.sqrt(g.uniform()); a = g.uniform(0, TAU); s = g.uniform(.12, .42); q.append(col(ball((r * cos(a), .53, r * sin(a)), s, 'tp', 6, 3, (1.3, .16, 1), 0, PI / 2), (.94, .82, .76)))
        out += at([lit(p, .9) for p in q], x, .1 + .55 * i, z, M=M)
    return out


def pear():      # lying pear, 13 long
    f = Field((-6.2, 9.4), (-.1, 9.4), (-4.9, 4.9), .19); d = smin(f.ball((-1.2, 4.5, 0), 4.5), f.ball((4.6, 3.7, 0), 1, (3.6, 2.5, 2.5)), 2.6); d = smax(d, -f.Y, .2)
    p = solid(f, d, 'tp', 1300, sym=False, longest=2.2).tint(lambda x, y, z: lay(mix((.72, .74, .20), (.86, .80, .28), .5 + .5 * wob(x * .5, y * .5, z * .5, 1.)), (.80, .34, .14), .75 * step(1.0, 4.2, z + .8 * wob(x * .6, y * .6, z * .6, .9))))
    return [p, rod([(7.8, 3.8, 0), (9.4, 4.4, .2), (11.0, 5.6, .8)], [.34, .26, .36], 'tm', (.34, .22, .10), 7)]


PROPS = dict(rind=rind, flag=flag, olive=olive, grapes=bunch, grape=grape, cracker=cracker, knife=knife, walnut=walnut, trap=trap, trapbar=trapbar, paw=paw, camembert=camembert, baguette=baguette, cube=cube, salami=salami, pear=pear)
