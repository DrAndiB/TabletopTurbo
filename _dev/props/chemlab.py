"""Reaction Rally: burners, taps, stirrers, racks, stands, instruments and small things of a school chemistry lab. In table units (about 1 cm). Foot at y = 0 unless noted; glass, liquids and writing come from the game."""
from vh_lib import *
from garden import sheet, join, split, paint, align
from gingerbread import col, facet, bx
from toybox import cap, chain, extr
from fouer import lit
from workshop import hexring
from pinball import fluted, TOX, TOY
cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 39 cork)
MAT.update(any=((1, 1, 1), .72, 0, 0, 0), plastic=((1, 1, 1), .36, 0, .45, 0), dyed=((1, 1, 1), .36, 0, .5, 1), shiny=((1, 1, 1), .10, 0, .9, 1), chrome=((.88, .90, .93), .16, .74, 0, 0), steel=((.74, .76, .79), .32, .62, 0, 0), brass=((.88, .68, .30), .28, .72, 0, 0), iron=((.17, .18, .20), .50, .25, .35, 0),
           enamel=((.90, .92, .93), .30, 0, .7, 0), rubber=((.07, .07, .078), .78, 0, 0, 0), black=((.02, .02, .024), .7, 0, 0, 0), ptfe=((.95, .95, .93), .32, 0, .3, 0), ceram=((.95, .94, .91), .18, 0, .8, 0), bisque=((.93, .92, .88), .8, 0, 0, 0), corky=((.70, .50, .31), .95, 0, 0, 39), bung=((.30, .115, .08), .78, 0, 0, 0),
           wood=((.85, .66, .42), .75, 0, 0, 0), paper=((.93, .90, .82), .92, 0, 0, 0), cover=((.085, .13, .27), .58, 0, .1, 0), milky=((1, 1, 1), .38, 0, .25, 0), powder=((.42, .70, .95), .95, 0, 0, 0))
BLUE, YEL, RED, ORANGE, WHITE, DARK = (.10, .38, .80), (.94, .74, .08), (.80, .12, .10), (.95, .33, .07), (.93, .94, .94), (.075, .08, .09)


def ring(R, r, mat, y=0., n=28, m=8, c=(0, 0, 0), axis='y', sq=1.): return lathe([(y - r * sq * cos(t), R + r * sin(t)) for t in np.linspace(-PI, PI, m + 1)], mat, n, axis, c, 60)
def screw(x, y, z, r=.4, mat='steel'): return [lathe([(0, r), (.10, r), (.20, r * .65), (.21, 0)], mat, 10, 'y', (x, y, z)), bx((x, y + .215, z), (r * 1.1, .02, r * .24), 'black', skip=('-y', '-x', '+x', '-z', '+z'))]
def barb(x0, x1, r, mat='brass', n=10, c=(0, 0, 0)):      # hose nozzle along X with ridges, tip at x1
    k = 4; s = (x1 - x0) / k; P = [(x0, 0)]
    for i in range(k): P += [(x0 + i * s, r * (1.12 - .04 * i)), (x0 + (i + .9) * s, r * (.80 - .04 * i))]
    P += [(x1, r * .55), (x1, 0)]; return lathe(P if s > 0 else P[::-1], mat, n, 'x', c, 25)
def wing(c, r, mat='chrome', M=np.eye(3)):      # thumbscrew, axis along +Z from c
    return [p.moved(M, c) for p in [lathe([(0, .24 * r), (1.1 * r, .24 * r), (1.15 * r, .42 * r), (1.5 * r, .42 * r), (1.6 * r, 0)], mat, 10, 'z'), lit(rbox((0, 0, 1.75 * r), (2.0 * r, .85 * r, .30 * r), .14 * r, mat, 2), .7)]]


# ------------------------------------------------------------------ gas
def bburner():      # barrel up to 13.6, gas inlet towards -X with its tip at x = -3.95, y = 2.2
    f = Field((-4.7, 4.7), (-.1, 3.2), (-4.7, 4.7), .13); r = np.sqrt(f.X ** 2 + f.Z ** 2); a = np.arctan2(f.Z, f.X); lobe = 4.28 - .22 * (1 + np.cos(3 * a + PI))
    d = smax(r - lobe, f.Y - .62, .3); d = smin(d, smax(r - 1.05, f.Y - 2.75, .3), 1.7)
    for k in range(3): t = k * TAU / 3 + PI * 2 / 3; d = smin(d, cap(f, (.6 * cos(t), 1.5, .6 * sin(t)), (3.6 * cos(t), .45, 3.6 * sin(t)), .34, .28), .5)
    base = solid(f, np.maximum(d, .02 - f.Y), 'iron', 900, sym=False, hard=70, longest=2)
    out = [base, fluted([(2.55, 1.02, 0), (2.62, 1.10, .035), (3.9, 1.10, .035), (3.98, 1.0, 0), (3.98, .6, 0)], 'brass', 40, 20), lathe([(3.9, .74), (4.4, .74), (4.55, .64), (12.75, .64), (12.85, .78), (13.45, .80), (13.6, .72), (13.6, .52), (12.9, .5)], 'chrome', 20, 'y', angle=30)]
    for k in range(4): t = k * PI / 2 + .3; out.append(lit(disc(.30, .06, 'black', 10, 'z').moved(rot('y', t), (1.10 * sin(t), 3.28, 1.10 * cos(t))), .7))
    return out + [lit(barb(-.9, -3.95, .46, c=(0, 2.2, 0)), .8), lit(rbox((1.42, 3.28, 0), (.9, .34, .5), .12, 'brass'), .8)]
