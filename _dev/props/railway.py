"""Branch Line Bash: model railway. Tank engine, coach, van, timber wagon; half-timbered and plastered houses, chalets, barns, church, station, platform furniture, crossing posts, trees, cows, tractor, bus, road roller, control panel, transformer, mug, tweezers. In table units (1 = about 1.15 m of the H0 world)."""
import importlib
from vh_lib import *
from garden import mix, lay, step, wob, grey, sheet, join, split, paint, cut_base, align, leaves
from gingerbread import col, facet, bx
from toybox import cap, chain, extr, fuzz
import moselle, grund
from fouer import lit
from grund import win, body, rooftop, chim, dormers, door, back, sides, band, B, folk, crown, TONES, STONE, DOORS
cos, sin = math.cos, math.sin
MAT.update(wall=((1, 1, 1), .9, 0, 0, 1), tint=((1, 1, 1), .85, 0, 0, 1), foliage=((1, 1, 1), .95, 0, 0, 1), any=((1, 1, 1), .8, 0, 0, 0), stone=((.70, .66, .58), .9, 0, 0, 26), slate=((.33, .36, .41), .55, 0, 0, 0), tile=((1, 1, 1), .85, 0, 0, 0), plank=((1, 1, 1), .85, 0, 0, 35), upright=((1, 1, 1), .85, 0, 0, 36),
           enamel=((1, 1, 1), .34, 0, .6, 0), satin=((1, 1, 1), .5, 0, .2, 0), steel=((.62, .63, .65), .36, .7, 0, 0), brass=((.86, .68, .32), .28, .9, 0, 0), copper=((.30, .52, .43), .55, .25, 0, 0), gold=((.95, .72, .28), .28, .9, 0, 0), tyre=((.07, .07, .075), .9, 0, 0, 0), pane=((.10, .15, .20), .08, 0, .5, 0), glow=((1, .86, .60), .40, 0, 0, 20),
           needle=((1, 1, 1), .95, 0, 0, 37), bark=((.29, .21, .15), .95, 0, 0, 0), petal=((1, 1, 1), .7, 0, 0, 0), straw=((.86, .70, .36), .95, 0, 0, 0), glaze=((1, 1, 1), .18, 0, .8, 0), coffee=((.10, .05, .025), .06, 0, .6, 0), plastic=((1, 1, 1), .38, 0, .3, 0), paper=((.92, .87, .76), .85, 0, 0, 0))
N = ('-z', '-x', '+x', '-y', '+y')      # only the front of a box
BLACK, RED, GREEN, CREAM = (.085, .088, .095), (.60, .09, .06), (.13, .33, .20), (.93, .88, .76)
E = 'enamel'
Rz = lambda a: rot('z', a)


# ------------------------------------------------------------------ rolling stock: +X forward, rail head at y = 0
def wheel(x, z, r, c=(.16, .16, .17), spokes=0):      # tread .2 wide at z, face outwards
    M = np.eye(3) if z > 0 else rot('y', PI); o = [col(lathe([(-.16, 0), (-.16, r * 1.08), (-.10, r * 1.10), (-.08, r), (.10, r), (.12, r * .84), (.06, r * .80), (.05, 0)], 'satin', 18, 'z', angle=35), (.20, .20, .21)), lathe([(.115, r * .99), (.13, r * .93), (.12, r * .84)], 'steel', 18, 'z')]
    if spokes: o += [lit(col(bx((0, r * .47, .085), (.11, r * .74, .07), E, skip=('-z', '-y', '+y')), c), .8).moved(Rz(i / spokes * TAU)) for i in range(spokes)] + [col(extr([(r * .84 * cos(a), r * .84 * sin(a)) for a in np.linspace(.9, 2.24, 6)], .05, .115, E), c)]
    o.append(col(lathe([(.05, r * .30), (.15, r * .27), (.20, r * .14), (.21, 0)], E, 10, 'z'), c)); return [p.moved(M, (x, r, z)) for p in o]


def buffers(L, y=1.05, c=BLACK): return [p.moved(np.eye(3) if e > 0 else rot('y', PI)) for e in (-1, 1) for z in (-.95, .95) for p in [col(lathe([(L / 2 - .42, .17), (L / 2 - .12, .15), (L / 2 - .10, .09)], 'satin', 8, 'x', (0, y, z)), c), lathe([(L / 2 - .10, .08), (L / 2 + .06, .08), (L / 2 + .07, .25), (L / 2 + .12, .26), (L / 2 + .16, 0)], 'steel', 12, 'x', (0, y, z))]] + [lit(col(tube([(e * (L / 2 - .5), y, 0), (e * (L / 2 + .02), y, 0), (e * (L / 2 + .06), y - .32, 0)], .07, 'satin', 5), (.18, .18, .19))) for e in (-1, 1)]


def chassis(L, xs, r=.55, c=(.15, .15, .16)):      # two-axle underframe: solebars, axle guards with springs, brake gear, wheels
    o = [col(bx((0, 1.06, 0), (L - 1.0, .36, 2.3), 'satin'), c)] + [col(bx((e * (L / 2 - .48), 1.05, 0), (.18, .46, 2.75), 'satin'), c) for e in (-1, 1)]
    for x in xs:
        o += [q for z in (-.83, .83) for q in wheel(x, z, r)] + [lit(col(tube([(x, r, -.8), (x, r, .8)], .09, 'satin', 6), c))]
        for e in (-1, 1): o += [lit(col(extr([(-.62, .95), (-.16, .32), (.16, .32), (.62, .95)], 0, .06, 'satin'), c)).moved(t=(x, 0, e * 1.10 - .03)), col(bx((x, r, e * 1.17), (.30, .30, .16), 'satin'), (.24, .24, .25)), lit(col(tube([(x - .62, .92, e * 1.18), (x, .76, e * 1.18), (x + .62, .92, e * 1.18)], .055, 'satin', 4), c))]
    return o + buffers(L)


def vault(L, w, y, rise, mat, c, n=11, over=0, x=0):      # arched roof along X on y
    a = np.linspace(0, PI, n); p = extr([(w / 2 * cos(t), rise * sin(t) ** .8) for t in a], x - L / 2, x + L / 2, mat, ).moved(rot('y', PI / 2), (0, y, 0)); return col(p, c)


def loco():      # six-coupled tank engine, 12.6 long
    L = 12.6; X = [-1.4, 1.2, 3.8]; o = [col(bx((0, 1.28, 0), (L - .8, .46, 2.0), E), RED)] + [col(rbox((e * (L / 2 - .36), 1.10, 0), (.24, .92, 3.0), .05, E), RED) for e in (-1, 1)]
    o += [q for x in X for z in (-1.02, 1.02) for q in wheel(x, z, .80, RED, 10)] + [col(bx((.7, 1.62, 0), (L - 2.2, .10, 2.95), E), BLACK)]
    for e in (-1, 1):
        z = e * 1.30; o += [col(rbox((1.2, .62, z), (5.7, .20, .09), .03, 'steel'), (.72, .73, .75))] + [lathe([(-.07, .17), (.09, .17), (.12, 0)], 'steel', 8, 'z').moved(np.eye(3) if e > 0 else rot('y', PI), (x, .62, z)) for x in X] + [lit(col(tube([(1.2, .66, z + e * .10), (4.5, 1.12, z + e * .10)], .07, 'steel', 6), (.72, .73, .75))), col(lathe([(4.35, .15), (4.4, .44), (5.75, .44), (5.80, .30), (5.86, 0)], E, 14, 'x', (0, 1.15, e * 1.22)), BLACK), lathe([(5.74, .45), (5.80, .42)], 'steel', 14, 'x', (0, 1.15, e * 1.22)), lit(col(tube([(5.1, 1.5, e * 1.2), (5.25, 2.1, e * 1.0)], .16, E, 7), BLACK))]
        o += [col(rbox((2.15, 2.62, e * 1.17), (4.9, 1.85, .64), .09, E), BLACK)] + [col(bx((2.15, y, e * 1.493), (h, .05, .02), E, skip=('-z' if e > 0 else '+z',)), (.80, .16, .10)) for y, h in ((3.34, 4.5), (1.90, 4.5))] + [col(bx((x, 2.62, e * 1.493), (.05, 1.48, .02), E, skip=('-z' if e > 0 else '+z',)), (.80, .16, .10)) for x in (-.10, 4.40)] + [lathe([(3.52, .20), (3.66, .20), (3.68, 0)], 'brass', 10, 'y', (3.6, 0, e * 1.17))]
        o += [lit(tube([(4.8, 3.75, e * .86), (5.95, 3.55, e * .86)], .035, 'brass', 5))] + [col(bx((x, .62, e * 1.36), (.50, .07, .30), 'satin'), BLACK) for x in (-5.4, -3.5)] + [col(bx((x, .98, e * 1.36), (.05, .75, .28), 'satin'), BLACK) for x in (-5.4, -3.5)]
    o += [col(lathe([(-1.0, 1.06), (4.95, 1.06), (4.96, 1.18), (6.0, 1.18), (6.06, 1.10), (6.07, .98), (6.16, .90), (6.24, .45), (6.27, 0)], E, 26, 'x', (0, 2.78, 0)), BLACK)] + [col(lathe([(x - .06, 1.075), (x + .06, 1.075)], 'steel', 26, 'x', (0, 2.78, 0), 60), (.52, .53, .55)) for x in (.6, 2.5, 4.3)]
    o += [col(bx((6.22, y, 0), (.05, .10, 1.75), E), (.17, .17, .18)) for y in (2.45, 3.11)] + [lathe([(6.24, .10), (6.33, .09), (6.34, 0)], 'brass', 8, 'x', (0, 2.78, 0)), lit(tube([(6.33, 2.78, 0), (6.35, 2.45, .16)], .03, 'brass', 4))]
    o += [col(lathe([(3.80, .62), (3.95, .44), (4.2, .37), (4.98, .43), (5.02, .52), (5.16, .52), (5.17, .36), (4.6, .30), (4.6, 0)], E, 16, 'y', (5.3, 0, 0)), BLACK), lathe([(5.01, .535), (5.12, .535)], 'brass', 16, 'y', (5.3, 0, 0)), lathe([(3.72, .66), (3.86, .55), (4.36, .52), (4.62, .40), (4.74, .18), (4.76, 0)], 'brass', 16, 'y', (2.6, 0, 0)), col(lathe([(3.72, .56), (3.85, .46), (4.25, .44), (4.40, .28), (4.44, 0)], E, 14, 'y', (.9, 0, 0)), BLACK)]
    o += [lathe([(3.8, .08), (4.28, .08), (4.32, .12), (4.42, .10), (4.43, 0)], 'brass', 7, 'y', (-.25, 0, z)) for z in (-.2, .2)] + [lathe([(4.6, .06), (4.95, .06), (5.0, 0)], 'brass', 6, 'y', (-1.1, 0, .8))]
    # cab and bunker
    o += [col(rbox((-2.45, 2.55, 0), (3.1, 1.85, 2.95), .08, E), BLACK), col(bx((-2.45, 3.80, 0), (2.7, .95, 2.55), 'pane'), (.10, .14, .18))] + [col(bx((x, 3.82, z), (.22, .95, .10), E), BLACK) for x in (-3.88, -2.45, -1.02) for z in (-1.42, 1.42)] + [col(bx((x, 3.82, z), (.10, .95, w), E), BLACK) for x in (-3.94, -.96) for z, w in ((-1.3, .34), (0, .34), (1.3, .34))]
    o += [col(bx((x, 4.18, 0), (.11, .30, 2.9), E), BLACK) for x in (-3.94, -.96)] + [vault(3.7, 3.25, 4.28, .40, E, (.13, .13, .14), 11, x=-2.45), col(rbox((-2.45, 4.72, 0), (1.1, .16, 1.0), .05, E), (.17, .17, .18))]
    o += [col(bx((-2.45, 2.62, e * 1.485), (1.35, .44, .03), 'brass'), (.86, .68, .32)) for e in (-1, 1)] + [col(bx((-2.45, 2.62, e * 1.50), (1.18, .28, .03), E), RED) for e in (-1, 1)] + [col(rbox((-5.0, 2.45, 0), (2.05, 1.75, 2.7), .10, E), BLACK), col(bx((-5.0, 3.34, 0), (2.1, .10, 2.74), E), BLACK)]
    rg = np.random.default_rng(3); o += [lit(col(ball((-5.0 + rg.uniform(-.75, .75), 3.42 + rg.uniform(0, .20), rg.uniform(-1.0, 1.0)), rg.uniform(.22, .36), 'satin', 5, 3, (1, .8, 1.1)), np.array((.06, .06, .065)) * rg.uniform(.7, 1.6)), .6) for _ in range(16)]
    for x, e in ((6.12, 1), (-6.12, -1)):
        for y, z in ((1.78, -.95), (1.78, .95), (4.05, 0)) if e > 0 else ((1.78, -.95), (1.78, .95)): o += [p.moved(np.eye(3) if e > 0 else rot('y', PI), (x - (.35 if y > 3 else 0), y, z)) for p in [col(lathe([(-.16, .10), (-.14, .19), (.10, .20), (.14, .23), (.15, .18)], E, 10, 'x'), BLACK), lit(lathe([(.10, .185), (.13, 0)], 'glow', 10, 'x'), .8)]]
    return o + buffers(L)


