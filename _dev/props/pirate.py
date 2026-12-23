"""Pirate Cove: galleon, kraken, islands' huts, fort and skull rock, crew, boats and sea creatures of a bath-tub pirate set. Water level or foot at y = 0; heads and bows along +X unless noted."""
from vh_lib import *
from garden import area, mix, lay, step, wob, sheet, join, paint
from gingerbread import col, facet, bx as _bx
from toybox import cap, chain, extr, top
from fouer import lit
from watchmaker import loft, slab, at
from watertable import two, cyl, lighthouse, bucket, spade, scallop
from stage import face, skull_
from dino import M_, ell, h3
from castle import courses, blocku, cb, eyes, ring_, firering, tower
import bathroom, giza, tomb, castle
cos, sin = math.cos, math.sin
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .85) if sorted(size)[1] > 2.4 else p
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing, 26 stone, 35/36 smooth wood along X / upright)
MAT.update(toy=((1, 1, 1), .32, 0, .5, 1), any=((1, 1, 1), .6, 0, .1, 0), lac=((1, 1, 1), .34, 0, .5, 0), lacd=((1, 1, 1), .34, 0, .5, 1), matt=((1, 1, 1), .92, 0, 0, 0), dye=((1, 1, 1), .8, 0, 0, 1), cloth=((1, 1, 1), .85, 0, 0, 0), wood=((.50, .32, .18), .62, 0, .15, 35), woody=((.50, .32, .18), .62, 0, .15, 36), rock=((.56, .53, .48), .9, 0, 0, 26), rockd=((1, 1, 1), .9, 0, 0, 1),
           iron=((.15, .15, .165), .45, .5, 0, 0), gold=((.95, .72, .24), .28, .65, .2, 0), dark=((.05, .045, .05), .9, 0, 0, 0), rope=((.80, .69, .50), .9, 0, 0, 0), wat=((.44, .80, .94), .08, 0, 1, 0), thatch=((.74, .58, .30), .95, 0, 0, 0), wet=((1, 1, 1), .14, 0, .9, 0), leafg=((1, 1, 1), .6, 0, .15, 0), glass=((1., .86, .48), .2, 0, .8, 0))
G0 = np.eye(3); RED, YEL, WHT, BLK, HULL, TRIM, SAIL, SKIN = h3(0xd8322a), h3(0xf2c230), (.97, .96, .93), (.075, .07, .075), np.array((.47, .29, .16)), h3(0xf2c230), np.array((.97, .93, .83)), h3(0xf2c9a0); RG = np.random.default_rng(107)
def rod(a, b, r=.06, mat='rope', c=None, n=4): p = lit(tube([tuple(a), tuple(b)], r, mat, n), 1); return p if c is None else lit(col(p, c), 1)
def emblem(s=1., c=(.95, .92, .85)):      # flat skull over crossed bones in the X-Y plane, towards +Z, 2.4 wide
    out = [col(ball((0, .35, 0), .62, 'any', 12, 7, (1, .95, .16)), c), col(cb((0, -.22, 0), (.66, .42, .16), 'any', None, .06), c)] + [col(ball((q * .24, .32, .09), .17, 'dark', 7, 4, (1, 1, .3)), BLK) for q in (-1, 1)] + [col(ball((0, .08, .09), .08, 'dark', 5, 3, (1, 1.3, .3)), BLK)]
    for q in (-1, 1):
        M = rot('z', q * .5); out.append(col(bx((0, 0, 0), (2.3, .20, .10), 'any').moved(M, (0, -.68, -.02)), c)); out += [col(ball(tuple(M @ np.array((e * 1.18, k * .11, 0)) + np.array((0, -.68, -.02))), .15, 'any', 6, 4, (1, 1, .5)), c) for e in (-1, 1) for k in (-1, 1)]
    return [lit(p.moved(np.eye(3) * s), 1) for p in out]


# ------------------------------------------------------------------ the galleon: bow +X, 24 long, waist deck at y = 4.4, quarterdeck 7.6, forecastle 6.2; masts at x = -3 and 4.5
def beam_(x): return 4.35 * (1 - max(0, (x - 2.5) / 10.2) ** 2.3) ** .72 if x > 2.5 else 4.35 - .75 * ((2.5 - x) / 14) ** 2 * 1.2
def sheer(x): return 5.1 + .0045 * (x - 1) ** 2
def hullpt(x, v, y1=None):      # v: 0 keel line under water, 1 gunwale
    y0 = -1.3; Y = sheer(x) if y1 is None else y1; y = y0 + (Y - y0) * v; k = .52 + .48 * min(1, max(0, (y + 1.3) / 4.6)) ** .55 - .035 * max(0, y - 4.8); u = max(0, (x - 4) / 8.7); return np.array((x - 2.2 * u ** 2 * (1 - min(1, max(0, (y + 1.3) / 6.4))) ** 1.2, y, beam_(x) * k))
def side(x0, x1, ya, yb, mat='wood', n=16, m=7, k=.55, c1=HULL, gap=True):      # planked wall of the hull between two heights (functions of x)
    xs = np.linspace(x0, x1, n); out = []
    for s in (-1, 1):
        for j in range(m):
            rows = []
            for e in ((0., -.07), (.08, .0), (.92, .0), (1., -.07)) if gap else ((0, 0), (1, 0)): r = []
            rows = [[(lambda p, q: (p[0], p[1], s * (p[2] + q)))(hullpt(x, ((ya(x) + (yb(x) - ya(x)) * (j + e) / m) + 1.3) / (sheer(x) + 1.3)), q) for x in xs] for e, q in ((0., -.09), (.10, 0.), (.90, 0.), (1., -.09))]
            out.append(col(face(rows, mat, 30, (0, 0, s), k), c1 * (1 + .10 * (-1) ** j) * RG.uniform(.95, 1.05)))
    return out
def deck(x0, x1, y, c=(.80, .62, .39), n=12, inset=.12):
    xs = np.linspace(x0, x1, n); w = lambda x: max(.05, hullpt(x, (y + 1.3) / (sheer(x) + 1.3))[2] - inset); out = []; zs = np.linspace(-1, 1, 11)
    p = face([[(hullpt(x, (y + 1.3) / (sheer(x) + 1.3))[0], y, w(x) * q) for x in xs] for q in zs], 'wood', 20, (0, 1, 0), .85); j = np.clip(((p.V[p.F].mean(1)[:, 2] / np.maximum(.1, np.interp(p.V[p.F].mean(1)[:, 0], xs, [w(x) for x in xs])) + 1) * 5).astype(int), 0, 9); p.C = np.repeat((np.array(c) * (1 + .09 * np.where(j % 2, 1, -1))[:, None])[:, None], 3, 1); return [p]
def trimline(f, r, x0, x1, n=18, mat='lac', c=TRIM): return [lit(col(tube([(lambda p: (p[0], p[1], s * (p[2] + .05)))(hullpt(x, (f(x) + 1.3) / (sheer(x) + 1.3))) for x in np.linspace(x0, x1, n)], r, mat, 6), c), .95) for s in (-1, 1)]
def bulk(x, y0, y1, d=1):      # planked bulkhead across, looking to d * X
    w0, w1 = hullpt(x, (y0 + 1.3) / (sheer(x) + 1.3))[2] - .1, hullpt(x, (y1 + 1.3) / (sheer(x) + 1.3))[2] - .1; n = 7; return [lit(col(cb((x, (y0 + y1) / 2, (i + .5) / n * 2 * w1 - w1), (.24, y1 - y0, 2 * w1 / n - .05), 'woody', HULL * RG.uniform(.95, 1.25), .05), HULL * RG.uniform(.95, 1.25)), .8) for i in range(n)]
def rail_(x0, x1, y, h, n):      # rail with turned posts along both sides
    out = trimline(lambda x: y + h, .14, x0, x1, 8)
    for x in np.linspace(x0 + .3, x1 - .3, n):
        for s in (-1, 1): p = hullpt(x, (y + 1.3) / (sheer(x) + 1.3)); out.append(lit(col(tube([(p[0], y - .05, s * (p[2] - .02)), (p[0], y + h, s * (p[2] + .02))], [.13, .09], 'lac', 5), TRIM * .9), .95))
    return out
def sail_(x, y0, y1, w0, w1, b=1.6, stripes=None, n=9, m=7):      # square sail hanging in front of the mast, billowing towards +X
    P = [[(x + b * sin(PI * (.12 + .82 * v)) * (1 - (2 * u - 1) ** 2 * .75), y1 + (y0 - y1) * v + .35 * v * (2 * u - 1) ** 2 * -1 + .3 * v, (2 * u - 1) * (w1 + (w0 - w1) * v)) for u in np.linspace(0, 1, n)] for v in np.linspace(0, 1, m)]; out = two(P, 'cloth', SAIL, (.05, 0, 0), 60)
    if stripes is not None:
        for p in out:
            for k in range(-2, 3, 2): area(p, [], SAIL)
        out = [functools_red(p, w0, stripes) for p in out]
    return out
def functools_red(p, w, c):
    for k in (-.66, 0, .66): p = area(p, [lambda x, y, z: z - (k - .165) * w, lambda x, y, z: (k + .165) * w - z], c)
    return p
