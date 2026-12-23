"""Vinyl Frenzy: tone arms, mixer caps, loudspeaker fronts, laptop, headphones and the DJ's things. 1 unit = 1 cm. Foot at y = 0 unless noted; lights, screens, records, sleeves and printed plates come from the game."""
from vh_lib import *
from garden import mix, lay, step, wob, sheet, join, paint
from gingerbread import col, facet, bx as _bx
from toybox import cap, chain, extr
from fouer import lit
from pinball import fluted, screwhead
from watchmaker import loft, slab, at, ears
from watertable import two, cyl
cos, sin = math.cos, math.sin
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .85) if sorted(size)[1] > 2.4 else p
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 33 plush, 36 smooth wood upright, 35 along X)
MAT.update(any=((1, 1, 1), .55, 0, 0, 0), plas=((.105, .105, .125), .42, 0, .35, 0), plasc=((1, 1, 1), .45, 0, .3, 1), gloss=((1, 1, 1), .22, 0, .8, 0), rubb=((.10, .10, .115), .72, 0, 0, 0), alum=((.78, .80, .84), .28, .8, 0, 0), chrome=((.86, .88, .92), .14, .85, .2, 0), gun=((.23, .235, .27), .34, .75, 0, 0), leath=((.115, .11, .13), .5, 0, .2, 0), foam=((1, 1, 1), .85, 0, 0, 1), gold=((.95, .74, .30), .25, .8, .2, 0), walnut=((.42, .23, .12), .45, 0, .35, 35), velvet=((.10, .10, .125), .95, 0, 0, 33), tapem=((.085, .085, .095), .8, 0, 0, 0), card=((.72, .56, .38), .9, 0, 0, 0), canvas_=((.17, .16, .20), .95, 0, 0, 33), fruit=((1, 1, 1), .35, 0, .5, 0), cone_=((.13, .13, .15), .8, 0, 0, 0))
G0 = np.eye(3); D, W, PINK, CY = (.10, .10, .12), (.94, .94, .96), (1., .23, .66), (.22, .85, 1.)


# ------------------------------------------------------------------ the decks
def armbase():      # tone arm base about the pivot, 3.8 radius, up to y = 2.2; cue lever and anti-skate dial with it
    out = [lathe([(0, 3.75), (.15, 3.85), (.9, 3.8), (1.1, 3.65), (1.12, 3.1)], 'gun', 44, 'y', angle=35), fluted([(1.1, 2.75, 0), (1.12, 2.9, .012), (1.75, 2.9, .012), (1.8, 2.7, 0), (1.82, 2.2, 0)], 'alum', 96, 32, 'y', ang=40), lathe([(1.8, 1.75), (2.0, 1.7), (2.05, 1.4), (2.05, 0)], 'gun', 28, 'y', angle=40)]
    for i in range(24): a = i / 24 * TAU; out.append(lit(col(_bx((0, 1.135, 0), (.34 if i % 4 == 0 else .2, .02, .05), 'any', skip=('-y',)).moved(rot('y', a), (3.36 * cos(a), 0, -3.36 * sin(a))), W), 1))
    for a in (.8, 2.9, 5.0): out += [lit(p, p.lit) for p in screwhead(3.35 * cos(a), 1.1, 3.35 * sin(a), .22, 'chrome')]
    out += [col(rbox((4.4, .35, 8), (1.1, .7, 3.2), .25, 'plas', 2), D), lit(tube([(4.4, .6, 7.4), (4.5, 1.5, 7.0), (5.0, 1.9, 6.0), (5.1, 1.9, 5.0)], .20, 'chrome', 8), .95), ball((5.12, 1.9, 4.8), .40, 'plas', 10, 7)]
    return out + [fluted([(0, 1.05, 0), (.1, 1.1, .03), (.55, 1.05, .03), (.65, .9, 0), (.66, 0, 0)], 'alum', 60, 20, 'y', (1.5, 0, -5.6), 40), lit(col(_bx((1.5, .67, -5.15), (.1, .02, .7), 'any', skip=('-y',)), (.9, .2, .2)), 1)]
