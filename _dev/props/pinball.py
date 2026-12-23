"""Pinball Wizard: the parts on the playfield (posts, lamps, bumpers, flippers, targets, ramp), toys, and the machines standing around in the arcade.
In table units (about 1 cm). Foot at y = 0 unless noted; writing comes from the game."""
from vh_lib import *
from garden import sheet, join, split, paint, align
from gingerbread import col, facet, bx
from toybox import cap, extr
from fouer import lit
from workshop import hexring
cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing: strength / 4 in the place of the roughness)
MAT.update(chrome=((.90, .92, .96), .13, .74, .5, 0), steel=((.70, .72, .77), .30, .62, 0, 0), black=((.075, .065, .09), .32, 0, .6, 0), mattb=((.06, .055, .07), .7, 0, 0, 0), plas=((.95, .93, .90), .24, 0, .85, 0), dyed=((1, 1, 1), .22, 0, .9, 1),
           rubber=((.94, .92, .88), .55, 0, .2, 0), redrub=((.76, .05, .08), .48, 0, .3, 0), lamp=((1, .80, .50), .55, 0, 0, 20), soft=((1, .84, .62), .16, 0, 0, 20), cyan=((.25, .85, 1), .38, 0, 0, 20), pink=((1, .22, .62), .38, 0, 0, 20), amb=((1, .55, .10), .42, 0, 0, 20),
           cab=((.115, .095, .15), .42, .05, .45, 0), trim=((1, 1, 1), .35, 0, .5, 1), brass=((.90, .70, .32), .22, .72, .4, 0), glassy=((.10, .12, .20), .05, .1, 1, 0))
RED, YEL, WHITE, BLUE = (.82, .07, .09), (1, .76, .08), (.96, .95, .92), (.10, .42, .95)
STAR = lambda R, r, a0=PI / 2, n=5: [(cos(a0 + i * PI / n) * (r if i % 2 else R), sin(a0 + i * PI / n) * (r if i % 2 else R)) for i in range(2 * n)]
TOX = np.array([[0, 0, 1], [0, 1, 0], [-1, 0, 0]], float)      # +Z turned to +X
TOY = np.array([[1, 0, 0], [0, 0, 1], [0, -1, 0]], float)      # +Z turned to +Y


def plate(P, y0, y1, mat, c=None): return extr([(x, -z) for x, z in P], y0, y1, mat, c).moved(TOY)      # outline (x, z) lying flat
def fluted(rows, mat, n, k, axis='y', c=(0, 0, 0), ang=30):      # rows (height, radius, depth of the flutes), k flutes
    t = np.linspace(0, TAU, n + 1); return grid_part([np.stack(AX[axis](np.full(n + 1, h), r * (1 + d * np.cos(k * t)) * np.cos(t), r * (1 + d * np.cos(k * t)) * np.sin(t)), 1) + c for h, r, d in rows], mat, ang)
def screwhead(x, y, z, r=.42, mat='chrome'): return [lathe([(0, r), (.12, r), (.26, r * .62), (.28, 0)], mat, 8, 'y', (x, y, z)), bx((x, y + .285, z), (r * 1.05, .02, r * .22), 'mattb', skip=('-y', '-x', '+x', '-z', '+z'))]
def acorn(x, y, z, r=.62, mat='chrome'):
    p = hexring([(0, r * 1.45, 0), (.10, r * 1.45, 0), (.10, r * 1.12, 1), (.42, r * 1.12, 1), (.52, r * .86, 0), (.72, r * .62, 0), (.80, 0, 0)], mat, 12); return p.moved(t=(x, y, z))


# ------------------------------------------------------------------ small parts
def post(): return [fluted([(0, 1.12, 0), (.32, 1.12, 0), (.45, .92, .10), (1.05, .92, .10), (1.08, .72, 0), (2.2, .72, 0), (2.24, .92, .10), (4.9, .80, .10), (5.2, .74, 0), (5.5, .70, 0), (5.5, 0, 0)], 'dyed', 12, 6)]
def nut(): return [acorn(0, 0, 0)]
def ring(): t = np.linspace(TAU, 0, 9); return [grid_part([np.stack(AX['y'](np.full(17, .44 * sin(a)), (1.16 - .42 * cos(a)) * np.cos(g), (1.16 - .42 * cos(a)) * np.sin(g)), 1) for a in t for g in [np.linspace(0, TAU, 17)]], 'rubber', 60)]
def bulb(): return [lathe([(0, .52), (.12, .60), (.42, .60), (.46, .42), (.6, .36)], 'black', 8, 'y'), lathe([(.5, .30), (.72, .42), (1.1, .52), (1.45, .44), (1.68, .22), (1.74, 0)], 'lamp', 8, 'y', angle=60)]
def railpost():      # 3.3 high, wires at 1.4 and 3.0
    return [lathe([(0, .72), (.22, .72), (.30, .34), (1.18, .28), (1.24, .46), (1.56, .46), (1.62, .28), (2.76, .28), (2.82, .46), (3.16, .46), (3.3, .26), (3.34, 0)], 'chrome', 8, 'y', angle=30)]