def ship():
    y7, y6 = lambda x: 7.55 + .02 * (-5 - x), lambda x: 6.25; gun = lambda x: sheer(x); out = side(-11.4, 12.2, lambda x: -1.3, gun, n=20, m=7) + side(-11.4, -4.9, gun, lambda x: 8.1, n=6, m=3) + side(6.9, 11.9, gun, lambda x: 6.75, n=7, m=2)
    out += deck(-5, 7, 4.4) + deck(-11.3, -5, 7.55, n=5) + deck(7, 11.8, 6.2, n=6) + bulk(-4.95, 4.4, 8.0) + bulk(6.95, 4.4, 6.65, -1)
    # inner side of the bulwark, gilt wales, waterline
    for s in (-1, 1): out.append(col(face([[(lambda p: (p[0], y, s * (p[2] - .22)))(hullpt(x, (min(y, sheer(x)) + 1.3) / (sheer(x) + 1.3))) for x in np.linspace(-5, 7, 8)] for y in (4.35, 5.05)], 'wood', 30, (0, 0, -s), .8), HULL * 1.15))
    out += trimline(lambda x: sheer(x) + .05, .22, -11.4, 12.2, 20) + trimline(lambda x: 1.9 + .0045 * (x - 1) ** 2, .14, -11.4, 11.6, 18, c=RED) + trimline(lambda x: 8.1, .18, -11.4, -4.9, 5) + trimline(lambda x: 6.8, .16, 6.9, 11.9, 6) + rail_(-11.2, -5.1, 8.1, .9, 6)
    # stem, keel and gilt figurehead under the bowsprit
    out += [lit(col(tube([(9.4, -1.3, 0), (11.0, 1.2, 0), (12.3, 4.0, 0), (12.9, 6.0, 0)], [.35, .36, .36, .30], 'wood', 8), HULL * .75), .8), lit(col(tube([(4.3, 5.6, 0), (9.5, 6.75, 0), (17.6, 9.6, 0)], [.45, .42, .20], 'wood', 9), (.55, .36, .20)), .9)]
    out += [lit(lathe([(-.2, .2), (.3, .62), (1.1, .52), (1.7, .30), (1.9, .34), (2.0, 0)], 'gold', 10, 'y').moved(rot('z', -.85), (12.4, 4.2, 0)), .95), lit(ball((14.3, 5.75, 0), .48, 'gold', 10, 7), 1), lit(tube([(13.6, 5.2, .3), (13.1, 5.5, .8), (12.4, 5.0, .75)], .13, 'gold', 5), 1), lit(tube([(13.6, 5.2, -.3), (13.1, 5.5, -.8), (12.4, 5.0, -.75)], .13, 'gold', 5), 1)]
    # stern: transom with lit windows, carved frame, rudder, lantern arm
    a = hullpt(-11.4, 1)[2]; ys = [-1.2, 1.5, 3.5, sheer(-11.4), 8.1]; T_ = [[(-11.45 - .05 * j, y, hullpt(-11.4, (y + 1.3) / (sheer(-11.4) + 1.3))[2] * q) for q in np.linspace(-1, 1, 6)] for j, y in enumerate(ys)]; out.append(col(face(T_, 'wood', 30, (-1, 0, 0), .7), HULL * .95))
    for z in (-2.4, -.8, .8, 2.4): out += [lit(cb((-11.72, 6.6, z), (.18, 1.7, 1.25), 'lac', TRIM, .05), 1), lit(cb((-11.84, 6.6, z), (.12, 1.35, .92), 'glass', None, .03), 1), lit(bx((-11.92, 6.6, z), (.06, 1.35, .10), 'lac'), 1), lit(bx((-11.92, 6.6, z), (.06, .10, .92), 'lac'), 1)]; out[-1], out[-2] = col(out[-1], TRIM), col(out[-2], TRIM)
    out += [lit(cb((-11.75, y, 0), (.3, .32, 2 * a + .1), 'lac', TRIM, .06), 1) for y in (5.4, 7.85)] + [lit(cb((-11.9, .8, 0), (.7, 4.2, .35), 'woody', HULL * .75, .08), .8), lit(tube([(-11.2, 8.3, 0), (-11.35, 9.9, 0), (-11.2, 10.2, 0)], .10, 'iron', 6), 1), lit(lathe([(10.05, .25), (10.15, .55), (10.25, .55)], 'iron', 8, 'y', (-11.2, 0, 0)), 1), lit(lathe([(11.55, .6), (11.75, .5), (12.1, .1), (12.2, 0)], 'iron', 8, 'y', (-11.2, 0, 0)), 1)]
    # guns with red port lids
    for x in (-5, 0, 5):
        for s in (-1, 1): w = hullpt(x, (3.4 + 1.3) / (sheer(x) + 1.3))[2]; out += [lit(cb((x, 3.45, s * (w + .02)), (1.5, 1.35, .2), 'dark', None, .04), .9), lit(cb((x, 4.45, s * (w + .55)), (1.6, .16, 1.2), 'lac', RED, .05, rot('x', -s * .35)), .95), lit(lathe([(-.4, .48), (1.0, .42), (1.05, .54), (1.3, .54), (1.35, .42), (1.35, .26), (.7, .22), (.7, 0)], 'iron', 12, 'z', (0, 0, 0), 40).moved(np.eye(3) if s > 0 else rot('y', PI), (x, 3.45, s * w)), .85)]
    # masts, yards, sails
    for x, h, w in ((-3, 20., 5.2), (4.5, 17., 4.7)):
        t = 4.4 + h; out += [lit(col(tube([(x, 3.6, 0), (x, t, 0)], [.52, .30], 'woody', 10), (.60, .40, .23)), .85)] + [lit(lathe([(y, .52), (y, .60), (y + .35, .60), (y + .35, .50)], 'rope', 10, 'y', (x, 0, 0)), .9) for y in (5.6, 5.4 + h * .3)]
        yy = (4.4 + h * .60, 4.4 + h * .93); out += [lit(col(tube([(x + .55, y, -q), (x + .55, y, 0), (x + .55, y, q)], [.14, .26, .14], 'any', 7), (.55, .36, .20)), .95) for y, q in ((yy[0], w + .5), (yy[1], w * .74 + .4))]
        out += sail_(x + .75, 4.4 + h * .22, yy[0] - .15, w, w * .92, 1.7, RED * 1.02 if x > 0 else None) + sail_(x + .7, yy[0] + .55, yy[1] - .15, w * .84, w * .70, 1.1, None if x > 0 else None)
        for s in (-1, 1):      # shrouds with ratlines
            f = [np.array((x + d, sheer(x) + .1, s * (hullpt(x + d, 1)[2] + .1))) for d in (-1.3, 0, 1.3)]; g = np.array((x, 4.4 + h * .72, s * .3)); out += [rod(p, g, .055, 'rope', (.24, .17, .11), 3) for p in f]
            for k in np.linspace(.08, .70, 7): a_, b_ = f[0] + (g - f[0]) * k, f[2] + (g - f[2]) * k; out.append(rod(a_, b_, .04, 'rope', (.30, .22, .15), 3))
    e = [p.moved(rot('y', PI / 2 - .0) * 1.65, (-3 + 2.62, 11.6, 0)) for p in emblem(1., (.12, .10, .10))]; out += e
    # crow's nest, flagstaff with the black flag, stays
    out += [lit(lathe([(21.3, .4), (21.35, 1.15), (22.7, 1.50), (22.8, 1.55), (22.8, 1.38), (21.6, 1.05), (21.55, 0)], 'woody', 14, 'y', (-3, 0, 0), 30), .85), rod((-3, 21, -1.25), (-3, 27.4, -1.25), .11, 'woody', (.55, .36, .20), 6), lit(ball((-3, 27.5, -1.25), .22, 'gold', 7, 5), 1)]
    fl = [[(-2.9 + 3.9 * u, 27.1 - 2.6 * v, -1.25 + .32 * sin(u * 5 + v * .5) * (.2 + u)) for u in np.linspace(0, 1, 9)] for v in np.linspace(0, 1, 5)]; out += two(fl, 'cloth', BLK, (0, 0, .03), 60) + [lit(p.moved(np.eye(3) * .8 if q > 0 else np.diag((-1., 1., -1.)) * .8, (-1.0, 25.95, -1.15 + q * .30)), 1) for q in (1, -1) for p in emblem()]
    for a_, b_ in (((-3, 24.2, 0), (4.5, 21.2, 0)), ((4.5, 21.2, 0), (17.3, 9.6, 0)), ((-3, 24.2, 0), (-11.3, 9.1, 0)), ((4.5, 14, 0), (12.2, 7.9, 0))): out.append(rod(a_, b_, .06, 'rope', (.24, .17, .11), 4))
    jib = [[tuple(np.array((5.6 + (16.2 - 5.6) * u * 1.0, 19.6 - (19.6 - 10.0) * u, 0)) * (1 - v) + np.array((7.6 + 3.4 * u, 9.6 - .7 * u, 0)) * v + np.array((0, 0, 1.0 * sin(PI * u) * sin(PI * v)))) for u in np.linspace(.06, .97, 8)] for v in np.linspace(0, 1, 5)]; out += two(jib, 'cloth', SAIL * .97, (0, 0, .04), 60)
    # deck gear: wheel, hatch, barrels, ladder, door; anchor on the bow
    out += [lit(p.moved(rot('y', PI / 2), (-6.4, 9.0, 0)), 1) for p in [lit(col(tube([(.72 * cos(a), .72 * sin(a), 0) for a in np.arange(14) / 14 * TAU], .10, 'wood', 5, closed=True), (.62, .40, .22)), 1)] + [rod((1.02 * cos(a), 1.02 * sin(a), 0), (-1.02 * cos(a), -1.02 * sin(a), 0), .06, 'wood', (.62, .40, .22), 4) for a in np.arange(4) / 4 * PI]] + [lit(cb((-6.75, 8.2, 0), (.35, 1.5, .5), 'woody', HULL * 1.2, .06), .9)]
    out += [lit(cb((1.2, 4.55, 0), (2.6, .35, 3.0), 'wood', HULL * 1.1, .08), .9)] + [lit(bx((1.2, 4.75, z), (2.3, .1, .22), 'dark'), 1) for z in (-1.0, -.35, .35, 1.0)] + [lit(cb((-4.75, 5.7, 0), (.25, 2.4, 1.5), 'woody', HULL * .8, .06), .95), lit(ball((-4.58, 5.6, .45), .12, 'gold', 6, 4), 1)]
    for s in (-1, 1): z = s * (hullpt(8, .62)[2] + .25); out += [rod((8.6, 5.1, z), (8.6, 1.6, z), .15, 'iron', None, 6), lit(tube([(7.3, 2.5, z), (7.7, 1.75, z), (8.6, 1.35, z), (9.5, 1.75, z), (9.9, 2.5, z)], [.06, .17, .2, .17, .06], 'iron', 6), 1), rod((7.9, 4.6, z), (9.3, 4.6, z), .13, 'wood', (.4, .26, .15), 5)]
    return out