def arm(c):      # the moving arm about its pivot (y = 0 in the arm's own plane), tip along +X; the stylus reaches 1.85 below
    out = [lathe([(1.2, .52), (1.4, .60), (1.9, .60), (2.1, .50), (19.9, .44), (20.0, .56), (21.1, .56), (21.2, .40)], 'chrome', 16, 'x', (0, -.05, 0), 45)]
    out += [lathe([(-.55, 0), (-.55, 1.15), (-.4, 1.25), (.75, 1.25), (.85, 1.15), (.85, 0)], 'gun', 28, 'y', angle=40)] + [rbox((0, .2, s * 1.55), (1.3, 1.9, .42), .15, 'alum', 2) for s in (-1, 1)] + [lathe([(-2.0, 0), (-2.0, .30), (-1.8, .42), (1.8, .42), (2.0, .30), (2.0, 0)], 'gold', 12, 'z', (0, .25, 0), 40), rbox((0, 1.05, 0), (1.3, .25, 3.4), .1, 'alum', 2)]
    out += [lathe([(-4.5, .42), (-1.0, .42)], 'chrome', 14, 'x'), fluted([(-6.8, .5, 0), (-6.75, 1.4, 0), (-6.6, 1.55, .015), (-4.1, 1.55, .015), (-3.95, 1.45, 0)], 'gun', 90, 30, 'x', ang=40), lathe([(-3.98, 1.5), (-3.9, 1.64), (-3.45, 1.64), (-3.35, 1.5), (-3.34, .5)], 'alum', 32, 'x', angle=40)]
    for i in range(10): a = i / 10 * TAU; out.append(lit(col(_bx((-3.67, 1.645, 0), (.3, .02, .07), 'any', skip=('-y',)).moved(rot('x', a)), D), 1))
    sh = [(-1.0, -.62), (-.4, -.95), (2.4, -.95), (2.75, -.6), (2.75, .6), (2.4, .95), (-.4, .95), (-1.0, .62)]; hs = [slab(sh, -.16, .16, 'gun', .08, 30), col(rbox((1.0, -.78, 0), (2.1, 1.05, 1.35), .16, 'gloss', 2), c), lit(col(rbox((1.0, -.78, 0), (1.3, .5, 1.40), .06, 'gloss'), W), 1), col(rbox((1.75, -1.25, 0), (.8, .5, .8), .1, 'gloss', 2), W), lit(tube([(1.7, -1.45, 0), (2.25, -1.66, 0)], .07, 'chrome', 6), 1), lit(ball((2.27, -1.72, 0), .11, 'gold', 6, 5), 1), lit(tube([(1.9, .12, .95), (2.6, .15, 1.45), (3.2, .35, 1.65), (3.6, .75, 1.70)], .11, 'chrome', 7), 1)]
    for x in (.35, 1.65): hs += [lit(p, 1) for p in screwhead(x, .15, .55, .18, 'chrome') + screwhead(x, .15, -.55, .18, 'chrome')]
    for k, cc in enumerate(((.9, .2, .2), (.2, .5, .95), (.2, .75, .35), W)): z = -.36 + .24 * k; hs.append(lit(col(tube([(-.95, -.25, z), (-.5, -.55, z), (-.05, -.62, z)], .05, 'any', 5), cc), 1))
    return out + at(hs, 22.0, -.35, 0, ry=.32)
def armrest():      # rest post with its clip; the arm lies along X, its axis at y = 2.65
    P = [(.66 * cos(a), .66 * sin(a)) for a in np.linspace(PI * 1.08, TAU * .98, 9)] + [(.95, .3), (.95, .55), (.72, .55)]; I = [(1.0 * x, y) for x, y in ((.95, -.1), (.8, -.85), (-.8, -.85), (-.95, -.1), (-.95, .5), (-.72, .5))]
    yo = [(z, 2.65 + y) for z, y in P[:9]]; U = [(-.95, 2.6), (-.85, 1.75), (.85, 1.75), (.95, 2.6), (.95, 3.1), (.7, 3.1)] + [(z, y) for z, y in yo[::-1]] + [(-.7, 2.95), (-.95, 2.95)]
    q = extr(U, -.55, .55, 'plas').moved(rot('y', PI / 2)); return [lathe([(0, 1.0), (.2, 1.05), (.4, .7), (1.7, .5), (1.85, .6)], 'gun', 18, 'y', angle=40), q]
def deckbits():      # buttons, pitch knob and light base about the deck's centre; the lamps come from the game
    out = [rbox((-17.8, .16, 15.6), (4.8, .62, 2.8), .26, 'plas', 3), rbox((-12.2, .14, 14.6), (2.2, .52, 1.4), .18, 'plas', 2), rbox((-9.2, .14, 14.6), (2.2, .52, 1.4), .18, 'plas', 2)] + [lit(p, 1) for p in [col(extr([(-18.7, -16.1), (-17.6, -15.6), (-18.7, -15.1)], .465, .49, 'any').moved(rot('x', -PI / 2)), W)] + [col(_bx((-16.9 + d, .48, 15.6), (.28, .02, .95), 'any', skip=('-y',)), W) for d in (0, .55)]]
    f = [(z, y) for z, y in ((-.72, 0), (-.72, .42), (-.5, .82), (-.16, .9), (.16, .9), (.5, .82), (.72, .42), (.72, 0))]; out.append(loft([[(x, y, 8.3 + z * k) for z, y in f] for x, k in ((17.25, .9), (17.35, 1), (19.75, 1), (19.85, .9))], 'plas', 25)); out += [lathe([(0, 1.35), (.1, 1.45), (.22, 1.4), (.24, .62)], 'gun', 24, 'y', (-19.5, 0, 12.5), 40), lathe([(0, 1.5), (.05, 1.6), (.25, 1.5), (.28, .95)], 'gun', 24, 'y', (-21.2, 0, 5.5), 40)]
    for x, z in ((-20.9, -16.2), (20.9, -16.2), (-20.9, 16.4), (20.9, 16.4)): out += [lit(p, .95) for p in screwhead(x, .0, z, .42, 'chrome')]
    return out