def lever(c): return [p.moved(np.eye(3), c) for p in [lathe([(-.1, .62), (.5, .62), (.62, .5), (.62, 0)], 'brass', 12, 'y'), lit(col(rbox((0, .98, .55), (.72, .55, 2.6), .24, 'plastic', 2), YEL), .8), lit(col(ball((0, 1.02, 1.75), .52, 'plastic', 10, 6, (1, .75, 1)), YEL), .8)]]
def turret():      # two taps, nozzle tips at x = -6.4 and 6.4, y = 6.5; the label is a sleeve of radius 3.02 between 1.9 and 4.1
    out = [lathe([(0, 3.7), (.25, 3.85), (.6, 3.75), (.75, 3.1), (1.0, 2.96), (4.6, 2.80), (8.7, 2.62), (9.3, 2.75), (9.6, 2.72), (10.4, 2.35), (11.1, 1.5), (11.4, .5), (11.45, 0)], 'enamel', 36, 'y', angle=35), ring(2.64, .14, 'chrome', 8.72, 36)]
    for s in (-1, 1): M = rot('y', 0 if s > 0 else PI); out += [p.moved(M, (0, 6.5, 0)) for p in [lathe([(2.4, 1.0), (2.85, 1.0), (2.95, .85), (2.95, .55), (3.4, .55), (3.5, .78), (4.5, .78), (4.6, .5), (4.6, 0)], 'brass', 16, 'x', angle=30), lit(barb(4.4, 6.4, .5), .8)] + lever((4.0, .72, 0))]
    for k in range(3): a = k * TAU / 3 + .5; out += screw(3.42 * cos(a), .62, 3.42 * sin(a), .24)
    return out
def gastap():      # on the front sill of the fume cupboard: along Z from -1.5, nozzle tip at z = 3.0; origin on the axis
    return [p.moved(rot('y', -PI / 2)) for p in [lathe([(-1.5, 1.1), (-.9, 1.1), (-.8, .9), (-.8, .56), (.2, .56), (.3, .80), (1.3, .80), (1.4, .5), (1.4, 0)], 'brass', 16, 'x', angle=30), lit(barb(1.2, 3.0, .5), .8)] + lever((.8, .74, 0))]
def match():      # spent, lying along X, head at +X
    p = rbox((0, .14, 0), (3.4, .22, .22), .03, 'wood'); p.tint(lambda x, y, z: np.outer(1 - .88 * np.clip((x - .5) / .9, 0, 1), (.85, .66, .42))); return [p, col(ball((1.72, .17, 0), .21, 'any', 7, 5, (1.4, .85, 1)), (.05, .04, .035))]


# ------------------------------------------------------------------ magnetic stirrers
def stircase():      # deck 30 x 34 at y = 2, slopes at both ends to x = -23 and 23; print, plate and display come from the game
    G = (.80, .83, .86); out = [col(extr([(-22.9, 0), (22.9, 0), (22.9, .08), (15.0, 2.0), (-15.0, 2.0), (-22.9, .08)], -16.0, 16.0, 'plastic', ang=25), G), col(rbox((0, 1.0, 0), (30, 2.0, 34), .32, 'plastic', 2), G)]
    for s in (-1, 1):
        for i in range(5): t = .16 + i * .165; out.append(lit(rbox((s * (15 + 7.9 * t), 2 - 1.92 * t + .02, 0), (.62, .20, 28.6), .07, 'rubber', M=rot('z', -s * math.atan2(1.92, 7.9))), .9))
        out.append(lit(col(bx((0, .95, s * 17.0), (27, .16, .06), 'any'), DARK), .7))
        for x in (-14.2, 14.2): out += screw(x, 1.99, s * 16.2, .34)
        for i in range(11): out.append(lit(bx((-6 + i * .9, 1.35, s * 17.01), (.42, .5, .04), 'black'), .7))
    out.append(ring(12.35, .20, 'steel', 2.0, 64, 6, sq=.7)); return out
def knob():      # turning knob with an orange pointer
    k = fluted([(0, 1.72, 0), (.18, 1.72, 0), (.24, 1.55, .035), (1.02, 1.42, .035), (1.22, 1.25, 0), (1.26, 0, 0)], 'plastic', 48, 16); return [col(k, DARK), lit(col(rbox((0, 1.27, .62), (.26, .10, 1.2), .04, 'plastic'), ORANGE), .9), lathe([(0, 1.95), (.06, 1.95), (.08, 1.7)], 'steel', 28, 'y')]
def stirbar():      # along X, 10 long, r = 0.8, origin at the middle
    return [lathe([(-5, 0), (-4.92, .35), (-4.6, .66), (-4.1, .80), (4.1, .80), (4.6, .66), (4.92, .35), (5, 0)], 'ptfe', 8, 'x', angle=30), ring(.80, .16, 'ptfe', 0, 20, 8, axis='x')]