# ------------------------------------------------------------------ kraken: head looks along +Z, water at y = 0; tentacle rises from the origin and curls towards +X
P1, P2, PK = h3(0x8a3fa0), h3(0x5c2478), h3(0xf2a7c8)
def kraken():
    f = Field((-7.6, 7.6), (-.6, 12.2), (-9.2, 7.4), .24); m = M_(f, 'x'); d = ell(f, (0, 2.6, .2), (5.6, 3.9, 5.2)); d = smin(d, ell(f, (0, 6.6, -2.8), (4.6, 5.0, 4.6)), 1.6); d = smin(d, chain(m, [(1.3, 6.5, 3.2, .75), (2.9, 7.1, 3.4, .80), (4.4, 6.2, 2.4, .5)], .6), .6)
    for a in (.35, .95, 1.6, 2.3): c, s = sin(a), cos(a); d = smin(d, chain(m, [(3.6 * c, 1.5, 3.6 * s, 1.35), (5.6 * c, .35, 5.6 * s, .95), (6.6 * c, .55, 6.5 * s, .55), (6.9 * c, 1.2, 6.9 * s, .28)], .6), .7)
    d = np.maximum(d, -.5 - f.Y); out = [solid(f, d, 'lac', 2300, sym=False, longest=2.6, hard=60).tint(lambda x, y, z: lay(lay(mix(P1 * .92, P1 * 1.14, .5 + .5 * wob(x, y, z, .5)), P2, .8 * step(.42, .55, wob(x, y, z, .95)) * step(4.5, 6.5, y)), PK, .75 * step(1.3, .2, y)))]
    for s in (-1, 1): out += [lit(col(ball((s * 2.75, 4.7, 4.3), 1.65, 'wet', 18, 12, (1, 1.05, .8)), (1., .87, .27)), 1), lit(col(ball((s * 2.65, 4.75, 5.32), .86, 'wet', 10, 7, (1.25, .62, .40)), (.05, .04, .05)), 1), lit(col(ball((s * 2.35, 5.25, 5.62), .20, 'wet', 6, 4), (1, 1, 1)), 1), lit(col(tube([(s * (2.75 + 1.72 * cos(a)), 4.7 + 1.78 * sin(a), 4.55 - .5 * abs(sin(a - .5)) * 0) for a in np.linspace(.25, PI - .25, 9)], [.12, .3, .42, .48, .5, .48, .42, .3, .12], 'lac', 8), P1 * .85), .95)]
    out += [lit(col(ball((x, y, z), r, 'lac', 8, 5, (1, 1, 1)), PK), .95) for x, y, z, r in ((-2.4, 10.3, -1.3, .55), (1.2, 11.2, -1.0, .62), (2.9, 9.6, -.6, .42), (-.6, 9.5, 1.1, .40), (-3.6, 8.1, -.5, .45))]
    return out + [lit(col(tube([(-1.5, 2.5, 5.25), (-.6, 2.1, 5.45), (.6, 2.1, 5.45), (1.5, 2.5, 5.25)], .13, 'lac', 6), P2 * .7), 1)]
def tentacle():
    K = 22; k = np.linspace(-.18, 1.22, K); px = lambda q: np.sin(max(0, q) * 2.4) * 3.4 * max(0, q) if q < 1 else 2.296 + 2.2 * (1 - cos((q - 1) * 6.5)) * .35 + 1.3 * sin((q - 1) * 7.5); py = lambda q: .4 + 11.2 * q - 2.6 * q * abs(q) if q < 1 else 9.0 + 1.0 * sin((q - 1) * 9) - 5.2 * (q - 1); P = np.array([(px(q), py(q), 0.) for q in k]); r = np.interp(k, [-.18, 0, 1, 1.22], [2.35, 2.15, .72, .22])
    p = tube([tuple(q) for q in P], list(r), 'lac', 14); out = [lit(p.tint(lambda x, y, z: lay(lay(mix(P1 * .92, P1 * 1.14, .5 + .5 * wob(x, y, z, .8)), P2, .8 * step(.40, .55, wob(x, y, z, 1.4))), PK, .0 * x)), .55)]
    for i in range(2, K - 2):
        t = P[i + 1] - P[i - 1]; t /= np.linalg.norm(t); n = np.array((t[1], -t[0], 0.))
        for s in (-1, 1): e = n * cos(.52) + np.array((0, 0, s * sin(.52))); c = P[i] + e * r[i] * .97; a = r[i] * .27; u = np.cross(t, e); M = np.stack([t, e, np.cross(t, e)], 1); q = lathe([(-.1, a * .9), (.10, a), (.17, a * .85), (.08, a * .45), (.05, 0)], 'lac', 8, 'y', angle=50).moved(M if np.linalg.det(M) > 0 else np.stack([-t, e, np.cross(-t, e)], 1), tuple(c)); out.append(lit(col(q, PK * (1.0 if (i + (s > 0)) % 2 else .94)), .95))
    return out
