"""Beemchen Circuit: the living room on Christmas morning. Oval rug, panelled wall, window onto the snow, fireplace with stockings, the tree (boughs, core, skirt, baubles), toy train and its station, crossing posts, crib, box lid to jump, gift wrap, tinsel, candy cane, scraps. In table units (about 1 cm)."""
from xmas import *
import xmas, gingerbread, toybox
from gingerbread import cane, needles, even, bow, FIR
from slippers import tri, split_stripes
from toybox import extr, cap, chain, shingles, fuzz
MAT.update(woolb=((.50, .055, .09), .95, 0, 0, 33), feltb=((.62, .06, .10), .92, 0, 0, 33), furb=((.95, .94, .90), .95, 0, 0, 33), whiteb=((.90, .88, .82), .45, 0, .30, 0), paintb=((.9, .9, .9), .34, 0, .55, 0), beechb=((.86, .67, .43), .50, 0, .20, 35), goldb=((.98, .76, .34), .27, .8, .4, 0), goldp=((.96, .70, .24), .30, .15, .7, 0),
           blackb=((.07, .07, .08), .4, .2, .4, 0), glowb=((1, .74, .36), .36, 0, 0, 20), skyb=((.5, .6, .8), .20, 0, 0, 20), velvetb=((.52, .04, .075), .88, 0, 0, 33), brickb=((.46, .19, .12), .9, 0, 0, 27), stoneb=((.80, .77, .70), .85, 0, 0, 26), ember=((1, .30, .06), .60, 0, 0, 20), logb=((.24, .16, .11), .9, 0, 0, 28),
           pineb=((1, 1, 1), .82, 0, 0, 37), pined=((.05, .13, .07), .95, 0, 0, 0), barkb=((.34, .22, .14), .9, 0, 0, 28), glassb=((1, 1, 1), .09, .55, 1, 1), frostb=((.96, .97, 1.0), .6, 0, .2, 31), foilb=((.74, .05, .11), .13, .30, 1, 0), tinsb=((.88, .90, .94), .22, .85, .3, 0), strawb=((.86, .68, .34), .85, 0, 0, 0),
           thatchb=((.60, .45, .23), .95, 0, 0, 28), plankb=((.46, .30, .18), .8, 0, 0, 28), figb=((1, 1, 1), .55, 0, .25, 0), skinb=((.93, .72, .57), .5, 0, .3, 0), woolw=((.93, .90, .83), .95, 0, 0, 33), needb=((1, 1, 1), .85, 0, 0, 1), potb=((.62, .30, .19), .8, 0, .1, 27), petal=((.80, .06, .08), .6, 0, .1, 0), mossb=((.20, .32, .13), .95, 0, 0, 33))
CR, RD, GN, BL_, YE, CREAM = (.95, .92, .84), (.76, .07, .11), (.10, .42, .24), (.14, .36, .74), (.95, .72, .20), (.93, .88, .76)
I3 = np.eye(3)
def C_(p, c, k=None): return lit(col(p, c), .4 if k is None else k)
def at(parts, x=0., y=0., z=0., a=0., s=1.): return [p.moved(rot('y', a) @ (I3 * s), (x, y, z)) for p in parts]
def ring(r, y, n, a0=0.): return [(r * cos(t), y, r * sin(t)) for t in np.linspace(a0, a0 + TAU, n + 1)[:-1]]


# ------------------------------------------------------------------ rug: oval, 252 x 204, wool with a Nordic pattern; flat, top at y = .025
RX, RZ = 126., 102.
def band(r0, r1, c, y=0., n=120, zig=0, amp=0.):      # flat ring between two ellipses; zig: teeth on the inner edge
    P = []
    for r, k in ((r0, zig), (r1, 0)):
        P.append([(RX * q * cos(t), y, RZ * q * sin(t)) for t, q in ((t, r + (amp * (1 if i % 2 else -1) if k else 0)) for i, t in enumerate(np.linspace(0, TAU, n + 1)))])
    return lit(col(sheet(P, 'woolb', angle=80), c), 1)
def strip(a, b, w): a, b = np.array(a, float), np.array(b, float); d = b - a; d /= np.linalg.norm(d); q = np.array((-d[1], d[0])) * w / 2; return [a - q, b - q, b + q, a + q]
def motif(kind, s):      # polygons (u across, v up), about 14 high before scaling
    if kind == 'fir': P = [[(-.8, 0), (.8, 0), (.8, 2.2), (-.8, 2.2)]] + [[(-w, y), (0, y - .7), (w, y), (0, y + h)] for w, y, h in ((5.2, 2.6, 6.0), (4.2, 5.8, 5.2), (3.0, 8.8, 5.2))]
    elif kind == 'deer': P = [[(-3.3, 4.2), (3.0, 4.6), (3.4, 6.9), (-3.3, 6.7)]] + [strip(a, b, w) for a, b, w in (((-2.8, 4.8), (-3.4, 0), .85), ((-1.9, 4.8), (-1.4, 0), .85), ((1.9, 5.0), (1.4, 0), .85), ((2.8, 5.0), (3.6, 0), .85), ((2.9, 6.0), (4.2, 9.4), 1.5), ((4.2, 9.6), (3.4, 12), .55), ((3.4, 11.8), (4.4, 13.8), .5), ((3.5, 11.6), (2.0, 12.6), .5), ((4.6, 9.6), (5.6, 11.8), .55), ((5.5, 11.6), (5.2, 13.6), .5), ((5.5, 11.6), (7.0, 12.4), .5), ((-3.1, 6.4), (-4.4, 7.2), .7))] + [[(3.5, 8.6), (6.3, 8.2), (6.4, 9.1), (4.6, 10.1), (3.6, 9.9)]]
    elif kind == 'flake':
        P = []
        for k in range(6):
            a = k * PI / 3; R = lambda u, v: (u * cos(a) - v * sin(a), 7 + u * sin(a) + v * cos(a)); P.append([R(*q) for q in strip((0, 0), (0, 6.6), .8)])
            for e in (-1, 1): P += [[R(*q) for q in strip((0, 3.2), (e * 1.9, 5.0), .65)], [R(*q) for q in strip((0, 1.6), (e * 1.1, 2.7), .6)]]
    elif kind == 'star': P = [[(6 * (1 if i % 2 == 0 else .40) * sin(i * PI / 8), 7 + 6 * (1 if i % 2 == 0 else .40) * cos(i * PI / 8)) for i in range(16)]]
    else: P = [[(0, 4.6), (2.4, 7), (0, 9.4), (-2.4, 7)]]
    return [[(u * s, (v - 7) * s) for u, v in q] for q in P]
def arcs(rho, n, a0=0.):      # n places equally far apart along an ellipse: (x, z, direction towards the middle)
    t = np.linspace(0, TAU, 2001); x, z = RX * rho * np.cos(t), RZ * rho * np.sin(t); L = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(z)))]; out = []
    for k in range(n): q = np.interp((k + a0) / n * L[-1], L, t); nx, nz = -cos(q) / RX, -sin(q) / RZ; m = math.hypot(nx, nz); out.append((RX * rho * cos(q), RZ * rho * sin(q), nx / m, nz / m))
    return out
def put(kind, s, x, z, ux, uz, c, y=.024, flip=1): return [lit(col(tri([(x - uz * u * flip + ux * v, z + ux * u * flip + uz * v) for u, v in q], y).moved(mat='woolb'), c), 1) for q in motif(kind, s)]
def rug():
    red, deep, cr, gn, gd = (.52, .055, .09), (.40, .035, .07), (.90, .85, .74), (.08, .27, .16), (.80, .58, .22)
    out = [band(a, b, c) for a, b, c in ((.975, 1.0, cr), (.955, .975, deep), (.935, .955, gn), (.925, .935, cr), (.745, .925, red), (.735, .745, cr), (.695, .735, gn), (.685, .695, cr), (.505, .685, red), (.495, .505, cr), (.475, .495, gn), (.465, .475, cr), (.001, .465, deep))]
    for k, q in enumerate(arcs(.835, 30, .5)): out += put('deer' if k % 2 else 'fir', .98, *q, cr if k % 2 else (.74, .74, .62) if 0 else cr, flip=1 if k % 4 == 1 else -1)
    for q in arcs(.835, 30): out += put('dia', .55, *q, gd)
    for q in arcs(.715, 64): out += put('dia', .62, *q, cr)
    for k, q in enumerate(arcs(.595, 22)): out += put('flake' if k % 2 else 'star', .86 if k % 2 else .72, *q, cr if k % 2 else gd)
    for q in arcs(.595, 22, .5): out += put('dia', .42, *q, cr)
    for q in arcs(.40, 18): out += put('dia', .5, *q, gd)
    n = 340; F = [tri([(RX * r * cos(a), RZ * r * sin(a)) for r, a in ((.998, t - .0035), (.998, t + .0035), (1.024, t + .0035 + d), (1.024, t - .0035 + d))], -.006) for t, d in zip(np.linspace(0, TAU, n + 1)[:-1], U(-.006, .006, n))]
    return [join(out), lit(col(join(F), (.86, .80, .68)), 1).moved(mat='woolb')]


