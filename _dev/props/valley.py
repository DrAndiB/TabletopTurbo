"""Sandstorm Valley: museum diorama of a valley of royal tombs: terraced temple with statues, avenue of sphinxes, tomb doors, excavations, camp of the archaeologists, caravan, oasis. In table units."""
from vh_lib import *
from garden import mix, lay, step, wob, grey, sheet, join, split, paint, cut_base, align
from gingerbread import col, facet, bx
from toybox import cap, chain, extr
from fouer import lit
import moselle, giza, nile, tomb
cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 25 pebble times the instance's colour, 26 stone, 27 fired clay, 28 weathered wood along X, 29 sand, 33 fur)
MAT.update(any=((1, 1, 1), .8, 0, 0, 0), lime=((.88, .79, .62), .88, 0, 0, 26), rose=((.72, .46, .40), .6, 0, 0, 26), pnt=((1, 1, 1), .7, 0, 0, 0), gilt=((.90, .66, .24), .32, 1, 0, 0), cloth=((1, 1, 1), .95, 0, 0, 1), linen=((.93, .87, .74), .95, 0, 0, 0), timber=((.46, .30, .17), .85, 0, 0, 28), plank=((.68, .49, .29), .82, 0, 0, 28), rope=((.80, .70, .48), .95, 0, 0, 0), mud=((.74, .56, .38), .95, 0, 0, 29), earth=((.62, .43, .27), .97, 0, 0, 29), sand_=((.88, .70, .45), .97, 0, 0, 29),
           spoil=((1, 1, 1), .97, 0, 0, 1), clay=((.72, .39, .22), .75, 0, 0, 27), potc=((1, 1, 1), .75, 0, 0, 1), iron=((.22, .20, .19), .55, .6, 0, 0), hide=((1, 1, 1), .85, 0, 0, 33), dark=((.035, .028, .022), .9, 0, 0, 0), bone=((.92, .87, .76), .7, 0, 0, 0), flame=((1, .72, .30), .75, 0, 0, 20), rock=((1, .97, .92), .9, 0, 0, 25), water=((.05, .28, .27), .08, 0, .9, 0), foliage=((1, 1, 1), .75, 0, 0, 1), green=((.30, .46, .16), .75, 0, 0, 0))
LIME = np.array((.88, .79, .62)); BLUE, GOLD, RED, TURQ, CREAM, BLACK, SKIN = (.13, .28, .60), (.88, .64, .20), (.70, .23, .13), (.14, .56, .54), (.94, .89, .76), (.05, .045, .04), (.62, .33, .20); SANDST = np.array((.80, .62, .42))
E = lambda f, c, s: (np.sqrt(((f.X - c[0]) / s[0]) ** 2 + ((f.Y - c[1]) / s[1]) ** 2 + ((f.Z - c[2]) / s[2]) ** 2) - 1) * min(s)
nz = lambda f, a, k=1.7, s=0.: a * (wob(f.X * k + s, f.Y * k * 1.1, f.Z * k) + .5 * wob(f.X * k * 2.3, f.Y * k * 2.5 + s, f.Z * k * 2.3))
stone = lambda c, k=1.6: (lambda x, y, z: np.tile(np.array(c, float), (len(x), 1)) * (.93 + .09 * wob(x * k, y * k, z * k))[:, None])
def at(ps, x, y, z, ry=0., s=1.): return [p.moved(rot('y', ry) * s, (x, y, z)) for p in ps]


# ------------------------------------------------------------------ temple
def pillar(h, sz, broken=False, seed=1):      # square pillar with a carved and painted king on each face; foot at y = 0
    a = sz / 2; f = Field((-a - .3, a + .3), (-.05, h + .3), (-a - .3, a + .3), .09); t = a * (1.02 - .04 * f.Y / h); d = smax(np.abs(f.X) - t, np.abs(f.Z) - t, .14); d = np.maximum(d, np.maximum(f.Y - h, -f.Y))
    if broken: d = np.maximum(d, f.Y - (h - .9 + .8 * np.sin(f.X * 2.2 + 1) * np.cos(f.Z * 1.7) + .5 * f.X)); d = np.maximum(d, -(np.sqrt((f.X - a) ** 2 + (f.Y - h * .62) ** 2 + (f.Z - a) ** 2) - .5))
    out = [solid(f, d + nz(f, .006, 1.4, seed), 'lime', 160 if not broken else 420, sym=False, hard=42, longest=4).tint(stone(LIME * 1.05)), rbox((0, .16, 0), (sz + .5, .34, sz + .5), .06, 'lime')]
    b = sz + .03
    if not broken:
        for y, hh, c in ((h - .55, .26, BLUE), (h - .78, .12, GOLD), (h - .95, .12, RED)): out.append(col(bx((0, y, 0), (b * .985, hh, b * .985), 'pnt', skip=('-y', '+y')), c))
        out.append(rbox((0, h + .2, 0), (sz + .42, .42, sz + .42), .06, 'lime'))
    y0, H = 1.0, min(h * .6, 3.6) if not broken else 1.9
    for k in range(4):      # figure in low relief
        M = rot('y', k * PI / 2); z = b / 2 - .01; w = sz * .30; sk = SKIN if k % 2 else (.78, .52, .30)
        q = [col(extr([(-w * .55, y0), (w * .75, y0), (w * .42, y0 + H * .36), (-w * .42, y0 + H * .36)], z, z + .035, 'pnt'), CREAM), col(extr([(-w * .38, y0 + H * .36), (w * .38, y0 + H * .36), (w * .66, y0 + H * .66), (-w * .66, y0 + H * .66)], z, z + .035, 'pnt'), sk)]
        if not broken: q += [col(bx((0, y0 + H * .69, z + .01), (w * .34, H * .10, .04), 'pnt'), sk), col(disc(w * .46, .05, 'pnt', 10, 'z', (0, y0 + H * .76, z)), sk), col(extr([(-w * .44, y0 + H * .79), (w * .44, y0 + H * .79), (w * .26, y0 + H * 1.04), (-w * .34, y0 + H * 1.04)], z, z + .06, 'pnt'), (BLUE, RED)[k % 2]), col(bx((w * 1.15, y0 + H * .42, z + .01), (.07, H * .84, .04), 'pnt'), GOLD)]
        out += [p.moved(M) for p in q]
    return [lit(p, max(p.lit, .5)) if i > 1 else p for i, p in enumerate(out)]


def roof(L, d=1.8, n=60):      # architrave with a painted hollow cornice, foot at y = 0; the strip of signs comes from the game
    out = [bx((0, .37, 0), (L, .75, d), 'lime')] + nile.cavetto(L, d, .62, .42, n, .62); x = -L / 2; rg = np.random.default_rng(int(L)); out[-1] = lit(out[-1], .5)
    while x < L / 2 - .1: l = min(rg.uniform(2.6, 4.2), L / 2 - x); l = L / 2 - x if L / 2 - x - l < 1.4 else l; out.append(col(rbox((x + l / 2, 2.10, 0), (l - .07, .26, d + .72), .06, 'lime'), LIME * rg.uniform(.94, 1.10))); x += l
    return out


def osiris():      # wrapped king with crossed arms, tall white crown, crook and flail; 6 high, faces +Z
    f = Field((-1.0, 1.0), (.35, 6.1), (-.75, 1.05), .055); w = np.interp(f.Y, [.4, .9, 1.5, 2.4, 3.2, 3.7, 3.95, 4.1], [.44, .50, .46, .56, .70, .74, .58, .30]); t = np.interp(f.Y, [.4, 1.0, 2.4, 3.2, 3.8, 4.1], [.42, .36, .40, .46, .42, .25]); d = (np.sqrt((f.X / w) ** 2 + (f.Z / t) ** 2) - 1) * .4; d = smax(d, np.abs(f.Y - 2.25) - 1.86, .1); d = smin(d, E(f, (0, .55, .38), (.40, .20, .42)), .12); d = smin(d, cap(f, (0, 3.9, 0), (0, 4.3, .03), .20, .20), .1); d = smin(d, E(f, (0, 4.52, .06), (.33, .40, .34)), .06)
    for s in (-1, 1): d = smin(d, chain(f, [(s * .66, 3.55, .10, .17), (s * .60, 2.95, .34, .15), (-s * .10, 3.22, .54, .12)], .05), .08)
    base = solid(f, d, 'pnt', 620, sym=False, hard=70, longest=2.5)
    base = paint(base, (.93, .88, .76), [(lambda x, y, z: y - 4.07, SKIN), (lambda x, y, z: .13 - np.abs(y - 3.72), TURQ)])
    out = [base] + [col(ball((s * .12, 3.20, .56), .14, 'pnt', 7, 5, (1.2, .8, .7)), SKIN) for s in (-1, 1)]; out += [col(lathe([(4.62, .33), (4.8, .385), (5.2, .36), (5.6, .24), (5.75, .15), (5.95, .15), (6.02, .08), (6.03, 0)], 'pnt', 14, 'y', (0, 0, -.03), 60), (.97, .95, .88)), col(lathe([(4.60, .375), (4.74, .395)], 'gilt', 14, 'y', (0, 0, -.03)), GOLD), col(tube([(0, 4.25, .32), (0, 3.95, .42), (0, 3.78, .52)], [.09, .08, .06], 'pnt', 6), BLUE), col(rbox((0, .2, 0), (1.5, .4, 1.4), .06, 'lime'), LIME), col(bx((0, 2.3, -.52), (1.0, 4.4, .36), 'lime'), LIME * .97)]
    out += [tube([(.10, 3.15, .60), (-.42, 4.1, .40), (-.55, 4.25, .42), (-.62, 4.1, .46)], .04, 'gilt', 5), tube([(-.10, 3.15, .60), (.44, 4.1, .40)], .04, 'gilt', 5), col(tube([(.44, 4.1, .40), (.62, 3.8, .42)], .05, 'pnt', 5), BLUE), tube([(0, 4.80, .33), (0, 5.0, .45), (0, 5.08, .36)], .05, 'gilt', 5)]
    return out + [col(ball((s * .13, 4.58, .37), .05, 'pnt', 6, 4, (1.5, .9, .5)), BLACK) for s in (-1, 1)]