def coach():      # bottle green branch line coach, 16 long
    L = 16.; w = 14.5; o = [lit(col(rbox((0, 2.48, 0), (w, 2.55, 2.9), .10, E), GREEN), .75)] + chassis(L, (-5.2, 5.2)) + [vault(L - .9, 3.25, 3.72, .62, 'satin', (.42, .43, .44), 13)]
    o += [col(bx((0, 1.26, 0), (w + .06, .14, 2.98), E), (.09, .20, .13)), col(bx((0, 3.70, 0), (w + .10, .10, 3.02), E), (.09, .20, .13))]
    for e in (-1, 1):
        s = '-z' if e > 0 else '+z'; F = tuple(k for k in N if k not in ('-z',)) + (s,); z = e * 1.45
        for y in (2.34, 3.60): o.append(col(bx((0, y, z + e * .015), (w - .3, .05, .03), E, skip=(s,)), (.90, .80, .50)))
        for i in range(6):
            x = -4.75 + i * 1.9; o += [col(bx((x, 2.98, z + e * .015), (1.30, .98, .03), E, skip=(s,)), CREAM), col(bx((x, 2.98, z + e * .035), (1.12, .80, .02), 'pane', skip=(s,)), (.10, .15, .20)), col(bx((x - .24, 3.12, z + e * .048), (.42, .40, .01), 'pane', skip=F), (.30, .40, .50)), col(bx((x, 3.16, z + e * .05), (1.12, .05, .02), E, skip=(s,)), CREAM)]
        for x in (-6.6, 6.6): o += [col(bx((x, 2.50, z + e * .02), (.92, 2.30, .04), E, skip=(s,)), (.11, .28, .17)), col(bx((x, 3.0, z + e * .045), (.58, .84, .02), 'pane', skip=(s,)), (.12, .17, .22)), lit(tube([(x - .58, 1.7, z + e * .10), (x - .58, 3.0, z + e * .10)], .035, 'brass', 4)), col(bx((x, .72, e * 1.42), (1.0, .07, .34), 'satin'), (.36, .26, .18))]
        o += [col(bx((0, .98, e * 1.34), (8.2, .06, .26), 'satin'), (.36, .26, .18)), lit(col(bx((0, 1.98, z + e * .03), (1.5, .30, .03), E), (.90, .80, .50)), .6)]
    for e in (-1, 1): o += [col(bx((e * (w / 2 + .02), 2.55, 0), (.05, 2.1, .95), E), (.11, .28, .17)), col(bx((e * (w / 2 + .05), 3.0, 0), (.03, .8, .6), 'pane'), (.12, .17, .22))] + [col(bx((e * (w / 2 + .03), 3.0, z), (.03, .8, .62), 'pane'), (.12, .17, .22)) for z in (-.95, .95)] + [lit(lathe([(0, .13), (.10, .12), (.11, 0)], 'glow', 8, 'x').moved(np.eye(3) if e > 0 else rot('y', PI), (e * w / 2, 1.75, z)), .8) for z in (-1.1, 1.1)]
    return o + [q for i in range(5) for q in [col(lathe([(4.20, .20), (4.42, .18), (4.44, .27), (4.52, .24), (4.56, 0)], 'satin', 8, 'y', (-5.6 + i * 2.8, 0, 0)), (.36, .37, .38))]]


def van():      # covered goods van in oxide red, 11 long
    L = 11.; w = 9.8; ox = np.array((.47, .20, .13)); b = lit(col(bx((0, 2.55, 0), (w, 2.75, 2.8), 'upright', skip=('-y',)), ox), .75); o = [b] + chassis(L, (-3.2, 3.2)) + [vault(L - .8, 3.15, 3.90, .58, 'satin', (.46, .45, .43), 13)]
    for e in (-1, 1):
        s = '-z' if e > 0 else '+z'; F = tuple(k for k in N if k != '-z') + (s,); z = e * 1.40
        o += [lit(col(bx((x, 2.55, z + e * .012), (.035, 2.7, .02), 'any', skip=F), ox * .45), .7) for x in np.arange(-4.6, 4.7, .42) if abs(x) > 1.75] + [col(bx((x, 2.55, z + e * .05), (.15, 2.75, .10), 'satin', skip=(s,)), ox * .72) for x in (-4.82, -3.3, 3.3, 4.82)]
        o += [lit(col(bx((0, 0, 0), (2.05, .13, .07), 'satin', skip=(s,)), ox * .72), .7).moved(Rz(q * a), (q * 2.55, 2.55, z + e * .04)) for q in (-1, 1) for a in (1.0,)]
        o += [col(rbox((-.05, 2.52, z + e * .10), (3.35, 2.62, .12), .03, 'upright'), ox * 1.12)] + [lit(col(bx((x, 2.52, z + e * .168), (.035, 2.5, .02), 'any', skip=F), ox * .5), .7) for x in np.arange(-1.5, 1.5, .37)] + [col(bx((-.05, y, z + e * .19), (3.3, .12, .06), 'satin', skip=(s,)), ox * .75) for y in (1.55, 3.45)]
        o += [lit(col(bx((.05, 3.94, z + e * .20), (6.6, .09, .07), 'satin'), (.17, .17, .18)), .7), lit(col(bx((.05, 1.18, z + e * .20), (6.6, .09, .07), 'satin'), (.17, .17, .18)), .7), lit(tube([(1.45, 2.2, z + e * .26), (1.45, 2.8, z + e * .26)], .04, 'steel', 4)), col(bx((-3.95, 3.35, z + e * .03), (.75, .42, .05), 'satin', skip=(s,)), (.20, .20, .21)), col(bx((4.05, 2.0, z + e * .03), (.95, .45, .03), 'satin', skip=(s,)), (.88, .86, .80))]
    return o + [col(bx((e * (w / 2 + .03), 2.55, z), (.10, 2.75, .15), 'satin'), ox * .72) for e in (-1, 1) for z in (-1.33, -.45, .45, 1.33)]


def log(L, r, seed, mat='bark'):      # along X: bark with ridges, sawn ends with rings
    rg = np.random.default_rng(seed); n = 11; b = lathe([(-L / 2, r * .94), (-L * .2, r * rg.uniform(.95, 1.03)), (L * .2, r * rg.uniform(.97, 1.05)), (L / 2, r)], mat, n, 'x', angle=20); c = np.array(((.42, .30, .20), (.36, .26, .18), (.46, .34, .23))[seed % 3])
    b = facet(b, lambda x, y, z: c * (.78 + .34 * abs(sin(int((math.atan2(z, y) % TAU) / TAU * n) * 2.3 + seed)))); e = []
    for s in (-1, 1): e += [col(lathe([(0, r), (.01, r * .8)], 'any', n, 'x'), (.62, .44, .27)), col(lathe([(.01, r * .8), (.03, 0)], 'any', n, 'x'), (.87, .70, .46)), lit(col(lathe([(.034, r * .52), (.036, r * .44)], 'any', n, 'x'), (.70, .50, .30)), .8)]
    return [b] + [p.moved(np.eye(3) if i > 2 else rot('y', PI), ((L / 2) * (1 if i > 2 else -1), 0, 0)) for i, p in enumerate(e)]


def timber():      # stake wagon with logs, 11.4 long
    L = 11.4; o = [col(bx((0, 1.37, 0), (L - .9, .20, 2.85), 'plank'), (.50, .37, .24))] + chassis(L, (-3.4, 3.4)) + [lit(col(bx((x, 1.475, 0), (.03, .01, 2.85), 'any', skip=('-y',)), (.20, .14, .09))) for x in np.arange(-5, 5.1, .5)]
    for x in (-4.4, -1.5, 1.5, 4.4):
        o += [col(bx((x, 2.55, e * 1.36), (.15, 2.3, .15), 'satin'), (.20, .20, .21)) for e in (-1, 1)] + [col(bx((x, 1.55, 0), (.30, .16, 2.6), 'any'), (.44, .32, .20))]
    for x in (-4.4, 4.4): o.append(lit(col(tube([(x, 3.35, -1.36), (x, 3.7, -.8), (x, 4.0, 0), (x, 3.7, .8), (x, 3.35, 1.36)], .04, 'satin', 4), (.30, .30, .32))))
    k = 0
    for y, zs in ((2.06, (-.92, 0, .92)), (2.84, (-.47, .47)), (3.60, (0,))):
        for z in zs: o += [p.moved(rot('x', k * 1.1), (((-1) ** k) * .15, y, z)) for p in log(L - 1.4 - (k % 2) * .6, .455, k)]; k += 1
    return o


# ------------------------------------------------------------------ houses
TILE = dict(red=(.70, .32, .20), brown=(.52, .29, .19), dark=(.40, .23, .17), wood=(.46, .38, .30), slate=None)
def roofed(w, d, h, rh, seed, kind, over=.8, end=.55, rows=8, per=None):
    out = []
    for p in rooftop(w, d, h, rh, seed, over, end, rows, per or round(w * 1.05)):
        if p.mat == 'slate' and TILE[kind]: p.C = np.clip(p.C.mean(-1, keepdims=True) / .36 * np.array(TILE[kind]), 0, 1); p.mat = 'tile'
        out.append(p)
    return out


def dorms(xs, d, h, rh, k, kind):
    o = dormers(xs, d, h, rh, k)
    for p in o:
        if p.mat == 'slate' and TILE[kind]: p.C = np.clip(p.C.mean(-1, keepdims=True) / .36 * np.array(TILE[kind]), 0, 1); p.mat = 'tile'
    return o


BEAM = (.27, .17, .105)
def beam(x0, y0, x1, y1, w=.26, c=BEAM, t=.09):      # on the wall at z = 0, facing +Z
    l = math.hypot(x1 - x0, y1 - y0); return lit(col(bx((0, 0, t / 2), (l, w, t), 'any', skip=('-z', '-x', '+x')), c), .65).moved(Rz(math.atan2(y1 - y0, x1 - x0)), ((x0 + x1) / 2, (y0 + y1) / 2, 0))
def onto(ps, M, t): return [p.moved(M, t) for p in ps]


def half(k):      # half-timbered farmhouse 11 x 8, eaves at 7.2, ridge at 10.8
    w, d, h, rh = 11., 8., 7.2, 3.6; out = body(w, d, h, rh) + roofed(w, d, h, rh, 11 + 7 * k, ('red', 'dark')[k]); hw, hd = w / 2 - .13, d / 2 - .13; sc = ((.20, .40, .24), (.46, .15, .12))[k]
    px = (-hw, -3.6, -1.25, 1.25, 3.6, hw); fr = [beam(-w / 2, y, w / 2, y, .28) for y in (3.45, 3.86, 7.0)] + [beam(x, 3.9, x, 7.0) for x in px] + [beam(px[0], 3.95, px[1], 6.9, .20), beam(px[-1], 3.95, px[-2], 6.9, .20)] + [beam(a, 4.55, b, 4.55, .16) for a, b in zip(px[1:-2], px[2:-1])] + [beam(px[1], 3.95, px[1] + .9, 4.5, .16), beam(px[-2], 3.95, px[-2] - .9, 4.5, .16)]
    gb = [beam(-d / 2, y, d / 2, y, .28) for y in (3.45, 3.86, 7.0)] + [beam(-2.4, 8.65, 2.4, 8.65, .22), beam(0, 7.0, 0, h + rh - .5)] + [beam(z, 3.9, z, 7.0) for z in (-hd, -1.3, 1.3, hd)] + [beam(e * hd, 3.95, e * 1.35, 6.9, .20) for e in (-1, 1)] + [beam(e * 1.7, 7.1, e * 1.2, 8.6, .20) for e in (-1, 1)] + [beam(e * 2.6, 7.1, e * .1, 9.6, .16) for e in ()]
    out += onto(fr, np.eye(3), (0, 0, d / 2)) + onto(fr, rot('y', PI), (0, 0, -d / 2)) + [p for e in (-1, 1) for p in onto(gb, rot('y', e * PI / 2), (e * w / 2, 0, 0))]
    dx = (0, 1.6)[k]; out += door(dx, d / 2, DOORS[k * 2], 1.3, 2.35)
    for i, x in enumerate((-3.7, 3.9) if k else (-3.6, 3.6)): out += onto(win(1.15, 1.45, sc, True, i + k), np.eye(3), (x, 1.95, d / 2))
    for i, x in enumerate((-2.42, 0, 2.42)): out += onto(win(1.0, 1.35, None, True, i + 1, stone=BEAM), np.eye(3), (x, 5.45, d / 2 + .02))
    for x in (-2.42, 2.42): out += onto(win(1.0, 1.35, stone=BEAM)[:8], rot('y', PI), (x, 5.45, -d / 2 - .02)) + onto(win(1.1, 1.4)[:8], rot('y', PI), (x, 1.95, -d / 2))
    for e in (-1, 1): out += [p for y, z, ww in ((5.3, 0, 1.0), (1.95, -1.6, 1.0), (1.95, 1.6, 1.0)) for p in onto(win(ww, 1.35)[:8], rot('y', e * PI / 2), (e * (w / 2 + .01), y, z))]
    return out + chim((-2.6, 2.4)[k], -1.0, h + 1.6, h + rh + 1.2)