def lane():      # guide between two lanes, 13.4 long along X
    f = Field((-6.9, 6.9), (-.1, 2.5), (-1.1, 1.1), .1); d2 = np.sqrt(np.maximum(np.abs(f.X) - 5.75, 0) ** 2 + f.Z ** 2) - .95; d = smax(d2, np.abs(f.Y - 1.15) - 1.15, .22); d = smax(d, -smax(d2 + .34, 1.75 - f.Y, .1), .08)
    return [solid(f, d, 'dyed', 420, longest=5), lit(lathe([(1.75, .30), (3.1, .30)], 'chrome', 8, 'y', (-5.0, 0, 0)), .7), lit(lathe([(1.75, .30), (3.1, .30)], 'chrome', 8, 'y', (5.0, 0, 0)), .7), tube([(-6.4, 2.35, 0), (-5.8, 3.2, 0), (5.8, 3.2, 0), (6.4, 2.35, 0)], .28, 'chrome', 8, round_=.6),
            lit(bx((0, 1.80, 0), (9.4, .06, .9), 'cyan', skip=('-y',)), .8)]
def rollover(): return [plate([(-3.4, -.34), (3.4, -.34), (3.4, .34), (-3.4, .34)], .03, .06, 'mattb'), tube([(-2.7, -.1, 0), (-1.7, .55, 0), (1.7, .55, 0), (2.7, -.1, 0)], .17, 'chrome', 6, round_=.6)]


# ------------------------------------------------------------------ bumpers, targets, slingshots, flippers
def bumper():
    n = 40; out = [lathe([(0, 7.9), (.28, 7.9), (.62, 7.62), (.72, 7.2), (.72, 5)], 'black', n, 'y'), lathe([(.75, 7.25), (1.15, 7.42), (1.55, 7.30)], 'chrome', n, 'y')]
    sk = fluted([(1.3, 7.05, .008), (1.7, 7.0, .012), (2.5, 6.2, .02), (2.95, 5.3, .03), (3.0, 4.6, 0)], 'plas', 48, 12); out.append(col(sk, BLUE))
    out += [lit(fluted([(2.6, 4.9, .012), (5.7, 4.62, .012)], 'plas', 48, 24), .8), lathe([(5.6, 4.7), (5.75, 5.25), (6.15, 5.35), (6.25, 4.9)], 'lamp', 32, 'y')]
    for k in range(3): out += screwhead(7.55 * cos(k * TAU / 3 + 1.2), .42, 7.55 * sin(k * TAU / 3 + 1.2), .34)
    for k in range(6): a = k * TAU / 6 + .2; out.append(ball((6.3 * cos(a), 2.45, 6.3 * sin(a)), .38, 'soft', 8, 4, lo=0))
    return out
def bumpring():      # turned: up is -Z (the game turns it upright every frame)
    p = [lathe([(-.45 * cos(t), 5.62 + .5 * sin(t)) for t in np.linspace(-PI, PI, 9)], 'chrome', 40, 'y', angle=60)] + [lathe([(-.2, .30), (3.1, .30)], 'steel', 8, 'y', (5.45 * s, 0, 0)) for s in (-1, 1)]
    return [q.moved(rot('x', -PI / 2)) for q in p]
def bumpcap():      # origin at its underside, dome in the instance's colour, star and rim white and chrome
    n = 40; dome = lathe([(-.1, 0), (-.1, 6.5), (.05, 6.7), (.42, 6.62), (.95, 5.9), (1.35, 4.6), (1.62, 2.6), (1.7, 0)], 'dyed', n, 'y', angle=45)
    dome.tint(lambda x, y, z: np.outer(np.where((np.hypot(x, z) > 5.6), .55, 1.0), (1, 1, 1)))
    out = [dome, lathe([(-.2, 6.45), (-.12, 6.86), (.12, 6.92), (.30, 6.72)], 'chrome', n, 'y')]
    H = lambda r: np.interp(r, [0, 2.6, 4.6, 5.9], [1.7, 1.62, 1.35, .95]); P = STAR(5.5, 2.35, -PI / 2); V, F = [(0, H(0) + .30, 0)], []
    for x, z in P: r = math.hypot(x, z); V += [(x * .93, H(r) + .24, z * .93), (x, H(r) + .02, z)]
    for i in range(10): j = (i + 1) % 10; a, b, c, d = 1 + 2 * i, 2 + 2 * i, 1 + 2 * j, 2 + 2 * j; F += [[0, c, a], [a, c, d], [a, d, b]]
    out.append(lit(smooth_part(V, F, 'plas', 30), .6)); out.append(ball((0, H(0) + .22, 0), 1.25, 'dyed', 16, 4, (1, .5, 1), lo=0)); out.append(lathe([(H(0) + .2, 1.55), (H(0) + .42, 1.5), (H(0) + .42, 1.2)], 'brass', 16, 'y')); return out