def sphinx():      # of the avenue: lion with a king's head on a plinth 2.6 x .7 x 6.6, 3.7 high, faces +Z
    f = Field((-1.25, 1.25), (.62, 3.9), (-3.4, 3.3), .075); X, Y, Z = np.abs(f.X), f.Y, f.Z; C = lambda a, b, ra, rb: np.minimum(cap(f, a, b, ra, rb), cap(f, (-a[0], *a[1:]), (-b[0], *b[1:]), ra, rb))
    d = smin(E(f, (0, 1.45, -.8), (.82, .80, 2.0)), E(f, (0, 1.75, .85), (.78, .95, .85)), .4); d = smin(d, E(f, (0, 1.35, -2.1), (.98, .82, 1.0)), .3); d = smin(d, C((.62, 1.05, -2.0), (.80, .98, -1.0), .52, .34), .15); d = smin(d, C((.84, .90, -1.1), (.86, .84, -.1), .24, .17), .1); d = smin(d, C((.56, .98, .9), (.56, .92, 2.95), .29, .25), .15); d = smin(d, E(f, (0, 2.45, 1.05), (.36, .5, .36)), .2)
    hd = smin(E(f, (0, 2.95, 1.25), (.42, .52, .46)), E(f, (0, 2.68, 1.42), (.26, .22, .28)), .1); d = smin(d, hd, .08); d = smin(d, chain(f, [(0, 1.2, -3.0, .13), (.75, .95, -2.9, .12), (1.0, .85, -2.2, .11)], .05), .08); d = np.maximum(d, .68 - Y)
    out = [solid(f, d, 'pnt', 720, sym=False, hard=72, longest=2.5).tint(lambda x, y, z: lay(np.tile(SANDST * 1.05, (len(x), 1)) * (.93 + .09 * wob(x * 2, y * 2, z * 2))[:, None], np.array(SKIN) * 1.15, .75 * ((y > 2.45) & (z > 1.3) & (np.abs(x) < .40))))]
    g = Field((-1.0, 1.0), (1.8, 3.8), (.2, 1.75), .065); a = np.abs(g.X); w = np.interp(g.Y, [1.9, 2.5, 3.1, 3.5], [.90, .84, .62, .30]); n = smax(smax(a - w, np.abs(g.Z - .92) - np.interp(g.Y, [1.9, 2.6, 3.4, 3.6], [.26, .36, .50, .25]), .2), np.abs(g.Y - 2.76) - .80, .2); n = smax(n, -E(g, (0, 2.92, 1.55), (.38, .52, .50)), .03); R = solid(g, n, 'pnt', 170, sym=False, hard=55, longest=2)
    for y in np.arange(2.1, 3.5, .33): R = split(R, lambda x, yy, z: yy, y)
    out.append(facet(R, lambda x, y, z: GOLD if int(np.floor((y - 2.1) / .33)) % 2 or y > 3.42 else BLUE)); out += [col(rbox((0, .35, 0), (2.6, .7, 6.6), .08, 'lime'), LIME), col(tube([(0, 2.55, 1.58), (0, 2.1, 1.66), (0, 1.9, 1.75)], [.08, .10, .07], 'pnt', 6), BLUE), tube([(0, 3.35, 1.55), (0, 3.58, 1.72), (0, 3.72, 1.62)], [.08, .08, .04], 'gilt', 5)]
    return out + [col(ball((s * .17, 3.0, 1.66), .07, 'pnt', 6, 4, (1.4, .8, .5)), BLACK) for s in (-1, 1)] + [col(tube([(-.60 + .0, 2.05, 1.42), (0, 1.75, 1.72), (.60, 2.05, 1.42)], .10, 'pnt', 6), TURQ)] + [col(bx((s * 1.31, .35, z), (.04, .40, .5), 'pnt'), c) for s in (-1, 1) for z, c in zip(np.linspace(-2.7, 2.7, 7), (BLUE, RED, TURQ, GOLD, TURQ, RED, BLUE))]


def tombdoor(step_=False):      # porch of a rock tomb: opening 2.2 x 3.2 with a cornice and winged sun; stands 1.3 in front of the rock face at z = 0, foot at y = 0; dark inside with a lamp
    w, h = 2.2, 3.2; out = [col(rbox((s * (w / 2 + .32), h / 2, .35), (.66, h + .1, 1.9), .06, 'lime'), LIME * 1.03) for s in (-1, 1)] + [col(rbox((0, h + .36, .35), (w + 1.5, .72, 1.95), .06, 'lime'), LIME * 1.05), lit(col(bx((0, h / 2, .12), (w, h, .06), 'dark', skip=('-z',)), BLACK), .4)]
    for s in (-1, 1): out += [lit(col(bx((s * (w / 2 - .16), h / 2 - .1, .20), (.30, h - .2, .14), 'pnt', skip=('-z',)), (.62, .30, .18)), .6)] + [col(bx((s * (w / 2 + .32), y, 1.315), (.40, .42, .04), 'pnt', skip=('-z',)), c) for y, c in zip(np.linspace(.6, 2.8, 5), (BLUE, RED, TURQ, GOLD, BLUE))]
    out += [lit(col(bx((0, h - .32, .20), (w, .26, .14), 'pnt', skip=('-z',)), (.62, .30, .18)), .6), lit(col(bx((0, .04, .7), (w, .10, 1.2), 'lime', skip=('-y',)), LIME * .8), .6)] + [p.moved(t=(0, h + .70, .42)) for p in nile.cavetto(w + 1.3, 1.7, .5, .34, 12)[:-1]] + [col(rbox((0, h + 1.72, .45), (w + 2.1, .3, 2.5), .06, 'lime'), LIME * 1.06), col(disc(.27, .10, 'pnt', 12, 'z', (0, h + .36, 1.36)), RED)]
    for s in (-1, 1): out += [col(bx((s * (.36 + i * .27), h + .40 - .02 * i, 1.345), (.22, .40 - .06 * i, .05), 'pnt', rot('z', -s * .12)), (BLUE, TURQ, GOLD, BLUE)[i]) for i in range(4)]
    out += [lathe([(.08, 0), (.08, .16), (.20, .30), (.24, .24), (.18, 0)], 'clay', 9, 'y', (.62, .02, .75)), lit(col(ball((.62, .42, .75), .13, 'flame', 6, 4, (1, 1.7, 1)), (1, .70, .28)), 1)]
    if step_: out += [col(rbox((0, .08, 2.0), (w + 2.4, .30, 1.5), .05, 'lime'), LIME * .97), col(rbox((0, -.02, 3.0), (w + 3.2, .20, 1.2), .05, 'lime'), LIME * .93)] + [lathe([(0, .0), (.02, .5), (.10, .42), (.7, .36), (.8, .5), (.9, .44), (.8, 0)], 'lime', 10, 'y', (s * 2.0, .20, 1.95)) for s in (-1, 1)]
    return out


def drum(): return [lathe([(-.9, 0), (-.9, .93), (-.84, 1.0), (.84, 1.0), (.9, .93), (.9, 0)], 'lime', 16, 'x', angle=30), col(lathe([(-.5, 1.005), (-.2, 1.005)], 'pnt', 16, 'x'), BLUE), col(lathe([(-.2, 1.005), (-.05, 1.005)], 'pnt', 16, 'x'), GOLD)]      # broken-off piece of a column, lying along X
def mound(): return [q.moved(np.diag([1, .97, 1])) for q in drifts_()]


# ------------------------------------------------------------------ people and animals
def man(k):      # 2.15 high with the sun helmet, faces +Z; shirt in the instance's colour. 0 with a spade, 1 bent over, digging, 2 carrying a basket, 3 with a drawing board
    sk = ((.72, .46, .32), (.44, .27, .18), (.56, .35, .23), (.80, .58, .44))[k]; tr = ((.62, .54, .40), (.42, .36, .28), (.70, .64, .52), (.48, .44, .38))[k]; b = .75 if k == 1 else 0; M = rot('x', b); H = np.array((0, .92, 0)); up = lambda ps: [p.moved(M, H - M @ H) for p in ps]
    legs = [lit(col(tube([(s * .11, .95, 0), (s * .14, .5, .05 + .05 * s), (s * .15, .06, .10 * s)], [.125, .10, .08], 'any', 6), tr), .5) for s in (-1, 1)] + [col(bx((s * .15, .05, .06 + .10 * s), (.13, .10, .32), 'any', skip=('-y',)), (.24, .15, .09)) for s in (-1, 1)]
    body = [col(lathe([(.86, .20), (1.02, .23), (1.40, .28), (1.56, .23), (1.63, .09)], 'cloth', 9, 'y', angle=60).moved(np.diag([1.05, 1, .70])), (1, 1, 1)), col(lathe([(.88, .235), (.96, .24)], 'any', 9, 'y').moved(np.diag([1.02, 1, .72])), (.26, .15, .08)), col(ball((0, 1.80, .02), .165, 'any', 8, 6, (.95, 1.12, 1)), sk), col(lit(tube([(0, 1.55, 0), (0, 1.72, 0)], .07, 'any', 5, caps=False), .5), sk), col(lathe([(1.86, .33), (1.89, .335), (1.93, .21), (2.05, .185), (2.13, .10), (2.15, 0)], 'any', 12, 'y').moved(np.diag([1, 1, 1.12])), (.90, .83, .66)), col(lathe([(1.925, .218), (1.965, .212)], 'any', 12, 'y').moved(np.diag([1, 1, 1.12])), (.45, .26, .14))]
    A = [[((-.27, 1.50, 0), (-.36, 1.22, .10), (-.12, 1.12, .34)), ((.27, 1.50, 0), (.38, 1.25, .08), (.20, 1.35, .36))], [((-.27, 1.50, 0), (-.30, 1.25, .28), (-.08, 1.0, .50)), ((.27, 1.50, 0), (.30, 1.35, .30), (.10, 1.25, .52))], [((s * .27, 1.50, 0), (s * .38, 1.22, .12), (s * .24, 1.12, .42)) for s in (-1, 1)], [((-.27, 1.50, 0), (-.36, 1.22, .08), (-.16, 1.18, .36)), ((.27, 1.50, 0), (.36, 1.24, .10), (.05, 1.30, .40))]][k]
    for a in A: body += [tube(a[:2], [.085, .07], 'cloth', 5), col(tube(a[1:], [.06, .05], 'any', 5), sk), col(ball(a[2], .065, 'any', 5, 3), sk)]
    if k == 0: body += [tube([(.22, .02, .42), (.16, 1.75, .36)], .035, 'plank', 4), bx((.22, .16, .42), (.26, .36, .05), 'iron')]
    if k == 1: body += [tube([(-.3, .55, .62), (.2, 1.4, .50)], .035, 'plank', 4), bx((-.42, .36, .66), (.24, .34, .05), 'iron', rot('z', -.5))]
    if k == 2: body += [q.moved(t=(0, 1.02, .52)) for q in basket()]
    if k == 3: body += [col(bx((-.02, 1.28, .44), (.46, .04, .34), 'any', rot('x', -.5)), (.58, .40, .23)), col(bx((-.02, 1.31, .44), (.38, .02, .28), 'any', rot('x', -.5)), (.95, .93, .86))]
    q = legs + up(body); return [q[2 + 2]] + q[:4] + q[5:]


