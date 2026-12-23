"""Robo Rumble: tin-toy robots, tower blocks, rocket, saucer, monorail and the workbench round the mat. Foot at y = 0 unless noted; robots look along +X unless noted."""
from vh_lib import *
from garden import area, mix, lay, step, wob, sheet, join, paint
from gingerbread import col, facet, bx as _bx
from toybox import cap, chain, extr, top
from fouer import lit
from watchmaker import loft, slab, at
from watertable import two, cyl
from stage import face
from dino import M_, ell, h3
from castle import cb, ring_
cos, sin = math.cos, math.sin
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .85) if sorted(size)[1] > 2.4 else p
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing)
MAT.update(any=((1, 1, 1), .6, 0, .1, 0), tin=((1, 1, 1), .30, .25, .5, 0), tind=((1, 1, 1), .30, .25, .5, 1), stl=((.62, .66, .74), .30, .55, .1, 0), dstl=((.24, .27, .34), .42, .4, .1, 0), chrome=((.82, .86, .92), .16, .7, .2, 0), blk=((.07, .075, .09), .4, 0, .4, 0), rub=((.10, .10, .11), .8, 0, 0, 0), glow=((1, .86, .5), .42, 0, 0, 20), wall=((1, 1, 1), .5, .15, .2, 1), glas=((.36, .72, .85), .06, 0, 1, 0), dyem=((1, 1, 1), .30, .7, .1, 1), brass=((.86, .66, .28), .28, .7, .1, 0), cer=((.91, .93, .96), .18, 0, .8, 0), cof=((.16, .085, .045), .1, 0, 1, 0), gripd=((1, 1, 1), .35, 0, .4, 1))
G0 = np.eye(3); RED, BLUE, YEL, SIL, DRK, WHT = h3(0xd8423a), h3(0x4f8fd0), h3(0xffd23a), h3(0xc8d0dc), h3(0x3a4050), np.array((.93, .95, .98)); CY, MG, WARM = h3(0x25e6ff), h3(0xff3fb4), h3(0xffe89a); RG = np.random.default_rng(3000)
def rb(c, size, r, mat='tin', cl=None, seg=2, M=G0): p = rbox(c, size, r, mat, seg, M) if M is not G0 else rbox(c, size, r, mat, seg); return p if cl is None else col(p, cl)
def riv(P, r=.09, c=SIL, ax='x'): return [lit(col(ball(p, r, 'tin', 5, 3, {'x': (.5, 1, 1), 'y': (1, .5, 1), 'z': (1, 1, .5)}[ax]), c), 1) for p in P]
def glo(c, size, cl, M=G0): return lit(col(bx(c, size, 'glow', M), cl), 1)
def turned(P, mat='tin', c=None, n=16, axis='y', at_=(0, 0, 0), ang=35): p = lit(lathe(P, mat, n, axis, at_, ang), .8); return p if c is None else col(p, c)
def spring(a, b, R, r, turns, mat='chrome', n=None):      # coiled arm between two points
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); d /= L; u = np.cross(d, (0, 0, 1.) if abs(d[2]) < .9 else (1., 0, 0)); u /= np.linalg.norm(u); v = np.cross(d, u); m = n or int(turns * 8) + 1; return lit(tube([tuple(a + d * L * t + R * (u * cos(TAU * turns * t) + v * sin(TAU * turns * t))) for t in np.linspace(0, 1, m)], r, mat, 4), .95)
def corr(a, b, R, k, mat='tin', c=SIL, n=9):      # corrugated tube, k ribs
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); q = lathe([(L * (i + e) / k, R * f) for i in range(k) for e, f in ((.05, .84), (.35, 1.), (.65, 1.), (.95, .84))], mat, n, 'y', angle=40); d = (b - a) / L; y = np.array((0, 1., 0)); v = np.cross(y, d); s = np.linalg.norm(v); w = d @ y
    K = np.array(((0, -v[2], v[1]), (v[2], 0, -v[0]), (-v[1], v[0], 0))); M = np.eye(3) + K + K @ K * ((1 - w) / s ** 2 if s > 1e-6 else 0); return lit(col(q.moved(M if w > -.999 else np.diag((1., -1., -1.)), tuple(a)), c), .85)
def key(x, y, z, s=1., M=G0):      # wind-up key, stem along -X
    out = [turned([(-1.2, .16), (0, .16)], 'brass', None, 8, 'x')] + [lit(tube([(-1.25 - .0 + 0 * a, .62 * q + .52 * sin(a) * q * 0 + .50 * cos(a), .50 * sin(a)) for a in np.arange(12) / 12 * TAU], .13, 'brass', 5, closed=True), 1) for q in (1, -1)]; return [lit(p.moved(M * s, (x, y, z)), p.lit) for p in out]
def dial(x, y, z, r, c, ax='x', k=.3): M = G0 if ax == 'x' else rot('y', -PI / 2); return [lit(p.moved(M, (x, y, z)), 1) for p in [col(lathe([(-.05, r * 1.18), (.08, r * 1.18), (.10, r), (.05, r * .96)], 'chrome', 14, 'x', angle=40), SIL), col(disc(r, .06, 'any', 14, 'x', (.02, 0, 0)), c), col(bx((.08, r * .32, 0), (.03, r * .75, .07), 'any', rot('x', k)), RED)]]