def target():      # origin at the middle, face at +X
    b = rbox((0, 0, 0), (1.05, 5.0, 4.4), .22, 'plas', 2); out = [col(b, YEL), col(extr(STAR(1.75, .75), .46, .72, 'plas'), RED).moved(TOX, (0, .15, 0))]
    out += [col(rbox((.5, y, 0), (.22, .22, 3.8), .08, 'plas'), RED) for y in (-2.05, 2.1)] + [col(rbox((.5, .02, z), (.22, 4.1, .22), .08, 'plas'), RED) for z in (-1.85, 1.85)]; return out
def bank():      # low housing of the four targets; origin at the middle of the turn, angles 150, 170, 190, 210 degrees
    out = []; A = lambda r, a: (r * cos(a), r * sin(a))
    def arc(r0, r1, y, mat, a0=139, a1=221, n=16):
        t = np.radians(np.linspace(a0, a1, n + 1)); f = lambda r, h: np.stack([r * np.cos(t), np.full(n + 1, h), r * np.sin(t)], 1); p = grid_part([f(r1, 0), f(r1, y - .12), f(r1 - .12, y), f(r0 + .12, y), f(r0, y - .12), f(r0, 0)], mat, 30); return p
    def out_(p): c = p.V[p.F].mean(1); n = np.cross(p.V[p.F][:, 1] - p.V[p.F][:, 0], p.V[p.F][:, 2] - p.V[p.F][:, 0]); return p if n[:, 1].sum() > 0 else Part(p.V, p.F[:, ::-1], -p.N[:, ::-1], p.mat)
    out += [lit(out_(arc(14.0, 14.3, .3, 'black')), .4), lit(out_(arc(11.6, 12.65, .9, 'black')), .4), lit(out_(arc(11.95, 12.3, 1.05, 'chrome')), .5)]
    for a in (140, 160, 180, 200, 220): x, z = A(13.45, math.radians(a)); out.append(rbox((x, .42, z), (1.4, .8, .75), .1, 'black', M=rot('y', -math.radians(a)))); out += screwhead(x, .80, z, .26)
    return out


def band(z):      # rubber round the three posts of a slingshot; z = -1 north, 1 south; in the game's place
    Q = [(-60, 11 * z), (-48, 31.8 * z), (-66, 30 * z)]; m = np.mean(Q, 0); P = []; Q = sorted(Q, key=lambda q: math.atan2(q[1] - m[1], q[0] - m[0])); r = 1.25
    for i in range(3):
        a, q, b = (np.array(Q[(i + k) % 3], float) for k in (-1, 0, 1)); u, v = q - a, b - q; n0, n1 = [np.array([w[1], -w[0]]) / np.linalg.norm(w) for w in (u, v)]; t0 = math.atan2(n0[1], n0[0]); d = (math.atan2(n1[1], n1[0]) - t0) % TAU
        P += [(q[0] + r * cos(t0 + d * k / 5), 1.6, q[1] + r * sin(t0 + d * k / 5)) for k in range(6)]
    return [tube(P, .52, 'rubber', 8, closed=True)]
def slinggear(z):      # what is under the printed cover: kicker arm, leaf switches, coil bracket
    a, b = np.array((-60, 11 * z)), np.array((-48, 31.8 * z)); m = (a + b) / 2; d = (b - a) / np.linalg.norm(b - a); n = np.array((d[1], -d[0])) * z; M = np.array([[n[0], 0, d[0]], [0, 1, 0], [n[1], 0, d[1]]]); M = M if np.linalg.det(M) > 0 else M @ MZ; at = lambda ps: [p.moved(M, (m[0], 0, m[1])) for p in ps]
    # local: +X out through the rubber, Z along it
    return at([rbox((-4.2, .55, 0), (3.4, 1.1, 3.2), .12, 'steel'), lathe([(-1.5, 0), (-1.5, .9), (1.5, .9), (1.5, 0)], 'brass', 12, 'x', (-4.2, 1.9, 0)), lit(bx((-1.6, 1.5, 0), (3.2, .5, .5), 'steel'), .7), rbox((-.05, 1.6, 0), (.5, 1.5, 2.2), .12, 'redrub')]
              + [q for s in (-1, 1) for q in (bx((-.65, 1.5, 6 * s), (.10, 2.6, .7), 'brass'), bx((-1.1, 1.3, 6 * s), (.10, 2.2, .7), 'brass'), rbox((-.9, .35, 6 * s), (1.0, .7, 1.1), .1, 'black'))])


def flipper():      # pivot at the origin, 24 long along X
    L = 24; b = math.acos(1.4 / L); t = np.r_[np.linspace(-b, b, 13), np.linspace(b, TAU - b, 21), TAU - b][::-1]      # round the pivot, then round the tip
    def row(y, g):
        tip = np.r_[np.ones(13), np.zeros(21), 1][::-1] > 0; r = np.where(tip, 1.6, 3.0) + g; r = np.maximum(r, 0); q = np.stack([np.where(tip, L, 0) + r * np.cos(t), np.full(35, y), r * np.sin(t)], 1); return q
    skin = lambda rows, m, a: grid_part([row(*q) for q in rows], m, a)
    body = skin([(.4, -.9), (.4, -.25), (.62, .05), (3.05, .05), (3.32, -.04), (3.46, -.22), (3.5, -.45), (3.5, -9)], 'plas', 50); rub = skin([(.78, -.2), (.80, .30), (1.0, .55), (1.35, .64), (1.85, .64), (2.2, .55), (2.4, .30), (2.42, -.2)], 'redrub', 60)
    return [lit(col(body, WHITE), .5), lit(rub, .45), lathe([(3.4, 1.75), (3.62, 1.7), (3.7, 1.45), (3.7, 0)], 'chrome', 20, 'y'), acorn(0, 3.68, 0, .72)]


