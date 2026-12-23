"""Workbench Rally: tools and materials on a workbench. In table units (about 1 cm). Long things lie along X, foot at y = 0 unless noted; labels with writing come from the game."""
from vh_lib import *
from garden import lay, step, wob, sheet, join, split, paint, align
from gingerbread import col, facet, bx
from toybox import cap, chain, extr
from fouer import lit
cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 35 wood along X, 36 wood upright, 39 cork)
MAT.update(any=((1, 1, 1), .72, 0, 0, 0), plastic=((1, 1, 1), .42, 0, .30, 0), dyed=((1, 1, 1), .40, 0, .35, 1), dyedm=((1, 1, 1), .62, 0, 0, 1), chrome=((.86, .88, .91), .18, .78, 0, 0), steel=((.72, .74, .77), .34, .70, 0, 0), iron=((.33, .34, .37), .46, .60, 0, 0), brass=((.88, .68, .30), .30, .75, 0, 0), zinc=((.80, .82, .85), .32, .65, 0, 0),
           rubber=((.075, .075, .082), .78, 0, 0, 0), blue=((.09, .27, .56), .34, .15, .7, 0), red=((.66, .11, .08), .34, .15, .7, 0), orange=((.82, .33, .07), .40, .1, .6, 0), wood=((.88, .68, .42), .62, 0, .15, 35), woodup=((.88, .68, .42), .7, 0, 0, 36), dark=((.55, .29, .13), .36, 0, .5, 35), hick=((.86, .62, .34), .42, 0, .4, 35), wet=((.06, .60, .58), .10, 0, 1, 0), wetred=((.68, .13, .09), .12, 0, 1, 0), card=((.74, .56, .36), .92, 0, 0, 0), corky=((.66, .47, .29), .95, 0, 0, 29), cloth=((.72, .16, .13), .95, 0, 0, 0), black=((.02, .02, .022), .7, 0, 0, 0), glaze=((1, 1, 1), .16, 0, .9, 0), coffee=((.13, .055, .02), .06, 0, .9, 0), dust=((.93, .80, .58), 1, 0, 0, 0))
YEL, TEAL, BLACK, REDP, CREAM = (.95, .74, .08), (.05, .47, .44), (.07, .07, .078), (.78, .15, .11), (.93, .89, .80)
E = lambda f, c, s: (np.sqrt(((f.X - c[0]) / s[0]) ** 2 + ((f.Y - c[1]) / s[1]) ** 2 + ((f.Z - c[2]) / s[2]) ** 2) - 1) * min(s)
flat = lambda f, d2, y, t, r=.12: smax(d2, np.abs(f.Y - y) - t, r)      # outline in the plan with thickness
UP = np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], float)      # hanging on the wall: +X upwards, +Y towards the player
DOWN = np.array([[0, 0, -1], [-1, 0, 0], [0, 1, 0]], float)      # the same with +X downwards
def at(ps, x=0., y=0., z=0., ry=0., s=1.): return [p.moved(rot('y', ry) * s, (x, y, z)) for p in ps]
def thread(a, b, r, mat, axis='x', c=(0, 0, 0), n=10, pitch=.42):      # screw thread as a row of ridges
    k = max(2, int((b - a) / pitch)); P = [(a, 0)]
    for i in range(k): P += [(a + (b - a) * i / k, r * .84), (a + (b - a) * (i + .5) / k, r)]
    return lathe(P + [(b, r * .84), (b, 0)], mat, n, axis, c, 25)
def cup(h, R, ri, d, mat, n=20, axis='y', c=(0, 0, 0), b=.08): return lathe([(0, 0), (0, R - b), (b, R), (h - b, R), (h, R - b), (h, ri), (h - d, ri), (h - d, 0)], mat, n, axis, c)
def hexring(rows, mat, n=24):      # rows (height, radius, 1 = hexagon, 0 = round), once round the section
    t = np.linspace(0, TAU, n + 1); k = cos(PI / 6) / np.cos((t % (PI / 3)) - PI / 6); return grid_part([np.stack([r * (k if hx else 1) * np.sin(t), np.full(n + 1, h), r * (k if hx else 1) * np.cos(t)], 1) for h, r, hx in rows], mat, 30)


# ------------------------------------------------------------------ small iron ware
def nut():      # centre at y = 0, 3.7 across the corners
    return [hexring([(-.75, 1.05, 0), (-.75, 1.62, 0), (-.58, 1.88, 1), (.58, 1.88, 1), (.75, 1.62, 0), (.75, 1.05, 0), (.6, .92, 0), (.3, 1.02, 0), (0, .92, 0), (-.3, 1.02, 0), (-.6, .92, 0), (-.75, 1.05, 0)], 'zinc')]
def nutlet(): return [hexring([(0, 1.55, 0), (.25, 1.85, 1), (1.2, 1.85, 1), (1.5, 1.55, 0), (1.5, .95, 0), (.9, .9, 0)], 'zinc', 12), lit(disc(.95, .05, 'black', 8, 'y', (0, .9, 0)), .3)]
def washer(): return [lathe([(-.16, 1.0), (-.16, 2.28), (-.06, 2.4), (.06, 2.4), (.16, 2.28), (.16, 1.0), (-.16, 1.0)], 'zinc', 24, 'y')]
def screw():      # countersunk wood screw, 4.4 long, head at x = 0, lying
    P = [(-4.4, 0), (-3.9, .11)]
    for i in range(6): x = -3.75 + i * .42; P += [(x, .13), (x + .2, .245)]
    P += [(-1.2, .15), (-.32, .16), (-.03, .42), (0, .40), (0, .13), (-.14, 0)]; return [lathe(P, 'zinc', 6, 'x', (0, .30, 0), 25)]
def nail(): return [lathe([(-5, 0), (-4.7, .12), (-.1, .12), (-.1, .36), (0, .36), (0, 0)], 'iron', 6, 'x', (0, .16, 0))]
def curl(k=0):      # shaving: thin ribbon, drawn from both sides
    n = 20; t = np.linspace(0, 1, n); R = [lambda t: 1.05 - .55 * t, lambda t: .75 + .05 * t, lambda t: 1.35 - .3 * t][k](t); th = t * TAU * (1.5, 1.9, .8)[k]; L = (1.6, 3.4, 2.6)[k]; w = (.8, .62, 1.0)[k]; P, C = [], []
    for j in (-1, 0, 1): P.append(np.stack([t * L - L / 2 + j * w / 2, R.max() + R * np.cos(th + PI), R * np.sin(th)], 1)); C.append(np.outer(.93 + .10 * np.sin(t * 17 + j), (.97, .87, .66) if j == 0 else (.86, .69, .45)))
    return [sheet(P, 'any', C, angle=80)]
def scrap(): return [rbox((0, .2, 0), (2.6, .4, 1.1), .06, 'wood'), rbox((1.9, .25, 1.2), (1.4, .5, .9), .06, 'wood', M=rot('y', .7)), rbox((-1.2, .15, 1.5), (1.8, .3, .5), .05, 'wood', M=rot('y', -.5))]


# ------------------------------------------------------------------ hand tools
def wrench():      # combination wrench 20 long: ring at +X, jaw at -X
    f = Field((-11, 11), (-.42, .42), (-2.5, 2.5), .07); X, Z = f.X, f.Z; R = np.sqrt((X - 8.4) ** 2 + Z ** 2); a = np.arctan2(Z, X - 8.4)
    c = np.sqrt(np.maximum(np.abs(X) - 6.6, 0) ** 2 + Z ** 2); s = c - (.66 + .02 * np.abs(X)); d = smin(s, R - 1.95, .9); H = np.sqrt(((X + 8.6) / 1.0) ** 2 + (Z / 1.05) ** 2) - 1.95; d = smin(d, H, 1.0)
    u, v = (X + 8.9) * cos(.26) + Z * sin(.26), -(X + 8.9) * sin(.26) + Z * cos(.26); d = smax(d, -np.maximum(np.abs(v) - .92, u - .55), .08); d = smax(d, -(R - 1.12 - .06 * np.cos(12 * a)), .06)
    d = flat(f, d, 0, .30, .14); d = np.maximum(d, -np.maximum(np.maximum(c - .34 - .012 * np.abs(X), np.abs(X) - 5.6), .17 - np.abs(f.Y)))
    return [solid(f, d, 'chrome', 760, sym=False, hard=40, longest=3).moved(t=(0, .30, 0))]
def wrench_h(): return [p.moved(UP) for p in wrench()]


def driver(L=12, cross=False, lying=True):      # screwdriver: handle 0 to 10, blade up to 10 + L; handle in the instance's colour with black inlays
    f = Field((-.1, 10.4), (-1.6, 1.6), (-1.6, 1.6), .075); a = np.arctan2(f.Z, f.Y); R = np.sqrt(f.Y ** 2 + f.Z ** 2); r = np.interp(f.X, [0, .3, 1.0, 3, 6.2, 8.2, 9.0, 9.8, 10.2], [.9, 1.15, 1.32, 1.42, 1.34, .86, .84, 1.02, .8]); w = np.clip((f.X - .8) / .8, 0, 1) * np.clip((7.6 - f.X) / 1, 0, 1)
    d = smax((R - r + .10 * w * (.5 - .5 * np.cos(6 * a))) * .9, np.abs(f.X - 5.05) - 5.0, .2); w_ = lambda x, y, z: np.cos(6 * np.arctan2(z, y)) * -1 - .15 - 3 * np.maximum(0, np.abs(x - 4.0) - 2.6)
    out = [paint(solid(f, d, 'dyed', 900, sym=False, hard=60, longest=1.6), (1, 1, 1), [(w_, BLACK)]), lathe([(9.9, .55), (10.5, .5), (10.5, .32), (10 + L - (.9 if cross else 1.6), .32)] + ([(10 + L, .10), (10 + L, 0)] if cross else [(10 + L - 1.5, .30), (10 + L - 1.5, 0)]), 'chrome', 10, 'x')]
    if cross: out += [bx((10 + L - .45, 0, 0), (.9, .52, .10), 'chrome'), bx((10 + L - .45, 0, 0), (.9, .10, .52), 'chrome')]
    else: out.append(rbox((10 + L - .7, 0, 0), (1.9, .30, .9), .05, 'chrome', taper=lambda V: V * np.stack([np.ones(len(V)), np.where(V[:, 0] > 0, .45, 1), np.where(V[:, 0] > 0, 1.05, .62)], 1)))
    if not lying: return out
    an = math.atan((1.45 - .33) / (L + 7)); return [p.moved(rot('z', -an), (0, 1.45 + 3 * sin(an), 0)) for p in out]