def rend(k):      # plastered house in the instance's colour, 10 x 8, eaves at 7.2, ridge at 10.8: green shutters / window boxes / slate roof
    w, d, h, rh = 10., 8., 7.2, 3.6; sc = ((.20, .40, .27), (.93, .91, .85), (.40, .27, .18))[k]; out = body(w, d, h, rh) + band(w, d, 3.75) + roofed(w, d, h, rh, 31 + 7 * k, ('red', 'brown', 'slate')[k]); xs = (-3.2, 0, 3.2); dx = xs[(1, 2, 0)[k]]
    for e in (-1, 1):
        for f in (-1, 1): out += [B((e * (w / 2 + .0), .75 + i * .62, f * (d / 2)), (.62 if i % 2 else .42, .56, .62 if i % 2 else .42), 'any', np.array(STONE) * (.94 + .04 * (i % 3)), ('-y', '+y')) for i in range(10)]
    for i, x in enumerate(xs):
        if x != dx: out += onto(win(1.15, 1.55, sc, k == 1, i), np.eye(3), (x, 1.95, d / 2))
        out += onto(win(1.15, 1.5, sc, k != 2 or i == 1, i + k), np.eye(3), (x, 5.35, d / 2))
    out += door(dx, d / 2, DOORS[(3, 0, 1)[k]], 1.3, 2.4) + back(w, d, (-3, 0, 3), (1.95, 5.35)) + sides(w, (-2, 2), (1.95, 5.35), gy=8.7)
    if k == 1: out += [col(bx((dx, 2.95, d / 2 + .75), (2.2, .12, 1.5), 'any'), (.40, .24, .16)).moved()] + [lit(col(tube([(dx + e * .95, .1, d / 2 + 1.35), (dx + e * .95, 2.9, d / 2 + 1.35)], .07, 'any', 5), (.93, .91, .85))) for e in (-1, 1)]
    return out + dorms(((-2.2, 2.2), (0,), ())[k], d, h, rh, .36, ('red', 'brown', 'slate')[k]) + chim((-3.2, 2.6, 2.0)[k], -1.0, h + 1.6, h + rh + 1.2, k != 2)


def planks(w, d, y0, y1, c, step_=.42, rh=0):      # timber walls along X round the house, with gable
    o = [lit(col(bx((0, (y0 + y1) / 2, 0), (w, y1 - y0, d), 'plank', skip=('-y', '+y')), c), .65)] + ([lit(col(extr([(-d / 2, y1), (d / 2, y1), (0, y1 + rh)], -w / 2, w / 2, 'plank').moved(rot('y', PI / 2)), c), .65)] if rh else [])
    for y in np.arange(y0 + step_, y1, step_): o += [lit(col(bx((0, y, e * (d / 2 + .01)), (w, .045, .02), 'any', skip=('-x', '+x', '-y', '+y', '-z' if e > 0 else '+z')), np.array(c) * .45), .7) for e in (-1, 1)] + [lit(col(bx((e * (w / 2 + .01), y, 0), (.02, .045, d), 'any', skip=('-z', '+z', '-y', '+y', '-x' if e > 0 else '+x')), np.array(c) * .45), .7) for e in (-1, 1)]
    if rh: o += [lit(col(bx((e * (w / 2 + .01), y, 0), (.02, .045, d * (1 - (y - y1) / rh) - .1), 'any', skip=('-z', '+z', '-y', '+y', '-x' if e > 0 else '+x')), np.array(c) * .45), .7) for e in (-1, 1) for y in np.arange(y1 + .2, y1 + rh - .4, step_)]
    return o


def chalet(w, d, h, rh, over, k):      # white ground floor, timber above, balcony with flowers, shingles weighed down with stones
    c = ((.50, .31, .18), (.43, .26, .15))[k]; rg = np.random.default_rng(k + 5); out = body(w, d, h, rh) + planks(w + .14, d + .14, 3.55, h, c, .44, rh) + roofed(w, d, h, rh, 61 + k, 'wood', over, over * .75, 8, round(w * .9)); n = 3 if w < 12 else 4; xs = (np.arange(n) - (n - 1) / 2) * (w / n * .96); sc = ((.46, .20, .11), (.22, .38, .24))[k]; zf = d / 2 + .08
    for i, x in enumerate(xs):
        if i != 1: out += onto(win(1.2, 1.45, sc, True, i), np.eye(3), (x, 1.9, d / 2))
        out += onto(win(1.15, 1.7 if i != 1 else 1.9, sc, stone=(.30, .19, .12)), np.eye(3), (x, 5.35, zf))
    out += door(xs[1], d / 2, (.36, .22, .13), 1.35, 2.4) + onto([p for x in xs[::2] for y in (1.95, 5.4) for p in onto(win(1.05, 1.35, sc)[:12], np.eye(3), (x, y, .08))], rot('y', PI), (0, 0, -d / 2)) + [p for e in (-1, 1) for y, z in ((1.9, -d / 4), (1.9, d / 4), (5.3, -d / 4), (5.3, d / 4), (h + rh * .35, 0)) for p in onto(win(1.0, 1.3 if y < 6 else .9, stone=(.30, .19, .12) if y > 3.5 else STONE)[:8], rot('y', e * PI / 2), (e * (w / 2 + (.08 if y > 3.5 else 0)), y, z))]
    # balcony
    D = 1.25; bw = w * .97; dk = np.array(c) * .82; out += [lit(col(bx((0, 3.92, zf + D / 2), (bw, .16, D), 'plank'), dk), .6), lit(col(bx((0, 5.02, zf + D), (bw, .13, .16), 'plank'), dk), .7), lit(col(bx((0, 4.12, zf + D), (bw, .10, .12), 'plank'), dk), .7)]
    out += [lit(col(bx((x, 4.56, zf + D), (.24, .80, .05), 'any', skip=('-y', '+y')), np.array(c) * (1.1 + .2 * (i % 2))), .7) for i, x in enumerate(np.arange(-bw / 2 + .2, bw / 2 - .1, .36))] + [lit(col(tube([(x, 3.1, zf + .02), (x, 3.85, zf + D * .85)], .09, 'any', 4), dk)) for x in np.linspace(-bw / 2 + .3, bw / 2 - .3, n + 1)] + [lit(col(bx((e * (bw / 2 - .06), 5.0, zf + D / 2), (.12, .12, D), 'any'), dk), .7) for e in (-1, 1)]
    for x in np.linspace(-bw / 2 + 1.2, bw / 2 - 1.2, n): out += [lit(col(bx((x, 5.18, zf + D + .10), (1.7, .22, .26), 'any', skip=('-y',)), (.36, .22, .13)), .7)] + [lit(col(ball((x + q, 5.36 + rg.uniform(-.03, .06), zf + D + .14 + rg.uniform(-.05, .08)), .19 * rg.uniform(.85, 1.2), 'petal', 5, 2, (1.1, .9, 1), -.6), ((.86, .10, .15), (.93, .32, .48), (.24, .44, .15))[rg.integers(3)]), .7) for q in np.linspace(-.72, .72, 6)]
    th = math.atan2(rh, d / 2)
    for e in (-1, 1): out += [lit(col(bx((0, .34, 0), (w + over * 1.3, .10, .14), 'any').moved(rot('x', e * th), (0, h + rh * (1 - q) + .08, e * d / 2 * q)), (.42, .34, .27)), .7) for q in (.42, .95)] + [lit(col(ball((x, h + rh * (1 - q) + .50, e * d / 2 * (q + .04)), rg.uniform(.22, .32), 'any', 5, 3, (1.2, .7, 1)), np.array((.62, .60, .56)) * rg.uniform(.8, 1.1)), .7) for q in (.42, .95) for x in np.arange(-w / 2 + .3, w / 2, 2.1)]
    return out + chim((1.8, -3.4)[k], -1.0, h + .8, h + rh + 1.1, False)


def barn(w, d, h, rh, k):      # weathered boards, wide doors with crossed braces on the long side, hay loft in the gables; along X
    c = np.array(((.43, .32, .22), (.38, .25, .17))[k]); prof = [(-d / 2, 0), (d / 2, 0), (d / 2, h), (0, h + rh), (-d / 2, h)]; R = rot('y', PI / 2); out = [col(extr(prof, -w / 2, w / 2, 'upright').moved(R), c), B((0, -.05, 0), (w + .16, 1.5, d + .16), 'stone', (.62, .59, .53), ('-y',))] + roofed(w, d, h, rh, 81 + k, ('slate', 'red')[k], .8, .6, 8 if w > 10 else 6)
    y0 = .7; L = []
    for x in np.arange(-w / 2 + .5, w / 2 - .2, .55): L += [lit(col(bx((x, (y0 + h) / 2, e * (d / 2 + .01)), (.05, h - y0, .02), 'any', skip=('-x', '+x', '-y', '+y', '-z' if e > 0 else '+z')), c * .42), .7) for e in (-1, 1)]
    for z in np.arange(-d / 2 + .5, d / 2 - .2, .55): t = h + rh * (1 - abs(z) / (d / 2)) - .1; L += [lit(col(bx((e * (w / 2 + .01), (y0 + t) / 2, z), (.02, t - y0, .05), 'any', skip=('-z', '+z', '-y', '+y', '-x' if e > 0 else '+x')), c * .42), .7) for e in (-1, 1)]
    out += L; n = 2 if w > 10 else 1; dh = h * .74; dw = 1.9 if w > 10 else 1.3; dc = np.array(((.36, .20, .13), (.30, .36, .26))[k])
    for e in (-1, 1):
        M = np.eye(3) if e > 0 else rot('y', PI)
        for i in range(n):
            x0 = (i - (n - 1) / 2) * w * .46; q = [lit(col(bx((0, dh / 2 + .05, .02), (dw * 2 + .5, dh + .3, .06), 'any', skip=('-z',)), c * .55), .7)]
            for s in (-1, 1): q += [lit(col(bx((s * dw / 2, dh / 2, .09), (dw - .05, dh, .10), 'upright', skip=('-z',)), dc), .7)] + [p.moved(t=(0, 0, .14)) for p in (beam(s * dw / 2 - dw * .42, .25, s * dw / 2 + dw * .42, dh - .25, .16, dc * 1.5 + .05), beam(s * dw / 2 + dw * .42, .25, s * dw / 2 - dw * .42, dh - .25, .16, dc * 1.5 + .05), beam(s * dw / 2 - dw * .45, .2, s * dw / 2 + dw * .45, .2, .18, dc * 1.5 + .05), beam(s * dw / 2 - dw * .45, dh - .2, s * dw / 2 + dw * .45, dh - .2, .18, dc * 1.5 + .05))]
            out += [p.moved(M, (e * x0, 0, e * d / 2)) for p in q]
        G = rot('y', e * PI / 2); hy = h + rh * .25; out += [p.moved(G, (e * w / 2, 0, 0)) for p in [lit(col(bx((0, hy, .05), (1.5, 1.6, .10), 'upright', skip=('-z',)), dc), .7), beam(-.7, hy - .7, .7, hy + .7, .13, dc * 1.5 + .05).moved(t=(0, 0, .10)), beam(-.85, hy + .85, .85, hy + .85, .15, dc * 1.5 + .05).moved(t=(0, 0, .06))]] + [lit(col(bx((e * (w / 2 + .5), h + rh * .72, 0), (1.3, .16, .16), 'any'), c * .7), .7)]
    if w > 10: rg = np.random.default_rng(2); out += [q.moved(rot('x', PI / 2) @ rot('y', .3 * i), (w / 2 + .3, 0, 0)) for i in range(0)] + [p.moved(rot('y', PI / 2), (w / 2 + .35, .3 + .36 * j, -3.6 + i * .50 + .25 * (j % 2))) for j in range(4) for i in range(6 - j) for p in [col(lathe([(-.45, .23), (.45, .23)], 'any', 6, 'y'), (.45, .33, .22)).moved(rot('x', PI / 2)), col(lathe([(.45, .23), (.452, 0)], 'any', 6, 'y'), (.85, .68, .45)).moved(rot('x', PI / 2))]]
    return out