# ------------------------------------------------------------------ spinner, ramp, plunger, drain
HWS = 9.6
def spinframe():
    out = []
    for s in (-1, 1):
        out += [lathe([(0, 1.35), (.25, 1.35), (.38, 1.0), (.6, .66), (.9, .52), (4.4, .50), (4.45, .72), (4.95, .72), (5.0, .50), (9.0, .46), (9.05, .82), (10.2, .82), (10.35, .55), (10.7, .42), (10.9, 0)], 'chrome', 12, 'y', (0, 0, s * HWS), 30)]
        out += [q for k in range(3) for q in screwhead(1.05 * cos(k * TAU / 3), .24, s * HWS + 1.05 * sin(k * TAU / 3), .2, 'steel')] + [disc(.62, .3, 'redrub', 12, 'z', (0, 9.6, s * (HWS - .95)))]
    return out + [lit(tube([(0, 9.6, -HWS), (0, 9.6, HWS)], .24, 'steel', 8, caps=False), .8)]
def spinflag():      # rim of the turning plate, its axle at the origin; the plate itself hangs from -.2 to -4.8
    w = HWS - 1.3; return [tube([(0, -.25, -w), (0, -4.8, -w), (0, -4.8, w), (0, -.25, w)], .30, 'chrome', 8, closed=True, round_=None), lathe([(-w - .2, 0), (-w - .2, .48), (w + .2, .48), (w + .2, 0)], 'chrome', 12, 'z'), *[rbox((0, -.7, z), (.62, 1.1, 1.1), .12, 'steel') for z in (-5, 5)]]
def rampframe():      # LEN 14 along X, 3.8 high at +7, 13.6 wide
    out = []; Y = lambda x: 3.8 * (x + 7) / 14
    for s in (-1, 1):
        z = s * 7.05; out.append(tube([(-7.9, .25, z), (-7.0, 2.3, z), (6.8, 6.05, z), (7.7, 4.0, z)], .34, 'chrome', 10, round_=1.1))
        for x in (-3.4, .4, 4.2, 7.0): out.append(lit(lathe([(0, .72), (.2, .72), (.3, .34), (Y(x) + 2.2, .30)], 'chrome', 8, 'y', (x, 0, z)), .7))
        for x in (-5.2, -1.5, 2.3, 6.0): out += [p.moved(rot('x', s * PI / 2), (x, Y(x) + .9, z + s * .16)) for p in [lathe([(0, .34), (.14, .30), (.18, 0)], 'steel', 8, 'y')]]
    out += [lit(lathe([(-7.3, 0), (-7.3, .5), (7.3, .5), (7.3, 0)], 'chrome', 12, 'z', (7.0, 3.86, 0)), .8), rbox((-7.5, .10, 0), (1.7, .16, 13.4), .06, 'steel')] + [q for z in (-5.4, -1.8, 1.8, 5.4) for q in screwhead(-7.8, .17, z, .26)]; return out
def plunger():      # middle of the rod at the origin, knob at -X
    t = np.linspace(0, 7 * TAU, 71); sp = np.stack([4.1 + 6.9 * t / t[-1], 1.18 * np.cos(t), 1.18 * np.sin(t)], 1)
    return [lit(lathe([(-13.4, 0), (-13.4, .7), (12.4, .7)], 'chrome', 12, 'x'), .8), lathe([(-19.0, 0), (-18.9, 1.3), (-18.3, 2.35), (-17.0, 2.85), (-15.8, 2.6), (-14.9, 1.7), (-14.3, 1.25), (-13.2, 1.15), (-13.1, .7)], 'redrub', 24, 'x', angle=50), lathe([(-14.4, 1.2), (-14.3, 1.5), (-13.7, 1.5), (-13.6, 1.1)], 'chrome', 20, 'x'),
            tube(sp, .17, 'steel', 5), lathe([(3.5, .7), (3.5, 1.55), (3.9, 1.55), (3.9, .7)], 'steel', 14, 'x'), lathe([(11.2, .7), (11.2, 1.55), (11.6, 1.55), (11.6, .7)], 'steel', 14, 'x'), lathe([(12.0, .7), (12.0, 1.35), (12.3, 1.55), (13.3, 1.45), (13.6, 1.0), (13.7, 0)], 'rubber', 14, 'x')]