def driver_f(): return driver(11)
def driver_p(): return driver(13, True)
def driver_v(): return [p.moved(DOWN) for p in driver(11, False, False)]


def _hammer():      # claw hammer on its side, centre at y = 0: handle along +X up to 30, face at -Z, claw at +Z
    f = Field((-2.2, 5), (-1.95, 1.95), (-7.6, 9.3), .1); R = np.sqrt(f.X ** 2 + f.Y ** 2); z = f.Z
    d = smax(R - np.interp(z, [-7.2, -6.9, -5.9, -5.2, -3.4, -2.6], [1.45, 1.62, 1.62, 1.12, 1.05, 1.3]), smax(-7.2 - z, z + 1.5, .1), .1); d = smin(d, f.box((0, 0, -.6), (1.55, 1.38, 2.3), .45), .35)
    u = np.clip((z - .8) / 8, 0, 1); cx = 3.5 * u ** 2; t = 1.45 - 1.22 * u ** .8; b = 1.25 + .55 * u; cl = smax(smax(np.abs(f.X - cx) - t, np.abs(f.Y) - b, .25), smax(.6 - z, z - 8.8, .1), .1) * .85; cl = smax(cl, -(np.abs(f.Y) - .75 * np.clip((z - 3.6) / 5, 0, 1)) * .9 - np.where(z > 3.6, 0, 9), .05); d = smin(d, cl, .3)
    hd = paint(solid(f, d, 'steel', 1000, sym=False, hard=45, longest=2), (.70, .72, .75), [(lambda x, y, z: np.minimum(z + 5.0, 4.2 - z), (.36, .38, .42))])
    g = Field((.6, 30.4), (-1.35, 1.35), (-1.75, 1.75), .1); ry = np.interp(g.X, [1, 4, 12, 20, 26, 29.5, 30.2], [1.0, .86, .80, 1.0, 1.12, 1.18, .95]); rz = np.interp(g.X, [1, 4, 12, 20, 26, 29.5, 30.2], [1.12, .98, 1.02, 1.35, 1.38, 1.6, 1.3]); h = smax((np.sqrt((g.Y / ry) ** 2 + (g.Z / rz) ** 2) - 1) * .85, np.abs(g.X - 15.6) - 14.5, .3)
    hn = paint(solid(g, h, 'hick', 700, sym=False, hard=60, longest=5), (.86, .62, .34), [(lambda x, y, z: x - 27.2, (.70, .12, .09)), (lambda x, y, z: .12 - np.abs(x - 26.9), (.95, .93, .88))])
    return [hd, hn, lit(rbox((-1.58, 0, -.6), (.12, 1.5, 1.7), .04, 'hick'), .6), bx((-1.66, 0, -.6), (.06, .2, 1.5), 'steel')]
def hammer(): return [p.moved(rot('z', .097)) for p in _hammer()]      # the handle rests on the plank behind it
def hammer_h(): return [p.moved(DOWN) for p in _hammer()]


def pliers():      # lying, jaws towards +X; grips in the instance's colour
    f = Field((-4, 6.6), (-.1, 1.5), (-1.7, 1.7), .075); d = None
    for s in (-1, 1): a = chain(f, [(-3.6, .6, s * 1.25, .48), (-1.2, .6, s * .95, .60), (.6, .6, 0, .75), (2.4, .6, -s * .62, .70), (6.2, .6, -s * .36, .28)], .3); d = a if d is None else np.minimum(d, a)
    d = smin(d, np.sqrt((f.X - .4) ** 2 + f.Z ** 2) - 1.25, .3); d = smax(d, np.abs(f.Y - .6) - .5, .15); d = np.maximum(d, -np.maximum(np.abs(f.Z) - .06, 1.7 - f.X)); d = np.maximum(d, -(((f.X - 3.0) / .75) ** 2 + (f.Z / .38) ** 2 - 1) * .3)
    out = [solid(f, d, 'steel', 620, sym=False, hard=45, longest=1.6)]
    for s in (-1, 1): p = tube([(-2.4, .64, s * 1.12), (-4.5, .68, s * 1.75), (-7.5, .70, s * 2.05), (-10.2, .68, s * 1.75), (-11.6, .66, s * 1.35)], [.60, .74, .80, .76, .56], 'dyed', 9); out.append(p)
    return out + [disc(.62, .16, 'zinc', 12, 'y', (.4, 1.16, 0)), bx((.4, 1.25, 0), (.9, .03, .14), 'black')] + [bx((3.9 + i * .42, 1.02, 0), (.12, .2, .7), 'iron') for i in range(5)]
def pliers_h(): return [p.moved(UP) for p in pliers()]


def file():      # blade 0 to 18, wooden handle to -10
    b = facet(join([extr([(0, -.95), (15, -.95), (18, -.55), (18, .55), (15, .95), (0, .95)], 0, .5, 'steel').moved(np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float))]), lambda x, y, z: (.58, .60, .64)); s = [bx((1 + i * .85, .51, 0), (.32, .03, 1.6 if i < 16 else 1.2), 'iron', rot('y', .5), skip=('-y',)) for i in range(20)]
    return [b] + s + [lathe([(-10, 0), (-9.9, .8), (-9.3, 1.15), (-7.6, 1.22), (-4.6, .86), (-2.6, .98), (-1.4, .82), (-1.3, 0)], 'dark', 14, 'x', (0, 1.0, 0)), lathe([(-1.7, .84), (-1.6, .9), (-.5, .72), (-.5, 0)], 'brass', 14, 'x', (0, .92, 0)), lit(tube([(-.6, .85, 0), (.4, .3, 0)], [.35, .25], 'steel', 6), .6)]


def fclamp():      # bar along X from -2 to 30, jaws towards +Z
    bar = [bx((14, .5, 0), (32, .6, 1.8), 'steel')] + [bx((1.5 + i * .95, .5, -.88), (.22, .64, .12), 'iron') for i in range(28)]
    def jaw(x, w): return [extr([(-w, -1.5), (w, -1.5), (w * 1.0, 1.4), (w * .72, 8.6), (w * .5, 9.4), (-w * .5, 9.4), (-w * .8, 8.6), (-w, 1.4)], 0, 1.9, 'red').moved(np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], float), (x, .02, 0)), rbox((x, 1.92, 3.6), (w * .9, .3, 6), .12, 'red')]
    return [jaw(19, 1.5)[0]] + bar + jaw(0, 1.25) + jaw(19, 1.5)[1:] + [lathe([(1.0, 0), (1.0, 1.0), (1.5, 1.15), (1.9, 1.0), (1.9, 0)], 'iron', 12, 'x', (0, 1.15, 8.2)), thread(16, 23.6, .48, 'steel', 'x', (0, 1.15, 8.2), 8), lathe([(15.1, 0), (15.1, 1.05), (15.5, 1.15), (15.9, 1.0), (16.2, .5), (16.2, 0)], 'iron', 12, 'x', (0, 1.15, 8.2)), lathe([(23, 0), (23, .8), (23.4, 1.05), (25, 1.25), (28.5, 1.35), (30.3, 1.18), (30.9, .7), (31, 0)], 'hick', 12, 'x', (0, 1.32, 8.2)), lathe([(22.4, .7), (22.5, .86), (23.4, .86), (23.4, .7)], 'steel', 12, 'x', (0, 1.25, 8.2))]


def cclamp():      # in the plane XY as it grips the edge of the bench, as thick as 1.8 in Z
    f = Field((-5.6, 5.2), (-12.6, 6.1), (-1.2, 1.2), .11); P = [(-1.6, 3.5, .3), (1.5, 3.5, .8), (1.6, -5.5, 2.2), (-2, -9.4, 1), (-5, -9.4, .4), (-5, -12.1, .5), (-2.2, -12.1, 1), (4.5, -8.6, 4.5), (4.6, 5.6, 1.6), (-1.6, 5.6, .5)]
    d2 = f.side(fillet_(P), .4); d = smax(d2, np.abs(f.Z) - .95, .2); d = np.maximum(d, -np.maximum(d2 + .62, .38 - np.abs(f.Z)))
    return [solid(f, d, 'orange', 760, sym=True, hard=45, longest=9), thread(-12.8, -5.6, .52, 'steel', 'y', (-3.5, 0, 0), 8), lathe([(-5.8, 0), (-5.8, .9), (-5.3, 1.2), (-5.0, 1.2), (-5.0, 0)], 'iron', 12, 'y', (-3.5, 0, 0)), lit(tube([(-7.0, -13.2, 0), (0, -13.2, 0)], .34, 'steel', 8), .8), ball((-7, -13.2, 0), .55, 'steel', 8, 6), ball((0, -13.2, 0), .55, 'steel', 8, 6), ball((-3.5, -13.1, 0), .8, 'steel', 8, 6)]
def fillet_(P): return [(x, y, r) for x, y, r in P]