# ------------------------------------------------------------------ robots
def guard():      # 15.5 high, looks along +X; its arm turns on the pedestal at (3.4, 0); the eyes come from the game at (1.85, 11.9, +-.9)
    out = [rb((0, 6.9, 0), (4.7, 6.2, 4.4), .45, 'tin', RED, 2), rb((0, 11.7, 0), (3.5, 3.0, 3.5), .5, 'tin', SIL, 2), rb((0, 9.98, 0), (3.2, .5, 3.0), .12, 'tin', DRK, 1), rb((0, 3.8, 0), (3.6, .7, 3.6), .2, 'tin', DRK, 1)]
    # face: eye sockets, grille mouth, ears, aerial
    for s in (-1, 1): out += [turned([(1.66, .85), (1.86, .85), (1.88, .70), (1.76, .62), (1.76, 0)], 'tin', DRK, 14, 'x', (0, 11.9, s * .9)), turned([(0, .75), (.2, .75), (.45, .5), (.9, .22), (.95, 0)], 'tin', RED, 12, 'z', (0, 0, 0)).moved(G0 if s > 0 else rot('y', PI), (0, 11.7, s * 1.72))]
    out += [lit(cb((1.78, 10.75, 0), (.14, .62, 2.0), 'blk', None, .05), .95)] + [lit(bx((1.88, 10.75, z), (.08, .56, .12), 'chrome'), 1) for z in np.linspace(-.8, .8, 6)] + [turned([(13.1, .55), (13.35, .5), (13.45, .2), (15.0, .10)], 'chrome', None, 10), lit(col(ball((0, 15.35, 0), .48, 'glow', 10, 7), YEL), 1), lit(ring_((0, 14.2, 0), .55, .07, 'chrome', 12, 4), 1), lit(ring_((0, 14.7, 0), .38, .06, 'chrome', 10, 4), 1)]
    # chest: hazard panel with dials and buttons, rivets round the edges
    out += [lit(cb((2.38, 7.4, 0), (.14, 3.4, 3.4), 'tin', YEL, .05), .95), lit(cb((2.45, 7.4, 0), (.10, 3.0, 3.0), 'tin', DRK, .04), .95)] + dial(2.52, 8.15, -.75, .5, WHT, 'x', .6) + dial(2.52, 8.15, .75, .5, WHT, 'x', -.5) + [lit(col(ball((2.54, 6.95, z), .24, 'glow', 8, 5, (.5, 1, 1)), c), 1) for z, c in ((-1.0, h3(0xff3030)), (-.33, YEL), (.33, h3(0x30ff80)), (1.0, CY))]
    out += [lit(bx((2.52, 6.3, z), (.06, .30, .3), 'tin', rot('x', .5)), 1) for z in np.linspace(-1.2, 1.2, 5)]; out[-5:] = [col(p, YEL) for p in out[-5:]]
    out += riv([(2.34, y, z) for y in (4.3, 5.2, 9.5) for z in (-1.9, -.65, .65, 1.9)]) + riv([(x, y, s * 2.2) for s in (-1, 1) for x in (-1.9, 1.9) for y in (4.4, 6, 9.4)], ax='z')
    # shoulders, folded spare arms, legs, boots
    for s in (-1, 1):
        out += [turned([(0, 1.05), (.3, 1.15), (.9, 1.0), (1.2, .5), (1.25, 0)], 'tin', YEL, 14, 'z').moved(G0 if s > 0 else rot('y', PI), (0, 8.5, s * 2.1)), corr((0, 8.4, s * 2.95), (.35, 5.6, s * 3.35), .62, 5), lit(ball((.4, 5.4, s * 3.4), .75, 'dstl', 10, 7), .8)] + [lit(cb((1.0, 4.6, s * 3.4 + q * .42), (1.3, .5, .3), 'tin', RED, .08, rot('z', -.6)), .9) for q in (-1, 1)]
        out += [corr((0, 1.1, s * 1.15), (0, 3.6, s * 1.15), .92, 4), rb((.45, .62, s * 1.18), (3.1, 1.24, 1.95), .35, 'tin', RED, 2), lit(cb((.45, .10, s * 1.18), (3.3, .22, 2.1), 'rub', None, .06), .8)]
    out += key(-2.4, 7.4, 0, 1.25)
    # turntable of the slamming arm
    return out + [turned([(0, 1.75), (.35, 1.75), (.5, 1.45), (.6, 1.15), (1.9, .95), (2.0, 0)], 'dstl', None, 16, 'y', (3.4, 0, 0)), turned([(.52, 1.5), (.7, 1.5)], 'tin', YEL, 16, 'y', (3.4, 0, 0))] + [lit(cb((3.4 + 1.42 * cos(a), .42, 1.42 * sin(a)), (.3, .3, .3), 'chrome', None, .06), 1) for a in np.arange(6) / 6 * TAU]
def guardarm():      # slamming arm along +X from its joint at the origin, 9 long, hammer head at x = 8
    out = [turned([(-1.25, 0), (-1.25, .9), (-1.0, 1.2), (1.0, 1.2), (1.25, .9), (1.25, 0)], 'tin', SIL, 18, 'y'), turned([(-1.36, 0), (-1.36, .45), (1.36, .45), (1.36, 0)], 'brass', None, 6, 'y', ang=20)]
    out += [lit(cb((3.2, 0, s * .52), (5.4, 1.15, .42), 'tin', RED, .10), .8) for s in (-1, 1)] + [lit(cb((3.2, s * .42, 0), (5.2, .28, .7), 'tin', RED * .8, .05), .7) for s in (-1, 1)] + [turned([(1.0, .30), (3.6, .30), (3.6, .18), (6.6, .18)], 'chrome', None, 10, 'x')]
    head = rb((8.0, 0, 0), (2.3, 2.6, 2.6), .4, 'tin', YEL, 2)
    for d in (-1.8, -.9, 0, .9, 1.8): head = area(head, [lambda x, y, z, d=d: .21 - (x - 8 + .6 * (y + z) - d), lambda x, y, z, d=d: .21 + (x - 8 + .6 * (y + z) - d)], (.08, .08, .09))
    out += riv([(x, y, s * .75) for s in (-1, 1) for x in (1.2, 3.2, 5.2) for y in (-.35, .35)], .10, SIL, 'z') + [head, rb((6.72, 0, 0), (.5, 1.7, 1.7), .12, 'dstl', None, 1), lit(cb((9.15, 0, 0), (.36, 2.2, 2.2), 'rub', None, .12), .8)]
    return out
def sbot():      # sleeping service robot, 2.2 long, 2 high
    out = [rb((0, .72, 0), (2.2, 1.05, 1.9), .3, 'tin', BLUE, 2), lit(col(ball((0, 1.2, 0), .88, 'tin', 14, 6, (1, .72, .95), 0, PI / 2), SIL), .9), lit(cb((.80, 1.38, 0), (.24, .20, 1.0), 'blk', None, .05), 1), glo((.93, 1.36, -.25), (.04, .05, .34), CY * .6), glo((.93, 1.36, .25), (.04, .05, .34), CY * .6), lit(col(tube([(-.45, 1.7, 0), (-.5, 2.15, 0)], .05, 'chrome', 5), SIL), 1), lit(col(ball((-.5, 2.2, 0), .12, 'tin', 6, 4), RED), 1)]
    return out + [turned([(-.2, .0), (-.2, .30), (-.12, .36), (.12, .36), (.2, .30), (.2, 0)], 'rub', None, 10, 'z', (x, .34, s * .95)) for x in (-.7, .7) for s in (-1, 1)] + [lit(cb((1.12, .75, 0), (.1, .35, 1.2), 'tin', YEL, .04), 1)]
