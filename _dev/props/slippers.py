"""Slipper Sprint: filled slippers, winter boots, Kleeschen's sack, toys, plate, paper bag, picture-book jump, tin tram on its rail, front door, radiator, Advent wreath on a stool. In table units (about 1 cm)."""
from xmas import *
import xmas, gingerbread, toybox
from toybox import extr, fuzz
MAT.update(felt=((.74, .10, .14), .93, 0, 0, 33), fluff=((.95, .94, .90), .95, 0, 0, 33), sole=((.80, .70, .54), .85, 0, 0, 0), insole=((.30, .20, .15), .95, 0, 0, 33), rub=((.13, .13, .14), .75, 0, .05, 0), quilt=((1, 1, 1), .55, 0, .15, 1), lace=((.93, .90, .84), .8, 0, 0, 0), jute=((.70, .55, .33), .95, 0, 0, 43),
           enamel=((.95, .93, .88), .22, 0, .9, 0), oak=((.50, .29, .15), .42, 0, .5, 28), oakd=((.42, .23, .115), .45, 0, .5, 28), brassx=((.86, .66, .30), .28, 1, .2, 0), whitep=((.94, .92, .88), .35, 0, .5, 0), porcel=((.96, .95, .92), .10, 0, 1, 0), beech=((.88, .72, .50), .55, 0, .15, 35), tin=((.78, .10, .12), .22, .25, 1, 0), tinc=((.95, .90, .78), .22, .15, 1, 0),
           pane=((.10, .16, .22), .08, .1, 1, 0), dark=((.10, .10, .11), .5, .3, .2, 0), clothb=((.13, .22, .46), .55, 0, .2, 0), page=((.95, .92, .84), .9, 0, 0, 0), paperx=((.96, .94, .90), .8, 0, 0, 0), hard=((1, 1, 1), .10, 0, 1, 1), foilany=((1, 1, 1), .25, .7, .6, 1), stooly=((.56, .35, .20), .5, 0, .4, 36))


def slipper(kind):      # child's slipper, 22 long, toe towards +Z, on y = 0; 0: red with pompom, 1: blue bear
    f = Field((-5.2, 5.2), (-.05, 7.2), (-11.6, 11.8), .13); c = MAT['felt'][0] if kind == 0 else (.16, .36, .68)
    foot = f.plan(mf([(0, 11.2, 2), (3.3, 10.2, 2.5), (4.6, 5.0, 3), (4.0, -2, 3), (3.9, -8.5, 3), (2.4, -11.0, 2), (0, -11.2)]), .5, x=f.Z, z=f.X) if False else f.look(fillet([(-11.1, 0), (-10.4, 2.8, 1.5), (-7.5, 4.15, 3), (-1, 3.9, 4), (5, 4.55, 4), (9.6, 3.4, 3), (11.1, 0, 2), (9.6, -3.4, 3), (5, -4.55, 4), (-1, -3.9, 4), (-7.5, -4.15, 3), (-10.4, -2.8, 1.5)], .5), f.Z, f.X)
    H = np.interp(f.Z, [-11, -9, -2, 1.5, 5, 9, 11.4], [4.4, 4.5, 4.1, 5.2, 4.9, 3.6, 1.4]); up = np.where(f.Z < -1, smax(foot, f.Y - H, 1.5), smax(foot, f.Y - H, 2.6)); inner = smax(foot + .75, .95 - f.Y, .8); mouth = np.sqrt((f.X / 3.35) ** 2 + ((f.Z + 5.0) / 5.0) ** 2) - 1; d = smax(up, -smax(inner, np.maximum(mouth * 3.0, -9), .5), .35); d = smax(d, .55 - f.Y, .1)
    A = solid(f, d, 'felt', 1500, sym=False, longest=2.2, hard=60).tint(lambda x, y, z: np.array(c)[None] * (.80 + .26 * step(.5, 4, y))[:, None]); A = area(A, [lambda x, y, z: 1 - (x / 3.1) ** 2 - ((z + 5.0) / 4.7) ** 2, lambda x, y, z: 4.0 - y, lambda x, y, z: y - .8], (.55, .42, .30)); out = [A]
    s = np.array([(-11.1, 0), (-10.4, 2.9), (-7.5, 4.3), (-1, 4.05), (5, 4.7), (9.6, 3.55), (11.3, 0), (9.6, -3.55), (5, -4.7), (-1, -4.05), (-7.5, -4.3), (-10.4, -2.9)]); q = fillet([(a, b, 2.5) for a, b in s], .5)
    g = Field((-5.4, 5.4), (-.05, 1.0), (-11.8, 12.0), .13); out.append(solid(g, smax(g.look(q, g.Z, g.X), np.abs(g.Y - .42) - .40, .22), 'sole', 320, sym=False, longest=4))
    stitch = np.r_[q, q[:1]]; out += [lit(tube([(b * .985, .95 + .05 * (k % 2), a * .985) for k, (a, b) in enumerate(stitch)], .09, 'lace', 4, caps=False), .6)]
    cuff = [(3.55 * sin(t), 4.25 + .10 * cos(t) + .10 * sin(3 * t), -5.0 - 5.0 * cos(t)) for t in np.linspace(0, TAU, 29)[:-1]]; cf = col(tube(cuff, 1.0, 'fluff', 8, True), (.95, .94, .90) if kind == 0 else (.96, .82, .36)); out += [lit(cf, .4), lit(fuzz(cf, 420, .62, .16), .5)]
    if kind == 0: pm = ball((0, 5.6, 6.6), 1.55, 'fluff', 14, 9); out += [lit(pm, .5), lit(fuzz(pm, 260, .75, .14, .5), .6)] + [tube([(s_ * .3, 4.9, 6.2), (s_ * 1.6, 4.7, 5.2), (s_ * 2.6, 4.4, 5.6), (s_ * 1.3, 4.9, 6.6)], .13, 'lace', 5) for s_ in (-1, 1)]
    else:
        Y = lambda x, z: top(f, d, x, z); out += [lit(ball((s_ * 2.2, 5.15, 4.2), 1.15, 'felt', 12, 8, (1, 1, .55)).tint(lambda x, y, z: np.tile(np.array(c) * .95, (len(x), 1))), .5) for s_ in (-1, 1)] + [lit(ball((s_ * 2.2, 5.25, 4.6), .70, 'fluff', 10, 6, (1, 1, .5)).tint(lambda x, y, z: np.tile((.96, .82, .36), (len(x), 1))), .6) for s_ in (-1, 1)]
        out += [ball((s_ * 1.25, Y(1.25, 7.4) + .10, 7.4), .36, 'inkeye', 9, 6) for s_ in (-1, 1)] + [lit(ball((0, Y(0, 9.0) - .1, 9.1), 1.25, 'fluff', 12, 7, (1.15, .8, 1)).tint(lambda x, y, z: np.tile((.93, .84, .66), (len(x), 1))), .5), ball((0, Y(0, 9.4) + .85, 9.8), .40, 'inkeye', 9, 6, (1.3, .9, .9)), tube([(-.55, Y(.5, 9.9) + .28, 10.15), (0, Y(0, 10.0) + .22, 10.42), (.55, Y(.5, 9.9) + .28, 10.15)], .07, 'dark', 4)]
    return out