def vise():      # bench vise, jaws across X, spindle towards +Z; upright piece of wood in the jaws
    f = Field((-7.4, 7.4), (1.6, 16.4), (-17.4, 9.9), .17); d = smin(f.box((0, 5.4, -4), (4.6, 3.6, 6.4), 1.2), f.box((0, 12.2, -7.9), (6.9, 3.5, 2.35), .8), 2.2); d = smin(d, f.box((0, 9.5, -11.8), (3.1, 5.0, 4.2), 1.2), 1.6); d = smin(d, f.box((0, 13.4, -13.6), (3.9, 1.0, 3.6), .5), .8); d = smin(d, f.box((0, 6.6, 1.0), (3.9, 3.2, 6.2), 1.0), 1.0); d = np.maximum(d, -f.box((0, 7.2, 5), (2.85, 2.5, 9), .4))
    chips = [(lambda x, y, z: np.minimum(y - 14.0, -(z + 10.2)), (.40, .41, .43))]
    out = [paint(solid(f, d, 'blue', 900, sym=False, hard=45, longest=6), (.09, .27, .56), chips)]
    g = Field((-7.4, 7.4), (3.8, 16.4), (-2, 16.6), .17); m = smin(g.box((0, 7.2, 4.8), (2.6, 2.25, 10.2), .5), g.box((0, 12.2, 1.35), (6.9, 3.5, 2.3), .8), .8); m = smin(m, cap(g, (0, 11.6, 2.4), (0, 7.8, 13.6), 2.5, 2.2), 1.6); m = smin(m, g.cyl_z(0, 7.2, 2.35) + np.maximum(0, np.abs(g.Z - 14.6) - 1.7) * 2, .5); m = smax(m, g.Z - 16.3, .3)
    out.append(solid(g, m, 'blue', 760, sym=False, hard=45, longest=6))
    out += [lathe([(0, 0), (0, 8.1), (.3, 8.3), (1.1, 8.2), (1.5, 7.6), (2.3, 6.2), (2.6, 5.2), (2.6, 0)], 'blue', 36, 'y')]
    for i in range(3): a = i * 2.09 + .5; c = (cos(a) * 6.9, sin(a) * 6.9); out += [disc(1.25, .24, 'zinc', 14, 'y', (c[0], 1.72, c[1])), lathe([(1.8, 0), (1.8, .92), (2.5, .92), (2.65, .75), (2.65, 0)], 'iron', 6, 'y', (c[0], 0, c[1]))]
    for s in (-1, 1): out += [lit(tube([(s * 5.4, 3.0, -1.6), (s * 8.6, 3.5, .6)], .32, 'steel', 7), .7), ball((s * 8.8, 3.55, .75), .62, 'steel', 9, 6), thread(2.4, 3.6, .7, 'steel', 'y', (s * 5.2, 0, -1.8), 8)]
    for z, s in ((-5.42, 1), (-1.08, -1)): out += [rbox((0, 13.9, z), (13.2, 3.5, .62), .06, 'steel')] + [bx((x, 13.9, z + s * .30), (.12, 3.4, .06), 'iron', rot('z', .5)) for x in np.linspace(-6.2, 6.2, 12)] + [disc(.42, .1, 'iron', 8, 'z', (x, 13.9, z + s * .32)) for x in (-5, 5)]
    B = rot('z', -.35); out += [thread(16.0, 18.4, 1.0, 'steel', 'z', (0, 7.2, 0), 14, .5), lathe([(16.2, 1.0), (16.2, 1.5), (16.6, 1.7), (19.2, 1.7), (19.6, 1.35), (19.6, 0)], 'steel', 18, 'z', (0, 7.2, 0)), lit(tube([B @ (-11, 0, 0) + (0, 7.2, 18.2), B @ (11, 0, 0) + (0, 7.2, 18.2)], .62, 'chrome', 12), .85)] + [lathe([(-.9, 0), (-.9, .95), (-.5, 1.25), (.5, 1.25), (.9, .95), (.9, 0)], 'chrome', 12, 'x').moved(B, tuple(B @ (s * 11.4, 0, 0) + (0, 7.2, 18.2))) for s in (-1, 1)]
    out += [rbox((1, 15.0, -3.25), (11, 12, 3.6), .18, 'woodup'), bx((-1.5, 19.55, -3.25), (.24, 3.0, 3.66), 'black', skip=('-y',)), lathe([(-.1, 0), (0, 1.9), (.12, 1.7), (.45, .8), (.55, 0)], 'dust', 9, 'y', (-1.2, 9.4, 3.2)), lathe([(-.1, 0), (0, 1.1), (.1, .9), (.3, .4), (.36, 0)], 'dust', 8, 'y', (1.4, 9.4, 5.0))]
    return out


# ------------------------------------------------------------------ paint
def canlid():      # upside down with paint in it
    return [lathe([(0, 0), (0, 6.2), (.05, 6.9), (.45, 7.3), (.62, 7.25), (.62, 6.95), (.3, 6.75), (.3, 6.45), (.62, 6.3), (.62, 6.1), (.35, 5.9)], 'zinc', 40, 'y'), lathe([(.36, 6.05), (.44, 5.7), (.42, 3), (.40, 0)], 'wet', 36, 'y'), ball((6.75, .5, 1.2), .55, 'wet', 9, 6, (.8, .35, 1.6)), ball((-4.5, .42, -5.2), .7, 'wet', 9, 6, (1.4, .3, .9))]
def cantip():      # on its side, axis at y = 7.1, mouth at x = 15.6 with paint running out; the label is a sleeve of radius 7.12 between 2.6 and 12.6
    f = Field((1.2, 19.4), (.02, 4.4), (-6.6, 6.6), .16); d = np.maximum(np.sqrt((f.Y - 7.1) ** 2 + f.Z ** 2) - 6.8, f.Y - 3.1 + .16 * f.X) + np.where(f.X > 15.4, 9., 0.); t = E(f, (14.6, .7, 0), (3.6, 1.0, 4.3)); t = smin(t, E(f, (17.0, .1, -.6), (2.4, .55, 4.6)), .5); d = smin(d, t, .5); d = np.maximum(d, .04 - f.Y)
    t = np.linspace(0, PI, 15); bail = [(12.2 - 3.4 * sin(a), 7.1 + 7.45 * sin(a), 7.5 * cos(a)) for a in t]
    return [lathe([(.35, 0), (.35, 6.4), (0, 6.6), (0, 7.0), (.25, 7.25), (.6, 7.22), (.7, 7.05), (14.7, 7.05), (14.8, 7.22), (15.3, 7.25), (15.6, 7.0), (15.6, 6.2), (15.2, 6.1), (15.1, 6.6), (14.6, 6.9), (1.0, 6.9), (.9, 0)], 'zinc', 40, 'x', (0, 7.1, 0)), lit(lathe([(14.5, 6.86), (14.3, 6.78), (1.05, 6.78), (1.05, 0)], 'wet', 30, 'x', (0, 7.1, 0)), .55), solid(f, d, 'wet', 700, sym=False, hard=70, longest=2)] + [disc(.75, .5, 'iron', 10, 'z', (12.2, 7.1, s * 7.2)) for s in (-1, 1)] + [tube(bail, .16, 'steel', 5), tube(bail[5:10], .5, 'dark', 8)]
def canshut():      # closed can with red paint down its side; label sleeve of radius 8.13 between 2.6 and 14.6
    t = np.linspace(0, PI, 17); bail = [(8.75 * sin(a), 15.3 - 1.4 * sin(a), 8.65 * cos(a)) for a in t]; out = [lathe([(.3, 0), (.3, 7.5), (0, 7.7), (0, 8.0), (.25, 8.25), (.6, 8.2), (.7, 8.05), (17.2, 8.05), (17.3, 8.2), (17.9, 8.25), (18.3, 8.0), (18.3, 7.45), (17.9, 7.35), (17.9, 7.1), (18.55, 7.0), (18.55, 6.6), (18.0, 6.4), (18.0, 0)], 'zinc', 44, 'y')]
    out += [disc(.8, .5, 'iron', 10, 'z', (0, 15.3, s * 8.2)) for s in (-1, 1)] + [tube(bail, .17, 'steel', 5), tube(bail[6:11], .52, 'dark', 8), lathe([(17.7, 8.2), (18.0, 8.36), (18.42, 8.1), (18.42, 7.3), (18.0, 7.25)], 'wetred', 14, 'y', a0=.55, a1=2.35)]
    for a, L in ((.75, 2.2), (1.05, 5.2), (1.28, 3.0), (1.62, 7.4), (1.95, 2.6), (2.2, 4.2)): R = 8.20; p = (sin(a) * R, cos(a) * R); q = 1.0; out += [lit(tube([(p[0] * .99, 18.0, p[1] * .99), (p[0], 17.4, p[1]), (p[0], 17.4 - L, p[1])], [.36, .27, .25], 'wetred', 6), .6), lit(ball((p[0], 17.3 - L, p[1]), .38, 'wetred', 8, 6, (1, 1.35, 1)), .6)]
    return out + [ball((2.4, 18.0, 3.2), 1.1, 'wetred', 10, 6, (1.3, .18, .9)), ball((-2.6, 18.0, -1.2), .7, 'wetred', 9, 6, (1.1, .2, 1.4))]
def stir(): return [rbox((2, .27, 0), (26, .5, 2.6), .12, 'wood'), lit(rbox((-10, .32, 0), (10.2, .62, 2.8), .26, 'wet', 2), .5), ball((-4.6, .42, .5), .9, 'wet', 9, 6, (1.4, .3, .8)), ball((-13.8, .15, -.9), 1.4, 'wet', 10, 6, (1.3, .16, 1.0))]


def pbrush():      # flat paint brush, handle -12 to 0, wet bristles to 8.4
    f = Field((-12.6, .6), (-.1, 2.1), (-2.2, 2.2), .08); w = np.interp(f.X, [-12.2, -11.4, -9, -6, -3.4, -1.6, .4], [.55, .85, .82, .62, .95, 1.75, 1.85]); h = np.interp(f.X, [-12.2, -8, -4, 0], [.42, .5, .7, .72]); d = smax((np.sqrt((np.abs(f.Z) / w) ** 4 + (np.abs(f.Y - .95) / h) ** 2 + 1e-9) ** .6 - 1) * .42, np.abs(f.X + 5.9) - 6.3, .25); d = np.maximum(d, -(np.sqrt((f.X + 11.0) ** 2 + f.Z ** 2) - .34))
    hn = paint(solid(f, d, 'hick', 640, sym=False, hard=60, longest=2), (.86, .62, .34), [(lambda x, y, z: -8.6 - x, (.16, .34, .52))]); g = np.random.default_rng(5); out = [hn, rbox((1.6, .95, 0), (3.2, 1.75, 5.0), .22, 'zinc')] + [bx((x, .95, 0), (.14, 1.85, 5.08), 'steel') for x in (.4, 2.8)] + [ball((x, 1.82, z), .15, 'steel', 6, 3) for x in (1.6,) for z in (-1.8, 0, 1.8)]
    out.append(lit(col(rbox((4.6, .9, 0), (3.2, 1.6, 4.9), .15, 'any'), (.20, .13, .09)), .7))
    for i in range(13): z = -2.3 + i * .383; L = 3.0 + g.uniform(-.4, .5); out.append(lit(col(tube([(4.8, .85, z), (6.2, .75, z * 1.03), (5.4 + L, .45, z * 1.07)], [.42, .40, .14], 'any', 5), np.array((.24, .15, .10)) * g.uniform(.8, 1.3)), .5)); out.append(lit(tube([(6.3, .76, z * 1.03), (7.2, .64, z * 1.05), (5.55 + L, .42, z * 1.07)], [.44, .42, .16], 'wet', 5), .6))
    return out