def mini(k):      # small tin robot, about 6 high; body in the instance's colour. 0 box, 1 barrel, 2 dome on wheels
    out = []
    if k == 0:
        out += [rb((0, 2.7, 0), (2.0, 2.5, 2.3), .28, 'tind', None, 1), rb((0, 4.85, 0), (1.6, 1.45, 1.8), .28, 'tin', SIL, 1), lit(col(lathe([(3.95, .5), (4.15, .5)], 'dstl', 8, 'y'), DRK), .9), lit(cb((.82, 5.0, 0), (.10, .5, 1.3), 'blk', None, .04), 1)] + [lit(col(ball((.88, 5.0, s * .34), .19, 'glow', 7, 5, (.6, 1, 1)), YEL), 1) for s in (-1, 1)] + [lit(bx((.83, 4.5, 0), (.05, .12, .8), 'blk'), 1)]
        for s in (-1, 1): out += [corr((0, .5, s * .6), (0, 1.5, s * .6), .40, 2, n=7), rb((.18, .28, s * .62), (1.5, .55, .95), .16, 'tin', DRK, 1), corr((0, 3.6, s * 1.3), (.35, 2.1, s * 1.62), .30, 3, n=7), lit(col(tube([(.55, 1.95, s * 1.36), (.25, 1.65, s * 1.42), (.3, 1.6, s * 1.75), (.6, 1.85, s * 1.85)], .12, 'tin', 5), RED), 1)]
        out += [lit(cb((1.03, 2.85, 0), (.08, 1.2, 1.5), 'tin', SIL, .03), 1)] + [lit(col(ball((1.09, 3.1, z), .15, 'glow', 6, 4, (.5, 1, 1)), c), 1) for z, c in ((-.45, h3(0xff3030)), (0, YEL), (.45, h3(0x30ff80)))] + key(-1.0, 2.9, 0, .7)
    elif k == 1:
        out += [turned([(1.4, 0), (1.4, 1.0), (1.6, 1.18), (2.6, 1.32), (3.6, 1.18), (3.85, .9), (3.95, 0)], 'tind', None, 14), turned([(4.0, .55), (4.1, .85), (5.0, .85), (5.45, .62), (5.65, .25), (5.7, 0)], 'tin', SIL, 12)] + [turned([(y - .07, 1.24), (y - .05, 1.33), (y + .05, 1.33), (y + .07, 1.24)], 'chrome', None, 14) for y in (1.75, 3.4)] + [lit(col(ball((.78, 4.6, 0), .40, 'glow', 9, 6, (.6, 1, 1)), CY), 1), turned([(.55, .55), (.82, .55), (.84, .42)], 'tin', DRK, 12, 'x', (0, 4.6, 0))]
        for s in (-1, 1): out += [corr((0, .5, s * .55), (0, 1.5, s * .55), .34, 3, n=7), rb((.15, .25, s * .6), (1.4, .5, .85), .15, 'tin', DRK, 1), corr((0, 3.3, s * 1.2), (.9, 3.7, s * 1.75), .26, 4, n=7), lit(ball((1.05, 3.8, s * 1.8), .32, 'dstl', 7, 5), .95)]
        out += [lit(p, 1) for p in dial(1.3, 2.6, 0, .42, WHT)]
    else:
        out += [turned([(.7, 0), (.7, 1.3), (.9, 1.42), (2.6, 1.15), (3.0, .95), (3.1, .95)], 'tind', None, 14), lit(col(ball((0, 3.1, 0), .98, 'glas', 14, 6, (1, 1.05, 1), 0, PI / 2), (.48, .80, .90)), .95), turned([(3.0, 1.0), (3.05, 1.08), (3.2, 1.08), (3.25, .98)], 'chrome', None, 14)] + [lit(col(ball((.96, 3.35, s * .32), .17, 'glow', 6, 4), MG), 1) for s in (-1, 1)] + [turned([(-.25, 0), (-.25, .62), (-.15, .75), (.15, .75), (.25, .62), (.25, 0)], 'rub', None, 12, 'z', (x, .75, s * 1.25)) for x, s in ((-.75, -1), (-.75, 1), (.9, -.6), (.9, .6))]
        out += [lit(tube([(0, 4.1, 0), (.05, 5.0, 0)], .05, 'chrome', 4), 1), lit(col(ball((.05, 5.1, 0), .18, 'glow', 6, 4), h3(0xff3030)), 1)] + [spring((0, 2.4, s * 1.1), (1.0, 2.0, s * 1.75), .17, .05, 4) for s in (-1, 1)] + [lit(col(ball((1.1, 1.95, s * 1.8), .26, 'tin', 7, 5), RED), 1) for s in (-1, 1)] + [lit(cb((1.22, 1.9, 0), (.14, .7, 1.0), 'tin', YEL, .04, rot('z', .16)), 1)]
    if k == 0: out += [lit(tube([(0, 5.5, 0), (0, 6.3, 0)], .06, 'chrome', 4), 1), lit(col(ball((0, 6.4, 0), .2, 'tin', 7, 5), RED), 1)]
    return out
def giant():      # tin giant, looks along +Z, 28 high; eyes (+-1.5, 21.8, 2.6) and chest lamps (y 13.6, z 3.5) come from the game
    B, S = BLUE, SIL; out = [rb((0, 13.2, 0), (9, 9.6, 6.4), .8, 'tin', B, 2), rb((0, 21.1, 0), (6.2, 5, 4.9), .8, 'tin', S, 2), rb((0, 18.3, 0), (4, .8, 3.6), .15, 'dstl', None, 1), rb((0, 8.2, 0), (6.6, 1.0, 4.6), .25, 'dstl', None, 1), turned([(8.0, 3.3), (8.2, 3.6), (8.7, 3.6), (8.9, 3.3)], 'brass', None, 20)]
    for s in (-1, 1):
        out += [turned([(2.30, 1.25), (2.62, 1.25), (2.66, 1.0), (2.50, .9), (2.5, 0)], 'tin', RED, 16, 'z', (s * 1.5, 21.8, 0)), turned([(0, 1.3), (.4, 1.3), (.8, .8), (1.7, .30), (1.8, 0)], 'tin', RED, 14, 'x').moved(G0 if s > 0 else rot('y', PI), (s * 3.05, 21.3, 0))]
        out += [turned([(0, 1.9), (.5, 2.0), (1.3, 1.7), (1.7, .8), (1.75, 0)], 'tin', YEL, 16, 'x').moved(G0 if s > 0 else rot('y', PI), (s * 4.4, 16.2, 0)), corr((s * 6.0, 15.8, 0), (s * 6.6, 10.4, .5), 1.15, 6, n=12), turned([(-.5, 0), (-.5, 1.3), (.5, 1.45), (.6, 0)], 'tin', RED, 14, 'y', (s * 6.6, 9.8, .5))] + [lit(tube([(s * 6.6 + 1.0 * cos(a), 9.4, .5 + 1.0 * sin(a)), (s * 6.6 + 1.35 * cos(a), 8.2, .5 + 1.35 * sin(a)), (s * 6.6 + .7 * cos(a), 7.2, .5 + .7 * sin(a))], [.42, .38, .25], 'dstl', 7), .9) for a in (.5, 2.6, 4.7)]
        out += [corr((s * 2.5, 2.0, 0), (s * 2.5, 7.9, 0), 1.5, 5, n=14), rb((s * 2.55, 1.1, .7), (3.7, 2.2, 5.6), .6, 'tin', B, 2), lit(cb((s * 2.55, .15, .7), (3.9, .35, 5.8), 'rub', None, .1), .8)]
    out += [lit(cb((0, 13.9, 3.22), (6.4, 5.4, .25), 'tin', YEL, .08), .95), lit(cb((0, 13.9, 3.30), (5.9, 4.9, .25), 'blk', None, .08), .95)] + [lit(p, 1) for p in dial(-1.7, 15.3, 3.46, .72, WHT, 'z', .7) + dial(1.7, 15.3, 3.46, .72, WHT, 'z', -.6)] + [lit(bx((-2.2 + i * .55, 12.2, 3.46), (.3, .22 + .3 * abs(sin(i * 1.7)), .08), 'glow'), 1) for i in range(9)]
    out[-9:] = [col(p, h3(0x30ff80) * .8) for p in out[-9:]]
    out += [lit(cb((0, 19.75, 2.42), (4.2, 1.1, .2), 'blk', None, .06), .95)] + [lit(bx((x, 19.75, 2.55), (.14, 1.0, .08), 'chrome'), 1) for x in np.linspace(-1.8, 1.8, 10)] + [lit(cb((0, 23.2, 2.45), (4.6, .3, .3), 'tin', B, .08), .95)]
    out += riv([(x, y, 3.2) for x in (-4.0, 4.0) for y in (9.4, 11.8, 14.2, 16.8)], .16, SIL, 'z') + riv([(x, y, 2.44) for x in (-2.6, 2.6) for y in (18.9, 23.0)], .13, BLUE, 'z')
    out += [turned([(23.5, 1.0), (23.8, .9), (24.0, .35), (27.2, .16)], 'chrome', None, 12), lit(col(ball((0, 27.6, 0), .7, 'glow', 12, 8), h3(0xff3030)), 1)] + [lit(ring_((0, y, 0), r, .10, 'chrome', 16, 5), 1) for y, r in ((25.0, 1.1), (25.8, .85), (26.5, .6))]
    return out + key(0, 13.5, -3.2, 2.3, rot('y', -PI / 2))