# ------------------------------------------------------------------ the mixer
def mixknob(): return [fluted([(0, 1.3, 0), (.2, 1.32, 0), (.32, 1.12, .035), (1.3, 1.02, .035), (1.42, .92, 0)], 'plas', 72, 18, 'y', ang=35), lathe([(1.40, .93), (1.50, .90), (1.56, .82), (1.57, 0)], 'alum', 24, 'y', angle=40)]
def capm(hw, hd):      # slider cap: ridge in the middle (y = 2), ribbed flanks
    z = [(-1, 0), (-1, .75), (-.93, .95), (-.80, .98), (-.76, 1.22), (-.62, 1.25), (-.58, 1.48), (-.44, 1.51), (-.40, 1.74), (-.26, 1.77), (-.20, 2.0)]; P = [(a * hd, b) for a, b in z] + [(-a * hd, b) for a, b in z[::-1]]; return [loft([[(x * hw, y * ky, q) for q, y in P] for x, ky in ((-.96, .97), (-.88, 1), (.88, 1), (.96, .97))], 'plas', 20)]
def fadcap(): return capm(1.45, .8)
def xfcap(): return [p.moved(rot('y', PI / 2)) for p in capm(1.8, .8)]
def gooselamp():      # clamp at the origin, neck over to the lamp head at (-18, 18.6, 18)
    out = [rbox((0, 1.2, 0), (5, 2.4, 4), .45, 'plas', 3), lathe([(2.3, 1.1), (2.6, 1.15), (3.1, .8), (3.2, .5)], 'gun', 18, 'y', (0, 0, 0), 40)] + [lit(fluted([(0, .75, 0), (.1, .85, .05), (1.1, .85, .05), (1.2, .7, 0), (1.21, 0, 0)], 'gun', 40, 10, 'z', (0, 1.2, 2.0), 40), .95)]
    P = np.array([(0, 2.8, 0), (-.2, 8, .2), (-1, 14, 1), (-3, 19, 3), (-6, 22, 6), (-9.6, 23, 9.6), (-13, 22.4, 13), (-16, 20.8, 16), (-17.1, 19.9, 17.1)], float); t = np.linspace(0, 1, 60); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; s /= s[-1]; Q = np.stack([np.interp(t, s, P[:, i]) for i in range(3)], 1)
    for _ in range(3): Q[1:-1] = (Q[:-2] + 2 * Q[1:-1] + Q[2:]) / 4
    out.append(tube([tuple(q) for q in Q], [.46 if i % 2 else .37 for i in range(60)], 'gun', 8)); M = rot('y', -PI / 4 + PI / 2 * 0) @ rot('x', PI / 2 * .62 + PI / 2 * 0)
    h = [lathe([(-2.6, 0), (-2.5, .55), (-1.9, .8), (-1.4, 1.0), (1.2, 1.75), (1.4, 1.78), (1.42, 1.62), (-.9, .9)], 'plas', 26, 'z', angle=40)] + [lit(lathe([(-1.7 + .35 * i, .95 + .10 * i), (-1.65 + .35 * i, 1.02 + .10 * i), (-1.5 + .35 * i, 1.04 + .10 * i), (-1.45 + .35 * i, .97 + .10 * i)], 'gun', 24, 'z', angle=30), .95) for i in range(4)]
    d = np.array((-.6, -1.0, .8)); d /= np.linalg.norm(d); u = np.cross((0, 1, 0), d); u /= np.linalg.norm(u); M = np.stack([u, np.cross(d, u), d], 1); return out + [p.moved(M, (-18.0, 18.8, 18.0)) for p in h]