def basket():      # .9 across, .5 high
    return [lathe([(0, 0), (0, .28), (.42, .43), (.48, .46), (.50, .40), (.34, .34)], 'rope', 11, 'y', angle=40).tint(lambda x, y, z: np.tile((.72, .54, .32), (len(x), 1)) * (.85 + .2 * (np.sin(y * 46) > 0))[:, None]), col(ball((0, .34, 0), .37, 'sand_', 9, 4, (1, .45, 1)), (.80, .62, .40))]


def couch():      # camel lying down with a red blanket, 3.6 long, 2.6 high, faces +X
    f = Field((-1.7, 2.5), (-.03, 2.6), (-.85, .85), .06); c0 = np.array((.76, .56, .34)); d = smin(E(f, (-.35, .72, 0), (1.25, .66, .66)), E(f, (.55, .75, 0), (.75, .58, .58)), .3); d = smin(d, E(f, (-.15, 1.38, 0), (.62, .56, .38)), .25); d = smin(d, chain(f, [(1.0, .85, 0, .34), (1.62, .80, 0, .25), (1.85, 1.35, 0, .20), (1.80, 1.98, 0, .17)], .12), .2); d = smin(d, chain(f, [(1.80, 2.08, 0, .20), (2.12, 2.03, 0, .15), (2.32, 1.95, 0, .12)], .08), .06)
    for s in (-1, 1): d = smin(d, chain(f, [(-1.0, .55, s * .50, .30), (-.35, .22, s * .62, .17), (-1.15, .14, s * .60, .12)], .05), .1); d = smin(d, chain(f, [(.75, .55, s * .42, .22), (1.25, .20, s * .46, .14), (.55, .12, s * .46, .11)], .05), .08); d = smin(d, cap(f, (1.70, 2.20, s * .11), (1.62, 2.36, s * .20), .085, .055), .03)
    out = [solid(f, np.maximum(d, -f.Y), 'hide', 900, sym=False, hard=70, longest=1.2).tint(lambda x, y, z: lay(np.tile(c0, (len(x), 1)) * (.93 + .08 * wob(x * 2, y * 2, z * 2))[:, None], c0 * .70, .7 * ((y > 1.75) & (x < 1.5) | (x > 2.15))))]
    r = smax(d - .07, np.abs(f.X + .2) - .72, .06); r = np.maximum(r, .55 - f.Y); R = solid(f, r, 'any', 220, sym=False, hard=55, longest=1.4)
    for q in (-.78, -.62, -.30, -.10, .22, .38): R = split(R, lambda x, y, z: x, q)
    return out + [facet(R, lambda x, y, z: (.92, .72, .28) if -.78 < x < -.62 or .22 < x < .38 else (.93, .88, .76) if -.30 < x < -.10 else (.70, .16, .12))] + [ball((1.95, 2.10, s * .15), .04, 'dark', 5, 3) for s in (-1, 1)] + [lit(tube([(2.2, 2.0, .13), (1.8, 1.9, .22), (1.2, 1.2, .34)], .022, 'rope', 3), .5)]


def mulecart():      # two-wheeled cart with crates and a sack at the origin, the mule in front towards -X; 7 long
    out = [bx((0, 1.25, 0), (3.1, .16, 1.7), 'plank')] + [bx((0, 1.62 + .0, s * .84), (3.1, .56, .09), 'plank') for s in (-1, 1)] + [bx((1.52, 1.6, 0), (.09, .56, 1.7), 'plank')] + [bx((x, 1.6, s * .90), (.12, .72, .08), 'timber') for x in (-1.3, 0, 1.3) for s in (-1, 1)] + [tube([(1.2, 1.18, s * .55), (-1.5, 1.18, s * .55), (-4.2, 1.42, s * .56)], .07, 'timber', 5) for s in (-1, 1)] + [tube([(-.2, 1.0, -1.15), (-.2, 1.0, 1.15)], .08, 'iron', 6)]
    for s in (-1, 1): z = s * 1.08; out += [tube([(-.2 + .94 * cos(a), 1.0 + .94 * sin(a), z) for a in np.linspace(0, TAU, 17)[:-1]], .075, 'timber', 5, True), lathe([(-.14, 0), (-.13, .17), (.13, .17), (.14, 0)], 'timber', 8, 'z', (-.2, 1.0, z))] + [lit(tube([(-.2, 1.0, z), (-.2 + .9 * cos(a), 1.0 + .9 * sin(a), z)], .045, 'plank', 4), .5) for a in np.arange(8) / 8 * TAU]
    out += tomb.crate(1.1, .8, .8, .75, 1.33, .30, .1) + tomb.crate(.8, .6, .6, .8, 1.33, -.42, -.2, True) + at(sack(), -.6, 1.33, .1, .3, 1.0)
    f = Field((-5.9, -2.2), (-.03, 3.0), (-.65, .65), .06); d = smin(E(f, (-3.1, 1.52, 0), (.72, .50, .42)), E(f, (-4.0, 1.55, 0), (.62, .48, .38)), .2); d = smin(d, chain(f, [(-4.3, 1.70, 0, .32), (-4.80, 2.20, 0, .20), (-4.92, 2.42, 0, .19)], .1), .15); d = smin(d, chain(f, [(-4.95, 2.45, 0, .20), (-5.35, 2.18, 0, .15), (-5.55, 2.02, 0, .13)], .06), .06)
    for s in (-1, 1):
        d = smin(d, cap(f, (-4.86, 2.58, s * .10), (-4.76, 2.95, s * .20), .07, .03), .03); d = smin(d, chain(f, [(-4.15, 1.3, s * .22, .17), (-4.18 + .1 * s, .70, s * .24, .095), (-4.18 + .16 * s, .08, s * .24, .09)], .04), .08); d = smin(d, chain(f, [(-2.85, 1.4, s * .24, .24), (-2.68 - .08 * s, .75, s * .26, .10), (-2.80 - .1 * s, .08, s * .26, .09)], .04), .08)
    d = smin(d, chain(f, [(-2.45, 1.7, 0, .06), (-2.35, 1.1, 0, .05), (-2.38, .75, 0, .08)], .04), .05); c = np.array((.44, .35, .28)); out.append(solid(f, np.maximum(d, -f.Y), 'hide', 900, sym=False, hard=70, longest=1.2).tint(lambda x, y, z: lay(np.tile(c, (len(x), 1)) * (.92 + .1 * wob(x * 2, y * 2, z * 2))[:, None], (.80, .72, .62), .8 * (x < -5.38)) * np.where((y < .16) | (y > 2.0) & (x > -4.86), .5, 1)[:, None]))
    return out + [col(bx((-3.55, 2.02, 0), (.7, .08, .8), 'any'), RED), tube([(-3.95, 1.55 + .52 * sin(a), .47 * cos(a)) for a in np.linspace(0, TAU, 11)[:-1]], .05, 'timber', 4, True)] + [ball((-5.08, 2.52, s * .17), .035, 'dark', 5, 3) for s in (-1, 1)]


def sack():      # 1.2 long, .65 high
    f = Field((-.8, .8), (-.03, .8), (-.6, .6), .06); d = f.ball((0, .30, 0), 1, (.62, .36, .42)); d = smin(d, E(f, (.60, .42, 0), (.16, .13, .22)), .08); return [solid(f, np.maximum(d + nz(f, .03, 2), -f.Y), 'cloth', 110, sym=False, hard=70, longest=.6), col(tube([(.50, .40 + .15 * cos(a), .17 * sin(a)) for a in np.linspace(0, TAU, 8)[:-1]], .03, 'rope', 4, True), (.6, .45, .28))]


# ------------------------------------------------------------------ camp
def tent():      # ridge along X, 5.5 long, 3.8 wide, 3 high, open towards +X; canvas in the instance's colour, sagging, with guy ropes
    n, m = 7, 5; out = []; X = np.linspace(-2.75, 2.75, n)
    for s in (-1, 1):
        P = [[(x * (1 + .03 * v), 3.0 * (1 - v) + .02 - .16 * sin(PI * v) - .12 * (1 - v) * cos(x / 2.75 * PI / 2) + (.04 * cos(x * 3.4) * v), s * (1.9 * v + .16 * sin(PI * v) * 0)) for x in X] for v in np.linspace(0, 1, m)]; g = grid_part(np.array(P), 'cloth', 60, False); g = g if g.N[..., 1].mean() > 0 else Part(g.V, g.F[:, ::-1], -g.N[:, ::-1], g.mat); out += [col(g, (1, 1, 1)), lit(col(Part(g.V - [0, .03, 0], g.F[:, ::-1], -g.N[:, ::-1], 'cloth'), (.62, .60, .56)), .4)]
        out.append(col(bx((0, .10, s * 1.93), (5.6, .2, .06), 'cloth'), (.75, .72, .68)))
        for x in (-2.7, 0, 2.7): out += [lit(tube([(x, .75 if x else .9, s * 1.45), (x * 1.12, .05, s * 2.75)], .022, 'rope', 3), .6), tube([(x * 1.12, .28, s * 2.72), (x * 1.12, -.1, s * 2.78)], .05, 'plank', 4)]
    def tri(pts, c, k=.5): P = np.array(pts, float); N = np.cross(P[1] - P[0], P[2] - P[0]); N /= np.linalg.norm(N); return [lit(col(Part(P, [[0, 1, 2]], np.tile(N, (1, 3, 1)), 'cloth'), c), k), lit(col(Part(P, [[0, 2, 1]], np.tile(-N, (1, 3, 1)), 'cloth'), c), k)]
    out += tri([(-2.7, 2.95, 0), (-2.75, 0, -1.88), (-2.75, 0, 1.88)], (.92, .90, .86)) + tri([(1.3, 2.7, 0), (1.3, 0, 1.75), (1.3, 0, -1.75)], (.16, .12, .09), .4)
    for s in (-1, 1): out += tri([(2.72, 2.95, 0), (2.78, 0, s * 1.88), (3.25, 0, s * 1.15)], (.95, .93, .90)) + tri([(2.72, 2.95, 0), (3.25, 0, s * 1.15), (3.02, .9, s * .95)], (.88, .86, .82))
    return out + [tube([(x, 0, 0), (x, 3.35, 0)], .06, 'plank', 5) for x in (-2.72, 2.72)] + [col(bx((.6, .30, -.9), (2.2, .16, .8), 'linen'), (.74, .66, .50)), col(bx((.6, .16, -.9), (2.1, .28, .7), 'timber'), (.4, .26, .15))]