# ------------------------------------------------------------------ the city
def windows(w, d, y0, y1, nx, ny, sw=.52, sh=.58, cs=(WARM, CY, MG), on=.62, z=.03):      # lit and dark panes on the four sides
    out = {}
    for i in range(4):
        M = rot('y', i * PI / 2); W_, D_ = (w, d) if i % 2 == 0 else (d, w); dx, dy = W_ / nx, (y1 - y0) / ny
        for a in range(nx):
            for b in range(ny):
                lt = RG.random() < on; c = cs[RG.integers(len(cs))] * (.75 + .25 * RG.random()) if lt else np.array((.10, .12, .16)); x, y = (a + .5 - nx / 2) * dx, y0 + (b + .5) * dy; hx, hy = dx * sw / 2, dy * sh / 2; Z = D_ / 2 + z
                out.setdefault('glow' if lt else 'blk', []).append(col(Part([(x - hx, y - hy, Z), (x + hx, y - hy, Z), (x + hx, y + hy, Z), (x - hx, y + hy, Z)], [[0, 1, 2], [0, 2, 3]], np.tile((0, 0, 1.), (2, 3, 1)), 'glow' if lt else 'blk').moved(M), c))
    return [lit(join(v), 1) for v in out.values()]
def block(k):      # tower block 6.5 wide; k: 0 low with a round corner tower, 1 ribbed, 2 stepped, 3 tall with fins; heights 8, 11, 14, 17
    H = (8., 11., 14., 17.)[k]; w = 6.5; g = np.array((.36, .40, .50)); out = [lit(cb((0, .25, 0), (w + .5, .5, w + .5), 'dstl', None, .08), .7)]
    if k == 0:
        out += [lit(col(bx((0, H / 2, 0), (w, H, w), 'wall', skip=('-y',)), g), .8)] + windows(w, w, .9, H - .5, 4, 5) + [lit(cb((0, H, 0), (w + .5, .45, w + .5), 'tin', DRK * 1.2, .1), .8)] + [lit(cb((0, y, 0), (w + .22, .18, w + .22), 'tin', DRK * 1.5, .04), .8) for y in (H * .36, H * .68)]
    elif k == 1:
        out += [lit(col(bx((0, H / 2, 0), (w - .3, H, w - .3), 'wall', skip=('-y',)), g * 1.1), .8)] + windows(w - .3, w - .3, .9, H - .6, 4, 7, .6, .55, (WARM, WARM, CY)); q = (w - .3) / 2
        for i in range(4): out += [lit(cb((x, H / 2 + .2, q + .10), (.26, H - .2, .32), 'tin', SIL * .55, .05).moved(rot('y', i * PI / 2)), .8) for x in np.linspace(-q, q, 5)[:-1]]
        out += [lit(cb((0, H, 0), (w + .4, .5, w + .4), 'tin', DRK * 1.3, .12), .8)]
    elif k == 2:
        for y0, y1, s, ny in ((0, 6.4, 1., 4), (6.4, 10.6, .80, 3), (10.6, 14., .60, 2)): out += [lit(col(bx((0, (y0 + y1) / 2, 0), (w * s, y1 - y0, w * s), 'wall', skip=('-y',)), g * (1 + .1 * (1 - s))), .8), lit(cb((0, y1, 0), (w * s + .35, .35, w * s + .35), 'tin', DRK * 1.4, .08), .8)] + windows(w * s, w * s, y0 + .6, y1 - .4, 4 if s > .7 else 3, ny, .56, .55, (CY, WARM, CY))
        out += [lit(cb((x, 6.75, z), (.6, .5, .6), 'glow', None, .1), 1) for x in (-2.9, 2.9) for z in (-2.9, 2.9)]; out[-4:] = [col(p, MG) for p in out[-4:]]
    else:
        n = 8; r = w / 2 * 1.02; out += [turned([(0, r), (H - 1.6, r * .94), (H - 1.5, r * 1.02), (H - 1.1, r * 1.02), (H - .9, r * .80), (H, r * .80), (H, 0)], 'wall', g * 1.05, 24)]
        for b in range(9):
            y = 1.1 + b * 1.55; t = RG.random()
            for a in range(12):
                if RG.random() < .3: continue
                q = (a + .5) / 12 * TAU; R = r * (1 - .06 * y / H) * .992 + .05; e = .17; out.append(lit(col(face([[(R * cos(q - e), y - .42, R * sin(q - e)), (R * cos(q + e), y - .42, R * sin(q + e))], [(R * cos(q - e), y + .42, R * sin(q - e)), (R * cos(q + e), y + .42, R * sin(q + e))]], 'glow', 30, (cos(q), 0, sin(q)), 1), (WARM, MG, WARM, CY)[(a + b * 3) % 4] * (.7 + .3 * t)), 1))
        g0 = [p for p in out if p.mat == 'glow']; out = [p for p in out if p.mat != 'glow'] + [lit(join(g0), 1)]
        for i in range(4): out.append(lit(col(extr([(0, 0), (1.15, 0), (.95, H * .55), (.2, H - 1.8), (0, H - 1.8)], -.13, .13, 'tin').moved(rot('y', i * PI / 2 + PI / 4), (0, 0, 0)).moved(t=(r * .93 * cos(i * PI / 2 + PI / 4), 0, -r * .93 * sin(i * PI / 2 + PI / 4))), RED * .8), .8))
    # roof: air conditioners and pipes
    z = H + (.25 if k != 3 else 0); s = 1. if k < 2 else .55
    for x, zz, a, b, h in ((-1.5, 1.4, 1.7, 1.4, .8), (1.6, -1.5, 1.2, 1.2, .6)): out += [lit(cb((x * s, z + h / 2, zz * s), (a * s, h, b * s), 'stl', None, .06), .9), lit(disc(.38 * s, .06, 'blk', 10, 'y', (x * s, z + h + .02, zz * s)), 1)]
    return out + [lit(tube([(-1.5 * s, z + .2, 1.4 * s - .7 * s), (-1.5 * s, z + .2, -1.9 * s), (1.0 * s, z + .2, -1.9 * s)], .11, 'stl', 5), .95)]
def lamp():      # street lamp, 4.6 high; the glowing globe comes from the game at y = 4.6
    return [turned([(0, .62), (.18, .62), (.3, .40), (.5, .22), (3.7, .15), (3.8, .34), (3.95, .40), (4.05, .30)], 'stl', None, 9), lit(ring_((0, 4.6, 0), .62, .06, 'stl', 12, 4), .95), turned([(5.12, .36), (5.2, .34), (5.42, .08), (5.45, 0)], 'stl', None, 9)]
def corebase():      # platform of the energy core: globe (2.6) and rings come from the game at y = 7.4
    out = [turned([(0, 6.6), (.5, 6.6), (.7, 6.3), (.7, 5.6), (1.05, 5.4), (1.05, 3.0), (1.6, 2.6), (2.1, 1.6), (3.4, 1.1), (3.7, 1.35), (3.9, 1.35), (4.0, 0)], 'dstl', None, 28)] + [glo((6.05 * cos(a), .60, 6.05 * sin(a)), (.5, .30, 1.3), (CY, MG)[i % 2], rot('y', -a)) for i, a in enumerate(np.arange(12) / 12 * TAU)]
    for i in range(3):
        a = i * 2.094; c, s = cos(a), sin(a); P = [(5.5 * c, .9, 5.5 * s), (6.0 * c, 4.4, 6.0 * s), (6.1 * c, 8.0, 6.1 * s), (5.0 * c, 10.6, 5.0 * s), (3.8 * c, 11.6, 3.8 * s)]; out += [lit(tube(P, [.75, .55, .45, .36, .22], 'stl', 8), .85), lit(col(ball((3.7 * c, 11.65, 3.7 * s), .42, 'glow', 8, 6), CY), 1), rb((5.5 * c, 1.0, 5.5 * s), (1.9, .9, 1.7), .15, 'tin', YEL, 1, rot('y', -a))] + [lit(ring_((6.02 * c, y, 6.02 * s), .72, .12, 'brass', 10, 5), .95) for y in (3.6, 4.2, 4.8)]
    return out + [spring((0, 3.9, 0), (0, 4.7, 0), .55, .10, 3, 'brass', 26)]