# ------------------------------------------------------------------ loudspeaker, front plane at z = 0 (x = middle, y from the booth)
def spkfront():
    out = [lathe([(.1, 15.6), (.5, 15.55), (.95, 15.0), (1.0, 14.6), (.75, 14.3), (.2, 14.25)], 'gun', 64, 'z', (0, 17, 0), 40)]
    for i in range(8): a = i * PI / 4 + PI / 8; x, y = 15.0 * cos(a) * .995, 17 + 15.0 * sin(a) * .995; out += [lit(p.moved(rot('x', PI / 2), (x, y, .85)), 1) for p in [lathe([(0, .52), (.35, .52), (.45, .42), (.46, 0)], 'chrome', 6, 'y', angle=20), lathe([(.455, .22), (.46, 0)], 'plas', 6, 'y')]]
    # horn: rounded mouth, sides curving in to the throat
    rr = lambda w, h, z: [(np.sign(cos(a)) * abs(cos(a)) ** .42 * w, 40 + np.sign(sin(a)) * abs(sin(a)) ** .42 * h, z) for a in np.linspace(0, TAU, 41)]; H = [rr(9.4, 4.4, .1), rr(9.4, 4.4, 1.0), rr(9.1, 4.1, 1.3), rr(8.2, 3.4, 1.25), rr(6.6, 2.5, .95), rr(4.4, 1.7, .6), rr(2.2, 1.2, .35), rr(1.2, 1.0, .22)]; p = grid_part(H, 'plas', 50); t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); p = p if nn[:, 2].sum() > 0 else grid_part(H, 'plas', 50, True); out += [lit(p, .9), lit(col(disc(1.25, .24, 'any', 20, 'z', (0, 40, 0)), (.02, .02, .025)), 1), lit(ball((0, 40, .3), .55, 'chrome', 12, 6, (1, 1, .6)), 1)]
    for x in (-8.3, 8.3):
        for y in (36.7, 43.3): out += [lit(p.moved(rot('x', PI / 2), (x, y, 1.12)), 1) for p in screwhead(0, 0, 0, .34, 'chrome')]
    for x in (-11, 11):      # bass ports with a rounded lip
        ov = lambda w, h, z: [(x + np.sign(cos(a)) * abs(cos(a)) ** .5 * w, 3.4 + np.sign(sin(a)) * abs(sin(a)) ** .5 * h, z) for a in np.linspace(0, TAU, 25)]; Q = [ov(3.9, 1.6, .1), ov(3.8, 1.5, .7), ov(3.5, 1.25, .85), ov(3.2, 1.0, .6), ov(3.05, .9, .3)]; p = grid_part(Q, 'plas', 50); t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); p = p if nn[:, 2].sum() > 0 else grid_part(Q, 'plas', 50, True); out += [lit(p, .95), lit(col(_bx((x, 3.4, .3), (6.0, 1.75, .02), 'any', skip=('-z', '-x', '+x', '-y', '+y')), (.012, .012, .015)), 1)]
    for x in (-15.6, 15.6):      # steel corners
        for y in (2.0, 50.9): s, u = np.sign(x), (1 if y > 20 else -1); out.append(rbox((x, y, -.4), (3.4, 3.4, 2.6), .7, 'gun', 2)); out += [lit(p.moved(rot('x', PI / 2), (x, y, .88)), 1) for p in screwhead(0, 0, 0, .30, 'chrome')]
    return out + [lathe([(0, 2.0), (.15, 2.1), (.6, 1.9)], 'rubb', 16, 'y', (x, 0, z), 40) for x in (-13, 13) for z in (-5, -30)]
def cone():      # the pumping cone: paper with ribs, half-roll edge and dust cap; axis Z through the origin
    r = [(0.35, 14.1), (.75, 13.7), (.8, 13.2), (.35, 12.8), (0, 12.65), (-.25, 11.6), (-.18, 11.45), (-.55, 10.2), (-.48, 10.05), (-.95, 8.6), (-.88, 8.45), (-1.5, 6.6), (-1.9, 5.0)]; q = [grid_part([[(R * cos(a), R * sin(a), z) for a in np.linspace(0, TAU, 57)] for z, R in r[i:j]], m, 60, f) for i, j, m, f in ((0, 5, 'rubb', False), (4, 13, 'cone_', False))]
    out = []
    for p, (i, j, m) in zip(q, ((0, 5, 'rubb'), (4, 13, 'cone_'))): t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); out.append(lit(p if nn[:, 2].sum() > 0 else grid_part([[(R * cos(a), R * sin(a), z) for a in np.linspace(0, TAU, 57)] for z, R in r[i:j]], m, 60, True), .9))
    return out + [lit(lathe([(-1.95, 5.1), (-1.7, 5.0), (-1.0, 4.2), (-.45, 2.8), (-.2, 1.3), (-.15, 0)], 'plas', 36, 'z', angle=60), .95)]


# ------------------------------------------------------------------ laptop (behind the mixer): middle of the stand at the origin
def lapstand():
    out = []
    for s in (-1, 1): x = s * 11; out += [tube([(x, .5, 9.5), (x, .5, -8.5), (x, 1.2, -9.7), (x, 13.4, -9.4), (x, 14.0, -8.8), (x, 9.7, 11.2), (x, 9.9, 12.7), (x, 11.4, 13.0)], .55, 'alum', 10), lathe([(-1.0, 0), (-1.0, .75), (1.0, .75), (1.0, 0)], 'rubb', 12, 'z', (x, .72, 8.4), 40), lathe([(-1.0, 0), (-1.0, .75), (1.0, .75), (1.0, 0)], 'rubb', 12, 'z', (x, .72, -7.4), 40)]
    return out + [lit(tube([(-11, y, z), (11, y, z)], .5, 'alum', 10), .95) for y, z in ((.5, -8.5), (7.5, -9.55), (12.2, -1.5))]
def lapbase():      # lower half 32 x 22, centre at the origin, keyboard on top (y = .6)
    AL, K_ = np.array((.60, .62, .66)), (.055, .055, .065); f = [rbox((0, 0, 0), (32, 1.1, 22), .4, 'alum', 2), lit(col(_bx((0, .56, -2.6), (26.4, .03, 11.2), 'any', skip=('-y',)), (.13, .13, .15)), 1)]
    for r in range(5):
        x = -13.0; ws = [[1.55] * 15, [2.4] + [1.7] * 13, [2.9] + [1.7] * 11 + [2.9], [3.6] + [1.7] * 10 + [3.9], [2, 1.7, 1.7, 2.2, 9.2, 2.2, 1.7, 1.7, 2.2]][r]; k = 25.9 / sum(ws)
        for w in ws: w = w * k; f.append(lit(col(_bx((x + w / 2, .66, -7.2 + r * 2.25), (w - .24, .2, 1.98), 'plas', skip=('-y', '-z')), K_), 1)); x += w
    return f + [lit(col(rbox((0, .555, 6.9), (10.5, .04, 6.2), .015, 'alum'), AL * .92), 1)]