def plungebody():      # bushing in the front wall: inner face of the wall at x = 0, outer at -7
    out = [rbox((.3, 0, 0), (.6, 5.6, 5.6), .2, 'black'), lathe([(.5, 2.0), (1.6, 1.9), (2.6, 1.35), (2.7, .8)], 'chrome', 16, 'x'), rbox((-7.3, 0, 0), (.6, 5.6, 5.6), .2, 'chrome'), lathe([(-9.0, .8), (-8.9, 1.5), (-7.6, 1.9)], 'chrome', 16, 'x')]
    return out + [p.moved(rot('z', -PI / 2), (.6, y, z)) for y in (-2, 2) for z in (-2, 2) for p in screwhead(0, 0, 0, .4)]
def drainlip():      # round the 7 wide hole, half under the apron
    R = 7.2; t = np.linspace(-PI, PI, 9); return [lathe([(.18 - .28 * cos(a), R + .5 * sin(a)) for a in t], 'chrome', 44, 'y', angle=60), lit(Part(*(lambda p: (p.V, p.F[:, ::-1], -p.N[:, ::-1], 'pink'))(lathe([(.07, 6.2), (.12, 6.75)], 'pink', 44, 'y'))), .9)]
def aprontrim():      # screws and a chrome edge on the apron (its plate is 1.8 high; edge facing +X at x = 0)
    e = [(0, 1.7, -63.3), (0, 1.7, -12), (3.0, 1.7, -9), (4.5, 1.7, -4), (4.5, 1.7, 4), (3.0, 1.7, 9), (0, 1.7, 12), (0, 1.7, 63.0)]; out = [tube(e, .34, 'chrome', 8)]
    for z in (-59, -36, -15, 15, 36, 59): out += screwhead(-1.6, 1.8, z, .55)
    for z in (-60, 0, 60): out += screwhead(-19.5, 1.8, z, .55)
    return out


# ------------------------------------------------------------------ toys
def rocket():      # half sunk in its printed base: nose at +X, 40 long, on y = 0
    n = 28; prof = [(-14, 0), (-14, 2.3), (-13.4, 2.9), (-12, 3.1), (-11.6, 3.7), (-6, 4.55), (2, 4.85), (8, 4.5), (13, 3.6), (17.5, 2.3), (20.6, .95), (21.4, .5), (21.6, 0)]
    b = lathe(prof, 'plas', n, 'x', angle=34, c=(0, 1.5, 0)); b.F, b.N = (lambda k: (b.F[k], b.N[k]))(b.V[b.F][:, :, 1].max(1) > .05); b = split(b, lambda x, y, z: x - 11.4, 0)
    b.tint(lambda x, y, z: np.where((x > 11.4 + 1e-6)[:, None], RED, np.where((x < -11.7)[:, None], (.25, .25, .30), WHITE)))
    c_ = b.V[b.F].mean(1)[:, 0]; b.C = np.repeat(np.where((c_ > 11.4)[:, None], RED, np.where((c_ < -11.7)[:, None], (.22, .22, .28), WHITE))[:, None], 3, 1); out = [lit(b, .5)]
    out += [lathe([(x - .35, 0), (x - .35, r + .14), (x + .35, r + .14), (x + .35, 0)], 'brass' if k else 'chrome', n, 'x', (0, 1.5, 0)) for k, (x, r) in enumerate(((11.4, 3.95), (-6.2, 4.52)))]
    for k, x in enumerate((6.6, .6, -3.4)):      # portholes on the upper side
        r = (1.55, 1.05, 1.05)[k]; y = 1.5 + np.interp(x, [p[0] for p in prof[1:]], [p[1] for p in prof[1:]]); out += [lathe([(-.5, r + .4), (.22, r + .36), (.34, r + .08), (.14, r)], 'chrome', 18, 'y', (x, y, 0)), ball((x, y - .15, 0), r, 'cyan', 14, 3, (1, .36, 1), lo=0)]
    F = lambda s: [p.moved(np.diag([1, 1, s])) for p in [col(extr([(-15.5, -10.4), (-10.6, -10.4), (-9.6, -8.4), (-3.6, -4.2), (-3.6, -2.0), (-13.5, -2.0)][::1], -.42, .42, 'plas'), RED).moved(TOY, (0, 1.2, 0))]]
    out += F(1) + F(-1) + [col(extr([(-14.6, 9.0), (-11.9, 9.0), (-4.6, 5.5), (-3.8, 4.5), (-12.5, 4.0)][::-1], -.4, .4, 'plas'), RED)]
    out += [lathe([(-17.4, 2.5), (-17.2, 2.9), (-14.2, 1.6)], 'steel', 20, 'x', (0, 1.5, 0)), lathe([(-25, 0), (-21.5, 1.1), (-19, 1.9), (-17, 2.3), (-16.2, 1.4)], 'amb', 14, 'x', (0, 1.5, 0), 60), lathe([(-21.5, 0), (-19.5, .9), (-17, 1.6)], 'lamp', 10, 'x', (0, 1.9, 0), 60)]
    for x in (-9.5, -1.2, 9.4):
        for k in range(1, 10): a = PI * k / 10; r = np.interp(x, [p[0] for p in prof[1:]], [p[1] for p in prof[1:]]); out.append(ball((x, 1.5 + (r + .02) * sin(a), (r + .02) * cos(a)), .20, 'steel', 6, 3))
    return out