def radarbase(): return [turned([(0, 3.5), (.4, 3.5), (.7, 3.1), (1.2, 2.9), (1.25, 1.3), (1.8, .95), (6.9, .68), (7.0, .95), (7.6, .95), (7.7, 0)], 'stl', None, 16)] + [lit(cb((2.0 * cos(a), 2.0, 2.0 * sin(a)), (1.9, 2.2, .3), 'tin', DRK, .06, rot('y', -a)), .8) for a in np.arange(4) / 4 * TAU + .4] + [lit(cb((3.0 * cos(a), 1.32, 3.0 * sin(a)), (.4, .3, .4), 'chrome', None, .06), 1) for a in np.arange(8) / 8 * TAU] + [glo((0, 3.4, .92), (.5, .5, .1), YEL)]
def dish():      # turning radar dish, joint at the origin
    M = rot('x', PI / 2 - .5); R = 5.6; prof = [(2.6 * (r / R) ** 2, r) for r in np.linspace(.3, R, 8)]; f = [[(r * cos(a), y, r * sin(a)) for a in np.linspace(0, TAU, 25)] for y, r in prof]; b = [[(r * cos(a), y - .14, r * sin(a)) for a in np.linspace(0, TAU, 25)] for y, r in prof]
    out = [col(face(f, 'tin', 50, (0, 1, 0)), WHT), col(face(b, 'tin', 50, (0, -1, 0)), WHT * .75), lit(ring_((0, 2.55, 0), R, .16, 'tin', 24, 6), .95)]; out[-1] = col(out[-1], RED)
    out += [lit(ring_((0, 2.6 * (r / R) ** 2 + .05, 0), r, .05, 'dstl', 20, 4), 1) for r in (2.0, 3.8)] + [lit(tube([(4.6 * cos(a), 1.75, 4.6 * sin(a)), (0, 4.4, 0)], .10, 'stl', 5), 1) for a in np.arange(3) / 3 * TAU] + [turned([(4.0, .25), (4.3, .5), (4.9, .5), (5.1, .2), (5.1, 0)], 'tin', RED, 10), lit(tube([(0, 0, 0), (0, 4.2, 0)], .09, 'stl', 5), 1)]
    return [lit(p.moved(M, (0, .4, .3)), p.lit) for p in out] + [lit(ball((0, 0, 0), .85, 'dstl', 12, 8), .9), lit(cb((0, -.3, -.7), (1.4, 1.2, 1.6), 'tin', DRK, .15), .9)]
def rocket():      # rocket on its launch pad, 30 high
    out = [turned([(0, 8.6), (.4, 8.6), (.6, 8.2), (1.0, 8.0), (1.0, 5.0), (.7, 4.8), (.7, 0)], 'dstl', None, 32)] + [glo((8.35 * cos(a), .52, 8.35 * sin(a)), (.3, .2, .9), (YEL, RED)[i % 2], rot('y', -a)) for i, a in enumerate(np.arange(16) / 16 * TAU)]
    b = lambda y: 4.05 * (sin(PI * min(1, .24 + .76 * (y - 3) / 26.5))) ** .62; ys = np.linspace(3.4, 28.6, 25); P = [(3.4, 0), (3.4, b(3.4) * .96)] + [(y, b(y)) for y in ys] + [(29.3, .35), (29.6, .16)]
    p = lathe(P, 'tin', 32, 'y', angle=50); p = col(p, WHT); Y = lambda a: (lambda x, y, z: y - a); U = lambda a: (lambda x, y, z: a - y); p = area(p, [Y(22.6)], RED); p = area(p, [Y(13.2), U(14.9)], RED); p = area(p, [U(6.0)], RED); p = area(p, [Y(15.4), U(15.8)], YEL)
    for s0 in range(8): a0 = s0 * PI / 4; p = area(p, [Y(6.0), U(9.4), lambda x, y, z, a0=a0: x * -sin(a0) + z * cos(a0), lambda x, y, z, a0=a0: x * sin(a0 + PI / 8) - z * cos(a0 + PI / 8)], BLUE * .9)
    out += [lit(p, .7), turned([(1.6, 2.6), (1.7, 2.7), (2.6, 2.0), (3.5, 1.7)], 'stl', None, 20), turned([(1.75, 2.45), (2.3, 1.9), (2.3, 0)][::-1], 'glow', h3(0xff7a2a), 16), lit(tube([(0, 29.4, 0), (0, 31.6, 0)], [.14, .05], 'chrome', 5), 1), lit(col(ball((0, 31.7, 0), .2, 'glow', 6, 4), h3(0xff3030)), 1)]
    for i in range(3):      # fins with pods for feet
        a = i * TAU / 3 + PI / 2 + TAU / 6; F = [(3.0, 4.2), (6.6, 2.6), (7.7, 1.5), (7.9, 3.6), (6.9, 7.4), (3.6, 12.2)]; out += [lit(col(extr(F, -.24, .24, 'tin').moved(rot('y', -a)), RED), .7), lit(turned([(.75, 0), (.75, .55), (1.0, .72), (3.6, .62), (4.4, .25), (4.6, 0)], 'tin', YEL, 12, 'y', (7.7 * cos(a), 0, 7.7 * sin(a))), .85)]
    for y, r in ((18.4, 1.25), (21.2, .85)): z = b(y); out += [turned([(-.3, r * 1.25), (.15, r * 1.25), (.28, r * 1.1), (.22, r * .95), (.1, r * .9)], 'chrome', None, 18, 'z', (0, y, z)), lit(col(ball((0, y, z - .05), r * .95, 'glow', 14, 6, (1, 1, .35)), CY * .9), 1)] + [lit(ball((r * 1.17 * cos(q), y + r * 1.17 * sin(q), z + .25), .09, 'dstl', 5, 3), 1) for q in np.arange(8) / 8 * TAU]
    # door with steps, service tower at the back
    z = b(9.5); out += [lit(cb((0, 11.0, b(11.0) - .02), (1.9, 3.0, .35), 'tin', SIL, .1), .95), lit(cb((0, 11.0, b(11.) + .12), (1.5, 2.6, .2), 'tin', BLUE, .06), 1), lit(ball((.5, 11.0, b(11.) + .28), .13, 'brass', 6, 4), 1)] + [lit(tube([(s * .55, .8, 6.6), (s * .55, 9.6, b(9.6) + .15)], .10, 'chrome', 5), 1) for s in (-1, 1)] + [lit(tube([(-.55, 1.2 + 8.4 * t, 6.45 - (6.45 - b(9.6) - .1) * t), (.55, 1.2 + 8.4 * t, 6.45 - (6.45 - b(9.6) - .1) * t)], .08, 'chrome', 4), 1) for t in np.linspace(.03, .97, 10)]
    return out + riv([(b(y) * cos(a), y, b(y) * sin(a)) for y in (12.9, 22.3) for a in np.arange(14) / 14 * TAU + .11], .13, SIL, 'y')