SG, SG2, SB = h3(0x2fa86a), h3(0x1b7a50), h3(0xf0e39a)
def hump(i):      # one loop of the sea serpent
    R, r = 2.6 - .3 * i, .95 - .12 * i; a = np.linspace(-.35, PI + .35, 17); p = tube([(R * cos(q), R * sin(q), 0) for q in a], r, 'lac', 12); g = SG * (1 if i % 2 == 0 else 1.12); p.tint(lambda x, y, z: lay(lay(np.tile(g, (len(x), 1)), SG2, .85 * step(.2, .5, np.sin(np.arctan2(y, x) * 9))), SB, 1. * (np.hypot(x, y) < R - r * .55))); out = [lit(p, .6)]
    for q in np.linspace(.5, PI - .5, 6 - i // 2): h = r * 1.0; out.append(lit(col(extr([(-.42 * h, -.3 * h), (.42 * h, -.3 * h), (.05 * h, .95 * h)], -.10, .10, 'lac').moved(rot('z', q - PI / 2), ((R + r * .85) * cos(q), (R + r * .85) * sin(q), 0)), h3(0xf28a2e)), .95))
    return out
def serphead():      # neck from the water, face to -X
    f = Field((-3.6, 2.2), (-1.2, 7.0), (-1.7, 1.7), .1); m = M_(f); d = chain(f, [(.5, -1.0, 0, 1.0), (.55, 1.4, 0, .95), (.2, 3.2, 0, .86), (-.3, 4.5, 0, .9)], .5); hd = smin(ell(f, (-.8, 4.85, 0), (1.3, .95, 1.0)), f.box((-2.1, 4.55, 0), (1.05, .42, .66), .32), .4); hd = smax(hd, -f.box((-2.4, 4.30, 0), (1.2, .055, 2), .02), .06); d = smin(d, hd, .4); d = smin(d, m_nos(m), .12); d = np.maximum(d, -1.1 - f.Y)
    out = [solid(f, d, 'lac', 1000, sym=False, longest=1.4, hard=60).tint(lambda x, y, z: lay(lay(np.tile(SG, (len(x), 1)), SG2, .85 * step(.2, .5, np.sin(y * 4.2)) * (y < 3.9)), SB, 1. * ((x < -.12 - .0 * y) * (y < 3.9) + (y < 4.28) * (x < -1.0) > 0)))]
    for i, (x, y) in enumerate(((1.35, .6), (1.42, 1.8), (1.05, 3.0), (.7, 4.1), (.3, 5.2))): h = .95 + .1 * i; out.append(lit(col(extr([(-.42 * h, -.3 * h), (.42 * h, -.3 * h), (.05 * h, .95 * h)], -.10, .10, 'lac').moved(rot('z', -PI / 2 + .13 * i * 1.5), (x, y, 0)), h3(0xf28a2e)), .95))
    for s in (-1, 1): out += [lit(col(ball((-1.35, 5.45, s * .72), .34, 'wet', 9, 6, (1, 1, .7)), YEL), 1), lit(col(ball((-1.52, 5.50, s * .92), .15, 'wet', 6, 4, (.8, 1.2, .5)), (.04, .04, .04)), 1), lit(col(extr([(0, -.35), (1.4, .25), (.9, .75), (.2, .55)], -.06, .06, 'lac').moved(rot('y', -s * .55), (-.2, 5.0, s * .85)), h3(0xf28a2e)), .95)] + [lit(col(lathe([(0, .10), (.3, 0)], 'lac', 5, 'y').moved(rot('x', PI), (-2.9 + .5 * i, 4.36, s * .52)), WHT), 1) for i in range(3)]
    return out
def m_nos(m): return np.sqrt((m.X + 2.9) ** 2 + (m.Y - 4.92) ** 2 + (m.Z - .30) ** 2) - .2


# ------------------------------------------------------------------ islands
def skullrock():      # 19 wide, 17 high, looks towards +Z; ledge pool on the right with a waterfall into the sea
    f = Field((-13, 13.5), (-1.6, 17.6), (-9.6, 10.2), .3); m = M_(f, 'x'); d = ell(f, (0, 9.4, -.4), (8.6, 7.6, 7.8)); d = smin(d, f.box((0, 4.2, 2.4), (4.4, 2.6, 3.8), 1.4), 1.2); d = smin(d, chain(m, [(2.0, 14.0, 6.0, .7), (4.4, 14.0, 5.0, .95), (6.6, 12.2, 3.4, .8)], .6), .9); d = smin(d, m_e(m, (5.4, 8.6, 4.4), (1.8, 1.3, 1.9)), .8)
    d = smax(d, -m_e(m, (3.25, 11.6, 7.4), (2.35, 2.15, 3.6)), .35); d = smax(d, -np.maximum(np.abs(f.X) - .22 - .95 * np.clip((9.9 - f.Y) / 2.2, 0, 1), np.maximum(np.abs(f.Y - 8.9) - 1.15, 5.4 - f.Z)), .25); d = smax(d, -np.maximum(np.maximum(np.abs(f.X) - 3.6, np.abs(f.Y - 3.0) - .62), 3.6 - f.Z), .25)
    d = smin(d, ell(f, (-7.6, 1.6, -3), (5.2, 4.2, 5.6)), .9); d = smin(d, ell(f, (8.6, 1.4, -1.6), (4.6, 4.4, 5.0)), .9); d = smax(d, -ell(f, (9.3, 6.1, .2), (2.3, 1.2, 2.3)), .2); d = d + .20 * wob(f.X, f.Y, f.Z, .9) + .10 * wob(f.X, f.Y, f.Z, 2.3); d = np.maximum(d, -1.4 - f.Y); g = np.array((.60, .57, .52))
    hole = lambda x, y, z: np.maximum((np.sqrt(((np.abs(x) - 3.25) / 2.5) ** 2 + ((y - 11.6) / 2.3) ** 2) < 1) * (z > 1) * step(7.0, 5.9, z), np.maximum((np.abs(x) < 1.0) * (np.abs(y - 8.9) < 1.1) * (z < 6.9) * (z > 4), (np.abs(x) < 3.5) * (np.abs(y - 3.0) < .55) * (z < 5.4) * (z > 3)))
    out = [solid(f, d, 'rock', 3400, sym=False, longest=2.6, hard=45).tint(lambda x, y, z: lay(lay(lay(np.tile(g, (len(x), 1)) * (1 + .10 * wob(x, y, z, .7))[:, None], (.36, .50, .22), .75 * step(.1, .6, wob(x, y, z, .55)) * step(13.5, 16, y)), (.34, .40, .30), .6 * step(1.2, -.4, y)), (.085, .075, .07), .96 * hole(x, y, z)))]
    for i in range(6): x = -2.75 + i * 1.1; out += [lit(cb((x, 4.35, 5.95 - .06 * x * x), (.92, 1.7, .8), 'any', np.array((.93, .89, .78)) * (1 - .05 * (i % 2)), .16), .9), lit(cb((x, 1.85, 5.9 - .06 * x * x), (.88, 1.25, .75), 'any', np.array((.90, .86, .75)) * (1 - .05 * (i % 2)), .16), .85)]
    W = [(9.4, 5.55, 1.2), (10.0, 5.6, 2.9), (10.6, 4.9, 4.1), (10.9, 3.0, 4.8), (11.0, .8, 5.2), (11.1, -1.4, 5.4)]; out.append(col(face([[(p[0] + q * (1.25 + .12 * i) + .1 * sin(q * 9), p[1] + .12 * cos(q * 7), p[2] + .25 * (1 - q * q)) for q in np.linspace(-1, 1, 7)] for i, p in enumerate(W)], 'wat', 60, (0, .5, 1), .9), (.62, .88, .97))); out += [lit(disc(2.25, .1, 'wat', 18, 'y', (9.3, 5.55, .2)), .9)]
    return out + [lit(col(ball((11.1 + 1.5 * cos(a), -.9, 5.7 + 1.0 * sin(a)), .5, 'lac', 7, 4, (1, .7, 1)), (.97, .99, 1)), 1) for a in np.arange(7) / 7 * TAU]
def m_e(m, c, r): return (np.sqrt(((m.X - c[0]) / r[0]) ** 2 + ((m.Y - c[1]) / r[1]) ** 2 + ((m.Z - c[2]) / r[2]) ** 2) - 1) * min(r)
def chest():      # open treasure chest, 4.4 x 3 x 2.3, front +Z, lid thrown back, gold spilling over
    W = (.50, .30, .16); out = []
    for z in (-1.4, 1.4): out += [lit(cb((0, .42 + i * .72, z), (4.4, .68, .24), 'wood', np.array(W) * (1 + .08 * (i - 1)), .05), .8) for i in range(3)]
    out += [lit(cb((x, 1.14, 0), (.24, 2.12, 2.6), 'wood', W, .05), .8) for x in (-2.08, 2.08)] + [lit(cb((x, 1.15, z), (.42, 2.34, .32), 'gold', None, .05), .95) for x in (-1.9, 0, 1.9) for z in (-1.42, 1.42)] + [lit(cb((0, 1.75, 1.62), (.9, .9, .22), 'gold', None, .06), 1), lit(cb((0, 1.7, 1.75), (.16, .36, .05), 'dark', None, .02), 1)]
    M = rot('x', -1.15); n = 7; A = np.linspace(0, PI, n + 1); piv = np.array((0, 2.25, -1.5))
    for a, b in zip(A, A[1:]): c = (a + b) / 2; out.append(lit(cb((0, 0, 0), (4.4, .22, 1.5 * PI / n + .03), 'wood', np.array(W) * (1 + .09 * (-1) ** int(c * 9)), .05).moved(M @ rot('x', 0) @ rot('x', PI / 2 - c), tuple(M @ np.array((0, 1.05 * sin(c), 1.5 - 1.5 * cos(c))) + piv)), .8))
    for x in (-1.9, 0, 1.9): out.append(lit(tube([tuple(M @ np.array((x, 1.17 * sin(c), 1.5 - 1.62 * cos(c))) + piv) for c in np.linspace(0, PI, 9)], .15, 'gold', 5), .95))
    out += [lit(p.moved(np.eye(3) * 1.15, (0, 1.75, 0)), .95) for p in tomb.coins(34)]
    return out
def coin(): return [lathe([(-.06, 0), (-.06, .42), (-.03, .45), (.03, .45), (.06, .42), (.06, .34), (.035, .32), (.035, 0)], 'gold', 10, 'y', angle=30)]
def hut():      # round beach hut of bamboo with a thatched roof, door +Z, 9.5 high
    n = 30; out = [lit(col(tube([(4.05 * cos(a), -.8, 4.05 * sin(a)), (4.05 * cos(a), 4.3, 4.05 * sin(a))], .43, 'any', 6), np.array((.82, .66, .38)) * RG.uniform(.86, 1.1)), .7) for a in (np.arange(n) + .5) / n * TAU if abs(((a - PI / 2) + PI) % TAU - PI) > .30] + [lit(tube([(4.35 * cos(a), y, 4.35 * sin(a)) for a in np.linspace(PI / 2 + .33, PI / 2 - .33 + TAU, 26)], .13, 'rope', 5), .9) for y in (.7, 3.5)]
    out += [lit(cb((0, 1.7, 3.85), (2.3, 4.0, .3), 'dark', None, .05), .9), lit(cb((.62, 1.6, 4.35), (1.3, 3.4, .18), 'woody', (.45, .28, .16), .05, rot('y', -.5)), .9)] + [lit(cb((s * 1.32, 1.8, 4.05), (.35, 4.2, .4), 'woody', (.42, .27, .16), .07), .85) for s in (-1, 1)] + [lit(cb((0, 3.95, 4.1), (3.1, .4, .5), 'wood', (.42, .27, .16), .07), .85)]
    for y0, r0, y1, r1 in ((3.7, 6.0, 6.0, 3.9), (5.4, 4.7, 7.5, 2.6), (6.9, 3.2, 9.0, .9)):      # layers of straw with a ragged edge
        m = 30; rows = [[(r * cos(a), y - .42 * (j == 0) * (i % 2) * 1., r * sin(a)) for i, a in enumerate(np.linspace(0, TAU, m + 1))] for j, (r, y) in enumerate(((r0, y0), ((r0 + r1) / 2 + .15, (y0 + y1) / 2 + .1), (r1, y1)))]; p = grid_part(rows, 'thatch', 25); t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])[:, 1].sum(); p = p if nn > 0 else grid_part(rows, 'thatch', 25, True); C = p.V[p.F].mean(1); i = np.floor((np.arctan2(C[:, 2], C[:, 0]) / TAU % 1) * m).astype(int) % m; kk = RG.uniform(.80, 1.12, m); p.C = np.repeat((np.array((.80, .63, .33)) * kk[i][:, None])[:, None], 3, 1); out.append(lit(p, .75))
        b = [[(r * cos(a), y, r * sin(a)) for a in np.linspace(0, TAU, 19)] for r, y in ((r0 - .1, y0 - .1), (r1 * .6, y0 + .3))]; out.append(lit(col(face(b, 'thatch', 30, (0, -1, 0)), (.40, .30, .15)), .6))
    return out + [lit(tube([(0, 8.6, 0), (0, 10.2, 0)], [.7, .15], 'thatch', 8), .9), lit(lathe([(9.0, .72), (9.0, .84), (9.3, .80), (9.3, .6)], 'rope', 10, 'y'), 1)] + [lit(p, .95) for p in skull_(0, 4.25, 4.35, .45)]
