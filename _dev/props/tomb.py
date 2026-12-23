"""Pharaoh's Tomb: museum model of a pyramid's inside: stone doors, sarcophagus, treasure, guardians, side chambers sunk into the masonry, camps of the diggers. In table units."""
from vh_lib import *
from garden import mix, lay, step, wob, grey, sheet, join, split, paint, cut_base, align
from gingerbread import col, facet, bx
from toybox import cap, chain, extr
from fouer import lit
import moselle, grund
cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing, 25 pebble times the instance's colour, 26 stone, 27 fired clay, 28 weathered wood along X, 29 sand)
MAT.update(any=((1, 1, 1), .8, 0, 0, 0), lime=((.80, .71, .55), .9, 0, 0, 26), gran=((.44, .33, .31), .38, 0, .35, 26), gold=((.90, .66, .22), .27, 1, 0, 0), paint_=((1, 1, 1), .5, 0, .25, 0), ebony=((.055, .05, .048), .34, 0, .5, 0), timber=((.46, .30, .17), .8, 0, 0, 28), plank=((.68, .49, .29), .78, 0, 0, 28), clay=((.72, .39, .22), .75, 0, 0, 27),
           glaze=((1, 1, 1), .22, 0, .8, 1), faience=((1, 1, 1), .3, 0, .6, 0), dust=((.80, .66, .44), .97, 0, 0, 29), linen=((.86, .80, .66), .95, 0, 0, 0), rope=((.70, .57, .37), .95, 0, 0, 0), flame=((1, .72, .30), .75, 0, 0, 20), rubble=((.9, .86, .8), .92, 0, 0, 25), sherd=((1, 1, 1), .75, 0, 0, 1), iron=((.16, .13, .11), .6, .6, 0, 0), tint=((1, 1, 1), .85, 0, 0, 0), dark=((.03, .028, .025), .9, 0, 0, 0))
LIME, LAPIS, TURQ, RED, OCHRE, CREAM, BLACK = np.array((.80, .71, .55)), (.09, .20, .52), (.12, .60, .56), (.66, .19, .11), (.86, .62, .22), (.93, .87, .73), (.05, .045, .04)
E = lambda f, c, s: (np.sqrt(((f.X - c[0]) / s[0]) ** 2 + ((f.Y - c[1]) / s[1]) ** 2 + ((f.Z - c[2]) / s[2]) ** 2) - 1) * min(s)
nz = lambda f, a, k=1.7, s=0.: a * (wob(f.X * k + s, f.Y * k * 1.1, f.Z * k) + .5 * wob(f.X * k * 2.3, f.Y * k * 2.5 + s, f.Z * k * 2.3))
def flame(x, y, z, s=1.): return [col(ball((x, y + .30 * s, z), .24 * s, 'flame', 7, 5, (1, 1.7, 1)), (1, .50, .12)), col(ball((x, y + .26 * s, z), .15 * s, 'flame', 6, 4, (1.2, 1.7, 1.2)), (1, .85, .45))]


# ------------------------------------------------------------------ doors, torches, sand
def jamb():      # door post 2.6 x 13 x 2.5, painted; the slot faces -Z, a bowl for the lamp on top (the lamp comes from the game)
    f = Field((-1.6, 1.6), (-.1, 13.9), (-1.6, 1.5), .10); d = smax(np.abs(f.X) - 1.28 + .012 * f.Y, np.abs(f.Z) - 1.23, .16); d = np.maximum(d, np.maximum(f.Y - 13.0, -f.Y)); d = smax(d, -np.maximum(np.abs(f.X) - .95, f.Z + .62), .06); j = np.minimum(np.abs(((f.Y / 1.62) % 1) - .5) * 1.62, 9); d = d + .045 * (.81 - j < .05)
    out = [solid(f, d + nz(f, .02, 1.2), 'lime', 520, sym=False, hard=40, longest=5).tint(lambda x, y, z: np.tile(LIME * 1.06, (len(x), 1)) * (.94 + .07 * wob(x, y * .6, z))[:, None])]
    for y, h, c in ((10.35, .34, LAPIS), (10.0, .24, OCHRE), (9.65, .34, RED), (3.0, .3, LAPIS), (2.65, .2, OCHRE)): out.append(col(bx((0, y, 0), (2.52 - .024 * y * .5, h, 2.50), 'paint_', skip=('-y', '+y')), c))
    P = [(0, 1.45, 13.0), (.30, 1.62, 0), (.62, 1.40, 0)]; out += [col(rbox((0, 13.18, 0), (3.0, .42, 2.9), .10, 'lime'), LIME * 1.1), lathe([(13.38, .0), (13.38, .55), (13.55, .80), (13.95, 1.0), (14.0, .92), (13.7, .62), (13.66, 0)], 'gold', 16, 'y', angle=35)]
    for s in (-1, 1):      # an eye and three signs on the faces along the road
        q = [col(disc(.40, .05, 'paint_', 12, 'x', (0, 8.3, .1)), CREAM), disc(.20, .08, 'ebony', 10, 'x', (0, 8.3, .1)), col(bx((0, 8.86, .1), (.06, .14, 1.3), 'paint_'), LAPIS), col(bx((0, 7.6, -.1), (.06, .5, .13), 'paint_'), LAPIS), col(bx((0, 6.5, .1), (.06, .9, .16), 'paint_'), RED), col(bx((0, 6.65, .1), (.06, .16, .7), 'paint_'), RED), col(disc(.24, .06, 'paint_', 10, 'x', (0, 7.15, .1)), RED), col(disc(.36, .06, 'paint_', 12, 'x', (0, 5.2, .1)), OCHRE), col(bx((0, 4.2, .1), (.06, .16, 1.1), 'paint_'), TURQ), col(bx((0, 3.85, .1), (.06, .16, 1.1), 'paint_'), TURQ)]
        out += [p.moved(np.diag([s, 1, 1]), (s * (1.27 - .012 * 7), 0, 0)) for p in q]
    return out


def slab():      # granite door slab, 1.8 x 4.6 x 15.1, middle at the origin; gilded frame, carved winged disc on top and on the faces
    f = Field((-1.1, 1.1), (-2.5, 2.5), (-7.8, 7.8), .10); d = smax(smax(np.abs(f.X) - .90, np.abs(f.Y) - 2.30, .12), np.abs(f.Z) - 7.55, .12); r = smax(np.abs(f.Y + .05) - 1.65, np.abs(np.abs(f.Z) - 4.55) - 2.35, .1); d = smax(d, -np.maximum(r, .80 - np.abs(f.X)), .05); out = [solid(f, d, 'gran', 420, sym=False, hard=40, longest=7)]
    for s in (-1, 1): out += [bx((s * .92, 2.06, 0), (.10, .22, 15.0), 'gold'), bx((s * .92, -2.06, 0), (.10, .22, 15.0), 'gold')] + [bx((s * .92, 0, z), (.10, 4.0, .22), 'gold') for z in (-7.4, -1.6, 1.6, 7.4)] + [lathe([(0, 1.1), (.16, 1.05), (.22, .85), (.12, .75), (.20, .4), (.24, 0)], 'gold', 18, 'x', angle=35).moved(np.diag([s, 1, 1]), (s * .86, 0, 0)), col(disc(.62, .1, 'faience', 14, 'x', (s * 1.0, 0, 0)), RED)]
    for s in (-1, 1):      # wings on top, seen from above
        for row, (n, L, w, y0, cs) in enumerate(((9, 1.55, .66, .0, (LAPIS, 0)), (7, 1.05, .70, .04, (TURQ, 0)), (6, .62, .74, .08, ((.92, .68, .24), 0)))):
            for i in range(n):
                z = 1.0 + i * w; l = L * (1 - .05 * i); q = extr([(-.78, z), (-.78 + l, z + .08), (-.78 + l + .10, z + w * .5), (-.78 + l, z + w - .08), (-.78, z + w)], 2.28, 2.36 + y0, 'faience').moved(np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], float)); q = q.moved(np.diag([1, 1, s])); out.append(col(q, np.array(cs[0]) * (1.0, 1.35)[i % 2]))
        out.append(bx((-.80, 2.40, s * 3.9), (.16, .22, 6.6), 'gold'))
    return out + [col(ball((0, 2.34, 0), .78, 'faience', 18, 8, (1, .42, 1)), RED), tube([(.84 * cos(a), 2.40, .84 * sin(a)) for a in np.linspace(0, TAU, 17)[:-1]], .11, 'gold', 6, True)] + [tube([(.55, 2.4, s * .75), (.75, 2.5, s * 1.05), (.35, 2.62, s * 1.25)], [.12, .14, .08], 'gold', 6) for s in (-1, 1)]


def torch():      # bronze bracket on a wall behind z = 0, with a flame at (0, 5, .9)
    return [bx((0, 3.55, .10), (.75, 1.5, .20), 'iron'), tube([(0, 3.2, .15), (0, 3.15, .7), (0, 3.7, .9)], .12, 'iron', 6), lathe([(3.4, 0), (3.45, .16), (4.1, .24), (4.35, .46), (4.75, .56), (4.80, .48), (4.45, .30), (4.4, 0)], 'gold', 12, 'y', (0, 0, .9), 35), lathe([(3.75, .30), (3.85, .32), (3.95, .30)], 'iron', 10, 'y', (0, 0, .9))] + flame(0, 4.6, .9, 1.5)