def mess():      # big tent 7 x 5 with a hipped roof and red scallops, door towards +Z, 3.9 high
    out = [col(bx((0, 1.0, 0), (6.9, 2.0, 4.9), 'linen'), (.94, .90, .80))]; R = [((-3.65, 2.0, -2.65), (3.65, 2.0, -2.65)), ((3.65, 2.0, -2.65), (3.65, 2.0, 2.65)), ((3.65, 2.0, 2.65), (-3.65, 2.0, 2.65)), ((-3.65, 2.0, 2.65), (-3.65, 2.0, -2.65))]
    for a, b in R:
        a, b = np.array(a), np.array(b); P = [[(a + (b - a) * u) * (1 - v) + np.array(((-.8 + 1.6 * (u if abs(b[0] - a[0]) > 1 else .5) * (1 if b[0] >= a[0] else -1) + (1.6 if b[0] < a[0] - 1 else 0) if abs(b[0] - a[0]) > 1 else np.sign(a[0]) * .8), 3.9, 0)) * v - np.array((0, .28 * sin(PI * v) + .06 * sin(PI * u) * (1 - v), 0)) for u in np.linspace(0, 1, 7)] for v in np.linspace(0, 1, 5)]
        g = grid_part(np.array(P), 'linen', 60, False); g = g if g.N[..., 1].mean() > 0 else Part(g.V, g.F[:, ::-1], -g.N[:, ::-1], g.mat); out.append(col(g, (.93, .87, .74))); L = np.linalg.norm(b - a); n = int(L / .62); o = np.cross((b - a) / L, (0, 1, 0)); o = o if o @ (a + b) > 0 else -o
        for i in range(n): c0, c1 = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; q = np.array([c0, c1, c1 - (0, .28, 0), (c0 + c1) / 2 - (0, .46, 0), c0 - (0, .28, 0)]) + o * .03; T = [[0, 1, 2], [0, 2, 3], [0, 3, 4]]; T = T if np.cross(q[1] - q[0], q[2] - q[0]) @ o > 0 else [t[::-1] for t in T]; out.append(lit(col(Part(q, T, np.tile(o, (3, 3, 1)), 'linen'), RED if i % 2 else CREAM), .8))
    for x in (-3.45, 3.45):
        for z in (-2.45, 2.45): out += [tube([(x, 0, z), (x, 2.05, z)], .07, 'plank', 5), tube([(x * 1.05, 2.0, z * 1.05), (x * 1.36, .05, z * 1.4)], .022, 'rope', 3)]
    return out + [lit(col(bx((0, .85, 2.46), (1.5, 1.7, .06), 'dark'), (.14, .10, .07)), .5), col(bx((-.95, .85, 2.62), (.5, 1.7, .10), 'linen', rot('y', .5)), (.88, .83, .72)), col(bx((.95, .85, 2.62), (.5, 1.7, .10), 'linen', rot('y', -.5)), (.88, .83, .72)), tube([(0, 3.8, 0), (0, 4.5, 0)], .05, 'plank', 5), ball((0, 4.55, 0), .11, 'gilt', 7, 5)] + tomb.crate(1.1, .8, .8, 2.3, 0, 3.0, .2) + at(sack(), -2.2, 0, 3.0, .5)


def finds():      # table full of finds under an awning, 6.4 x 3.6
    out = [bx((0, 1.08, 0), (5.0, .12, 1.7), 'plank')] + [lit(bx((x, .52, z), (.12, 1.04, .12), 'timber'), .5) for x in (-2.35, 2.35) for z in (-.7, .7)]
    for i, (x, z, s, k) in enumerate(((-2.1, -.2, .42, 0), (-1.5, .35, .36, 1), (-.95, -.25, .46, 2), (-.3, .3, .34, 4), (1.9, -.2, .40, 5), (2.2, .4, .30, 3))): out += at(tomb.vase_low(k), x, 1.14, z, i, s)
    out += at(tomb.mummy(1.3, (.12, .56, .58), BLUE, 180, False, 'pnt'), .55, 1.14, -.1, 1.3) + [col(bx((1.15, 1.16, .35), (.55, .02, .42), 'any', rot('y', .3)), (.95, .93, .86))]
    P = [[(x, 3.0 + (.32 if j == 2 else .10 if j in (1, 3) else -.18) - .14 * sin(PI * (x + 3.2) / 6.4), z) for x in np.linspace(-3.2, 3.2, 8)] for j, z in enumerate((-1.95, -1.0, 0, 1.0, 1.95))]; g = grid_part(np.array(P), 'linen', 60, False); g = g if g.N[..., 1].mean() > 0 else Part(g.V, g.F[:, ::-1], -g.N[:, ::-1], g.mat); out += [facet(g, lambda x, y, z: (.95, .90, .80)), lit(col(Part(g.V - [0, .03, 0], g.F[:, ::-1], -g.N[:, ::-1], 'linen'), (.6, .56, .48)), .4)]
    return out + [tube([(x, 0, z), (x, 3.0 if z else 3.4, z)], .055, 'plank', 5) for x in (-3.1, 3.1) for z in (-1.8, 0, 1.8)] + [lit(tube([(x, 2.9, s * 1.9), (x * 1.15, .03, s * 3.0)], .02, 'rope', 3), .6) for x in (-3.1, 3.1) for s in (-1, 1)] + [col(bx((x, 2.72, s * 1.96), (6.4, .24, .04), 'linen'), RED) for x in (0,) for s in (-1, 1)]


def crate1(): return tomb.crate(1.0, .8, .8, 0, 0, 0)
def jar1():      # storage jar, 1.82 high, clay in the instance's colour, painted band
    return [col(lathe([(0, 0), (.02, .16), (.45, .44), (.92, .48), (1.35, .30), (1.58, .17), (1.76, .22), (1.82, .19), (1.6, .10)], 'potc', 12, 'y', angle=50), (1, 1, 1)), col(lathe([(1.02, .444), (1.12, .402)], 'potc', 12, 'y'), (.35, .30, .26)), col(tube([(.15, 1.62, 0), (.42, 1.55, 0), (.38, 1.2, 0)], .04, 'potc', 4), (.9, .9, .9)), col(tube([(-.15, 1.62, 0), (-.42, 1.55, 0), (-.38, 1.2, 0)], .04, 'potc', 4), (.9, .9, .9))]


def pole():      # 7 high, gilded ball
    return [tube([(0, -.1, 0), (0, 6.9, 0)], [.11, .08], 'plank', 7), ball((0, 6.98, 0), .16, 'gilt', 8, 6), lathe([(0, .32), (.12, .28), (.3, .12)], 'lime', 8, 'y')]


def hoist():      # three poles 6.4 high with feet at a radius of 3.3, a pulley, a rope and a basket
    T = np.array((0, 6.4, 0)); out = []
    for k in range(3): a = k * TAU / 3 + .5; q = np.array((3.3 * cos(a), -.2, 3.3 * sin(a))); out += [tube([q, T + (T - q) * .06], [.13, .10], 'plank', 6), lathe([(-.1, .3), (.12, .24), (.13, 0)], 'lime', 7, 'y', (q[0], 0, q[2]))]
    return out + [tube([(.18 * cos(a), 6.28 + .05 * i, .18 * sin(a)) for i in range(3) for a in np.linspace(0, TAU, 7)[:-1]], .05, 'rope', 4), lathe([(-.09, .28), (-.04, .22), (.04, .22), (.09, .28)], 'iron', 10, 'z', (0, 5.95, 0)), tube([(.24, 5.95, 0), (.24, 2.7, 0)], .03, 'rope', 4), tube([(-.24, 5.95, 0), (-1.6, 3.2, 1.2), (-2.2, 1.0, 2.0)], .03, 'rope', 4)] + at(basket(), .24, 1.95, 0, 0, 1.1) + [lit(tube([(.24 + s * .48, 2.40, 0), (.24, 2.95, 0)], .02, 'rope', 3), .6) for s in (-1, 1)]


def earthpit(w, d, D, rim=1.9, seed=1, mat='earth', lift=.16):      # hole w x d cut into the ground, D deep, with a trodden rim that hides the cut in the sand
    out = []; a, b = w / 2, d / 2; rg = np.random.default_rng(seed); n = max(3, round(w / 1.6)); m = max(2, round(d / 1.6))
    ring = lambda o, y, j=0.: [(-a - o, y + rg.uniform(-j, j), -b - o + (d + 2 * o) * i / m) for i in range(m, 0, -1)] + [(-a - o + (w + 2 * o) * i / n, y + rg.uniform(-j, j), -b - o) for i in range(n)] + [(a + o, y + rg.uniform(-j, j), -b - o + (d + 2 * o) * i / m) for i in range(m)] + [(a + o - (w + 2 * o) * i / n, y + rg.uniform(-j, j), b + o) for i in range(n)]
    R = [ring(rim, -.55), ring(rim * .62, lift * .7, .05), ring(.25, lift, .05), ring(0, lift - .10)]; q = grid_part(np.array([r + r[:1] for r in R]), 'sand_', 60, False); q = q if q.N[..., 1].mean() > 0 else Part(q.V, q.F[:, ::-1], -q.N[:, ::-1], q.mat); out.append(col(q, (.88, .69, .44)))
    K = 3; W = [ring(-.10 * k / K * D / 2, lift - .10 - (D + lift - .10) * k / K, .0) for k in range(K + 1)]
    for k in range(K): q = grid_part(np.array([W[k] + W[k][:1], W[k + 1] + W[k + 1][:1]]), mat, 20, False); c = q.V[q.F].mean(1); inn = (q.N[:, 0] * -c * [1, 0, 1]).sum(1).mean(); q = q if inn > 0 else Part(q.V, q.F[:, ::-1], -q.N[:, ::-1], q.mat); out.append(lit(col(q, np.array((.70, .50, .32)) * (1.08, .92, .78)[k]), (.7, .55, .45)[k]))
    o = .05 * D; f = bx((0, -D - .05, 0), (w - 2 * o + .1, .1, d - 2 * o + .1), mat, skip=('-y', '-x', '+x', '-z', '+z')); return out + [lit(col(f, (.52, .36, .23)), .6)]