def laplid():      # lid 32 x 21 in the X-Y plane, foot at y = 0, front towards +Z (the picture stands at z = .37)
    return [rbox((0, 10.5, -.05), (32, 21, .66), .3, 'alum', 2), lit(col(_bx((0, 10.55, .30), (31.0, 20.0, .06), 'gloss', skip=('-z',)), (.02, .02, .025)), 1), lit(col(ball((0, 20.3, .33), .13, 'gloss', 6, 4), (.15, .2, .35)), 1), lathe([(-12, 0), (-12, .45), (12, .45), (12, 0)], 'plas', 12, 'x', (0, -.05, .1), 40)]


# ------------------------------------------------------------------ crates, bag, headphones
def crate():      # stacking crate 33 x 33, 28 high, in the instance's colour: rims, corner posts, a grid with a hand hole
    H, S = 28, 16.5; out = [rbox((0, y, s * S), (34, h, 1.3), .3, 'plasc', 1) for y, h in ((.9, 1.8), (27.0, 2.0)) for s in (-1, 1)] + [rbox((s * S, y, 0), (1.3, h, 34), .3, 'plasc', 1) for y, h in ((.9, 1.8), (27.0, 2.0)) for s in (-1, 1)] + [lit(rbox((a * 16.2, 14, b * 16.2), (2.4, 25, 2.4), .5, 'plasc', 1), .95) for a in (-1, 1) for b in (-1, 1)]
    for k in range(4):
        q = [lit(_bx((-15 + i * 5, 9.8, S), (.9, 17.4, .8), 'plasc'), .95) for i in range(1, 6)] + [lit(_bx((0, y, S + .02), (31, .9, .9), 'plasc', skip=()), .95) for y in (6.2, 10.6, 15.0, 19.0)] + [lit(_bx((s * 5.6, 22.6, S), (.9, 7.0, .8), 'plasc'), .95) for s in (-1, 1)] + [lit(_bx((s * 10.8, 22.6, S), (.9, 7.0, .8), 'plasc'), .95) for s in (-1, 1)]
        out += [p.moved(rot('y', k * PI / 2)) if False else lit(p.moved(rot('y', k * PI / 2)), .95) for p in q]
    return out + [lit(_bx((0, .9, 0), (32, .7, 32), 'plasc', skip=()), .7)]
def recbag():      # record bag 20 x 18 x 36 about its foot, open at the top, flap hanging over towards -X
    f = Field((-11.5, 11.5), (-.3, 19.6), (-19.6, 19.6), .42); X, Y, Z = f.X, f.Y, f.Z; bul = .5 * np.sin(np.clip(Y / 18, 0, 1) * PI); d = f.box((0, 8.6, 0), (9.6, 8.6, 17.6), 2.0) - bul + .22 * wob(X, Y, Z, .45) + .10 * wob(X, Y, Z, 1.3); d = smax(d, -f.box((0, 14.5, 0), (8.2, 8.5, 16.2), 1.0), .5); d = np.maximum(d, -Y); C = MAT['canvas_'][0]; out = [solid(f, d, 'canvas_', 2300, sym=False, longest=6.5)]
    fl = [(-8.6, 17.2), (-9.8, 17.9), (-11.4, 16.6), (-12.4, 13), (-13.0, 8), (-14.2, 3.2), (-16.5, 1.0), (-20.5, .75), (-22.4, .75)]; rows = [[(x + .25 * sin(z * .5 + i), y + (.18 * sin(z * .7 + i * 1.3) if i > 5 else 0), z) for z in np.linspace(-17.8, 17.8, 13)] for i, (x, y) in enumerate(fl)]; out += two(rows, 'canvas_', C, (-.22, .22, 0), 60)
    out += [lit(col(tube([(x, y + .15, s * 17.9) for x, y in fl[1:]], .3, 'any', 6), PINK), .95) for s in (-1, 1)] + [lit(col(tube([(-22.4, .85, z) for z in (-17.8, 0, 17.8)], .3, 'any', 6), PINK), .95)]
    for z in (-9, 9):      # webbing with buckles
        out.append(lit(col(tube([(10.35, .6, z), (10.75, 9, z), (10.25, 17, z)], .5, 'any', 6).moved(np.diag([1., 1, 1])), (.07, .07, .08)), .95)); out.append(lit(rbox((11.1, 9.5, z), (.7, 2.4, 2.6), .25, 'plas', 2), 1))
    return out + [lit(col(tube([(9.9, y, z) if False else (8 * cos(a), 9.2 + 0 * y, s * 18.35) for a, y, z in ((PI, 0, 0), (PI / 2, 0, 0), (0, 0, 0))], .62, 'any', 6), PINK), .95) for s in (-1, 1)] + [lit(tube([(-4, 13.5, s * 18.1), (-3.4, 14.8, s * 18.9), (0, 15.2, s * 19.2), (3.4, 14.8, s * 18.9), (4, 13.5, s * 18.1)], .5, 'leath', 8), .95) for s in (-1, 1)]