def boot():      # child's winter boot, toe towards +Z, upper in the instance's colour, snow on it; 17.5 high
    f = Field((-4.9, 4.9), (-.1, 28.2), (-7.6, 16.6), .24); leg = f.look(fillet([(-7.0, 0), (-6.2, 3.6, 2), (-1.6, 4.35, 3), (2.6, 3.6, 2), (3.6, 0, 1.5), (2.6, -3.6, 2), (-1.6, -4.35, 3), (-6.2, -3.6, 2)], .5), f.Z, f.X)
    puff = .38 * np.abs(np.sin(PI * (f.Y - 7.5) / 4.6)); shaft = smax(leg - puff * (f.Y > 7.5), np.maximum(2.4 - f.Y, f.Y - 26.3), .8); toe = smin(f.ball((0, 5.0, 9.2), 5.0, (.92, .86, 1.25)), cap(f, (0, 5.0, -2.2), (0, 6.2, 6.0), 4.2, 4.0), 1.2); d = smin(shaft, toe, 1.6); d = smax(d, 2.2 - f.Y, .3); d = smax(d, -smax(leg + .9, 14 - f.Y, .8), .4)
    out = [solid(f, d, 'quilt', 1700, sym=False, longest=3.2, hard=60).tint(lambda x, y, z: grey(np.where((y > 7.5) & (y < 26), .70 + .34 * np.abs(np.sin(PI * (y - 7.5) / 4.6)) ** .6, .92)))]
    g = Field((-5.2, 5.2), (-.1, 6.4), (-8.2, 17.2), .22); o = fillet([(-7.4, 0), (-6.8, 3.9, 2), (-1, 4.7, 4), (6, 4.6, 4), (13, 4.4, 4), (16.0, 0, 3), (13, -4.4, 4), (6, -4.6, 4), (-1, -4.7, 4), (-6.8, -3.9, 2)], .5); pl = g.look(o, g.Z, g.X); h = np.interp(g.Z, [-8, -4, 2, 9, 15], [4.2, 3.4, 3.0, 3.6, 5.0]); s = smax(pl, np.maximum(-g.Y, g.Y - h), .5); s = np.maximum(s, -np.maximum(np.abs((g.Z + 40) % 2.2 - 1.1) - .42, g.Y - .7)); out.append(solid(g, s, 'rub', 900, sym=False, longest=4))
    cf = tube([(3.75 * sin(t), 26.0, -1.7 - 5.0 * cos(t)) for t in np.linspace(0, TAU, 25)[:-1]], 1.55, 'fluff', 9, True); out += [lit(cf, .45), lit(fuzz(cf, 420, 1.0, .15), .5)]
    for k in range(5): z = 5.6 - k * 1.25; y = 9.1 + k * 2.4; out += [lit(tube([(-2.7, y - .5, z - 1.4 - .0 * k), (0, y + .5, z - .2 + .15 * k), (2.7, y - .5, z - 1.4)], .24, 'lace', 5), .6)] if k < 4 else [lit(p, .6) for p in bow(.5, .5, 1.6) for p in [p.moved(rot('x', 1.1), (0, y + .2, z + .6), mat='lace')] for p in [col(p, MAT['lace'][0])]]
    out += [lit(ball((x, y, z), 1, 'snow', 9, 4, (a, b, c), -.2).moved(), .6) for x, y, z, a, b, c in ((.3, 9.0, 10.6, 2.8, .75, 2.5), (-2.4, 7.9, 6.6, 1.5, .6, 1.8), (2.9, 4.3, 14.2, 1.3, .6, 1.0), (-3.4, 3.5, 12.9, 1.2, .6, 1.4), (4.4, 3.2, 2.5, .8, .5, 2.2), (-4.3, 3.6, -1.5, .7, .5, 1.6))]
    return [p.moved(np.eye(3) * .62) for p in out]


def tray():      # rubber boot tray 44 x 22 with a rim and ribs
    return [lit(rbox((0, .25, 0), (44, .5, 22), .2, 'rub'), .7)] + [rbox((0, .8, s * 10.6), (44, 1.4, .8), .3, 'rub') for s in (-1, 1)] + [rbox((s * 21.6, .8, 0), (.8, 1.4, 22), .3, 'rub') for s in (-1, 1)] + [lit(bx((x, .62, 0), (.5, .26, 18.6), 'rub', skip=('-y',)), .6) for x in np.linspace(-19, 19, 15)] + [ball((x, .5, z), 1, 'snow', 8, 3, (a, .5, b), 0) for x, z, a, b in ((-9, 7, 1.8, 1.2), (2, 8.4, 1.3, .8), (13, 7.6, 1.6, 1.0), (-19, -6, 1.1, 1.5), (3, -8, 1.4, .9))]