def vstirrer():      # 16 x 8 x 20, plate at y = 8.3, sloping front with two knobs at z = 10
    f = Field((-8.3, 8.3), (.2, 8.3), (-10.4, 10.8), .22); d = f.box((0, 4.3, 0), (7.9, 3.75, 9.9), .9); d = smax(d, (f.Z - 9.7) * .95 + (f.Y - 3.6) * .31, .5); out = [col(solid(f, d, 'plastic', 1100, hard=60, longest=6), (.86, .88, .89))]
    out += [disc(.9, .5, 'rubber', 12, 'y', (x, .25, z)) for x in (-6, 6) for z in (-7.8, 7.8)] + [lathe([(7.95, 7.0), (8.05, 7.1), (8.12, 6.7)], 'steel', 48, 'y', (0, 0, -1)), lathe([(8.0, 6.6), (8.22, 6.6), (8.30, 6.45), (8.30, 0)], 'ceram', 48, 'y', (0, 0, -1))]
    M = rot('x', PI / 2 - math.atan2(.31, .95)); on = lambda ps, x, y: [lit(p.moved(M, (x, y, 9.7 - (y - 3.6) * .326)), .9) for p in ps]
    for x, c in ((-4.6, ORANGE), (4.6, DARK)): k = knob(); k[0] = col(k[0], c); k[1] = col(k[1], WHITE); out += on(k, x, 4.3)
    out += on([col(rbox((0, .02, 0), (4.6, .16, 2.0), .07, 'plastic'), (.03, .06, .05))] + [col(bx((x, .115, 0), (.42, .02, .95), 'any', skip=('-y',)), (.36, 1, .54)) for x in (-1.3, -.45, .4, 1.25)], 0, 5.0); return out


# ------------------------------------------------------------------ racks, stands, clamps
def holes(n, s, w, r, y0, y1, mat, k=16):      # plate along X with n round holes at a distance s, w wide
    out = []; t = np.linspace(0, TAU, k + 1)
    for i in range(n):
        x = (i - (n - 1) / 2) * s; m = np.maximum(np.abs(np.cos(t)) / (s / 2), np.abs(np.sin(t)) / (w / 2)); ox, oz = np.cos(t) / m, np.sin(t) / m; ix, iz = np.cos(t) * r, np.sin(t) * r; row = lambda a, b, y: np.stack([a + x, np.full(k + 1, y), b], 1)
        out += [grid_part([row(ox, oz, y0), row(ox, oz, y1), row(ix, iz, y1), row(ix, iz, y0), row(ox, oz, y0)], mat, 30), lathe([(y1 - .02, r + .30), (y1 + .10, r + .26), (y1 + .10, r)], mat, k, 'y', (x, 0, 0))]
    for g in out: g.lit = .75
    return out
def rack(n):      # tubes stand at a distance (len - 1) / 6 with their foot at y = 0.5
    L = n * 3.2 + 1.6; s = (L - 1) / 6; out = []; e = (L - 1.0 - n * s) / 2
    for y in (2.45, 5.05):
        out += holes(n, s, 3.7, 1.0, y, y + .28, 'plastic')
        for sg in (-1, 1):
            if e > .05: out.append(lit(bx((sg * (n * s + e) / 2, y + .14, 0), (e + .02, .28, 3.7), 'plastic'), .75))
            out.append(lit(rbox((0, y - .02, sg * 1.86), (L - .9, .62, .26), .10, 'plastic'), .85))
    out.append(rbox((0, .28, 0), (L - .5, .36, 4.0), .12, 'plastic', 2)); out += [lit(lathe([(.44, 1.12), (.72, 1.05), (.72, .84), (.5, .80)], 'plastic', 14, 'y', ((i - (n - 1) / 2) * s, 0, 0)), .8) for i in range(n)]
    for sg in (-1, 1):
        f = Field((-2.3, 2.3), (-.2, 6.6), (-.4, .4), .1); d2 = np.sqrt(np.maximum(np.abs(f.X) - 1.35, 0) ** 2 + np.maximum(np.maximum(f.Y - 5.4, .7 - f.Y), 0) ** 2) - .7; h = np.sqrt(np.maximum(np.abs(f.X) - .55, 0) ** 2 + (f.Y - 3.9) ** 2) - .55; h2 = np.sqrt(np.maximum(np.abs(f.X) - .7, 0) ** 2 + f.Y ** 2) - .45
        out.append(solid(f, smax(smax(smax(d2, -h, .1), -h2, .1), np.abs(f.Z) - .28, .14), 'plastic', 330, hard=60, longest=3).moved(rot('y', PI / 2), (sg * (L / 2 - .3), 0, 0)))
    return [col(p, BLUE) for p in out]
def standbase():      # rod at the origin, plate towards +X
    f = Field((-3, 12), (-.1, 2.6), (-5.3, 5.3), .15); d = smax(f.plan([(-2.6, -4.6, 1), (11.4, -4.2, 1.2), (11.4, 4.2, 1.2), (-2.6, 4.6, 1)], .5), np.abs(f.Y - .68) - .5, .3); d = smin(d, smax(np.sqrt(f.X ** 2 + f.Z ** 2) - 1.05, f.Y - 2.1, .3), .6)
    d = smax(d, -smax(f.plan([(1.9, -3.2, .6), (10.2, -2.9, .6), (10.2, 2.9, .6), (1.9, 3.2, .6)], .5), 1.02 - f.Y, .1), .1); d = np.maximum(d, .18 - f.Y)
    return [solid(f, d, 'iron', 700, hard=60, longest=5)] + [disc(.6, .3, 'rubber', 10, 'y', (x, .12, z)) for x in (-1.8, 10.4) for z in (-3.4, 3.4)] + wing((0, 1.55, .9), .5)
def rod(): return [lathe([(1.2, .55), (39.5, .55), (39.85, .42), (40, 0)], 'chrome', 14, 'y')]      # 40 high
def boss():      # boss head round a rod along Y, holding a rod along X at z = 0
    f = Field((-1.3, 2.6), (-1.5, 1.5), (-1.2, 1.2), .1); d = smin(f.box((.35, 0, 0), (1.35, 1.15, .82), .25), f.box((1.3, 0, .0), (.8, .8, .95), .25), .2)
    return [solid(f, d, 'iron', 420, hard=60, longest=2)] + wing((0, .1, .7), .62) + wing((1.35, .75, 0), .56, M=np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float))