def headphones():      # cups flat on their pads at x = +-6.8, band standing over them; ring light at y = 5.38 from the game
    out = []
    for s in (-1, 1):
        x = s * 6.8; out += [col(p, p.C if False else c) if c else p for p, c in ((lathe([(1.5, 3.6), (1.35, 4.3), (1.6, 4.75), (2.0, 4.85), (3.3, 4.75), (4.4, 4.2), (5.0, 3.4), (5.15, 2.95), (5.3, 2.9)], 'plas', 40, 'y', (x, 0, 0), 40), None), (lathe([(5.28, 2.92), (5.34, 2.6), (5.30, 2.5), (5.24, 1.6), (5.36, 1.5), (5.37, 0)], 'alum', 36, 'y', (x, 0, 0), 40), None))]
        n = 37; t = np.linspace(0, TAU, n); rows = [[((R + .07 * sin(18 * a)) * cos(a) + x, y + .05 * sin(9 * a + 1), (R + .07 * sin(18 * a)) * sin(a)) for a in t] for y, R in ((1.5, 4.0), (1.3, 4.65), (.7, 4.85), (.12, 4.4), (.05, 3.8), (.3, 3.0), (1.2, 2.7))]; p = grid_part(rows, 'leath', 60); q = p.V[p.F]; nn = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); m = q.mean(1); k = np.abs(m[:, 1] - .7) < .3; out.append(p if (nn[k][:, 0] * (m[k][:, 0] - x) + nn[k][:, 2] * m[k][:, 2]).sum() > 0 else grid_part(rows, 'leath', 60, True))
        out += [tube([(x, 4.6, -3.7), (x + s * .4, 5.6, -3.9), (x + s * .45, 6.3, -2.4), (x + s * .3, 6.7, 0), (x + s * .45, 6.3, 2.4), (x + s * .4, 5.6, 3.9), (x, 4.6, 3.7)], .42, 'gun', 9), lathe([(-.1, .75), (0, .85), (1.6, .8), (1.8, .65)], 'gun', 14, 'y', (x + s * .3, 6.6, 0), 40)] + [lit(ball((x, 4.6, z), .62, 'chrome', 10, 7), 1) for z in (-3.7, 3.7)]
    a = np.linspace(-.12, PI + .12, 25); C = lambda R, w, y0=7.9: [(R * cos(t), y0 + R * .86 * sin(t), w) for t in a]; band = lambda R0, R1, hw, m, a0=0, a1=25, ang=40: grid_part([[(R * cos(t), 7.9 + R * .86 * sin(t), z) for R, z in ((R0, -hw), (R1, -hw * .92), (R1 + .12, 0), (R1, hw * .92), (R0, hw), (R0 - .1, 0), (R0, -hw))] for t in a[a0:a1]], m, ang)
    def flip(f): p = f(False); t = p.V[p.F]; v = np.einsum('ij,ij->i', t[:, 0] - (0, 7, 0), np.cross(t[:, 1] - (0, 7, 0), t[:, 2] - (0, 7, 0))).sum(); return p if v > 0 else f(True)
    mk = lambda R0, R1, hw, m, i, j: flip(lambda fl: grid_part([[(R * cos(t), 7.9 + R * .86 * sin(t), z) for R, z in ((R0, -hw), (R1, -hw * .92), (R1 + .12, 0), (R1, hw * .92), (R0, hw), (R0 - .1, 0), (R0, -hw))] for t in a[i:j]], m, 40, fl)); return out + [lit(mk(7.0, 7.35, 1.15, 'alum', 0, 25), .95), lit(mk(6.3, 7.75, 1.55, 'leath', 5, 20), .95)] + [lit(ball((7.55 * cos(t), 7.9 + 7.55 * .86 * sin(t), 0), .5, 'chrome', 9, 5, (.5, .5, 1)), 1) for t in (.18, PI - .18)]


# ------------------------------------------------------------------ small things on the booth
def canends():      # base and neck of the drinks can; its printed wall (3.3 radius, .7 to 12.3) comes from the game
    out = [lathe([(.55, 1.4), (.25, 2.2), (.02, 2.6), (.12, 2.8), (.72, 3.3)], 'alum', 36, 'y', angle=45), lathe([(12.28, 3.3), (12.7, 3.12), (12.95, 2.75), (13.15, 2.72), (13.22, 2.62), (13.1, 2.52), (12.85, 2.45), (12.78, 2.3), (12.85, 2.2), (12.85, 0)], 'alum', 36, 'y', angle=45)]; t = [(.62 * cos(a) + .1, 1.0 * sin(a)) for a in np.linspace(0, TAU, 17)[:-1]]
    return out + [lit(slab(t, 12.9, 13.02, 'chrome', .05, 40).moved(rot('y', .5), (.4, 0, -.2)), 1), lit(col(slab([(.30 * cos(a), .36 * sin(a)) for a in np.linspace(0, TAU, 13)[:-1]], 13.0, 13.04, 'any', .01).moved(rot('y', .5), (.62, 0, .38)), (.08, .08, .1)), 1), lit(col(slab([(.7 * cos(a), .95 * sin(a)) for a in np.linspace(0, TAU, 17)[:-1]], 12.855, 12.875, 'any', .01).moved(rot('y', .5), (-.2, 0, -1.25)), (.03, .03, .035)), 1)]