def saturn():      # ringed planet on a stalk, 20 high
    n = 32; b = ball((0, 0, 0), 4.6, 'plas', n, 18); y = lambda h: h / 4.6
    b.tint(lambda x, h, z: np.stack([np.interp(h, [-4.6, -3, -1.6, -.4, .8, 2, 3.2, 4.6], c) for c in ([.50, .86, .97, .84, 1, .90, .98, .66], [.16, .36, .62, .34, .70, .42, .60, .30], [.20, .20, .28, .16, .34, .24, .36, .30])], 1)); M = rot('z', .36) @ rot('x', .30)
    R = [(6.2, (.98, .82, .42)), (6.9, (.70, .50, .24)), (7.05, (.12, .08, .12)), (7.3, (.98, .86, .56)), (8.5, (.86, .62, .28)), (8.9, (.98, .84, .5))]; t = np.linspace(0, TAU, 41); P, C = [], []
    for r, c in R: P.append(np.stack([r * np.cos(t), np.zeros(41), r * np.sin(t)], 1)); C.append(np.tile(c, (41, 1)))
    P, C = np.array(P), np.array(C); up = grid_part(P + [0, .09, 0], 'plas', 80); dn = grid_part(P - [0, .09, 0], 'plas', 80, True); i = np.arange(5 * 41).reshape(5, 41)[:, :-1].ravel(); out = [b.moved(M, (0, 15, 0))]
    for p in (up, dn):
        r = np.hypot(p.V[p.F][:, :, 0], p.V[p.F][:, :, 2]); s = 1 if p.V[0, 1] > 0 else -1; N = np.cross(p.V[p.F][:, 1] - p.V[p.F][:, 0], p.V[p.F][:, 2] - p.V[p.F][:, 0])
        if N[:, 1].sum() * s < 0: p = Part(p.V, p.F[:, ::-1], -p.N[:, ::-1], p.mat)
        r = np.hypot(p.V[p.F][:, :, 0], p.V[p.F][:, :, 2]); p.C = np.stack([np.interp(r, [q[0] for q in R], [q[1][k] for q in R]) for k in range(3)], 2); out.append(p.moved(M, (0, 15, 0)))
    return out + [lathe([(0, 2.4), (.4, 2.4), (.7, 1.6), (1.0, .55), (10.8, .45)], 'chrome', 12, 'y')]
def ufo():      # flying saucer on a stalk, 19 high
    n = 32; Y = 13.2; out = [lathe([(Y - 1.6, 0), (Y - 1.55, 2.0), (Y - .9, 3.6), (Y - .1, 6.3), (Y + .22, 6.5), (Y + .5, 6.3), (Y + 1.2, 4.2), (Y + 1.7, 2.9), (Y + 1.75, 0)], 'chrome', n, 'y', angle=32), ball((0, Y + 1.6, 0), 2.75, 'glassy', 20, 6, (1, .95, 1), lo=0), lathe([(Y + 1.5, 2.7), (Y + 1.55, 3.15), (Y + 1.95, 3.1), (Y + 2.0, 2.72)], 'brass', 24, 'y')]
    for k in range(10): a = k * TAU / 10; out.append(ball((5.2 * cos(a), Y + .92, 5.2 * sin(a)), .48, ('pink', 'cyan', 'amb')[k % 3], 8, 4, lo=-.3))
    out += [col(ball((0, Y + 3.0, 0), 1.0, 'plas', 12, 8, (1, 1.15, .95)), (.42, .88, .30)), lathe([(Y - 2.0, 1.4), (Y - 1.9, 1.9), (Y - 1.5, 1.95)], 'cyan', 16, 'y')]
    return [p.moved(rot('z', .16) @ rot('x', -.14), (0, 1.0, 0)) if p.V[:, 1].min() > 5 else p for p in out] + [lathe([(0, 2.4), (.4, 2.4), (.7, 1.6), (1.0, .55), (12.6, .45)], 'chrome', 12, 'y')]


# ------------------------------------------------------------------ the cabinet and the machines around, on the arcade's floor
def leg():      # corner leg of our machine, on the floor, 62 high; the cabinet's corner is at x = 0, z = 0 and the leg wraps round it from outside (+X, +Z)
    out = [lathe([(0, 4.4), (.5, 4.6), (1.6, 4.3), (2.4, 2.0), (3.0, 1.1), (8, 1.05)], 'chrome', 16, 'y', (-1.8, 0, -1.8))]; Y = (6, 40, 62); W = (4.2, 9, 11)
    for q in range(2):
        P = [(1.0, y) for y in Y] + [(-w, y) for w, y in zip(W[::-1], Y[::-1])]; p = extr(P, .0, 1.0, 'black', ang=20); out.append(p if q == 0 else p.moved(np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]], float)))
    b = lambda y: [hexring([(0, 1.5, 0), (.25, 1.5, 0), (.25, 1.25, 1), (1.0, 1.15, 1), (1.1, 0, 0)], 'chrome', 12)]
    for y in (46, 57): out += [p.moved(rot('x', PI / 2), (-5, y, 1.0)) for p in b(y)] + [p.moved(rot('z', -PI / 2), (1.0, y, -5)) for p in b(y)]
    return [lit(p, .35) for p in out]