def bosslie(): return [p.moved(rot('x', PI / 2), (0, .95, 0)) for p in boss()]
def clamp(L, R, turn=False):      # boss at the origin, two jaws with cork round something of radius R at x = L
    j = []
    for s in (-1, 1): j += [lit(tube([(-(R + .55) * cos(t), 0, s * (R + .55) * sin(t)) for t in np.linspace(-.1, 2.2, 9)], .30, 'iron', 8), .8), lit(tube([(-(R + .16) * cos(t), 0, s * (R + .16) * sin(t)) for t in np.linspace(.75, 2.1, 6)], .26, 'corky', 7), .7)]
    j += [lit(rbox((-R - 1.2, 0, 0), (1.5, 1.0, 1.5), .22, 'iron', 2), .9)] + wing((-R - 1.2, 0, .7), .42); M = rot('x', PI / 2) if turn else np.eye(3)
    return boss() + [lit(tube([(1.2, 0, 0), (L - R - 1.0, 0, 0)], .36, 'chrome', 10), .9)] + [p.moved(M, (L, 0, 0)) for p in j]
def ringclamp(): return boss() + [lit(tube([(1.2, 0, 0), (3.25, 0, 0)], .36, 'iron', 10), .9), ring(3.8, .34, 'iron', 0, 32, 8, (7, 0, 0))]
def tripod():      # ring at y = 14 with radius 5.6
    out = [ring(5.6, .38, 'iron', 14.0, 36, 8)]
    for k in range(3): a = k * TAU / 3; c, s = cos(a), sin(a); out += [tube([(5.55 * c, 13.9, 5.55 * s), (5.9 * c, 7, 5.9 * s), (6.45 * c, .40, 6.45 * s), (6.95 * c, .37, 6.95 * s)], .36, 'iron', 8, round_=.5), ball((5.55 * c, 13.8, 5.55 * s), .62, 'iron', 8, 6)]
    return out
def cork(): return [lathe([(0, 2.1), (0, 3.9), (.12, 4.05), (.95, 4.05), (1.1, 3.9), (1.1, 3.02), (.6, 2.45), (0, 2.1)], 'corky', 32, 'y', angle=30)]      # for a flask of radius 4.6


# ------------------------------------------------------------------ bottles and small vessels
def cap_():      # screw cap, fits a bottle 10 high: from y = 8.9 to 10.7
    return [fluted([(9.05, 1.40, 0), (9.2, 1.42, .03), (10.45, 1.36, .03), (10.66, 1.18, 0), (10.70, 0, 0)], 'dyed', 28, 14), lathe([(8.9, 1.24), (8.92, 1.38), (9.02, 1.38), (9.04, 1.2)], 'dyed', 14, 'y')]
def caplie(): return [p.moved(np.eye(3), (0, -8.9, 0)) for p in cap_()]
def dropper():      # food colouring in the instance's colour
    return [lathe([(0, 0), (0, .85), (.12, 1.05), (2.9, 1.05), (3.3, .85), (3.45, .5)], 'dyed', 18, 'y', angle=35), lit(col(lathe([(3.35, .75), (3.5, .82), (3.95, .80), (4.05, .62), (4.9, .30), (5.0, .18), (5.0, 0)], 'plastic', 14, 'y', angle=30), WHITE), .9), col(lathe([(.9, 1.07), (2.4, 1.07)], 'plastic', 18, 'y'), WHITE), lit(bx((0, 1.65, 1.085), (.9, .9, .02), 'dyed', skip=('-z',)), .9)]
def soap():      # washing-up liquid, 11.8 high
    f = Field((-2.6, 2.6), (-.1, 9.4), (-1.8, 1.8), .11); w = np.interp(f.Y, [0, .4, 2, 4.4, 6.4, 7.8, 8.6, 9.3], [2.0, 2.25, 2.3, 1.95, 2.1, 1.7, .95, .8]); q = np.interp(f.Y, [0, .4, 6.4, 7.8, 8.6, 9.3], [1.3, 1.5, 1.45, 1.25, .9, .8]); d = (np.sqrt((np.abs(f.X) / w) ** 2.6 + (np.abs(f.Z) / q) ** 2.6 + 1e-9) ** .77 - 1) * 1.1; d = smax(smax(d, f.Y - 9.2, .15), .02 - f.Y, .3); G = (.12, .66, .32)
    b = paint(solid(f, d, 'plastic', 1000, hard=60, longest=1.6), G, [(lambda x, y, z: np.minimum(1.6 - np.abs(x), 1.9 - np.abs(y - 3.7)), (.96, .95, .90)), (lambda x, y, z: .62 - np.hypot(x, y - 3.3), G)])
    return [b, lit(col(fluted([(9.0, .98, 0), (9.1, 1.0, .03), (10.0, .95, .03), (10.2, .75, 0), (10.6, .42, 0), (11.6, .34, 0), (11.75, 0, 0)], 'plastic', 28, 14), RED), .9)]