def usbtin():      # little round tin with memory sticks in it, 2.6 radius
    out = [lathe([(0, 2.5), (.1, 2.6), (1.7, 2.6), (1.85, 2.5), (1.75, 2.38), (.4, 2.36), (.35, 0)], 'alum', 32, 'y', angle=40), lit(lathe([(.5, 2.61), (.55, 2.66), (.95, 2.66), (1.0, 2.61)], 'any', 32, 'y', angle=40), 1)]; out[1] = col(out[1], PINK)
    for i, (x, z, a, t, c) in enumerate(((-.9, -.6, .3, .10, PINK), (.7, -.9, -.4, -.14, CY), (.1, .5, 1.3, .16, (1, .75, .15)), (1.2, .7, .9, -.12, W), (-1.1, 1.0, -.8, .12, (.19, .88, .56)))): M = rot('y', a) @ rot('z', t); out += [lit(p.moved(M, (x, 0, z)), .95) for p in (col(rbox((0, 1.7, 0), (1.05, 2.5, .5), .14, 'gloss', 2), c), rbox((0, 3.4, 0), (.75, 1.0, .28), .05, 'chrome'))]
    return out
def plugcase():      # aluminium capsule for earplugs along X, 1.5 radius, centre 1.5 high, with a key ring
    O = (1., .62, .13); return [col(lathe([(-3.2, 0), (-3.15, .7), (-2.8, 1.25), (-2.3, 1.48), (.3, 1.5)], 'gloss', 24, 'x', (0, 1.5, 0), 45), O), fluted([(.3, 1.4, 0), (.4, 1.5, .02), (1.0, 1.5, .02), (1.1, 1.4, 0)], 'alum', 60, 20, 'x', (0, 1.5, 0), 40), col(lathe([(1.1, 1.5), (2.3, 1.48), (2.8, 1.25), (3.15, .7), (3.2, 0)], 'gloss', 24, 'x', (0, 1.5, 0), 45), O), lit(lathe([(3.1, .35), (3.2, .4), (3.6, .35), (3.65, 0)], 'chrome', 10, 'x', (0, 1.5, 0), 40), 1), tube([(4.5 + 1.1 * cos(a), .75 + .62 * cos(a + PI) , 1.1 * sin(a)) for a in np.linspace(0, TAU, 21)[:-1]], .13, 'chrome', 6, closed=True)]
def straw():      # bent drinking straw lying along X, 17 long, .32 radius, centre line at y = .34
    out = []; n = 34; L = np.linspace(-8.5, 5.0, n + 1)
    for k, c in ((0, PINK), (1, W)): out += [lit(col(lathe([(a, .32), (b, .32)], 'gloss', 10, 'x', (0, .34, 0)), c), 1) for i, (a, b) in enumerate(zip(L[:-1:2], L[2::2])) if i % 2 == k]
    P = [(5.0 + .22 * i * cos(.045 * i), .34, .22 * i * sin(.045 * i)) for i in range(9)]; out.append(lit(col(tube(P, [.34 if i % 2 else .42 for i in range(9)], 'gloss', 9), W), 1)); e = np.array(P[-1]); d = np.array((cos(.4), 0, sin(.4))); return out + [lit(col(tube([tuple(e), tuple(e + d * 2.6)], .32, 'gloss', 10), PINK), 1), lit(col(ball((-8.5, .34, 0), .26, 'any', 8, 4, (.1, 1, 1)), (.25, .03, .12)), 1)]
def limewheel():      # slice of lime, 2.4 radius, .55 thick
    out = [col(lathe([(.02, 2.25), (.10, 2.4), (.45, 2.4), (.53, 2.25)], 'fruit', 30, 'y', angle=40), (.25, .60, .14)), lit(col(lathe([(.52, 2.26), (.545, 2.1), (.545, 0)], 'fruit', 30, 'y', angle=40), (.90, .96, .74)), .95)]
    for i in range(9): a0, a1 = i / 9 * TAU + .07, (i + 1) / 9 * TAU - .07; am = (a0 + a1) / 2; out.append(lit(col(slab([(.30 * cos(am), .30 * sin(am))] + [(1.98 * cos(t), 1.98 * sin(t)) for t in np.linspace(a0, a1, 6)], .54, .62, 'fruit', .07, 30), np.array((.66, .84, .30)) * (1 + .06 * sin(i * 2.6))), 1))
    return out