def trench():      # excavation 10 x 5, 1.7 deep, with a mosaic floor, jars, a skeleton, a ladder and a rope fence 12 x 7.5 around it
    D = 1.7; out = earthpit(10, 5, D, 1.7, 3); rg = np.random.default_rng(6)
    for i in range(9):      # mosaic floor coming to light
        for j in range(6): out.append(lit(col(bx((-3.9 + i * .42, -D + .03, -1.4 + j * .42), (.38, .05, .38), 'pnt', skip=('-y',)), [(TURQ, CREAM)[(i + j) % 2], BLUE, RED][0 if 1 < j < 4 and 1 < i < 7 else 1 + (i + j) % 2]), .8)) if rg.uniform() > .12 else None
    for i, (x, z, k) in enumerate(((3.9, -1.6, 0), (3.1, -1.8, 1), (4.0, -.7, 2), (2.6, -1.1, 5))): out += [q.moved(rot('z', .5 * (i % 2)) * .55, (x, -D + .1, z)) for q in tomb.vase_low(k)]
    out += [col(ball((1.2, -D + .16, .9), .17, 'bone', 8, 6, (1.2, 1, .95)), CREAM), tube([(1.4, -D + .10, .9), (2.6, -D + .10, .95)], .06, 'bone', 5)] + [lit(tube([(1.55 + i * .13, -D + .08, .9 - .22), (1.55 + i * .13, -D + .22, .9), (1.55 + i * .13, -D + .08, .9 + .22)], .03, 'bone', 4), .7) for i in range(5)] + [lit(tube([(2.6, -D + .1, .95), (3.1, -D + .1, .95 + s * .16), (3.7, -D + .1, .95 + s * .12)], .05, 'bone', 4), .7) for s in (-1, 1)]
    out += [tube([(-4.6 + s * .28, -D, .9), (-4.6 + s * .28 - .4, .95, 2.75)], .055, 'plank', 4) for s in (-1, 1)] + [lit(tube([(-4.88 - .4 * t, -D + 2.65 * t, .9 + 1.85 * t), (-4.32 - .4 * t, -D + 2.65 * t, .9 + 1.85 * t)], .04, 'plank', 4), .6) for t in np.linspace(.1, .95, 6)] + [bx((2.2, .22, 0), (.9, .10, 6.2), 'plank')]
    P = [(-6 + 3 * i, s * 3.75) for i in range(5) for s in (-1, 1)] + [(s * 6, z) for s in (-1, 1) for z in (-1.25, 1.25)]; out += [tube([(x, -.3, z), (x, 1.05, z)], [.07, .05], 'plank', 5) for x, z in P]
    L = [[(-6 + 3 * i, 3.75 * s) for i in range(5)] for s in (-1, 1)] + [[(s * 6, z) for z in (-3.75, -1.25, 1.25, 3.75)] for s in (-1, 1)]
    for q in L: out += [lit(tube([(a[0], .92, a[1]), ((a[0] + b[0]) / 2, .74, (a[1] + b[1]) / 2), (b[0], .92, b[1])], .028, 'rope', 3), .8) for a, b in zip(q, q[1:])]
    return out


def digsite():      # survey grid 16 x 12: twelve squares of 4 x 4, five of them dug out to different depths; middle at the origin
    H = np.zeros((4, 3));
    for (i, j), v in {(0, 0): .9, (1, 1): 1.5, (3, 1): .6, (3, 2): 1.2, (1, 2): .8}.items(): H[i, j] = v
    y0 = .34; out = [];  R = [[(sx * (8 + o), y, sz * (6 + o)) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))] for o, y in ((2.4, -.7), (1.2, y0 - .02), (.0, y0))]; q = grid_part(np.array(R), 'sand_', 40, False); q = q if q.N[..., 1].mean() > 0 else Part(q.V, q.F[:, ::-1], -q.N[:, ::-1], q.mat); out.append(col(q, (.88, .69, .44)))
    flat = lambda x, z, w, d, y, c, k=.8: lit(col(bx((x, y - .05, z), (w, .1, d), 'earth', skip=('-y', '-x', '+x', '-z', '+z')), c), k)
    for i in range(4):
        for j in range(3):
            x, z, v = -6 + 4 * i, -4 + 4 * j, H[i, j]
            if v == 0: out.append(flat(x, z, 4, 4, y0, (.86, .67, .43), 1)); continue
            w = 3.3; out += [flat(x + s * (2 - .175), z, .35, 4, y0, (.90, .73, .49), 1) for s in (-1, 1)] + [flat(x, z + s * (2 - .175), w, .35, y0, (.90, .73, .49), 1) for s in (-1, 1)] + [flat(x, z, w, w, y0 - v, (.60, .42, .27), .7)]
            for n, (ax, s) in enumerate((('x', 1), ('x', -1), ('z', 1), ('z', -1))):
                for k in range(2): h = v / 2; y = y0 - v + h * (k + .5); c = (x + s * w / 2, y, z) if ax == 'x' else (x, y, z + s * w / 2); out.append(lit(col(bx((c[0] + (s * .05 if ax == 'x' else 0), y, c[2] + (s * .05 if ax == 'z' else 0)), (.1, h, w) if ax == 'x' else (w, h, .1), 'earth', skip=('-y', '+y') + (('+x' if s > 0 else '-x',) if ax == 'x' else ('+z' if s > 0 else '-z',))), ((.52, .35, .22), (.74, .54, .34))[k]), .6))
    for i in range(5): out += [lit(tube([(-8 + 4 * i, y0 + .16, -6), (-8 + 4 * i, y0 + .16, 6)], .022, 'rope', 3), 1)]
    for j in range(4): out += [lit(tube([(-8, y0 + .17, -6 + 4 * j), (8, y0 + .17, -6 + 4 * j)], .022, 'rope', 3), 1)]
    out += [tube([(-8 + 4 * i, y0 - .1, -6 + 4 * j), (-8 + 4 * i, y0 + .42, -6 + 4 * j)], .05, 'plank', 4) for i in range(5) for j in range(4)]
    for x, z, v, ps in ((-6, -4, .9, at(tomb.vase_low(0), .6, 0, .4, 0, .5) + at(tomb.vase_low(4), -.7, 0, -.5, 0, .45)), (-2, 0, 1.5, at(tomb.mummy(2.6, GOLD, BLUE, 260, False, 'gilt'), 0, .02, 0, .8)), (6, 0, .6, [col(bx((i * .7 - .7, .1, .2), (.62, .22, .9), 'lime'), LIME) for i in range(3)]), (6, 4, 1.2, [q.moved(np.diag([1, .9, 1]) @ rot('y', .5), (0, 0, 0)) for q in tomb.stone(1)] + at(tomb.shabti(7, 'pnt'), .9, 0, .8, .4, .7)), (-2, 4, .8, [col(rbox((0, .2, 0), (2.4, .4, .5), .06, 'lime'), LIME), col(rbox((.9, .2, .7), (.5, .4, 1.4), .06, 'lime'), LIME)])): out += at(ps, x, y0 - v, z)
    return out


def survey():      # theodolite on its tripod, a red sunshade behind it at (-2, -2), a folding table
    out = [tube([(0, 1.5, 0), (.62 * cos(a), 0, .62 * sin(a))], .035, 'plank', 4) for a in (0, 2.1, 4.2)] + [lathe([(1.45, .16), (1.55, .16), (1.62, .08)], 'gilt', 9, 'y'), lathe([(-.34, .06), (-.28, .10), (.22, .10), (.34, .13), (.36, .08)], 'gilt', 9, 'z', (0, 1.78, 0)), bx((0, 1.68, 0), (.26, .2, .1), 'iron'), tube([(-2, 0, -2), (-2, 2.75, -2)], .045, 'plank', 5), ball((-2, 2.95, -2), .07, 'gilt', 6, 4)]
    for i in range(10): a0, a1 = i * TAU / 10, (i + 1) * TAU / 10; P = [[(-2 + r * cos(a), y, -2 + r * sin(a)) for a in (a0, a1)] for r, y in ((.02, 2.92), (.8, 2.74), (1.55, 2.38))]; g = grid_part(np.array(P), 'linen', 40, False); g = g if g.N[..., 1].mean() > 0 else Part(g.V, g.F[:, ::-1], -g.N[:, ::-1], g.mat); out += [col(g, RED if i % 2 else CREAM), lit(col(Part(g.V - [0, .02, 0], g.F[:, ::-1], -g.N[:, ::-1], 'linen'), (.4, .16, .1)), .4)]
    return out + [bx((-2.9, .72, -1.4), (1.2, .07, .8), 'plank'), col(bx((-2.9, .77, -1.4), (.8, .02, .55), 'any', rot('y', .2)), (.95, .93, .86))] + [lit(tube([(-2.9 + sx * .5, 0, -1.4 + sz * .3), (-2.9 - sx * .3, .7, -1.4 + sz * .3)], .03, 'plank', 4), .6) for sx in (-1, 1) for sz in (-1, 1)]