def tray(): return [col(lathe([(0, 0), (0, 9.0), (.2, 9.3), (.95, 9.75), (1.1, 9.72), (1.08, 9.5), (.35, 9.05), (.26, 8.8), (.26, 0)], 'plastic', 56, 'y'), (.55, .58, .62))]
def cylfoot(): return [col(hexring([(0, 3.75, 1), (.3, 3.85, 1), (.55, 3.7, 1), (.95, 2.6, 0), (1.25, 2.3, 0), (1.3, 1.92, 0)], 'plastic', 36), BLUE), lit(col(hexring([(20.4, 1.94, 0), (20.4, 2.75, 1), (21.0, 2.75, 1), (21.0, 1.94, 0)], 'plastic', 36), BLUE), .9)]
def washbottle():      # label sleeve of radius 3.74 between 3.9 and 8.1; nozzle towards +X
    b = lathe([(0, 0), (0, 3.3), (.15, 3.55), (.5, 3.68), (7.6, 3.68), (7.62, 3.68), (9.6, 3.66), (11.0, 3.45), (12.2, 2.85), (13.0, 2.1), (13.3, 1.75), (13.7, 1.7)], 'milky', 40, 'y'); b = paint(b, (.92, .94, .94), [(lambda x, y, z: 9.2 - y, (.74, .86, .93))])
    c = col(fluted([(13.4, 1.98, 0), (13.5, 2.05, .025), (14.7, 1.98, .025), (15.0, 1.7, 0), (15.25, .8, 0), (15.6, .45, 0)], 'plastic', 40, 20), BLUE); n = col(tube([(0, 15.3, 0), (0, 17.0, 0), (.5, 18.4, 0), (2.0, 19.0, 0), (3.6, 18.6, 0), (6.6, 17.2, 0)], [.42, .40, .38, .34, .28, .16], 'plastic', 10), WHITE); return [b, lit(c, .95), lit(n, .95)]
def teat(): return [col(lathe([(-2.2, 0), (-2.15, .4), (-1.8, .68), (-.4, .78), (.6, .66), (1.3, .52), (1.6, .62), (1.8, .6), (1.8, .4)], 'any', 14, 'x'), (.75, .16, .06))]
def bung():      # origin at the middle, 2.2 high, two holes on top; the wide end is the foot
    return [lathe([(-1.1, 0), (-1.1, 1.28), (-1.0, 1.4), (1.0, 1.12), (1.1, 1.02), (1.1, 0)], 'bung', 20, 'y', angle=30)] + [lit(disc(.24, .03, 'black', 10, 'y', (x, 1.10, 0)), .8) for x in (-.45, .45)] + [lit(ring(.27, .05, 'bung', 1.10, 10, 5, (x, 0, 0)), .9) for x in (-.45, .45)]
def spatula():      # lying along X, from -7 to 9.6, y = 0 is the axis of the shaft
    f = Field((-7.6, 10), (-.6, .6), (-1.1, 1.1), .08); w = np.interp(f.X, [-7.4, -6.6, -5, -4.4, 3.6, 5, 9, 9.7], [.35, .72, .62, .24, .24, .72, .74, .5]); h = np.interp(f.X, [-7.4, -5, -4.4, 3.6, 5, 9.7], [.12, .14, .22, .22, .12, .10]); bend = .012 * np.maximum(f.X - 6, 0) ** 2 + .03 * np.maximum(-5.2 - f.X, 0) ** 2
    d = (np.sqrt((np.abs(f.Z) / w) ** 3 + (np.abs(f.Y - bend) / h) ** 3 + 1e-9) ** .67 - 1) * .13; return [solid(f, smax(d, np.abs(f.X - 1.15) - 8.5, .3), 'chrome', 420, hard=60, longest=3)]


# ------------------------------------------------------------------ crystals
def crystal(k):      # copper sulfate: slanted prisms with cut corners, about 2.6 x 1.6; lying at different angles
    g = np.random.default_rng(900 + k); P = np.array([(-1, -.62), (.55, -.70), (1, -.1), (.80, .62), (-.62, .66), (-1.05, .05)]) * (1.0 + g.uniform(-.1, .1, (6, 1))); h = .62 + g.uniform(-.08, .1); a, b = .28, .12
    V = [(x * .93 - a, -h, z * .93 - b) for x, z in P] + [(x, -h * .55, z) for x, z in P] + [(x + a * .8, h * .55, z + b) for x, z in P] + [(x * .74 + a, h, z * .70 + b) for x, z in P] + [(a, h, b)]; F = []
    for r in range(3):
        for i in range(6): j = (i + 1) % 6; q = r * 6; F += [[q + i, q + 6 + j, q + j], [q + i, q + 6 + i, q + 6 + j]]
    F += [[24, 18 + (i + 1) % 6, 18 + i] for i in range(6)]
    V = np.array(V) * (1.35, 1, 1); p = smooth_part(V, F, 'shiny', 5).moved(rot('x', (.35, -.5, .15, 1.2)[k]) @ rot('z', (.25, -.3, .5, -.15)[k])); p.lit = .8; c = p.V[p.F]; n = np.cross(c[:, 1] - c[:, 0], c[:, 2] - c[:, 0]); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
    p.C = np.clip(np.tile((.78 + .22 * n[:, 1] + .16 * n[:, 0] + g.uniform(-.06, .06, len(n)))[:, None, None], (1, 3, 3)), .35, 1); return [p]


# ------------------------------------------------------------------ paper, plastic boxes
def notebook():      # hardcover, 12.6 x 9.4, middle at the origin; upper face at y = -0.05, the print lies on it
    out = [lit(rbox((0, -.13, 0), (12.6, .16, 9.4), .06, 'cover'), .95), rbox((0, -1.0, 0), (12.6, .16, 9.4), .06, 'cover'), lit(tube([(-6.22, -.56, -4.68), (-6.22, -.56, 4.68)], .50, 'cover', 12), .9)]
    pg = rbox((.15, -.565, 0), (11.7, .74, 8.9), .03, 'paper')
    for h in (.36, .56, .76): pg = split(pg, lambda x, y, z: y + h, 0.)
    out.append(facet(pg, lambda x, y, z: np.array((.93, .90, .82)) * (.84 + .16 * (int(math.floor((y + 2) / .2)) % 2))))
    return out + [lit(col(bx((4.9, -.57, s * 4.72), (.55, 1.08, .04), 'any'), (.62, .10, .10)), .9) for s in (-1, 1)] + [lit(col(bx((7.0, -.6, 1.6), (2.6, .04, .5), 'any'), YEL), .9)]      # elastic band, bookmark