def arched(w, h, frame=STONE, c=(.15, .20, .28)):      # tall church window, sill at y = 0, facing +Z
    a = np.linspace(0, PI, 9); P = lambda k, t: [(-w / 2 * k - t, 0), (w / 2 * k + t, 0)] + [((w / 2 * k + t) * cos(q), h - w / 2 + (w / 2 * k + t) * sin(q)) for q in a]
    o = [lit(col(extr(P(1, .16), 0, .10, 'any'), frame), .65), lit(col(extr(P(1, 0), 0, .13, 'pane'), c), .7)] + [lit(col(bx((0, h * .48, .145), (.06, h * .94, .02), 'any', skip=('-z', '-y', '+y')), (.20, .20, .22)), .7)] + [lit(col(bx((0, y, .145), (w, .05, .02), 'any', skip=('-z', '-x', '+x')), (.20, .20, .22)), .7) for y in np.arange(.8, h - .4, .85)]
    return o + [lit(col(bx((e * w * .24, h * (.3 + .3 * (e > 0)), .14), (w * .36, .7, .01), 'pane', skip=N[1:] + ('-z',)), q), .7) for e, q in ((-1, (.52, .16, .14)), (1, (.18, .34, .55)))] + [lit(col(bx((0, -.08, .14), (w + .6, .18, .3), 'any', skip=('-z',)), frame), .7)]


def church():      # nave 20 x 10 along X (door end +X), eaves at 8.4, ridge at 13.4; tower 6.2 square at x = 12.5 with an onion dome, apse at x = -10
    WHITE = (.955, .94, .90); W = lambda p: col(p, WHITE); w, d, h, rh = 20., 10., 8.4, 5.; out = [q for q in body(w, d, h, rh)]
    out = [W(p) if p.mat == 'wall' else p for p in out]
    for p in out:
        if p.mat == 'wall': p.mat = 'any'
    out += roofed(w, d, h, rh, 91, 'red', .55, .15, 10, 20) + [B((0, 8.1, 0), (w + .2, .28, d + .24), 'any', STONE, ('-y',))]
    for x in (-7.4, -2.6, 2.2, 7.0): out += [p.moved(M, (x, 2.6, e * d / 2)) for e, M in ((1, np.eye(3)), (-1, rot('y', PI))) for p in arched(1.45, 4.6)]
    for x in (-9.8, -5.0, -.2, 4.6): out += [q for e in (-1, 1) for q in [W(bx((x, 2.6, e * (d / 2 + .35)), (.75, 6.8, .7), 'any', skip=('-y',))), lit(col(bx((x, 6.1, e * (d / 2 + .38)), (.95, .20, .95), 'tile'), TILE['red']), .7)]]
    # apse
    out += [lit(W(lathe([(-1.0, 4.3), (7.5, 4.3)], 'any', 22, 'y', (-w / 2, 0, 0), 30)), .85), col(lathe([(-.95, 4.45), (.6, 4.45), (.7, 4.3)], 'stone', 22, 'y', (-w / 2, 0, 0), 30), (.62, .59, .53)), col(lathe([(7.2, 4.3), (7.35, 4.5), (7.55, 4.6), (7.7, 4.55)], 'any', 22, 'y', (-w / 2, 0, 0), 30), STONE)]
    t = lathe([(7.65, 4.85), (8.6, 3.85), (9.5, 2.75), (10.3, 1.5), (11.0, 0)], 'tile', 22, 'y', (-w / 2, 0, 0), 12); out.append(facet(t, lambda x, y, z: np.array(TILE['red']) * (.80 + .36 * abs(sin(int((math.atan2(z, x + w / 2) % TAU) / TAU * 22) * 3.1 + y * 2)))))
    out += [p.moved(rot('y', a) , (-w / 2 + 4.24 * sin(a), 2.6, 4.24 * cos(a))) for a in (-PI / 2, -PI / 2 - .85, -PI / 2 + .85) for p in arched(1.2, 3.8)]
    # tower
    X = 12.5; r = 3.1; out += [lit(W(bx((X, 8.8, 0), (2 * r, 19.6, 2 * r), 'any', skip=('-y', '+y'))), .85), B((X, -.1, 0), (2 * r + .3, 1.6, 2 * r + .3), 'stone', (.62, .59, .53), ('-y',))]
    out += [B((X + e * r, .95 + i * .62, f * r), (.80 if i % 2 else .55, .57, .55 if i % 2 else .80), 'any', np.array(STONE) * (.95 + .04 * (i % 3)), ('-y', '+y')) for e in (-1, 1) for f in (-1, 1) for i in range(28)] + [B((X, y, 0), (2 * r + k, t_, 2 * r + k), 'any', STONE) for y, k, t_ in ((9.7, .30, .24), (18.35, .55, .26), (18.62, .95, .30))]
    for a in (0, PI / 2, PI, -PI / 2):
        f = [p.moved(t=(0, 14.55, 0)) for p in [lit(col(extr([(-.95, 0), (.95, 0)] + [(.95 * cos(q), 2.35 + .95 * sin(q)) for q in np.linspace(0, PI, 9)], 0, .10, 'any'), STONE), .65), lit(col(extr([(-.76, .1), (.76, .1)] + [(.76 * cos(q), 2.35 + .76 * sin(q)) for q in np.linspace(0, PI, 9)], 0, .13, 'any'), (.09, .08, .075)), .7)] + [lit(col(bx((0, y, .20), (1.5 * min(1, math.sqrt(max(.05, 1 - (max(0, y - 2.35) / .8) ** 2))), .07, .20), 'any').moved(), (.45, .34, .25)), .7) for y in np.arange(.30, 3.0, .32)]]
        c = [lit(p.moved(t=(0, 12.4, .02)), .75) for p in [lathe([(0, 1.42), (.10, 1.40), (.12, 1.28), (.06, 1.24)], 'gold', 24, 'z'), col(lathe([(.06, 1.27), (.065, 0)], 'satin', 24, 'z'), (.11, .16, .30))] + [col(bx((0, 1.06, .085), (.10 if i % 3 else .15, .24, .03), 'gold'), (.95, .72, .28)).moved(Rz(i / 12 * TAU)) for i in range(12)] + [col(bx((0, .36, .11), (.10, .82, .03), 'gold'), (.95, .72, .28)).moved(Rz(-.0)), col(bx((0, .27, .13), (.13, .62, .03), 'gold'), (.95, .72, .28)).moved(Rz(-2.0))]]
        out += [p.moved(rot('y', a), (X + r * sin(a), 0, r * cos(a))) for p in f + c]
    P = [(18.75, 3.25), (18.95, 3.3), (19.35, 3.05), (19.75, 2.35), (20.1, 2.45), (21.0, 2.95), (22.1, 3.2), (23.1, 2.98), (24.0, 2.3), (24.9, 1.3), (25.7, .62), (26.1, .55), (26.3, .66), (26.5, .5), (27.6, .20), (28.4, .10), (28.4, 0)]
    dome = lathe(P, 'copper', 24, 'y', (X, 0, 0), 26); out.append(facet(dome, lambda x, y, z: np.array((.30, .52, .43)) * (.84 + .26 * abs(sin(int((math.atan2(z, x - X) % TAU) / TAU * 24) * 2.7)))))
    out += [ball((X, 28.55, 0), .30, 'gold', 10, 7), col(bx((X, 29.6, 0), (.13, 1.9, .13), 'gold'), (.95, .72, .28)), col(bx((X, 29.8, 0), (1.0, .13, .13), 'gold'), (.95, .72, .28))]
    # west door in the tower
    dr = [lit(col(extr([(-1.15, 0), (1.15, 0)] + [(1.15 * cos(q), 2.5 + 1.15 * sin(q)) for q in np.linspace(0, PI, 9)], 0, .22, 'any'), STONE), .65), lit(col(extr([(-.85, 0), (.85, 0)] + [(.85 * cos(q), 2.5 + .85 * sin(q)) for q in np.linspace(0, PI, 9)], 0, .28, 'upright'), (.34, .21, .13)), .7), lit(col(bx((0, 1.6, .29), (.05, 3.2, .02), 'any'), (.14, .09, .06)), .7), lit(col(bx((0, .1, .7), (3.0, .22, 1.4), 'any'), STONE), .7)]
    return out + [p.moved(rot('y', PI / 2), (X + r, 0, 0)) for p in dr]


def station():      # 20 x 9 with a wing 8 x 7 on the left (-X); platform side -Z, forecourt +Z
    OCH = (.86, .74, .52); w, d, h, rh = 20., 9., 7.6, 3.2; BR = (.62, .30, .21)
    def block_(w, d, h, rh, seed, over): return [(setattr(p, 'mat', 'any') or col(p, OCH)) if p.mat == 'wall' else p for p in body(w, d, h, rh)] + roofed(w, d, h, rh, seed, 'slate', over, .6, 8 if w > 10 else 6)
    out = block_(w, d, h, rh, 101, 1.0) + band(w, d, 4.25) + [p.moved(t=(-14.5, 0, .5)) for p in block_(8., 7., 4.6, 2.2, 103, .8)]
    Q = lambda X0, w, d, z0, n: [B((X0 + e * w / 2, .75 + i * .62, z0 + f * d / 2), (.75 if i % 2 else .5, .56, .5 if i % 2 else .75), 'any', np.array(BR) * (.92 + .08 * (i % 3)), ('-y', '+y')) for e in (-1, 1) for f in (-1, 1) for i in range(n)]
    out += Q(0, w, d, 0, 11) + Q(-14.5, 8., 7., .5, 6)
    aw = lambda c=BR: [p for p in arched(1.4, 2.7, c, (.12, .17, .22))[:3]] + [lit(col(bx((0, 1.75, .15), (1.4, .06, .02), 'any', skip=('-z',)), (.93, .90, .82)), .7)]
    for M, e in ((np.eye(3), 1), (rot('y', PI), -1)):
        for x in (-7.8, -4.9, 4.9, 7.8): out += [p.moved(M, (x, 1.0, e * d / 2)) for p in aw()]
        for x in (-7.8, -4.9, -1.7, 1.7, 4.9, 7.8): out += onto(win(1.1, 1.65, (.20, .38, .27), False), M, (x, 5.75, e * d / 2))
        for x in (-1.7, 0, 1.7) if e < 0 else (0,): out += [p.moved(M, (x, 0, e * d / 2)) for p in [lit(col(extr([(-.78, 0), (.78, 0)] + [(.78 * cos(q), 2.6 + .78 * sin(q)) for q in np.linspace(0, PI, 7)], 0, .10, 'any'), BR), .65), lit(col(bx((0, 1.25, .08), (1.2, 2.5, .10), 'upright', skip=('-z',)), (.24, .36, .27)), .7), lit(col(bx((0, 1.75, .14), (.8, 1.1, .02), 'pane', skip=('-z',)), (.14, .19, .24)), .7)]]
        for x in (-16.4, -12.6): out += [p.moved(M, (x, 1.2, .5 + e * 3.5)) for p in aw()[:3]]
    out += [p for e in (-1, 1) for z in (-2.2, 2.2) for p in onto(win(1.0, 1.6)[:8], rot('y', e * PI / 2), (e * w / 2, 5.75, z))] + onto(win(1.0, 1.6)[:8], rot('y', PI / 2), (w / 2, 2.0, 0)) + onto(win(1.0, 1.4)[:8], rot('y', -PI / 2), (-18.5, 2.0, .5))
    # station clock over the platform doors and on the forecourt side, cross gable
    for M, e in ((np.eye(3), 1), (rot('y', PI), -1)):
        g = [(setattr(q, 'mat', 'any') or q) for q in [lit(col(extr([(-2.6, 7.2), (2.6, 7.2), (2.6, 7.7), (0, 10.0), (-2.6, 7.7)], -3.0, .12, 'any'), OCH), .65)]] + [B((s * 1.38, -.02, -1.35), (3.6, .15, 3.4), 'tile', (.33, .36, .41)).moved(Rz(-.70 * s), (0, 10.12, 0)).moved() for s in (-1, 1)]
        ck = [lit(p.moved(t=(0, 8.35, .13)), .75) for p in [col(lathe([(0, .85), (.10, .85), (.12, .74)], 'satin', 20, 'z'), (.12, .13, .14)), col(lathe([(.10, .76), (.105, 0)], 'any', 20, 'z'), (.96, .95, .91))] + [col(bx((0, .62, .115), (.05, .14, .02), 'any', skip=('-z',)), (.08, .08, .09)).moved(Rz(i / 12 * TAU)) for i in range(12)] + [col(bx((0, .24, .13), (.06, .56, .02), 'any'), (.08, .08, .09)).moved(Rz(-1.9)), col(bx((0, .18, .14), (.08, .42, .02), 'any'), (.08, .08, .09)).moved(Rz(.9))]]
        out += [p.moved(M, (0, 0, e * d / 2)) for p in g + ck]
    return out + chim(-6.8, -.8, h + 1.4, h + rh + 1.1) + chim(6.8, .8, h + 1.4, h + rh + 1.1) + [p.moved(t=(-14.5, 0, .5)) for p in chim(1.8, -.6, 5.6, 7.7)]