def stairs(L, w, D, n, door=True):      # stairway cut into the rock, L long along X, w wide, going down towards -X to a painted door; ground at y = 0
    out = []; a, b = L / 2, w / 2; T = 1.75; rg = np.random.default_rng(3)
    x = -a - T
    while x < a + .2: l = min(rg.uniform(1.8, 2.6), a + .6 - x); [out.append(col(rbox((x + l / 2, -.35, s * (b + T / 2)), (l - .06, 1.1, T), .08, 'lime'), LIME * rg.uniform(.92, 1.08))) for s in (-1, 1)]; x += l
    out += [col(rbox((-a - T / 2, -.10, z), (T, 1.6, w / 2 - .06), .08, 'lime'), LIME * 1.04) for z in (-w / 4, w / 4)]; W = L * .80; s0 = a - W
    for i in range(n): x0 = a - W * i / n; y = -D * (i + .55) / n; out.append(lit(col(bx((x0 - W / n / 2, y - .5, 0), (W / n + .02, 1.0, w), 'lime', skip=('-y', '-z', '+z', '+x')), LIME * (1.02 - .035 * i)), max(.35, .85 - .05 * i)))
    for s in (-1, 1):
        for k in range(3): y0, y1 = -D * (k + 1) / 3 - .3, -D * k / 3 - (.0 if k else -.1); out.append(lit(col(bx((0, (y0 + y1) / 2, s * (b + .04)), (L, y1 - y0, .08), 'lime', skip=('-x', '+x', '-y', '+y', '+z' if s > 0 else '-z')), LIME * (.86, .72, .58)[k]), (.7, .5, .38)[k]))
        out.append(lit(col(bx((-a * .2, -D * .55, s * (b - .012)), (L * .7, .16, .03), 'pnt'), (RED, BLUE)[s > 0]), .5))
    x1 = -a + .02; out += [lit(col(bx((s0 / 2 - a / 2, -D - .04, 0), (s0 + a, .1, w), 'lime', skip=('-y',)), LIME * .66), .45), lit(col(bx((x1, -D / 2, 0), (.06, D, w), 'lime', skip=('-x', '-y', '+y')), LIME * .74), .5)]
    if door: h = D * .62; out += [lit(col(bx((x1 + .05, -D + h / 2, 0), (.06, h, w * .42), 'dark'), BLACK), .4)] + [lit(col(bx((x1 + .08, -D + h / 2, s * w * .25), (.10, h, w * .10), 'pnt'), CREAM), .7) for s in (-1, 1)] + [lit(col(bx((x1 + .08, -D + h + .14, 0), (.12, .28, w * .62), 'pnt'), BLUE), .7), lit(col(disc(.16, .16, 'pnt', 9, 'x', (x1 + .08, -D + h + .14, 0)), RED), .9), lit(col(ball((x1 + .5, -D + .35, w * .36), .12, 'flame', 6, 4, (1, 1.7, 1)), (1, .7, .3)), 1)]
    return out


def dighouse():      # mud-brick house of the expedition, 9 x 6, 3.4 high and a dome, door towards +Z, yard with walls and a pergola
    f = Field((-4.9, 4.9), (-.3, 4.0), (-3.4, 3.4), .13); d = smax(smax(np.abs(f.X) - 4.5 + .05 * f.Y, np.abs(f.Z) - 3.0 + .05 * f.Y, .3), np.abs(f.Y - 1.6) - 2.0, .2); d = np.maximum(d, -smax(smax(np.abs(f.X) - 4.0, np.abs(f.Z) - 2.5, .1), 3.05 - f.Y, .05)); c = np.array((.74, .55, .37)); tc = stone(c, 1.1)
    for x, w, y, h in ((-1.5, .65, .9, 1.05), (-3.5, .35, 2.0, .40), (1.0, .35, 2.0, .40), (3.0, .35, 2.0, .40)): d = np.maximum(d, -np.maximum(np.maximum(np.abs(f.X - x) - w, np.abs(f.Y - y) - h), 2.45 - f.Z))
    out = [solid(f, d + nz(f, .03, .9), 'mud', 900, sym=False, hard=48, longest=4).tint(tc)]; g = Field((-.3, 5.0), (2.7, 5.3), (-2.4, 2.4), .12); o = smax(g.ball((2.4, 3.1, 0), 2.05) + nz(g, .03), 2.8 - g.Y, .1); out.append(solid(g, o, 'mud', 220, sym=False, hard=70, longest=2).tint(stone(c * 1.1, 1.1)))
    out += [lit(col(bx((x, y, 2.42), (w, h, .06), 'dark'), BLACK), .4) for x, w, y, h in ((-1.5, 1.5, .9, 2.2), (-3.5, .8, 2.0, .9), (1.0, .8, 2.0, .9), (3.0, .8, 2.0, .9))] + [bx((-1.5, 2.05, 2.98), (1.8, .2, .2), 'timber')] + [col(bx((x + s * .55, 2.0, 3.02), (.34, .86, .07), 'pnt'), (.16, .42, .46)) for x in (-3.5, 1.0, 3.0) for s in (-1, 1)] + [col(bx((-1.05, .95, 3.12), (.08, 1.9, .9), 'plank'), (.30, .50, .50))] + [tube([(x, 2.95, 2.7), (x, 2.95, 3.35)], .10, 'timber', 6) for x in np.linspace(-4, 4, 9)]
    for a, b in (((-4.5, 3), (-4.5, 9)), ((-4.5, 9), (3, 9)), ((4.5, 3), (4.5, 7))):
        L = math.hypot(b[0] - a[0], b[1] - a[1]); w = Field((-L / 2 - .3, L / 2 + .3), (-.3, 1.5), (-.4, .4), .10); e = smax(smax(np.abs(w.X) - L / 2 - .2, np.abs(w.Z) - .26, .1), np.maximum(w.Y - 1.15 - .10 * np.sin(w.X * 1.7) - .06 * np.sin(w.X * 4.1), -w.Y - .2), .12); out.append(solid(w, e + nz(w, .02, 1.2), 'mud', 120, sym=False, hard=55, longest=4).tint(tc).moved(rot('y', -math.atan2(b[1] - a[1], b[0] - a[0])), ((a[0] + b[0]) / 2, 0, (a[1] + b[1]) / 2)))
    out += [tube([(x, 0, z), (x, 2.5, z)], .08, 'timber', 5) for x in (.4, 4.0) for z in (5.4,)] + [tube([(x, 2.55, 2.9), (x, 2.55, 5.7)], .05, 'plank', 4) for x in np.linspace(.2, 4.2, 9)] + [tube([(.1, 2.48, 5.4), (4.3, 2.48, 5.4)], .07, 'timber', 5)] + [bx((2.2, .75, 4.3), (2.0, .1, 1.0), 'plank')] + [lit(bx((2.2 + s * .8, .37, 4.3), (.1, .74, .8), 'timber'), .5) for s in (-1, 1)]
    return out + at(tomb.vase_low(2), 3.6, 0, 6.6, 0, .6) + at(tomb.vase_low(0), -3.7, 0, 3.8, 0, .7) + at(tomb.vase_low(1), -3.0, 0, 3.7, 0, .6) + tomb.crate(1.1, .8, .8, -3.4, 0, 7.6, .3) + tomb.crate(.9, .7, .7, -3.5, .82, 7.6, -.2)


def stela():      # boundary stone 1 x 1.9, round top, painted scene, faces +Z
    P = [(-.5, 0), (.5, 0), (.5, 1.4)] + [(.5 * cos(a), 1.4 + .5 * sin(a)) for a in np.linspace(.3, PI - .3, 6)] + [(-.5, 1.4)]; out = [extr(P, -.15, .15, 'lime'), col(rbox((0, .08, 0), (1.3, .28, .6), .05, 'lime'), LIME * .95), col(disc(.16, .04, 'pnt', 9, 'z', (0, 1.62, .16)), RED)]
    for s in (-1, 1): out += [col(bx((s * .27, 1.58, .16), (.22, .12, .03), 'pnt', rot('z', s * .2)), BLUE), col(bx((s * .20, 1.05, .16), (.12, .38, .03), 'pnt'), SKIN), col(ball((s * .20, 1.31, .16), .07, 'pnt', 6, 4, (1, 1, .4)), SKIN)]
    return out + [col(bx((0, y, .16), (.8, .05, .03), 'pnt'), c) for y, c in ((.74, GOLD), (.60, BLUE), (.46, BLUE), (.32, BLUE))]


def obel(L, w0, w1, tip):      # piece of a fallen obelisk of red granite along X, broken at one end, a line of signs on each side
    f = Field((-L / 2 - .4, L / 2 + 1.0), (-.9, .9), (-.9, .9), .085); t = (f.X + L / 2) / L; h = (w0 + (w1 - w0) * t) / 2; d = smax(np.abs(f.Y) - h, np.abs(f.Z) - h, .07); br = .22 * np.sin(f.Y * 4 + 1) * np.cos(f.Z * 3.3) + .25 * f.Y; d = np.maximum(d, -(f.X + L / 2 - br - .1)) if tip else np.maximum(np.maximum(d, -L / 2 - f.X), f.X - L / 2 + .15 - br); d = np.maximum(d, f.X - L / 2) if tip else d
    out = [solid(f, d, 'rose', 260, sym=False, hard=40, longest=5)]; h1 = (w0 + w1) / 4 + .012; rg = np.random.default_rng(2)
    if tip: a = w1 / 2; P = np.array([(L / 2, -a, -a), (L / 2, a, -a), (L / 2, a, a), (L / 2, -a, a), (L / 2 + .95, 0, 0)]); T = [[0, 1, 4], [1, 2, 4], [2, 3, 4], [3, 0, 4]]; N = [np.cross(P[t[1]] - P[t[0]], P[t[2]] - P[t[0]]) for t in T]; T = [t if n[0] > 0 else t[::-1] for t, n in zip(T, N)]; N = np.array([np.repeat([(lambda v: v / np.linalg.norm(v))(np.cross(P[t[1]] - P[t[0]], P[t[2]] - P[t[0]]))], 3, 0) for t in T]); out.append(Part(P, T, N, 'gilt'))
    for M in (np.eye(3), rot('x', PI / 2)):
        for i, x in enumerate(np.arange(-L / 2 + .8, L / 2 - .5, .62)): hh = (w0 + (w1 - w0) * (x / L + .5)) / 2; q = (disc(.17, .03, 'pnt', 8, 'y', (x, hh, 0)), bx((x, hh, 0), (.10, .035, .46), 'pnt'), bx((x, hh, 0), (.34, .035, .12), 'pnt'), bx((x, hh, .1), (.30, .035, .26), 'pnt'))[int(rg.integers(4))]; out.append(lit(col(q, (.92, .70, .40)).moved(M), .8))
    return out