def bezel(): return [lathe([(-.4, 3.0), (.1, 3.0), (.7, 2.7), (.9, 2.35), (.5, 2.0), (.0, 1.9)], 'chrome', 24, 'z')]      # round a flipper button, facing +Z
def cabinet():      # another pinball machine, front at +Z, on the floor; lit pictures (playfield 26 x 54, back glass 26 x 20) come from the game
    out = []; f = Field((-15.4, 15.4), (24, 44.5), (-30.6, 30.6), .5); top_ = 41.9 - (f.Z - 1) * .06; d = smax(np.abs(f.X) - 15, np.abs(f.Z) - 30, .8); lo = 26 - np.clip((f.Z + 30) / 60, 0, 1) * 1.5
    d = smax(smax(d, f.Y - top_ - .2, .5), lo - f.Y, .5); out.append(solid(f, d, 'cab', 160, longest=None, hard=40)); T = rot('x', .06)
    out += [rbox((s * 14.6, 42.2, 0), (1.3, 1.0, 58.5), .3, 'chrome', M=T) for s in (-1, 1)] + [rbox((0, 40.7, 29.8), (31.2, 1.7, 3.2), .6, 'chrome', 2)]
    for sx in (-1, 1):
        for z in (-26.5, 27.5): out += [lit(bx((sx * 13.8, 14, z), (2.2, 27, 2.2), 'chrome', skip=('-y', '+y')), .6), lathe([(0, 1.7), (.8, 1.7), (1.4, .7)], 'chrome', 8, 'y', (sx * 13.8, 0, z))]
        out += [col(bx((sx * 15.05, y, 0), (.12, .9, 57), 'trim', skip=('-y', '+y', '+x' if sx < 0 else '-x')), (1, 1, 1)) for y in (38.6, 28.4)] + [lathe([(0, 1.2), (.4, 1.2), (.5, 0)], 'pink', 10, 'x', (0, 0, 0)).moved(np.diag([sx, 1., 1.]), (sx * 15, 37, 24))]
        out += [col(bx((sx * 14.4, 55, -27.1), (1.2, 26.4, .5), 'trim', skip=('-z',)), (1, 1, 1))]
    out += [rbox((0, 55, -31.5), (30, 26, 7.2), .7, 'cab')] + [col(bx((0, y, -27.1), (30, 1.1, .5), 'trim', skip=('-z',)), (1, 1, 1)) for y in (43.4, 67.6)]
    out += [bx((0, 44.6, -27.2), (27, 1.4, .3), 'mattb', skip=('-z',))] + [disc(.55, .2, 'amb', 8, 'z', (x, 44.6, -27.0)) for x in (-10, 10)]
    out += [rbox((0, 32.6, 30.2), (11, 9, .8), .2, 'steel'), *[bx((x, 33.6, 30.75), (1.6, 2.6, .2), 'amb', skip=('-z',)) for x in (-2.4, 2.4)], disc(.8, .5, 'chrome', 8, 'z', (0, 30, 30.8)), lathe([(29.8, .5), (33.6, .5), (33.7, 1.3), (35, 1.2), (35.4, 0)], 'chrome', 10, 'z', (12.4, 34.6, 0))]
    for x, z, m in ((-6, -8, 'pink'), (3, -13, 'cyan'), (7, -4, 'amb')): h = 42.2 - (z - 1) * .06; out += [lathe([(h, 2.3), (h + 1.5, 2.1), (h + 1.6, 2.7), (h + 2.1, 2.3), (h + 2.3, 0)], m, 12, 'y', (x, 0, z))]
    return out