# ------------------------------------------------------------------ the wall: panelling 36.5 long, 21 high, back at z = 0
def panel():
    w = 36.5; q = lambda c, s, r=0: lit(rbox(c, s, r, 'whiteb') if r else bx(c, s, 'whiteb', skip=('-z',)), .55); out = [lit(col(bx((0, 11, .35), (w, 20, .7), 'whiteb', skip=('-z', '-y', '-x', '+x', '+y')), (.84, .82, .76)), .7), q((0, 3.0, .6), (w, 6.0, 1.2)), q((0, 6.5, .6), (w, 1.0, .9), .4), q((0, 20.4, 1.1), (w, 1.3, 2.4), .45), q((0, 19.4, .8), (w, .9, 1.4), .3)]
    out += [q((s * (w / 2 - 1.9), 12.9, .85), (3.8, 12.2, .7)) for s in (-1, 1)] + [q((0, 18.2, .85), (w, 1.8, .7)), q((0, 7.8, .85), (w, 1.8, .7))]
    return out + [lit(tube([(sx * 13.9, 13.0 + sy * 3.9, .95) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .38, 'whiteb', 5, True), .6), q((0, 13.0, .85), (25.2, 5.6, .9), .4)]


# ------------------------------------------------------------------ radiator, 77 long along X, 19 high, back at -Z
def rad():
    out = []
    for i in range(18): x = (i - 8.5) * 4.2; out += [lit(tube([(x, 5, z), (x, 16.5, z)], 1.0, 'whiteb', 7, caps=False), .5) for z in (-1.1, 1.1)] + [rbox((x, y, 0), (3.9, 3.2, 4.2), 1.1, 'whiteb') for y in (4.6, 17.2)]
    out += [rbox((s * 27.3, 1.8, 0), (2.4, 3.6, 3), .5, 'whiteb') for s in (-1, 1)] + [tube([(36, 4.6, 0), (41, 4.6, 0), (41, 0, 0)], .7, 'whiteb', 7, round_=1.5), tube([(-36, 4.6, 0), (-40, 4.6, 0), (-40, 0, 0)], .7, 'whiteb', 7, round_=1.5), lathe([(0, 1.0), (2.8, 1.2), (3.1, .9), (3.2, 0)], 'whiteb', 10, 'x', (41, 5.4, 0)), tube([(41, 4.6, 0), (41, 5.6, 0)], .8, 'goldb', 8)]
    return out


# ------------------------------------------------------------------ window: middle at x = 0, back at z = 0, glass from y = 26 to 74, 110 wide; behind it dawn over a snowy village
def flat(P, z, c, m='skyb'): return lit(col(tri([(a, -b) for a, b in P], z).moved(rot('x', PI / 2)).moved(mat=m), c), 1)
def view():
    y0, y1, w = 26., 74., 55.; sky = [(26, (1.0, .74, .52)), (36, (.98, .78, .66)), (46, (.78, .74, .84)), (58, (.48, .58, .82)), (74, (.24, .38, .68))]; P = [[(-w, y, .2), (w, y, .2)] for y, _ in sky]; p = sheet(P, 'skyb', [[c, c] for _, c in sky], up=(0, 0, 1)); p.lit = 1; out = [p]
    out += [flat([(28 + 4.4 * cos(a), 45 + 4.4 * sin(a)) for a in np.linspace(0, TAU, 25)[:-1]], .24, (1.0, .93, .76))]
    def hill(f, z, c0, c1):
        X = np.linspace(-w, w, 40); r = sheet([[(x, y0, z) for x in X], [(x, max(y0 + .1, f(x)), z) for x in X]], 'skyb', [[c0] * 40, [c1] * 40], up=(0, 0, 1)); r.lit = 1; return r
    h1, h2, h3 = lambda x: 41 + 4 * sin(x * .05 + 1) + 2 * sin(x * .13), lambda x: 36 + 3 * sin(x * .06 + 3.4) + 1.2 * sin(x * .17), lambda x: 30.5 + 2.0 * sin(x * .07 + .4) + .6 * sin(x * .3)
    out.append(hill(h1, .30, (.70, .72, .84), (.62, .66, .82)))
    def fir2(x, y, h, z, k=1.):
        r = []
        for i in range(3): b = y + h * (.12 + .26 * i); w_ = h * (.26 - .06 * i); r += [flat([(x - w_, b), (x + w_, b), (x, b + h * .42)], z + .01 * i, np.array((.07, .20, .15)) * k), flat([(x - w_ * .55, b + h * .19), (x + w_ * .1, b + h * .16), (x + w_ * .55, b + h * .19), (x, b + h * .42)], z + .01 * i + .005, (.90, .93, 1.0))]
        return r
    for x, h in zip(np.linspace(-52, 52, 22) + U(-2, 2, 22), U(4, 7.5, 22)): out += fir2(x, h1(x) - 1, h, .33, 1.5)
    out.append(hill(h2, .40, (.86, .88, .95), (.80, .84, .95)))
    def house(x, w_, h, rh, c, z, k=2):
        y = h2(x) - 1.6; r = [flat([(x - w_ / 2, y), (x + w_ / 2, y), (x + w_ / 2, y + h), (x - w_ / 2, y + h)], z, c), flat([(x - w_ / 2 - .5, y + h), (x + w_ / 2 + .5, y + h), (x + w_ / 2 - .8, y + h + rh), (x - w_ / 2 + .8, y + h + rh)], z + .01, (.96, .97, 1.0)), flat([(x + w_ * .2, y + h + rh * .5), (x + w_ * .2 + .9, y + h + rh * .5), (x + w_ * .2 + .9, y + h + rh + 1), (x + w_ * .2, y + h + rh + 1)], z + .02, (.45, .26, .22))]
        return r + [flat([(x + w_ * a - .5, y + h * .35), (x + w_ * a + .5, y + h * .35), (x + w_ * a + .5, y + h * .72), (x + w_ * a - .5, y + h * .72)], z + .02, (1, .80, .40)) for a in np.linspace(-.32, .32, k + 1)]
    for x, w_, h, rh, c in ((-44, 7, 4.2, 2.8, (.78, .55, .42)), (-33, 6, 3.8, 2.6, (.86, .78, .62)), (-24, 8, 4.8, 3.0, (.70, .42, .36)), (-6, 6.5, 4.0, 2.7, (.84, .74, .58)), (4, 7, 4.6, 2.9, (.62, .66, .72)), (38, 7.5, 4.4, 2.9, (.80, .58, .44)), (48, 6, 3.8, 2.6, (.86, .80, .66))): out += house(x, w_, h, rh, c, .44)
    y = h2(-15) - 1.6; out += [flat([(-17, y), (-13, y), (-13, y + 12), (-17, y + 12)], .45, (.80, .74, .66)), flat([(-17.6, y + 12), (-12.4, y + 12), (-15, y + 20)], .46, (.90, .93, 1.0)), flat([(-15.7, y + 7), (-14.3, y + 7), (-14.3, y + 9.6), (-15.7, y + 9.6)], .47, (1, .80, .40)), flat([(-13, y), (-8.8, y), (-8.8, y + 5), (-13, y + 5)], .445, (.76, .70, .62)), flat([(-13, y + 5), (-8.2, y + 5), (-9.4, y + 8), (-13, y + 8)], .455, (.95, .96, 1.0))]
    out.append(hill(h3, .56, (.99, .99, 1.0), (.88, .92, 1.0)))
    for x, h in ((-50, 17), (-40, 11), (-28, 8), (17, 9), (24, 14), (31, 18), (52, 13)): out += fir2(x, h3(x) - 1.2, h, .60)
    out += [flat([(-2 + r * cos(a), h3(-2) + yy + r * sin(a)) for a in np.linspace(0, TAU, 17)[:-1]], .66, (.93, .95, 1.0)) for r, yy in ((1.8, 1.2), (1.3, 3.7), (.95, 5.6))] + [flat([(-2.9, h3(-2) + 6.3), (-1.1, h3(-2) + 6.3), (-1.3, h3(-2) + 8.2), (-2.7, h3(-2) + 8.2)], .68, (.10, .10, .14)), flat([(-2, h3(-2) + 5.8), (-.2, h3(-2) + 5.5), (-2, h3(-2) + 5.4)], .69, (.98, .52, .14)), flat([(-3.0, h3(-2) + 4.6), (-1.0, h3(-2) + 4.6), (-1.0, h3(-2) + 4.95), (-3.0, h3(-2) + 4.95)], .69, (.80, .10, .14))]
    return out
def window():
    q = lambda c, s, r=.3: lit(rbox(c, s, r, 'whiteb'), .6); out = view()
    out += [q((0, y, 1.6), (116, 3.4, 3.2)) for y in (25, 75)] + [q((s * 56.4, 50, 1.6), (3.4, 53, 3.2)) for s in (-1, 1)] + [q((0, 50, 1.7), (3.6, 48, 3.0)), q((0, 62, 1.4), (110, 1.8, 2.0))] + [q((x, 50, 1.2), (1.2, 48, 1.4), .2) for x in (-28, 28)] + [q((0, 23.4, 4.6), (120, 1.9, 10.2), .5), q((0, 21.8, 2.0), (112, 1.8, 2.6), .3), q((0, 78.0, 1.4), (122, 2.8, 2.6), .5)]
    # snow lying against the panes outside
    for k, (a, b) in enumerate(((-54.6, -28.6), (-27.4, -1.8), (1.8, 27.4), (28.6, 54.6))):
        X = np.linspace(a, b, 12); out.append(lit(col(sheet([[(x, 26, .8) for x in X], [(x, 27.0 + 1.3 * abs(sin(k * 1.9 + x * .11)) + .8 * (abs(x - (a + b) / 2) / 13) ** 3, .8) for x in X]], 'skyb', up=(0, 0, 1)), (.97, .98, 1.0)), 1))
    # curtains, gathered by a cord
    for s in (-1, 1):
        P, T = [], []
        for y in np.linspace(20.5, 78.6, 12):
            g = .46 + .54 * min(1, abs(y - 43) / 26) ** 1.3; row, tr = [], []
            for u in np.linspace(0, 1, 37): f = sin(u * TAU * 5.5 + .6 * sin(y * .1)); row.append((s * (74 - u * 19 * g), y, 5.6 + 1.25 * f + .5 * sin(u * 20))); tr.append(np.array(MAT['velvetb'][0]) * (.80 + .32 * f))
            P.append(row); T.append(tr)
        out += [lit(sheet(P, 'velvetb', T, up=(0, 0, 1)), .6), lit(tube([(s * 75, 43, 5.2), (s * 71, 42.6, 7.8), (s * 66, 42.4, 7.6), (s * 63.6, 43, 5.4)], .55, 'goldb', 6), .5), lathe([(35, .1), (36, .9), (39.6, .7), (40.2, 1.0), (41, .9), (42.4, .2)], 'goldb', 9, 'y', (s * 71, 0, 8.0)), lathe([(0, 1.1), (.8, 1.9), (2.4, 1.6), (3.4, .4), (3.6, 0)], 'goldb', 12, 'x', (0, 0, 0)).moved(np.diag([s, 1., 1]), (s * 77, 79, 5.6))]
        out += [lit(tube([(s * (74 - u) + .001 * cos(t), 79 + 1.15 * cos(t), 5.6 + 1.15 * sin(t)) for t in np.linspace(0, TAU, 11)[:-1]], .22, 'goldb', 4, True), .5) for u in np.linspace(.5, 18.5, 7)]
    out += [tube([(-77, 79, 5.6), (77, 79, 5.6)], .75, 'goldb', 9)] + [q((s * 76, 78.6, 3), (1.4, 1.4, 6), .3) for s in (-1, 1)]
    # on the sill: candle arch, poinsettia, a little fir in a pot
    sill = 24.35; A = [(15 * cos(a), sill + 1.2 + 11.5 * sin(a), 5.4) for a in np.linspace(0, PI, 25)]; ar = [C_(tube(A, .62, 'plankb', 7), (.62, .40, .22)), C_(rbox((0, sill + .7, 5.4), (33, 1.4, 4.2), .35, 'plankb'), (.62, .40, .22)), C_(tube([(9.5 * cos(a), sill + 1.4 + 7.2 * sin(a), 5.4) for a in np.linspace(0, PI, 17)], .34, 'plankb', 5), (.62, .40, .22))]
    for a in np.linspace(0, PI, 7): x, y = 15 * cos(a), sill + 1.2 + 11.5 * sin(a); ar += [lathe([(-.2, .2), (.3, .85), (.6, .8)], 'goldb', 9, 'y', (x, y, 5.4)), C_(lathe([(.3, .42), (3.0, .40), (3.1, 0)], 'figb', 8, 'y', (x, y, 5.4)), CR), lit(ball((x, y + 3.75, 5.4), .5, 'glowb', 7, 6, (.8, 1.7, .8)), 1)]
    ar += [p.moved(I3 * .42, (0, sill + 1.2, 5.4)) for p in crowd()]; out += at(ar, -14, 0, 0)
    out += at(poinsettia(), 27, sill, 5.4) + [p.moved(I3 * .82, (-46, sill, 5.0)) for p in pottree()]
    return out
def crowd():      # cut-out figures inside the candle arch: a village street
    out = []
    for x, h, w in ((-14, 9, 6), (-6.5, 12, 6.5), (6, 11, 6), (13.5, 8, 6)): out += [C_(rbox((x, h / 2, 0), (w, h, 1.4), .2, 'plankb'), (.74, .52, .30)), C_(extr([(x - w / 2 - .7, h), (x + w / 2 + .7, h), (x, h + w * .62)], -.9, .9, 'figb'), (.62, .10, .10))] + [lit(col(bx((x + e * w * .24, h * .62, .75), (1.1, 1.7, .05), 'glowb'), (1, .72, .34)), 1) for e in (-1, 1)]
    return out + [C_(lathe([(0, 1.5), (4.2, .7), (4.4, 0)], 'figb', 10, 'y', (0, 0, .6)), RD), C_(ball((0, 5.1, .6), .95, 'figb', 9, 6), (.93, .72, .57)), C_(lathe([(5.4, 1.0), (5.7, 1.1), (7.6, .2), (7.7, 0)], 'figb', 9, 'y', (0, 0, .6)), RD)]
def poinsettia():
    out = [C_(lathe([(0, 2.6), (.3, 2.8), (4.6, 3.5), (4.7, 3.9), (5.8, 4.0), (5.9, 3.6), (5.4, 3.4), (5.3, 0)], 'potb', 18, 'y'), (.78, .62, .26))]; rg = np.random.default_rng(5)
    def leaf(L, w, c, c2, M, t):
        P, T = [], []
        for u in np.linspace(0, 1, 6): h = w * sin(PI * min(1, u * .94 + .04)) ** .8; y = .25 * L * sin(u * 2.4); P.append([(L * u, y + .12 * abs(j) * w, h * j) for j in (-1, 0, 1)]); T.append([c, c2, c])
        return sheet(P, 'petal', T).moved(M, t)
    for k in range(5):
        a = k * TAU / 5; bx_, bz, by = (2.6 * cos(a), 2.6 * sin(a), 9.0) if k else (0, 0, 10.8)
        for j in range(6): out.append(leaf(3.8, .95, (.10, .30, .13), (.16, .40, .18), rot('y', j * TAU / 6 + k) @ rot('z', -.25), (bx_, by - 1.4, bz)))
        for j in range(8): L = 3.6 if j % 2 else 2.6; out.append(leaf(L, .85, (.74, .04, .07), (.88, .10, .10), rot('y', -j * TAU / 8 + k * .7) @ rot('z', .10 if j % 2 else .35), (bx_, by, bz)))
        out += [ball((bx_ + .35 * cos(j * 2.1), by + .45, bz + .35 * sin(j * 2.1)), .22, 'goldb', 6, 4) for j in range(3)] + [C_(tube([(bx_ * .3, 5, bz * .3), (bx_, by, bz)], .2, 'petal', 4), (.20, .38, .16))]
    return out
def pottree():      # little fir in a pot, 19 high
    return [C_(lathe([(0, 2.4), (.3, 2.6), (4.2, 3.2), (4.3, 3.6), (5.2, 3.6), (5.2, 0)], 'potb', 16, 'y'), (.60, .28, .18))] + [p.moved(I3 * .80, (0, 4.2, 0)) for p in xmas.firlow()] + [C_(ball((2.6 * k * cos(a), y, 2.6 * k * sin(a)), .55, 'paintb', 7, 5), c) for a, y, k, c in ((.8, 8.4, 1.7, RD), (2.0, 8.6, 1.7, YE), (1.4, 11.4, 1.25, RD), (.3, 11.2, 1.2, YE), (1.9, 14, .85, RD), (.9, 14.6, .7, YE))]


# ------------------------------------------------------------------ fireplace: middle at x = 0, back at z = 0, 66 wide, 42 high, about 7 deep; the flames are a model of their own
def stocking(c, cuff, k=0):      # hangs from (0, 0, 0), 14 high, toe towards +X
    f = Field((-3.2, 6.6), (-14.4, .2), (-1.5, 1.5), .14); d = chain(f, [(0, -1.2, 0, 2.05), (0, -7.5, 0, 1.95), (.3, -11.0, 0, 2.15)], .3); d = smin(d, chain(f, [(.3, -11.3, 0, 2.1), (3.6, -12.0, 0, 1.75)], .3), .8); d = smax(d * .9, np.abs(f.Z) - 1.05 - .35 * np.exp(-((f.Y + 3) / 4) ** 2), .8); d = smax(d, f.Y + 1.2, .2) + .07 * np.sin(f.Y * 1.7 + f.X)
    c = np.array(c); p = solid(f, d, 'feltb', 460, longest=4, hard=60).tint(lambda x, y, z: np.tile(c, (len(x), 1))); p = area(p, [lambda x, y, z: x - 3.5 + .1 * y * 0], np.array(cuff) * .97); p = area(p, [lambda x, y, z: -10.6 - y, lambda x, y, z: -.35 - x], np.array(cuff) * .97)
    out = [lit(p, .5), lit(col(rbox((0, -1.0, 0), (5.2, 2.9, 3.4), 1.2, 'furb', 2), cuff), .6), C_(tube([(-1.6, .3, 0), (-1.7, 1.6, -.4), (-1.3, 1.6, -.4), (-1.4, .3, 0)], .16, 'feltb', 4), c * .8)]
    star_ = [(.95 * (1 if i % 2 == 0 else .42) * sin(i * PI / 5), -6.2 + .95 * (1 if i % 2 == 0 else .42) * cos(i * PI / 5)) for i in range(10)]; out += [lit(col(tri([(a * s_, -(y + dy)) for a, y in star_], 1.42).moved(rot('x', PI / 2)).moved(mat='furb'), cuff), 1) for dy, s_ in ((0, 1.25),)]
    return out + [[], [C_(rbox((.6, 1.4, 0), (1.8, 3.4, 1.4), .15, 'paintb', M=rot('z', .2)), YE), C_(cane([(-1.0, -.5, 0), (-1.0, 2.6, 0)] + [(-1.9 + .9 * cos(t), 2.6 + .9 * sin(t), 0) for t in np.linspace(.3, PI, 7)], .28, 8), (1, 1, 1)) if 0 else cane([(-1.0, -.5, 0), (-1.0, 2.6, 0)] + [(-1.9 + .9 * cos(t), 2.6 + .9 * sin(t), 0) for t in np.linspace(.3, PI, 7)], .28, 8)], [ball((.2, 1.2, 0), 1.2, 'peel', 10, 7), C_(rbox((-1.2, 1.2, .2), (1.4, 2.6, 1.2), .15, 'paintb', M=rot('z', -.15)), BL_)]][k]
def fireplace():
    q = lambda c, s, r=.3, m='whiteb', M=I3: lit(rbox(c, s, r, m, M=M), .5); out = []
    # brick lining, glowing at the bottom; hearth
    for i in range(11):
        for j in range(8): x = -17.6 + j * 5.0 + (2.5 if i % 2 else 0); w = 4.7; a, b = max(x - w / 2, -19), min(x + w / 2, 19); g = math.exp(-((x) / 11) ** 2) * math.exp(-i / 4.5); out.append(lit(col(bx(((a + b) / 2, 1.8 + i * 2.7, .5), (b - a, 2.4, .7), 'brickb', skip=('-z',)), np.array((.20, .10, .08)) * (.8 + .5 * ((i * 7 + j * 3) % 5) / 5) + np.array((.62, .20, .04)) * g), 1)) if b - a > .5 else None
    out += [lit(col(bx((0, 15, .12), (38, 30, .2), 'blackb', skip=('-z',)), (.05, .04, .04)), 1)]
    out += [lit(bx((s * 19.4, 15, 2.6), (.9, 30, 5.2), 'brickb', skip=('-z',)).tint(lambda x, y, z: mix((.46, .20, .10), (.16, .08, .06), step(2, 18, y))), .8) for s in (-1, 1)] + [lit(col(bx((0, 30.0, 2.6), (39, .9, 5.2), 'brickb', skip=('-z',)), (.14, .08, .06)), .7)]
    out += [lit(rbox((0, .28, 4.6), (62, .56, 9.2), .2, 'stoneb'), .7)] + [lit(col(bx((x, .57, 4.6), (.12, .02, 9), 'stoneb', skip=('-y',)), (.45, .42, .37)), 1) for x in (-20.6, -10.3, 0, 10.3, 20.6)]
    # surround
    for s in (-1, 1): out += [q((s * 25.4, 15.6, 2.8), (10.8, 30.2, 5.6)), q((s * 25.4, 2.0, 3.0), (12.2, 3.8, 6.4)), q((s * 25.4, 31.4, 3.1), (12.4, 1.8, 6.6), .5), q((s * 25.4, 16.4, 5.5), (6.8, 21.5, .8), .25)] + [lit(tube([(s * 25.4 + x, 7.6, 5.95), (s * 25.4 + x, 25.6, 5.95)], .55, 'whiteb', 6), .5) for x in (-2, 0, 2)]
    out += [q((0, 34.4, 2.8), (61.6, 6.4, 5.6)), q((0, 38.0, 3.4), (64, 1.4, 7.0), .5), q((0, 39.5, 3.8), (67, 1.7, 8.0), .5), q((0, 34.4, 5.6), (34, 4.2, .7), .25)] + [lit(ball((x, 34.4, 5.95), 1, 'whiteb', 10, 6, (1.5, 1.5, .4)), .6) for x in (-9, 0, 9)]
    # logs on andirons
    for (x, y, z, a, l, r) in ((0, 3.0, 2.4, .05, 21, 1.5), (-1, 3.0, 5.0, -.08, 19, 1.35), (1.5, 5.2, 3.6, .16, 16, 1.25)): out += [lit(lathe([(-l / 2, r * .7), (-l / 2, r), (l / 2, r * .94), (l / 2, r * .65), (l / 2, 0)], 'logb', 9, 'x').tint(lambda u, v, w: mix((.86, .28, .06), (.22, .14, .10), step(-1.2, .3, v))).moved(rot('y', a), (x, y, z)), .7), lit(col(disc(r * .8, .1, 'logb', 9, 'x', (-l / 2 - .02, 0, 0)).moved(rot('y', a), (x, y, z)), (.72, .52, .32)), .6)]
    out += [ball((U(-9, 9), 1.0, U(2, 5.4)), U(.6, 1.1), 'ember', 6, 4).tint(lambda x, y, z: mix((.5, .08, .02), (1, .42, .08), step(.6, 1.8, y))) for _ in range(26)] + [q_ for s in (-1, 1) for q_ in (tube([(s * 8, .6, 6.4), (s * 8, 5.6, 6.9), (s * 8, 6.4, 6.6)], .38, 'blackb', 6), ball((s * 8, 7.0, 6.6), .8, 'goldb', 9, 7), tube([(s * 8, 1.8, 6.4), (s * 8, 1.6, 1.4)], .35, 'blackb', 5))]
    # garland along the shelf with lights and bows
    X = np.linspace(-32, 32, 150); G = np.array([(x, 39.6 - 2.6 * abs(sin(x * PI / 21.4)), 8.2) for x in X]); out.append(lit(needles(np.repeat(G, 3, 0), RNG.normal(size=(450, 3)) + [0, .1, .5], 1.9, FIR, 2, .15), .6)); out += [lit(ball((x, 39.4 - 2.6 * abs(sin(x * PI / 21.4)), 9.4), .42, 'glowb', 7, 5), 1) for x in np.linspace(-30, 30, 17)] + [C_(ball((x, 39.0 - 2.6 * abs(sin(x * PI / 21.4)), 9.1), .75, 'paintb', 9, 6), c) for x, c in zip(np.linspace(-27, 27, 12), (RD, YE) * 6)]
    for x in (-32.1, -10.7, 10.7, 32.1): out += [p.moved(rot('x', PI / 2 - .2) @ (I3 * .72), (x * .985, 39.0, 9.0)) for p in bow(1.9, .9, 3.4, 'feltb', (.74, .06, .10))]
    for x, c, cu, k in ((-26, (.62, .06, .10), CR, 1), (-15.8, (.10, .32, .20), CR, 2), (15.8, (.16, .30, .58), CR, 1), (26, (.62, .06, .10), CR, 2)): out += at(stocking(c, cu, k), x - .8, 36.4, 8.4)
    # on the shelf: clock, candles, little firs
    y = 40.35; out += [q((0, y + .5, 3.8), (9, 1, 4.6), .2, 'plankb'), C_(extr([(-4, y + 1), (4, y + 1), (4, y + 6.5), (2.8, y + 8.6), (0, y + 9.6), (-2.8, y + 8.6), (-4, y + 6.5)], 2.2, 5.4, 'plankb'), (.50, .29, .16)), lathe([(5.4, 2.9), (5.7, 2.9), (5.7, 2.5)], 'goldb', 20, 'z', (0, y + 5.2, 0)), C_(lathe([(5.5, 2.5), (5.55, 0)], 'figb', 18, 'z', (0, y + 5.2, 0)), CR, 1), C_(bx((0, y + 6.0, 5.65), (.28, 1.8, .06), 'blackb'), (.05, .05, .05)), C_(bx((.6, y + 5.2, 5.65), (1.4, .24, .06), 'blackb'), (.05, .05, .05))] + [C_(bx((2.1 * sin(t), y + 5.2 + 2.1 * cos(t), 5.62), (.16, .16, .04), 'blackb'), (.05, .05, .05)) for t in np.arange(12) * PI / 6]
    for x, h in ((-9.5, 6), (-13, 4.4), (9.5, 4.4), (13, 6)): out += [lathe([(y, 1.4), (y + .3, 1.5), (y + .6, .5), (y + 1.4, .45), (y + 1.7, 1.2), (y + 1.9, 1.1)], 'goldb', 12, 'y', (x, 0, 4)), C_(lathe([(y + 1.7, .72), (y + 1.7 + h, .70), (y + 1.9 + h, .3)], 'figb', 10, 'y', (x, 0, 4)), CR), lit(ball((x, y + 2.9 + h, 4), .55, 'glowb', 8, 6, (.8, 1.7, .8)), 1)]
    return out + [p.moved(I3 * .62, (x, y, 3.6)) for x in (-24, 24) for p in xmas.firlow()]
def fire():      # flames round the origin, 11 high
    out = []
    for x, z, h, r, a in ((-6.5, 0, 7.5, 1.7, .1), (-3.4, .8, 10.4, 2.1, -.06), (0, 0, 12.4, 2.4, .04), (3.4, .7, 10.0, 2.0, .08), (6.6, 0, 7.0, 1.6, -.1), (-1.8, 1.6, 7.0, 1.4, .12), (1.9, 1.7, 7.6, 1.5, -.1)):
        for k, c0, c1 in ((1, (1, .30, .03), (1, .12, .02)), (.62, (1, .72, .22), (1, .42, .06))): out.append(lit(lathe([(0, r * .55 * k), (h * .14 * k, r * k), (h * .36 * k, r * .86 * k), (h * .62 * k, r * .46 * k), (h * .84 * k, r * .18 * k), (h * k, 0)], 'ember', 9, 'y', (x + a, 0, z + (.55 * r if k < 1 else 0)), angle=80).tint(lambda u, v, w, c0=c0, c1=c1, h=h * k: mix(c0, c1, step(.1 * h, .9 * h, v))), 1))
    return out


# ------------------------------------------------------------------ the tree: boughs as instances (along +X from the trunk, L long, tip .18 L lower), a dark core that casts the shadow, trunk; 74 high in the game
def bough(L, step_, size, seed):
    rg = np.random.default_rng(seed); V, N, C, SV, SC = [], [], [], [], []; path = lambda t: np.array((L * t, L * (-.38 * t + .20 * t * t), .03 * L * sin(t * 5 + seed)))
    def twig(p, d, l, t0):
        up = np.array((0, 1., 0)); d = d / np.linalg.norm(d); sd = np.cross(d, up); sd /= np.linalg.norm(sd); u = np.cross(sd, d); n = max(3, int(l / step_)); w = size * .52; k = .55 + .45 * t0; droop = lambda s: np.array((0, -.10 * l * (s / l) ** 2, 0)); e = p + d * l + droop(l)
        SV.extend([p - sd * w * .8, p + sd * w * .8, e, p - sd * w * .8, e, e]); SC.extend([np.array((.05, .16, .075)) * k] * 3); tone = np.array((.135, .37, .165)) * (1 + .22 * rg.normal()) * (.82, 1, .95 + .25 * rg.random())
        for i in range(n):
            s = (i + .5) / n * l
            for e_ in (-1, 1): b = p + d * s + droop(s); q = d * (.62 + .25 * (i == n - 1)) + sd * e_ * .78 + u * (.10 + .30 * rg.random()); q /= np.linalg.norm(q); h = size * rg.uniform(.85, 1.15) * (1 - .25 * s / l); a = d * size * .115; V.extend([b - a, b + a, b + q * h]); m = up * .9 + q * .35 + .25 * rg.normal(size=3); m /= np.linalg.norm(m); N.extend([m] * 3); c = tone * k; C.extend([c * .62, c * .62, c * (1.45 + .45 * t0)])
    t = .16
    while t < .985:
        p = path(t); T = path(t + .01) - p; T /= np.linalg.norm(T); S = np.cross(T, (0, 1, 0)); S /= np.linalg.norm(S)
        for e in (-1, 1): l = (.47 * L * (1 - t) ** .9 * min(1, .35 + t * 1.6) + .06 * L + .6) * rg.uniform(.88, 1.12); twig(p, T * .66 + S * e * .75 + np.array((0, .06, 0)), l, .35 + .65 * t)
        t += (1.75 if L > 12 else 1.5) / L
    twig(path(.5), path(.98) - path(.5), L * .56, .9)
    V, N = np.array(V), np.array(N); F = np.arange(len(V)).reshape(-1, 3); q = Part(V, F, N[F], 'pineb'); q.C = np.clip(np.array(C)[F], 0, 1); q.lit = 1
    S_ = np.array(SV)[[i for i in range(len(SV)) if i % 6 < 3]]; f = np.arange(len(S_)).reshape(-1, 3); g = Part(S_ - [0, .12, 0], f, np.tile([0., 1., 0.], (len(f), 3, 1)), 'pineb'); g.C = np.array(SC)[f]; g.lit = 1
    return [lit(tube([path(t) for t in np.linspace(0, .9, 6)], [.030 * L, .010 * L], 'barkb', 4, caps=False), .8), q, g]
RP = lambda y: 4.111 * np.interp(np.asarray(y) / 4.111, [2.4, 3.5, 17.0, 18.4], [6.6, 6.9, 1.35, .15])      # outline of the tree: radius at height y
def treecore():
    S = []
    for k in range(9):      # stepped dark cones inside the boughs: they close the gaps and throw the shadow
        y0 = 8.5 + k * 7.2; h = 11.; r0 = float(RP(y0 + 2)) * (.80 - .022 * k); r1 = float(RP(min(y0 + h, 75))) * .45; n = 18; P = [[((r1 + (r0 - r1) * q) * (1 + .10 * q * (1 if j % 2 else -1)) * cos(j / n * TAU + k), y0 + h * (1 - q), (r1 + (r0 - r1) * q) * (1 + .10 * q * (1 if j % 2 else -1)) * sin(j / n * TAU + k)) for j in range(n + 1)] for q in (0, 1)]; S.append(sheet(P, 'pined'))
    return [lit(col(join(S), (.045, .125, .065)), .8), lathe([(-1, 2.6), (6, 2.0), (30, 1.5), (72, .3)], 'barkb', 10, 'y')] + [lit(tube([(0, 70, 0), (0, 76.5, 0)], .35, 'barkb', 5), 1)]
def treeskirt():      # felt round the foot of the tree, 21 in radius, scalloped fluffy border; iron stand
    P, T, n = [], [], 97
    for r, y in ((3.2, 3.6), (5, 2.5), (9, 1.35), (14, .8), (18, .55), (20.6, .42)):
        row, tr = [], []
        for j in range(n): a = j / (n - 1) * TAU; f = sin(a * 16) * .5 + .3 * sin(a * 9 + 1); w = min(1, r / 14); row.append(((r + .7 * (r > 20) * abs(sin(a * 12))) * cos(a), y + .38 * f * w * (r < 20.5) + .1, (r + .7 * (r > 20) * abs(sin(a * 12))) * sin(a))); tr.append(np.array((.58, .05, .09)) * (.92 + .20 * f))
        P.append(row); T.append(tr)
    out = [lit(sheet(P, 'feltb', T), .55), lit(tube([((20.9 + .8 * abs(sin(a * 12))) * cos(a), .55, (20.9 + .8 * abs(sin(a * 12))) * sin(a)) for a in np.linspace(0, TAU, 97)[:-1]], .95, 'furb', 7, True), .6)]
    for k in range(12): a = (k + .5) / 12 * TAU; out += [lit(col(tri([(16.4 * cos(a) + 1.9 * s * sin(a + t), 16.4 * sin(a) + 1.9 * s * cos(a + t)) for s, t in ((1 if i % 2 == 0 else .42, i * PI / 5) for i in range(10))], 1.35).moved(mat='goldp'), (.96, .72, .26)), 1)]
    for a in np.linspace(0, TAU, 97)[:-1][::2]: pass
    return out + [C_(lathe([(2.0, 4.4), (2.6, 4.6), (5.4, 3.6), (5.8, 3.7), (6.0, 3.2), (5.6, 2.9)], 'paintb', 18, 'y'), (.10, .28, .17)), tube(ring(3.7, 5.7, 20), .22, 'goldb', 5, True)]
def bauble(k):      # radius 1 round the origin, in the instance's colour
    out = [lit(ball((0, 0, 0), 1, 'glassb', 14, 9), .9)]; R = 1.004; S = lambda b, a: (R * cos(b) * cos(a), R * sin(b), R * cos(b) * sin(a)); w = 'frostb'
    if k == 0: out += [lit(tube([S(b, a) for a in np.linspace(0, TAU, 19)[:-1]], .030, w, 3, True), 1) for b in (.32, -.32)] + [lit(tube([S(.17 * (1 if j % 2 else -1), j / 20 * TAU) for j in range(20)], .028, w, 3, True), 1)]
    if k == 1:
        for j in range(5):
            n = np.array(S(.05, j * TAU / 5)); M = align(n)
            for i in range(3): a = i * PI / 3; out.append(lit(tube([M @ (np.array((sin(s) * cos(a), cos(s), sin(s) * sin(a))) * R) for s in np.linspace(-.42, .42, 4)], .032, w, 3), 1))
    if k == 2: out += [lit(tube([S(b, a + b * .9) for b in np.linspace(-1.3, 1.3, 8)], .032, 'goldb', 3), 1) for a in np.arange(6) / 6 * TAU]
    return out + [lathe([(.93, .30), (1.0, .32), (1.22, .29), (1.26, 0)], 'goldb', 9, 'y'), tube([(.15 * cos(a), 1.38 + .15 * sin(a), 0) for a in np.linspace(0, TAU, 8)[:-1]], .04, 'goldb', 4, True)]
def hangings():      # what else hangs on the tree, at the ends of the boughs: straw stars, gingerbread hearts, candy canes, bows; a string of gold beads
    out = []; rg = np.random.default_rng(31); ga = 2.399963
    for i in range(30):
        y = 12 + 52 * (i / 29) ** 1.15; a = i * ga + .5; r = float(RP(y)) + 1.0; kind = i % 4; M = rot('y', -a + PI / 2); o = (r * cos(a), y - 1.6, r * sin(a)); s = 1.0 if y < 45 else .75; H = []
        if kind == 0:
            for j in range(4): b = j * PI / 4; H += [lit(col(bx((0, 0, .06 * j), (4.6 if j % 2 == 0 else 3.6, .34, .10), 'strawb', rot('z', b)), (.95, .80, .46)), 1)]
            H += [lit(col(disc(.45, .5, 'feltb', 8, 'z', (0, 0, .1)), RD), 1)]
        if kind == 1:
            P = [(.125 * 16 * sin(t) ** 3, .125 * (13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t))) for t in np.linspace(0, TAU, 19)[:-1]]; H += [lit(extr(P[::-1], -.25, .25, 'crust', (.52, .27, .11)), .8)] + [lit(tube([(u * .82, v * .82, e * .30) for u, v in P], .10, 'nib', 3, True), 1) for e in (1,)] + [lit(ball((0, .1, .3), .42, 'paintb', 7, 4), 1).tint(lambda x, y, z: np.tile(RD, (len(x), 1)))]
        if kind == 2: H += [lit(cane([(0, -2.4, 0), (0, 1.0, 0)] + [(-.9 + .9 * cos(t), 1.0 + .9 * sin(t), 0) for t in np.linspace(.3, PI, 7)], .30, 7), 1)]
        if kind == 3: H += [p.moved(rot('x', PI / 2) @ (I3 * .60), (0, .6, .2)) for p in bow(1.9, .9, 3.2, 'feltb', (.78, .07, .11))]
        out += [p.moved(M @ (I3 * s), o) for p in H]
    B = [];
    for t in np.linspace(0, 1, 250): y = 10 + 54 * t; a = t * 15 + PI + .25; u = (t * 15 / (TAU / 9)) % 1; B.append(ball(((float(RP(y)) + .7) * cos(a), y - 2.2 * 4 * u * (1 - u) + 1.2, (float(RP(y)) + .7) * sin(a)), .40, 'goldb', 5, 3))
    return out + [lit(join(B), 1)]