def crackblock():      # broken ceiling block over the sand mark: rests on the wall (z < 0), juts out to z = 4.6; hole at z = 4.2
    f = Field((-2.6, 2.6), (-.1, 2.0), (-4.3, 5.4), .11); e = 4.9 + .35 * wob(f.X * 1.5, f.Y * 2, 3) ; d = smax(smax(np.abs(f.X) - 2.1, np.abs(f.Y - .72) - .68, .15), np.abs(f.Z + 0) - np.where(f.Z > 0, e, 4.0), .15); d = smax(d, -np.maximum(np.hypot(f.X, f.Z - 4.1) - .92 - .1 * wob(f.X * 3, 0, f.Z * 3), -9), .1); cr = np.abs(f.X - .5 * np.sin(f.Z * 1.6) - .1 * f.Z) - .05; d = smax(d, -np.maximum(np.maximum(cr, .95 - f.Y), .4 - f.Z), .05)
    out = [solid(f, d + nz(f, .035), 'lime', 700, sym=False, hard=42, longest=3).tint(lambda x, y, z: lay(np.tile(LIME * 1.05, (len(x), 1)), (.30, .23, .15), .8 * (np.hypot(x, z - 4.1) < 1.0)))]
    for x, z, s, a in ((1.3, 2.2, .55, .4), (-1.4, 1.2, .42, .9), (1.2, -.6, .36, .2), (-.9, 3.0, .28, 2)): out += [q.moved(rot('y', a) @ np.diag([s * 1.3, s, s]), (x, 1.40, z)) for q in stone(1)]
    return out + [q.moved(np.diag([1.2, .35, 1.5]), (0, 1.38, 2.2)) for q in heap()]


def heap():      # poured sand, radius 1, 1 high
    return [lathe([(0, 1.03), (.05, .98), (.30, .78), (.68, .46), (.92, .20), (1.0, .05), (1.01, 0)], 'dust', 22, 'y', angle=70).tint(lambda x, y, z: np.tile((.84, .69, .45), (len(x), 1)) * (.94 + .10 * wob(x * 4, y * 3, z * 4))[:, None])]


def stone(k):      # broken bit of stone, about 1 in radius
    f = Field((-1.3, 1.3), (-.1, 1.3), (-1.2, 1.2), .09); d = f.box((0, .45, 0), (.80, .50, .62), .12) + nz(f, .10, 1.5, k * 3); d = smax(d, (f.X * .6 + f.Y * .7 + f.Z * .3 * (-1) ** k) - .72, .05); return [solid(f, np.maximum(d, -f.Y), 'lime', 60, sym=False, hard=30, longest=2)]


# ------------------------------------------------------------------ figures and treasure
def mummy(L, c0, c1, tris=700, face=True, mat='gold'):      # coffin in the shape of a person lying along +Z, head at +Z; L long, middle of the foot of it at the origin
    h = L / 60; f = Field((-L * .20, L * .20), (-.02, L * .24), (-L * .52, L * .52), h); z = f.Z / L; w = np.interp(z, [-.5, -.42, -.30, .0, .20, .28, .34, .42, .5], [.085, .10, .085, .125, .165, .15, .085, .095, .03]) * L; t = np.interp(z, [-.5, -.44, -.36, 0, .2, .3, .42, .5], [.15, .16, .10, .12, .125, .10, .115, .06]) * L; d = smax((np.sqrt((f.X / w) ** 2 + ((f.Y - t * .42) / (t * .62)) ** 2) - 1) * np.minimum(w, t * .6) * .8, np.abs(f.Z) - L * .5, h * 3); d = np.maximum(d, -f.Y)
    if face: d = smin(d, E(f, (0, L * .135, L * .405), (L * .055, L * .035, L * .062)), h * 2)
    for s in (-1, 1): d = smin(d, cap(f, (s * L * .12, L * .10, L * .16), (-s * L * .03, L * .135, L * .10), L * .024, L * .020), h)
    p = solid(f, d, mat, tris, sym=False, hard=60, longest=L * .2)
    if tris > 300:
        for q in (-.36, -.32, -.20, -.16, -.04, .0, .26, .30, .345): p = split(p, lambda x, y, z: z, q * L)
        p = facet(p, lambda x, y, z: c1 if any(a < z / L < a + .04 for a in (-.36, -.20, -.04)) or .26 < z / L < .30 or (z / L > .345 and (abs(x) > L * .056 or y < L * .10)) and int(z / L * 60) % 2 else c0)
    else: p = col(p, c0)
    out = [p]
    if face: out += [ball((s * L * .022, L * .166, L * .415), L * .008, 'ebony', 5, 3, (1.7, .8, 1)) for s in (-1, 1)] + [col(tube([(0, L * .13, L * .355), (0, L * .175, L * .33), (0, L * .165, L * .30)], L * .010, 'faience', 5), c1)]
    return out


def sarco():      # open granite sarcophagus 3.6 x 2.6 x 8.2 with the golden coffin inside, its lid pushed aside
    f = Field((-2.0, 2.0), (-.1, 2.8), (-4.3, 4.3), .10); d = smax(smax(np.abs(f.X) - 1.8, np.abs(f.Z) - 4.1, .18), np.abs(f.Y - 1.3) - 1.3, .12); d = smax(d, -np.maximum(smax(np.abs(f.X) - 1.32, np.abs(f.Z) - 3.6, .25), .5 - f.Y), .08); d = np.maximum(d, -(np.maximum(np.abs(np.abs(f.Y - 1.25) - .85) - .05, -(d + .05)))); out = [solid(f, d, 'gran', 900, sym=False, hard=42, longest=3)] + [q.moved(t=(-.05, .75, 0)) for q in mummy(6.9, (.93, .69, .24), LAPIS, 900)]
    g = Field((-2.1, 2.1), (-.7, 1.0), (-4.4, 4.4), .10); l = smax(smax(np.abs(g.X) - 1.9, np.abs(g.Z) - 4.2, .2), np.maximum(g.Y - .55 + .10 * g.X ** 2, -g.Y - .35), .12); M = rot('y', .20) @ rot('z', -.52); T = (2.75, 2.05, .6); out += [q.moved(M, T) for q in [solid(g, l, 'gran', 420, sym=False, hard=42, longest=3), bx((0, .56, 0), (.24, .06, 7.0), 'gold')] + [bx((0, .50, z), (2.4, .06, .22), 'gold') for z in (-2.4, 0, 2.4)]]
    for s in (-1, 1): out.append(bx((s * 1.80, 1.75, 0), (.05, .16, 7.6), 'gold'))
    return out


def canopic(k):      # alabaster jar with the head of a man, baboon, jackal or falcon, 2.5 high, faces +X
    b = lathe([(0, 0), (.0, .50), (.12, .56), (.9, .72), (1.35, .66), (1.62, .46), (1.70, .50), (1.74, 0)], 'faience', 16, 'y', angle=40).tint(lambda x, y, z: np.tile((.93, .87, .74), (len(x), 1)) * (.93 + .08 * np.sin(y * 9 + x * 3))[:, None]); g = (.92, .68, .24); out = [b, col(lathe([(1.02, .725), (1.14, .715)], 'paint_', 16, 'y'), LAPIS)]; Y = 2.08
    if k == 0: out += [col(ball((.04, Y, 0), .36, 'faience', 10, 7, (.95, 1.1, .9)), (.74, .43, .25)), col(ball((-.08, Y + .06, 0), .44, 'faience', 10, 6, (.9, 1, 1.05), lo=-.5), LAPIS)]
    if k == 1: out += [col(ball((0, Y, 0), .40, 'faience', 10, 7), (.36, .27, .20)), col(ball((.36, Y - .1, 0), .20, 'faience', 8, 5, (1.4, .8, .9)), (.62, .47, .36))]
    if k == 2: out += [ball((0, Y, 0), .34, 'ebony', 10, 7), lathe([(.1, .22), (.62, .10), (.70, 0)], 'ebony', 8, 'x', (0, Y - .06, 0)), *[lathe([(0, .13), (.62, .02), (.63, 0)], 'ebony', 5, 'y', (-.05, Y + .2, s * .20)) for s in (-1, 1)]]
    if k == 3: out += [col(ball((0, Y, 0), .38, 'faience', 10, 7), g), col(lathe([(.28, .14), (.50, .07), (.56, 0)], 'ebony', 7, 'x', (0, Y - .05, 0)), BLACK), col(ball((-.10, Y + .10, 0), .40, 'faience', 9, 5, (1, .95, 1), lo=.0), (.35, .22, .12))]
    return out + [ball((.30, Y + .06, s * .19), .055, 'ebony', 5, 3) for s in (-1, 1)]