def saucer():      # flying saucer on a stand; the running lights come from the game at radius 6.6, y = 9.6
    out = [turned([(0, 3.1), (.4, 3.1), (.7, 2.6), (.9, .8), (1.3, .42), (8.4, .36), (8.6, 1.4), (8.8, 0)], 'dstl', None, 20)]; p = lathe([(8.55, 0), (8.6, 2.4), (8.9, 3.6), (9.55, 6.2), (9.8, 7.8), (9.95, 8.05), (10.12, 8.05), (10.3, 7.7), (10.9, 5.0), (11.35, 3.6), (11.4, 0)], 'tin', 36, 'y', angle=35); p = col(p, SIL); p = area(p, [lambda x, y, z: y - 10.25, lambda x, y, z: np.hypot(x, z) - 5.6], RED)
    out += [lit(p, .8), turned([(9.70, 7.95), (9.78, 8.22), (10.25, 8.22), (10.33, 7.95)], 'chrome', None, 36), turned([(11.2, 3.5), (11.25, 3.85), (11.6, 3.85), (11.7, 3.45)], 'chrome', None, 24), lit(col(ball((0, 11.45, 0), 3.4, 'glas', 22, 8, (1, .82, 1), 0, PI / 2), (.45, .80, .90)), .95)] + riv([(5.3 * cos(a), 10.86, 5.3 * sin(a)) for a in np.arange(16) / 16 * TAU], .13, WHT, 'y')
    # the pilot, seen through a round window at the front of the dome
    out += [lit(col(ball((0, 12.6, 2.35), 1.0, 'tin', 12, 8, (1, 1.1, .9)), h3(0x6fc04b)), 1)] + [lit(col(ball((s * .38, 12.75, 3.18), .28, 'blk', 8, 5, (1, 1.3, .5)), (.03, .04, .03)), 1) for s in (-1, 1)] + [lit(tube([(s * .4, 13.5, 2.3), (s * .6, 14.2, 2.4)], .06, 'chrome', 4), 1) for s in (-1, 1)] + [turned([(2.9, 1.45), (3.2, 1.45), (3.25, 1.25)], 'chrome', None, 16, 'z', (0, 12.55, 0))]
    return out + [lit(cb((5.2 * cos(a), 8.75, 5.2 * sin(a)), (.6, .7, .6), 'dstl', None, .12), .9) for a in np.arange(3) / 3 * TAU + .5] + [turned([(14.1, .3), (14.3, .3), (14.35, .1), (15.2, .06)], 'chrome', None, 8), lit(col(ball((0, 15.3, 0), .22, 'glow', 7, 5), MG), 1)]
def drone():      # quadcopter, 5.6 across; its lamp hangs at y = -.5
    out = [rb((0, .05, 0), (2.0, .7, 1.5), .28, 'tin', SIL, 2), lit(col(ball((.75, .1, 0), .42, 'blk', 9, 6), (.06, .08, .1)), 1), lit(cb((-.2, .45, 0), (1.1, .16, .8), 'tin', RED, .05), 1)]
    for i in range(4): a = PI / 4 + i * PI / 2; c, s = cos(a), sin(a); out += [lit(tube([(.5 * c, .05, .5 * s), (2.2 * c, .12, 2.2 * s)], .13, 'stl', 5), .95), turned([(-.1, .24), (.35, .24), (.4, 0)], 'dstl', None, 8, 'y', (2.2 * c, 0, 2.2 * s)), lit(ring_((2.2 * c, .42, 2.2 * s), 1.12, .07, 'tin', 16, 4), 1)] + [lit(col(bx((2.2 * c, .44, 2.2 * s), (2.05, .03, .2), 'any', rot('y', i * .8 + q)), (.75, .8, .86)), 1) for q in (0, PI / 2)]
    return out + [lit(tube([(-.8, -.65, s * .7), (.8, -.65, s * .7)], .06, 'dstl', 4), 1) for s in (-1, 1)] + [lit(tube([(x, -.25, s * .55), (x, -.65, s * .7)], .05, 'dstl', 4), 1) for s in (-1, 1) for x in (-.4, .4)]
def monorail():      # one bay of the beam, 14 long from x = 0, top at y = 6.25
    return [lit(cb((7, 6, 0), (13.95, .5, .95), 'stl', None, .08), .8), lit(cb((7, 5.6, 0), (13.9, .4, .4), 'dstl', None, .05), .8)] + [glo((7 + q, 6.02, .5), (2.4, .10, .05), CY) for q in (-3.5, 3.5)]
def monopost(): return [turned([(0, 1.0), (.25, 1.0), (.5, .62), (5.0, .42), (5.5, .8), (5.72, .8), (5.72, 0)], 'dstl', None, 12)]
def train():      # three cars, 6.6 apart, first centre at x = 0, underside on y = .25
    out = []
    for i in range(3):
        x = i * 6.6; c = WHT if i == 1 else MG * .9; f = [(-1, .55), (-1.05, 1.1), (-.85, 2.1), (-.45, 2.6), (.45, 2.6), (.85, 2.1), (1.05, 1.1), (1, .55)][::-1]; nose = i == 2; tail = i == 0; X = [(-3.05, .8 if not tail else .45), (-2.7, .97 if not tail else .72), (-1.9, 1), (1.9, 1), (2.7, .97 if not nose else .72), (3.05, .8 if not nose else .45)]
        q = loft([[(x + u, .55 + (y - .55) * (k if k > .9 else .3 + .7 * k), z * k) for z, y in f] for u, k in X], 'tin', 40); out += [lit(col(q, c), .8)] + [lit(cb((x, 1.72, s * .955), (4.3, .62, .16), 'glow', WARM * .9, .05, rot('x', -s * .20)), 1) for s in (-1, 1)] + [lit(bx((x + d, 1.72, s * 1.02), (.12, .66, .12), 'tin'), 1) for d in (-1.1, 0, 1.1) for s in (-1, 1)] + [lit(cb((x, .95, s * 1.04), (5.0, .16, .06), 'chrome', None, .02), 1) for s in (-1, 1)] + [lit(cb((x, .42, 0), (4.6, .36, 1.5), 'dstl', None, .08), .8)]
        if i < 2: out.append(corr((x + 2.9, 1.4, 0), (x + 3.7, 1.4, 0), .8, 3, 'rub', (.10, .10, .12), 10))
    return out + [lit(col(ball((x, 1.05, s * .4), .2, 'glow', 7, 4), c), 1) for x, c in ((16.25, WHT), (-3.05, h3(0xff3030))) for s in (-1, 1)]
def spot(): return [turned([(0, 1.5), (.3, 1.5), (.45, 1.1), (.9, .95), (1.0, 1.25), (2.2, 1.35), (2.35, 1.25), (2.3, 1.1)], 'dstl', None, 16), lit(col(ball((0, 2.1, 0), 1.1, 'glow', 14, 5, (1, .35, 1)), (.80, .92, 1.)), 1), lit(ring_((0, 1.6, 0), 1.36, .10, 'tin', 16, 5), 1)] + [lit(cb((1.45 * s, 1.35, 0), (.2, 1.6, .5), 'tin', YEL, .05), .95) for s in (-1, 1)]