# ------------------------------------------------------------------ platform and square
IRON = (.16, .28, .22)
def canopy():      # 34 along X, posts on the platform (y = 0) at z = 0, roof at 3.9 from z = -2.4 to 1.2
    o = [lit(col(bx((0, 3.98, -.6), (34, .12, 3.7), 'tile').moved(rot('x', .10)), (.40, .42, .44)), .6)]
    for x in np.linspace(-16, 16, 9): o += [lit(col(bx((x, 4.07, -.6), (.07, .08, 3.7), 'any', skip=('-y',)).moved(rot('x', .10)), (.30, .32, .34)), .7)]
    o += [lit(col(bx((0, 3.72 + (.22 if z < 0 else -.18), z), (34, .16, .14), 'satin'), IRON), .6) for z in (-2.35, 1.1)]
    v = [p for i in range(68) for p in [lit(col(extr([(-.22, .30), (-.22, -.10), (0, -.26), (.22, -.10), (.22, .30)], 0, .05, 'any'), (.90, .86, .74) if i % 2 else (.52, .20, .14)), .7).moved(t=(-16.75 + i * .5, 3.98, -2.50))]]; o.append(join(v))
    for x in np.linspace(-16, 16, 5):
        o += [col(lathe([(0, .30), (.25, .30), (.32, .19), (.9, .16), (1.0, .20), (1.06, .13), (3.1, .11), (3.2, .19), (3.32, .22), (3.42, .12), (3.9, .11)], 'satin', 10, 'y', (x, 0, 0), 30), IRON)] + [lit(col(tube([(x, 3.0, 0), (x + sx * .35, 3.62, sz * .35), (x + sx * 1.05, 3.88, sz * 1.05)], .06, 'satin', 5), IRON)) for sx, sz in ((1, 0), (-1, 0), (0, 1), (0, -1.4))]
    return o


def nameframe():      # frame for the name board, 5.6 wide, its middle at 3.2, on two posts; board surface at z = +-.05
    return [lit(col(bx((0, 3.2, 0), (5.5, 1.0, .09), 'any'), (.95, .94, .90)), .8)] + [col(bx((0, y, 0), (5.86, .12, .20), 'satin'), IRON) for y in (2.66, 3.74)] + [col(lathe([(0, .16), (.2, .15), (.25, .09), (3.9, .08), (3.95, .14), (4.08, .14), (4.2, 0)], 'satin', 8, 'y', (x, 0, 0)), IRON) for x in (-2.86, 2.86)]


def plamp():      # platform lamp with a swan neck, 4.9 high; light at x = .9
    return [col(lathe([(0, .26), (.18, .26), (.26, .15), (.9, .12), (1.0, .16), (1.06, .10), (3.9, .07), (3.95, .13), (4.08, 0)], 'satin', 8, 'y'), IRON), lit(col(tube([(0, 3.8, 0), (.05, 4.5, 0), (.35, 4.85, 0), (.75, 4.75, 0), (.9, 4.45, 0)], .05, 'satin', 5), IRON)), col(lathe([(4.02, .50), (4.08, .50), (4.25, .26), (4.42, .12), (4.5, 0)], 'satin', 12, 'y', (.9, 0, 0)), IRON), lit(ball((.9, 4.05, 0), .24, 'glow', 9, 6), .8), lit(col(tube([(0, 4.1, 0), (.45, 4.35, 0), (.45, 4.83, 0)], .03, 'satin', 4), IRON))]


def churn(): return [lathe([(0, .30), (.05, .33), (.62, .33), (.80, .22), (.92, .19), (.94, .25), (1.02, .25), (1.06, .10), (1.06, 0)], 'steel', 14, 'y', angle=30)] + [lathe([(y, .34), (y + .05, .34)], 'steel', 14, 'y') for y in (.10, .52)] + [lit(tube([(e * .20, .86, 0), (e * .36, .86, 0), (e * .36, .66, 0), (e * .31, .60, 0)], .03, 'steel', 4)) for e in (-1, 1)]


def trolley():      # luggage cart 2.6 long along X with suitcases and a parcel
    o = [col(bx((0, .62, 0), (2.5, .10, 1.2), 'plank'), (.50, .33, .19))] + [q.moved(np.eye(3), (x, .30, z)) for x in (-.8, .8) for z in (-.6, .6) for q in [col(lathe([(-.05, 0), (-.05, .28), (.05, .28), (.05, 0)], 'satin', 12, 'z'), (.15, .15, .16)), col(lathe([(-.07, 0), (-.07, .16), (.07, .16), (.07, 0)], 'satin', 10, 'z'), (.60, .16, .11))]] + [lit(col(tube([(1.2, .6, -.5), (1.45, 1.5, -.5), (1.45, 1.5, .5), (1.2, .6, .5)], .04, 'satin', 4), IRON))]
    for x, y, z, a, s, c in ((-.6, .98, 0, .1, (1.0, .62, .72), (.45, .24, .12)), (.42, .90, .1, -.15, (.85, .46, .75), (.20, .30, .42)), (.40, 1.30, .05, .25, (.75, .34, .6), (.72, .55, .34)), (-.62, 1.47, 0, .5, (.6, .36, .5), (.62, .16, .12))): o += [q.moved(rot('y', a), (x, y, z)) for q in [col(rbox((0, 0, 0), s, .06, 'any'), c)] + [lit(col(bx((k * s[0] * .28, 0, 0), (.07, s[1] + .02, s[2] + .02), 'any'), np.array(c) * .5), .7) for k in (-1, 1)]]
    return o


def bus():      # country bus of the fifties, 12 long, front +X, cream over red
    f = Field((-6.4, 6.4), (.2, 4.3), (-1.8, 1.8), .10); d = f.box((0, 2.12, 0), (5.98, 1.62, 1.48), .42); d = smax(d, f.X * .985 + (f.Y - 2.2) * .17 - 5.80, .3)
    for x in (-3.8, 3.8): d = np.maximum(d, -f.cyl_z(x, .62, .82))
    b = solid(f, d, E, 1100, hard=40, longest=12)
    for y in (1.62, 1.74, 3.36): b = split(b, lambda x, q, z: q, y)
    o = [facet(b, lambda x, y, z: (.66, .13, .10) if y < 1.62 else (.88, .86, .80) if y < 1.74 else (.93, .87, .72) if y < 3.36 else (.86, .82, .72))] + [col(bx((0, .85, 0), (11, .6, 2.5), 'any'), (.07, .07, .08))]
    for e in (-1, 1):
        s = '-z' if e > 0 else '+z'; F = tuple(k for k in N if k != '-z') + (s,)
        for i in range(7): x = -5.0 + i * 1.42; o += [col(bx((x, 2.55, e * 1.485), (1.24, 1.02, .03), 'steel', skip=(s,)), (.70, .70, .70)), col(bx((x, 2.55, e * 1.50), (1.12, .90, .03), 'pane', skip=(s,)), (.11, .16, .21)), col(bx((x - .22, 2.74, e * 1.517), (.36, .42, .01), 'pane', skip=F), (.32, .42, .52))]
        if e > 0: o += [col(bx((5.0, 2.05, 1.49), (.92, 2.1, .04), E, skip=('-z',)), (.88, .82, .68)), col(bx((5.0, 2.5, 1.515), (.66, 1.0, .02), 'pane', skip=('-z',)), (.12, .17, .22))]
        else: o += [col(bx((5.0, 2.55, -1.49), (.95, .95, .04), 'pane', skip=('+z',)), (.12, .17, .22))]
        o += [col(bx((0, 1.68, e * 1.495), (11.0, .10, .05), 'steel', skip=(s,)), (.80, .80, .81))] + [q for x in (-3.8, 3.8) for q in [p.moved(np.eye(3) if e > 0 else rot('y', PI), (x, .62, e * 1.22)) for p in [lathe([(-.2, 0), (-.2, .58), (-.12, .62), (.14, .62), (.20, .54), (.19, .40)], 'tyre', 16, 'z'), col(lathe([(.17, .41), (.22, .30), (.12, .26), (.13, .12), (.20, .10), (.21, 0)], 'steel', 14, 'z'), (.80, .78, .72))]]]
    Q = lambda p: p.moved(Rz(math.atan(.17)), (5.80, 2.62, 0)); o += [Q(col(bx((.035, 0, z), (.05, .98, 1.26), 'steel', skip=('-x',)), (.70, .70, .70))) for z in (-.68, .68)] + [Q(col(bx((.05, 0, z), (.05, .86, 1.14), 'pane', skip=('-x',)), (.11, .16, .21))) for z in (-.68, .68)] + [Q(col(bx((.082, .14, z - .16), (.01, .40, .36), 'pane', skip=('-x', '-y', '+y', '-z', '+z')), (.32, .42, .52))) for z in (-.68, .68)]
    o += [col(bx((5.66, 3.42, 0), (.12, .30, 1.5), 'any'), (.08, .08, .09)), lit(col(bx((5.73, 3.42, 0), (.02, .18, 1.2), 'any'), (.95, .85, .50)), .8), col(rbox((6.02, .72, 0), (.18, .22, 2.8), .07, 'steel'), (.8, .8, .82)), col(rbox((-6.02, .72, 0), (.18, .22, 2.8), .07, 'steel'), (.8, .8, .82)), col(bx((-5.99, 2.6, 0), (.04, .8, 1.9), 'pane'), (.11, .16, .21))]
    o += [lathe([(5.92, .24), (6.05, .22), (6.06, .17)], 'steel', 12, 'x', (0, 1.25, z)) for z in (-1.0, 1.0)] + [lit(lathe([(6.03, .18), (6.07, 0)], 'glow', 12, 'x', (0, 1.25, z)), .8) for z in (-1.0, 1.0)] + [col(bx((5.99, 1.25, 0), (.05, .06, 1.2), 'steel'), (.8, .8, .82)).moved(t=(0, k * .13, 0)) for k in (-1, 0, 1)] + [col(rbox((-1.5, 3.86, 0), (5.0, .14, 1.7), .05, E), (.80, .76, .66))]
    return o


# ------------------------------------------------------------------ railway crossing, road furniture
def xpost():      # on the right of the road, faces -X
    R_ = (.78, .12, .09); W_ = (.95, .94, .90); o = [lathe([(0, .17), (6.15, .13), (6.2, 0)], 'satin', 10, 'y')]
    o[0] = col(lathe([(0, .17), (6.15, .13), (6.2, 0)], 'satin', 10, 'y'), W_); o += [lit(col(lathe([(y, .176 - y * .0065), (y + .42, .176 - (y + .42) * .0065)], 'satin', 10, 'y'), (.08, .08, .085)), .75) for y in (.3, 1.14, 1.98, 2.82)]
    for e, xx in ((-1, -.17), (1, -.23)):
        M = rot('x', e * PI / 4); o += [q.moved(M, (xx, 5.35, 0)) for q in [lit(col(bx((0, 0, 0), (.06, .50, 3.5), 'satin'), R_), .7), lit(col(bx((0, 0, 0), (.08, .34, 2.5), 'satin'), W_), .8)]]
    o += [col(rbox((-.24, 3.7, 0), (.26, 1.05, 2.1), .10, 'satin'), (.08, .08, .085))] + [q for z in (-.55, .55) for q in [lit(col(lathe([(-.75, .33), (-.36, .33)], 'satin', 12, 'x', (0, 3.7, z), a0=0, a1=PI), (.09, .09, .10)), .6), col(lathe([(-.40, .29), (-.37, .33)], 'satin', 12, 'x', (0, 3.7, z)), (.16, .16, .17))]]
    return o + [col(rbox((-.6, .82, -1.2), (.85, 1.5, .85), .08, 'satin'), (.80, .79, .74)), col(rbox((-.6, 1.62, -1.2), (.98, .14, .98), .05, 'satin'), (.60, .60, .57)), col(bx((-1.03, .9, -1.2), (.02, .9, .55), 'satin'), (.68, .67, .63)), col(bx((-.6, .08, -1.2), (1.15, .16, 1.15), 'any'), (.55, .53, .49))]


def boom():      # half-barrier: 8.2 along -Z from its pivot, counterweights behind
    o = []; n = 9
    for i in range(n): z = -.35 - 7.85 * (i + .5) / n; o.append(col(bx((0, 0, z), (.17 - .006 * i, .26 - .010 * i, 7.85 / n), 'satin', skip=('+z',) if i else ()), (.95, .94, .90) if i % 2 else (.82, .11, .08)))
    return [join(o), col(rbox((0, 0, .30), (.22, .34, 1.5), .05, 'satin'), (.30, .31, .33)), col(rbox((0, -.10, .95), (.42, .62, .42), .06, 'satin'), (.22, .23, .24)), col(lathe([(-.26, .20), (.26, .20), (.27, 0)], 'satin', 10, 'x'), (.45, .46, .48))]


def delin():      # delineator post, 1.25 high, faces +-X
    q = [(-.11, -.055), (.11, -.055), (.11, .055), (0, .10), (-.11, .055)]; b = rbox((0, .62, 0), (.13, 1.26, .24), .04, 'satin'); return [col(bx((0, .60, 0), (.12, 1.2, .24), 'satin', skip=('-y', '+y')), (.95, .94, .90)), col(bx((0, 1.23, 0), (.12, .07, .20), 'satin', skip=('-y',)), (.95, .94, .90)), lit(col(bx((0, .95, 0), (.135, .26, .255), 'satin', skip=('-y', '+y')), (.07, .07, .075)), .8), lit(col(bx((0, .95, 0), (.15, .14, .08), 'satin', skip=('-y', '+y')), (.98, .62, .12)), .9)]