def sack():      # Kleeschen's jute sack, 17 in radius, tied with a red cord; leans a little
    f = Field((-19.5, 19.5), (-.1, 29.6), (-17.5, 17.5), .36); y = f.Y; a = np.arctan2(f.Z, f.X); r = np.hypot(f.X, f.Z / .9); R = np.interp(y, [0, 1.5, 6, 13, 18, 21.2, 22.8, 24.2, 26, 28.4], [13.6, 16.0, 17.2, 16.2, 12.0, 7.4, 6.2, 7.0, 8.9, 10.4])
    fold = 1.15 * np.exp(-((y - 20.5) / 5.5) ** 2) * np.sin(a * 11 + .06 * y) + .7 * np.clip((y - 23) / 4, 0, 1) * np.sin(a * 7 + 1) + .45 * wob(f.X * .16, f.Y * .16, f.Z * .16, 1.2) * np.clip((21 - y) / 8, 0, 1); d = (r - R - fold) * .85
    for c, s in (((12.5, 7.5, 9.0), 6.4), ((-13, 6, 6), 6.2), ((9, 14, -8), 5.2), ((-5, 6, 13.5), 5.8)): d = smin(d, f.box(c, (s * .62, s * .6, s * .62), 1.6, .3) + .3, 5.5)
    d = smax(d, np.maximum(.02 - y, y - 28.2 - .5 * np.sin(a * 7)), .9); d = smax(d, -smax(r - (R + fold - 1.5), 24.8 - y, .8), .6)
    p = solid(f, d, 'jute', 2600, sym=False, longest=4.5, hard=65).tint(lambda x, y, z: np.array(MAT['jute'][0])[None] * (.76 + .34 * step(0, 9, y) - .14 * step(15, 21, y) * step(24, 21, y) + .10 * step(23, 26, y))[:, None]); p = area(p, [lambda x, y, z: 6.9 ** 2 - x * x - z * z, lambda x, y, z: y - 23.4], (.30, .22, .13)); out = [p]
    out += [lit(tube([(6.75 * cos(t), 22.6 + .25 * sin(t * 2) + .7 * k, 6.1 * sin(t)) for t in np.linspace(0, TAU, 25)[:-1]], .52, 'cope', 7, True), .5) for k in (0, 1)] + [lit(q.moved(rot('z', -1.0) @ rot('x', PI / 2) @ rot('y', PI / 2), (6.9, 22.8, 0), mat='cope'), .5) for q in bow(1.5, 1.6, 5.0) for q in [col(q, (.76, .08, .14))]]
    for i, (c1, c2, x, z, s, ry) in enumerate((((.16, .48, .28), (.95, .82, .30), 0, -1.5, 5.4, .3), ((.20, .40, .74), (.96, .94, .90), 3.2, 3.0, 4.2, .9))):      # two presents look out of the mouth
        out += [lit(q.moved(rot('y', ry) @ rot('z', .22), (x - 1.0, 23.4 + i * .8, z)), .5) for q in present_((0, 0, 0), (s, s * .95, s), c1, c2)]
    # a patch with cross-stitches and an embroidered star on the south side
    P = [[(x, yy, 0) for x in np.linspace(-3.2, 3.2, 5)] for yy in np.linspace(5, 11, 5)]; g_ = lambda x, yy: float(f.ax[2][0] + f.h * np.flatnonzero(np.broadcast_to(d, f.shape)[int(round((x - f.ax[0][0]) / f.h)), int(round((yy - f.ax[1][0]) / f.h)), :] < 0).max())
    out.append(lit(col(sheet([[(x + 3.5, yy, g_(x + 3.5, yy) + .50) for x, yy, _ in row] for row in P], 'felt', up=(0, 0, 1)), (.62, .10, .14)), .6)); ring = [(-3.2, 5), (0, 5), (3.2, 5), (3.2, 8), (3.2, 11), (0, 11), (-3.2, 11), (-3.2, 8)]
    for k in range(20): t = k / 20 * 4; i = int(t); u = t - i; c_ = [(-3.2, 5), (3.2, 5), (3.2, 11), (-3.2, 11), (-3.2, 5)]; x = c_[i][0] * (1 - u) + c_[i + 1][0] * u + 3.5; yy = c_[i][1] * (1 - u) + c_[i + 1][1] * u; out.append(lit(bx((x, yy, g_(x, yy) + .58), (.16, .95, .10), 'lace', rot('z', .7 if k % 2 else -.7), ('-z',)), .7))
    s = [((1.7 if k % 2 == 0 else .72) * sin(k * PI / 5), (1.7 if k % 2 == 0 else .72) * cos(k * PI / 5)) for k in range(10)]; z0 = g_(3.5, 8) + .72; out.append(lit(col(smooth_part([(3.5, 8, z0)] + [(3.5 + a_, 8 + b_, z0) for a_, b_ in s], [[0, 1 + (k + 1) % 10, 1 + k] for k in range(10)], 'lace'), (.95, .78, .30)), .9))
    return [q.moved(rot('z', .10)) for q in out]


def drum():      # toy drum, 8.4 across, 5.4 high, two sticks on it
    n = 9; out = [lit(lathe([(.45, 4.0), (4.95, 4.0)], 'tin', 28, 'y'), .85), lathe([(0, 0), (0, 4.15), (.1, 4.25), (.55, 4.25), (.65, 4.05)], 'brassx', 28, 'y'), lathe([(4.75, 4.05), (4.85, 4.25), (5.30, 4.25), (5.40, 4.15), (5.32, 4.0)], 'brassx', 28, 'y'), lit(lathe([(5.26, 4.02), (5.30, 0)], 'paperx', 28, 'y').tint(lambda x, y, z: np.tile((.94, .88, .74), (len(x), 1))), .9)]
    for i in range(n): a, b, c = [(i + q) / n * TAU for q in (0, .5, 1)]; out += [lit(tube([(4.14 * cos(a), .6, 4.14 * sin(a)), (4.14 * cos(b), 4.8, 4.14 * sin(b)), (4.14 * cos(c), .6, 4.14 * sin(c))], .10, 'lace', 4), .8)]
    return out + [lit(p.moved(rot('y', s * .5 + .2), (s * .6, 5.55, .2)), .8) for s in (-1, 1) for p in (tube([(-3.4, .05, 0), (2.8, .05, 0)], [.17, .12], 'stickx', 6), ball((3.0, .08, 0), .30, 'cope', 8, 6, (1.3, 1, 1)))]