def jetty():      # along +Z, 12.6 long, planks at y = 1.4, posts with rope
    out = [lit(cb((.12 * sin(i * 2.3), 1.4 + .03 * sin(i * 1.7), i * .92 - .4), (4.4, .28, .82), 'wood', np.array((.66, .47, .28)) * RG.uniform(.82, 1.1), .06, rot('y', .035 * sin(i * 4.1))), .8) for i in range(14)] + [lit(col(tube([(x, 1.12, -.8), (x, 1.12, 12.2)], .17, 'any', 6), (.42, .28, .17)), .7) for x in (-1.6, 1.6)]
    pp = []
    for z in (0, 5.1, 10.2, 12.2):
        for x in (-2.35, 2.35): out += [col(lathe([(-2.0, .40), (2.7, .36), (2.85, .20), (2.9, 0)], 'woody', 9, 'y', (x, 0, z), 40), np.array((.48, .31, .19)) * RG.uniform(.9, 1.1)), lit(lathe([(2.0, .40), (2.0, .47), (2.35, .47), (2.35, .38)], 'rope', 9, 'y', (x, 0, z)), .9)]
    for x in (-2.35, 2.35):
        for a, b in ((0, 5.1), (5.1, 10.2)): out.append(rod_((x, 2.2, a + .4), (x, 1.75, (a + b) / 2), (x, 2.2, b - .4)))
    return out + [lit(tube([(1.1 + .55 * cos(a) * (1 + .0 * a), 1.62 + .012 * a, 11.0 + .55 * sin(a)) for a in np.linspace(0, TAU * 2.6, 30)], .11, 'rope', 5), 1), lit(lathe([(1.5, .25), (1.6, .16), (2.0, .14), (2.1, .3), (2.25, .28), (2.3, 0)], 'iron', 9, 'y', (-1.3, 0, 11.6)), .9)]
def rod_(*P): return lit(tube(list(P), .08, 'rope', 5), 1)
def jolly():      # black flag with skull and bones on an 11 high pole, blowing to +X
    P = [[(.15 + 4.6 * u, 10.8 - 3.0 * v, .34 * sin(u * 5.0 + .5 * v) * (.2 + u)) for u in np.linspace(0, 1, 11)] for v in np.linspace(0, 1, 6)]
    return [col(lathe([(-.5, .30), (10.9, .17), (11.0, 0)], 'woody', 8, 'y'), (.46, .30, .18)), lit(ball((0, 11.15, 0), .3, 'gold', 8, 6), 1)] + two(P, 'cloth', BLK, (0, 0, .03), 60) + [lit(p.moved(np.diag((q * 1., 1., q * 1.)), (2.45, 9.4, .10 + q * .17)), 1) for q in (1, -1) for p in emblem()]
def fort():      # round fort of stone blocks, 3.4 radius, 7 high, gun over the wall towards -X, red flag, door +Z
    R = lambda v: 3.7 - .4 * v / 7; cs = [h3(0x9d968a), h3(0x8d8679), h3(0xaca598)]; out = courses(lambda a, v, d: ((R(v) + d) * cos(a), v, (R(v) + d) * sin(a)), 0, TAU, -.8, 6.8, 9, 5, 'rock', mid=1, closed=True, cs=cs, eu=.05); out += [lit(col(lathe([(6.6, 3.2), (6.6, 3.75), (6.95, 3.8), (7.1, 3.7), (7.1, 0)], 'rock', 24, 'y', angle=30), cs[2]), .75)]
    out += [lit(cb((3.25 * cos(a), 7.65, 3.25 * sin(a)), (.9, 1.25, 1.35), 'rock', cs[i % 3], .14, rot('y', -a)), .8) for i, a in enumerate(np.arange(8) / 8 * TAU + PI / 8)]
    out += [lit(p.moved(rot('z', .12), (-1.2, 8.0, 0)), .9) for p in [lathe([(-3.6, 0), (-3.6, .30), (-3.6, .52), (-3.2, .52), (-3.15, .40), (-.4, .55), (-.35, .64), (0, .64), (.1, .5), (.35, .3), (.5, .22), (.7, .24), (.75, 0)], 'iron', 14, 'x', angle=35)]] + [lit(cb((-.9, 7.45, s * .55), (2.2, .75, .25), 'wood', (.48, .31, .18), .06), .85) for s in (-1, 1)]
    P = [[(1.2 + .1 + 2.8 * u, 12.6 - 1.8 * v, -.6 + .22 * sin(u * 5) * (.2 + u)) for u in np.linspace(0, 1, 7)] for v in np.linspace(0, 1, 4)]; out += [rod((1.2, 7, -.6), (1.2, 12.8, -.6), .13, 'woody', (.46, .30, .18), 6), lit(ball((1.2, 12.9, -.6), .22, 'gold', 7, 5), 1)] + two(P, 'cloth', RED, (0, 0, .03), 60)
    return out + [lit(cb((0, 1.3, 3.55), (2.0, 3.2, .5), 'rock', cs[2], .1), .85), lit(cb((0, 1.2, 3.75), (1.4, 2.7, .3), 'woody', (.40, .25, .15), .06), .9)] + [lit(cb((0, y, 3.92), (1.4, .18, .08), 'iron', None, .02), 1) for y in (.6, 1.8)] + [lit(p.moved(rot('y', a)), .9) for a in (-.8, .8) for p in [bx((0, 4.4, 3.58), (.45, 1.6, .2), 'dark')]]
def xmark():      # painted planks as a cross, spade in the sand, trail of footprints
    out = [lit(col(ball((0, -.35, 0), 1, 'matt', 16, 5, (2.4, .75, 2.2)), (.88, .77, .52)), .8)] + [lit(cb((0, .42 + .03 * (a > 0), 0), (3.5, .22, .78), 'lac', RED, .07, rot('y', a)), .95) for a in (.785, -.785)]
    out += [lit(col(tube([(2.2, .3, .7), (3.6, 3.3, .7)], .15, 'any', 7), (.66, .46, .27)), .95), lit(col(tube([(3.35, 3.45, .7), (3.85, 3.2, .7)], .17, 'any', 6), (.50, .33, .2)), 1), lit(col(cb((1.95, -.1, .7), (.16, 1.3, 1.0), 'iron', None, .05, rot('z', -.44)), (.55, .58, .62)), .95)]
    return out + [lit(col(ball((2.4 + i * 1.35, .02 - i * .06, 3 + sin(i * .9) * 1.6 + .32 * (-1) ** i), .30, 'matt', 7, 4, (1.35, .3, .7)), (.66, .54, .32)), .8) for i in range(7)]
def bush(k):      # low leafy bush, about 1.1 in radius; k = 0: leaves in the instance's colour, 1: green with blossoms in the instance's colour
    f = Field((-1.4, 1.4), (-.5, 1.4), (-1.4, 1.4), .13); d = f.ball((0, .25, 0), .85)
    for i in range(9): a, e = i * 2.4, -.1 + 1.3 * i / 9; d = smin(d, f.ball((.72 * cos(a) * cos(e), .25 + .75 * sin(e), .72 * sin(a) * cos(e)), .42), .08)
    d = np.maximum(d, -.45 - f.Y); p = solid(f, d, 'dye' if k == 0 else 'leafg', 150, sym=False, longest=1.5, hard=60); out = [lit(p.tint(lambda x, y, z: (np.ones((len(x), 3)) if k == 0 else np.tile((.27, .56, .25), (len(x), 1))) * (.72 + .30 * np.clip((y + .3) / 1.4, 0, 1))[:, None]), .8)]
    if k: out += [lit(ball((1.02 * cos(a) * cos(e), .25 + 1.0 * sin(e), 1.02 * sin(a) * cos(e)), .20, 'lacd', 5, 3), 1) for a, e in ((i * 2.4, .1 + 1.3 * i / 8) for i in range(8))]
    return out