def wbeam():      # crash barrier: profile of one length along X, 2 long, traffic side +-Z; with its post
    P = [(-.19, 0), (-.13, .07), (-.06, .07), (-.01, .0), (.05, .0), (.10, .07), (.17, .07), (.23, 0)]; V, F = [], []
    for x in (-1.02, 1.02): V += [(x, .85 + a, b) for a, b in P] + [(x, .85 + a, b - .03) for a, b in P[::-1]]
    n = 16; F = [t for i in range(n) for t in ((i, (i + 1) % n, n + i), ((i + 1) % n, n + (i + 1) % n, n + i))]; p = smooth_part(V, F, 'steel', 30); c = p.V.mean(0)
    f = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]])
    if (f * (p.V[p.F].mean(1) - c)).sum() < 0: p = smooth_part(V, [t[::-1] for t in F], 'steel', 30)
    p.lit = .7; return [p, col(bx((0, .48, -.10), (.10, .98, .14), 'steel', skip=('-y',)), (.48, .49, .51))]


def cone(): return [facet(lathe([(.10, .36), (.42, .29), (.42, .30), (.68, .22), (.68, .21), (.86, .16), (.86, .165), (1.06, .11), (1.32, .055), (1.33, 0)], 'plastic', 14, 'y', angle=40), lambda x, y, z: (.95, .94, .90) if .42 < y < .68 or .86 < y < 1.06 else (.95, .34, .06)), col(rbox((0, .06, 0), (.95, .12, .95), .04, 'plastic'), (.10, .10, .11))]


def hoard():      # striped barrier board, 3.6 along X, two lamps
    o = [col(bx((0, 1.4, 0), (3.6, .70, .09), 'satin'), (.95, .94, .90))]
    for i in range(-1, 7):
        for e in (-1, 1):
            P = [(max(-1.8, min(1.8, -1.8 + i * .6 + k)), y) for k, y in ((0, 1.05), (.30, 1.05), (.65, 1.75), (.35, 1.75))]
            if P[1][0] - P[0][0] > .05 and P[2][0] - P[3][0] > .05: o.append(lit(col(extr(P, .045, .055, 'satin').moved(np.eye(3) if e > 0 else rot('y', PI)), (.82, .11, .08)), .8))
    for x in (-1.45, 1.45): o += [col(bx((x, .85, -.02), (.12, 1.7, .12), 'satin'), (.88, .87, .82)), col(rbox((x, .09, 0), (.40, .18, 1.1), .05, 'plastic'), (.16, .16, .17)), lit(col(lathe([(1.76, .10), (1.84, .19), (2.05, .20), (2.12, .12), (2.13, 0)], 'plastic', 10, 'y', (x, 0, 0)), (.96, .50, .08)), .8)]
    return o


def wheelr(x, z, r, w, c, lug=0):      # rubber wheel about Z, optional tractor lugs
    M = np.eye(3) if z > 0 else rot('y', PI); o = [lathe([(-w / 2, 0), (-w / 2, r * .9), (-w * .36, r), (w * .36, r), (w / 2, r * .9), (w * .5, r * .62), (w * .30, r * .60)], 'tyre', 18, 'z', angle=40), col(lathe([(w * .28, r * .62), (w * .44, r * .60), (w * .26, r * .50), (w * .16, r * .24), (w * .36, r * .20), (w * .40, 0)], E, 14, 'z'), c)]
    o += [lit(col(bx((0, r * .98, s * w * .20), (.13, .13, w * .46), 'tyre'), (.09, .09, .095)), .8).moved(rot('z', (i + .5 * (s > 0)) / lug * TAU)) for i in range(lug) for s in (-1, 1)]
    return [p.moved(M, (x, r, z)) for p in o]


def roller():      # road roller, drum in front (+X)
    Y = (.95, .68, .10); D = (.12, .12, .13); o = [col(rbox((-.75, 1.55, 0), (2.5, 1.0, 1.85), .16, E), Y), col(lathe([(-1.2, 0), (-1.2, .55), (-1.18, .92), (-1.1, .95), (1.1, .95), (1.18, .92), (1.2, .55), (1.2, 0)], 'steel', 26, 'z', (1.4, .95, 0)), (.55, .55, .56))]
    o += [col(bx((1.4, .95, e * 1.30), (1.15, .30, .12), E), Y) for e in (-1, 1)] + [col(lathe([(1.2, .22), (1.40, .20), (1.41, 0)], 'satin', 10, 'z').moved(np.eye(3) if e > 0 else rot('y', PI), (1.4, .95, 0)), D) for e in (-1, 1)] + [col(rbox((.62, 1.05, 0), (.65, .5, 2.72), .08, E), Y), col(rbox((-.10, 2.12, 0), (.35, .32, 1.1), .06, 'satin'), D), col(rbox((-1.05, 2.25, 0), (.65, .22, .75), .08, 'any'), D), col(rbox((-1.42, 2.60, 0), (.18, .7, .75), .07, 'any'), D), lit(col(tube([(-.15, 2.2, 0), (-.40, 2.62, 0)], .045, 'satin', 5), D))]
    o += [lit(col(tube([(.27 * cos(a), 0, .27 * sin(a)) for a in np.arange(10) / 10 * TAU], .035, 'satin', 4, closed=True), D)).moved(Rz(.55), (-.42, 2.66, 0))] + [lit(col(tube([(x, 1.9, z), (x, 3.45, z)], .06, 'satin', 6), D)) for x in (-1.85, .05) for z in (-.85, .85)] + [col(rbox((-.9, 3.52, 0), (2.3, .13, 2.05), .05, E), Y), lit(lathe([(3.58, .13), (3.78, .12), (3.84, 0)], 'glow', 8, 'y', (-.9, 0, .7)), .8)]
    return o + [q for z in (-.78, .78) for q in wheelr(-1.4, z, .80, .46, Y)] + [col(bx((-2.01, 1.5 + i * .16, 0), (.03, .07, 1.2), 'any'), D) for i in range(-1, 3)]


def tractor():      # small green farm tractor, front +X, roof at 3.3
    G = (.20, .45, .19); D = (.11, .11, .12); R_ = (.76, .18, .10); f = Field((-.6, 2.5), (.8, 2.4), (-.8, .8), .06); h = solid(f, f.box((1.05, 1.66, 0), (1.15, .46, .50), .20), E, 260, hard=45, longest=4)
    o = [col(h, G), col(rbox((.4, 1.15, 0), (3.2, .5, .75), .10, 'satin'), D), col(bx((2.21, 1.62, 0), (.04, .62, .66), 'any'), (.10, .10, .11))] + [col(bx((2.235, 1.38 + i * .12, 0), (.03, .05, .62), 'steel'), (.75, .75, .76)) for i in range(5)] + [lathe([(2.10, .14), (2.26, .14), (2.27, .10)], 'steel', 10, 'x', (0, 1.72, z)) for z in (-.56, .56)] + [lit(lathe([(2.24, .11), (2.28, 0)], 'glow', 10, 'x', (0, 1.72, z)), .8) for z in (-.56, .56)]
    o += [col(bx((.95, 1.72 + k * .14, e * .505), (1.1, .05, .02), 'any'), (.08, .16, .08)) for e in (-1, 1) for k in (-1, 0, 1)] + [lit(col(tube([(1.45, 2.0, .28), (1.45, 3.1, .28), (1.38, 3.25, .28)], .07, 'satin', 7), D)), col(lathe([(2.3, .12), (2.8, .12)], 'satin', 8, 'y', (1.45, 0, .28)), (.30, .30, .31))]
    a = np.linspace(-.15, PI * .78, 9)
    for e in (-1, 1): o += [lit(col(sheet(np.array([[(-1.0 + 1.15 * cos(t), 1.0 + 1.15 * sin(t), e * z) for z in (.62, 1.32)] for t in a]), E), G), .6)] if False else [lit(col(bx((0, 1.17, e * .98), (.52, .07, .72), E), G), .6).moved(Rz(t - PI / 2), (-1.0, 1.0, 0)) for t in np.linspace(.15, PI * .85, 6)]
    o += [col(rbox((-1.0, 1.72, 0), (.6, .14, .66), .06, 'any'), D), col(rbox((-1.32, 2.0, 0), (.14, .55, .66), .06, 'any'), D), lit(col(tube([(-.05, 2.05, 0), (-.38, 2.35, 0)], .04, 'satin', 5), D)), lit(col(tube([(.26 * cos(t), 0, .26 * sin(t)) for t in np.arange(10) / 10 * TAU], .03, 'satin', 4, closed=True), D)).moved(Rz(.75), (-.40, 2.38, 0))]
    o += [lit(col(tube([(x, 1.5, z), (x, 3.22, z)], .055, 'satin', 5), G)) for x in (-1.75, -.10) for z in (-.68, .68)] + [col(rbox((-.95, 3.27, 0), (2.0, .12, 1.7), .05, E), (.88, .86, .78))]
    return o + [q for z in (-1.0, 1.0) for q in wheelr(-1.0, z, 1.0, .50, R_, 14)] + [q for z in (-.82, .82) for q in wheelr(1.6, z, .60, .34, R_)] + [lit(col(tube([(-1.7, .8, 0), (-2.25, .75, 0)], .06, 'satin', 5), D))]


def tower():      # race control hut, 5 x 4, 6.3 high, window front +Z, balcony round the upper floor
    W_ = (.95, .93, .88); R_ = (.76, .10, .09); o = [col(bx((0, 1.7, 0), (5, 3.4, 4), 'any', skip=('-y',)), W_), col(bx((0, 4.75, 0), (4.4, 2.3, 3.4), 'any'), W_), B((0, .2, 0), (5.12, .7, 4.12), 'stone', (.62, .59, .53), ('-y',))]
    o += [col(bx((0, 3.52, 0), (5.9, .20, 4.9), 'any'), (.42, .43, .45)), col(bx((0, 6.08, 0), (5.5, .22, 4.5), 'satin'), R_), col(bx((0, 6.24, 0), (5.2, .12, 4.2), 'satin'), (.40, .41, .43)), col(bx((0, 2.95, 2.03), (5.02, .40, .06), 'satin'), R_)]
    o += [p for i in range(4) for p in [lit(col(bx((-1.5 + i * 1.0, 4.98, 1.72), (.90, 1.15, .06), 'pane', skip=('-z',)), (.12, .18, .24)), .7), lit(col(bx((-1.68 + i * 1.0, 5.2, 1.755), (.30, .45, .01), 'pane', skip=N), (.34, .45, .56)), .7)]] + [lit(col(bx((0, 4.98, 1.74), (4.1, .07, .05), 'any'), W_), .7)] + [p for e in (-1, 1) for p in onto(win(1.6, 1.1)[:8], rot('y', e * PI / 2), (e * 2.2, 4.98, 0))]
    o += onto(door(-1.3, 0, (.36, .22, .14), 1.15, 2.3), np.eye(3), (0, 0, 2.0)) + onto(win(1.4, 1.2, None, True, 1), np.eye(3), (1.1, 1.75, 2.0)) + onto(win(1.0, 1.2)[:8], rot('y', PI), (0, 1.8, -2.0)) + [p for e in (-1, 1) for p in onto(win(1.0, 1.2)[:8], rot('y', e * PI / 2), (e * 2.5, 1.8, 0))]
    y = 4.45; o += [lit(col(tube([(x, 3.6, z), (x, y, z)], .04, 'satin', 4, caps=False), (.90, .90, .88))) for x, z in [(x, 2.35) for x in np.linspace(-2.85, 2.85, 6)] + [(e * 2.85, z) for e in (-1, 1) for z in (-2.3, -.8, .8)]] + [lit(col(tube([(-2.85, q, -2.3), (-2.85, q, 2.35), (2.85, q, 2.35), (2.85, q, -2.3)], .04, 'satin', 4), (.90, .90, .88))) for q in (4.0, y)]
    return o + [lit(col(tube([(-1.9, 6.2, -1.2), (-1.9, 8.6, -1.2)], .05, 'satin', 5), (.7, .7, .72)))] + [lit(col(tube([(-2.4, h_, -1.2), (-1.4, h_, -1.2)], .03, 'satin', 4), (.7, .7, .72))) for h_ in (7.6, 8.0, 8.4)] + [q for e in (-1, 1) for q in [col(lathe([(0, .10), (.35, .12), (.75, .34), (.78, .34)], 'satin', 10, 'z', angle=30).moved(rot('y', e * .5), (e * 1.6, 6.45, 1.6)), (.82, .82, .80))]]