def pbrush_h(): return [p.moved(DOWN) for p in pbrush()]


# ------------------------------------------------------------------ on the bench
def mug():      # label sleeve of radius 4.52 between 3.1 and 8.1
    NAVY = (.12, .23, .38); f = Field((3.2, 8.3), (1.4, 9.2), (-1.0, 1.0), .1); r = np.sqrt((f.X - 4.7) ** 2 * .82 + (f.Y - 5.3) ** 2); d = np.sqrt((r - 2.65) ** 2 + (f.Z * .75) ** 2) - .44; d = np.maximum(d, 4.25 - np.sqrt(f.X ** 2 + f.Z ** 2))
    return [col(lathe([(0, 0), (0, 3.7), (.25, 4.05), (.5, 4.0), (.9, 4.4), (1.3, 4.5), (9.4, 4.5)], 'glaze', 44, 'y'), NAVY), col(lathe([(9.4, 4.5), (9.75, 4.46), (9.95, 4.28), (9.9, 4.08), (9.6, 3.98), (8.2, 3.96)], 'glaze', 44, 'y'), CREAM), col(solid(f, d, 'glaze', 420, sym=False, hard=70, longest=1.5), NAVY), lathe([(8.36, 3.98), (8.30, 3.6), (8.28, 0)], 'coffee', 36, 'y'), col(lathe([(8.37, 3.99), (8.36, 3.68), (8.32, 3.45)], 'coffee', 36, 'y'), (.42, .24, .12))] + [col(ball((cos(a) * r, 8.33, sin(a) * r), s, 'coffee', 7, 4, (1, .5, 1)), (.50, .31, .17)) for a, r, s in ((.4, 3.4, .22), (.55, 3.3, .14), (.3, 3.2, .12), (2.7, 3.4, .2), (2.9, 3.3, .13), (4.4, 1.2, .16), (4.6, 1.4, .10))]


def level():      # spirit level 60 long; the writing comes from the game (on the red panels, y = 2.42)
    out = [lit(rbox((0, 1.2, 0), (58.6, 2.36, 6.0), .12, 'zinc'), .8), bx((0, 2.385, 2.62), (58, .04, .16), 'iron'), bx((0, 2.385, -2.62), (58, .04, .16), 'iron')]
    for x, w in ((-11.5, 13.2), (11.5, 13.2)): out.append(col(bx((x, 2.40, 0), (w, .04, 3.6), 'plastic', skip=('-y',)), REDP))
    for s in (-1, 1): out += [rbox((s * 30, 1.28, 0), (2.4, 2.56, 6.3), .5, 'rubber')]
    for x in (-21.8, 0, 21.8):
        out += [rbox((x, 2.05, 0), (7.4, .9, 4.4), .3, 'rubber'), col(lathe([(-2.9, 0), (-2.9, .85), (-2.4, 1.08), (2.4, 1.08), (2.9, .85), (2.9, 0)], 'glaze', 14, 'x', (x, 1.95, 0)), (.62, .86, .16)), col(ball((x + .5, 2.72, 0), .85, 'glaze', 12, 6, (1.15, .42, .75)), (.93, .98, .72))]
        out += [col(lathe([(-.09, 1.10), (.09, 1.10)], 'any', 14, 'x', (x + s * 1.25, 1.95, 0)), BLACK) for s in (-1, 1)]
    return out


def shell(c, size, wall, floor, r, mat, tris=420):      # open box, rounded outside
    a = np.array(size) / 2; f = Field((c[0] - a[0] - .3, c[0] + a[0] + .3), (c[1] - a[1] - .3, c[1] + a[1] + .3), (c[2] - a[2] - .3, c[2] + a[2] + .3), max(size) / 150); d = f.box(c, tuple(a), r); d = smax(d, -f.box((c[0], c[1] + floor + 2, c[2]), (a[0] - wall, a[1] + 2, a[2] - wall), r * .6), .12); return solid(f, d, mat, tris, sym=False, hard=45, longest=40)
def sockbody(r, h): return [lathe([(0, r * .9), (.12, r), (h * .36, r), (h * .40, r * .93), (h - .12, r * .93), (h, r * .86), (h, r * .62), (h - .7, r * .60)], 'chrome', 14, 'y'), lit(lathe([(h - .06, r * .62), (h - .7, r * .60), (h - .7, 0)], 'black', 6, 'y'), .4)]
def sockets():      # open case: tray in front (z -9.5 to 9.5), lid laid back behind it (z -28.9 to -9.9)
    RED = (.70, .12, .09); out = [shell((0, 2.1, 0), (34, 4.2, 19), .8, 3.0, 1.1, 'rubber'), shell((0, 1.4, -19.4), (34, 2.8, 19), .8, .9, 1.0, 'rubber'), lit(col(rbox((0, 3.35, 0), (32.3, .6, 17.3), .1, 'plastic'), RED), .85), lit(col(rbox((0, 2.0, -19.4), (32.3, .8, 17.3), .1, 'plastic'), RED), .85)]
    for row in range(2):
        for i in range(10):
            r, h = .75 + i * .075 + row * .25, 2.6 + i * .1 + row * 1.2; x, z = -14 + i * 3.1, -3.5 + row * 6.5; out.append(lit(lathe([(3.665, r * 1.22), (3.665, 0)], 'black', 14, 'y', (x, 0, z)), .4)); out.append(col(bx((x, 3.66, z + 2.5), (1.1, .03, .34), 'any', skip=('-y',)), CREAM))
            if not (row == 1 and i in (3, 7)): out += at(sockbody(r, h), x, 3.67, z)
    f = Field((-6.6, 11.6), (2.2, 4.2), (-24, -18), .1); X, Z = (f.X + 4.5) * cos(.1) - (f.Z + 21) * sin(.1), (f.X + 4.5) * sin(.1) + (f.Z + 21) * cos(.1); y = f.Y - 3.1; d = smax(np.sqrt(X ** 2 + Z ** 2) - 1.85, np.abs(y) - .72, .15); a = np.sqrt((X - np.clip(X, 0, 14.2)) ** 2 + Z ** 2) - np.interp(X, [0, 2.5, 7, 8, 14, 15], [.8, .55, .62, .82, .95, .8]); d = smin(d, smax(a, np.abs(y) - .55, .2), .5); u = lambda x, y, z: (x + 4.5) * cos(.1) - (z + 21) * sin(.1)
    out += [paint(solid(f, d, 'chrome', 700, sym=False, hard=50, longest=2), (.84, .86, .89), [(lambda x, y, z: np.minimum(u(x, y, z) - 7.6, 14.0 - u(x, y, z)), (.09, .09, .10))]), disc(.5, .3, 'iron', 10, 'y', (-4.5, 3.9, -21))]
    out += [lathe([(-6, 0), (-6, .62), (-4.6, .62), (-4.5, .42), (4.8, .42), (4.9, .5), (6, .5), (6, 0)], 'chrome', 12, 'x', (6.5, 2.85, -14.2)), bx((-3.6 + 16.2, 2.85, -14.2), (.9, .6, .6), 'chrome')]
    out += [lathe([(-2.2, 0), (-2.2, .42), (2.2, .42), (2.2, 0)], 'iron', 8, 'x', (x, 2.5, -9.7)) for x in (-11, 11)] + [rbox((x, 2.7, 9.55), (2.6, 2.0, .4), .12, 'zinc') for x in (-10, 10)] + [tube([(-4, 2.3, 9.5), (-3.8, 2.3, 10.3), (3.8, 2.3, 10.3), (4, 2.3, 9.5)], .38, 'rubber', 7, round_=.5)]
    return out
def socket(): return [p.moved(np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 1]], float), (-1.7, 1.3, 0)) for p in sockbody(1.3, 3.4)]


def drill():      # cordless drill on its side: chuck towards -X, grip towards +Z, name plate on top at y = 7.47
    f = Field((-7.4, 9), (-15.6, 4.0), (-3.9, 3.9), .15); X, Y, Z = f.X, f.Y, f.Z; b = cap(f, (-3.6, 0, 0), (4.9, 0, 0), 3.5, 3.65); b = smax(b, np.abs(Z) - 3.55, .5); b = smin(b, smax(np.sqrt(Y ** 2 + Z ** 2) - 3.0, np.abs(X + 5.4) - 1.7, .2), .3)
    h = cap(f, (2.0, -2, 0), (3.1, -13, 0), 2.35, 2.05); h = smax(h, np.abs(Z) - 1.95, .9); h = h + .16 * np.exp(-((Y + 5.2) / 1.2) ** 2) * (X < 1.6); d = smin(b, h, 1.3); d = smin(d, f.box((3.5, -13.9, 0), (4.7, 1.15, 3.35), .9), 1.0)
    blk = [(lambda x, y, z: np.minimum(-3.9 - y, y + 13.0), BLACK), (lambda x, y, z: x - 6.9, BLACK), (lambda x, y, z: -4.3 - x, BLACK)]
    up = [paint(solid(f, d, 'plastic', 1500, sym=True, hard=55, longest=5), TEAL, blk)]; g = Field((-2, 9), (-18.8, -14.6), (-4, 4), .13); q = g.box((3.5, -16.7, 0), (5.0, 1.75, 3.75), .8); up += [col(solid(g, q, 'plastic', 380, sym=True, hard=50, longest=6), BLACK), col(rbox((3.5, -16.0, 0), (10.12, .5, 7.62), .2, 'plastic'), TEAL)]
    up += [col(rbox((-.75, -4.9, 0), (1.3, 2.7, 1.7), .4, 'plastic'), (.80, .16, .10)), col(rbox((1.9, -3.2, 0), (1.5, .7, 4.3), .2, 'plastic'), (.80, .16, .10))]
    up += [lathe([(-13.5, 0), (-13.5, .9), (-13.2, 1.45), (-11.6, 2.25), (-11.4, 2.4), (-8.0, 2.4), (-7.8, 2.2), (-7.0, 2.2)], 'iron', 20, 'x')] + [bx((-9.7, cos(a) * 2.4, sin(a) * 2.4), (2.6, .14, .34), 'black', rot('x', a)) for a in np.arange(0, TAU, TAU / 14)] + [lathe([(-7.75, 2.5), (-7.6, 2.75), (-7.1, 2.75), (-7.0, 2.5)], 'zinc', 20, 'x')]
    for x in (6.3, 6.95): up.append(bx((x, 0, 3.56), (.28, 1.5, .06), 'black'))
    for k in (0, PI): t = np.linspace(0, 1, 26); up.append(lit(tube([(-13.3 - 7.6 * u, .17 * cos(u * 17 + k), .17 * sin(u * 17 + k)) for u in t], .24, 'steel', 5), .6))
    up += [lathe([(-22.0, 0), (-21.0, .38), (-20.8, 0)], 'steel', 8, 'x')]
    return [p.moved(rot('x', -PI / 2), (0, 3.92, 0)) for p in up]