def bighead():      # colossal head of a king half sunk in the sand, 5.6 high, 6.2 wide, faces +Z, leaning back
    f = Field((-3.4, 3.4), (-1.4, 6.0), (-3.4, 3.7), .13); a = np.abs(f.X); hd = E(f, (0, 2.1, .2), (2.1, 2.9, 2.35)); hd = smin(hd, E(f, (0, .55, 1.0), (1.45, 1.15, 1.45)), .5); hd = smin(hd, cap(f, (0, 2.95, 2.25), (0, 1.9, 2.85), .26, .42), .18); S = lambda c, s: np.minimum(E(f, c, s), E(f, (-c[0], *c[1:]), s)); hd = smin(hd, S((.38, 1.78, 2.62), (.24, .20, .24)), .1); hd = smin(hd, S((1.0, 1.5, 1.6), (.75, .6, .75)), .35); hd = smin(hd, E(f, (0, 1.12, 2.35), (.80, .16, .36)), .08); hd = smin(hd, E(f, (0, .84, 2.30), (.66, .17, .36)), .08); hd = smax(hd, -S((.90, 2.62, 2.42), (.60, .30, .45)), .15); hd = smin(hd, S((.90, 2.60, 1.95), (.48, .24, .26)), .04); hd = smin(hd, S((.92, 3.12, 2.12), (.62, .10, .24)), .1); hd = smin(hd, S((2.12, 2.2, .3), (.24, .75, .5)), .08)
    M = rot('x', -.16); tc = lambda x, y, z: lay(np.tile(SANDST * 1.06, (len(x), 1)) * (.94 + .07 * wob(x * .9, y * .9, z * .9))[:, None], np.array(RED) * .8, .35 * ((np.abs(y - 1.0) < .30) & (np.abs(x) < .75) & (z > 2.2)))
    w = np.interp(f.Y, [-1, .5, 2.2, 4.4, 5.2], [3.1, 3.0, 2.65, 1.9, .8]); n = smax(smax(a - w, np.abs(f.Z + .75) - np.interp(f.Y, [-1, 1, 4, 5.3], [.9, 1.3, 1.9, .7]), .5), np.abs(f.Y - 2.0) - 3.2, .5); n = smax(n, -E(f, (0, 2.1, 1.2), (2.02, 2.75, 2.4)), .08); ch = (np.sqrt((f.X - 2.4) ** 2 + (f.Y - 4.6) ** 2 + (f.Z + .2) ** 2) - 1.0); n = smax(n, -ch - nz(f, .1), .1); R = solid(f, n, 'lime', 520, sym=False, hard=50, longest=3)
    for y in np.arange(-.8, 5.2, .52): R = split(R, lambda x, yy, z: yy, y)
    out = [solid(f, np.maximum(hd, -f.Y - 1.3) + nz(f, .015), 'lime', 2400, sym=False, hard=75, longest=2).tint(tc), facet(R, lambda x, y, z: np.array((.86, .66, .30)) if int(np.floor((y + .8) / .52)) % 2 else np.array((.24, .36, .58)))]
    out += [col(tube([(0, 3.9, 2.0), (0, 4.6, 2.6), (0, 5.15, 2.1)], [.30, .34, .18], 'lime', 7), (.86, .66, .30))]
    for s in (-1, 1): out += [col(ball((s * .90, 2.60, 2.10), .40, 'pnt', 12, 8, (1.05, .48, .50), ), (.93, .90, .82)), col(ball((s * .86, 2.60, 2.25), .17, 'pnt', 9, 6, (1, 1.05, .62)), (.16, .10, .07)), col(tube([(s * .40, 3.12, 2.40), (s * .70, 3.26, 2.30), (s * 1.10, 3.24, 2.12), (s * 1.50, 3.02, 1.82)], [.07, .10, .09, .05], 'pnt', 6), (.10, .17, .30)), col(tube([(s * .48, 2.60, 2.26), (s * .90, 2.80, 2.22), (s * 1.34, 2.60, 1.92), (s * 1.62, 2.56, 1.62)], [.03, .045, .045, .02], 'pnt', 5), (.10, .10, .12))]
    out = [p.moved(M, (0, .0, 0)) for p in out]
    return out + [q.moved(np.diag([5.2, .75, 4.4]), (0, .15, -.2)) for q in drifts_()]


def drifts_(): return [lathe([(0, 1.03), (.05, .98), (.35, .80), (.72, .55), (.9, .30), (1.0, 0)], 'sand_', 20, 'y', angle=70)]


def rails():      # field railway along X, 24.8 long, on sleepers, buffer stop at the end
    L = 24.8; out = [bx((0, .20, s * .55), (L, .12, .10), 'iron') for s in (-1, 1)] + [col(bx((x, .08, (.05 * sin(x * 9))), (.34, .12, 1.7), 'timber', rot('y', PI / 2 * 0 + .04 * sin(x * 5))), np.array((.46, .30, .17)) * (.9 + .15 * sin(x * 7))) for x in np.arange(-L / 2 + .4, L / 2, 1.1)]; return out + [bx((L / 2 - .1, .55, 0), (.2, .3, 1.5), 'timber')] + [bx((L / 2 - .1, .3, s * .5), (.2, .6, .2), 'timber') for s in (-1, 1)]


def wagon(tip):      # tip wagon, 1.6 long, wheels on the rails at y = 0 (rail top)
    out = [bx((0, .36, 0), (1.6, .16, .8), 'iron')] + [lathe([(-.05, 0), (-.05, .26), (.03, .26), (.05, .20), (.05, 0)], 'iron', 10, 'z', (x, .24, s * .55)) for x in (-.5, .5) for s in (-1, 1)] + [bx((x, .60, 0), (.10, .40, .7), 'iron') for x in (-.62, .62)] + [bx((s * .95, .36, 0), (.3, .12, .2), 'timber') for s in (-1, 1)]
    P = [(-.42, 0), (.42, 0), (.78, .80), (-.78, .80)]; tub = [col(extr(P, -.68, .68, 'any'), (.56, .28, .16)), col(bx((0, .80, 0), (1.66, .09, 1.46), 'iron'), (.30, .22, .18)), col(ball((0, .74, 0), .6, 'sand_', 10, 5, (1.15, .62, 1.0)), (.88, .69, .44))] + [bx((x, .42, s * .70), (.07, .80, .05), 'iron') for x in (-.3, .3) for s in (-1, 1)]
    M = rot('z', -.85) if tip else np.eye(3); return [tub[0].moved(M, (.35 if tip else 0, .62, 0))] + [q.moved(M, (.35 if tip else 0, .62, 0)) for q in tub[1:]] + out + ([q.moved(np.diag([.9, .5, .9]), (1.7, -.25, 0)) for q in drifts_()] if tip else [])


def spoil(): return [lathe([(0, 1.03), (.06, .96), (.32, .74), (.66, .42), (.92, .16), (1.0, .04), (1.01, 0)], 'spoil', 22, 'y', angle=75).tint(lambda x, y, z: np.tile((1., 1, 1), (len(x), 1)) * (.90 + .13 * wob(x * 5, y * 3, z * 5) + .05 * np.sin(np.arctan2(z, x) * 13))[:, None])] + at(tomb.stone(1), .82, 0, .5, .4, .10) + at(tomb.stone(2), -.6, .02, .82, 1.4, .08)
def barrow():      # wheelbarrow, wheel towards +X, 2.7 long
    out = [col(extr([(-.55, .45), (.55, .45), (.80, .95), (-.72, .95)], -.42, .42, 'timber'), (.50, .33, .19)), col(ball((.03, .92, 0), .42, 'sand_', 9, 4, (1.4, .55, .85)), (.84, .66, .42)), lathe([(-.06, 0), (-.06, .32), (.06, .32), (.06, 0)], 'iron', 12, 'z', (.98, .32, 0))]; return out + [tube([(1.0, .34, s * .14), (-.4, .50, s * .36), (-1.65, .72, s * .42)], .045, 'plank', 4) for s in (-1, 1)] + [tube([(-.45, .5, s * .36), (-.55, 0, s * .40)], .045, 'plank', 4) for s in (-1, 1)]


def sieve():      # sieve on trestles 2.4 x 1.5, 1.2 high, sand under it
    return [bx((0, 1.12, s * .75), (2.4, .20, .08), 'plank') for s in (-1, 1)] + [bx((s * 1.2, 1.12, 0), (.08, .20, 1.5), 'plank') for s in (-1, 1)] + [lit(col(bx((0, 1.08, 0), (2.3, .04, 1.42), 'any'), (.50, .44, .34)), .6), col(ball((.3, 1.12, .1), .5, 'sand_', 9, 4, (1.3, .32, .9)), (.86, .67, .42))] + [lit(tube([(sx * 1.35, 0, sz * .6), (sx * .8, 1.05, -sz * .5)], .05, 'timber', 4), .6) for sx in (-1, 1) for sz in (-1, 1)] + [q.moved(np.diag([1.0, .55, .8]), (.1, 0, 0)) for q in drifts_()]


def jumpramp():      # stone ramp faced with timber, 9 long, 15.5 wide, 2.3 high at the lip (+X), planks across; foot at y = 0
    L, W, h = 9., 15.5, 2.3; out = [col(extr([(-L / 2, 0), (L / 2, 0), (L / 2, h - .10)], -W / 2, W / 2, 'lime'), LIME * .94)]; rg = np.random.default_rng(5); s = math.atan2(h, L); n = 17
    for i in range(n): t = (i + .5) / n; out.append(col(bx((-L / 2 + L * t, h * t - .02, rg.uniform(-.12, .12)), (L / n / cos(s) - .05, .14, W + .1), 'plank', rot('z', s)), np.array((.66, .47, .28)) * rg.uniform(.82, 1.12)))
    out = [out[0]] + [q for q in out[1:]]; out += [bx((L / 2 - .14, h - .22, 0), (.34, .42, W + .5), 'timber')] + [bx((-L / 2 + L * .5, h * .5 + .10, z), (L / cos(s) - .1, .10, .22), 'timber', rot('z', s)) for z in (-W / 2 + .25, W / 2 - .25)] + [col(bx((L / 2 + .02, h * .42, z), (.16, h * .84, .4), 'timber'), (.42, .27, .15)) for z in np.linspace(-W / 2 + .4, W / 2 - .4, 6)]
    for sd in (-1, 1):
        for j in range(2):
            for i in range(6): x = -L / 2 + 1.6 + i * 1.3 + .5 * (j % 2); hh = h * (x + L / 2) / L; out += [col(rbox((x, .42 + .78 * j, sd * W / 2), (1.22, .70, .16), .05, 'lime'), LIME * rg.uniform(.9, 1.08))] if hh > .95 + .78 * j and x < L / 2 - .5 else []
    return out