# ------------------------------------------------------------------ on the road
def roller():      # conveyor's end roller along Z, 14 long, axis at the origin
    return [turned([(-7, 0), (-7, .5), (-6.9, .6), (6.9, .6), (7, .5), (7, 0)], 'chrome', None, 14, 'z')] + [lit(cb((0, -.05, s * 7.35), (1.8, 1.3, .6), 'tin', YEL, .12), .9) for s in (-1, 1)] + [turned([(.66, .3), (.72, .3), (.76, 0)], 'dstl', None, 6, 'z').moved(G0 if s > 0 else rot('y', PI), (0, 0, s * 7)) for s in (-1, 1)]
def gatepost():      # laser gate post, 6.4 high, ray at y = 2.2
    out = [turned([(0, 1.75), (.3, 1.75), (.5, 1.45), (.7, 1.2), (1.2, 1.05), (3.6, .92), (4.3, .85), (4.4, 1.1), (4.7, 1.1), (4.8, .7)], 'stl', None, 14)] + [turned([(y - .16, 1.0), (y - .1, 1.16), (y + .1, 1.16), (y + .16, 1.0)], 'tin', RED, 14) for y in (1.55, 2.85)] + [turned([(2.0, 1.0), (2.05, 1.12), (2.35, 1.12), (2.4, 1.0)], 'glow', h3(0xff3030), 14)]
    return out + [lit(col(ball((0, 5.4, 0), .95, 'glow', 14, 9), h3(0xff4040)), 1)] + [lit(tube([(1.02 * cos(a) * cos(e), 5.4 + 1.02 * sin(e), 1.02 * sin(a) * cos(e)) for e in np.linspace(-.7, PI / 2, 7)], .07, 'chrome', 4), 1) for a in np.arange(4) / 4 * TAU] + [lit(ball((0, 6.45, 0), .16, 'chrome', 6, 4), 1)]
def launchramp():      # 8 long along X (rising to 2.4 at x = 4), 15 wide
    a = math.atan2(2.4, 8); L = math.hypot(8, 2.4); M = rot('z', a); T_ = lambda u, h=0.: np.array((-4 + 8 * u, 2.4 * u, 0)) + M @ np.array((0, h, 0)); out = []; n = 6
    for i in range(n): c = T_((i + .5) / n, -.13); out.append(lit(cb((0, 0, 0), (L / n - .05, .26, 14.6), 'tin', DRK * (1.15 if i % 2 else .95), .05, M).moved(t=tuple(c)), .8))
    for i in range(3):      # glowing arrows
        for s in (-1, 1): out.append(lit(col(bx((0, 0, 0), (.42, .04, 3.6), 'glow', M @ rot('y', s * .62)).moved(t=tuple(T_(.25 + i * .25, .03) + np.array((0, 0, s * 1.5)))), YEL * .8), 1))
    for s in (-1, 1): out += [lit(cb((0, 0, 0), (L + .3, .36, .5), 'tin', YEL, .10, M).moved(t=tuple(T_(.5, .06) + np.array((0, 0, s * 7.45)))), .9), lit(col(extr([(-3.7, 0), (3.95, 0), (3.95, 2.0)], s * 7.2 - .12, s * 7.2 + .12, 'tin'), DRK * .9), .7)] + [glo(tuple(T_(u, .27) + np.array((0, 0, s * 7.45))), (.5, .06, .2), h3(0xff7a2a), M) for u in np.linspace(.1, .9, 6)]
    return out + [lit(tube([(3.8, .0, z), (3.8, 2.0, z)], .22, 'chrome', 8), .8) for z in (-6, -3, 0, 3, 6)] + [lit(tube([(3.8, .3, z), (3.8, 1.9, z + 3)], .10, 'stl', 5), .8) for z in (-6, -3, 0, 3)]
def drum():      # coolant drum lying along X, centre at (0, 1.1), lid off at -X end
    out = [turned([(-2.55, 1.8), (-2.7, 1.95), (-2.6, 2.1), (-1.6, 2.1), (-1.5, 2.22), (-1.3, 2.22), (-1.2, 2.1), (1.2, 2.1), (1.3, 2.22), (1.5, 2.22), (1.6, 2.1), (2.6, 2.1), (2.7, 1.95), (2.55, 1.85), (2.5, 0)], 'tin', BLUE, 24, 'x', (0, 1.1, 0)), lit(face([[(-2.55, 1.1 + 1.82 * cos(a), 1.82 * sin(a)) for a in np.linspace(0, TAU, 19)], [(-1.9, 1.1 + 1.8 * cos(a), 1.8 * sin(a)) for a in np.linspace(0, TAU, 19)], [(-1.9, 1.1, 0)] * 19], 'glow', 40, (-1, 0, 0), 1), 1)]; out[1] = col(out[1], h3(0x1fe0d0) * .45)
    out += [turned([(x - .3, 2.10), (x - .28, 2.14), (x + .28, 2.14), (x + .3, 2.10)], 'tin', YEL, 24, 'x', (0, 1.1, 0)) for x in (-.55, .55)]; n = np.array((0, .35, 1.)); n /= np.linalg.norm(n)
    return out + [lit(col(slab([(1.0, .8), (-1.0, .8), (0, -.95)], 0, .05, 'any', .02).moved(rot('x', 1.22), (0, 1.1 + 2.16 * .34, 2.16 * .94)), YEL), 1), lit(cb((0, 1.1 + 2.24 * .34, 2.24 * .94), (.16, .75, .05), 'blk', None, .02, rot('x', -.35)), 1)]
def gantry():      # start gantry across Z, posts at z = +-8.7, lamps from the game at y = 8.75
    out = []
    for s in (-1, 1): out += [turned([(0, 1.15), (.35, 1.15), (.5, .8), (.8, .62), (7.4, .50), (7.5, .8), (8.5, .8), (8.7, .5), (8.8, 0)], 'stl', None, 12, 'y', (0, 0, s * 8.7)), turned([(8.7, .2), (9.4, .5), (9.9, .1), (9.9, 0)], 'tin', MG, 10, 'y', (0, 0, s * 8.7))] + [turned([(y, .60), (y + .05, .68), (y + .3, .68), (y + .35, .60)], 'glow', (CY, MG)[i % 2], 12, 'y', (0, 0, s * 8.7)) for i, y in enumerate((2.0, 3.2, 4.4, 5.6))]
    for y in (7.65, 8.35): out += [lit(tube([(x, y, -8.4), (x, y, 8.4)], .13, 'stl', 6), .9) for x in (-.4, .4)]
    for i in range(12): z0, z1 = -8.4 + i * 1.4, -7.0 + i * 1.4; out += [lit(tube([(x, 7.65 if i % 2 else 8.35, z0), (x, 8.35 if i % 2 else 7.65, z1)], .07, 'stl', 4), 1) for x in (-.4, .4)]
    return out + [turned([(8.2, .62), (8.55, .72), (8.6, .60)], 'dstl', None, 12, 'y', (0, 0, i * 2.4)) for i in range(-2, 3)]


# ------------------------------------------------------------------ on the desk
def battery():      # along X, 5.4 long, 1.1 in radius, jacket in the instance's colour
    return [turned([(-2.5, 0), (-2.5, .95), (-2.42, 1.1), (1.15, 1.1), (1.2, 1.06)], 'tind', None, 16, 'x'), turned([(1.2, 1.09), (2.4, 1.09), (2.5, .95), (2.5, .45), (2.8, .42), (2.85, 0)], 'brass', None, 16, 'x')] + [lit(cb((-.4 + d, 0, s * 1.09), a, 'any', (.97, .97, .97), .01), 1) for s in (-1, 1) for d, a in ((0, (.22, .9, .06)), (0, (.9, .22, .06)))]