def tipbase():      # box of pipette tips under the raised end of the notebook, 2 x 1.95 x 7.5
    return [col(rbox((0, .72, 0), (2.0, 1.44, 7.5), .18, 'plastic', 2), BLUE), lit(col(rbox((0, 1.62, 0), (1.96, .62, 7.4), .16, 'plastic', 2), (.55, .75, .95)), .9), lit(col(rbox((0, 1.38, 3.74), (.8, .7, .18), .06, 'plastic'), (.9, .92, .94)), .9)] + [lit(col(bx((s * 1.0, .72, z), (.06, .9, .3), 'any'), (.07, .28, .62)), .8) for s in (-1, 1) for z in (-2.4, -1.2, 0, 1.2, 2.4)]
def tipbox():      # open box 12 x 4.5 x 8.5 with its lid folded back; wells at -4.9 + 1.4 i, -3.5 + 1.4 j
    out = [col(rbox((0, 2.1, 0), (12, 4.2, 8.5), .38, 'plastic', 2), BLUE), lit(col(rbox((0, 4.33, 0), (11.3, .34, 7.9), .10, 'plastic'), (.86, .89, .92)), .95)] + [lit(disc(.50, .03, 'black', 8, 'y', (-4.9 + 1.4 * i, 4.505, -3.5 + 1.4 * j)), .8) for i in range(8) for j in range(6)]
    out += [lit(col(bx((x, 2.0, s * 4.26), (.35, 2.6, .06), 'any'), (.07, .28, .62)), .8) for x in np.linspace(-4.6, 4.6, 9) for s in (-1, 1)]
    f = Field((-6.3, 6.3), (-.2, 3.2), (-4.6, 4.6), .16); d = smax(f.box((0, 1.5, 0), (6.0, 1.5, 4.25), .4), -f.box((0, 0, 0), (5.72, 2.75, 3.97), .3), .06); d = np.maximum(d, -f.Y); a = 1.95      # lid turned back round its lower back edge
    M = rot('x', -a); return out + [lit(col(solid(f, d, 'plastic', 700, hard=60, longest=8), (.62, .80, .95)).moved(np.eye(3), (0, 0, 4.25)).moved(M, (0, 4.35, -4.3)), .9)]
def tiptop(): return [lathe([(-.4, .42), (0, .50), (.52, .56), (.60, .52), (.60, .40), (.1, .34)], 'dyed', 10, 'y', angle=30)]
def tip(): return [lathe([(-1.5, .08), (1.0, .36), (1.05, .44), (1.5, .46), (1.5, .34), (1.0, .30)], 'dyed', 10, 'x', angle=30)]      # lying along X
H = lambda x: .62 + .55 * np.exp(-((np.abs(x) - 3.2) / 4.2) ** 2) * (1 - np.exp(-np.abs(x) / .55))      # height of the pages over the distance from the gutter; the same line stands in the game file
def openbook():      # 30 x 21, the written page of the game lies 0.03 above
    xs = np.r_[np.linspace(-14.6, -5, 7), np.linspace(-4, 4, 17), np.linspace(5, 14.6, 7)]; n = len(xs); PG = np.array((.93, .90, .82)); out = [rbox((s * 7.6, .11, 0), (15.1, .22, 21.2), .07, 'cover') for s in (-1, 1)]
    out.append(lit(sheet([[(x, H(x), k) for x in xs] for k in np.linspace(-10.2, 10.2, 3)], 'paper', angle=50), .95))
    for s in (-1, 1):
        p = grid_part([np.stack([xs, .2 + (H(xs) - .2) * t, np.full(n, s * 10.2)], 1) for t in (0, .25, .5, .75, 1)], 'paper', 40, flip=s < 0); out.append(lit(facet(p, lambda x, y, z: PG * (.80 + .2 * (int(4 * (y - .2) / max(.01, H(x) - .2)) % 2))), .8))
        out.append(lit(facet(join([bx((s * 14.6, .2 + (i + .5) * .105, 0), (.04, .105, 20.4), 'paper') for i in range(4)]), lambda x, y, z: PG * (.80 + .2 * (int((y - .2) / .105) % 2))), .8))
    return out + [lit(col(tube([(0, .66, 9), (.15, .72, 10.3), (.5, .2, 11.2), (1.1, .12, 12.6), (.8, .1, 13.8)], [.16, .16, .16, .16, .14], 'any', 5), RED), .8)]
def pencil():      # along X, 14 long, point at +X, lying on a flat side
    M = np.array([[0, 1, 0], [-1, 0, 0], [0, 0, 1]], float); h = lambda rows, m, c: lit(col(hexring(rows, m, 18), c), .95); E = (.92, .88, .75)
    return [p.moved(M, (0, .38, 0)) for p in [h([(-6.2, .42, 1), (4.7, .42, 1)], 'plastic', (.78, .16, .10)), h([(4.7, .42, 1), (6.4, .13, 0)], 'wood', (.86, .68, .44)), h([(6.4, .13, 0), (6.95, 0, 0)], 'any', (.09, .09, .1)), h([(-6.9, 0, 0), (-6.88, .3, 0), (-6.7, .40, 0), (-6.6, .43, 0), (-6.2, .43, 0)], 'plastic', E)]]