def upright():      # video game, front at +Z, 28 wide, 72 high; the picture on the screen (20 x 15, middle at y 49, z 3.2, leaning back) comes from the game
    out = []; S = [(-16, 2), (15, 2), (15, 30), (19.5, 33.5), (19, 36), (8, 38.5), (3.0, 58), (10.5, 61), (10.5, 71), (-12, 72), (-16, 66)]      # side outline (z, y)
    for s in (-1, 1):
        n = len(S); m = (-2, 36); V = [(s * 14, y, z) for z, y in S] + [(s * 12.6, y, z) for z, y in S]; F = []; tri = [(0, 1, 2), (0, 2, 5), (2, 3, 4), (2, 4, 5), (0, 5, 6), (0, 6, 10), (6, 7, 8), (6, 8, 9), (6, 9, 10)]
        for a, b, c in tri: F += [[a, c, b], [n + a, n + b, n + c]] if s > 0 else [[a, b, c], [n + a, n + c, n + b]]
        for i in range(n): j = (i + 1) % n; F += [[i, j, n + j], [i, n + j, n + i]] if s > 0 else [[i, n + j, j], [i, n + i, n + j]]
        p = smooth_part(V, F, 'cab', 20); fn = p.C; out.append(lit(p, .35)); e = np.array([(s * 14.05, y, z) for z, y in S + S[:1]]); out.append(lit(col(tube(e, .38, 'trim', 5), (1, 1, 1)), .6))
    face = lambda a, b, mat, w=25.2: grid_part([[(-w / 2, a[1], a[0]), (w / 2, a[1], a[0])], [(-w / 2, b[1], b[0]), (w / 2, b[1], b[0])]], mat, 20); fix = lambda p: p if p.N.reshape(-1, 3)[:, 2].mean() + p.N.reshape(-1, 3)[:, 1].mean() > 0 else Part(p.V, p.F[:, ::-1], -p.N[:, ::-1], p.mat)
    out += [lit(fix(face(a, b, m)), .5) for a, b, m in (((14, 2), (14, 30), 'cab'), ((14, 30), (18.6, 33.5), 'cab'), ((18.6, 33.5), (18.4, 35.4), 'cab'), ((18.4, 35.4), (7.4, 38), 'black'), ((7.4, 38), (2.2, 58), 'mattb'), ((2.2, 58), (9.8, 60.6), 'cab'), ((9.8, 60.6), (9.8, 71), 'soft'), ((9.8, 71), (-12, 71.8), 'cab'))]
    out.append(lit(bx((0, 34, -15.4), (25.2, 64, .6), 'cab', skip=('+z', '-y')), .5))
    out += [rbox((0, 16, 14.2), (10, 13, .7), .2, 'steel'), *[bx((x, 18.5, 14.65), (1.5, 2.6, .2), 'amb', skip=('-z',)) for x in (-2.2, 2.2)]]
    for x in (-6.5, 4): h = 36.9; out += [lathe([(h - .3, 1.1), (h + .1, 1.0), (h + .2, .35), (h + 2.8, .35)], 'chrome', 8, 'y', (x, 0, 13)), ball((x, h + 3.4, 13), 1.05, 'redrub', 10, 6)] + [lathe([(h - .2, .85), (h + .35, .8), (h + .45, 0)], ('pink', 'cyan')[k % 2], 8, 'y', (x + 3 + k * 1.7, -.3, 13.6 - (k % 2) * 1.6)) for k in range(3)]
    return out
def stool():      # bar stool, 34 high
    s = lathe([(29.5, 6.0), (29.7, 6.6), (31.5, 7.1), (33.4, 6.8), (34.2, 5.6), (34.5, 3), (34.5, 0)], 'trim', 20, 'y', angle=50); return [s, lathe([(29.2, 6.4), (29.4, 6.9), (30.4, 7.2), (30.6, 6.9)], 'chrome', 20, 'y'), lathe([(0, 7.6), (.6, 7.6), (1.6, 5), (2.6, 1.6), (3.4, 1.2), (29.5, 1.1)], 'chrome', 16, 'y'),
        Part(*(lambda p: (p.V, p.F, p.N, 'chrome'))(tube([(5.2 * cos(a), 11, 5.2 * sin(a)) for a in np.linspace(0, TAU, 17)[:-1]], .42, 'chrome', 6, closed=True))), bx((0, 11, 0), (10.4, .5, .5), 'chrome')]
def gumball():      # sweet machine on a stand, 52 high
    out = [lathe([(0, 7), (.8, 7), (2, 4), (3, 1.8), (22, 1.6), (23, 4.5)], 'black', 16, 'y'), col(lathe([(23, 5.4), (24, 6.0), (31, 5.4), (32, 6.6), (33, 6.6)], 'plas', 16, 'y', angle=30), RED), ball((0, 40, 0), 8.0, 'glassy', 20, 10, lo=-1.0), col(lathe([(46.6, 5.0), (47.2, 5.3), (48.6, 4.6), (49.6, 1.6), (50.4, 1.5), (51.4, 0)], 'plas', 16, 'y', angle=30), RED)]
    R = np.random.default_rng(9); C = [(1, .25, .3), (1, .8, .15), (.25, .75, .35), (.25, .55, 1), (1, .45, .8), (1, .55, .15)]; k = 0
    while k < 64:
        v = R.normal(size=3); v /= np.linalg.norm(v)
        if not -.75 < v[1] < .35: continue
        out.append(lit(col(ball(v * 7.3 + [0, 40, 0], 1.35, 'plas', 6, 4), C[k % 6]), .7)); k += 1
    return out + [rbox((0, 27.6, 5.6), (4.2, 4.2, 1.4), .3, 'chrome'), disc(1.5, .8, 'steel', 12, 'z', (0, 28, 6.6)), bx((0, 28, 7.1), (2.4, .5, .5), 'chrome')]


PROPS = dict(post=post, nut=nut, ring=ring, bulb=bulb, railpost=railpost, lane=lane, rollover=rollover, bumper=bumper, bumpring=bumpring, bumpcap=bumpcap, target=target, bank=bank, band1=lambda: band(-1), band2=lambda: band(1), gear1=lambda: slinggear(-1), gear2=lambda: slinggear(1),
             flipper=flipper, spinframe=spinframe, spinflag=spinflag, rampframe=rampframe, plunger=plunger, plungebody=plungebody, drainlip=drainlip, aprontrim=aprontrim, rocket=rocket, saturn=saturn, ufo=ufo, leg=leg, bezel=bezel, cabinet=cabinet, upright=upright, stool=stool, gumball=gumball)