def plate():      # dinner plate, 15.4 in radius, red rim with little firs and stars
    w = lathe([(.0, 8.6), (.0, 9.4), (.30, 9.8), (1.25, 15.0), (1.55, 15.4), (1.72, 15.2), (1.70, 14.9), (1.42, 14.0), (.95, 11.4), (.72, 10.2), (.62, 9.4), (.60, 0)], 'porcel', 56, 'y', angle=30); out = [w]; z = lambda r: float(np.interp(r, [9.4, 10.2, 11.4, 14.0, 14.9], [.62, .72, .95, 1.42, 1.70])) + .05
    out += [lit(lathe([(z(a), a), (z(b), b)][::-1], 'porcel', 56, 'y').tint(lambda x, y, z_: np.tile((.74, .07, .12), (len(x), 1))), 1) for a, b in ((14.35, 14.85), (10.6, 10.85))]
    for k in range(16):
        a = k * TAU / 16; M = rot('y', -a) @ rot('z', .18); t = lambda P, c: lit(col(smooth_part([(x, 0, y) for x, y in P], [[0, i + 1, i] for i in range(1, len(P) - 1)], 'porcel'), c), 1).moved(M, (12.7 * cos(a), z(12.7) + .03, 12.7 * sin(a)))
        P = [(1.05, 0), (-.05, -.62), (.15, -.25), (-.95, -.75), (-.95, .75), (.15, .25), (-.05, .62)] if k % 2 else [(0, 0)] + [((.62 if i % 2 == 0 else .26) * cos(i * PI / 5), (.62 if i % 2 == 0 else .26) * sin(i * PI / 5)) for i in range(11)]; q = t(P, (.10, .42, .20) if k % 2 else (.80, .60, .16)); n = np.cross(q.V[q.F[0][1]] - q.V[q.F[0][0]], q.V[q.F[0][2]] - q.V[q.F[0][0]]); out.append(q if n[1] > 0 else Part(q.V, q.F[:, ::-1], -q.N[:, ::-1], q.mat)); out[-1].C, out[-1].lit = q.C, 1
    return out


def peel(i):      # piece of clementine peel lying on its outside, curled up at the ends
    n = 5 if i == 0 else 1; out = []
    for k in range(n):
        L, w = (2.9, 1.15) if n > 1 else (1.9, 1.2); P = [[((.25 if n > 1 else -1.6) + t * L * (1 if n > 1 else 1.7), .10 + .95 * abs(t - (0 if n > 1 else .5)) ** 2 * (1 if n > 1 else 4) + .34 * j * j, w * j * (sin(PI * min(1, .18 + .82 * t)) ** .6 if n > 1 else sin(PI * (.1 + .8 * t)) ** .5)) for j in (-1, -.5, 0, .5, 1)] for t in np.linspace(0, 1, 7)]
        a = sheet(P, 'lace', up=(0, 1, 0)); b = sheet([[(x, y - .16, z) for x, y, z in r] for r in P], 'peel', up=(0, -1, 0)); out += [q.moved(rot('y', k * TAU / n + .2)) for q in (lit(col(a, (.97, .90, .74)), .7), b)]
    return out