# ------------------------------------------------------------------ nature
def fir(seed, tiers=7, m=8, R=2.3):      # 10 high: skirts with drooping points, few triangles, there are hundreds; colour from the instance
    rg = np.random.default_rng(seed); V, F, Q, C = [], [], [], []
    for k in range(tiers):
        t = k / tiers; r = R * (1 - t) ** .85 + .22; y = 1.0 + 8.3 * t; top = min(10.0, y + 3.1 * (1 - t * .45)); a0 = rg.uniform(0, TAU); n = max(5, m - (k > 3) - (k > 5)); o = len(V); V.append((0, top, 0)); C.append(.62); Q.append((0, 1, 0))
        for i in range(2 * n): a = a0 + i / (2 * n) * TAU; tip = i % 2 == 0; q = r * (rg.uniform(.88, 1.12) if tip else .60); V.append((q * cos(a), y - (.28 if tip else -.42) * (1 - t * .5), q * sin(a))); C.append((.98 + .16 * t) if tip else .50); l = np.array((cos(a), .85, sin(a))); Q.append(l / np.linalg.norm(l))
        F += [(o, o + 1 + (i + 1) % (2 * n), o + 1 + i) for i in range(2 * n)]
    V, F, Q, C = np.array(V), np.array(F), np.array(Q), np.array(C); p = Part(V, F, Q[F], 'needle'); p.C = np.clip(C[F][..., None] * np.array((1, 1, 1.)), 0, 1); p.lit = .6
    return [p, lit(col(lathe([(-.5, .30), (2.2, .20)], 'bark', 5, 'y'), (.29, .21, .15)), .6)]


def poplar(seed):      # 10 high, slim
    rg = np.random.default_rng(seed); L = [((rg.uniform(-.1, .1), 1.9 + i * 1.45, rg.uniform(-.1, .1)), (1.0, 1.25, 1.25, 1.05, .8, .5)[i]) for i in range(6)]; P, Nn = [], []
    while len(P) < 78:
        q, r = L[rg.integers(6)]; m = rg.normal(size=3); m /= np.linalg.norm(m); p = np.array(q) + m * r * (1, 1.2, 1)
        if any(np.linalg.norm((p - np.array(u)) / (1, 1.2, 1)) < s * .9 for u, s in L if u is not q): continue
        P.append(p); Nn.append(m)
    return [join([col(ball(q, r * .88, 'foliage', 6, 4, (1, 1.2, 1)), (.42, .48, .36)) for q, r in L]), crown(P, Nn, .55, TONES, rg), lit(tube([(0, -.4, 0), (0, 1.6, 0)], [.28, .2], 'bark', 5, caps=False))]


def cow(graze):      # 3.2 long along +X, 2.1 high; coat in the instance's colour
    f = Field((-1.75, 2.75), (0, 2.6), (-.85, .85), .055); d = f.box((-.10, 1.42, 0), (1.12, .42, .40), .34); d = smin(d, f.ball((-.15, 1.24, 0), 1.0, (.98, .52, .56)), .18); d = smin(d, f.ball((-1.02, 1.55, 0), .42, (.8, .9, 1)), .12)
    H = np.array((2.05, .42, 0)) if graze else np.array((1.92, 2.02, 0)); d = smin(d, chain(f, [(.85, 1.60, 0), (1.45, 1.10, 0) if graze else (1.40, 1.85, 0), tuple(H - (.2, -.2 if graze else 0, 0))], [.40, .29, .21]) if False else cap(f, (.85, 1.55, 0), tuple(H - ((.18, -.24, 0) if graze else (.25, 0, 0))), .40, .22), .16)
    a = -1.15 if graze else -.55; t = H + .42 * np.array((cos(a), sin(a), 0)); d = smin(d, cap(f, tuple(H), tuple(t), .22, .145), .07)
    for x, z in ((-.98, .27), (-.98, -.27), (.78, .27), (.78, -.27)): k = .10 * (1 if z > 0 else -1); d = smin(d, cap(f, (x, 1.25, z), (x + k, .62, z), .20, .10), .10); d = smin(d, cap(f, (x + k, .62, z), (x + k, .06, z), .09, .085), .05)
    d = smin(d, f.ball((-.72, .92, 0), .22, (1, .8, 1)), .06); b = solid(f, d, 'tint', 620, sym=False, longest=.8)
    b = paint(b, (1, 1, 1), [(lambda x, y, z: .11 - y, (.16, .14, .13)), (lambda x, y, z: .17 - np.hypot(x - t[0], y - t[1]), (1.6, 1.3, 1.1)), (lambda x, y, z: .19 - np.sqrt((x + .72) ** 2 + (y - .80) ** 2 + z ** 2), (1.7, 1.2, 1.05))])
    b.C = np.clip(b.C, 0, 1.); o = [b, col(lit(tube([(-1.28, 1.72, 0), (-1.46, 1.35, .03), (-1.42, .72, .06)], [.055, .035, .03], 'tint', 4)), (.8, .75, .7)), col(ball((-1.42, .62, .06), .09, 'any', 5, 3, (.8, 1.5, .8)), (.16, .11, .08))]
    for e in (-1, 1): p = H + (-.02, .17, e * .15); o += [lit(col(tube([p, p + (.02, .16, e * .17), p + (.10, .30, e * .15)], [.045, .035, .008], 'any', 5), (.90, .86, .76))), lit(ball(tuple(H + (-.06, .06, e * .33)), .13, 'tint', 5, 3, (.55, .5, 1.1)))]
    return o + [lit(col(ball(tuple(H + (.17 * cos(a) + .06, .05, e * .195)), .03, 'any', 4, 2), (.03, .02, .02)), .9) for e in (-1, 1)] + ([lathe([(-.17, .10), (-.02, .06), (0, 0)], 'brass', 7, 'y', tuple(H + (-.42, -.38, 0))), lit(col(lathe([(-.03, .30), (.03, .30)], 'any', 10, 'x').moved(Rz(.75), tuple(H + (-.36, -.16, 0))), (.48, .16, .10)), .7)] if not graze else [])


def bale():      # round bale along X, r 1.35, 1.5 long, straw wound in a spiral
    rg = np.random.default_rng(4); n = 26; S = (.86, .70, .36); b = lathe([(-.75, 0), (-.74, 1.18), (-.66, 1.32), (-.3, 1.36), (.3, 1.36), (.66, 1.32), (.74, 1.18), (.75, 0)], 'straw', n, 'x', angle=40); b = facet(b, lambda x, y, z: np.array(S) * (.80 + .30 * abs(sin(int((math.atan2(z, y) % TAU) / TAU * n) * 2.9 + int(x * 5))))); o = [b]
    for e in (-1, 1): o += [lit(col(tube([(e * .755, (.12 + .165 * t / TAU) * cos(t), (.12 + .165 * t / TAU) * sin(t)) for t in np.linspace(0, TAU * 6.4, 70)], .035, 'straw', 3, caps=False), (.62, .46, .20)), .7)]
    o += [lit(col(lathe([(x - .02, 1.372), (x + .02, 1.372)], 'any', n, 'x'), (.93, .90, .78)), .8) for x in (-.45, 0, .45)]
    for i in range(26): a, x = rg.uniform(0, TAU), rg.uniform(-.7, .7); q = np.array((x, 1.33 * cos(a), 1.33 * sin(a))); v = np.array((rg.uniform(-.2, .2), -sin(a) * .22 + cos(a) * .07, cos(a) * .22 + sin(a) * .07)); o.append(lit(col(tube([q, q + v], .02, 'straw', 3, caps=False), (.95, .82, .48)), .9))
    return o


def corn(seed):      # tuft of ripe corn, 1.1 high; colour from the instance
    rg = np.random.default_rng(seed); o = []
    for i in range(4): a = i * 1.7 + rg.uniform(0, 1); r = rg.uniform(.10, .32); x, z = r * cos(a), r * sin(a); l = rg.uniform(.85, 1.1); q = (x * 1.5, l * .78, z * 1.5); o += [lit(col(tube([(x, 0, z), q], .035, 'tint', 3, caps=False), (.70, .72, .55)), .7), lit(col(lathe([(-.17, 0), (-.05, .075), (.12, .055), (.26, 0)], 'tint', 4, 'y'), (1, 1, 1)), .8).moved(align(np.array((x * 1.2, 1, z * 1.2)) / np.linalg.norm((x * 1.2, 1, z * 1.2))) @ rot('y', a) if False else rot('z', -x * 1.2) @ rot('x', z * 1.2), q)]
    return [join([p for p in o])]


def stone_(seed): return importlib.import_module('mars').rock(seed, 60, .16) if False else [col(p, (1, 1, 1)) if False else p for p in importlib.import_module('pass').block(seed, 64)]


def fence():      # pasture fence, one field of 2.5 along X with its post at x = -1.25
    c = (.44, .33, .23); return [lit(col(lathe([(0, .13), (1.45, .12), (1.60, 0)], 'any', 7, 'y', (-1.25, 0, 0), 30), c), .6)] + [lit(col(bx((0, y, .10), (2.62, .17, .07), 'plank').moved(Rz(s)), np.array(c) * k), .7) for y, s, k in ((.68, .012, 1.15), (1.28, -.010, 1.05))]


def grave(k):      # headstone faces +Z / stone cross, 1.1 to 1.5 high, colour from the instance
    if k == 0: return [lit(extr([(-.5, 0), (.5, 0)] + [(.5 * cos(a), .75 + .42 * sin(a)) for a in np.linspace(0, PI, 7)], -.13, .13, 'tint'), .6), col(bx((0, .06, 0), (1.25, .14, .5), 'tint'), (.8, .8, .8)), lit(col(bx((0, .72, .135), (.6, .36, .01), 'tint', skip=N), (.45, .45, .45)), .8), lit(col(ball((.25, .20, .30), .20, 'petal', 6, 3), (.80, .15, .22)), .7), lit(col(ball((-.22, .18, .30), .20, 'petal', 6, 3), (.25, .45, .18)), .7)]
    return [bx((0, .85, 0), (.24, 1.5, .20), 'tint'), bx((0, 1.12, 0), (.85, .24, .20), 'tint'), col(bx((0, .12, 0), (.8, .26, .55), 'tint'), (.8, .8, .8)), lit(col(ball((0, .28, .33), .22, 'petal', 6, 3, (1.5, .8, .8)), (.90, .82, .30)), .7)]


def boat():      # rowing boat 5.4 long along X, gunwale at .75, with an angler and his rod
    n, m = 13, 7; X = np.linspace(-1, 1, n); G = lambda s: np.array([[(2.7 * x, (.78 + .22 * x * x) * (1 - abs(cos(a)) ** 2.2 * 0) * 1 - (.78 + .1 * x * x) * sin(a) * (1 - .55 * abs(x) ** 4), s * 1.05 * (1 - abs(x) ** 2.6 * .97) * cos(a)) for a in np.linspace(0, PI, m)] for x in X])
    c = (.55, .31, .17); q = grid_part(G(1), 'plank', 40); f = np.cross(q.V[q.F[:, 1]] - q.V[q.F[:, 0]], q.V[q.F[:, 2]] - q.V[q.F[:, 0]]); g = (f * (q.V[q.F].mean(1) - [0, .8, 0])).sum()
    if g < 0: q = grid_part(G(1), 'plank', 40, True)
    i = Part(q.V * [.96, 1, .92] + [0, .05, 0], q.F[:, ::-1], -q.N[:, ::-1], 'plank'); o = [lit(col(q, c), .6), lit(col(i, (.66, .45, .28)), .5)] + [lit(col(tube([(2.7 * x, .80 + .22 * x * x, s * 1.05 * (1 - abs(x) ** 2.6 * .97)) for x in X], .06, 'plank', 4), (.36, .20, .11)), .7) for s in (-1, 1)] + [lit(col(bx((x, .56, 0), (.42, .07, w), 'plank'), (.72, .52, .33)), .7) for x, w in ((-1.25, 1.55), (.35, 1.85))]
    for p in folk(2, True):
        p = p.moved(rot('y', 2.2), (.35, .06, 0))
        if p.mat == 'tint': p.mat = 'any'; p = col(p, (.24, .42, .30))
        o.append(p)
    return o + [lit(col(tube([(.6, 1.1, -.3), (1.6, 2.2, -1.5), (2.4, 2.6, -2.6)], [.04, .025, .012], 'any', 4), (.35, .22, .12))), lit(col(tube([(-1.9, .95, 1.2), (.9, .85, .85)], .04, 'any', 4), (.72, .52, .33))), lit(col(tube([(-1.9, .95, -1.2), (.9, .85, -.85)], .04, 'any', 4), (.72, .52, .33)))]