def shrine():      # golden shrine on a sledge, 2.6 x 4.3 x 2.6, door towards +X
    out = [bx((0, .16, s * .95), (3.4, .30, .34), 'gold') for s in (-1, 1)] + [rbox((0, 1.62, 0), (2.4, 2.6, 2.4), .10, 'gold'), col(rbox((0, 3.02, 0), (2.7, .24, 2.7), .06, 'paint_'), LAPIS)]
    P = [(-1.35, 3.12), (1.55, 3.12), (1.55, 3.95), (1.1, 4.10), (-1.35, 3.62)]; out.append(col(extr(P, -1.35, 1.35, 'gold'), (.92, .68, .24)))
    for s in (-1, 1): out += [col(bx((1.22, 1.6, s * .52), (.05, 2.0, .92), 'paint_'), LAPIS), bx((1.26, 1.6, s * .52), (.05, 1.6, .60), 'gold'), col(bx((0, 1.6, s * 1.22), (1.9, .7, .05), 'paint_'), TURQ), col(bx((0, 2.45, s * 1.22), (1.9, .3, .05), 'paint_'), RED), col(bx((0, .75, s * 1.22), (1.9, .3, .05), 'paint_'), RED)]
    return out + [bx((1.32, 1.6, 0), (.08, .16, .7), 'ebony')]


def guardian():      # black and gold statue of the king with staff and mace, 5.4 high, faces +Z
    f = Field((-1.1, 1.1), (.55, 5.3), (-.9, 1.3), .055); C = lambda a, b, ra, rb: cap(f, a, b, ra, rb); d = smin(E(f, (0, 3.45, 0), (.58, .62, .34)), E(f, (0, 2.75, 0), (.40, .5, .30)), .2)
    for s, z in ((-1, .30), (1, -.12)): d = smin(d, chain(f, [(s * .22, 2.4, z * .4, .27), (s * .23, 1.6, z * .9, .19), (s * .23, .85, z, .14)], .06), .1); d = smin(d, C((s * .23, .74, z), (s * .24, .70, z + .42), .13, .10), .08); d = smin(d, chain(f, [(s * .58, 3.75, 0, .20), (s * .76, 3.0, .08, .15), (s * .74, 2.5, .42 if s < 0 else .16, .12)], .05), .12)
    d = smin(d, C((0, 3.8, 0), (0, 4.2, .02), .20, .19), .1); d = smin(d, E(f, (0, 4.45, .06), (.32, .38, .34)), .08); out = [solid(f, np.maximum(d, .62 - f.Y), 'ebony', 1100, sym=False, hard=75, longest=1)]
    g = Field((-.9, .9), (1.6, 5.2), (-.75, 1.0), .055); k = np.maximum(smax((np.sqrt((g.X / (.42 + .10 * (2.7 - g.Y))) ** 2 + (g.Z / (.36 + .08 * (2.7 - g.Y))) ** 2) - 1) * .4, np.abs(g.Y - 2.3) - .52, .1), -9); k = smin(k, smax(np.abs(g.X) - .30 * (2.9 - g.Y), np.abs(g.Z - .52) - .12, .08) + np.maximum(np.abs(g.Y - 2.2) - .6, 0), .1)
    h = smax(smax(np.abs(g.X) - np.interp(g.Y, [3.55, 4.4, 4.85], [.62, .50, .30]), np.abs(g.Z + .10) - np.interp(g.Y, [3.6, 4.4, 4.9], [.16, .36, .26]), .15), np.abs(g.Y - 4.25) - .72, .15); h = smax(h, -E(g, (0, 4.38, .42), (.30, .42, .34)), .04); col_ = smax(E(g, (0, 3.75, .02), (.62, .28, .42)), 3.62 - g.Y, .05); out.append(solid(g, np.minimum(np.minimum(k, h), col_), 'gold', 800, sym=False, hard=55, longest=1))
    for s in (-1, 1): out += [col(ball((s * .12, 4.52, .36), .055, 'faience', 6, 4, (1.4, .9, .6)), CREAM), lathe([(2.75, .175), (2.95, .175)], 'gold', 10, 'y', (s * .755, 0, .10 + (.10 if s < 0 else 0))), lathe([(3.4, .215), (3.55, .215)], 'gold', 10, 'y', (s * .66, 0, .02))]
    return out + [tube([(-.74, .62, .56), (-.74, 4.4, .56)], .05, 'gold', 6), ball((-.74, 4.45, .56), .10, 'gold', 7, 5), tube([(.74, 2.1, .16), (.74, 3.0, .24)], .06, 'gold', 6), ball((.74, 3.08, .25), .15, 'gold', 8, 6), tube([(0, 4.70, .38), (0, 4.95, .55), (0, 5.12, .44)], [.09, .10, .05], 'gold', 5), col(rbox((0, .31, .1), (1.9, .62, 2.4), .08, 'lime'), LIME * .9)]


def chest():      # painted and gilded chest, 3.4 x 2.7 x 2.2, lid ajar, full of jewels; front towards +Z
    w = (.45, .19, .09); out = [lit(col(rbox((0, .95, 0), (3.3, 1.7, 2.1), .08, 'paint_'), w), .6), lit(col(bx((0, 1.86, 0), (3.0, .03, 1.8), 'dust'), (.42, .28, .11)), .5)]; rg = np.random.default_rng(4)
    for x in (-1.45, 0, 1.45): out.append(bx((x, .95, 0), (.24, 1.76, 2.18), 'gold'))
    out += [bx((0, 1.72, 0), (3.40, .20, 2.20), 'gold', skip=('+y', '-y')), bx((0, .16, 0), (3.40, .22, 2.20), 'gold', skip=('-y',))] + [col(bx((x, .95, 1.07), (.8, .8, .05), 'paint_'), c) for x, c in ((-.72, LAPIS), (.72, TURQ))]
    for i in range(16): out.append(col(ball((rg.uniform(-1.2, 1.2), 1.92 + rg.uniform(0, .18), rg.uniform(-.6, .8)), rg.uniform(.12, .24), 'faience' if i % 3 else 'gold', 6, 4), [(.92, .68, .24), RED, TURQ, LAPIS][i % 4]))
    M = rot('x', -1.15); T = (0, 1.85, -1.0); P = [(-.0, 0), (2.1, 0), (2.0, .38), (1.05, .62), (.1, .38)]; lid = [col(extr(P, -1.62, 1.62, 'paint_').moved(rot('y', -PI / 2)), w)] + [col(extr([(-.02, -.02), (2.14, -.02), (2.04, .42), (1.05, .67), (.06, .42)], x - .12, x + .12, 'gold').moved(rot('y', -PI / 2)), (.92, .68, .24)) for x in (-1.45, 0, 1.45)]
    return out + [q.moved(M, T) for q in lid]


def chariot():      # gilded chariot, 5.4 long, pole towards +X, axle at x = 0; wheels 1.35 in radius
    out = []
    for s in (-1, 1): z = s * 1.72; out += [tube([(1.35 * cos(a), 1.45 + 1.35 * sin(a), z) for a in np.linspace(0, TAU, 21)[:-1]], .12, 'gold', 6, True), lathe([(-.28, .16), (-.2, .24), (.2, .24), (.28, .16), (.28, 0)], 'gold', 10, 'z', (0, 1.45, z))] + [lit(col(tube([(0, 1.45, z), (1.28 * cos(a), 1.45 + 1.28 * sin(a), z)], [.08, .06], 'paint_', 5), RED), .6) for a in np.arange(6) / 6 * TAU]
    out += [tube([(0, 1.45, -1.9), (0, 1.45, 1.9)], .10, 'timber', 6), tube([(-.7, 1.55, 0), (1.2, 1.35, 0), (2.8, 1.5, 0), (4.4, 2.3, 0)], .10, 'timber', 7), tube([(4.2, 2.25, -1.1), (4.35, 2.55, -.5), (4.3, 2.3, 0), (4.35, 2.55, .5), (4.2, 2.25, 1.1)], .09, 'gold', 6), col(bx((-.45, 1.66, 0), (1.7, .10, 2.1), 'plank'), (.62, .40, .20))]
    n = 13; rows = [[(-.45 + 1.0 * cos(a), y, 1.12 * sin(a)) for a in np.linspace(-1.75, 1.75, n)] for y in (1.70, 2.3, 2.95)]; g = sheet(rows, 'gold', up=(1, 0, 0)); out += [lit(g, .7), lit(Part(g.V, g.F[:, ::-1], -g.N[:, ::-1], 'gold'), .6)] + [tube(rows[2], .08, 'gold', 6), tube(rows[0], .08, 'gold', 6)]
    ey = [col(ball((.60, 2.35, 0), .28, 'faience', 9, 5, (.35, 1, 1)), LAPIS)] + [col(ball((.42, 2.35, s * .62), .20, 'faience', 8, 5, (.5, 1, 1)), RED) for s in (-1, 1)]; return out + ey