def battery(): return [paint(rbox((0, 2.1, 0), (10, 4.2, 7.6), .9, 'plastic', 2), BLACK, [(lambda x, y, z: .3 - np.abs(y - 2.9), TEAL)]), col(rbox((-.4, 4.4, 0), (8.2, 1.0, 4.6), .2, 'plastic'), (.12, .12, .13))] + [col(rbox((-.4, 4.85, s * 2.5), (8.0, .35, .8), .1, 'plastic'), (.12, .12, .13)) for s in (-1, 1)] + [bx((-3.6 + i * .0, 4.95, -1.2 + i * .8), (1.8, .06, .3), 'brass') for i in range(4)] + [col(ball((4.2 - i * .7, 4.25, 3.0), .2, 'plastic', 6, 3), (.35, .95, .30) if i < 2 else (.2, .25, .2)) for i in range(3)]
def bitcase():
    out = [shell((0, .95, 0), (13, 1.9, 7), .5, .7, .5, 'rubber', 320), col(bx((0, .84, 0), (12, .08, 6), 'any'), (.55, .10, .08))]; C = [(.95, .74, .08), (.80, .16, .10), (.10, .40, .75), (.15, .60, .28)]
    for i in range(10): x = -5.3 + i * 1.18; out += [lathe([(-2.4, 0), (-2.4, .36), (.6, .36), (.7, .24), (1.9, .24), (2.5, .10), (2.5, 0)], 'steel' if i % 3 else 'brass', 6, 'z', (x, 1.35, 0)), col(lathe([(-.7, .38), (-.7, .42), (.1, .42), (.1, .38)], 'plastic', 8, 'z', (x, 1.35, 0)), C[i % 4])]
    return out + [rbox((0, 1.45, -.3), (12.2, .5, .7), .1, 'rubber')]


def tapecase():      # tape measure, name plate at (0.3, 3.9) on the front, z = 2.32; the blade leaves towards -X
    f = Field((-4.1, 4.1), (-.05, 8.0), (-2.7, 2.7), .1); q = lambda x, y: np.sqrt(np.maximum(np.abs(x) - 1.7, 0) ** 2 + np.maximum(np.abs(y - 3.7) - 1.6, 0) ** 2) - 2.1; X, Y = f.X, f.Y; d2 = np.minimum(q(X, Y), np.maximum(np.maximum(np.abs(X + 1.9) - 1.95, -Y), Y - 2.2)); d2 = smax(d2, -Y + .02, .3)
    d = smax(d2, np.abs(f.Z) - 2.42, .55); d = np.maximum(d, -np.maximum(np.sqrt((X - .3) ** 2 + (Y - 3.9) ** 2) - 3.02, 2.24 - np.abs(f.Z))); d = np.maximum(d, -np.maximum(np.maximum(np.abs(f.Z) - 1.35, X + 3.2), np.abs(Y - .42) - .3))
    c = paint(solid(f, d, 'plastic', 1100, sym=True, hard=50, longest=2), YEL, [(lambda x, y, z: q(x, y) + .75 + .0 * z, BLACK), (lambda x, y, z: np.minimum(.42 - np.abs(np.abs(np.arctan2(y - 3.7, x)) - .75), q(x, y) + .3), YEL)])
    return [c, col(rbox((-1.3, 7.55, 0), (2.4, .7, 1.7), .25, 'plastic'), (.80, .16, .10))] + [bx((-1.9 + i * .4, 7.92, 0), (.12, .05, 1.3), 'black') for i in range(4)] + [rbox((.6, 4.2, -2.62), (1.7, 5.2, .22), .08, 'steel'), rbox((-3.95, .25, 0), (.3, .5, 3.0), .1, 'rubber')]


def carton():      # open carton on its side, 9 x 6 x 10, mouth towards +X; print on top at y = 6.03 and at z = 5.03
    k = lambda x, y, z: .92 + .10 * wob(x * 1.7, y * 1.4, z * 1.6); C = (.74, .56, .36); w = [((0, .12, 0), (9, .24, 10)), ((0, 5.88, 0), (9, .24, 10)), ((0, 3, -4.88), (9, 5.6, .24)), ((0, 3, 4.88), (9, 5.6, .24)), ((-4.38, 3, 0), (.24, 5.6, 9.6))]
    out = [lit(col(join([bx(c, s, 'card') for c, s in w]), C, k), .32)]
    for c, s, M in (((6.7, .16, 0), (4.6, .2, 9.6), rot('z', .02)), ((6.0, 7.3, 0), (4.4, .2, 9.6), rot('z', .72)), ((6.2, 3.0, -6.2), (4.3, 5.5, .2), rot('y', .62)), ((6.3, 3.0, 6.0), (4.3, 5.5, .2), rot('y', -.5))): out.append(lit(col(bx(c, s, 'card', M), np.array(C) * 1.06, k), .5))
    return out + [col(bx((0, 6.02, 0), (9.02, .03, 1.5), 'plastic', skip=('-y',)), (.80, .66, .42)), col(bx((-4.52, 3, 0), (.03, 6.0, 1.5), 'plastic'), (.80, .66, .42))][1:]


# ------------------------------------------------------------------ oil, rag, saw
def oilcan():      # on its side, axis at y = 5.2, spout tip at x = 20.8; label sleeve of radius 5.24 between 1.0 and 4.2
    out = [lathe([(.2, 0), (.2, 4.7), (0, 4.9), (.1, 5.25), (.5, 5.25), (.6, 5.12)], 'brass', 32, 'x', (0, 5.2, 0)), lathe([(.55, 5.16), (4.9, 5.16), (5.1, 5.28), (5.4, 5.24), (6.0, 4.6), (7.0, 3.3), (8.2, 2.1), (9.0, 1.6)], 'red', 32, 'x', (0, 5.2, 0)), lathe([(8.8, 1.7), (9.0, 1.85), (9.8, 1.85), (10.0, 1.5), (10.2, .9), (10.9, .75), (10.9, 0)], 'brass', 16, 'x', (0, 5.2, 0)), tube([(10.6, 5.2, 0), (13.5, 5.2, 0), (17.6, 4.7, 0), (20.0, 3.9, 0), (20.9, 3.4, 0)], [.62, .5, .38, .28, .20], 'brass', 10), lathe([(13.6, .5), (13.7, .68), (14.1, .68), (14.2, .5)], 'brass', 10, 'x', (0, 5.18, 0))]
    M = rot('x', .5); w = [tube([(1.0, 9.9, 0), (1.2, 12.2, 0), (4.6, 13.0, 0), (7.6, 10.4, 0), (8.2, 6.9, 0)], .42, 'red', 8, round_=1.6), tube([(8.6, 7.0, 1.0), (8.0, 9.0, 1.5), (6.2, 10.4, 1.6)], [.22, .24, .26], 'brass', 7), rbox((5.7, 10.7, 1.6), (1.9, .3, 1.5), .12, 'brass', M=rot('z', -.5))]; o = np.array((0, 5.2, 0)); return [out[1], out[0]] + out[2:] + [p.moved(M, o - M @ o) for p in w] + [ball((20.9, 3.2, 0), .22, 'coffee', 7, 5, (1, 1.4, 1))]
def rag():      # crumpled red cloth about 18 x 16; thin, drawn from both sides
    n, m = 44, 38; g = np.random.default_rng(11); u, v = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, m), indexing='ij'); x, z = u * 9, v * 8; h = np.zeros_like(x)
    for a, f, p, k in ((.3, .62, 1, 1.0), (1.25, .55, 2.2, .9), (2.2, .48, .4, 1.1), (.8, .95, 3, .55), (2.7, 1.1, 5, .45)): w = (x * cos(a) + z * sin(a)) * f + p + 1.1 * np.sin(x * .28 + p) + .9 * np.sin(z * .33 - p); h += np.abs(np.sin(w * .5)) ** 5 * 1.7 * k * (0.5 + .5 * np.sin(x * .21 * k + z * .3 + p * 2))
    e = np.maximum(np.abs(u), np.abs(v)); h = .10 + h * (1.05 - .75 * e ** 3) * 1.45; s = 1 - .16 * (1 - e ** 2) - .05 * np.sin(np.arctan2(v, u) * 5 + 1); x, z = x * s + .5 * np.sin(z * .5), z * s + .5 * np.sin(x * .4 + 1)
    c = np.tile(np.array((.70, .13, .10)), (n, m, 1)) * (.80 + .22 * np.clip(h / 1.4, 0, 1))[..., None]; st = np.clip(1.6 * wob(x * .55, x * 0, z * .6) - .3, 0, 1); c = c * (1 - .62 * st)[..., None] + np.array((.10, .06, .04)) * (.45 * st)[..., None]; hem = np.abs(e - .93) < .022; c[hem] = c[hem] * .72
    return [sheet(np.stack([x, h, z], -1), 'cloth', c, angle=80)]