# ------------------------------------------------------------------ the operator's corner
def panel():      # wooden desk 26 x 11, sloping top (tilt .16, its middle at y = 2.6), levers along the front; the track diagram comes from the game
    c = (.50, .32, .19); T = lambda p, x, z: p.moved(rot('x', .16), (x, 2.76 - z * math.tan(.16), z)); o = [col(rbox((0, 1.0, 0), (26, 2.0, 11), .18, 'plank'), c), lit(col(rbox((0, 0, 0), (25.7, .40, 10.6), .12, 'plank').moved(rot('x', .16), (0, 2.52, 0)), np.array(c) * 1.12), .8)]
    for i in range(6):
        x = -9.87 + i * 1.906; o += [T(q, x, 3.95) for q in [col(rbox((0, .06, 0), (1.15, .16, 1.55), .05, 'plastic'), (.13, .13, .14)), lit(col(tube([(0, .1, 0), (0, .75, (.30, -.30)[i % 2])], .10, 'steel', 7), (.8, .8, .82))), col(ball((0, .88, (.36, -.36)[i % 2]), .24, 'plastic', 9, 6), ((.80, .13, .09), (.92, .68, .12), (.14, .42, .22))[i // 2])]]
    for i in range(5): o += [T(q, 2.6 + i * 1.5, 3.95) for q in [lathe([(.0, .42), (.12, .40), (.14, .30)], 'steel', 12, 'y'), lit(col(ball((0, .10, 0), .30, 'plastic', 9, 5), ((.90, .16, .10), (.20, .62, .25))[i % 2]), .8)]]
    return o + [lit(col(tube([(-12.6, 1.2, -4.8), (-13.6, .4, -5.2), (-15.0, .15, -4.4), (-16.0, .5, -3.4)], .16, 'plastic', 7), k)).moved(t=(0, 0, dz)) for k, dz in (((.75, .13, .09), 0), ((.10, .10, .11), .5))] + [col(ball((x, .1, z), .5, 'plastic', 8, 4, (1, .5, 1)), (.1, .1, .1)) for x in (-12, 12) for z in (-4.6, 4.6)]


def trafo():      # transformer 9 x 7, 4.2 high, with a dial; front +Z slopes, pointer comes with it
    BL_ = (.13, .26, .50); f = Field((-4.8, 4.8), (-.1, 4.6), (-3.8, 3.8), .14); d = f.box((0, 2.1, 0), (4.5, 2.1, 3.5), .5); d = smax(d, (f.Y - 3.3) * .86 + (f.Z - 2.9) * .5 - .55, .2); o = [col(solid(f, d, 'plastic', 500, hard=45, longest=9), BL_)]
    o += [col(lathe([(4.18, 2.95), (4.26, 2.95), (4.27, 0)], 'any', 32, 'y', (0, 0, -.5)), (.90, .90, .87))] + [lit(col(bx((0, 4.285, -2.55), (.13 if i % 3 else .24, .02, .42), 'any', skip=('-y',)), (.80, .12, .09) if i == 0 else (.10, .10, .11)), .9).moved(t=(0, 0, .5)).moved(rot('y', -i * .42 + PI * 1.0 + 0), (0, 0, -.5)) for i in range(-6, 7)]
    k = lathe([(4.26, 2.05), (4.45, 2.05), (4.7, 1.9), (5.5, 1.75), (5.62, 1.6), (5.6, 0)], 'plastic', 28, 'y', (0, 0, -.5), 35); o += [col(k, (.09, .09, .095))] + [lit(col(bx((1.80 * cos(a), 5.0, 1.80 * sin(a) - .5), (.16, .75, .16), 'plastic').moved(), (.07, .07, .075)), .8) for a in np.arange(16) / 16 * TAU] + [lit(col(rbox((0, 5.66, .55), (.26, .08, 1.6), .03, 'plastic'), (.95, .94, .90)).moved(t=(0, 0, -.5)), .9)]
    o += [col(bx((x, 1.0 + i * .30, 3.51), (2.2, .12, .02), 'any', skip=('-z',)), (.05, .10, .20)) for x in (-2.6, 2.6) for i in range(3)] + [lathe([(3.5, .30), (3.75, .28), (3.76, 0)], 'plastic', 10, 'z', (x, 2.4, 0)) for x in ()] + [q for x, c in ((-.6, (.80, .13, .09)), (.6, (.10, .10, .11))) for q in [col(lathe([(3.4, .32), (3.7, .32), (3.72, .20), (4.1, .18), (4.12, 0)], 'plastic', 10, 'z', (x, 1.2, 0)), c)]]
    return o + [lit(col(tube([(-3.5, .8, -3.4), (-4.2, .4, -4.6), (-6.0, .2, -5.0), (-8.5, .2, -4.2)], .20, 'plastic', 7), (.09, .09, .1)))] + [col(ball((x, .05, z), .55, 'plastic', 8, 4, (1, .5, 1)), (.09, .09, .1)) for x in (-3.6, 3.6) for z in (-2.7, 2.7)]


def mug():      # r 4.6, 9.6 high, handle +X, coffee at 8.2; the printed band (r 4.63, 3 to 7) comes from the game
    c = (.75, .22, .13); o = [col(lathe([(0, 3.7), (.10, 4.05), (.45, 4.35), (1.3, 4.58), (9.2, 4.6), (9.5, 4.55), (9.62, 4.40), (9.5, 4.24), (9.2, 4.18), (2.0, 4.12)], 'glaze', 40, 'y', angle=30), c), lathe([(8.22, 4.17), (8.20, 3.9), (8.17, 0)], 'coffee', 32, 'y'), col(lathe([(8.24, 4.16), (8.22, 3.86)], 'coffee', 32, 'y'), (.42, .24, .12))]
    f = Field((3.6, 8.6), (1.2, 8.8), (-.9, .9), .16); d = np.minimum.reduce([cap(f, a, b, .55, .55) for a, b in zip(*(lambda P: (P[:-1], P[1:]))([(4.4 + 2.9 * sin(t), 5.0 + 2.7 * cos(t), 0) for t in np.linspace(.12, PI - .12, 9)]))]); return o + [col(solid(f, d, 'glaze', 420, longest=2), c)]


def locobox():      # card box 20 x 5.4, 4.4 high, lid with a lip; labels come from the game
    return [col(rbox((0, 1.7, 0), (19.7, 3.4, 5.1), .08, 'paper'), (.80, .72, .56)), col(rbox((0, 3.3, 0), (20, 2.2, 5.4), .10, 'paper'), (.90, .84, .70)), lit(col(bx((0, 2.6, 2.71), (19.6, .30, .02), 'any', skip=('-z',)), (.12, .23, .42)), .8), lit(col(bx((0, 2.6, -2.71), (19.6, .30, .02), 'any', skip=('+z',)), (.12, .23, .42)), .8)]


def tweezers():      # 11 long along X, joined at -5.5, lying on the board
    o = []
    for e in (-1, 1): o += [lit(col(extr([(-.20, -.045), (.20, -.045), (.20, .045), (-.20, .045)], 0, l, 'steel').moved(rot('y', PI / 2 - e * a), t), (.80, .81, .83)), .7) for l, a, t in ((4.2, .13, (-5.5, .24, e * .05)), (4.4, .02, (-1.36, .24, e * .58)))] + [lit(col(tube([(2.9, .24, e * .66), (4.6, .24, e * .36), (5.5, .20, e * .10)], [.16, .10, .03], 'steel', 6), (.80, .81, .83)), .7)] + [lit(col(bx((-.4 + i * .22, .46, e * .56), (.09, .03, .12), 'steel'), (.5, .5, .52)), .8) for i in range(7)]
    return o + [col(rbox((-5.3, .26, 0), (.9, .42, .26), .05, 'steel'), (.80, .81, .83))]


def girder():      # plate girder bridge side, 13 along X, top at 1.2, stiffeners on both faces
    G = (.24, .31, .27); return [lit(col(bx((0, .35, 0), (13, 1.5, .12), 'satin'), G), .7)] + [col(bx((0, y, 0), (13, .13, .62), 'satin'), np.array(G) * 1.12) for y in (1.12, -.40)] + [lit(col(bx((x, .36, 0), (.10, 1.42, .50), 'satin', skip=('-y', '+y')), np.array(G) * 1.1), .7) for x in np.arange(-6.4, 6.5, 1.28)] + [lit(col(ball((x, 1.2, e * .22), .05, 'satin', 4, 2, lo=0), np.array(G) * 1.4), .8) for x in np.arange(-6.2, 6.3, .64) for e in (-1, 1)]


def cutwater(): return [facet(bx((0, 0, 0), (2.4, 6, 2.4), 'stone').moved(rot('y', PI / 4)), lambda x, y, z: (.70, .66, .58)), col(lathe([(2.9, 1.95), (3.15, 1.95), (3.9, 0)], 'stone', 4, 'y', angle=20).moved(rot('y', 0)), (.78, .74, .66))]


def ring(a, b, spring, n, w=.75, depth=.34, w1=None):      # arch stones round an elliptic opening (half width a, height b above the springing), facing +Z
    o = []; q = lambda t, k: ((a + k) * cos(t), spring + (b + k) * sin(t))
    for i in range(n):
        t0, t1 = PI * i / n + .008, PI * (i + 1) / n - .008; key = i == n // 2; k = w * (1.25 if key else 1.12 if i % 2 else 1); P = [q(t0, -.06), q(t0, k), q(t1, k), q(t1, -.06)]; o.append(lit(col(extr(P, -.3, depth * (1.5 if key else 1), 'stone'), np.array((.78, .74, .65)) * (.86 + .22 * abs(sin(i * 2.7)))), .65))
    return o


def portal():      # stone front of the road tunnel: arch stones, quoined piers, cornice; outer face +Z, opening 16.2 wide
    o = ring(8.1, 3.6, 5.6, 25, .85, .40); S = np.array((.78, .74, .65))
    for e in (-1, 1):
        o += [lit(col(bx((e * (8.57 + (.16 if i % 2 else 0)), .55 + i * 1.0, .02), (1.0 + (.32 if i % 2 else 0), .94, .66), 'stone', skip=('-z',)), S * (.88 + .16 * abs(sin(i * 1.9 + e)))), .65) for i in range(5)] + [lit(col(bx((e * 12.9, 5.6, .12), (2.0, 12.6, .9), 'stone', skip=('-z', '-y')), S * .92), .65), lit(col(bx((e * 12.9, 11.95, .12), (2.5, .5, 1.3), 'stone', skip=('-z',)), S * 1.08), .65), lit(col(bx((e * 12.9, .4, .16), (2.4, 1.2, 1.2), 'stone', skip=('-z', '-y')), S * .84), .65), ball((e * 12.9, 12.85, .1), .72, 'stone', 12, 8)]
    return o + [lit(col(bx((0, 12.35, .1), (23.4, .42, 1.1), 'stone', skip=('-z',)), S * 1.06), .65), lit(col(bx((0, 11.95, 0), (23.4, .24, .6), 'stone', skip=('-z',)), S * .9), .65)] + [lit(col(bx((x, 11.62, .05), (.42, .46, .5), 'stone', skip=('-z',)), S), .65) for x in np.arange(-10.4, 10.5, 1.3) if abs(x) > 2.2] + [lit(col(rbox((0, 10.86, .02), (3.7, 1.36, .74), .08, 'stone'), S * 1.05), .65)]


def varch(): return ring(4.13, 4.13, 0, 15, .62, .26)      # arch stones of the viaduct


PROPS = {'portal': portal, 'varch': varch, 'loco': loco, 'coach': coach, 'van': van, 'timber': timber, 'half1': lambda: half(0), 'half2': lambda: half(1), 'rend1': lambda: rend(0), 'rend2': lambda: rend(1), 'rend3': lambda: rend(2), 'chalet1': lambda: chalet(9., 7., 7.2, 2.6, 1.4, 0), 'chalet2': lambda: chalet(14., 10.5, 7.4, 2.9, 1.7, 1), 'barn1': lambda: barn(17., 11., 6.4, 4., 0), 'barn2': lambda: barn(8., 6., 4.2, 2.4, 1),
         'church': church, 'station': station, 'canopy': canopy, 'nameframe': nameframe, 'plamp': plamp, 'churn': churn, 'trolley': trolley, 'bench': grund.bench, 'planter': grund.planter, 'bus': bus, 'xpost': xpost, 'boom': boom, 'delin': delin, 'wbeam': wbeam, 'cone': cone, 'hoard': hoard, 'roller': roller, 'tractor': tractor, 'tower': tower,
         'fir1': lambda: fir(1), 'fir2': lambda: fir(2, 6, 9, 2.5), 'fir3': lambda: fir(3, 8, 7, 2.1), 'tree1': lambda: grund.tree(1, 78, .95, 1.9, 4, 5), 'tree2': lambda: grund.tree(2, 78, .95, 1.8, 5, 5), 'poplar': lambda: poplar(3), 'bush1': lambda: grund.bush(1), 'bush2': lambda: grund.bush(2), 'cow1': lambda: cow(False), 'cow2': lambda: cow(True), 'bale': bale, 'corn1': lambda: corn(1), 'corn2': lambda: corn(2),
         'stone1': lambda: stone_(1), 'stone2': lambda: stone_(2), 'stone3': lambda: stone_(3), 'fence': fence, 'grave1': lambda: grave(0), 'grave2': lambda: grave(1), 'boat': boat, **{f'folk{k + 1}': (lambda k=k: folk(k)) for k in range(5)}, 'panel': panel, 'trafo': trafo, 'mug': mug, 'locobox': locobox, 'tweezers': tweezers, 'girder': girder, 'cutwater': cutwater}