def mug():      # 11 in radius, 16 high, handle to +X
    out = [lit(lathe([(.8, 0), (.8, 8.6), (0, 8.9), (.1, 9.6), (.8, 10.0), (15.3, 11.0), (15.9, 10.8), (15.95, 10.4), (15.4, 10.0), (5, 9.4), (3, 9.0)], 'cer', 40, 'y', angle=50), .75), lit(col(disc(9.98, .1, 'cof', 36, 'y', (0, 14.3, 0)), (.16, .085, .045)), .95), lit(col(lathe([(14.36, 9.98), (14.42, 9.4), (14.37, 9.2)], 'cof', 36, 'y'), (.42, .26, .15)), 1)]
    out += [lit(tube([(10.5, 12.6, 0), (14.0, 13.0, 0), (16.3, 11.0, 0), (16.4, 7.4, 0), (14.2, 4.6, 0), (10.2, 4.0, 0)], [1.3, 1.2, 1.15, 1.15, 1.2, 1.35], 'cer', 12), .85)]
    # little printed robot on the front (+Z) and stripes
    r = 10.62; P = lambda u, y: (r * sin(u / r), y, r * cos(u / r)); q = lambda u0, u1, y0, y1, c: lit(col(face([[P(u, y) for u in np.linspace(u0, u1, 4)] for y in (y0, y1)], 'any', 40, (0, 0, 1), 1), c), 1)
    return out + [q(-2.2, 2.2, 4.6, 8.6, BLUE), q(-1.6, 1.6, 9.0, 11.4, h3(0x8a94a8)), q(-3.4, -2.6, 5.2, 8.2, h3(0x8a94a8)), q(2.6, 3.4, 5.2, 8.2, h3(0x8a94a8)), q(-1.8, -.5, 3.0, 4.3, h3(0x8a94a8)), q(.5, 1.8, 3.0, 4.3, h3(0x8a94a8))] + [lit(col(ball(P(s * .75, 10.4), .42, 'any', 8, 4, (1, 1, .3)), YEL), 1) for s in (-1, 1)] + [lit(col(lathe([(y - .25, 10.05 + .066 * y - .08), (y - .22, 10.05 + .066 * y - .01), (y + .22, 10.05 + .066 * y + .02), (y + .25, 10.05 + .066 * y - .06)], 'cer', 40, 'y', angle=40), RED), .9) for y in (1.7, 13.4)]
def iron():      # soldering iron in its spring stand; handle to +Z, tip (from the game) at (-.0, 3.3, -7.3)
    M = rot('x', PI / 2 - .25); out = [turned([(0, 5.6), (.3, 6.0), (1.2, 5.8), (1.6, 5.0), (1.6, 0)], 'dstl', None, 24), rb((0, 1.9, 3.9), (3.8, .9, 2.0), .25, 'any', (.86, .78, .40), 2), lit(cb((0, 3.4, .2), (.7, 3.8, .5), 'stl', None, .08), .9)]; c = np.array((0, 5.4, 1.2)); d = M @ np.array((0, 1., 0))
    out += [spring(tuple(c - d * 3.4), tuple(c + d * 3.0), 1.55, .16, 9, 'chrome', 82)]; o = np.array((0, 4.4, -2.5)); ax = lambda P, m, cl=None, n=16: (lambda p: p if cl is None else col(p, cl))(lit(lathe(P, m, n, 'y', angle=35).moved(M, tuple(o)), .85))
    return out + [ax([(-4.6, .28), (-4.4, .5), (-.5, .5), (-.4, .75), (3.0, .75), (3.1, 1.0), (3.9, 1.0)], 'chrome'), ax([(3.9, 1.0), (4.2, 1.7), (4.8, 1.9), (5.4, 1.45), (12.0, 1.35), (17.5, 1.6), (19.2, 1.3), (19.6, .7), (19.6, 0)], 'any', h3(0xf59a23), 20)] + [ax([(y, 1.42), (y + .1, 1.55), (y + .5, 1.55), (y + .6, 1.42)], 'rub', None, 18) for y in (6.4, 7.4, 8.4, 9.4)] + [lit(tube([tuple(o + M @ np.array(q)) for q in ((0, 19.4, 0), (0, 21.5, 0), (1.2, 23.4, 3.0), (3.8, 24.0, 6.5))], .45, 'rub', 8), .8)]
def driver():      # screwdriver along X, tip +X, 26 long, middle at x = 0, axis at y = 1.3; handle in the instance's colour
    f = [(1.32 * (1 + .10 * cos(6 * a)) * cos(a), 1.32 * (1 + .10 * cos(6 * a)) * sin(a)) for a in np.arange(24) / 24 * TAU]; out = [lit(loft([[(x, 1.4 + y * k, z * k) for y, z in f] for x, k in ((-11.0, .55), (-10.7, .86), (-9.8, 1), (-4.2, 1), (-3.2, .80), (-2.4, .72), (-1.9, .9), (-1.6, .82))], 'gripd', 45), .85), turned([(-1.7, .5), (-1.6, .7), (-1.0, .62), (-.9, .42), (9.6, .42)], 'chrome', None, 12, 'x', (0, 1.4, 0))]
    return out + [lit(loft([[(x, 1.4 + y * h, z * w) for y, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for x, h, w in ((9.5, .34, .34), (10.3, .24, .62), (11.3, .08, .58))], 'chrome', 20), .95)]
def gear():      # toothed wheel, 2.6 in radius, .5 high, metal in the instance's colour
    n = 10; P = [(r * cos((i + e) / n * TAU), r * sin((i + e) / n * TAU)) for i in range(n) for e, r in ((-.30, 2.05), (-.18, 2.62), (.18, 2.62), (.30, 2.05))]; out = [lit(slab(P, 0, .5, 'dyem', .07, 30), .85), turned([(.45, .95), (.62, .95), (.70, .85), (.70, .45), (.52, .42)], 'dyem', None, 14), lit(disc(.43, .06, 'blk', 10, 'y', (0, .50, 0)), 1)]
    return out + [lit(disc(.36, .05, 'blk', 9, 'y', (1.45 * cos(a), .50, 1.45 * sin(a))), 1) for a in np.arange(5) / 5 * TAU]
def bolt():      # lying along X, axis at y = 0, 3 long
    return [turned([(-1.2, 0), (-1.2, .88), (-1.1, .95), (-.6, .95), (-.55, .8), (-.55, .42)], 'dyem', None, 6, 'x', ang=20), turned([(-.55, .42)] + [q for i in range(9) for q in ((-.45 + i * .22, .36), (-.34 + i * .22, .46))] + [(1.6, .36), (1.7, .28), (1.7, 0)], 'dyem', None, 10, 'x', ang=30)]


PROPS = dict(guard=guard, guardarm=guardarm, sbot=sbot, mini0=lambda: mini(0), mini1=lambda: mini(1), mini2=lambda: mini(2), giant=giant, block0=lambda: block(0), block1=lambda: block(1), block2=lambda: block(2), block3=lambda: block(3), lamp=lamp, corebase=corebase, radarbase=radarbase, dish=dish, rocket=rocket, saucer=saucer, drone=drone, monorail=monorail, monopost=monopost, train=train, spot=spot,
             roller=roller, gatepost=gatepost, launchramp=launchramp, drum=drum, gantry=gantry, battery=battery, mug=mug, iron=iron, driver=driver, gear=gear, bolt=bolt)