# ------------------------------------------------------------------ instruments
def balance():      # 18 x 5 x 24, pan at y = 5.85 above (0, -2); the display (9 x 2.25) lies at y = 5.17, z = 9.6
    out = [col(rbox((0, 2.75, 0), (18, 4.42, 24), 1.0, 'plastic', 3), (.88, .90, .91))]
    out += [lit(col(rbox((0, 4.98, 9.6), (15.4, .16, 3.6), .07, 'plastic'), (.10, .11, .13)), .95)] + [lit(col(rbox((s * 6.3, 5.09, 9.6 + z), (1.7, .12, .9), .05, 'plastic'), c), .95) for s, z, c in ((-1, -.75, (.72, .75, .78)), (-1, .75, (.72, .75, .78)), (1, -.75, (.72, .75, .78)), (1, .75, ORANGE))]
    out += [lathe([(4.9, 8.1), (5.12, 8.1), (5.22, 7.95), (5.22, 7.75), (5.0, 7.6)], 'steel', 48, 'y', (0, 0, -2)), lathe([(4.9, 1.3), (5.5, 1.3), (5.52, 6.8), (5.62, 7.0), (5.82, 7.0), (5.88, 6.85), (5.85, 6.6), (5.85, 0)], 'chrome', 48, 'y', (0, 0, -2))]
    return out + [disc(.95, .8, 'rubber', 12, 'y', (x, .4, z)) for x in (-6.8, 6.8) for z in (-9.6, 9.6)] + [lathe([(4.9, .75), (5.05, .75), (5.1, .55)], 'chrome', 14, 'y', (7.3, 0, -10.2)), lit(col(disc(.52, .06, 'plastic', 14, 'y', (7.3, 5.02, -10.2)), (.55, .85, .30)), .95)]
def boat():      # weighing boat 6 x 6, 1.2 high, open
    f = Field((-3.5, 3.5), (-.1, 1.5), (-3.5, 3.5), .11); w = 2.1 + .62 * f.Y; r2 = np.sqrt(np.maximum(np.abs(f.X) - w + .6, 0) ** 2 + np.maximum(np.abs(f.Z) - w + .6, 0) ** 2) - .6; d = smax(r2, np.abs(f.Y - .62) - .6, .1); return [solid(f, smax(d, -np.maximum(r2 + .16, .16 - f.Y), .05), 'ptfe', 620, hard=70, longest=2.5)]
def mortar():      # with the pestle leaning towards +X
    def spout(p):      # lip pulled out at -X
        V = p.V.copy(); k = np.clip((V[:, 1] - 3.6) / 1.2, 0, 1) * np.exp(-(np.arctan2(V[:, 2], -V[:, 0]) / .30) ** 2); r = np.hypot(V[:, 0], V[:, 2]); V[:, 0] *= 1 + .14 * k; V[:, 1] -= .25 * k * (r > 4); p.V = V; return p
    o = spout(lathe([(0, 0), (0, 3.2), (.15, 3.45), (.7, 3.35), (1.0, 3.7), (1.9, 4.9), (3.2, 5.5), (4.6, 5.75), (4.85, 5.7), (4.9, 5.5), (4.75, 5.3)], 'ceram', 44, 'y')); i = spout(lathe([(4.75, 5.3), (3.6, 5.0), (2.5, 4.35), (1.7, 3.3), (1.3, 1.8), (1.2, 0)], 'bisque', 44, 'y'))
    f = Field((-4.6, 4.6), (1.2, 3.6), (-4.6, 4.6), .16); d = f.ball((-.3, 1.0, .2), 1, (3.9, 1.75, 3.8)) + .10 * np.sin(f.X * 2.3) * np.sin(f.Z * 2.7 + 1); q = solid(f, np.maximum(d, 1.35 - f.Y), 'powder', 500, sym=False, hard=70, longest=2)
    return [o, i, q, lathe([(-.95, 0), (-.9, .7), (-.5, 1.3), (.2, 1.5), (1.0, 1.35), (1.7, .95), (2.4, .74), (7.6, .62), (8.6, .82), (9.2, .85), (9.6, .6), (9.7, 0)], 'ceram', 22, 'y').moved(rot('z', -.92), (1.1, 2.5, 0))]
def goggles():      # frame round the lens (part of a cylinder of radius 6.5 round Y from -1.3 to 1.3 about +Z, 3.4 high), origin at the middle of the cylinder
    P = lambda t, y, r=6.5: (r * sin(t), y, r * cos(t)); t = np.linspace(-1.3, 1.3, 23); nose = lambda a: -1.72 + 1.0 * math.exp(-(a / .16) ** 2); up = [P(a, 1.72) for a in t]; lo = [P(a, nose(a)) for a in t[::-1]]
    out = [col(tube(up + lo, .40, 'plastic', 8, closed=True), BLUE), col(tube([P(a, nose(a), 6.1) for a in np.linspace(-.42, .42, 13)], .42, 'plastic', 8), (.30, .55, .88))]
    for s in (-1, 1): out += [lit(col(rbox(P(s * 1.38, 0, 6.35), (.5, 2.9, 1.5), .16, 'plastic', 2, M=rot('y', s * 1.38 + PI / 2)), BLUE), .95)] + [lit(bx(P(s * (.80 + .11 * k), 2.0, 6.45), (.30, .28, .5), 'black', M=rot('y', s * (.80 + .11 * k))), .7) for k in range(4)]
    a = np.linspace(1.45, TAU - 1.45, 19); u = (a - 1.45) / (TAU - 2.9) * PI; R = 6.4 - 1.3 * np.sin(u) * (1 + .12 * np.sin(5 * a)); y = -.75 - .6 * np.sin(u)
    band = lambda h, dr: np.stack([(R + dr) * np.sin(a), y + h, (R + dr) * np.cos(a)], 1); return out + [lit(col(grid_part([band(-.62, .07), band(.62, .07), band(.62, -.07), band(-.62, -.07), band(-.62, .07)], 'any', 30), (.10, .11, .14)), .85)]