def sawgrip():      # wooden grip of the hand saw, flat on the bench: x -13 to 3, z -14 to 0
    f = Field((-14, 4), (-.55, 3.15), (-14.6, 1), .12); Z = -f.Z; o = f.plan([(-10.5, .4, 2.2), (-3.5, .1, 1.2), (2.9, .3, .6), (3.0, 12, .8), (.2, 13.4, 1.2), (-5.4, 13.0, 3), (-10.6, 11.6, 2.4), (-12.4, 6.2, 5)], .5, f.X, Z); i = f.plan([(-8.2, 3.2, 1.4), (-1.9, 2.9, 1.0), (-1.7, 9.5, 1.2), (-4.6, 10.2, 2.5), (-7.8, 9.0, 1.6), (-8.9, 6, 3)], .5, f.X, Z)
    d2 = np.maximum(o, -i); d2 = smax(d2, -(np.sqrt((f.X + 11.6) ** 2 + (Z - 13.6) ** 2) - 2.2), .5); d = smax(d2, np.abs(f.Y - 1.3) - 1.25, .95); p = solid(f, d, 'dark', 1300, sym=False, hard=60, longest=2.5)
    return [p] + [q for x, z in ((1.5, -2.6), (1.4, -9.6), (-1.0, -11.9), (-3.4, -1.6)) for q in (disc(.62, .16, 'brass', 12, 'y', (x, 2.58, z)), bx((x, 2.67, z), (.9, .02, .14), 'black', skip=('-y',)))]
def cpencil(L=16.):      # flat carpenter's pencil, point at +X
    b = [(-.65, .12), (-.35, 0), (.35, 0), (.65, .12), (.65, .63), (.35, .75), (-.35, .75), (-.65, .63)]; M = np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0]], float); q = extr(b, -L / 2, L / 2, 'plastic', (.80, .22, .08)).moved(M); c = grid_part([[(L / 2, y, -x) for x, y in b + b[:1]], [(L / 2 + 1.9, .38 + (y - .38) * .42, -x * .42) for x, y in b + b[:1]]], 'any', 30); c = col(c, (.90, .74, .50))
    t = col(grid_part([[(L / 2 + 1.9, .38 + (y - .38) * .42, -x * .42) for x, y in b + b[:1]], [(L / 2 + 2.9, .38 + (y - .38) * .10, -x * .2) for x, y in b + b[:1]]], 'any', 30), (.10, .10, .11)); fix = lambda p: p if (p.N[:, :, 1] * (p.V[p.F][:, :, 1] - .38)).sum() > 0 else Part(p.V, p.F[:, ::-1], -p.N[:, ::-1], p.mat)
    out = [q, fix(c), fix(t)]; out[1].C, out[2].C = np.tile(np.array((.90, .74, .50)), (len(out[1].F), 3, 1)), np.tile(np.array((.10, .10, .11)), (len(out[2].F), 3, 1)); return out + [lit(bx((-1, .765, 0), (L * .5, .012, .12), 'brass', skip=('-y',)), .8)]
def stub(): return cpencil(9.)
def holesaw():      # hole saw on its side, axis along X at y = 4.75, teeth at +X
    out = [lathe([(0, .6), (0, 4.5), (.2, 4.7), (4.2, 4.7), (4.2, 4.42), (.6, 4.42), (.6, 0)], 'iron', 36, 'x')]; n = 22
    for i in range(n): a = i / n * TAU; M = rot('x', a); out.append(extr([(0, -.30), (.75, .28), (0, .55)], 4.36, 4.74, 'zinc').moved(M @ np.eye(3), (4.18, 0, 0)))
    for a in (.4, 2.5, 4.6): out.append(col(rbox((2.3, 0, 4.70), (2.2, 1.3, .08), .03, 'any'), (.02, .02, .02)).moved(rot('x', a)))
    out += [col(lathe([(2.9, 4.74), (3.6, 4.74)], 'any', 36, 'x'), (.80, .55, .10)), lathe([(-1.2, 0), (-1.2, 1.5), (0, 1.5), (0, 0)], 'zinc', 6, 'x'), lathe([(-7, 0), (-7, .55), (-6.8, .62), (-1.2, .62)], 'steel', 6, 'x')]
    for k in (0, PI): out.append(lit(tube([(.4 + 6.4 * u, .15 * cos(u * 13 + k), .15 * sin(u * 13 + k)) for u in np.linspace(0, 1, 18)], .2, 'steel', 5), .6))
    return [p.moved(t=(0, 4.75, 0)) for p in out + [lathe([(6.7, .33), (7.4, 0)], 'steel', 7, 'x')]]
def slug():      # the disc it cut out, on its side: axis along X at y = 4.3
    b = lathe([(-3.4, 0), (-3.4, 4.1), (-3.2, 4.3), (3.2, 4.3), (3.4, 4.1), (3.4, 0)], 'wood', 36, 'x', (0, 4.3, 0)); b.tint(lambda x, y, z: np.tile(np.array((.72, .52, .32)), (len(x), 1)) * np.where(np.abs(x) < 3.25, .62 + .2 * np.sin(x * 5) ** 2, 1)[:, None])
    return [b] + [lit(disc(.42, .06, 'black', 10, 'x', (s * 3.4, 4.3, 0)), .3) for s in (-1, 1)]


# ------------------------------------------------------------------ plane, glue, sanding block, radio
def plane():      # block plane 16 long, nose at -X
    f = Field((-8.4, 8.4), (-.05, 4.2), (-3, 3), .1); P = f.side([(-8, 0, .1), (8, 0, .1), (8, 1.2, .4), (6.4, 2.0, 1), (3.6, 3.5, 1.5), (-.8, 3.6, 1.2), (-3.4, 1.7, 1), (-8, 1.3, .5)], .3); pl = f.plan([(-8, -1.9, 1.6), (-8, 1.9, 1.6), (-4, 2.7, 3), (5, 2.7, 3), (8, 1.9, 1.6), (8, -1.9, 1.6), (5, -2.7, 3), (-4, -2.7, 3)], 1)
    d = smax(P, pl, .12); inn = np.maximum(np.maximum(pl + .42, .55 - f.Y), -(f.X + 4.2)); d = np.maximum(d, -np.maximum(inn, f.X - 7.0)); d = smin(d, f.box((3.6, 1.0, 0), (3.2, .9, 1.6), .2), .1)
    M = rot('z', .34); out = [paint(solid(f, d, 'blue', 900, sym=True, hard=42, longest=9), (.13, .17, .24), [(lambda x, y, z: .32 - y, (.62, .64, .68))])]
    out += [rbox((1.8, 2.25, 0), (10.0, .22, 4.1), .05, 'steel', M=M)]; g = Field((-3, 7), (.8, 5.4), (-2.3, 2.3), .1); X, Y = (g.X - 2.0) * cos(.34) + (g.Y - 2.9) * sin(.34), -(g.X - 2.0) * sin(.34) + (g.Y - 2.9) * cos(.34); w = np.interp(X, [-4.4, -3, 1, 2.6, 4.2], [1.85, 1.9, 1.5, 1.75, 1.2]); c = smax(smax(np.abs(g.Z) - w, np.abs(X) - 4.1, .8), np.abs(Y - .12 - .10 * np.cos(X * .5) - .22 * np.exp(-((X - 2.6) / 1.2) ** 2)) - .34, .25); out.append(solid(g, c, 'chrome', 560, sym=True, hard=60, longest=1.6))
    return out + [lathe([(1.2, 0), (1.2, 1.0), (1.6, .8), (2.1, .85), (2.7, 1.45), (3.3, 1.5), (3.7, 1.1), (3.8, 0)], 'dark', 16, 'y', (-5.7, 0, 0)), lathe([(-.35, 0), (-.35, 1.0), (-.2, 1.12), (.2, 1.12), (.35, 1.0), (.35, 0)], 'brass', 16, 'z', (6.2, 3.2, 0)), disc(.4, .2, 'brass', 10, 'y', (-5.7, 3.85, 0)), bx((-3.0, .62, 0), (.5, .1, 4.2), 'black')]
def glue():      # label sleeve of radius 3.22 between 2.25 and 7.75
    out = [lathe([(0, 0), (0, 2.8), (.35, 3.15), (.9, 3.18), (9.4, 3.18), (10.6, 2.9), (11.6, 2.0), (12.0, 1.5), (12.3, 1.45), (12.3, 0)], 'plastic', 32, 'y')]; col(out[0], (.93, .76, .20)); out += [col(lathe([(12.0, 1.62), (12.1, 1.7), (13.3, 1.7), (13.5, 1.45), (14.6, .85), (16.0, .45), (16.0, 0)], 'plastic', 20, 'y'), (.88, .36, .10))] + [col(bx((cos(a) * 1.7, 12.7, sin(a) * 1.7), (.16, 1.0, .2), 'plastic', rot('y', -a)), (.80, .30, .08)) for a in np.arange(0, TAU, TAU / 14)]
    return out + [col(lathe([(15.9, .5), (16.0, .56), (16.7, .5), (17.0, .3), (17.0, 0)], 'plastic', 12, 'y'), (.95, .93, .86)), col(lit(tube([(.95, 14.4, .3), (1.45, 13.5, .5), (1.75, 12.6, .6)], [.16, .22, .28], 'glaze', 6), .6), (.93, .84, .55))]
def sandblock():      # cork block with paper round its foot
    P = [(-5.75, 2.3), (-5.72, .5), (-5.4, .10), (5.4, .10), (5.72, .5), (5.75, 2.3)]; s = [grid_part([[(x * k, y, -3.55), (x * k, y, 3.55)] for x, y in P], 'any', 40) for k in (1,)][0]
    s = s if s.N[:, :, 1].min() < -.5 else Part(s.V, s.F[:, ::-1], -s.N[:, ::-1], 'any'); s = col(s, (.42, .17, .09)); g = np.random.default_rng(2); return [rbox((0, 2.05, 0), (11.2, 3.7, 7.0), .45, 'corky', 2), lit(s, .5)] + [col(bx((sx * 5.6, 2.5, 0), (.34, .5, 7.1), 'any'), (.50, .22, .12)) for sx in (-1, 1)]