def bast():      # sitting cat goddess, 4.2 high with the base, faces +Z, golden earrings and collar
    f = Field((-.95, .95), (.5, 4.4), (-1.35, 1.1), .055); d = smin(E(f, (0, 1.35, -.35), (.72, .85, .85)), E(f, (0, 2.1, .10), (.50, 1.0, .48)), .3); d = smin(d, cap(f, (0, 2.8, .18), (0, 3.2, .28), .30, .27), .15); d = smin(d, E(f, (0, 3.42, .38), (.40, .36, .38)), .08); d = smin(d, E(f, (0, 3.32, .68), (.19, .15, .18)), .08)
    for s in (-1, 1): d = smin(d, cap(f, (s * .24, 3.62, .28), (s * .31, 4.12, .22), .17, .04), .06); d = smin(d, chain(f, [(s * .24, 2.1, .42, .20), (s * .24, .85, .52, .14), (s * .24, .70, .74, .13)], .04), .08); d = smin(d, E(f, (s * .52, .95, .05), (.26, .42, .62)), .1)
    d = smin(d, chain(f, [(0, .85, -1.1, .14), (.7, .72, -.8, .13), (.85, .70, .1, .12)], .05), .08); out = [solid(f, np.maximum(d, .6 - f.Y), 'ebony', 1000, sym=False, hard=75, longest=1)]
    out += [bx((0, .3, -.1), (1.8, .6, 2.6), 'gold', skip=('-y',)), lathe([(-.09, .42), (0, .50), (.09, .44)], 'gold', 16, 'y').moved(rot('x', .25), (0, 2.72, .15))] + [col(ball((s * .17, 3.50, .69), .065, 'faience', 6, 4), (.96, .78, .22)) for s in (-1, 1)] + [tube([(s * (.33 + .09 * cos(a)), 3.80 + .10 * sin(a), .28) for a in np.linspace(0, TAU, 9)[:-1]], .025, 'gold', 4, True) for s in (-1, 1)] + [col(ball((0, 2.45, .62), .12, 'faience', 7, 4, (1.3, 1, .6)), TURQ)]
    return out


def anubis():      # jackal lying on a gilded shrine chest, 4.6 long, 3.9 high, faces +X
    out = [rbox((0, .55, 0), (4.0, 1.1, 1.7), .06, 'ebony'), bx((0, 1.02, 0), (4.1, .14, 1.8), 'gold'), bx((0, .14, 0), (4.1, .16, 1.8), 'gold', skip=('-y',))] + [bx((x, .58, s * .86), (.34, .62, .05), 'gold') for x in np.linspace(-1.6, 1.6, 6) for s in (-1, 1)]
    f = Field((-2.1, 2.7), (1.0, 4.2), (-.85, .85), .055); d = smin(cap(f, (-1.2, 1.65, 0), (.6, 1.75, 0), .50, .48), cap(f, (.6, 1.8, 0), (1.15, 2.55, 0), .42, .30), .3); d = smin(d, E(f, (-1.2, 1.55, 0), (.70, .52, .62)), .15); d = smin(d, E(f, (1.32, 2.85, 0), (.38, .30, .28)), .12); d = smin(d, cap(f, (1.45, 2.80, 0), (2.22, 2.62, 0), .20, .11), .1)
    for s in (-1, 1): d = smin(d, chain(f, [(.55, 1.45, s * .34, .24), (1.0, 1.25, s * .38, .17), (2.05, 1.22, s * .38, .15)], .05), .1); d = smin(d, cap(f, (1.18, 3.05, s * .16), (1.05, 3.80, s * .24), .15, .04), .06); d = smin(d, cap(f, (-1.3, 1.28, s * .55), (-.4, 1.22, s * .62), .22, .15), .1)
    d = smin(d, chain(f, [(-1.75, 1.55, 0, .12), (-2.0, 1.3, .1, .10), (-1.98, 1.12, .12, .09)], .04), .08); out.append(solid(f, np.maximum(d, 1.06 - f.Y), 'ebony', 1000, sym=False, hard=75, longest=1.2))
    return out + [lathe([(-.10, .40), (0, .46), (.10, .40)], 'gold', 14, 'y').moved(rot('z', -.6), (.98, 2.32, 0))] + [col(ball((1.56, 2.92, s * .22), .07, 'gold', 6, 4, (1.5, .9, .6)), (.95, .72, .28)) for s in (-1, 1)] + [col(tube([(1.18, 3.12, s * .29), (1.08, 3.7, s * .285)], .035, 'gold', 4), (.95, .72, .28)) for s in (-1, 1)]


def vase(k):      # jar 2.9 high, 1.2 in radius, glaze in the instance's colour, golden rim and band; origin at the foot
    pr = [[(0, 0), (.01, .55), (.6, 1.02), (1.35, 1.16), (1.9, .92), (2.3, .58), (2.55, .50), (2.75, .66), (2.9, .72), (2.92, .60), (2.6, .38), (2.5, 0)], [(0, 0), (.01, .62), (.12, .66), (.3, .45), (.9, .92), (1.6, 1.12), (2.15, .85), (2.4, .52), (2.7, .50), (2.9, .66), (2.92, .54), (2.5, 0)]][k % 2]; r = lambda y: float(np.interp(y, [q[0] for q in pr[:9]], [q[1] for q in pr[:9]])); out = [col(lathe(pr, 'glaze', 22, 'y', angle=40), (1, 1, 1))]
    out += [lathe([(y - w, r(y - w) + .02), (y + w, r(y + w) + .02)], 'gold', 22, 'y') for y, w in ((1.55, .05), (1.05, .05), (2.84, .06))]
    for i in range(10): a = i / 10 * TAU; out.append(col(ball(((r(1.3) + .0) * cos(a), 1.3, r(1.3) * sin(a)), .10, 'faience', 5, 3), (CREAM, OCHRE)[i % 2]))
    if k: out += [tube([(s * .55, 2.6, 0), (s * 1.05, 2.5, 0), (s * 1.0, 1.95, 0)], .09, 'gold', 6) for s in (-1, 1)]
    return out


def urn():      # the same as a movable object, in its own colour
    out = vase(0); out[0] = col(Part(out[0].V, out[0].F, out[0].N, 'faience'), (.70, .33, .15)); return out


def coins(n=46):      # heap of gold with a cup and beads, 1.5 in radius, 1 high
    rg = np.random.default_rng(9); out = [lathe([(0, 1.42), (.25, 1.1), (.55, .60), (.74, .2), (.76, 0)], 'gold', 14, 'y', angle=30).tint(lambda x, y, z: np.tile((.80, .56, .16), (len(x), 1)) * (.85 + .25 * wob(x * 5, y * 5, z * 5))[:, None])]
    for i in range(n): a = rg.uniform(0, TAU); d = 1.45 * math.sqrt(rg.uniform(0, 1)); y = float(np.interp(d, [0, .2, .6, 1.1, 1.42, 1.5], [.80, .76, .58, .28, .05, .04])); M = align(np.array((cos(a) * rg.uniform(0, .8) * d, 1, sin(a) * rg.uniform(0, .8) * d)) / 1.3 / np.linalg.norm(np.array((cos(a) * d, 1, sin(a) * d)) / 1.3)); q = lathe([(0, 0), (0, .24), (.06, .24), (.06, 0)], 'gold', 8, 'y'); q = q.moved(np.asarray(M) if abs(np.linalg.det(M)) > .3 else np.eye(3), (cos(a) * d, y, sin(a) * d)); out.append(col(q, (.96, .74, .28) if i % 3 else (.90, .62, .20)))
    out += [lathe([(0, .22), (.08, .2), (.3, .06), (.45, .24), (.8, .36), (.82, .30), (.5, 0)], 'gold', 12, 'y', (.35, .62, -.25)).moved(np.eye(3))] + [col(ball((.95 * cos(t) - .2, .42 - .03 * i, .95 * sin(t) + .1), .09, 'faience', 5, 3), (TURQ, LAPIS, RED)[i % 3]) for i in range(11) for t in [i * .22 + .5]]
    return out


def shabti(n=8, m='glaze'):      # little servant figure, 1.6 high, glaze in the instance's colour, faces +Z
    b = lathe([(0, 0), (0, .26), (.10, .27), (.55, .24), (.95, .33), (1.12, .30), (1.22, .16), (1.23, 0)], m, n, 'y', angle=50).moved(np.diag([1, 1, .75])); out = [col(b, (1, 1, 1)), col(ball((0, 1.34, .02), .19, m, n, 5, (.95, 1.15, 1)), (1, 1, 1)), col(ball((0, 1.36, -.05), .23, m, n, 4, (1, 1.05, .95), lo=-.4), (.16, .2, .42))]
    return out + [col(bx((0, .62, .19), (.10, .62, .05), m, skip=('-z',)), (.25, .28, .5)), col(tube([(-.26, .98, .16), (0, .90, .26), (.26, .98, .16)], .05, m, 4), (.8, .85, .9))]