def crab_():      # 1.9 across, front +X
    out = [lit(col(ball((0, .34, 0), .5, 'lac', 10, 5, (.95, .55, 1.25)), h3(0xe8443a)), .85)]
    for s in (-1, 1):
        out += [lit(col(tube([(x, .3, s * .5), (x * 1.5, .42, s * .85), (x * 1.8, 0, s * 1.05)], [.08, .07, .03], 'lac', 4), h3(0xc9342c)), .9) for x in (-.35, 0, .3)] + [lit(col(tube([(.3, .32, s * .45), (.7, .36, s * .62)], .10, 'lac', 5), h3(0xe8443a)), .9), lit(col(ball((.88, .40, s * .55), .23, 'lac', 7, 4, (1.2, .7, .8)), h3(0xf25a48)), 1)]
        out += [lit(col(ball((.34, .72, s * .18), .12, 'lac', 6, 4), WHT), 1), lit(col(ball((.42, .74, s * .19), .07, 'lac', 5, 3), BLK), 1), lit(col(tube([(.28, .5, s * .16), (.33, .68, s * .18)], .05, 'lac', 4), h3(0xe8443a)), 1)]
    return out
def star_():      # starfish, 1 in radius
    P = [(r * cos(a), r * sin(a)) for i in range(10) for r, a in (((1.0, .42)[i % 2], i * PI / 5),)]; V = [(x, 0, z) for x, z in P] + [(x * .86, .12, z * .86) for x, z in P] + [(0, .30, 0)]; F = []
    for i in range(10): j = (i + 1) % 10; F += [[i, 10 + i, j], [j, 10 + i, 10 + j], [10 + i, 20, 10 + j]]
    p = smooth_part(V, F, 'any', 40); t = p.V[p.F]; q = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])[:, 1].sum(); p = p if q > 0 else smooth_part(V, [f[::-1] for f in F], 'any', 40); return [lit(col(p, h3(0xf59a23)), .95)] + [lit(col(ball((.45 * cos(i * TAU / 5), .22, .45 * sin(i * TAU / 5)), .07, 'any', 4, 3), (1, .82, .5)), 1) for i in range(5)]
def shell_():      # spiral shell, .9 long along X
    return [lit(col(lathe([(-.55, 0), (-.5, .08), (-.32, .16), (-.30, .13), (-.1, .25), (-.08, .21), (.15, .34), (.35, .26), (.45, .10), (.46, 0)], 'lac', 9, 'x', (0, .22, 0), 40), (.96, .86, .76)), .85), lit(col(ball((.22, .16, .2), .18, 'lac', 6, 4, (1, .7, .8)), h3(0xf4b8c8)), 1)]
def rock(k):      # rounded rock, about 1 in radius, in the instance's colour
    f = Field((-1.4, 1.4), (-.9, 1.2), (-1.4, 1.4), .13); g = np.random.default_rng(k); d = ell(f, (0, 0, 0), (1.05, .85, .95))
    for i in range(7): n = g.normal(size=3); n /= np.linalg.norm(n); d = smax(d, n[0] * f.X + n[1] * f.Y + n[2] * f.Z - g.uniform(.68, .9), .10)
    return [lit(solid(f, np.maximum(d, -.8 - f.Y), 'rockd', 90, sym=False, longest=1.6, hard=35).tint(lambda x, y, z: np.ones((len(x), 3)) * (.86 + .20 * np.clip(y, -.6, 1))[:, None]), .7)]
def coral():      # knobbly branches in the instance's colour, .9 high
    return [lit(tube([(0, -.6, 0), (.25 * cos(a), .1, .25 * sin(a)), (.62 * cos(a), h, .62 * sin(a))], [.24, .20, .17], 'dye', 5), .9) for a, h in ((.3, .55), (1.6, .8), (2.9, .5), (4.1, .7), (5.3, .6))]


# ------------------------------------------------------------------ crew
def pirate(k):      # peg pirate, 3.9 high, looks along +X, striped shirt in the instance's colour. 0 tricorne and beard, 1 bandana, 2 bare chest-belt and hat
    out = [col(lathe([(0, 0), (0, .76), (.1, .82), (.8, .66), (.84, .66)], 'lac', 10, 'y', angle=45), (.13, .15, .24)), lit(col(lathe([(.80, .665), (.84, .71), (1.04, .70), (1.08, .64)], 'any', 10, 'y'), (.34, .20, .12)), .95), lit(cb((.70, .94, 0), (.08, .26, .3), 'gold', None, .03), 1)]; r = lambda y: .655 - .10 * (y - 1.05)
    for i in range(6): y0, y1 = 1.05 + i * .20, 1.25 + i * .20; out.append(lit(lathe([(y0, r(y0)), (y1, r(y1))] + ([(2.36, .3)] if i == 5 else []), 'lacd' if i % 2 == 0 else 'lac', 10, 'y', angle=50), .8)); out[-1] = out[-1] if i % 2 == 0 else col(out[-1], WHT)
    out += [lit(col(ball((0, 2.75, 0), .60, 'lac', 10, 7), SKIN), .85), lit(col(ball((.60, 2.68, 0), .12, 'lac', 5, 4), SKIN * .92), 1), lit(col(ball((.53, 2.86, -.22), .075, 'lac', 5, 3), BLK), 1)] + ([lit(col(ball((.53, 2.86, .22), .075, 'lac', 5, 3), BLK), 1)] if k == 1 else [lit(col(ball((.50, 2.86, .23), .17, 'any', 7, 4, (.6, 1, 1)), BLK), 1), lit(col(tube([(.62 * cos(a), 2.95 + .22 * sin(a) * 1, .62 * sin(a)) for a in np.linspace(-1.2, 1.9, 8)], .03, 'any', 3), BLK), 1)])
    for s in (-1, 1): out += [lit(tube([(0, 2.0, s * .48), (.18, 1.5, s * .82), (.55, 1.4, s * .66)], [.18, .17, .14], 'lacd', 5), .85), lit(col(ball((.66, 1.4, s * .62), .17, 'lac', 6, 4), SKIN), 1) if k != 0 or s < 0 else lit(tube([(.60, 1.4, s * .64), (.86, 1.42, s * .62), (.98, 1.60, s * .60), (.86, 1.76, s * .6)], .05, 'gold', 5), 1)]
    if k == 0: out += [lit(col(ball((.30, 2.42, 0), .40, 'matt', 9, 6, (.8, 1.0, 1.15)), (.20, .12, .07)), .95)]
    if k in (0, 2):      # hat with turned-up brim and small skull
        out += [lit(col(ball((0, 3.10, 0), .56, 'any', 10, 5, (1, .85, 1), 0, PI / 2), BLK), .95)]; rim = [[(rr * cos(a), 3.12 + h * (.55 + .45 * cos(3 * a)), rr * sin(a)) for a in np.linspace(0, TAU, 22)] for rr, h in ((.52, 0), (.95, .10), (1.05, .42))]; out += two(rim, 'any', (.10, .095, .11), (0, .03, 0), 50) + [lit(col(tube([rim[2][i] for i in range(21)], .05, 'gold', 4, closed=True), YEL), 1), lit(col(ball((.93, 3.36, 0), .15, 'any', 6, 4, (.5, 1, 1)), WHT), 1)]
    else: out += [lit(ball((-.04, 2.86, 0), .63, 'lacd', 10, 5, (1, 1, 1.02), .10, PI / 2), .9), lit(tube([(.60 * cos(a) - .04, 2.93, .64 * sin(a)) for a in np.arange(14) / 14 * TAU], .07, 'lacd', 4, closed=True), .95), lit(tube([(-.6, 2.95, 0), (-.95, 2.65, .12), (-.9, 2.3, .2)], [.13, .12, .03], 'lacd', 5), .95), lit(tube([(.02, 2.55 + .11 * sin(a), .62 + .08 * cos(a)) for a in np.arange(7) / 7 * TAU], .03, 'gold', 4, closed=True), 1)]
    return out


# ------------------------------------------------------------------ boats, buoys, flotsam
def boatshell(L, B, H, mat, c, n=11, m=5, inner=(.72, .52, .32)):      # open rowing boat, bow +X; gunwale at H
    def pt(u, v, q=0.): x = L * u; w = B * (1 - abs(max(0, u)) ** 2.6) ** .8 if u > 0 else B * (1 - .28 * u * u); y = -.45 + (H + .28 * max(0, u) ** 2 + .45) * v; return np.array((x * (.86 + .14 * v), y + q * .10 * (1 - v), max(.02, w * (.30 + .70 * v ** .55) - q * .13)))
    out = []; us = np.linspace(-1, 1, n)
    for s in (-1, 1):
        for q, mt, cc in ((0, mat, c), (1, 'any', inner)): p = face([[tuple(pt(u, v, q) * (1, 1, s)) for u in us] for v in np.linspace(0 if q == 0 else .25, 1, m)], mt, 50, (0, 0, s if q == 0 else -s), .75); out.append(col(p, cc) if cc is not None else p)
        out.append(lit(col(tube([tuple(pt(u, 1.0) * (1, 1, s)) for u in us], .13, 'any', 6), (.58, .38, .22)), .95))
    e = [[tuple(pt(-1, v) * (1, 1, s)) for s in (-1, 0, 1)] for v in np.linspace(0, 1, 3)]; p = face(e, mat, 40, (-1, 0, 0), .8); out.append(col(p, c) if c is not None else p); out.append(lit(col(face([[tuple(pt(u, .25, 1) * (1, 1, s) + np.array((0, .02, 0))) for u in us] for s in (-1, 1)], 'any', 30, (0, 1, 0)), np.array(inner) * .8), .8)); return out, pt