def radio():      # the front (26 x 13, writing and dial) comes from the game at z = 4.52
    CR = (.83, .78, .66); f = Field((-14.4, 14.4), (.3, 15.6), (-4.9, 5.0), .2); d = f.box((0, 7.9, 0), (14, 7.3, 4.75), 1.7); d = np.maximum(d, -f.box((0, 7.5, 5.6), (13.05, 6.55, 1.12), .5))
    out = [paint(solid(f, d, 'plastic', 760, sym=False, hard=50, longest=29), CR, [(lambda x, y, z: -3.2 - z, np.array(CR) * .82)])]; out += [col(rbox((x, .4, z), (2.2, .8, 1.6), .2, 'plastic'), BLACK) for x in (-11, 11) for z in (-3, 3)]
    out += [col(rbox((-6.35, 1.55 + i * 1.02 + .8, 4.75), (11.0, .42, .34), .10, 'plastic'), (.42, .12, .09)) for i in range(11)]
    for x in (5, 10): out += [col(lathe([(4.5, 1.62), (4.6, 1.7), (5.5, 1.6), (6.0, 1.45), (6.1, 1.2), (6.1, 0)], 'plastic', 18, 'z', (x, 2.7, 0)), (.14, .14, .15)), lathe([(6.05, 1.0), (6.14, .95), (6.14, 0)], 'chrome', 16, 'z', (x, 2.7, 0)), bx((x, 3.5, 6.0), (.18, .8, .3), 'any')]
    out += [col(tube([(-11.5, 14.2, 0), (-11.2, 19.2, 0), (-8.6, 21.2, 0), (8.6, 21.2, 0), (11.2, 19.2, 0), (11.5, 14.2, 0)], .7, 'plastic', 9, round_=2.2), BLACK), col(lit(rbox((0, 21.2, 0), (13, 1.7, 2.1), .6, 'plastic', 2), .7), (.16, .16, .17))] + [disc(1.1, 1.0, 'chrome', 14, 'x', (s * 11.5, 14.6, 0)) for s in (-1, 1)]
    A = np.array((-10., 15, -2.6)); u = np.array((-.36, 1, -.12)); u /= np.linalg.norm(u); out += [lit(tube([A + u * a, A + u * b], r, 'chrome', 7), .85) for a, b, r in ((0, 12, .30), (11.8, 23, .22), (22.8, 33, .14))] + [ball(A + u * 33, .36, 'chrome', 8, 6), rbox(A, (1.8, 1.0, 1.4), .3, 'iron')]
    return out
def strip():      # socket strip 26 long, two plugs in it
    W = (.93, .92, .88); out = [col(rbox((0, 1.3, 0), (26, 2.6, 5), .8, 'plastic', 2), W), col(rbox((-11.2, 2.75, 0), (1.9, .55, 2.6), .2, 'plastic'), (.82, .14, .09))]
    for i in range(5): x = -7.4 + i * 4.3; out += [lit(col(lathe([(2.62, 1.75), (2.60, 1.55), (2.45, 1.5), (2.45, 0)], 'plastic', 18, 'y', (x, 0, 0)), np.array(W) * .86), .45)] + [bx((x + s * .55, 2.47, 0), (.28, .04, .28), 'black') for s in (-1, 1)]
    OR, BK = (.95, .42, .06), (.10, .10, .11); plug = [(2.45, 1.5), (3.6, 1.5), (4.0, 1.3), (4.9, 1.1), (5.2, .7), (5.2, 0)]; out += [col(lathe(plug, 'plastic', 14, 'y', (x, 0, 0)), c) for x, c in ((-7.4, OR), (5.5, BK))]
    out += [col(tube([(-7.4, 5, 0), (-7.4, 6.3, .2), (-9.8, 6.2, .7), (-13.4, 3.6, 1.0), (-14.6, .6, .8), (-16.4, .6, .5)], .45, 'plastic', 7, round_=1.4), OR), col(tube([(5.5, 5, 0), (5.5, 6.2, .3), (6.0, 5.4, 2.5), (6.6, 3.0, 3.2), (7.8, .5, 3.4), (14, .5, 3.0), (24, .5, 1.2), (36, .9, 1.0)], .35, 'plastic', 6, round_=1.2), BK)]
    return out


# ------------------------------------------------------------------ odds and ends
def tape(c=None, core=(.62, .48, .32)):      # roll of tape with radius 1, 0.86 high; in the instance's colour
    P = [(0, .70), (0, .985), (.012, 1.0), (.848, 1.0), (.86, .985)] + [(.86 - (.012 if i % 2 else 0), .985 - .035 * i) for i in range(1, 8)] + [(.86, .70)]; m = 'dyedm' if c is None else 'any'; k = (1, 1, 1) if c is None else c
    a = lathe(P, m, 40, 'y'); col(a, k); return [a, col(lathe([(.865, .715), (.865, .655), (.45, .650), (-.005, .655), (-.005, .715)], 'any', 32, 'y'), core), col(lathe([(.01, 1.004), (.012, 1.018), (.848, 1.018), (.85, 1.004)], m, 6, 'y', a0=.2, a1=.95), np.array(k) * .94)]
def taperoll(): return [p.moved(np.diag([5.4, 3.95, 5.4]), (0, -1.7, 0)) for p in tape((.90, .83, .64))]      # centre at y = 0
def sprcap(): return [col(lathe([(-1.9, 2.75), (-1.9, 3.12), (-1.7, 3.2), (-1.2, 3.2), (-1.1, 3.06), (1.3, 3.02), (1.75, 2.8), (1.9, 2.3), (1.9, 0)], 'plastic', 30, 'y'), (.80, .16, .11))] + [col(bx((cos(a) * 3.05, .1, sin(a) * 3.05), (.14, 2.2, .3), 'plastic', rot('y', -a)), (.74, .14, .10)) for a in np.arange(0, TAU, TAU / 18)]
def spray():      # spray can on its side: foot at x = 0, nozzle at x = -18.6, axis at y = 3.25; label sleeve of radius 3.22 between -2.5 and -11.5
    P = [(-17.4, 0), (-17.4, 1.0), (-17.0, 1.15), (-16.6, 1.0), (-16.5, 1.35), (-16.0, 2.0), (-15.3, 2.8), (-15.0, 3.15), (-14.8, 3.3), (-14.4, 3.3), (-14.3, 3.18), (-.8, 3.18), (-.6, 3.3), (-.2, 3.3), (0, 3.05), (0, 2.6), (.0, 2.5)]
    out = [paint(lathe(P[8:], 'red', 32, 'x', (0, 3.25, 0)), (.72, .13, .10), [(lambda x, y, z: x + .9, (.75, .77, .80)), (lambda x, y, z: -14.2 - x, (.75, .77, .80))]), lathe(P[:9], 'zinc', 28, 'x', (0, 3.25, 0)), lathe([(0, 2.5), (-.5, 1.4), (-.6, 0)], 'zinc', 24, 'x', (0, 3.25, 0)), col(lathe([(-18.8, 0), (-18.8, .55), (-18.6, .7), (-17.3, .7)], 'plastic', 12, 'x', (0, 3.25, 0)), CREAM), col(disc(.18, .06, 'any', 8, 'y', (-18.2, 3.96, 0)), REDP)]
    return out
def glasses():      # frame of the safety glasses; the lens (y = 1.5) comes from the game
    x = np.linspace(-7.6, 7.6, 15); brow = [(a, 1.85 - .010 * a * a * .4, -2.45 + .020 * a * a) for a in x]; out = [col(tube(brow, [.30, .42, .44, .44, .44, .42, .30], 'plastic', 8), YEL)]
    out += [col(tube([(-.95, 1.7, -.6), (-.7, 1.35, .9), (-1.1, 1.0, 1.7)], .16, 'glaze', 6), (.85, .88, .90)), col(tube([(.95, 1.7, -.6), (.7, 1.35, .9), (1.1, 1.0, 1.7)], .16, 'glaze', 6), (.85, .88, .90))]
    for s, y in ((-1, .45), (1, .95)): out += [col(tube([(s * 7.5, 1.7, -1.5), (s * 7.2, y + .5, -1.9), (s * 5.5, y, -1.75), (-s * 3.0, y, -1.25), (-s * 5.6, y - .1, -.2)], [.34, .34, .30, .26, .34], 'plastic', 7), YEL), col(tube([(-s * 2.2, y, -1.42), (-s * 3.0, y, -1.25), (-s * 5.6, y - .1, -.2)], [.36, .38, .44], 'plastic', 7), BLACK), disc(.28, .5, 'steel', 8, 'y', (s * 7.4, 1.65, -1.6))]
    return out
def knife():      # utility knife, blade towards +X
    f = Field((-8, 8), (-.05, 2.1), (-2, 2), .09); d2 = f.plan([(-7.6, -1.0, .6), (-3, -1.5, 3), (3, -1.15, 2), (7.6, -.75, .2), (7.6, .85, .3), (5, 1.45, 1.5), (0, 1.25, 4), (-4, 1.45, 3), (-7.6, 1.2, .9)], .5); d = smax(d2, np.abs(f.Y - .98) - .93, .45); c = paint(solid(f, d, 'plastic', 760, sym=False, hard=55, longest=2.5), YEL, [(lambda x, y, z: np.minimum(4.0 - np.abs(x + 2.4), .62 - np.abs(z + .12) + .12 * np.sin(x * 1.0)), BLACK)])
    out = [c, col(rbox((2.9, 1.98, 0), (2.2, .4, .8), .15, 'plastic'), (.80, .16, .10))] + [bx((2.2 + i * .42, 2.2, 0), (.12, .06, .7), 'black') for i in range(4)] + [disc(.42, .1, 'steel', 10, 'y', (-6.4, 1.92, .1)), bx((-6.4, 1.98, .1), (.6, .02, .1), 'black')]
    M = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float); return out + [extr([(6.9, -.62), (10.9, -.62), (9.7, .62), (6.9, .62)], .92, 1.02, 'chrome').moved(M)] + [bx((x, 1.03, 0), (.05, .02, 1.2), 'iron', rot('y', -.5), skip=('-y',)) for x in (8.2, 9.1)]