def needle(): L, w = 1.7, .13; V = [(-L / 2, 0, -w), (-L / 2, 0, w), (L / 2, .02, 0), (0, .13, 0)]; F = [[0, 1, 3], [1, 2, 3], [2, 0, 3]]; p = smooth_part(V, F, 'needb', 80); p.lit = 1; return [p if p.N[..., 1].sum() > 0 else Part(p.V, p.F[:, ::-1], -p.N, 'needb')]
def sprig():      # broken-off tip of a bough, 8 long
    P = [lit(p.moved(np.diag([1, .25, 1]) @ rot('z', .2), (-4, .5, 0)), 1) for p in bough(8., .62, 1.35, 9)]
    for p in P[1:]: p.C = np.clip(p.C * 1.7, 0, 1)      # (lies in the light, not in the shade of the tree)
    return P


# ------------------------------------------------------------------ the wooden train: along +X, wheels on y = 0 at z = +-1.75, front at +X
def wheelw(x, z, r, c=RD, w=.6):
    s = 1 if z > 0 else -1; q = [C_(lathe([(-w / 2, r * .7), (-w / 2, r * .94), (-w / 2 + .1, r), (w / 2 - .1, r), (w / 2, r * .94), (w / 2, r * .76), (w / 2 - .12, r * .70)], 'paintb', 16, 'z'), (.10, .10, .11)), C_(lathe([(w / 2 - .12, r * .72), (w / 2 - .02, r * .3), (w / 2 - .02, 0)], 'paintb', 14, 'z'), c), lathe([(w / 2 - .1, r * .26), (w / 2 + .14, r * .22), (w / 2 + .18, 0)], 'goldb', 8, 'z')]
    return [p.moved(np.diag([1., 1, s]), (x, r, z)) for p in q]