# ------------------------------------------------------------------ water, heat
def sink():      # basin rim 14 x 12 on the bench, dark inside with a strainer
    def loop(a, b, r, y): t = [(sx * (a - r) + r * cos(q), y, sz * (b - r) + r * sin(q)) for sx, sz, q0 in ((1, 1, 0), (-1, 1, PI / 2), (-1, -1, PI), (1, -1, PI * 1.5)) for q in np.linspace(q0, q0 + PI / 2, 7)]; return np.array(t + t[:1])
    rim = grid_part([loop(7, 6, 1.6, 0), loop(7, 6, 1.6, .38), loop(6.85, 5.85, 1.5, .52), loop(6.3, 5.3, 1.2, .52), loop(6.15, 5.15, 1.1, .42), loop(5.95, 4.95, 1.0, .20)], 'steel', 40); floor = grid_part([loop(5.95, 4.95, 1.0, .20), loop(4, 3.4, 1.4, .12), loop(1.3, 1.3, 1.29, .09)], 'steel', 40)
    if rim.N[..., 1].sum() < 0: rim, floor = [Part(p.V, p.F[:, ::-1], -p.N[:, ::-1], p.mat) for p in (rim, floor)]
    floor.tint(lambda x, y, z: np.outer(.26 + .16 * (np.maximum(np.abs(x) / 5.95, np.abs(z) / 4.95)) ** 3, (.74, .76, .80))); floor.lit = .9
    return [rim, floor, lathe([(.10, 1.5), (.22, 1.45), (.24, 1.1), (.16, 1.0), (.16, 0)], 'chrome', 20, 'y')] + [lit(disc(.14, .04, 'black', 6, 'y', (.6 * cos(a), .17, .6 * sin(a))), .8) for a in np.linspace(0, TAU, 7)[:-1]]
def swan():      # tap on the back edge: foot at the origin, outlet with a hose nozzle at z = 15, y = 17.4
    p = [(0, 1, 0), (0, 11, 0), (0, 21, 0)] + [(0, 21 + 4.5 * sin(a), 7.5 - 7.5 * cos(a)) for a in np.linspace(.2, PI, 13)] + [(0, 20.2, 15)]
    return [lathe([(0, 1.9), (.35, 1.9), (.6, 1.5), (2.6, 1.3), (2.9, 1.0), (3.1, .8)], 'chrome', 24, 'y'), lit(tube(p, .72, 'chrome', 14), .95), lathe([(17.4, 0), (17.4, .30), (18.4, .44), (18.45, .60), (19.2, .52), (19.25, .68), (20.0, .62), (20.1, .95), (20.7, .95), (20.8, .7)], 'chrome', 16, 'y', (0, 0, 15), 25), lathe([(9.9, .74), (10.1, 1.1), (13.6, 1.1), (13.8, .74)], 'chrome', 20, 'y'),
            lathe([(.8, .75), (2.2, .7), (2.3, .5)], 'chrome', 14, 'x', (0, 11.8, 0)), lit(col(fluted([(2.2, .9, 0), (2.3, 1.12, .08), (3.3, 1.12, .08), (3.5, .9, 0), (3.52, 0, 0)], 'plastic', 36, 6, axis='x', c=(0, 11.8, 0)), BLUE), .95)]
def mantle():      # heating mantle for a flask of radius 5.4 whose middle is at y = 10.2
    return [col(lathe([(0, 0), (0, 6.2), (.3, 6.6), (5.6, 6.6), (6.6, 6.2), (6.9, 5.7), (6.9, 4.4)], 'plastic', 40, 'y'), (.30, .33, .38)), lathe([(6.95, 5.75), (7.1, 5.3), (6.8, 4.5)], 'bisque', 36, 'y')] + [lit(p.moved(rot('x', PI / 2), (0, 2.6, 6.5)), .95) for p in knob()] + [lit(disc(.3, .1, 'plastic', 8, 'z', (2.6, 2.6, 6.1)), .9)]


PROPS = dict(bburner=bburner, turret=turret, gastap=gastap, match=match, stircase=stircase, knob=knob, stirbar=stirbar, vstirrer=vstirrer, rack6=lambda: rack(6), rack5=lambda: rack(5), standbase=standbase, rod=rod, bosslie=bosslie, clampb=lambda: clamp(6.27, .75), clampl=lambda: clamp(10.8, 1.75), clamph=lambda: clamp(7.27, 2.0, True), ringclamp=ringclamp, tripod=tripod, cork=cork,
             cap=cap_, caplie=caplie, dropper=dropper, soap=soap, tray=tray, cylfoot=cylfoot, washbottle=washbottle, teat=teat, bung=bung, spatula=spatula, crystal0=lambda: crystal(0), crystal1=lambda: crystal(1), crystal2=lambda: crystal(2), crystal3=lambda: crystal(3),
             notebook=notebook, tipbase=tipbase, tipbox=tipbox, tiptop=tiptop, tip=tip, openbook=openbook, pencil=pencil, balance=balance, boat=boat, mortar=mortar, goggles=goggles, sink=sink, swan=swan, mantle=mantle)