def benchbrush():      # along X: block -11 to 11, handle to -19.5
    f = Field((-20, 11.6), (1.7, 4.6), (-2.2, 2.2), .15); w = np.interp(f.X, [-19.6, -18.6, -15, -12.4, -11, -9.5, 10, 11.2], [.8, 1.2, .95, .8, 1.3, 1.75, 1.8, 1.3]); h = np.interp(f.X, [-19.6, -15, -12, -9, 11], [.75, .9, .72, .95, .9]); d = smax((np.sqrt((np.abs(f.Z) / w) ** 3 + (np.abs(f.Y - 3.1) / h) ** 3) ** .67 - 1) * .7, np.abs(f.X + 4.2) - 15.4, .4); g = np.random.default_rng(8); out = [solid(f, d, 'dark', 900, sym=True, hard=60, longest=4), lit(col(rbox((0, 1.6, 0), (21.6, 1.5, 3.4), .2, 'any'), (.10, .08, .065)), .5)]
    for i in range(24):
        for j in range(3):
            x, z = -10.4 + i * .905, (j - 1) * 1.15; k = g.uniform(.75, 1.35); out.append(lit(col(tube([(x, 2.3, z), (x + g.uniform(-.1, .1), 1.2, z * 1.25), (x + g.uniform(-.25, .25), .05, z * 1.65 + g.uniform(-.15, .15))], [.42, .46, .52], 'any', 3, caps=False), np.array((.17, .13, .10)) * k), .45))
    return out + [disc(.35, .1, 'black', 9, 'y', (-18.2, 3.97, 0))]


# ------------------------------------------------------------------ on the wall (facing +Z)
def cord():      # hanging coil of orange extension cord with its plug, centre at the origin
    OR = (.95, .42, .06); t = np.linspace(0, 5 * TAU, 5 * 22); g = lambda a: 7 + .32 * np.sin(a * 1.21) ; out = [col(tube(np.stack([g(t) * np.sin(t), g(t) * np.cos(t) * 1.05 - .15 * (t / TAU), .6 + .42 * (t / TAU) + .3 * np.sin(t * 2.2)], 1), .5, 'plastic', 6), OR)]
    return out + [col(tube([(-1.2, 7.6, .8), (-.4, 8.6, 2.0), (.6, 8.4, 3.2), (1.0, 6.2, 3.4), (.7, 4.8, 2.8)], .5, 'plastic', 6), OR), col(tube([(0, -7.8, 2.8), (1.2, -10.5, 2.8), (.9, -13, 2.5)], .5, 'plastic', 6), OR), col(rbox((.9, -14.2, 2.4), (1.8, 2.8, 1.6), .5, 'plastic', 2), (.12, .12, .13))] + [tube([(.9 + s * .5, -15.4, 2.4), (.9 + s * .5, -17.0, 2.4)], .2, 'brass', 6) for s in (-1, 1)]
def square():      # speed square, corner at the origin
    f = Field((-1.6, 18.2), (-1.6, 18.2), (-.1, 1.8), .16); d2 = np.maximum(np.maximum(-f.X, -f.Y), (f.X + f.Y - 17.5) * .7071); h = np.maximum(np.maximum(3 - f.X, 3 - f.Y), (f.X + f.Y - 12.6) * .7071); d = smax(np.maximum(d2, -h), np.abs(f.Z - .35) - .32, .1); d = np.minimum(d, f.box((-.4, 8.7, .75), (.55, 8.8, .75), .15)); out = [solid(f, d, 'zinc', 420, sym=False, hard=40, longest=9)]
    return out + [bx((.5 + i, .55 if i % 5 else .8, .69), (.10, .9 if i % 5 else 1.4, .03), 'black') for i in range(1, 16)] + [bx((1 + i * 1.18 + .25, 17.5 - 1.18 * i - 1.6, .69), (.9, .10, .03), 'black', rot('z', .785)) for i in range(1, 13)]
def muffs():      # ear defenders, 13 wide
    out = []
    for s in (-1, 1): out += [col(ball((s * 6.6, 0, 1.6), 1, 'plastic', 18, 12, (2.0, 4.2, 3.2)), REDP), lit(ball((s * 4.9, 0, 1.6), 1, 'rubber', 16, 8, (1.0, 4.0, 3.1)), .4), col(rbox((s * 8.5, .4, 1.6), (.5, 3.2, 1.4), .2, 'plastic'), (.14, .14, .15)), tube([(s * 8.6, 1.4, 1.6), (s * 8.2, 5.6, 1.4)], .24, 'steel', 6)]
    t = np.linspace(-.1, PI + .1, 15); return out + [col(tube([(8.2 * cos(a), 5.4 + 5.6 * sin(a), 1.3) for a in t], .62, 'rubber', 8), (.11, .11, .12))]
def wire(): return [col(tube([((4.4 + .35 * math.sin(a * 1.7)) * sin(a), (4.4 + .35 * math.sin(a * 1.7)) * cos(a), .7 + .18 * a / TAU * 1.4 + .2 * math.sin(a * 2.6)) for a in np.linspace(0, 6 * TAU, 108)], .2, 'brass', 4), (.80, .46, .26))] + [tube([(.9 * cos(a) + 4.2 * sin(b), 4.2 * cos(b), 1.2 + .9 * sin(a)) for a in np.linspace(0, TAU, 9)], .14, 'brass', 4) for b in (1.2, 3.6)]


# ------------------------------------------------------------------ the running sander (foot of the pad at y = 0.35)
def sander(R=6.25):
    OR = (.90, .36, .08); out = [paint(lathe([(1.5, 0), (1.5, R - .5), (2.2, R - .35), (2.9, R - .7), (3.6, 4.6), (4.6, 3.55), (4.7, 3.34), (6.1, 3.30), (6.3, 3.5), (7.0, 3.55), (7.8, 3.1), (8.0, 0)], 'plastic', 40, 'y'), OR, [(lambda x, y, z: 2.25 - y, (.20, .21, .23))])]
    out += [lathe([(.35, 0), (.35, R - .05), (.55, R), (.62, R)], 'any', 40, 'y'), lathe([(.62, R), (.95, R + .05), (1.35, R - .15), (1.5, R - .9)], 'rubber', 40, 'y')]; col(out[1], (.62, .38, .20))
    f = Field((-4, 4), (6.4, 9.6), (-4, 4), .13); d = E(f, (0, 7.2, 0), (3.6, 1.9, 3.5)); a = np.arctan2(f.Z, f.X); d = d + .05 * np.cos(14 * a) * np.clip(1.6 - np.abs(f.Y - 7.9) * 2, 0, 1); d = smax(d, 6.7 - f.Y, .3); out.append(solid(f, d, 'rubber', 700, sym=False, hard=70, longest=1.5))
    out += [bx((cos(a) * 4.55, 3.55, sin(a) * 4.55), (1.3, .12, .34), 'black', rot('y', -a) @ rot('z', -.82)) for a in np.arange(.35, TAU, TAU / 16) if abs(math.remainder(a - PI, TAU)) > .5]
    out += [col(rbox((-5.7, 3.4, 0), (4.6, 2.5, 3.8), .6, 'plastic', 2), (.13, .13, .14)), col(rbox((-5.9, 4.75, 0), (3.4, .4, 3.0), .12, 'plastic'), OR), col(ball((-7.6, 4.2, 1.2), .2, 'plastic', 6, 4), (.4, .95, .3)), col(lathe([(-.4, .75), (.2, .8), (.4, .6), (.4, 0)], 'plastic', 14, 'z', (2.4, 5.6, 2.6)), (.2, .2, .22)), col(rbox((-.9, 4.0, 4.1), (1.6, .6, .5), .15, 'plastic', M=rot('x', .7)), CREAM)]
    M = rot('y', .5); g = Field((-4.4, 3.4), (.2, 4.6), (-2.8, 2.8), .13); b = E(g, (-.6, 2.35, 0), (3.1, 1.75, 2.1)); b = b + .10 * np.sin(g.X * 3.1 + 1.4 * np.sin(g.Z * 1.5)) * np.clip(1 - np.abs(g.X) / 4, 0, 1) - .10 * np.sin(g.Z * 2.2 + g.X); b = smin(b, cap(g, (1.8, 2.6, 0), (2.8, 2.7, 0), 1.0, .85), .4)
    bag = col(solid(g, b, 'any', 620, sym=False, hard=75, longest=1.5), (.34, .40, .45), lambda x, y, z: .9 + .14 * wob(x * 2, y * 2, z * 2)); out += [p.moved(M, (-7.6, .2, -5.3)) for p in [bag, col(lathe([(2.2, 1.05), (2.3, 1.15), (2.9, 1.15), (3.0, 1.0)], 'plastic', 14, 'x', (0, 2.7, 0)), OR)]] + [col(tube([(-5.0, 2.9, -6.6), (-3.4, 2.8, -5.0), (-1.6, 2.9, -3.8)], [.85, .8, .9], 'plastic', 12), (.20, .21, .23))]
    return out


PROPS = dict(nut=nut, nutlet=nutlet, washer=washer, screw=screw, nail=nail, curl0=lambda: curl(0), curl1=lambda: curl(1), curl2=lambda: curl(2), scrap=scrap, wrench=wrench, wrench_h=wrench_h, driver_f=driver_f, driver_p=driver_p, driver_v=driver_v, hammer=hammer, hammer_h=hammer_h, pliers=pliers, pliers_h=pliers_h, file=file, fclamp=fclamp, cclamp=cclamp, vise=vise, canlid=canlid, cantip=cantip, canshut=canshut, stir=stir, pbrush=pbrush, pbrush_h=pbrush_h, mug=mug, level=level, sockets=sockets, socket=socket, drill=drill, battery=battery, bitcase=bitcase, tapecase=tapecase, carton=carton, oilcan=oilcan, rag=rag, sawgrip=sawgrip, cpencil=cpencil, stub=stub, holesaw=holesaw, slug=slug, plane=plane, glue=glue, sandblock=sandblock, radio=radio, strip=strip, tape=tape, taperoll=taperoll, sprcap=sprcap, spray=spray, glasses=glasses, knife=knife, benchbrush=benchbrush, cord=cord, square=square, muffs=muffs, wire=wire, sander=sander)