def frame(L, xs, r=1.1): return [rbox((0, 1.75, 0), (L, 1.0, 3.3), .22, 'beechb')] + [q for x in xs for z in (-1.75, 1.75) for q in wheelw(x, z, r)] + [tube([(x, r, -1.7), (x, r, 1.7)], .22, 'blackb', 5) for x in xs] + [p.moved(np.diag([s, 1., 1])) for s in (-1, 1) for p in (lathe([(L / 2 - .1, .5), (L / 2 + .35, .5), (L / 2 + .45, .4), (L / 2 + .45, 0)], 'goldb', 10, 'x', (0, 1.75, 0)),)]
def engine():
    q = lambda p, c: C_(p, c, .5); X = lambda prof, c, n=20, y=4.1, m='paintb': C_(lathe(prof, m, n, 'x', (0, y, 0), angle=35), c)
    out = [X([(-1.6, 1.85), (3.7, 1.85), (3.8, 1.75)], RD)] + frame(9.0, (3.1, 1.0), .95) + [p for z in (-1.75, 1.75) for p in wheelw(-2.6, z, 1.45)]
    out += [X([(3.7, 1.92), (3.72, 2.0), (4.7, 2.0), (4.85, 1.85), (4.9, 1.3)], (.10, .10, .11)), X([(4.88, 1.32), (4.98, 1.2), (5.05, 0)], (.10, .10, .11))] + [lathe([(x - .16, 1.86), (x - .12, 1.96), (x + .12, 1.96), (x + .16, 1.86)], 'goldb', 20, 'x', (0, 4.1, 0)) for x in (-.6, 1.6, 3.6)]
    # wreath on the front, lantern, chimney, domes
    a = np.linspace(0, TAU, 61)[:-1]; W = np.stack([np.full(60, 5.05), 4.1 + 1.1 * np.cos(a), 1.1 * np.sin(a)], 1); out += [lit(needles(np.repeat(W, 2, 0), RNG.normal(size=(120, 3)) + np.repeat(np.stack([np.full(60, .7), np.cos(a), np.sin(a)], 1), 2, 0), .55, FIR, 2, .2), .7)] + [q(ball((5.35, 4.1 + 1.1 * cos(t), 1.1 * sin(t)), .18, 'paintb', 6, 4), RD) for t in np.arange(6) * TAU / 6 + .5] + [p.moved(rot('z', -PI / 2) @ (I3 * .26), (5.3, 3.0, 0)) for p in bow(1.9, .9, 3.2, 'feltb', (.78, .07, .11))]
    out += [q(lathe([(5.6, .75), (5.9, .62), (7.4, .56), (8.1, 1.0), (8.5, 1.05), (8.55, .8), (8.0, .6)], 'paintb', 16, 'y', (2.8, 0, 0)), (.10, .10, .11)), tube([(2.8 + 1.04 * cos(t), 8.3, 1.04 * sin(t)) for t in np.linspace(0, TAU, 17)[:-1]], .12, 'goldb', 5, True), lathe([(5.7, .85), (6.4, .80), (6.9, .5), (7.1, 0)], 'goldb', 14, 'y', (.5, 0, 0)), lit(rbox((4.55, 6.35, 0), (.9, .9, .95), .2, 'blackb'), .4), lit(lathe([(5.0, .40), (5.12, .36), (5.16, 0)], 'glowb', 12, 'x', (0, 6.35, 0)), 1)]
    # cab
    f = Field((-4.9, -1.2), (2.1, 7.2), (-2.25, 2.25), .075); d = smax(f.box((-3.0, 4.6, 0), (1.65, 2.35, 2.05), .22), -np.minimum(f.box((-3.0, 5.5, 0), (.95, .80, 9), .2), smax(f.box((-3.0, 4.6, 0), (1.35, 2.1, 1.75), .1), -9 + 0 * f.X, .01)), .05)
    out += [q(solid(f, d, 'paintb', 460, longest=4), RD), q(rbox((-3.0, 7.15, 0), (4.5, .5, 5.0), .24, 'paintb', 2), YE), q(rbox((-3.0, 7.5, 0), (3.2, .4, 3.4), .19, 'paintb'), YE)] + [lit(tube([(-3.0 + x, 5.5 + y, s * 2.08) for x, y in ((-.95, -.8), (.95, -.8), (.95, .8), (-.95, .8))], .13, 'goldb', 4, True), .8) for s in (-1, 1)] + [lit(tube([(-4.5, 3.3, s * 2.1), (-1.5, 3.3, s * 2.1)], .10, 'goldb', 4), .8) for s in (-1, 1)]
    out += [q(lathe([(2.3, .75), (4.6, .85), (4.7, .3)], 'figb', 9, 'y', (-3.0, 0, 0)), BL_), q(ball((-3.0, 5.35, 0), .75, 'skinb', 10, 7), (.93, .72, .57)), q(lathe([(5.6, .80), (6.2, .78), (6.3, 0)], 'figb', 10, 'y', (-3.0, 0, 0)), (.10, .12, .20))]      # the driver
    return out + [q(rbox((4.75, 1.5, 0), (.5, 1.1, 3.7), .2, 'paintb'), RD)] + [q(tube([(4.8, 1.3, z * 1.5), (5.7, .45, z * .8)], .16, 'paintb', 5), RD) for z in (-1, -.5, 0, .5, 1)] + [lit(rbox((-.8, 1.35, s * 2.12), (4.2, .26, .16), .06, 'goldb'), .7) for s in (-1, 1)]