def sherd():      # broken bit of a painted pot, about 1 across, in the instance's colour
    P = [[(1.1 * sin(u) , .30 * cos(v) * cos(u) - .10, .9 * sin(v)) for u in np.linspace(-.62 + .15 * (j % 2), .55, 5)] for j, v in enumerate(np.linspace(-.55, .5, 4))]; s = sheet(P, 'sherd', up=(0, 1, 0)); s.lit = .6; s = split(s, lambda x, y, z: x, .12); s = split(s, lambda x, y, z: x, .28); return [facet(s, lambda x, y, z: (.22, .16, .14) if .12 < x < .28 else (1, 1, 1)), lit(col(Part(s.V - [0, .10, 0], s.F[:, ::-1], -s.N[:, ::-1], 'sherd'), (.7, .7, .7)), .5)]


def drift():      # sand blown against a wall, 2 long along X, 1 deep towards -Z, thin edges
    f = Field((-1.1, 1.1), (-.1, .7), (-1.0, .35), .05); h = np.clip(1 - f.X ** 2, 0, 1) * np.clip(1 - ((f.Z - .2) / -1.1) ** 1.0 * (f.Z < .2), 0, 1) ** 1.6 * (.55 + .12 * wob(f.X * 3, 0, f.Z * 3)); return [solid(f, np.maximum(np.maximum(f.Y - h + .015, -f.Y - .05), f.Z - .3), 'dust', 90, sym=False, hard=70, longest=1.4)]


# ------------------------------------------------------------------ side chambers, sunk into the masonry: rim at y = 0, floor at -D
def pit(w, d, D, rim=.35, wall=None, floor=.92, seed=1):      # rim of dressed slabs with an opening w x d, walls and a paved floor; wall(side, u) -> list of painted panels
    rg = np.random.default_rng(seed); out = []; a, b = w / 2, d / 2; T = 2.1
    for s in (-1, 1):      # rim
        x = -a - T
        while x < a + T - .1: l = min(rg.uniform(3.0, 4.6), a + T - x); l = a + T - x if a + T - x - l < 1.8 else l; out.append(col(rbox((x + l / 2, rim - .8, s * (b + T / 2)), (l - .10, 1.6, T), .09, 'lime'), LIME * rg.uniform(.92, 1.10))); x += l
        z = -b
        while z < b - .1: l = min(rg.uniform(3.0, 4.6), b - z); l = b - z if b - z - l < 1.8 else l; out.append(col(rbox((s * (a + T / 2), rim - .8 - .02, z + l / 2), (T, 1.6, l - .10), .09, 'lime'), LIME * rg.uniform(.92, 1.10))); z += l
    H = D + rim - 1.5
    for ax, s, L, o in ((0, 1, d, a), (0, -1, d, a), (1, 1, w, b), (1, -1, w, b)):      # inner faces with courses
        n = max(2, round(D / 1.5))
        for j in range(n):
            top = rim - 1.5; y0, y1 = -D + (D + top) * j / n, -D + (D + top) * (j + 1) / n; k = rg.uniform(.80, .92) + .02 * (j % 2); c = np.array((.74, .63, .46)) * k
            q = [(s * o, y0, -L / 2), (s * o, y0, L / 2), (s * o, y1, L / 2), (s * o, y1, -L / 2)] if ax == 0 else [(-L / 2, y0, s * o), (L / 2, y0, s * o), (L / 2, y1, s * o), (-L / 2, y1, s * o)]; N = np.array((-s, 0, 0) if ax == 0 else (0, 0, -s), float); F = [[0, 1, 2], [0, 2, 3]]; V = np.array(q, float)
            if np.cross(V[1] - V[0], V[2] - V[0]) @ N < 0: F = [t[::-1] for t in F]
            p = Part(V, F, np.tile(N, (2, 3, 1)), 'lime'); p.lit = .45; out.append(p.tint(lambda x, y, z: np.tile(c, (len(x), 1))))
    nx, nz_ = max(2, round(w / 3)), max(2, round(d / 2.4))
    for i in range(nx):
        for j in range(nz_): p = col(bx((-a + w * (i + .5) / nx, -D - .2 + rg.uniform(0, .04), -b + d * (j + .5) / nz_), (w / nx - .08, .4, d / nz_ - .08), 'lime', skip=('-y', '-x', '+x', '-z', '+z')), LIME * floor * rg.uniform(.88, 1.06)); p.lit = .5; out.append(p)
    p = bx((0, -D - .12, 0), (w, .1, d), 'dark', skip=('-y', '-x', '+x', '-z', '+z')); return out + [p]


def frieze(w, d, D, y0=.30, h=.42):      # painted bands and figures on the back wall (z = -d / 2) and the sides
    out = []; z = -d / 2 + .03; f0, f1 = -D + D * y0, -D + D * (y0 + h)
    out += [col(bx((0, (f0 + f1) / 2, z), (w - .1, f1 - f0, .03), 'paint_'), CREAM), col(bx((0, f1 + .10, z + .01), (w - .1, .2, .03), 'paint_'), LAPIS), col(bx((0, f0 - .10, z + .01), (w - .1, .2, .03), 'paint_'), RED)]
    H = f1 - f0; n = int(w / 1.15)
    for i in range(n):
        x = -w / 2 + w * (i + .5) / n; sk = (.60, .29, .16) if i % 2 else (.80, .56, .32); q = []
        if i % 4 == 3: q = [(disc(.22, .03, 'paint_', 10, 'z', (x, f0 + H * .68, z + .03)), RED), (bx((x, f0 + H * .3, z + .03), (.5, .12, .03), 'paint_'), LAPIS), (bx((x, f0 + H * .15, z + .03), (.5, .12, .03), 'paint_'), TURQ)]
        else: q = [(bx((x, f0 + H * .60, z + .03), (.24, H * .26, .03), 'paint_'), sk), (extr([(-.14, 0), (.24, 0), (.12, H * .27), (-.12, H * .27)], z + .015, z + .045, 'paint_').moved(t=(x, f0 + H * .24, 0)), CREAM if i % 2 else (.95, .93, .86)), (bx((x - .07, f0 + H * .13, z + .03), (.07, H * .24, .03), 'paint_'), sk), (bx((x + .10, f0 + H * .13, z + .03), (.07, H * .24, .03), 'paint_'), sk), (disc(.115, .035, 'paint_', 8, 'z', (x, f0 + H * .84, z + .03)), sk), (bx((x - .05, f0 + H * .87, z + .05), (.16, H * .16, .02), 'paint_'), BLACK), (bx((x + .26, f0 + H * .64, z + .03), (.36, .07, .03), 'paint_', rot('z', .5)), sk)]
        out += [lit(col(p, c), .6) for p, c in q]
    for s in (-1, 1): out += [lit(col(bx((s * (w / 2 - .03), y, 0), (.03, .2, d - .1), 'paint_'), c), .5) for y, c in ((f1 + .10, LAPIS), (f1 - .16, OCHRE), (f0 - .10, RED))]
    return [lit(p, max(p.lit, .55)) for p in out]


def lampdish(x, y, z): return [lathe([(0, 0), (0, .22), (.10, .30), (.26, .42), (.28, .34), (.16, 0)], 'clay', 10, 'y', (x, y, z))] + flame(x, y + .12, z, .8)
def at(ps, x, y, z, ry=0., s=1.): return [p.moved(rot('y', ry) * s, (x, y, z)) for p in ps]