def jack(): return [lathe([(-.3, 0), (-.3, .8), (.1, .85), (.2, .62), (.6, .62), (.7, .72), (1.8, .66), (2.3, .5), (3.3, .34)], 'gun', 16, 'z', (0, .75, 0), 40)] + [lit(lathe([(.9 + i * .3, .71), (.95 + i * .3, .74), (1.05 + i * .3, .74), (1.1 + i * .3, .70)], 'plas', 16, 'z', (0, .75, 0), 30), 1) for i in range(3)]
def taperoll():      # roll of cloth tape, 5.8 radius, 5 high, with its loose end
    a = np.linspace(0, TAU, 57); wv = lambda R, y, k: [((R + k * .05 * sin(3 * t + 1)) * cos(t), y, (R + k * .05 * sin(3 * t + 1)) * sin(t)) for t in a]
    rows = [wv(5.6, .05, 1), wv(5.8, .15, 1), wv(5.8, 4.9, 1), wv(5.68, 5.0, 1)] + [wv(R, 5.0 + (.05 if i % 2 else -.03), 1) for i, R in enumerate(np.linspace(5.5, 3.45, 9))]; p = grid_part(rows, 'tapem', 25); t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); p = p if nn[:, 1].sum() > 0 else grid_part(rows, 'tapem', 25, True); p.tint(lambda x, y, z: np.where((y > 4.96)[:, None], np.array((.15, .15, .165)), np.array(MAT['tapem'][0])))
    E = [(5.80, 0), (5.95, 1.2), (6.5, 2.5), (7.3, 3.6)]; end = two([[(x, y, z) for x, z in E] for y in (.15, 2.5, 4.9)], 'tapem', (.11, .11, .125), (.05, 0, -.03)); return [p, lathe([(5.06, 3.45), (5.1, 3.35), (5.05, 2.95), (4.9, 2.9), (.1, 2.9), (0, 3.0)][:4], 'card', 36, 'y', angle=40), lit(lathe([(5.0, 2.92), (0.0, 2.92)], 'card', 36, 'y'), .8)] + end
def adapter():      # adapter for 45s: round disc with three arms, 1.9 radius
    Y = (1., .75, .12); out = [col(lathe([(0, 1.7), (.08, 1.9), (.38, 1.9), (.46, 1.7), (.40, 1.45)], 'gloss', 32, 'y', angle=40), Y), col(lathe([(0, .34), (.02, .75), (.55, .75), (.62, .6), (.55, .36), (.1, .34)], 'gloss', 20, 'y', angle=40), Y), lit(col(lathe([(.10, 1.6), (.10, 0)], 'any', 24, 'y'), (.06, .06, .07)), 1)]; return out + [lit(col(tube([(.7 * cos(a), .26, .7 * sin(a)), (1.1 * cos(a + .5), .28, 1.1 * sin(a + .5)), (1.62 * cos(a + .45), .26, 1.62 * sin(a + .45))], .20, 'gloss', 7), Y), 1) for a in (0, TAU / 3, TAU * 2 / 3)]
def recbrush():      # record brush: walnut back 11 x 3.2 with a velvet pad
    P = [(-1.6, .75), (-1.6, 1.25), (-1.15, 1.75), (-.55, 1.95), (.55, 1.95), (1.15, 1.75), (1.6, 1.25), (1.6, .75)]; return [loft([[(x, y * ky if y > 1 else y, z * kz) for z, y in P] for x, kz, ky in ((-5.5, .86, .9), (-5.2, .97, .98), (-1.6, 1, 1), (0, .86, 1), (1.6, 1, 1), (5.2, .97, .98), (5.5, .86, .9))], 'walnut', 40), rbox((0, .42, 0), (10.6, .8, 2.9), .3, 'velvet', 2), lit(col(rbox((0, 1.955, 0), (3.2, .05, .8), .02, 'gold'), MAT['gold'][0]), 1)]
def marker():      # white paint marker, 14.6 long along X, tip at +X, .62 radius
    return [lathe([(-7.3, 0), (-7.3, .45), (-7.15, .58), (3.4, .58), (3.45, .5)], 'gloss', 14, 'x', (0, .62, 0), 40).tint(lambda x, y, z: np.tile((.06, .06, .07), (len(x), 1))), lit(col(lathe([(-5.2, .585), (-5.15, .60), (.6, .60), (.65, .585)], 'gloss', 14, 'x', (0, .62, 0), 40), W), 1), col(lathe([(3.4, .56), (3.5, .64), (6.9, .58), (7.2, .45), (7.3, 0)], 'gloss', 14, 'x', (0, .62, 0), 40), W), lit(col(rbox((5.0, 1.28, 0), (3.0, .16, .34), .06, 'gloss'), W), 1)]
def earplug(): return [lathe([(-.75, 0), (-.72, .38), (-.6, .46), (.1, .40), (.5, .30), (.75, .12), (.78, 0)], 'foam', 10, 'x', (0, .46, 0), 50)]


PROPS = dict(armbase=armbase, arm0=lambda: arm((.86, .13, .17)), arm1=lambda: arm((.10, .66, .90)), armrest=armrest, deckbits=deckbits, mixknob=mixknob, fadcap=fadcap, xfcap=xfcap, gooselamp=gooselamp, spkfront=spkfront, cone=cone, lapstand=lapstand, lapbase=lapbase, laplid=laplid, crate=crate, recbag=recbag, headphones=headphones,
             canends=canends, usbtin=usbtin, plugcase=plugcase, straw=straw, limewheel=limewheel, jack=jack, taperoll=taperoll, adapter=adapter, recbrush=recbrush, marker=marker, earplug=earplug)