def dinghy():      # bare wooden rowing boat with two oars, 5.6 long
    out, pt = boatshell(2.8, 1.35, .95, 'any', (.62, .41, .24)); out += [lit(cb((x, .72, 0), (.55, .12, 2 * pt(x / 2.8, .8)[2] - .25), 'any', (.76, .56, .35), .03), .95) for x in (-1.3, .3)]
    for s in (-1, 1): out += [rod((.2, 1.0, s * .5), (.75, 1.05, s * 1.5), .07, 'any', (.86, .70, .46), 5), rod((.75, 1.05, s * 1.5), (1.3, .25, s * 3.0), .07, 'any', (.86, .70, .46), 5), lit(cb((1.4, .12, s * 3.25), (.42, .06, .9), 'any', (.86, .70, .46), .02, rot('x', s * .3)), 1)]
    return out
def gullsit(x, y, z, s=1.):      # sitting gull, looks along +X
    out = [col(ball((0, .42, 0), .5, 'lac', 10, 6, (1.45, .8, .85)), WHT), col(ball((.55, .86, 0), .30, 'lac', 9, 6), WHT), col(lathe([(0, .09), (.42, 0)], 'lac', 5, 'x', (.8, .84, 0)), h3(0xf59a23)), col(lathe([(0, .30), (.5, .16), (.8, 0)], 'lac', 6, 'y').moved(rot('z', 1.35), (-.45, .52, 0)), (.22, .23, .26))] + [col(ball((-.12, .5, q * .32), .42, 'lac', 8, 5, (1.35, .55, .35)), (.62, .67, .72)) for q in (-1, 1)] + [col(ball((.72, .94, q * .22), .05, 'lac', 4, 3), BLK) for q in (-1, 1)]; return [lit(p, .95) for p in at(out, x, y, z, 0, s)]
def rowboat():      # moored boat with a gull, 6.4 long; hull in the instance's colour with a red band
    out, pt = boatshell(3.2, 1.5, 1.05, 'lacd', None); out += [lit(col(tube([tuple(pt(u, .80) * (1, 1, s) + np.array((0, 0, s * .03))) for u in np.linspace(-1, .97, 11)], .10, 'lac', 5), h3(0xc8423a)), 1) for s in (-1, 1)] + [lit(cb((x, .80, 0), (.6, .12, 2 * pt(x / 3.2, .8)[2] - .25), 'any', (.76, .56, .35), .03), .95) for x in (-1.5, .5)]
    return out + gullsit(-1.45, .84, 0, .85) + [rod((-.6, .95, .25), (2.3, 1.15, .1), .07, 'any', (.86, .70, .46), 5)]
def wreck():      # broken ship on the rocks, 20 long; the hull leans over
    M = rot('x', .35) @ rot('z', .20); W = np.array((.38, .25, .15)); out = []
    def pt(x, v): b = 3.9 * (1 - abs(x / 10.4) ** 2.6) ** .7; return np.array((x, -1.6 + 4.6 * v, b * (.35 + .65 * v ** .5)))
    q = []
    for s in (-1, 1):
        for j in range(6):
            a, b = (-9.6 + (j % 2) * .8, 9.6 - (j * 5 % 3) * .7); cuts = [(a, 1.2 + (j % 3) * .5), (2.8 + (j * 2 % 3) * .5, b)] if s > 0 and 1 < j < 5 else [(a, b)]
            for x0, x1 in cuts: q.append(col(face([[tuple(pt(x, (j + e) / 6) * (1, 1, s) + np.array((0, 0, s * k))) for x in np.linspace(x0, x1, 9)] for e, k in ((.02, -.08), (.12, 0), (.88, 0), (.98, -.08))], 'wood', 30, (0, 0, s), .6), W * (1 + .14 * (-1) ** j) * RG.uniform(.9, 1.1)))
        q += [lit(col(tube([tuple(pt(x, v) * (1, 1, s) - np.array((0, 0, s * .25))) for v in np.linspace(0, 1.12, 6)], .2, 'any', 5), W * .8), .7) for x in np.arange(-8, 8.1, 2.)] + [lit(col(tube([tuple(pt(x, 1) * (1, 1, s)) for x in np.linspace(-9.6, 9.4, 13)], .22, 'wood', 6), W * 1.35), .9)]
        q.append(lit(col(face([[tuple(pt(x, v) * (1, 1, s) - np.array((0, 0, s * .12))) for x in np.linspace(-9.5, 9.3, 10)] for v in (0, .5, 1)], 'wood', 40, (0, 0, -s)), W * .55), .5))
    q += [lit(cb((x, 2.25, 0), (.95, .2, 2 * pt(x, .85)[2] - .5), 'wood', (np.array((.60, .42, .26)) * RG.uniform(.8, 1.1)), .05), .8) for x in np.arange(-7.4, 7.5, 1.05) if not -.2 < x < 3.4]
    q += [lit(col(tube([(-1.6, 1.0, 0), (-2.2, 8.6, 0), (-2.4, 11.4, 0)], [.45, .36, .26], 'woody', 8), W * 1.5), .85), lit(col(tube([(-2.3, 9.4, -3.6), (-2.1, 9.2, 0), (-2.0, 8.5, 3.6)], [.12, .2, .12], 'any', 6), W * 1.4), .95)]
    sl = [[(-1.75 + .8 * sin(PI * v) * (1 - .4 * u), 9.1 - .35 * u - (5.2 - 2.0 * abs(sin(u * 7)) * 1.) * v * (1 if u < .75 else .55), -3.3 + 6.4 * u) for u in np.linspace(0, 1, 11)] for v in np.linspace(0, 1, 6)]; q += two(sl, 'cloth', (.80, .75, .64), (.04, 0, 0), 60); out += [lit(p.moved(M, (0, .2, .4)), p.lit) for p in q]
    for x, z, r in ((7.6, -2.6, 2.6), (-8.4, 3.2, 2.2), (3.4, 4.4, 1.6), (-4.0, 4.8, 1.2)): out.append(lit(col(at(rock(int(r * 10)), x, .1, z, x, r)[0], (.55, .52, .47)), .7)); out[-1].mat = 'rock'
    return out
def buoy(): return [lathe([(-.6, 0), (-.5, .6), (-.05, .92), (.12, .95)], 'lacd', 10, 'y', angle=60), lit(col(lathe([(.10, .97), (.14, 1.02), (.36, 1.02), (.40, .95)], 'lac', 10, 'y'), BLK), .95), lathe([(.38, .94), (.62, .82), (.88, .50), (.95, .20), (.95, 0)], 'lacd', 10, 'y', angle=60), lit(tube([(-.16, .9, 0), (-.13, 1.18, 0), (.13, 1.18, 0), (.16, .9, 0)], .06, 'iron', 4), 1)]
def barrel(): return [lit(p.moved(rot('z', PI / 2) * .93), p.lit) for p in castle.barrel()]      # lying along X, centre at the origin
def fin():      # shark's fin with a bit of back, swims along +X
    f = Field((-2.6, 2.6), (-.5, 3.1), (-.8, .8), .09); k = np.clip(f.Y / 2.9, 0, 1); d = np.maximum(np.maximum(np.abs(f.X + .55 * k + .0) - (1.35 * (1 - k ** 1.5) + .02), np.abs(f.Z) - .24 * (1 - .8 * k)), f.Y - 2.8) + .02; d = smax(d, -(np.hypot(f.X + 2.35, f.Y - 1.55) - 1.25), .1); d = smin(d, ell(f, (0, -.35, 0), (2.4, .62, .62)), .25); return [solid(f, np.maximum(d, -.4 - f.Y), 'wet', 260, longest=1.4, hard=50).tint(lambda x, y, z: mix((.33, .40, .47), (.45, .53, .60), y / 2.6))]
def swimring():      # striped swim ring, 3 in radius, in the instance's colour with white bands
    out = []
    for i in range(8): A = np.linspace(i / 8 * TAU, (i + 1) / 8 * TAU, 4); P = [[((2.2 + .8 * cos(b)) * cos(a), .8 * sin(b), (2.2 + .8 * cos(b)) * sin(a)) for a in A] for b in np.linspace(-1.2, PI + 1.2, 11)]; q = grid_part(P, 'lacd' if i % 2 == 0 else 'lac', 60); t = q.V[q.F]; c = t.mean(1); o = c - np.stack([2.2 * c[:, 0] / np.hypot(c[:, 0], c[:, 2]), 0 * c[:, 0], 2.2 * c[:, 2] / np.hypot(c[:, 0], c[:, 2])], 1); q = q if np.einsum('ij,ij->i', np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]), o).sum() > 0 else grid_part(P, 'lacd' if i % 2 == 0 else 'lac', 60, True); out.append(lit(q if i % 2 == 0 else col(q, WHT), .8))
    return out + [lit(lathe([(.7, .16), (.95, .15), (.97, 0)], 'lac', 7, 'y', (1.75, 0, 1.0)), 1)]