def gift_(c, size, a, b, ry=0.):      # small present with ribbon and bow, standing on c
    w, h, d = size; k = min(w, d); p = [C_(rbox((0, h / 2, 0), (w, h, d), .08, 'paintb'), a, .5), C_(rbox((0, h / 2 + .02, 0), (w + .06, h + .05, k * .16), .02, 'paintb'), b, .6), C_(rbox((0, h / 2 + .02, 0), (k * .16, h + .05, d + .06), .02, 'paintb'), b, .6)] + [q.moved(I3 * (k * .15), (0, h, 0)) for q in bow(1.9, 1.0, 3.2, 'feltb', b)]
    return [q.moved(rot('y', ry), c) for q in p]
def tubw(c, h=2.4):      # open box of the wagons, 7.6 x 4.4
    f = Field((-4, 4), (2.1, 2.5 + h), (-2.4, 2.4), .09); d = smax(f.box((0, 2.2 + h / 2, 0), (3.8, h / 2, 2.15), .22), -f.box((0, 2.2 + h, 0), (3.4, h - .5, 1.75), .1), .08); out = [C_(solid(f, d, 'paintb', 260, longest=7), c, .5)] + [lit(tube([(sx * 3.62, 2.2 + h, sz * 1.97) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .14, 'goldb', 5, True), .6)]
    return out + [lit(col(tri([(x + .62 * k * sin(t), -(2.2 + h * .5 + .62 * k * cos(t))) for k, t in ((1 if i % 2 == 0 else .42, i * PI / 5) for i in range(10))], 2.19).moved(rot('x', PI / 2)).moved(rot('y', 0 if s > 0 else PI)).moved(mat='paintb'), CR), 1) for x in (-2.2, 0, 2.2) for s in (-1, 1)]
def wagon(k):
    out = frame(8.0, (2.4, -2.4)) + tubw((GN, BL_, YE)[k])
    if k == 0: out += gift_((-1.9, 3.0, 0), (2.9, 3.6, 3.0), BL_, YE, .06) + gift_((1.6, 3.0, .35), (2.5, 3.0, 2.5), YE, RD, -.1) + gift_((1.5, 6.0, .3), (1.6, 1.2, 1.7), CR, RD, .4) + [cane([(3.0, 2.8, -1.2), (3.2, 6.2, -1.3)] + [(3.2 + .7 - .7 * cos(t), 6.2 + .7 * sin(t), -1.3) for t in np.linspace(.3, PI, 7)], .24, 7)]
    if k == 1: out += [q for x, y, z, r, c in ((-2.3, 4.6, -.3, 1.5, YE), (.6, 4.5, .4, 1.35, RD), (2.6, 4.2, -.5, 1.05, (.84, .86, .90)), (-.7, 6.2, .0, 1.1, GN), (1.9, 5.9, .1, .9, YE), (-.6, 4.0, -1.0, .95, (.84, .86, .90)), (-2.6, 4.0, 1.1, .8, RD)) for q in (C_(ball((0, 0, 0), r, 'foil', 14, 9), c, .5).moved(t=(x, y, z)), lathe([(r * .94, r * .28), (r * 1.18, r * .26), (r * 1.2, 0)], 'goldb', 8, 'y').moved(rot('x', x * .4) @ rot('z', z), (x, y, z)))]
    if k == 2: out += gift_((0, 3.2, 0), (5.8, 2.3, 3.2), RD, CR, 0) + gift_((-1.3, 5.5, 0), (2.4, 1.9, 2.4), GN, YE, .3) + [p.moved(I3 * .22, (1.6, 5.5, .1)) for p in tedd()]
    return out
def tedd(): return [p.moved(rot('y', PI / 2) @ (I3 * .42)) for p in toybox.teddy()]


# ------------------------------------------------------------------ station of the toy railway, 16 x 7, and the posts at the crossings
def pegman(c, hat, h=1.):      # peg doll, 3.6 high
    return [p.moved(I3 * h) for p in (C_(lathe([(0, .72), (.1, .80), (1.6, .62), (2.2, .42), (2.35, .3)], 'paintb', 12, 'y'), c, .5), C_(ball((0, 2.75, 0), .58, 'skinb', 10, 7), (.93, .74, .58), .5), C_(lathe([(3.0, .74), (3.08, .74), (3.1, .50), (3.55, .46), (3.6, 0)], 'paintb', 11, 'y'), hat, .5), ball((.50, 2.85, .20), .07, 'blackb', 5, 3), ball((.50, 2.85, -.20), .07, 'blackb', 5, 3))]
def station():
    q = lambda p, c, k=.5: C_(p, c, k); out = [lit(rbox((0, .5, 0), (16, 1.0, 7), .22, 'beechb'), .85), q(bx((0, 1.0, -3.1), (15.6, .06, .5), 'paintb', skip=('-y',)), CR, 1), q(bx((0, 1.0, 3.1), (15.6, .06, .5), 'paintb', skip=('-y',)), CR, 1)]; w, h, d, x0 = 9., 5.4, 4.4, -2.2; B = [q(rbox((0, 1 + h / 2, 0), (w, h, d), .15, 'paintb'), CREAM)]
    B += [q(extr([(-d / 2, 1 + h), (d / 2, 1 + h), (0, 1 + h + 2.6)], -w / 2 + .05, w / 2 - .05, 'paintb'), CREAM).moved(rot('y', PI / 2))]; a = math.atan2(2.6, 2.2)
    for s in (1, -1): B += [p.moved(np.diag([s, 1., 1]) @ rot('z', -a), (0, 1 + h + 2.85, 0)).moved(rot('y', PI / 2)) for p in shingles(4.3, w + 1.4, 4, 'paint', (.72, .13, .11))]
    B += [q(rbox((0, 1 + h + 2.95, 0), (w + 1.5, .45, .6), .2, 'paintb'), (.52, .08, .08))] + [q(rbox((sx * (w / 2 - .1), 1 + h / 2, sz * (d / 2 - .1)), (.5, h, .5), .08, 'paintb'), RD) for sx in (-1, 1) for sz in (-1, 1)]
    for s in (-1, 1):
        z = s * d / 2; k = [q(bx((0, 2.7, s * .06), (1.7, 3.4, .16), 'paintb'), GN), ball((.5, 2.6, s * .2), .13, 'goldb', 6, 4)] + [r for x in (-2.8, 2.8) for r in (lit(bx((x, 3.6, s * .05), (1.7, 2.0, .10), 'glowb'), 1), q(bx((x, 3.6, s * .10), (.14, 2.0, .10), 'paintb'), CR), q(bx((x, 3.6, s * .10), (1.7, .14, .10), 'paintb'), CR), q(rbox((x, 2.45, s * .16), (2.2, .28, .4), .08, 'paintb'), RD), q(rbox((x, 4.75, s * .12), (2.2, .24, .3), .08, 'paintb'), RD))]
        k += [q(lathe([(0, .78), (.2, .78), (.22, .66)], 'paintb', 16, 'z').moved(np.diag([1., 1, s])), (.10, .10, .12)).moved(t=(0, 5.2, 0)), q(lathe([(.16, .67), (.17, 0)], 'paintb', 14, 'z').moved(np.diag([1., 1, s])), CR, 1).moved(t=(0, 5.2, 0)), q(bx((0, 5.42, s * .2), (.10, .46, .03), 'blackb'), (.05, .05, .05), 1), q(bx((.17, 5.2, s * .2), (.36, .09, .03), 'blackb'), (.05, .05, .05), 1)]
        B += [p.moved(t=(0, 0, z)) for p in k]; X = np.linspace(-w / 2, w / 2, 44); G = np.stack([X, 6.62 - .28 * np.abs(np.sin(X * PI / 3)), np.full(44, s * (d / 2 + .75))], 1); B += [lit(needles(np.repeat(G, 2, 0), RNG.normal(size=(88, 3)), .55, FIR, 2, .2), .7)] + [lit(q(ball((x, 6.42 - .28 * abs(sin(x * PI / 3)), s * (d / 2 + .95)), .16, 'glowb', 5, 4), (1, .74, .36)), 1) for x in np.linspace(-4.2, 4.2, 9)]
    out += [p.moved(t=(x0, 0, -.3)) for p in B] + [q(rbox((x0 + 2.6, 9.2, -.3), (.9, 2.2, .9), .1, 'paintb'), (.60, .22, .16))]
    # sign, lamp, bench, travellers and their case
    out += [q(lathe([(1, .32), (1.2, .18), (5.4, .16)], 'paintb', 7, 'y', (x, 0, 1.7)), (.12, .13, .15)) for x in (4.3, 7.1)] + [q(rbox((5.7, 5.2, 1.7), (4.2, 1.7, .36), .12, 'paintb'), BL_)] + [lit(text('GARE', 1.5, 'cloths', (.97, .96, .92), 3.6).moved(rot('y', 0 if s > 0 else PI), (5.7, 5.2, 1.7 + s * .2)), 1) for s in (-1, 1)]
    out += [q(lathe([(1, .45), (1.25, .2), (6.0, .14), (6.1, .3)], 'paintb', 8, 'y', (3.6, 0, -2.3)), (.10, .28, .17)), lit(ball((3.6, 6.65, -2.3), .55, 'glowb', 9, 7), 1), q(lathe([(7.0, .55), (7.2, .3), (7.4, 0)], 'paintb', 9, 'y', (3.6, 0, -2.3)), (.10, .28, .17))]
    return out + at(pegman(RD, (.12, .12, .14)), 5.4, 1, -1.0, 1.0) + at(pegman(GN, (.60, .40, .20), .9), 6.9, 1, -.6, 2.4) + at(pegman(YE, RD, .62), 6.3, 1, .4, 1.7) + [q(rbox((4.2, 1.55, .4), (1.4, 1.0, .5), .1, 'paintb'), (.50, .30, .16)), tube([(3.95, 2.0, .4), (3.95, 2.25, .4), (4.45, 2.25, .4), (4.45, 2.0, .4)], .06, 'goldb', 4)] + [q(rbox((x0, 1.75, 2.7), (3.6, .22, 1.0), .08, 'paintb'), RD)] + [q(rbox((x0 + e * 1.4, 1.4, 2.7), (.25, .7, .8), .05, 'paintb'), RD) for e in (-1, 1)]
def xpost():      # crossing post; the lamp at (0, 9, 0), radius .75, is lit by the game
    st = lambda p, n: split_stripes(p, n); return [C_(lathe([(0, 1.5), (.25, 1.55), (.75, 1.2), (.85, .5)], 'paintb', 16, 'y'), GN), cane([(0, .7, 0), (0, 8.0, 0)], .42, 8, pitch=3.6)] + [lit(st(rbox((0, 0, 0), (4.4, .62, .22), .05, 'whitep'), 6), .8).moved(rot('z', s * .70), (0, 5.9, .50 + .12 * s)) for s in (-1, 1)] + [C_(lathe([(7.9, .45), (8.3, .85), (8.5, .85), (8.55, .6)], 'paintb', 12, 'y'), (.10, .10, .11)), C_(lathe([(-.55, 0), (-.55, 1.35), (-.35, 1.4), (-.30, 1.25), (-.38, 1.15), (-.38, 0)], 'paintb', 18, 'z', (0, 9, 0)), (.10, .10, .11))]


# ------------------------------------------------------------------ box lid as a jump: rises from 0 at x = -5 to 2.6 at x = 5, 17 wide, falls off over .8
def lid():
    up = lambda p: (setattr(p, 'V', p.V + np.stack([0 * p.V[:, 0], (p.V[:, 0] + 5) * .26, 0 * p.V[:, 0]], 1)), p)[1]; g, gd = (.055, .34, .20), (.93, .70, .28); out = [lit(col(rbox((0, -.18, 0), (10.0, .36, 17), .10, 'foilb'), g), .8)] + [lit(col(rbox((0, -1.05, s * 8.75), (10.1, 2.1, .34), .1, 'foilb'), g), .7) for s in (-1, 1)] + [lit(col(rbox((5.12, -.95, 0), (.34, 1.9, 17.6), .1, 'foilb'), g), .7)]
    out += [lit(bx((0, .02, 0), (10.1, .06, 2.0), 'goldp', skip=('-y',)), 1), lit(bx((.6, .03, 0), (2.0, .06, 17.2), 'goldp', skip=('-y',)), 1)] + [lit(bx((.6, -.95, s * 8.95), (2.0, 1.9, .06), 'goldp'), .9) for s in (-1, 1)] + [lit(bx((5.32, -.9, 0), (.06, 1.8, 2.0), 'goldp'), .9)]
    out += [lit(col(tri([(x + r * (1 if i % 2 == 0 else .42) * sin(i * PI / 5), z + r * (1 if i % 2 == 0 else .42) * cos(i * PI / 5)) for i in range(10)], .02).moved(mat='goldp'), gd), 1) for k, (x, z, r) in enumerate((x + (.0 if j % 2 else .9), z, .55 + .15 * ((j + i) % 2)) for i, x in enumerate((-4.2, -1.9, 2.4)) for j, z in enumerate((-7.4, -5.4, -3.4, -1.9, 1.9, 3.4, 5.4, 7.4)))]
    return [cut_base(up(p), -.02) for p in out] + [lit(col(rbox((3.9, .55, 0), (2.2, 1.1, 14.5), .15, 'paintb'), CR), .5), lit(col(bx((3.9, .55, 0), (2.26, 1.14, 1.4), 'paintb'), RD), .6)]
def wrap():      # sheet of glossy gift wrap, 17 x 12, lying on the road; its corners curl
    h = lambda x, z: .05 + .05 * wob(x, 0 * x, z, .7) + .035 * np.abs(np.sin(x * .9 + z * .35 + 1.2 * np.sin(z * .5))) + 3.4 * np.maximum(0, np.abs(x) / 8.5 + np.abs(z) / 6 - 1.62) ** 1.7; xs, zs = np.linspace(-8.5, 8.5, 35), np.linspace(-6, 6, 25); X, Z = np.meshgrid(xs, zs, indexing='ij'); Y = h(X, Z); P = np.stack([X * (1 - .012 * np.sin(Z * 2.1)), Y, Z * (1 + .015 * np.sin(X * 1.7))], -1)
    p = sheet(P, 'foilb', angle=80); p.tint(lambda x, y, z: np.array(MAT['foilb'][0])[None] * (.86 + .5 * np.clip(h(x, z) - .05, -.1, .3))[:, None]); p.lit = .9; S = []
    for i in range(8):
        for j in range(6):
            x0, z0 = -7.6 + i * 2.15, -5.1 + j * 2.0 + (1.0 if i % 2 else 0)
            if abs(z0) > 5.5: continue
            r = .62 if (i + j) % 2 else .42; a = np.arange(10) * PI / 5 + i; q = np.array([(x0 + r * (1 if k % 2 == 0 else .42) * sin(t), z0 + r * (1 if k % 2 == 0 else .42) * cos(t)) for k, t in enumerate(a)] + [(x0, z0)]); s = tri(q[:-1], 0.); s.V[:, 1] = h(s.V[:, 0], s.V[:, 2]) + .03; S.append(col(s, (.95, .73, .30)))
    s = join(S).moved(mat='goldp'); s.lit = 1; return [p, s]
def tinsel(k):      # piece of tinsel, 10 long, lying in a wave
    t = np.linspace(0, 1, 90); P = np.stack([t * 10 - 5, .55 + .30 * np.sin(t * 9 + k * 2), (1.5 + .5 * k) * np.sin(t * (5 + k) + k * 1.7)], 1); N = RNG.normal(size=(90 * 2, 3)); N[:, 1] = np.abs(N[:, 1]) * 1.1; q = needles(np.repeat(P, 2, 0), N, 1.15, [(.80, .83, .88), (.97, .98, 1.0), (.66, .70, .76), (.95, .90, .72)], 2, .10); q.mat = 'tinsb'; q.lit = 1; return [q, lit(tube(P[::9], .10, 'tinsb', 4), 1)]


# ------------------------------------------------------------------ crib: 26 x 14, front +Z; the star over it at y = 14.6 turns in the game
def figure(robe, cloak, head='hood', beard=None, crown=None, hold=None, hood=None):      # painted wooden figure, 4.8 high, faces +X
    f = Field((-1.5, 1.7), (0, 4.0), (-1.5, 1.5), .075); y = f.Y; a = np.arctan2(f.Z, f.X); r = np.hypot(f.X, f.Z); d = r - np.interp(y, [0, .3, 1.4, 2.8, 3.4, 3.7], [1.12, 1.05, .84, .70, .52, .30]) - .05 * np.sin(a * 9 + y) * np.clip((2.6 - y) / 2, 0, 1); d = smax(d * .92, np.maximum(.02 - y, y - 3.6), .1)
    out = [C_(solid(f, d, 'figb', 240, hard=60, longest=1.6), robe, .4)]; w = np.interp(y, [0, 2, 3.3], [.75, .60, .35]); X = f.X + .10; b = np.arctan2(f.Z, X); R = np.hypot(X, f.Z); s = R - np.interp(y, [0, .3, 1.4, 2.8, 3.4, 3.7], [1.34, 1.26, 1.04, .92, .72, .50]) - .06 * np.sin(b * 8 + .8 * y) * np.clip((3 - y) / 2, 0, 1); s = smax(smax(s, -(s + .22), .05), np.maximum(.04 - y, y - 3.62), .05); s = smax(s, (w - np.abs(b)) * R, .06)
    out += [C_(solid(f, s, 'figb', 320, hard=60, longest=1.6), cloak, .4), C_(ball((.08, 4.15, 0), .62, 'skinb', 12, 8, (.95, 1.08, .95)), (.93, .73, .58), .4)] + [ball((.62, 4.22, e * .20), .06, 'blackb', 5, 3) for e in (-1, 1)]
    out += [C_(tube([(.0, 3.1, e * .70), (.45, 2.35, e * .95), (.95, 2.45, e * .30)], [.30, .27, .20], 'figb', 7, round_=.2), cloak, .4) for e in (-1, 1)] + [C_(ball((1.02, 2.5, e * .16), .17, 'skinb', 6, 4), (.93, .73, .58), .5) for e in (-1, 1)]
    if head == 'hood': g = Field((-1.1, .9), (3.0, 5.1), (-1, 1), .07); q = smax(smin(g.ball((-.06, 4.2, 0), .80, (1, 1.05, .95)), g.ball((-.15, 3.4, 0), .75, (1, .8, 1.05)), .3), -g.ball((.55, 4.12, 0), .62, (1.1, 1.1, .85)), .08); out.append(C_(solid(g, q, 'figb', 200, hard=60, longest=1.2), hood or cloak, .4))
    else: out.append(C_(ball((-.10, 4.32, 0), .66, 'figb', 11, 7, (.95, 1.0, 1.02)), head, .4))
    if beard: out.append(C_(ball((.42, 3.80, 0), .42, 'figb', 9, 6, (.75, 1.15, .95)), beard, .5))
    if crown: out += [C_(lathe([(4.62, .60), (4.72, .64), (4.95, .62)], 'goldb', 12, 'y', (0, 0, 0)), (.95, .72, .28))] + [lit(ball((.62 * cos(t), 5.08, .62 * sin(t)), .13, 'goldb', 5, 4, (.7, 1.6, .7)), .7) for t in np.arange(7) * TAU / 7]
    if hold == 'staff': out += [C_(tube([(1.0, 0, .62), (1.0, 5.2, .62)] + [(1.0 + .0, 5.2 + .4 * sin(t), .62 - .4 + .4 * cos(t)) for t in np.linspace(.3, PI * 1.1, 7)], .10, 'figb', 5), (.45, .28, .15), .5)]
    if hold == 'box': out += [lit(rbox((1.35, 2.65, 0), (.62, .55, .8), .08, 'goldb'), .5)]
    return out
def beast(kind):      # stands or lies along +X
    if kind == 'sheep':
        f = Field((-1.7, 1.9), (0, 2.8), (-1.1, 1.1), .08); d = f.ball((-.1, 1.35, 0), 1, (1.35, .85, .85)) + .10 * np.sin(f.X * 7) * np.sin(f.Y * 7) * np.sin(f.Z * 7 + 1); d = smin(d, f.ball((1.05, 1.95, 0), .52), .2); out = [C_(solid(f, d, 'woolw', 420, sym=False, hard=70, longest=.9), (.94, .91, .84), .5), C_(ball((1.48, 1.85, 0), .38, 'figb', 8, 6, (1.25, .9, .85)), (.22, .18, .16), .5)]
        return out + [C_(ball((1.15, 2.05, e * .52), .22, 'figb', 6, 4, (.7, .5, 1.4)), (.22, .18, .16), .5) for e in (-1, 1)] + [C_(tube([(x, 0, z), (x, .9, z)], .15, 'figb', 5), (.22, .18, .16), .6) for x in (-.75, .65) for z in (-.38, .38)]
    ox = kind == 'ox'; f = Field((-3.2, 4.4), (0, 5.4), (-1.6, 1.6), .10); B = type('B', (), {})(); B.X, B.Y, B.Z = f.X, f.Y, np.abs(f.Z); c = (.44, .27, .16) if ox else (.50, .48, .48); pale = (.80, .68, .54) if ox else (.84, .82, .80)
    if ox: d = f.ball((-.2, 1.55, 0), 1, (2.7, 1.45, 1.35)); d = smin(d, chain(f, [(1.6, 2.2, 0, 1.05), (2.7, 3.1, 0, .82), (3.55, 2.75, 0, .52)], .3), .5); d = smin(d, chain(B, [(1.2, .55, .9, .42), (2.6, .35, .95, .30)], .2), .25); d = smin(d, chain(B, [(-1.6, .7, 1.0, .75), (-.2, .4, 1.25, .38)], .2), .3)
    else: d = f.ball((-.3, 2.75, 0), 1, (2.05, 1.05, .95)); d = smin(d, chain(f, [(1.2, 3.1, 0, .75), (2.1, 4.25, 0, .58), (3.1, 3.75, 0, .40)], .25), .4); d = smin(d, chain(B, [(1.1, 2.4, .5, .42), (1.15, 1.2, .55, .27), (1.15, .15, .55, .27)], .15), .3); d = smin(d, chain(B, [(-1.6, 2.5, .5, .52), (-1.9, 1.3, .55, .28), (-1.75, .15, .55, .27)], .15), .3)
    d = smax(d, .01 - f.Y, .05); mx, my = (3.75, 2.65) if ox else (3.25, 3.65); out = [C_(solid(f, d, 'figb', 520, hard=60, longest=2), c, .4)]; out[0] = area(out[0], [lambda x, y, z: x - mx + .25, lambda x, y, z: y - .9], pale)
    hy, hx = (3.75, 2.75) if ox else (4.7, 2.15); out += [ball((hx + .62, hy - .35, e * (.60 if ox else .42)), .10, 'blackb', 6, 4) for e in (-1, 1)]
    if ox: out += [C_(tube([(hx, hy, e * .5), (hx + .1, hy + .3, e * 1.05), (hx + .3, hy + .95, e * 1.15)], [.20, .15, .05], 'figb', 6), CR, .5) for e in (-1, 1)] + [C_(ball((hx - .1, hy - .3, e * 1.0), .3, 'figb', 7, 4, (.7, .6, 1.5)), c, .5) for e in (-1, 1)]
    else: out += [C_(ball((hx - .05, hy + .65, e * .34), .3, 'figb', 7, 6, (.6, 2.6, .55)), c, .5) for e in (-1, 1)] + [C_(tube([(1.3, 3.9, 0), (1.9, 4.75, 0), (2.3, 4.85, 0)], .16, 'figb', 5), (.18, .16, .16), .5), C_(tube([(-2.2, 3.2, 0), (-2.75, 2.4, 0), (-2.7, 1.5, 0)], [.10, .08, .22], 'figb', 5), (.18, .16, .16), .5)]
    return out
def crib():
    q = lambda c, s, r=.1, m='plankb', M=I3, k=1.: C_(rbox(c, s, r, m, M=M), np.array(MAT[m][0]) * k, .45); out = [q((0, .3, 0), (26, .6, 14), .25, 'plankb', k=.9)]
    f = Field((-12.8, 12.8), (.3, 1.5), (-6.8, 6.8), .2); d = (f.Y - .72 - .13 * wob(f.X, 0 * f.Y, f.Z, .9)) ; d = smax(d, f.look(fillet(rrect(0, 0, 12.5, 6.5, 1.5), .5), f.X, f.Z), .3); out.append(lit(cut_base(solid(f, d, 'mossb', 700, sym=False, longest=3, hard=60), .45).tint(lambda x, y, z: mix((.17, .28, .11), (.72, .57, .28), step(-.25, .45, .75 * np.exp(-(((x) / 6.5) ** 2 + ((z - .6) / 3.4) ** 2)) + .28 * wob(x, y, z, 1.3) - .1))), .6))
    # stable: posts, planks at the back, thatched gable roof, ridge along X, open to the front
    for x in (-7.2, 7.2): out += [q((x, 4.4, -5.6), (.8, 8.0, .8), .15), q((x, 4.4, -.4), (.8, 8.0, .8), .15), q((x, 8.2, -3.0), (.7, .7, 6.2), .12), q((x, 9.0, -3.0), (.6, 2.0, .6), .1)] + [q((x * .9, 7.2, -.4), (.45, 2.4, .45), .08, M=rot('z', .75 * (1 if x > 0 else -1)))]
    out += [C_(bx((0, 4.3, -5.95), (14.6, 7.8, .1), 'plankb'), (.12, .08, .05))] + [q((0, 8.2, z), (15.6, .8, .7), .12) for z in (-5.6, -.4)] + [q((-6.4 + i * 1.6, 4.4, -5.75), (1.5, 7.6, .3), .06, k=.75 + .35 * ((i * 5) % 7) / 7) for i in range(9)] + [q((sx * 7.4, 1.9 + j * 1.35, -3.6), (.28, 1.2, 4.0), .05, k=.8 + .3 * ((j * 3 + (sx > 0)) % 4) / 4) for sx in (-1, 1) for j in range(4)]
    for s in (-1, 1):
        M = rot('x', s * .62); f = Field((-9, 9), (-.2, 1.2), (-.3, 5.2), .16); d = smax(np.abs(f.Y - .42) - .42 - .06 * np.sin(f.X * 4.3 + 2 * np.sin(f.Z)) - .05 * np.sin(f.Z * 5), np.maximum(np.abs(f.X) - 8.7 - .15 * np.sin(f.Z * 6), np.maximum(-.1 - f.Z, f.Z - 4.7 - .16 * np.sin(f.X * 5.2) - .1 * np.sin(f.X * 11))), .15)
        out.append(lit(solid(f, d, 'thatchb', 480, sym=False, longest=2.6, hard=60).tint(lambda x, y, z: np.array(MAT['thatchb'][0])[None] * (.78 + .34 * (.5 + .5 * np.sin(x * 5.2 + 2 * np.sin(z))) - .25 * (np.abs((z % 1.6) - .1) < .22))[:, None]).moved(np.diag([1, 1, s]) if s > 0 else np.diag([1, 1, -1.]) @ I3).moved(M, (0, 10.6, -3.0)), .5))
    out += [C_(tube([(-8.8, 11.35, -3.0), (8.8, 11.35, -3.0)], .55, 'thatchb', 8), (.70, .53, .28), .6)] + [q((0, 12.6, -2.0), (.3, 3.0, .3), .05)]
    # manger with straw and the child
    out += [q((0, 1.55, 2.2), (3.4, .25, 1.7), .05)] + [q((0, 2.05, 2.2 + s * .95), (3.6, 1.15, .22), .05, M=rot('x', s * .35)) for s in (-1, 1)] + [q((e * 1.35, 1.2, 2.2), (.28, 1.7, 2.0), .05, M=rot('x', s * .6)) for e in (-1, 1) for s in (-1, 1)]
    S = np.stack([U(-1.7, 1.7, 90), U(2.1, 2.5, 90), 2.2 + U(-.9, .9, 90)], 1); N = RNG.normal(size=(90, 3)) * [1, .35, 1]; st = needles(S, N, .8, [(.92, .74, .36), (.84, .64, .28)], 2, .09); st.mat = 'strawb'; out += [lit(st, .9), C_(ball((0, 2.2, 2.2), 1, 'strawb', 12, 5, (1.65, .32, .95)), (.86, .68, .34), .7), C_(ball((.25, 2.65, 2.2), 1, 'figb', 12, 7, (1.05, .42, .50)), (.97, .96, .93), .6), C_(ball((-1.0, 2.85, 2.2), .46, 'skinb', 11, 7), (.95, .76, .62), .6)] + [lit(tube([(-1.25 + .0, 2.9 + .75 * cos(t), 2.2 + .75 * sin(t)) for t in np.linspace(0, TAU, 17)[:-1]], .07, 'goldb', 4, True), 1)]
    put_ = lambda P, x, z, a, s=1.: at(P, x, .75, z, a, s); wt = (.94, .92, .87); out += put_(figure(wt, (.13, .32, .68)), -3.6, 2.0, -.15, .93) + put_(figure((.50, .33, .18), (.40, .22, .12), (.24, .14, .08), beard=(.24, .14, .08), hold='staff'), 3.7, 1.5, PI + .15) + put_(beast('ox'), -5.0, -2.9, -.25, .84) + put_(beast('donkey'), 4.8, -3.0, PI + .35, .92)
    out += put_(figure((.62, .52, .36), (.30, .36, .22), 'hood', beard=(.55, .50, .46), hold='staff'), -8.4, 3.0, -.35) + put_(beast('sheep'), -6.7, 5.3, -.5) + put_(beast('sheep'), -10.6, 5.2, .5, .9) + put_(beast('sheep'), -2.9, 5.4, .9, .72)
    return out + put_(figure(CR, (.60, .07, .12), (.80, .78, .74), beard=(.86, .84, .80), crown=1, hold='box'), 7.4, 3.6, PI - .3) + put_(figure((.85, .66, .24), (.10, .36, .24), (.30, .18, .10), beard=(.30, .18, .10), crown=1, hold='box'), 9.7, 1.6, PI - .1) + put_(figure((.20, .26, .56), (.42, .18, .52), (.10, .07, .06), crown=1, hold='box'), 10.4, 4.9, PI - .45)


# ------------------------------------------------------------------ candy cane lying along X, scraps of paper, curls of ribbon, rolls of gift wrap at the wall
def ccane(): return [lit(p, .4) for p in [cane([(-5.6, .62, 0), (5.9, .62, 0)] + [(5.9 + 1.7 * sin(t), .62, 1.7 - 1.7 * cos(t)) for t in np.linspace(.18, PI, 14)] + [(5.2, .62, 3.4)], .62, 12)]]
def scrap(k):      # torn piece of gift wrap in the instance's colour, about 4.6 across
    rg = np.random.default_rng(70 + k); n = 15; a = np.linspace(0, TAU, n + 1); r = 1.9 + .45 * rg.normal(size=n + 1).clip(-1, 1); r[-1] = r[0]; h = lambda x, z: .10 + .16 * np.maximum(0, x * .5 + .3 * k - .2) ** 2 + .10 * np.sin(x * 2 + k) * np.sin(z * 1.8); P = [[(q * R * cos(t), float(h(q * R * cos(t), q * R * .8 * sin(t))), q * R * .8 * sin(t)) for t, R in zip(a, r)] for q in (0.001, .55, 1)]; p = sheet(P, 'giftw', angle=80); p.lit = 1; return [p.tint(lambda x, y, z: grey(np.where(x * x + z * z > 0, .94 + 0 * x, 1)))]
def curl():      # curl of ribbon, 7 long, in the instance's colour
    t = np.linspace(0, 1, 34); P = [[(x + s * .34, .62 - .55 * cos(b) * (1 - .3 * u), .62 * sin(b) + .5 * sin(u * 5)) for s in (-1, 1)] for u, x, b in ((u, -3.4 + 6.8 * u, u * 21) for u in t)]; p = sheet(P, 'band'); p.lit = 1; return [p]
def rolls():      # three rolls of gift wrap on the floor, along X, 44 long; back at -Z
    out = []
    for y, z, L, r, c, k in ((1.35, -1.05, 42, 1.35, RD, 0), (1.25, 1.55, 38, 1.25, (.12, .30, .58), 1), (3.45, .2, 35, 1.2, (.90, .86, .76), 2)):
        out += [C_(lathe([(-L / 2, r * .45), (-L / 2, r), (L / 2, r), (L / 2, r * .45)], 'foilb', 14, 'x', (0, y, z)), c, .5)] + [C_(lathe([(-L / 2 - .02, r * .5), (-L / 2 - .02, 0)], 'blackb', 10, 'x', (0, y, z)).moved(np.diag([s, 1., 1])), (.10, .08, .07), 1) for s in (-1, 1)]
        for i in range(int(L / 2.6)):
            for j in range(3): a = .2 + j * .85 + .42 * (i % 2); x0 = -L / 2 + 1.6 + i * 2.6; n_ = np.array((0, sin(a), cos(a))); M = align(n_); out.append(lit(col(tri([(.48 * (1 if m % 2 == 0 else .42) * sin(m * PI / 5), .48 * (1 if m % 2 == 0 else .42) * cos(m * PI / 5)) for m in range(10)], r + .03).moved(M, (x0, y, z)).moved(mat='paintb'), (.95, .73, .30) if k < 2 else RD), 1))
    return out


def big_first(f):      # parts in the order of area per triangle: the game lets only the first share of them throw a shadow (shadowShare)
    area = lambda p: np.linalg.norm(np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]), axis=1).sum(); return lambda: sorted(f(), key=lambda p: -area(p) / len(p.F))


PROPS = dict(rug=rug, panel=panel, northwall=lambda: [p.moved(t=(142.8, 0, 0)) for p in fireplace()] + window() + [p.moved(t=(0, 0, 3.8)) for p in rad()] + [p.moved(t=(-69, 0, 3.6)) for p in rolls()], fire=fire, bough1=lambda: bough(24., .80, 2.5, 1), bough2=lambda: bough(15., .60, 2.0, 2), bough3=lambda: bough(8.5, .52, 1.6, 3), tree=lambda: treecore() + [p.moved(t=(0, -2, 0)) for p in treeskirt()] + hangings(), bauble1=lambda: bauble(0), bauble2=lambda: bauble(1), needle=needle, sprig=sprig,
             engine=engine, wagon1=lambda: wagon(0), wagon2=lambda: wagon(1), wagon3=lambda: wagon(2), station=station, xpost=xpost, lid=lid, wrap=wrap, tinsel1=lambda: tinsel(0), tinsel2=lambda: tinsel(1), tinsel3=lambda: tinsel(2), crib=big_first(crib), ccane=ccane, scrap=lambda: scrap(1) + [p.moved(rot('y', .5), (1.2, 0, 2.9)) for p in curl()])