def swirl():      # lollipop lying flat, stick towards +X
    R = np.linspace(0, 2.0, 7); n = 32; P = [[(r * cos(t + r * 1.1), .42 + .42 * (1 - (r / 2.05) ** 4), r * sin(t + r * 1.1)) for t in np.linspace(0, TAU, n + 1)] for r in R]; a = sheet(P, 'hard', angle=60); a.C = np.repeat(np.array([(1, 1, 1) if int((i % n) / 4) % 2 else (.98, .96, .94) for i in np.tile(np.arange(len(a.F) // 2), 2)], float)[:, None], 3, 1); k = [int((i % n) / 4) % 2 for i in np.tile(np.arange(len(a.F) // 2), 2)]
    m = np.array(k) == 1; u = Part(a.V, a.F[m], a.N[m], 'hard'); u.C = a.C[m]; w = Part(a.V, a.F[~m], a.N[~m], 'nib'); w.C = a.C[~m]; w.mat = 'porcx'; return [lit(u, .8), lit(w, .8), lathe([(.0, 0), (0, 1.75), (.15, 1.98), (.42, 2.05), (.66, 1.98)], 'porcx', 28, 'y'), tube([(1.9, .4, 0), (10, .28, 0)], .22, 'paperx', 7)]


def candy(i):      # wrapped sweet along X, 3 long, in the instance's colour
    out = [ball((0, 0, 0), .62, 'hard', 10, 6, (1.4, 1, 1))]
    for s in (-1, 1): P = [[(s * x, r * (1 + k * sin(a * 6)) * cos(a), r * (1 + k * sin(a * 6)) * sin(a)) for a in np.linspace(0, TAU, 13)] for x, r, k in ((.70, .24, 0), (.90, .12, 0), (1.45, .52, .18))]; p = grid_part(P, 'quilt', 50, s < 0); q = grid_part(P, 'quilt', 50, s > 0); out += [lit(p, .8), lit(q, .7)]
    if i: out.append(lit(lathe([(-.28, .66), (-.27, .665), (.27, .665), (.28, .66)], 'porcx', 10, 'x'), .9))
    return out


def bag():      # paper bag with red stripes, lying along X with its open mouth at +X; 16 long, "TIITCHEN" on the top
    w = lambda x, a: .30 * sin(3.1 * x * .5 + 2 * a) * cos(2.3 * a + x * .4) + .16 * sin(x * 1.7 + a * 5); out = []; X_ = np.linspace(-8, 8, 15); n = 32
    def ring(x, k=0.):
        P = []
        for t in np.linspace(0, TAU, n + 1): c, s = cos(t), sin(t); e = 5.0; sx = np.sign(c) * abs(c) ** .45; sy = np.sign(s) * abs(s) ** .45; q = 1 - .10 * (x + 8) / 16 + .06 * sin(x * .8); P.append((x + .5 * sin(3 * t) * (x > 7) * 1.0, 4.6 + (sy * 4.35 * q + w(x, t) * (s > -.6)) - k * sy, (sx * 5.9 * q + w(x, t + 1)) - k * sx))
        return P
    o = grid_part([ring(x) for x in X_], 'paperx', 40); f_ = np.cross(o.V[o.F[:, 1]] - o.V[o.F[:, 0]], o.V[o.F[:, 2]] - o.V[o.F[:, 0]]); flip = (f_ * (o.V[o.F].mean(1) - [0, 4.6, 0])).sum() < 0; o = grid_part([ring(x) for x in X_], 'paperx', 40, flip); ids = np.tile(np.arange(len(o.F) // 2) % n, 2); o.C = np.repeat(np.array([(.80, .10, .15) if (i // 2) % 2 else (.96, .94, .90) for i in ids])[:, None], 3, 1); out.append(o)
    i_ = grid_part([ring(x, .12) for x in X_], 'paperx', 40, not flip); out.append(lit(col(i_, (.78, .72, .62)), .35)); e = ring(-8); out.append(lit(col(smooth_part([(-8.05, 4.6, 0)] + e[:-1], [[0, 1 + k, 1 + (k + 1) % n] for k in range(n)] + [[0, 1 + (k + 1) % n, 1 + k] for k in range(n)], 'paperx', 10), (.90, .86, .78)), .6))
    lab = rbox((-.3, 9.06, 0), (12.6, .12, 5.4), .05, 'paperx'); out += [lit(lab, .8), lit(text('TIITCHEN', 3.5, 'paperx', (.76, .08, .13), 11).moved(rot('x', -PI / 2), (-.3, 9.16, 0)), 1)]
    for k in range(7): x = 5.5 + U(-3, 2.6); z = U(-3.4, 3.4); out += [lit(col(q.moved(rot('y', U(0, 3)), (x, 1.15 + .9 * (k % 3), z)), [(.91, .27, .23), (.95, .82, .29), (.29, .72, .29), (.23, .56, .88)][k % 4]), .6) for q in [ball((0, 0, 0), .72, 'porcx', 9, 6, (1.4, 1, 1))]]
    return out


def book():      # picture book as a jump: rises from 0 at x = -4.5 to 2.4 at x = 4.5, 18 wide; night sky with Kleeschen's name on it
    L, H, W = 9.0, 2.4, 18.0; a = math.atan2(H, L); ls = math.hypot(L, H); M = rot('z', a); at = lambda x, z, y=0: tuple(np.array([-L / 2, 0, 0]) + M @ np.array([x, y, z])); T = lambda p, x, z, y=0: lit(p.moved(M, at(x, z, y)), 1)
    out = [rbox((0, 0, 0), (ls + .1, .22, W), .09, 'clothb').moved(M, at(ls / 2, 0, -.02)), rbox((0, .07, 0), (L + .4, .14, W), .06, 'clothb')]
    P = [(-L / 2 + .7, .14), (L / 2 - .25, .14), (L / 2 - .25, H - .26)]; q = extr(P, -W / 2 + .35, W / 2 - .35, 'page'); out.append(lit(q, .7)); out += [lit(bx((L / 2 - .24, .2 + k * .21, 0), (.03, .05, W - .8), 'page').tint(lambda x, y, z: np.tile((.74, .68, .56), (len(x), 1))), .8) for k in range(10)]
    # the picture: moon, stars, hills with houses, Kleeschen on his donkey as silhouettes, title; read from the south (north is up)
    R = rot('x', -PI / 2); flat = lambda pts, c, y=.115: (lambda p: p)(lit(col(tri(pts, y), c), 1)); border = [(x0, z0, x1, z1) for x0, z0, x1, z1 in ((.5, -8.4, 8.8, -8.15), (.5, 8.15, 8.8, 8.4), (.5, -8.4, .75, 8.4), (8.55, -8.4, 8.8, 8.4))]
    for x0, z0, x1, z1 in border: out.append(T(flat([(x0, z0), (x1, z0), (x1, z1), (x0, z1)], (.90, .70, .28)), 0, 0))
    out.append(T(flat([(x, z) for x, z in [(.8, -8.1), (.8, 8.1)]] + [(2.2 + .6 * sin(z * .5) + .3 * sin(z * 1.3), z) for z in np.linspace(8.1, -8.1, 19)], (.86, .91, .98)), 0, 0)); out.append(T(flat([(7.1 + 1.0 * cos(t), -5.6 + 1.0 * sin(t)) for t in np.linspace(0, TAU, 21)[:-1]], (.98, .90, .60)), 0, 0)); out.append(T(flat([(7.45 + .85 * cos(t), -5.2 + .85 * sin(t)) for t in np.linspace(0, TAU, 21)[:-1]], MAT['clothb'][0], .125), 0, 0))
    for k in range(26): x, z = 3.2 + U(0, 5.1), U(-7.8, 7.8); s = U(.09, .22); out.append(T(flat([(x + s * (1 if i % 2 == 0 else .4) * cos(i * PI / 4), z + s * (1 if i % 2 == 0 else .4) * sin(i * PI / 4)) for i in range(8)], (.97, .90, .62), .118), 0, 0))
    out += [T(text(t, s, 'paperx', (.98, .95, .88), w).moved(rot('y', PI / 2) @ R), x, z, .13) for t, s, w, x, z in (('De Kleeschen', 2.5, 12.5, 6.05, .8), ('kënnt!', 2.3, 6, 4.1, .8))]
    for z, h, w in ((-6.4, 1.1, 1.3), (-5.0, .8, 1.1), (5.6, 1.0, 1.2), (6.9, .8, 1.2)): out += [T(flat([(1.9, z - w / 2), (1.9 + h, z - w / 2), (1.9 + h + .6, z), (1.9 + h, z + w / 2), (1.9, z + w / 2)], (.45, .16, .16), .124), 0, 0), T(flat([(2.2, z - .15), (2.55, z - .15), (2.55, z + .15), (2.2, z + .15)], (.99, .82, .36), .13), 0, 0)]
    return out
def tri(pts, y):      # flat polygon (x, z) at height y, facing up; star-shaped around its middle
    P = np.array(pts, float); m = P.mean(0); V = [(m[0], y, m[1])] + [(a, y, b) for a, b in P]; n = len(P); F = np.array([[0, 1 + k, 1 + (k + 1) % n] for k in range(n)]); q = np.cross(np.array(V)[F[:, 1]] - V[0], np.array(V)[F[:, 2]] - V[0])[:, 1]; F = np.where((q < 0)[:, None], F[:, ::-1], F); return Part(V, F, np.tile([0., 1., 0.], (n, 3, 1)), 'paperx')


def tram():      # wind-up tin tram, 12.4 long along Z, front at -Z, open platform with railings at the back; wheels on y = 0
    red, cream, gold_ = (.72, .07, .11), (.95, .89, .74), (.90, .68, .26); f = Field((-3.1, 3.1), (.6, 7.4), (-6.7, 6.7), .085); z = f.Z
    plan = f.look(fillet([(-6.2, 0), (-5.7, 1.9, .8), (-4.6, 2.62, .9), (2.3, 2.62, .15), (2.3, -2.62, .15), (-4.6, -2.62, .9), (-5.7, -1.9, .8)], .3), z, f.X); body = smax(plan, np.maximum(1.25 - f.Y, f.Y - 5.75), .12); b = solid(f, body, 'tin', 900, sym=False, longest=6, hard=40)
    b = b.tint(lambda x, y, z: np.tile(red, (len(x), 1))); b = area(b, [lambda x, y, z: y - 3.55], cream); b = area(b, [lambda x, y, z: y - 3.42, lambda x, y, z: 3.58 - y], gold_); b = area(b, [lambda x, y, z: y - 1.62, lambda x, y, z: 1.74 - y], gold_); out = [b]
    roof = f.look(fillet([(-6.5, 0), (-5.9, 2.1, .9), (-4.7, 2.85, .9), (2.6, 2.85, .2), (2.6, -2.85, .2), (-4.7, -2.85, .9), (-5.9, -2.1, .9)], .3), z, f.X); r = smax(roof, np.maximum(5.70 - f.Y, f.Y - 6.35 + .10 * f.X ** 2 * .5), .22); out.append(lit(solid(f, r, 'tinc', 420, sym=False, longest=6).tint(lambda x, y, z: np.tile((.90, .86, .76), (len(x), 1))), .5)); out.append(rbox((0, 6.38, -1.6), (1.9, .34, 6.2), .12, 'tinc'))
    # windows with rounded corners, a driver behind the front one, litho panel lines and number
    win = lambda c, s, M=np.eye(3): [lit(rbox(c, s, .04, 'tinc', M=M).tint(lambda x, y, z: np.tile((.98, .95, .86), (len(x), 1))), .7), lit(rbox(np.array(c) + M @ np.array([0, 0, 0]), (s[0] * (1.6 if s[0] < .2 else .80), s[1] * .80, s[2] * (1.6 if s[2] < .2 else .84)), .03, 'pane', M=M), .8)]
    for s in (-1, 1):
        for k in range(4): out += win((s * 2.63, 4.65, -3.75 + k * 1.62), (.10, 1.45, 1.36))
        out += win((s * 1.05, 4.65, -6.02), (1.55, 1.45, .10), rot('y', s * -.27)); out += [lit(bx((s * 2.66, 2.6, 0 - 1.1), (.04, 1.05, 4.7), 'tin', skip=('-x', '+x')[s > 0:][:1]).tint(lambda x, y, z: np.tile((.80, .12, .15), (len(x), 1))), .7)]
        n = text('17', 1.15, 'brassx', gold_).moved(rot('y', s * PI / 2), (s * 2.70, 2.6, -1.1)); n.lit = 1; out.append(n); out += [lit(ball((s * 2.64, y, zz), .055, 'brassx', 5, 3), .8) for y in (1.45, 5.55) for zz in np.linspace(-4.6, 2.1, 9)]
    out += [rbox((0, 5.45, -6.12), (3.2, .85, .30), .08, 'dark'), lit(text('GRO\u00dfGASS' if False else 'GARE', .72, 'paperx', (1, .92, .66), 2.8).moved(rot('y', PI), (0, 5.45, -6.29)), 1), lathe([(-.18, .52), (0, .56), (.12, .46)], 'brassx', 14, 'z', (0, 2.5, -6.2)).moved(), lit(ball((0, 2.5, -6.25), .42, 'lampl', 10, 6, (1, 1, .5)), 1)] + [lit(ball((s * 1.5, 1.95, -5.95), .24, 'lampl', 8, 5, (1, 1, .6)), 1) for s in (-1, 1)]
    # platform: floor, railing with bars, posts, step, tail lamp
    out += [rbox((0, 1.30, 4.25), (5.0, .22, 4.0), .08, 'dark'), rbox((0, 1.44, 4.2), (4.7, .08, 3.7), .03, 'beech')] + [tube([(-2.4, y, 2.35), (-2.4, y, 5.4), (-1.6, y, 6.2), (1.6, y, 6.2), (2.4, y, 5.4), (2.4, y, 2.35)], .10, 'brassx', 6, round_=.7) for y in (3.35, 1.6)]
    for x, zz in [(s * 2.4, 2.9 + .62 * k) for s in (-1, 1) for k in range(5)] + [(x, 6.2) for x in (-1.5, -.9, -.3, .3, .9, 1.5)]: out.append(tube([(x, 1.5, zz), (x, 3.35, zz)], .045, 'brassx', 4))
    out += [lit(rbox((0, 2.35, 6.30), (2.0, 1.0, .12), .05, 'tin').tint(lambda x, y, z: np.tile(red, (len(x), 1))), .6), lit(text('1926', .8, 'brassx', gold_).moved(t=(0, 2.35, 6.38)), 1), ball((1.9, 1.7, 6.05), .20, 'tail', 8, 5)]
    # chassis, wheels, bow collector
    out += [rbox((0, .95, -.1), (3.6, .5, 11.4), .12, 'dark')] + [q.moved(t=(s * 1.72, .78, zz)) for zz in (-3.9, 3.2) for s in (-1, 1) for q in (lathe([(-.18, 0), (-.18, .74), (-.10, .78), (.10, .78), (.14, .90), (.22, .90), (.24, .5), (.24, 0)] if s < 0 else [(-.24, 0), (-.24, .5), (-.22, .90), (-.14, .90), (-.10, .78), (.10, .78), (.18, .74), (.18, 0)], 'steel', 16, 'x'),)] + [rbox((s * 2.0, .85, zz), (.24, .7, 1.8), .08, 'dark') for s in (-1, 1) for zz in (-3.9, 3.2)]
    out += [tube([(-1.1, 6.5, -.9), (0, 8.9, -1.7), (1.1, 6.5, -.9)], .08, 'dark', 5), tube([(-1.5, 9.0, -1.7), (1.5, 9.0, -1.7)], .11, 'steel', 6), tube([(-1.1, 6.55, -2.6), (1.1, 6.55, -2.6)], .10, 'dark', 5), tube([(-.9, 6.6, -2.6), (-.5, 7.8, -1.35)], .05, 'steel', 4), tube([(.9, 6.6, -2.6), (.5, 7.8, -1.35)], .05, 'steel', 4)]
    return out
def key():      # wind-up key, turns about X; the shaft starts at the origin
    r = lambda s: tube([(1.35, .55 * s + .62 * cos(t), .0 + .62 * sin(t)) for t in np.linspace(0, TAU, 17)[:-1]], .16, 'brassx', 6, True); return [tube([(-.4, 0, 0), (1.3, 0, 0)], .17, 'brassx', 8), r(1.3), r(-1.3), rbox((1.35, 0, 0), (.28, 1.5, .36), .08, 'brassx')]


def rail():      # toy rail of beech along X, 67 long, 8 wide, two grooves, three pieces
    out = []
    for k in range(3):
        L = 67 / 3; f = Field((-L / 2 - .1, L / 2 + 1.7), (0, .6), (-4.2, 4.2), .11); d = smax(np.abs(f.Z) - 4.0, np.maximum(np.abs(f.X) - L / 2 + .06, np.maximum(-f.Y, f.Y - .52)), .10); d = np.maximum(d, -np.maximum(np.abs(np.abs(f.Z) - 1.72) - .52, .27 - f.Y))
        d = np.maximum(d, -(np.hypot(f.X + L / 2 - 1.05, f.Z) - .78)); d = np.maximum(d, -np.maximum(np.abs(f.Z) - .40, f.X + L / 2 - 1.0)); out.append(solid(f, d, 'beech', 420, longest=6, hard=35).moved(t=((k - 1) * L, 0, 0)))
        if k < 2: out += [disc(.66, .40, 'beech', 14, 'y', ((k - 1) * L + L / 2 + 1.05, .24, 0)), bx(((k - 1) * L + L / 2 + .45, .24, 0), (.9, .40, .60), 'beech')]
    return out
def buffer(): return [rbox((0, 1.5, 0), (8, 2.6, 1.5), .35, 'beech', 2), rbox((0, 2.2, 0), (7.4, .7, 1.7), .2, 'cope')] + [q for s in (-1, 1) for e in (-1, 1) for q in (disc(.85, .5, 'cope', 14, 'z', (s * 2.2, 1.6, e * 1.15)),)] + [col(text('STOP', .9, 'paperx').moved(t=(0, 2.2, .87)), (.97, .95, .9)), col(text('STOP', .9, 'paperx').moved(rot('y', PI), (0, 2.2, -.87)), (.97, .95, .9))]
def signal():      # level-crossing post with a St Andrew's cross; the lamp at (0, 10.1, .6) is lit by the game
    st = lambda p, n: split_stripes(p, n); a = [st(rbox((0, 0, 0), (4.6, .62, .22), .05, 'whitep'), 6).moved(rot('z', s * .62), (0, 6.4, .35 + .12 * s)) for s in (-1, 1)]
    return [lathe([(0, 1.3), (.35, 1.3), (.5, .7), (.55, .42), (9.0, .34)], 'whitep', 12, 'y').tint(lambda x, y, z: np.where((y > .54)[:, None], (.95, .93, .88), (.16, .16, .17)))] + a + [rbox((0, 9.9, 0), (2.7, 3.2, 1.0), .35, 'dark', 2), lathe([(0, .95), (1.0, 1.0), (1.05, .92), (.1, .86)], 'dark', 14, 'z', (0, 10.1, .45), a0=-.2, a1=PI + .2)]
def split_stripes(p, n):
    L = np.ptp(p.V[:, 0]); x0 = p.V[:, 0].min()
    for k in range(1, n): p = split(p, lambda x, y, z: x, x0 + L * k / n)
    return facet(p, lambda x, y, z: (.78, .08, .12) if int((x - x0) / L * n) % 2 == 0 else (.95, .93, .88))


def radiator():      # cast-iron radiator, 16 sections, 67 long along X, 44 high, back at -Z; pipes and valve
    out = []
    for i in range(16):
        x = (i - 7.5) * 4.2; f_ = [(4.6 if i % 5 == 0 else 8.2)]; out += [lit(tube([(x, 11, z), (x, 49, z)], 1.05, 'enamel', 8, caps=False), .5) for z in (-2.3, 0, 2.3)] + [rbox((x, y, 0), (3.9, 5.0, 7.0), 1.3, 'enamel', 1) for y in (10.4, 49.6)]
    out += [rbox((s * 27.3, 4.2, 0), (2.6, 8.4, 4), .8, 'enamel') for s in (-1, 1)] + [tube([(33, 10.4, 0), (38.6, 10.4, 0), (38.6, 0, 0)], .85, 'enamel', 9, round_=2), lathe([(0, 1.3), (3.4, 1.5), (3.8, 1.2), (3.9, 0)], 'whitep', 12, 'x', (37.2, 13.4, 0)).moved(), tube([(38.6, 10.4, 0), (38.6, 13.4, 0)], .9, 'brassx', 9), tube([(-33, 10.4, 0), (-37, 10.4, 0), (-37, 0, 0)], .85, 'enamel', 9, round_=2)]
    return out
def door():      # oak front door in a white frame, middle at x = 0, back at z = 0, 92 x 70 seen (it goes on upwards); brass, a fir wreath
    out = [bx((0, 35, 1.2), (92, 70, 2.4), 'oakd', skip=('-z', '-y'))]
    for x, w in ((-43, 6), (0, 7), (43, 6)): out.append(rbox((x, 35, 2.7), (w, 70, 1.0), .25, 'oak'))
    for y, h in ((4.5, 9), (26, 6.5), (66.5, 7)): out += [rbox((s * 21.7, y, 2.7), (36.6, h, 1.0), .25, 'oak') for s in (-1, 1)]
    for s in (-1, 1):
        for y, h in ((16, 11.6), (46.2, 31.6)): out += [lit(rbox((s * 21.7, y, 2.7), (32.4, h - 2.2, 1.3), .55, 'oak', 2), .8), lit(tube([(s * 21.7 + a, y + b, 3.0) for a, b in ((-17.6, -h / 2 - .2), (17.6, -h / 2 - .2), (17.6, h / 2 + .2), (-17.6, h / 2 + .2))], .42, 'oakd', 6, True), .5)]
    out += [rbox((s * 48.6, 35, 1.8), (5.2, 70, 4.4), .4, 'whitep') for s in (-1, 1)] + [rbox((s * 46.4, 35, 3.6), (1.0, 70, 1.4), .35, 'whitep') for s in (-1, 1)] + [rbox((0, .7, 3.0), (103, 1.4, 6.6), .4, 'brassx'), rbox((21.7, 26, 3.5), (15, 3.4, .7), .3, 'brassx', 2), lit(bx((21.7, 26, 3.9), (12, 1.3, .1), 'dark'), 1), rbox((5.6, 30, 3.5), (2.2, 9, .7), .3, 'brassx', 2), tube([(5.6, 31.5, 3.6), (5.6, 31.5, 6.2), (11.4, 31.5, 6.2)], .62, 'brassx', 8, round_=1.2), ball((5.6, 27.4, 3.9), .5, 'dark', 8, 5)]
    w = [p.moved(np.diag([.92] * 3)).moved(rot('x', PI / 2), (-21.7, 47, 4.6)) for p in wreathring()]; return out + w + [tube([(-21.7, 56, 4.2), (-21.7, 63, 3.6)], .5, 'cope', 5)]
def wreathring():      # fir wreath lying flat, radius 10.5, bow, baubles and cones, no candles
    R = 10.5; n = 460; a = np.arange(n) * 2.399963; b = RNG.uniform(-.75, PI + .6, n); d = np.stack([np.cos(a) * np.cos(b), np.sin(b), np.sin(a) * np.cos(b)], 1); P = np.stack([np.cos(a) * R, 0 * a + 1.5, np.sin(a) * R], 1) + d * [2.4, 1.5, 2.4]; t = np.stack([-np.sin(a), 0 * a, np.cos(a)], 1)
    out = [tube([(R * cos(q), 1.4, R * sin(q)) for q in np.linspace(0, TAU, 33)[:-1]], 1.95, 'firn', 8, True).tint(lambda x, y, z: np.tile((.06, .17, .08), (len(x), 1))).moved(np.diag([1, .72, 1]), (0, .3, 0)), needles(P, d + t * RNG.uniform(.2, 1.1, (n, 1)) + RNG.normal(size=(n, 3)) * .25, 1.9, gingerbread.FIR, 3, .13)]
    for k in range(9): q = k * TAU / 9 + .75; r = R + (-1.6, 1.8, .3)[k % 3]; out.append(col(ball((r * cos(q), 3.4, r * sin(q)), (.95, .7, .8)[k % 3], 'foil', 10, 7), [(.80, .06, .10), (.92, .70, .28), (.86, .88, .92)][k % 3]))
    for k in range(5): q = k * TAU / 5 + .30; out += gingerbread.pinecone((cos(q) * (R + 1.2), 2.8, sin(q) * (R + 1.2)), .95, 2.3, rot('y', -q + .6) @ rot('z', -1.15))
    return out + [lit(col(p.moved(rot('y', PI / 2), (0, 3.2, R + .6), mat='cope'), (.76, .08, .14)), .5) for p in bow(2.2, 1.7, 4.8)]
def stool():      # low three-legged stool, seat 16 in radius, top at 16.8
    out = [lathe([(15.0, 0), (15.0, 14.6), (15.4, 15.7), (16.2, 16.0), (16.7, 15.6), (16.8, 14.8), (16.8, 0)], 'stooly', 40, 'y')]
    for k in range(3): a = k * TAU / 3 + .3; out.append(tube([(13.6 * cos(a), 0, 13.6 * sin(a)), (11.6 * cos(a), 8, 11.6 * sin(a)), (10.2 * cos(a), 15.4, 10.2 * sin(a))], [1.05, 1.5, 1.25], 'stooly', 10))
    P = [np.array((12.2 * cos(k * TAU / 3 + .3), 5.5, 12.2 * sin(k * TAU / 3 + .3))) for k in range(3)]; return out + [tube([P[k], P[(k + 1) % 3]], .65, 'stooly', 7) for k in range(3)]
def shell():      # half a walnut shell, open side up or down
    p = walnut()[0]; V = p.V - [0, 1.46, 0]; k = V[p.F][:, :, 2].max(1) < .12; o = Part(p.V - [0, 1.46, 0], p.F[k], p.N[k], 'nut'); o.C = p.C[k]; i = Part(V * .84, p.F[k][:, ::-1], -p.N[k][:, ::-1], 'nut'); i.C = np.clip(p.C[k][:, ::-1] * .55, 0, 1); return [lit(q.moved(rot('x', PI / 2 + PI), (0, 1.42, 0)), .5) for q in (o, i)]
def foilbit(): i = np.linspace(-1, 1, 5); H = RNG.uniform(0, .34, (5, 5)); P = [[(x * .95 + .1 * H[a, b], .06 + H[a, b], z * .7) for b, z in enumerate(i)] for a, x in enumerate(i)]; return [lit(sheet(P, 'foilany', angle=20), .7)]
def crayon(): return [p.moved(np.eye(3) * [.92, 1.25, 1.25]) for p in toybox.crayon()]


PROPS = dict(slipper1=lambda: slipper(0), slipper2=lambda: slipper(1), boot=boot, tray=tray, sack=sack, drum=drum, teddy=lambda: [p.moved(np.eye(3) * .45) for p in toybox.teddy()], plate=plate, peel1=lambda: peel(0), peel2=lambda: peel(1), lolly=swirl, candy1=lambda: candy(0), candy2=lambda: candy(1), bag=bag, book=book, tram=tram, key=key, rail=rail, buffer=buffer, signal=signal, radiator=radiator, door=door, stool=stool, wreath=gingerbread.wreath, shell=shell, foilbit=foilbit, crayon=crayon)