def gull():      # flying, looks along +Z, wings 5.4 across
    out = [lit(col(ball((0, 0, 0), .42, 'lac', 9, 6, (.9, .85, 2.0)), WHT), .95), lit(col(ball((0, .14, .85), .27, 'lac', 8, 5), WHT), 1), lit(col(lathe([(0, .09), (.45, 0)], 'lac', 5, 'z', (0, .10, 1.07)), h3(0xf59a23)), 1), lit(col(slab([(-.18, -.7), (.18, -.7), (.42, -1.45), (0, -1.3), (-.42, -1.45)], -.03, .05, 'lac', .02), WHT), 1)] + [lit(col(ball((s * .17, .22, .98), .045, 'lac', 4, 3), BLK), 1) for s in (-1, 1)]
    for s in (-1, 1):
        P = [[(s * (.2 + 2.6 * u), .08 + .85 * sin(u * 2.0) - .35 * u * u, (.42 + .15 * sin(u * 3.4) - .55 * u ** 2) - v * (.85 * (1 - .75 * u ** 2)) ) for u in np.linspace(0, 1, 6)] for v in (0, .5, 1)]
        for p in two(P, 'lac', WHT, (0, .03, 0), 60): p.tint(lambda x, y, z: lay(lay(np.tile(WHT, (len(x), 1)), (.66, .71, .77), .9 * (np.abs(x) < 2.0)), (.14, .15, .17), 1. * (np.abs(x) > 2.35))); out.append(lit(p, 1))
    return out
def dolphin():      # nose +X, 7 long, centre at the origin
    f = Field((-4.4, 4.5), (-1.3, 2.1), (-1.9, 1.9), .12); m = M_(f); X = f.X; k = np.clip((X + 3.8) / 7.2, 0, 1); r = 1.02 * np.sin(np.clip(k ** .72, .02, .98) * PI) ** .8 + .06; d = np.sqrt((f.Y - .10 * np.cos(X * .5)) ** 2 + f.Z ** 2) - r; d = np.maximum(d, np.abs(X + .2) - 3.55) * .8; d = smin(d, cap(f, (2.9, -.12, 0), (4.1, -.22, 0), .30, .18), .2)
    sl = np.clip((f.Y - .7) / 1.1, 0, 1); d = smin(d, np.maximum(np.maximum(np.abs(X + .5 + .75 * sl) - .72 * (1 - sl) - .06, np.abs(f.Z) - .11), np.maximum(f.Y - 1.85, .4 - f.Y)), .15); d = smin(d, np.maximum(np.abs(X + 3.75 + .45 * m.Z) - .42 * (1 - m.Z / 1.6) - .05, np.maximum(np.abs(f.Y - .02) - .10, m.Z - 1.45)), .12); d = smin(d, cap(m, (1.0, -.5, .7), (.2, -.95, 1.5), .26, .08), .12)
    return [solid(f, d, 'wet', 800, sym=False, longest=1.4, hard=60).tint(lambda x, y, z: lay(mix((.33, .47, .58), (.44, .58, .70), .5 + .5 * y), (.90, .94, .96), step(-.18, -.42, y + .05 * np.sin(x * 2)) * (x > -2.8)))] + [lit(col(ball((2.35, .18, s * .62), .10, 'lac', 6, 4), BLK), 1) for s in (-1, 1)]


# ------------------------------------------------------------------ things on the table
def suncream():      # tube lying along X, cap +X, 24 long, 4 in radius
    c = h3(0xffa23a); f = lambda k, y=1.: [(4 * k * cos(a), 4 + 4 * k * y * sin(a)) for a in np.arange(20) / 20 * TAU]; rows = [[(x, max(0.02, q[1]), q[0]) for q in f(k, y)] for x, k, y in ((-10.5, .98, .10), (-10.0, 1.0, .12), (-8.6, 1.0, .30), (-4, 1.0, .75), (2, 1, .97), (5.5, .98, 1), (6.6, .86, 1), (7.1, .55, 1))]; out = [col(loft(rows, 'lac', 45), c)]
    out += [lit(col(lathe([(6.8, 2.3), (7.0, 2.55), (11.6, 2.35), (11.9, 2.1), (11.9, 0)], 'lac', 20, 'x', (0, 4, 0), 35), WHT), .8)] + [lit(col(bx((9.5, 4 + 2.46 * sin(a), 2.46 * cos(a)), (4.0, .12, .22), 'lac', rot('x', -a)), (.88, .87, .84)), .95) for a in np.arange(14) / 14 * TAU]
    ys = lambda x: 4 + 4 * np.interp(x, [-8.6, -4, 2, 5.5], [.30, .75, .97, 1]) + .06; P = lambda u, v: (u, 4 + (ys(u) - 4) * math.sqrt(max(0, 1 - (v / 4) ** 2)), v)
    out += [lit(col(face([[P(u, v) for u in np.linspace(-6, 5, 8)] for v in np.linspace(-2.6, 2.6, 8)], 'lac', 50, (0, 1, 0)), (1, .96, .84)), 1)]; sun = lambda u, v, d=.05: tuple(np.array(P(u, v)) + np.array((0, d, 0)))
    out += [lit(col(face([[sun(-2.6 + r * cos(a), r * sin(a)) for a in np.linspace(0, TAU, 17)] for r in (.02, 1.3)], 'lac', 60, (0, 1, 0)), h3(0xf58a1f)), 1)] + [lit(col(tube([sun(-2.6 + 1.6 * cos(a), 1.6 * sin(a)), sun(-2.6 + 2.2 * cos(a), 2.2 * sin(a))], .13, 'lac', 4), h3(0xf58a1f)), 1) for a in np.arange(10) / 10 * TAU] + [lit(col(tube([sun(u0, v), sun(u1, v)], .16, 'lac', 4), (.16, .36, .72)), 1) for u0, u1, v in ((.4, 4.4, -1.2), (.4, 3.4, 0), (.4, 4.0, 1.2))]
    return out
def flipflop():      # sole 9 x 20 along Z, toes +Z... strap over the front
    P = [(4.3 * (cos(a) * (1 + .10 * sin(a)) * (.86 + .14 * abs(sin(a)))) - .35 * sin(a * 1.0), 9.8 * sin(a)) for a in np.linspace(0, TAU, 33)[:-1]]; P = [(x * (.80 if z < -2 else .80 + .20 * min(1, (z + 2) / 6)), z) for x, z in P]; c = h3(0x3fb8a8); out = [lit(col(slab(P, 0, .75, 'any', .12, 40), c * .62), .8), lit(col(slab([(x * .985, z * .985) for x, z in P], .7, 1.35, 'any', .22, 40), c), .9)]
    out += [lit(col(slab([(x, z) for x, z in [(q[0] * .10 + a, q[1] * .035 + b) for q in P]], 1.3, 1.40, 'any', .03), c * .8), 1) for a in (-2.2, 0, 2.2) for b in np.arange(-7, 8, 2.3) if abs(a) < 3 - .02 * b * b]
    t = np.array((0, 1.5, 5.6))
    for s in (-1, 1): out.append(lit(col(tube([tuple(t), (s * 1.6, 2.9, 3.6), (s * 3.2, 2.9, .6), (s * 3.75, 1.1, -2.2)], [.40, .55, .62, .55], 'lac', 9), h3(0xffe14a)), .95))
    return out + [lit(col(tube([(0, 1.2, 5.7), (0, 2.0, 5.5)], .36, 'lac', 8), h3(0xffe14a)), 1), lit(col(ball((0, 2.15, 5.3), .75, 'lac', 9, 6, (1, .7, 1)), h3(0xf27aa8)), 1)]
def beach(): return scallop()


PROPS = dict(ship=ship, kraken=kraken, tentacle=tentacle, **{f'hump{i}': (lambda i=i: hump(i)) for i in range(4)}, serphead=serphead, skullrock=skullrock, chest=chest, coin=coin, hut=hut, jetty=jetty, jolly=jolly, fort=fort, xmark=xmark, firering=firering, lighthouse=lighthouse, duck=lambda: bathroom.duck(), palm0=lambda: giza.palm(1), palm1=lambda: giza.palm(2),
             bush0=lambda: bush(0), bush1=lambda: bush(1), crab=crab_, star=star_, shell=shell_, rock0=lambda: rock(3), rock1=lambda: rock(5), rock2=lambda: rock(8), coral=coral, pirate0=lambda: pirate(0), pirate1=lambda: pirate(1), pirate2=lambda: pirate(2), dinghy=dinghy, rowboat=rowboat, wreck=wreck, buoy=buoy, barrel=barrel, fin=fin, swimring=swimring, gull=gull, dolphin=dolphin,
             bucket=bucket, spade=spade, suncream=suncream, flipflop=flipflop, scallop=beach)