def boatroom():      # 26 x 9: the solar boat of the king
    D = 4.6; out = pit(26, 9, D, .35, seed=2) + frieze(26, 9, D); L, B = 21., 3.0; n = 22; U = np.linspace(0, 1, n + 1); top = lambda u: -.9 + 2.3 * abs(u - .5) ** 2.4 * 5.3; hw = lambda u: B / 2 * max(.03, sin(PI * (.02 + .96 * u))) ** .7; ke = lambda u: -1.9 + 2.6 * abs(u - .5) ** 2.2 * 4.6; o = -D + 2.5; m = 5; X = lambda u: (u - .5) * L * (1 - .03 * abs(u - .5) * 2)
    for s in (-1, 1):
        for j in range(m):
            R = [[(X(u), o + top(u) + (ke(u) - top(u)) * sin(k / m * PI / 2), s * hw(u) * cos(k / m * PI / 2)) for u in U] for k in (j, j + 1)]; q = grid_part(np.array(R), 'plank', 45, False)
            if (q.N[..., 2] * s).mean() < 0: q = Part(q.V, q.F[:, ::-1], -q.N[:, ::-1], q.mat)
            out.append(col(q, ((.50, .30, .15), (.72, .50, .28), (.66, .45, .25), (.70, .49, .28), (.62, .42, .23))[j]))
        out.append(tube([(X(u), o + top(u) + .03, s * hw(u)) for u in U], .10, 'timber', 5))
    dk = sheet([[(X(u), o + top(u) - .12, e * hw(u) * .96) for u in U[2:-2]] for e in (1, 0, -1)], 'plank'); dk = dk if dk.N[..., 1].mean() > 0 else Part(dk.V, dk.F[:, ::-1], -dk.N[:, ::-1], dk.mat); out.append(col(dk, (.76, .56, .33)))
    for s in (-1, 1): e = 0 if s < 0 else 1; T = o + top(e); P = [(X(e) - s * .2, T - .3, 0), (X(e) + s * .35, T + .7, 0), (X(e) + s * .15, T + 1.5, 0), (X(e) - s * .25, T + 1.9, 0)]; out += [tube(P, [.26, .20, .16, .10], 'gold', 7), ball(P[-1], .30, 'gold', 8, 5, (.6, 1, 1.2))]
    out += [col(bx((-1.6, o + .05, 0), (5.2, 1.6, 1.9), 'plank'), (.80, .60, .36)), col(rbox((-1.6, o + .92, 0), (5.7, .16, 2.3), .05, 'paint_'), LAPIS)] + [bx((-1.6 + i * .95, o + .05, s * .97), (.12, 1.6, .06), 'gold') for i in range(-2, 3) for s in (-1, 1)] + [q for p in ((3.4, 0),) for q in at(mummy(2.9, (.93, .69, .24), LAPIS, 260, False), p[0], o - .98, p[1], PI / 2)]
    for i in range(5): out += [tube([(2.4 + i * 1.1, o - .55, s * 1.2), (1.0 + i * 1.1, -D + .5, s * 3.1)], .06, 'timber', 4) for s in (-1, 1)] + [col(bx((.85 + i * 1.1, -D + .42, s * 3.25), (.7, .06, .36), 'plank', rot('z', .5)), (.70, .48, .27)) for s in (-1, 1)]
    for x in (-6.5, -2.2, 2.2, 6.5): out.append(col(rbox((x, -D + .3 + .5 * (abs(x) > 4), 0), (.6, .7 + 1.0 * (abs(x) > 4), 2.6), .06, 'lime'), LIME * .9))
    return out + lampdish(-12, -D, 3.6) + lampdish(12, -D, 3.6) + [q for i in range(4) for q in at(vase_low(i), 9.4 + (i % 2) * 1.3, -D, 2.6 + (i // 2) * -1.3 + 0, 0, .8)]


def vase_low(k):      # simple storage jar, about 2 high
    pr = [[(0, 0), (.02, .35), (.7, .78), (1.3, .74), (1.7, .36), (2.0, .42), (2.02, .30), (1.7, 0)], [(0, 0), (.02, .5), (.5, .85), (1.0, .80), (1.3, .55), (1.45, .62), (1.46, .5), (1.2, 0)], [(0, 0), (.02, .22), (.9, .62), (1.7, .52), (2.0, .24), (2.3, .30), (2.32, .2), (2.0, 0)]][k % 3]; c = ((.72, .39, .22), (.80, .56, .34), (.60, .30, .18), (.82, .68, .48))[k % 4]; r = float(np.interp(1.0, [q[0] for q in pr[:5]], [q[1] for q in pr[:5]]))
    return [col(lathe(pr, 'clay', 11, 'y', angle=50), c), col(lathe([(.95, r + .015), (1.08, r + .012)], 'paint_', 11, 'y'), (LAPIS, CREAM, (.2, .12, .09))[k % 3])]


def embalm():      # 14 x 10: workshop of the embalmers
    D = 4.4; out = pit(14, 10, D, .35, seed=3) + frieze(14, 10, D)
    for s in (-1, 1): out += [col(rbox((-1.0, -D + 1.35, .3 + s * .85), (6.4, .34, .34), .08, 'paint_'), OCHRE)] + [tube([(-1.0 + x, -D, .3 + s * .85), (-1.0 + x, -D + 1.3, .3 + s * .85)], .15, 'gold', 6) for x in (-2.7, 2.6)] + [col(ball((2.5, -D + 1.75, .3 + s * .85), .42, 'gold', 9, 6), (.92, .68, .24)), tube([(-4.1, -D + 1.4, .3 + s * .85), (-4.7, -D + 2.0, .3 + s * .85), (-4.5, -D + 2.7, .3 + s * .85)], .09, 'gold', 5)]
    out += [col(bx((-1.0, -D + 1.45, .3), (6.0, .12, 1.5), 'plank'), (.62, .42, .24))]; m = mummy(5.4, (.88, .82, .68), (.88, .82, .68), 260, False, 'linen'); out += at(m, -1.0, -D + 1.5, .3, PI / 2) + [lit(tube([(-1.0 + x - .1, -D + 1.55, .3 - .62), (-1.0 + x + .1, -D + 2.10, .3), (-1.0 + x - .1, -D + 1.55, .3 + .62)], .05, 'linen', 4), .6) for x in np.linspace(-2.0, 1.6, 8)]
    for i in range(4): out += at(canopic(i), 4.6 + (i % 2) * 1.35, -D, -3.4 + (i // 2) * 1.6, -PI / 2, .95)
    out += [col(rbox((-5.4, -D + .7, -3.6), (2.2, 1.4, 1.6), .08, 'plank'), (.66, .46, .26))] + [col(lathe([(0, .3), (.42, .3), (.45, 0)], 'linen', 9, 'y', (-5.9 + i * .65, -D + 1.4, -3.6 + .2 * (i % 2))), CREAM) for i in range(3)] + at(folk('jackal'), -2.6, -D, -2.1, .25, 1.35) + at(folk('priest'), 1.4, -D, 2.6, PI - .2, 1.3)
    return out + lampdish(6.1, -D, 4.0) + lampdish(-6.1, -D, 4.0) + [q for i in range(3) for q in at(vase_low(i + 1), 5.4 - i * 1.3, -D, 3.9 - .3 * (i % 2), i, .72)]


def folk(kind):      # painted wooden figure, 2.05 high, faces +Z
    sk = (.52, .27, .15); W = (.95, .93, .86); o = [col(lathe([(.62, .30), (.95, .22), (1.08, .20)], 'tint', 8, 'y', angle=60).moved(np.diag([1, 1, .75])), W), col(lathe([(1.05, .19), (1.35, .27), (1.55, .24), (1.64, .08)], 'tint', 8, 'y', angle=60).moved(np.diag([1, 1, .65])), sk), col(ball((0, 1.83, .02), .17, 'tint', 8, 6, (.95, 1.1, 1)), sk)]
    o += [lit(col(tube([(s * .11, .7, 0), (s * .12, .05, .04 * s)], [.10, .07], 'tint', 5), sk)) for s in (-1, 1)] + [col(bx((s * .12, .04, .08 + .04 * s), (.13, .08, .3), 'tint', skip=('-y',)), sk) for s in (-1, 1)] + [col(tube([(s * .26, 1.5, 0), (s * .33, 1.2, .1), (s * .20, 1.12, .38)], [.08, .07, .05], 'tint', 5), sk) for s in (-1, 1)] + [col(lathe([(1.50, .27), (1.58, .22), (1.62, .12)], 'tint', 8, 'y').moved(np.diag([1, 1, .72])), LAPIS)]
    if kind == 'jackal': o += [ball((0, 1.92, .0), .21, 'ebony', 8, 6), lathe([(.05, .13), (.42, .06), (.45, 0)], 'ebony', 6, 'z', (0, 1.86, .02))] + [lathe([(0, .08), (.36, .01), (.37, 0)], 'ebony', 4, 'y', (s * .10, 2.05, -.03)) for s in (-1, 1)]
    if kind == 'priest': o += [tube([(.22, 0, .42), (.22, 2.3, .42)], .03, 'gold', 4), ball((.22, 2.35, .42), .09, 'gold', 6, 4)]
    if kind == 'digger': o = [col(p, (.76, .66, .46)) if i < 2 else p for i, p in enumerate(o[:-1])] + [lathe([(1.90, .34), (1.93, .34), (1.98, .23), (2.10, .20), (2.18, .10), (2.19, 0)], 'tint', 10, 'y').tint(lambda x, y, z: np.tile((.88, .80, .62), (len(x), 1)))]
    return o


def stores():      # 14 x 10: rows of jars, sacks of grain, baskets
    D = 4.2; out = pit(14, 10, D, .35, seed=4) + frieze(14, 10, D, .42, .36)
    for i in range(5):
        for j in range(3): out += at(vase_low((i + j * 2) % 7), -5.9 + i * 1.75, -D, -3.8 + j * 1.8 + .2 * (i % 2), i * 1.7 + j, .95)
    for i, (x, z) in enumerate(((3.6, -3.6), (5.4, -3.3), (4.6, -1.7))): out += [col(lathe([(0, .75), (.5, .92), (1.0, .85), (1.25, .70), (1.18, .60)], 'rope', 12, 'y', (x, -D, z), 50), (.72, .56, .34)), col(ball((x, -D + 1.05, z), .72, 'dust', 12, 5, (1, .42, 1)), ((.88, .70, .34), (.60, .22, .14), (.90, .80, .56))[i])]
    for i, (x, z) in enumerate(((3.4, 1.6), (5.2, 1.4), (4.4, 3.2), (6.0, 3.1))): out += [col(ball((x, -D + .55, z), .85, 'linen', 9, 6, (1, .75, .8)), (.80, .70, .52)), col(tube([(x, -D + 1.1, z), (x + .15, -D + 1.42, z)], [.16, .22], 'linen', 6), (.74, .63, .45))]
    return out + at(folk('priest'), 1.9, -D, 3.2, 2.4, 1.3) + lampdish(-6.2, -D, 4.1) + lampdish(6.2, -D, -.2)


def army():      # 14 x 10: the king's shabti servants in rows, their chest
    D = 3.8; out = pit(14, 10, D, .35, seed=5) + frieze(14, 10, D, .36, .40); cs = [np.array(c) for c in ((.12, .56, .58), (.10, .42, .62), (.20, .62, .52))]
    for i in range(9):
        for j in range(4):
            for k, p in enumerate(shabti(6, 'faience')): q = p.moved(np.eye(3) * 1.15, (-5.6 + i * 1.4, -D, -3.4 + j * 1.75)); q.C = np.clip(p.C * cs[(i * 3 + j) % 3] * 1.25, 0, 1); out.append(q)
    return out + at(chest(), 0, -D, 3.7, 0, .8) + lampdish(-6.1, -D, 4.1) + lampdish(6.1, -D, 4.1)


def queen():      # 14 x 10: the queen's chamber: pink sarcophagus, golden bed and chair
    D = 4.6; out = pit(14, 10, D, .35, seed=6, floor=1.0) + frieze(14, 10, D, .28, .46); out += [q.moved(rot('y', PI / 2) * .72, (-2.4, -D + .3, -.6)) for q in mummy(8.0, (.93, .69, .24), TURQ, 800)] + [col(rbox((-2.4, -D + .16, -.6), (6.8, .32, 2.8), .08, 'gran'), (.62, .42, .38))]
    for s in (-1, 1): out += [bx((4.6, -D + .95, -2.6 + s * .8), (4.0, .16, .16), 'gold')] + [tube([(4.6 + x, -D, -2.6 + s * .8), (4.6 + x, -D + .95, -2.6 + s * .8)], .10, 'gold', 5) for x in (-1.8, 1.8)]
    out += [col(bx((4.6, -D + 1.0, -2.6), (3.7, .12, 1.5), 'linen'), CREAM), bx((2.7, -D + 1.6, -2.6), (.12, 1.2, 1.7), 'gold'), col(ball((5.8, -D + 1.18, -2.6), .3, 'linen', 8, 5, (.7, .6, 2)), RED)]
    out += [bx((5.0, -D + .8, 1.4), (1.2, .12, 1.2), 'gold'), bx((5.55, -D + 1.6, 1.4), (.12, 1.6, 1.2), 'gold'), col(bx((5.0, -D + .9, 1.4), (1.0, .1, 1.0), 'linen'), LAPIS)] + [tube([(5.0 + x, -D, 1.4 + z), (5.0 + x, -D + .8, 1.4 + z)], .08, 'gold', 5) for x in (-.5, .5) for z in (-.5, .5)]
    return out + at(chest(), 1.6, -D, 3.7, 0, .75) + at(chest(), -2.0, -D, 3.7, 0, .75) + at(vase(1)[:4], -5.6, -D, 3.4, 0, .8) + at(canopic(3), -5.8, -D, -3.6, -PI / 2, 1.0) + at(canopic(2), -4.4, -D, -3.8, -PI / 2, 1.0) + lampdish(6.2, -D, 4.1) + lampdish(-6.2, -D, .8)


def scarab():      # great scarab with a sun disc, 5 long, faces +X
    f = Field((-2.7, 3.2), (-.05, 2.2), (-2.1, 2.1), .085); d = E(f, (-.5, .7, 0), (2.0, 1.15, 1.5)); d = smin(d, E(f, (1.25, .72, 0), (.85, .85, 1.25)), .1); d = smin(d, E(f, (2.05, .62, 0), (.60, .50, .72)), .1); d = d + .06 * (np.abs(f.Z) < .06) * (f.X < .6) + .06 * (np.abs(f.X - .62) < .07)
    for s in (-1, 1): d = smin(d, chain(f, [(1.3, .4, s * 1.1, .20), (2.0, .35, s * 1.65, .16), (2.75, .25, s * 1.15, .12)], .05), .08); d = smin(d, chain(f, [(-.2, .35, s * 1.3, .20), (.3, .25, s * 1.85, .14)], .05), .08); d = smin(d, chain(f, [(-1.5, .4, s * 1.1, .20), (-2.2, .25, s * 1.6, .14)], .05), .08)
    p = solid(f, np.maximum(d, -f.Y), 'faience', 1300, sym=False, hard=55, longest=1.4).tint(lambda x, y, z: lay(lay(np.tile((.10, .26, .60), (len(x), 1)), TURQ, .9 * ((x > .6) & (x < 1.8))), OCHRE, .95 * (y < .5) * (np.abs(z) > 1.0))); return [p, col(ball((3.1, 1.15, 0), .62, 'gold', 14, 9), (.95, .62, .2))]


def scarabroom():      # 14 x 10: the great scarab between four pillars with Osiris figures
    D = 4.6; out = pit(14, 10, D, .8, seed=7) + frieze(14, 10, D, .30, .44) + [col(rbox((0, -D + .5, 0), (6.4, 1.0, 4.4), .10, 'gran'), (.50, .36, .33)), bx((0, -D + .92, 0), (6.46, .12, 4.46), 'gold')] + at(scarab(), -.2, -D + 1.0, 0, 0, 1.05)
    for x in (-5.2, 5.2):
        for z in (-3.1, 3.1):
            out += [col(rbox((x, -D + 2.35, z), (1.5, 4.7, 1.5), .08, 'lime'), LIME * 1.04), col(bx((x, -D + 4.3, z), (1.56, .3, 1.56), 'paint_'), LAPIS), col(bx((x, -D + 3.95, z), (1.56, .2, 1.56), 'paint_'), RED)]; s = shabti(8, 'faience')
            for p in s: q = p.moved(np.eye(3) * 2.0, (x, -D, z + .95)); q.C = np.clip(p.C * [.95, .93, .84], 0, 1); out.append(q)
    return out + lampdish(-3.2, -D, 4.2) + lampdish(3.2, -D, 4.2)


def catroom():      # 14 x 10: sacred cats: statues, mummies in niches, bowls
    D = 4.2; out = pit(14, 10, D, .8, seed=8) + frieze(14, 10, D, .40, .38); out += at(bast(), 0, -D, -2.6, 0, 1.25) + at(bast(), -3.6, -D, -3.0, .15, .85) + at(bast(), 3.6, -D, -3.0, -.15, .85)
    for i in range(12): x, z = -5.8 + (i % 6) * 2.3, .9 + (i // 6) * 2.0; out += [col(lathe([(0, 0), (.02, .30), (.7, .34), (1.05, .20), (1.10, .16)], 'linen', 8, 'y', (x, -D, z), 50), (.84, .76, .58) if i % 2 else (.72, .52, .34)), col(ball((x, -D + 1.28, z), .25, 'linen', 8, 5), (.86, .78, .60))] + [lathe([(0, .09), (.26, 0)], 'linen', 4, 'y', (x + s * .13, -D + 1.44, z)) for s in (-1, 1)] + [col(lathe([(y, .36), (y + .1, .36)], 'paint_', 8, 'y', (x, -D, z)), RED) for y in (.3, .65)]
    return out + lampdish(-6.1, -D, -3.9) + lampdish(6.1, -D, -3.9) + [lathe([(0, .5), (.12, .62), (.32, .70), (.33, .6), (.15, 0)], 'gold', 12, 'y', (x, -D, -.6)) for x in (-1.6, 1.6)]


def shaft():      # 6 x 6: shaft with a ladder and a winch
    D = 9.; out = pit(6, 6, D, .5, seed=9, floor=.5) + [tube([(x, -D, -1.2), (x, 1.3, -2.6)], .12, 'plank', 5) for x in (-1.6, -.4)] + [lit(tube([(-1.6, -D + (D + 1.0) * t, -1.2 - 1.36 * t), (-.4, -D + (D + 1.0) * t, -1.2 - 1.36 * t)], .09, 'plank', 4), .5) for t in np.linspace(.06, .97, 13)]
    for s in (-1, 1): out += [tube([(1.5 + s * 1.9 * 0, .3, s * 3.9), (1.5, 3.2, s * 3.4)], .16, 'timber', 6), tube([(3.6, .3, s * 3.9), (1.5, 3.2, s * 3.4)], .14, 'timber', 6)]
    return out + [lathe([(-3.7, .22), (3.7, .22)], 'timber', 9, 'z', (1.5, 3.1, 0)), lathe([(-.8, .42), (.8, .42)], 'rope', 10, 'z', (1.5, 3.1, 0)), tube([(1.5, 3.1, 3.7), (1.5, 3.7, 3.9), (1.5, 3.7, 4.5)], .08, 'iron', 5), tube([(1.12, 3.0, 0), (1.12, -2.2, 0)], .05, 'rope', 4), lathe([(-3.4, .45), (-2.5, .62), (-2.5, .52), (-3.2, 0)], 'plank', 12, 'y', (1.12, 0, 0)), col(ball((1.12, -2.5, 0), .5, 'dust', 9, 4, (1, .4, 1)), (.80, .66, .44))] + lampdish(-3.9, .5, 3.6)


# ------------------------------------------------------------------ the diggers' camps on top of the masonry
def crate(w, h, d, x, y, z, ry=0., open_=False):
    c = (.66, .47, .27); M = rot('y', ry); q = [lit(col(bx((0, h / 2, 0), (w - .16, h - .1, d - .16), 'plank'), np.array(c) * .8), .6)] + [col(bx((sx * (w / 2 - .09), h / 2, sz * (d / 2 - .09)), (.18, h, .18), 'plank'), c) for sx in (-1, 1) for sz in (-1, 1)] + [col(bx((0, yy, sz * (d / 2 - .05)), (w - .1, .22, .10), 'plank'), c) for yy in (.12, h - .12) for sz in (-1, 1)] + [col(bx((sx * (w / 2 - .05), yy, 0), (.10, .22, d - .1), 'plank'), c) for yy in (.12, h - .12) for sx in (-1, 1)]
    q += [col(ball((0, h - .1, 0), .45 * min(w, d), 'rope', 10, 4, (w / min(w, d), .28, d / min(w, d))), (.82, .68, .40))] if open_ else [col(bx((i, h + .03, 0), (w / 4 - .05, .10, d), 'plank'), np.array(c) * (1.05, .94)[k % 2]) for k, i in enumerate((np.arange(4) - 1.5) * w / 4)]; return [lit(p.moved(M, (x, y, z)), max(p.lit, .5)) for p in q]


def lantern(x, y, z): return [col(lathe([(0, .30), (.16, .34), (.22, .22)], 'iron', 10, 'y', (x, y, z)), (.60, .16, .10)), col(ball((x, y + .52, z), .20, 'flame', 8, 6, (1, 1.4, 1)), (1, .74, .34)), col(lathe([(.84, .22), (.94, .26), (1.05, .08), (1.06, 0)], 'iron', 10, 'y', (x, y, z)), (.60, .16, .10)), tube([(x + .28 * cos(a), y + .95 + .42 * sin(a), z) for a in np.linspace(0, PI, 7)], .025, 'iron', 3)] + [tube([(x + .24 * cos(a), y + .2, z + .24 * sin(a)), (x + .24 * cos(a), y + .9, z + .24 * sin(a))], .02, 'iron', 3) for a in (0, 2.1, 4.2)]


def camp1():      # table with a plan and a lantern, crates, two people; about 9 x 7
    out = [col(bx((0, 1.45, 0), (4.2, .12, 2.4), 'plank'), (.74, .55, .33))] + [lit(tube([(x, 0, z * s), (x * .8, 1.42, -z * s)], .08, 'timber', 4), .7) for x in (-1.7, 1.7) for z in (1.0,) for s in (-1, 1)] + [col(bx((-.3, 1.525, .1), (2.6, .03, 1.7), 'paint_', rot('y', .08)), (.80, .84, .88))] + [col(bx((-.3 + x, 1.545, .1 + z), (w, .02, d), 'paint_', rot('y', .08)), LAPIS) for x, z, w, d in ((0, -.5, 1.8, .06), (-.8, 0, .06, 1.0), (.7, .1, .06, .8), (0, .5, 1.6, .06), (.1, 0, .9, .05))]
    out += lantern(1.6, 1.51, -.5) + [col(lathe([(0, .16), (.34, .18), (.36, .13), (.1, 0)], 'faience', 9, 'y', (1.3, 1.51, .6)), CREAM)] + crate(2.2, 1.6, 1.6, -4.0, 0, -1.2, .2) + crate(1.7, 1.3, 1.5, -4.1, 1.72, -1.2, -.25) + crate(2.0, 1.4, 1.6, 3.8, 0, 1.2, -.3, True) + [q.moved(rot('z', .3) * .55, (3.8, 1.25, 1.1)) for q in vase_low(2)]
    return out + at(folk('digger'), -.6, 0, -2.1, .1, 1.35) + at(folk('digger'), .9, 0, 2.3, PI + .3, 1.35)


def camp2():      # camera on a tripod, digger with a spade, rope, pick, finds on a cloth; about 9 x 6
    top = np.array((-2.6, 2.5, 0)); out = [tube([top, top + (1.0 * cos(a), -2.5, 1.0 * sin(a))], [.07, .05], 'plank', 4) for a in (.5, 2.6, 4.7)] + [col(rbox(top + (0, .42, 0), (.9, .8, .7), .06, 'timber'), (.40, .22, .11)), lathe([(.45, .24), (.8, .26), (.85, .18), (.7, 0)], 'gold', 10, 'x', top + (0, .42, 0)), col(sheet([[top + (-.45 - .9 * u, .85 - .35 * u + (0 if abs(v) < .9 else -.5), v * .45) for u in np.linspace(0, 1, 4)] for v in (1, .8, -.8, -1)], 'linen'), (.10, .09, .10))]
    out += at(folk('digger'), -4.3, 0, .2, PI / 2, 1.35) + at(folk('digger'), 2.9, 0, -1.5, 2.6, 1.35) + [tube([(3.6, 0, -.6), (3.1, 2.4, -1.1)], .05, 'plank', 4), bx((3.68, .3, -.52), (.42, .6, .06), 'iron', rot('y', .7)), col(bx((1.4, .05, 1.4), (4.6, .08, 2.6), 'linen', rot('y', .05)), (.62, .22, .16)), col(bx((1.4, .06, 1.4), (4.2, .08, 2.2), 'linen', rot('y', .05)), (.90, .83, .66))]
    out += at(vase_low(0), .0, .1, 1.0, 0, .6) + at(vase_low(4), 1.1, .1, 1.9, 0, .55) + [q.moved(rot('y', .4) * .8, (2.2, .1, .8)) for q in stone(2)] + at(mummy(1.9, (.12, .56, .58), LAPIS, 200, False, 'faience'), 3.0, .1, 1.8, 1.2) + [tube([((.75 - .1 * k) * cos(a) - .6, .10 + .16 * k, (.75 - .1 * k) * sin(a) - 1.8) for a in np.linspace(0, TAU, 13)[:-1]], .10, 'rope', 5, True) for k in range(3)]
    return out + lantern(-.8, .1, 2.4) + [col(bx((0, 0, 0), (.01, .01, .01), 'linen'), CREAM)][:0]


def camp3():      # half-dug block with a ladder, measuring rods, a crate and a wheelbarrow; about 8 x 6
    out = [q.moved(np.diag([2.2, 2.0, 2.4]), (-2.4, 0, -.6)) for q in stone(1)] + [q.moved(rot('y', 1) @ np.diag([1.3, 1.1, 1.2]), (-.2, 0, 1.6)) for q in stone(2)] + crate(1.9, 1.3, 1.5, 3.6, 0, -1.6, .3)
    for i in range(6): out += [col(bx((-2.4 + i * .7, .06, 2.9), (.7, .12, .16), 'paint_'), RED if i % 2 else CREAM), col(bx((-4.9, .35 + i * .7, 1.0), (.16, .7, .16), 'paint_'), RED if i % 2 else CREAM)]
    B = [(2.0, .5), (3.6, .5), (3.9, 1.15), (1.7, 1.15)]; out += [col(extr(B, .3, 1.7, 'timber'), (.52, .33, .18)), col(ball((2.8, 1.12, 1.0), .72, 'dust', 10, 4, (1.35, .5, .9)), (.80, .66, .44)), lathe([(-.12, .5), (.12, .5)], 'timber', 14, 'z', (1.6, .5, 1.0))] + [tube([(1.7, .7, 1.0 + s * .55), (5.2, 1.05, 1.0 + s * .75)], .07, 'plank', 4) for s in (-1, 1)] + [tube([(3.6, .7, 1.0 + s * .6), (3.7, 0, 1.0 + s * .6)], .06, 'plank', 4) for s in (-1, 1)]
    return out + at(folk('digger'), .7, 0, -1.5, -1.2, 1.35) + lantern(-2.4, 1.92, -.6)


PROPS = {'jamb': jamb, 'slab': slab, 'torch': torch, 'crackblock': crackblock, 'heap': heap, 'sarco': sarco, **{f'canopic{k}': (lambda k=k: canopic(k)) for k in range(4)}, 'shrine': shrine, 'guardian': guardian, 'chest': chest, 'chariot': chariot, 'bast': bast, 'anubis': anubis, 'vase1': lambda: vase(0), 'vase2': lambda: vase(1), 'urn': urn, 'coins': coins, 'shabti': shabti, 'sherd': sherd, 'drift': drift,
         'pebble1': lambda: moselle.pebble(0), 'pebble2': lambda: moselle.pebble(1), 'boatroom': boatroom, 'embalm': embalm, 'stores': stores, 'army': army, 'queen': queen, 'scarabroom': scarabroom, 'catroom': catroom, 'shaft': shaft, 'camp1': camp1, 'camp2': camp2, 'camp3': camp3}