def post():      # red and white marker post, 3.4 high
    return [col(lathe([(i * .85, .17), ((i + 1) * .85, .17)], 'any', 8, 'y'), CREAM if i % 2 else (.72, .18, .11)) for i in range(4)] + [col(ball((0, 3.42, 0), .20, 'any', 8, 5), (.72, .18, .11)), lathe([(0, .4), (.15, .3), (.16, 0)], 'lime', 8, 'y')]


# ------------------------------------------------------------------ landscape
def boulder(k):      # limestone block in layers, about 1 in radius, times the instance's colour
    f = Field((-1.35, 1.35), (-.75, 1.15), (-1.25, 1.25), .07); rg = np.random.default_rng(k + 1); P = np.stack(np.broadcast_arrays(f.X, f.Y, f.Z), -1); d = np.full(P.shape[:-1], -9.)
    for i in range(20): v = rg.normal(size=3); v /= np.linalg.norm(v); d = np.maximum(d, (P * v).sum(-1) - rg.uniform(.68, .95) * (1 if abs(v[1]) < .6 else .82))
    l = (f.Y + .10 * f.X * (-1) ** k) * 3.1 + k; d = smax(d, d, .02) + .05 * (np.abs((l % 1) - .5) < .10) + nz(f, .035, 1.6, k); d = np.maximum(d, -f.Y - .62)
    return [solid(f, d, 'rock', 150, sym=False, hard=38, longest=1.6).tint(lambda x, y, z: np.tile((1., .98, .94), (len(x), 1)) * (np.array((1.0, .90, 1.04, .94))[(np.floor((y + .1 * x * (-1) ** k) * 3.1 + k).astype(int)) % 4])[:, None])]


def oasis():      # pond of 15 x 11 with a muddy shore, reeds, stones and lilies; ground at y = 0
    n = 26; A = np.linspace(0, TAU, n + 1); rr = lambda a: 1 + .10 * sin(2 * a + 1) + .07 * sin(3 * a); ring = lambda k, y, j=0: [(7.4 * k * rr(a) * cos(a), y + j * sin(a * 5), 5.4 * k * rr(a) * sin(a)) for a in A]; R = [ring(1.34, -.6), ring(1.18, .22, .05), ring(1.05, .24, .04), ring(.93, .02), ring(.86, -.2)]; q = grid_part(np.array(R), 'sand_', 70, False); q = q if q.N[..., 1].mean() > 0 else Part(q.V, q.F[:, ::-1], -q.N[:, ::-1], q.mat)
    out = [q.tint(lambda x, y, z: mix(np.tile((.88, .69, .44), (len(x), 1)), np.array((.40, .36, .18)), np.clip(1.25 - np.hypot(x / 7.4, z / 5.4), 0, 1) * 2.4))]; P = [[(p[0] * k, .06, p[2] * k) for p in ring(.98, 0)] for k in (1, .7, .35, .02)]; w = grid_part(np.array(P), 'water', 70, False); w = w if w.N[..., 1].mean() > 0 else Part(w.V, w.F[:, ::-1], -w.N[:, ::-1], w.mat); out.append(lit(w.tint(lambda x, y, z: mix(np.tile((.03, .20, .24), (len(x), 1)), np.array((.22, .46, .34)), np.clip(np.hypot(x / 7.4, z / 5.4) - .35, 0, 1) * 1.3)), 1)); rg = np.random.default_rng(8)
    for i in range(34):
        a = rg.uniform(0, TAU); a = a if not .9 < a < 2.2 else a + 2; k = rg.uniform(.92, 1.08) * rr(a); b = np.array((7.4 * k * cos(a), .1, 5.4 * k * sin(a)))
        for j in range(4): u = rg.uniform(-.3, .3, 3) * (1, 0, 1); h = rg.uniform(1.2, 2.4); t = b + u * 2.2 + (0, h, 0); out.append(lit(col(tube([b + u, (b + u) * .5 + t * .5 + (0, .1, 0), t], [.05, .045, .01], 'green', 3), np.array((.34, .50, .18)) * rg.uniform(.75, 1.25)), .7))
    for i in range(7): a = rg.uniform(0, TAU); k = rg.uniform(1.0, 1.12) * rr(a); out += [q.moved(np.eye(3) * rg.uniform(.5, .9), (7.4 * k * cos(a), .0, 5.4 * k * sin(a))) for q in tomb.stone(i % 3)]
    return out + [q.moved(rot('y', i) * .42, (x, .10, z)) for i, (x, z) in enumerate(((2.6, 1.2), (3.6, .4), (-2.8, -1.4), (-1.9, -2.0), (1.4, 2.4))) for q in giza.lilypad()]


def ruin():      # what is left of a small temple: platform 16 x 11, six columns, walls, a broken statue, drifted sand
    out = [col(rbox((-5.4 + i * 3.6, .12, -3.7 + j * 3.7), (3.5, .56, 3.6), .08, 'lime'), LIME * (.92 + .12 * ((i * 3 + j) % 4) / 3)) for i in range(4) for j in range(3)]
    for i, (x, z, h) in enumerate(((-5.2, 3.6, 5.6), (-1.7, 3.6, 5.6), (1.8, 3.6, 2.2), (5.3, 3.6, 4.2), (-5.2, -.6, 3.0), (5.3, -.6, 1.4))):
        full = h > 5; pr = [(.4, .95), (.62, .95), (.75, .70), (1.6, .80), (h * .8, .66), (h, .62)] + ([(h + .1, .70), (h + .9, 1.05), (h + 1.0, .95), (h + 1.0, 0)] if full else [(h + .05, .55), (h + .02, 0)]); c = lathe(pr, 'lime', 14, 'y', (x, 0, z), 40); out.append(c.tint(lambda X, y, Z, full=full, h=h: lay(np.tile(LIME * 1.03, (len(y), 1)) * (.94 + .08 * wob(X, y * 2, Z))[:, None], np.array(TURQ) * .9, .8 * (y > h + .2) if full else 0 * y))); out += [col(lathe([(y, .72), (y + .16, .715)], 'pnt', 14, 'y', (x, 0, z)), cc) for y, cc in ((h * .8, BLUE), (h * .8 - .3, RED))] if full else []
    out += [col(rbox((-3.45, 7.0, 3.6), (5.4, .9, 1.4), .08, 'lime'), LIME * 1.05)] + [col(rbox((x, .4 + .55 + 1.1 * j, -4.6), (2.5, 1.05, 1.1), .08, 'lime'), LIME * (.92 + .1 * ((i + j) % 3))) for i, x in enumerate(np.arange(-5.6, 6, 2.6)) for j in range((3, 3, 2, 1, 2)[i])] + [lathe([(-.7, 0), (-.7, .68), (.7, .68), (.7, 0)], 'lime', 14, 'z', (2.6, 1.05, 1.2)), lathe([(-.6, 0), (-.6, .66), (.6, .66), (.6, 0)], 'lime', 14, 'x', (8.6, .5, 2.4))]
    out += [q.moved(rot('y', .5) @ rot('x', -PI / 2) * .95, (-.8, .95, -.9)) for q in osiris()[:4]]
    return out + [q.moved(np.diag([5.0, 1.1, 3.4]), (6.0, .0, -3.6)) for q in drifts_()] + [q.moved(np.diag([3.6, .8, 2.6]), (-6.6, .0, 1.8)) for q in drifts_()] + [q.moved(np.diag([10.4, .5, 7.8]), (0, -.35, 0)) for q in drifts_()] + at(tomb.stone(1), 4.2, .4, 6.4, .5, 1.1) + at(tomb.stone(2), -7.6, .1, -4.0, 1.5, 1.2)


PROPS = {'pillar5': lambda: pillar(5.2, 1.3), 'pillar6': lambda: pillar(6.4, 1.4), 'pillarA': lambda: pillar(6.6, 2.0), 'pillarB': lambda: pillar(5.8, 2.0), 'stump': lambda: pillar(4.0, 2.0, True), 'roof1': lambda: roof(36.8), 'roof2': lambda: roof(31.2, n=52), 'roof3': lambda: roof(96, 2.6, 110), 'osiris': osiris, 'colossus': nile.colossus, 'sphinx': sphinx, 'door': tombdoor, 'doorstep': lambda: tombdoor(True), 'drum': drum, 'block1': lambda: nile.block(0), 'block2': lambda: nile.block(1), 'mound': mound,
         **{f'man{k + 1}': (lambda k=k: man(k)) for k in range(4)}, 'basket': basket, 'couch': couch, 'camel': lambda: giza.camel(0), 'camel2': lambda: giza.camel(1), 'mulecart': mulecart, 'sack': sack, 'tent': tent, 'mess': mess, 'finds': finds, 'crate': crate1, 'jar': jar1, 'pole': pole, 'hoist': hoist, 'trench': trench, 'digsite': digsite, 'survey': survey, 'stair': lambda: stairs(8, 3.6, 4.2, 11), 'stair2': lambda: stairs(4.8, 2.6, 2.8, 7), 'sledge': nile.sledge, 'dighouse': dighouse, 'stela': stela,
         'obel1': lambda: obel(9, 1.5, 1.25, False), 'obel2': lambda: obel(6, 1.2, .9, True), 'bighead': bighead, 'rails': rails, 'wagon': lambda: wagon(False), 'wagontip': lambda: wagon(True), 'spoil': spoil, 'barrow': barrow, 'sieve': sieve, 'jumpramp': jumpramp, 'post': post, 'boulder1': lambda: boulder(0), 'boulder2': lambda: boulder(1), 'boulder3': lambda: boulder(2), 'pebble1': lambda: moselle.pebble(0), 'pebble2': lambda: moselle.pebble(1), 'tuft1': lambda: nile.tuft(1), 'tuft2': lambda: nile.tuft(2), 'sherd': tomb.sherd,
         'oasis': oasis, 'ruin': ruin, 'palm1': lambda: giza.palm(1), 'palm2': lambda: giza.palm(2)}
