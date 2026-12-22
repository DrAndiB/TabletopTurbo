"""Neon Rooftop: parked cars, roof machinery, stair and lift core, water tower, terrace furniture, helicopter and neon signs, in table units (about 1 m each)."""
from vh_lib import *
RNG = np.random.default_rng(8)
# Surface codes (js/props.js): 1 times the instance's colour, 20 glowing (roughness holds the strength / 4), 21 concrete in the instance's colour, 22 concrete, 24 view down into the atrium.
# These objects appear in numbers or small on screen, so their triangle budgets are tight.
MAT.update(conc=((.60, .59, .56), .85, 0, 0, 22), concd=((.40, .39, .38), .85, 0, 0, 22), jersey=((1, 1, 1), .80, 0, 0, 21), galv=((.60, .63, .67), .42, .80, 0, 0), dsteel=((.19, .20, .225), .45, .7, 0, 0), iron=((.29, .24, .21), .6, .5, 0, 0),
           case=((.76, .77, .77), .45, .05, .15, 0), dark=((.05, .053, .06), .6, .2, 0, 0), grille=((.13, .135, .15), .5, .5, 0, 0), yellow=((.93, .70, .06), .45, 0, .3, 0), cone=((1, .33, .04), .40, 0, .4, 0), band=((.95, .95, .92), .30, 0, .3, 0),
           hub=((.62, .63, .65), .35, .8, 0, 0), stave=((.36, .24, .15), .8, 0, 0, 0), shingle=((.20, .19, .20), .7, .1, 0, 0), copper=((.62, .36, .22), .4, .9, 0, 0), foil=((.80, .81, .83), .25, .9, 0, 0), ply=((.62, .45, .27), .62, 0, .15, 0),
           deckw=((.40, .27, .17), .6, 0, .1, 0), fabric=((1, 1, 1), .85, 0, 0, 1), cream2=((.93, .90, .82), .85, 0, 0, 0), leaf=((.16, .31, .15), .55, 0, .15, 0), soil=((.10, .07, .05), .95, 0, 0, 0), bird=((1, 1, 1), .75, 0, 0, 1), neck=((.20, .27, .29), .35, .3, .3, 0),
           hwhite=((.93, .94, .95), .28, 0, 1, 0), hred=((.74, .06, .07), .28, 0, 1, 0), bottle=((.10, .30, .16), .08, .1, 1, 0), bottle2=((.45, .20, .06), .08, .1, 1, 0), atrium=((1, .84, .60), .10, 0, 1, 24), glassy=((.10, .15, .19), .05, .3, 1, 0))
def glow(name, c, k): MAT[name] = (c, min(k / 4, 1), 0, 0, 20); return name
WARM, COOL, LED = glow('warm', (1, .80, .50), 1.5), glow('cool', (.78, .92, 1), 1.3), glow('led', (1, .95, .84), 3.0)
glow('warmdim', (1, .72, .42), .42); glow('cooldim', (.62, .78, .85), .34); glow('coolmid', (.70, .86, .93), .62); glow('screen', (.35, .95, .80), 1.3); glow('candle', (1, .66, .25), 2.6); glow('redled', (1, .12, .06), 1.6); glow('greenled', (.3, 1, .45), 1.6)
mix = lambda a, b, t: np.array(a, float)[None] * (1 - np.clip(t, 0, 1))[:, None] + np.array(b, float)[None] * np.clip(t, 0, 1)[:, None]
step = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
_W = [(RNG.normal(size=3) * f, RNG.uniform(0, TAU)) for f in (.5, .5, .8, .8, 1.3, 1.3, 2, 2)]
def wob(x, y, z, f=1.): return sum(np.sin((k[0] * x + k[1] * y + k[2] * z) * f + p) for k, p in _W) / 4


def bx(c, size, mat, M=np.eye(3), skip=''):
    """Plain box, 12 triangles; skip: faces to leave out, e.g. '-y'."""
    a = np.array(size, float) / 2; V = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]) * a; Q = {'-x': (0, 1, 3, 2), '+x': (4, 6, 7, 5), '-y': (0, 4, 5, 1), '+y': (2, 3, 7, 6), '-z': (0, 2, 6, 4), '+z': (1, 5, 7, 3)}
    F = [t for k, (p, q, r, s) in Q.items() if k not in skip.split() for t in ((p, q, r), (p, r, s))]; return smooth_part(V @ np.asarray(M, float).T + np.array(c, float), F, mat, 30)


def lit(p, v=.5): p.lit = v; return p
def bar(a, b, r, mat, n=4): return lit(tube([a, b], r, mat, n, caps=False))      # rod without ends
def beam(a, b, w, mat, h=None):      # square section from a to b
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.linalg.norm(d); d /= L; s = np.cross([0, 1, 0] if abs(d[1]) < .95 else [0, 0, 1], d); s /= np.linalg.norm(s); return lit(bx((a + b) / 2, (L, h or w, w), mat, np.stack([d, np.cross(s, d) * 1., s], 1) if np.linalg.det(np.stack([d, np.cross(s, d), s], 1)) > 0 else np.stack([d, -np.cross(s, d), s], 1)))
def ring(c, r, t, mat, n=18, m=3, axis='y'):
    a = np.linspace(0, TAU, n + 1)[:-1]; P = {'y': np.stack([np.cos(a), 0 * a, np.sin(a)], 1), 'z': np.stack([np.cos(a), np.sin(a), 0 * a], 1), 'x': np.stack([0 * a, np.cos(a), np.sin(a)], 1)}[axis]; return tube(P * r + np.array(c, float), t, mat, m, closed=True)
def poly3(P, mat, flip=False): P = np.asarray(P, float); F = [(0, i, i + 1) for i in range(1, len(P) - 1)]; return smooth_part(P, [f[::-1] for f in F] if flip else F, mat)      # flat convex face


# ------------------------------------------------------------------ parked cars: 4.3 long, 1.95 wide
def car(low, cab, side, front, rear, xf, xr, h=1.42, hw=.96, waist=.84, top=.60, axles=(-1.32, 1.34), wr=.34, rails=False, tall=.0):
    """low, cab: side outlines of the body and the cabin; side: windows from the side; front, rear: (half width bottom, y bottom, half width top, y top) of the screens; xf, xr: where they begin."""
    f = Field((-2.25, 2.25), (.12, h + .1), (-1.08, 1.08), .03)
    plan = f.plan(mirrored([(-2.15, 0), (-2.12, .70, .3), (-1.7, hw, .5), (1.45, hw, .8), (2.05, .74, .35), (2.16, 0)]), .3); body = smax(smax(f.side(low, .10), plan, .14), f.front(mf([(0, .1), (hw - .06, .1), (hw + .005, .52, .3), (hw - .08, 1.0), (0, 1.0)]), .06), .06)
    cabin = smax(smax(f.side(cab, .14), f.front(mf([(0, .6), (waist, .6), (waist, .86, .1), (top, h + .02, .12), (0, h + .02)]), .1), .10), plan, .05); d = smin(body, cabin, .06)
    arch = np.minimum(f.cyl_z(axles[0], wr, wr + .075), f.cyl_z(axles[1], wr, wr + .075)); d = smax(d, -np.maximum(arch, .58 - np.abs(f.Z)), .03); A = np.abs(f.Z)
    def on(region, lift=.022, deep=.09): return np.maximum(np.maximum(d - lift, -(d + deep)), region)      # a piece lying on the shell
    win = lambda pts: np.maximum(f.side(pts, .05), .35 - A); scr = lambda q: f.front(mf([(0, q[1]), (q[0], q[1]), (q[2], q[3]), (0, q[3])]), .06)
    glass = np.minimum(np.minimum.reduce([win(p) for p in side]), np.minimum(np.maximum(scr(front), xf - f.X), np.maximum(scr(rear), f.X - xr)))
    P = [solid(f, d, 'body', 290, longest=None, hard=55), solid(f, on(glass), 'glass', 150, longest=None)]
    nose = lambda y0, y1, z0, z1, x: np.maximum(np.maximum(y0 - f.Y, f.Y - y1), np.maximum(np.maximum(z0 - A, A - z1), x - f.X)); tail = lambda y0, y1, z0, z1, x: np.maximum(np.maximum(y0 - f.Y, f.Y - y1), np.maximum(np.maximum(z0 - A, A - z1), f.X - x))
    P += [solid(f, on(nose(.58, .72, .46, .9, 1.80), .032), 'head', 44, longest=None), solid(f, on(nose(.36, .56, -1, .44, 1.9), .026), 'trim', 16, longest=None), solid(f, on(tail(.60 + tall, .78 + tall * 2, .52, .94, -1.88), .032), 'tail', 44, longest=None)]
    P += [bx((-2.155, .52, 0), (.03, .11, .5), 'white', skip='+x'), bx((0, .22, 0), (3.4, .14, 1.5), 'trim', skip='+y')] + [bx((axles[1] - .72, .93, s * (waist + .10)), (.12, .12, .2), 'body', skip='-y') for s in (-1, 1)]
    for x in axles:
        for s in (-1, 1): w = [lathe([(-.04, wr), (.10, wr), (.115, wr - .115)], 'tire', 10), lathe([(.105, wr - .115), (.05, wr - .20), (.09, 0)], 'hub', 10)]; P += [q.moved(np.diag([1, 1, s]), (x, wr, s * .80)) for q in w]
    if rails: P += [bx((-.55, h - .03, s * (top - .10)), (1.7, .07, .05), 'trim', skip='-y') for s in (-1, 1)]
    return P
def sedan(): return car([(-2.14, .30, .12), (-2.16, .62, .1), (-2.08, .90, .12), (-1.45, .94), (.9, .93), (1.75, .80, .4), (2.12, .62, .15), (2.16, .30, .12)], [(-1.62, .80), (-.95, 1.38, .35), (.05, 1.42, .4), (.98, .82)],
                        [[(-1.28, .95), (-.86, 1.30), (-.40, 1.34), (-.38, .95)], [(-.28, .95), (-.29, 1.34), (.06, 1.33), (.66, .95)]], (.72, .94, .54, 1.33), (.70, .97, .54, 1.31), .25, -1.05)
def hatch(): return car([(-1.98, .30, .12), (-2.02, .62, .1), (-1.96, .92, .1), (.95, .92), (1.75, .80, .4), (2.10, .60, .15), (2.14, .30, .12)], [(-1.98, .80), (-1.72, 1.36, .25), (-.2, 1.47, .5), (.95, .84)],
                        [[(-1.62, .98), (-1.42, 1.32), (-.62, 1.40), (-.60, .95)], [(-.50, .95), (-.50, 1.40), (-.05, 1.38), (.60, .95)]], (.72, .94, .54, 1.38), (.62, .98, .52, 1.33), .1, -1.6, h=1.47, axles=(-1.30, 1.32), tall=.05)
def suv(): return car([(-2.10, .38, .12), (-2.14, .7, .1), (-2.08, 1.04, .1), (1.0, 1.04), (1.80, .96, .25), (2.10, .80, .12), (2.14, .38, .12)], [(-2.08, .9), (-1.92, 1.60, .22), (.10, 1.66, .3), (.86, .94)],
                      [[(-1.80, 1.10), (-1.70, 1.50), (-1.08, 1.55), (-1.06, 1.08)], [(-.96, 1.07), (-.97, 1.55), (-.28, 1.56), (-.27, 1.07)], [(-.18, 1.07), (-.18, 1.56), (.08, 1.54), (.56, 1.07)]], (.74, 1.06, .58, 1.55), (.66, 1.12, .56, 1.52), .3, -1.7, h=1.66, waist=.88, top=.68, wr=.39, rails=True, tall=.10)
def van(): return car([(-2.12, .32, .1), (-2.15, .8, .1), (-2.12, 1.05, .1), (1.35, 1.0), (1.95, .86, .3), (2.13, .62, .12), (2.15, .32, .12)], [(-2.12, .9), (-2.06, 1.84, .14), (.55, 1.88, .35), (1.46, .92)],
                      [[(.18, 1.08), (.18, 1.66), (.58, 1.64), (1.06, 1.08)]], (.74, 1.06, .62, 1.70), (.52, 1.25, .50, 1.66), .8, -1.95, h=1.88, waist=.91, top=.80, axles=(-1.36, 1.38), wr=.36, tall=.10)


# ------------------------------------------------------------------ roof machinery
def grime(base, y1=1.2, k=.35): return lambda x, y, z: mix(base, (.33, .28, .22), k * step(y1 * .6, 0, y) + .22 * (wob(x * 3, y * .7, z * 3, 1.2) > .55) * step(y1 * 1.6, 0, y))


def ac(w, h, d, fans, r):
    P = [bx((0, .08, s * (d / 2 - .22)), (w + .1, .16, .22), 'dsteel', skip='-y') for s in (-1, 1)]; y0, H = .16, h - .16; base = MAT['case'][0]
    P += [rbox((0, y0 + H / 2, 0), (w, H, d), .05, 'case').tint(grime(base, h)), bx((0, h + .005, 0), (w + .06, .05, d + .06), 'case', skip='-y')]
    m = 2 if w > 3 else 1; pw = (w - .3 - .12 * (m - 1)) / m
    for s in (-1, 1):      # coil openings with louvres, front and back
        for i in range(m):
            cx = -w / 2 + .15 + pw / 2 + i * (pw + .12); P.append(bx((cx, y0 + H * .52, s * (d / 2 + .005)), (pw, H * .72, .02), 'dark', skip='-z' if s > 0 else '+z'))
            for k in range(5): P.append(bx((cx, y0 + H * (.24 + .14 * k), s * (d / 2 + .03)), (pw, .035, .10), 'grille', rot('x', s * .6), skip='-x +x'))
    for x in fans:
        P += [lathe([(h + .02, r + .10), (h + .16, r + .04), (h + .16, r - .03), (h - .02, r - .07)], 'galv', 18, 'y', (x, 0, 0)), lathe([(h + .035, r - .05), (h + .036, 0)], 'dark', 14, 'y', (x, 0, 0))]
        P += [ring((x, h + .17, 0), r * k, .016, 'galv', 14) for k in (.38, .70)] + [bx((x, h + .17, 0), (2 * r, .02, .03), 'galv', rot('y', a), skip='-y -x +x') for a in (.4, .4 + PI / 2)]
    P += [bx((-w / 2 - .11, y0 + H * .45, d * .12), (.22, H * .5, d * .36), 'case', skip='+x'), bx((-w / 2 - .225, y0 + H * .52, d * .12), (.01, .2, .2), 'yellow', skip='+x')]      # switch box with its warning label
    P += [tube([(w / 2, .55, -d * .2), (w / 2 + .34, .55, -d * .2), (w / 2 + .34, 0, -d * .2)], .075, 'foil', 6, round_=.15, caps=False), tube([(w / 2, .38, .1), (w / 2 + .26, .38, .1), (w / 2 + .26, 0, .1)], .04, 'copper', 5, round_=.1, caps=False), bx((w / 2 + .01, y0 + H * .72, 0), (.02, H * .3, d * .5), 'grille', skip='-x')]
    return P
def acbig(): return ac(4.4, 2.0, 2.4, (-1.05, 1.05), .86)
def acsmall(): return ac(2.6, 1.4, 1.5, (0,), .60)
def blades():      # turns above the fan's opening; radius 1
    out = [lathe([(-.03, .2), (.05, .18), (.06, 0)], 'grille', 10, 'y')]
    for k in range(5): a = k * TAU / 5; p = np.array([(.15, .05, -.10), (.93, .035, -.26), (.95, -.035, .20), (.15, -.04, .10)]) @ rot('y', a).T; out.append(poly3(p, 'grille', True))
    return out
def vent():
    P = [lathe([(0, .74), (.10, .74), (.12, .52), (1.35, .45), (1.35, .40)], 'galv', 14, 'y').tint(grime(MAT['galv'][0], .8)), lathe([(1.48, .80), (1.50, .84), (1.66, .80), (1.86, .42), (1.92, 0)], 'galv', 14, 'y'), lathe([(1.35, .36), (1.48, .36)], 'dark', 10, 'y'), lathe([(1.485, 0), (1.48, .80)], 'dark', 14, 'y'), ring((0, .85, 0), .49, .025, 'dsteel', 12)]
    return P + [bar((.42 * math.cos(a), 1.3, .42 * math.sin(a)), (.6 * math.cos(a), 1.52, .6 * math.sin(a)), .025, 'dsteel', 3) for a in (0, PI / 2, PI, 1.5 * PI)]
def turbine():      # wind-driven roof ventilator, 2.6 high
    P = [lathe([(0, .74), (.10, .74), (.12, .50), (1.6, .45), (1.62, .56), (1.72, .56)], 'galv', 14, 'y').tint(grime(MAT['galv'][0], .9)), lathe([(1.72, .40), (2.15, .62), (2.5, .30)], 'dark', 12, 'y'), lathe([(2.46, .40), (2.56, .34), (2.62, 0)], 'galv', 12, 'y')]
    for k in range(16):
        a = k * TAU / 16; Q = [[(r * math.cos(a + da + tw), y, r * math.sin(a + da + tw)) for da in (0, .24)] for y, r, tw in ((1.72, .52, 0), (1.95, .76, .10), (2.2, .78, .2), (2.42, .56, .3), (2.5, .38, .36))]; p = grid_part(Q, 'galv', 60, flip=True); P.append(p)
    return P
def cone():
    n = 14; P = [lathe([(.06, .23), (.30, .165)], 'cone', n, 'y'), lathe([(.30, .167), (.44, .13)], 'band', n, 'y'), lathe([(.44, .127), (.54, .10)], 'cone', n, 'y'), lathe([(.54, .102), (.64, .073)], 'band', n, 'y'), lathe([(.64, .07), (.78, .042), (.78, 0)], 'cone', n, 'y')]
    a = .34; return P + [grid_part([[(x * s, y, z * s) for x, z in ((-a, -a + .08), (-a + .08, -a), (a - .08, -a), (a, -a + .08), (a, a - .08), (a - .08, a), (-a + .08, a), (-a, a - .08), (-a, -a + .08))] for y, s in ((0, 1), (.045, 1), (.065, .92), (.065, .3))], 'cone', 40, flip=True)]
def jersey():      # barrier block, 3 long with its joint
    f = Field((-1.5, 1.5), (0, .95), (-.4, .4), .03); d = np.maximum(smax(f.front(mf([(0, -.1), (.33, -.1), (.33, .10), (.23, .30, .06), (.115, .88, .05), (0, .88)]), .02), np.abs(f.X) - 1.45, .06), -f.Y); A = np.abs(np.abs(f.X) - .72)
    d = smax(d, -np.maximum(A - .20, f.Y - .11), .03)
    P = [solid(f, d, 'jersey', 120, longest=None, hard=40)]; P += [bx((s * 1.0, .74, z * .15), (.16, .09, .03), 'amber' if z > 0 else 'white', rot('x', -z * .19), skip='-z' if z > 0 else '+z') for s in (-1, 1) for z in (-1, 1)]
    return P + [tube([(x - .14, .86, 0), (x - .10, 1.0, 0), (x + .10, 1.0, 0), (x + .14, .86, 0)], .022, 'iron', 4, caps=False) for x in (-.75, .75)]
def mast(heads):      # car park light, 11 high, heads at x = +-1.5
    P = [bx((0, .04, 0), (.9, .08, .9), 'dsteel', skip='-y')] + [bx((s * .34, .12, t * .34), (.09, .10, .09), 'galv', skip='-y') for s in (-1, 1) for t in (-1, 1)] + [lathe([(0, .76), (.02, .80), (.52, .74), (.60, .66), (.60, .30)], 'conc', 16, 'y'), lathe([(.55, .29), (1.6, .27), (1.62, .24), (10.9, .13), (11.05, .16), (11.12, 0)], 'dsteel', 10, 'y'), bx((0, 1.1, .275), (.2, .5, .02), 'galv', skip='-z'), ring((0, 7.4, 0), .2, .03, 'galv', 10)]
    for s in ((1, -1) if heads == 2 else (1,)):
        P += [tube([(0, 10.55, 0), (s * .45, 10.92, 0), (s * .95, 10.96, 0)], .07, 'dsteel', 6, round_=.3, caps=False), rbox((s * 1.55, 10.94, 0), (1.35, .14, .66), .05, 'dsteel'), bx((s * 1.55, 10.855, 0), (1.1, .03, .5), LED, skip='+y')] + [bx((s * (1.2 + .1 * k), 11.05, 0), (.03, .10, .5), 'galv', skip='-y') for k in range(8)] + [bx((s * .92, 11.0, 0), (.24, .20, .3), 'galv', skip='-y')]
    return P
def mast1(): return mast(1)
def mast2(): return mast(2)


# ------------------------------------------------------------------ water tower: legs 6.2 high, tank radius 3.4 and 6.2 high
def tower():
    leg, R = 6.2, 3.4; P = []; c = [(math.cos(PI / 4 + i * PI / 2) * R * .92, math.sin(PI / 4 + i * PI / 2) * R * .92) for i in range(4)]
    for i, (x, z) in enumerate(c):
        x2, z2 = c[(i + 1) % 4]; P += [beam((x * 1.06, 0, z * 1.06), (x, leg, z), .34, 'iron'), bx((x * 1.06, .10, z * 1.06), (.95, .2, .95), 'conc', skip='-y'), beam((x, leg * .52, z), (x2, leg * .52, z2), .16, 'iron')]
        P += [bar((x * 1.05, .4, z * 1.05), (x2 * 1.02, leg * .5, z2 * 1.02), .05, 'galv'), bar((x2 * 1.05, .4, z2 * 1.05), (x * 1.02, leg * .5, z * 1.02), .05, 'galv'), bar((x, leg * .54, z), (x2, leg - .2, z2), .05, 'galv'), bar((x2, leg * .54, z2), (x, leg - .2, z), .05, 'galv')]
    P += [bx((0, leg + .02, z), (7.4, .24, .26), 'iron') for z in (-2.4, -.8, .8, 2.4)] + [lathe([(leg + .14, 0), (leg + .14, R + .42), (leg + .30, R + .42), (leg + .30, R - .1)], 'deckw', 20, 'y')]
    n = 30; A = np.linspace(0, TAU, n * 3 + 1); g = np.array([.0 if i % 3 else .075 for i in range(n * 3 + 1)]); shade = RNG.uniform(.75, 1.2, n); y0, y1 = leg + .30, leg + 6.5      # staves with grooves between them
    A = A + np.array([0 if i % 3 == 0 else (-.03 if i % 3 == 1 else .03) for i in range(n * 3 + 1)]); T = grid_part([[((R - g[i] - .012 * (y - y0)) * math.cos(a), y, (R - g[i] - .012 * (y - y0)) * math.sin(a)) for i, a in enumerate(A)] for y in np.linspace(y0, y1, 5)], 'stave', 30, flip=True)
    def tc(x, y, z): k = shade[(np.floor((np.arctan2(z, x) % TAU) / TAU * n)).astype(int) % n]; return mix((.40, .27, .17), (.20, .155, .12), .55 * step(y0 + 2.4, y0, y) + .3 * wob(x, y * .3, z, .9)) * k[:, None]
    P += [T.tint(tc)] + [ring((0, y, 0), R - .012 * (y - y0) + .015, .045, 'iron', 30, 4) for y in (y0 + .35, y0 + 1.0, y0 + 1.8, y0 + 2.9, y0 + 4.2, y0 + 5.5)] + [bx(((R + .02) * math.cos(a), y, (R + .02) * math.sin(a)), (.14, .16, .34), 'galv', rot('y', -a)) for y, a in ((y0 + .35, 1.2), (y0 + 1.0, 1.35), (y0 + 1.8, 1.2), (y0 + 2.9, 1.35), (y0 + 4.2, 1.2), (y0 + 5.5, 1.35))]
    m = 12; ro = [lathe([(y1 - .05 + k * .56, R + .42 - k * .92 + .06), (y1 + .02 + k * .56, R + .42 - k * .92 + .06), (y1 + .56 + k * .56, max(R + .42 - (k + 1) * .92, .15))], 'shingle', m, 'y', angle=20) for k in range(4)]; P += [p.tint(lambda x, y, z: mix((.20, .19, .21), (.31, .28, .27), wob(x, y, z, 2.) * .5 + .5)) for p in ro] + [lathe([(y1 - .06, 0), (y1 - .05, R + .4)], 'dark', m, 'y'), lathe([(y1 + 2.1, .34), (y1 + 2.3, .30), (y1 + 2.42, .0)], 'dsteel', 10, 'y')]
    for s in (-.22, .22): P.append(tube([(R + .62, .2, s), (R + .62, y1 - .3, s), (R + .5, y1 + .25, s), (R - 1.0, y1 + 1.15, s)], .035, 'galv', 4, caps=False))      # ladder with a safety cage
    P += [bar((R + .62, y, -.22), (R + .62, y, .22), .022, 'galv', 3) for y in np.arange(.5, y1, .42)]; H = np.linspace(-PI / 2, PI / 2, 7); cage = [np.array([(R + .62 + .52 * math.cos(a), y, .40 * math.sin(a)) for a in H]) for y in np.arange(leg - 2.4, y1, 1.1)]
    P += [tube(c_, .022, 'galv', 3, caps=False) for c_ in cage] + [bar(cage[0][i], cage[-1][i], .018, 'galv', 3) for i in (1, 3, 5)] + [tube([(0, leg, 0), (0, .45, 0), (1.4, .45, 0), (1.4, 0, 0)], .19, 'foil', 8, round_=.4, caps=False), ring((0, 3.2, 0), .22, .05, 'dsteel', 10)]
    return P


def walls(a, b, H, xs, zs, ys, holes, tint, t=.35, gap=.035):
    """Four walls of concrete slabs with open joints; holes in the front (+Z) as (x0, x1, y0, y1)."""
    P = []; g = gap
    def slab(x0, x1, y0, y1, z0, z1, skip=''): n = max(1, round((y1 - y0) / 1.7)); P.extend(lit(bx(((x0 + x1) / 2, y0 + (y1 - y0) * (k + .5) / n, (z0 + z1) / 2), (x1 - x0, (y1 - y0) / n, z1 - z0), 'conc', skip=skip + (' -y' if k else '') + (' +y' if k < n - 1 else '')), .35).tint(tint) for k in range(n))
    for y0, y1 in zip(ys, ys[1:]):
        for z0, z1 in zip(zs, zs[1:]): slab(a - t, a, y0 + g, y1 - g, z0 + g, z1 - g, '-x'); slab(-a, -a + t, y0 + g, y1 - g, z0 + g, z1 - g, '+x')
        for x0, x1 in zip(xs, xs[1:]):
            slab(x0 + g, x1 - g, y0 + g, y1 - g, -b, -b + t, '+z'); R = [(x0 + g, x1 - g, y0 + g, y1 - g)]
            for h in holes:      # cut the opening out of the slab: what is left are up to four rectangles
                R = [q for (u0, u1, v0, v1) in R for q in ([(u0, u1, v0, v1)] if h[0] >= u1 or h[1] <= u0 or h[2] >= v1 or h[3] <= v0 else [(u0, u1, v0, min(v1, h[2])), (u0, u1, max(v0, h[3]), v1), (u0, h[0], max(v0, h[2]), min(v1, h[3])), (h[1], u1, max(v0, h[2]), min(v1, h[3]))]) if q[1] - q[0] > .02 and q[3] - q[2] > .02]
            for q in R: slab(*q, b - t, b, '-z')
    P += [lit(bx((0, H / 2, s * (b - .2)), (2 * a - .5, H - .1, .1), 'dark'), .3) for s in (-1,)] + [lit(bx((s * (a - .2), H / 2, 0), (.1, H - .1, 2 * b - .5), 'dark'), .3) for s in (-1, 1)]
    return P


# ------------------------------------------------------------------ stair and lift core (12 x 6.5 x 8), front towards +Z, with a ticket machine at (4.5, 5)
def core():
    P = walls(6, 4, 6.5, [-6, -4.2, 1.2, 6], [-4, -1.3, 1.3, 4], [0, 3.25, 6.5], [(-3.75, -.25, 0, 2.75), (2.35, 4.05, 1.3, 5.3)], lambda x, y, z: mix((.60, .59, .56), (.34, .33, .31), .55 * step(1.3, 0, y) + .5 * (wob(x * 2.2, y * .25, z * 2.2, 1.) > .35) * step(2.5, 6.4, y) + .2 * wob(x, y, z, .7)))
    P += [bx((0, 6.18, 0), (11.2, .08, 7.2), 'concd', skip='-y'), bx((0, 6.52, 3.86), (12.1, .07, .42), 'galv', skip='-y'), bx((0, 6.52, -3.86), (12.1, .07, .42), 'galv', skip='-y'), bx((5.86, 6.52, 0), (.42, .07, 7.4), 'galv', skip='-y'), bx((-5.86, 6.52, 0), (.42, .07, 7.4), 'galv', skip='-y')]
    # lobby: bright walls, two lift doors, a ceiling light, sliding glass doors in a steel frame
    P += [bx((-2, 1.35, 2.72), (3.46, 2.76, .02), 'coolmid', skip='-z'), bx((-3.73, 1.35, 3.35), (.02, 2.7, 1.2), 'cooldim', skip='-x'), bx((-.27, 1.35, 3.35), (.02, 2.7, 1.2), 'cooldim', skip='+x'), bx((-2, .02, 3.4), (3.4, .04, 1.3), 'cooldim', skip='-y'), bx((-2, 2.70, 3.3), (2.6, .05, .5), COOL)]
    for x in (-2.8, -1.2): P += [bx((x, 1.12, 2.74), (1.12, 2.2, .03), 'dsteel', skip='-z'), bx((x - .25, 1.08, 2.77), (.47, 2.08, .02), 'alu', skip='-z'), bx((x + .25, 1.08, 2.77), (.47, 2.08, .02), 'alu', skip='-z'), bx((x, 2.36, 2.76), (.3, .14, .02), 'redled', skip='-z')]
    P += [bx((-2, 1.3, 2.76), (.10, .26, .02), 'screen', skip='-z')] + [bx((x, 1.33, 4.0), (w, 2.7, .12), 'dsteel') for x, w in ((-3.72, .12), (-.28, .12), (-2.92, .06), (-1.08, .06))] + [bx((-2, 2.66, 4.0), (3.5, .16, .14), 'dsteel'), bx((-2, .03, 4.0), (3.5, .06, .16), 'galv')]
    P += [bx((-2, 2.98, 4.75), (4.1, .16, 1.7), 'dsteel'), bx((-2, 2.885, 4.8), (3.4, .03, .22), LED, skip='+y'), bx((-2, 3.075, 4.75), (3.9, .04, 1.5), 'glassy', skip='-y')] + [bar((x, 3.05, 5.4), (x, 4.1, 4.02), .035, 'galv') for x in (-3.7, -.3)]
    # stair window with the flights behind it
    P += [bx((3.2, 3.3, 3.57), (1.68, 3.98, .02), 'coolmid', skip='-z')] + [bx((3.2, 1.75 + k * 1.05, 3.62), (1.75, .16, .08), 'concd', rot('z', .42 * (-1) ** k), skip='-z') for k in range(4)] + [bx((x, 3.3, 3.96), (.07, 4.0, .08), 'dsteel') for x in (2.38, 3.2, 4.02)] + [bx((3.2, y, 3.96), (1.7, .07, .08), 'dsteel') for y in (1.33, 2.3, 3.3, 4.3, 5.27)]
    # roof: lift machinery housing with louvres, hatch, small extract vents; downpipe and a wall lamp
    P += [rbox((-3, 6.95, -.6), (3.4, 1.5, 3), .06, 'case').tint(grime(MAT['case'][0], 7.2, .2))] + [bx((-3, 6.55 + .2 * k, .93), (2.6, .05, .10), 'grille', rot('x', .6), skip='-x +x') for k in range(5)] + [bx((-3, 6.95, .905), (2.6, 1.0, .02), 'dark', skip='-z'), rbox((3.3, 6.42, -1.6), (1.5, .4, 1.5), .06, 'galv'), bx((3.3, 6.66, -.95), (.5, .06, .1), 'dsteel')] + [lathe([(6.2, .22), (6.8, .22), (6.82, .34), (6.95, .28), (7.0, 0)], 'galv', 10, 'y', (x, 0, z)) for x, z in ((1.0, -2.4), (1.0, -1.2), (4.9, 1.8))]
    P += [tube([(5.6, 6.3, 4.1), (5.6, .5, 4.1), (5.6, .2, 4.35)], .10, 'galv', 6, round_=.2, caps=False), rbox((5.6, 6.1, 4.12), (.4, .36, .25), .04, 'galv'), bx((-4.9, 2.6, 4.1), (.5, .22, .22), 'dsteel'), bx((-4.9, 2.47, 4.12), (.4, .03, .16), WARM), bx((-5.1, 1.2, 4.03), (1.0, 2.1, .06), 'dsteel', skip='-z'), bx((-4.75, 1.15, 4.08), (.05, .22, .05), 'alu')]
    # ticket machine
    P += [rbox((4.5, .78, 5), (1.0, 1.56, .66), .07, 'hred'), bx((4.5, 1.72, 5.05), (1.3, .06, 1.0), 'dsteel'), bx((4.5, 1.15, 5.34), (.6, .42, .02), 'screen', skip='-z'), bx((4.5, .72, 5.34), (.6, .10, .03), 'dark', skip='-z'), bx((4.72, .92, 5.34), (.14, .10, .03), 'alu', skip='-z'), bx((4.5, .28, 5.34), (.7, .32, .02), 'white', skip='-z')] + [q for x in (3.55, 5.45) for q in (lathe([(0, .09), (.85, .09), (.9, 0)], 'yellow', 8, 'y', (x, 0, 5.3)),)]
    return P


def hut():      # stair hut 7 x 3.6 x 4.6, door towards +Z, aerials on the roof
    P = walls(3.5, 2.3, 3.6, [-3.5, .1, 2.6, 3.5], [-2.3, 0, 2.3], [0, 2.75, 3.6], [(-2.18, -.62, 0, 2.3)], lambda x, y, z: mix((.55, .50, .45), (.30, .28, .26), .6 * step(1.0, 0, y) + .45 * (wob(x * 2.4, y * .3, z * 2.4, 1.1) > .4) * step(1.8, 3.5, y) + .2 * wob(x, y, z, .8)))
    x = np.linspace(-3.85, 3.85, 45); w = .07 * np.sin(np.arange(45) * PI / 2 + .1); P += [grid_part([[(a, 3.62 + (z + 2.75) * .05 + b + y, z) for a, b in zip(x, w)] for y, z in ((-.05, -2.75), (0, -2.75), (0, 2.75), (-.06, 2.76))], 'galv', 70, flip=True).tint(lambda x, y, z: mix((.36, .39, .43), (.30, .20, .15), .6 * (wob(x * 1.5, 0, z, 1.2) > .5))), bx((0, 3.5, 0), (7.3, .12, 4.9), 'dsteel')]
    # open door: warm stairwell going down
    P += [bx((-1.4, 1.1, .92), (1.5, 2.36, .02), 'warmdim', skip='-z'), bx((-2.16, 1.1, 1.6), (.02, 2.3, 1.36), 'warmdim', skip='-x'), bx((-.64, 1.1, 1.6), (.02, 2.3, 1.36), 'warmdim', skip='+x'), bx((-1.4, 2.27, 1.5), (.8, .04, .8), WARM, skip='+y')] + [bx((-1.4, .02 - .0 * k, 2.1 - .3 * k), (1.5, .03, .26), 'concd' if k % 2 else 'warmdim', skip='-y') for k in range(4)] + [bar((-2.05, .95, 2.2), (-2.05, .55, 1.0), .03, 'galv')]
    P += [bx((x_, 1.12, 2.31), (.09, 2.4, .12), 'dsteel') for x_ in (-2.2, -.6)] + [bx((-1.4, 2.33, 2.31), (1.7, .1, .12), 'dsteel'), bx((-.02, 1.12, 2.75), (.07, 2.25, .92), 'hred', rot('y', -.35)), bx((.18, 1.05, 3.05), (.06, .16, .08), 'alu', rot('y', -.35)), bx((-1.4, 2.62, 2.45), (.56, .2, .32), 'dsteel'), bx((-1.4, 2.5, 2.47), (.44, .03, .24), LED, skip='+y')]
    P += [rbox((2.0, 1.3, 2.4), (.7, 1.0, .22), .04, 'galv'), bx((2.0, 1.45, 2.52), (.18, .16, .01), 'yellow', skip='-z'), tube([(2.0, 1.8, 2.36), (2.0, 3.4, 2.36)], .035, 'galv', 4, caps=False), tube([(1.8, .8, 2.36), (1.8, 0, 2.36)], .035, 'galv', 4, caps=False)]
    ax, az = 2.4, -1; P += [bar((ax, 3.6, az), (ax, 12.4, az), .10, 'galv', 6), bar((ax, 12.4, az), (ax, 18, az), .055, 'galv', 5), ring((ax, 9.5, az), .16, .04, 'dsteel', 8)] + [bar((ax, 11.8, az), (ax + 3.2 * math.cos(a), 3.85 if abs(math.cos(a)) < .3 else 3.85, az + 2.6 * math.sin(a)), .015, 'dsteel', 3) for a in (2.4, 4.0, 5.6)]
    for y, L, a in ((9.0, 2.2, .3), (13.2, 1.8, -.5), (15.6, 1.4, .9)):
        M = rot('y', a); P += [bar(np.array((ax, y, az)) + M @ np.array((-L * .3, 0, 0)), np.array((ax, y, az)) + M @ np.array((L, 0, 0)), .03, 'galv', 4)] + [bar(np.array((ax, y, az)) + M @ np.array((L * t, 0, -.55 + .3 * t)), np.array((ax, y, az)) + M @ np.array((L * t, 0, .55 - .3 * t)), .018, 'galv', 3) for t in np.linspace(-.28, .98, 7)]
    P += dish((-2.6, 4.45, -.6), .75, (.35, .5, .8)) + [bar((-2.6, 3.7, -.75), (-2.6, 4.4, -.7), .06, 'dsteel', 5)]
    return P
def dish(c, r, d, mat='case'):      # satellite dish looking along d
    d = np.array(d, float) / np.linalg.norm(d); u = np.cross([0, 1, 0], d); u /= np.linalg.norm(u); M = np.stack([np.cross(d, u) * 1., u, d], 1); M = M if np.linalg.det(M) > 0 else np.stack([-np.cross(d, u), u, d], 1)
    P = [lathe([(.30 * r, r), (.27 * r, r * .97), (.09 * r, r * .6), (0, 0)], mat, 16), lathe([(-.03, 0), (.06 * r, r * .6), (.24 * r, r * .97), (.30 * r, r)], mat, 16), bar((0, -r * .7, .15 * r), (0, 0, r * .85), .025, 'dsteel', 3), bar((0, r * .7, .15 * r), (0, 0, r * .85), .025, 'dsteel', 3), bx((0, 0, r * .85), (.14, .14, .2), 'dsteel')]; return [p.moved(M, c) for p in P]


def skylight():      # 9 x 6.6 glazed ridge over the atrium
    P = [bx((0, .30, 3.2), (9, .6, .2), 'conc'), bx((0, .30, -3.2), (9, .6, .2), 'conc'), bx((4.4, .30, 0), (.2, .6, 6.2), 'conc'), bx((-4.4, .30, 0), (.2, .6, 6.2), 'conc')]; H, y0 = 1.55, .62; xs = np.linspace(-4.35, 4.35, 9)
    for s in (-1, 1):
        P += [lit(poly3([(-4.35, y0, s * 3.2), (4.35, y0, s * 3.2), (4.35, H, 0), (-4.35, H, 0)], 'atrium', s < 0), 1), lit(poly3([(s * 4.35, y0, -3.2), (s * 4.35, y0, 3.2), (s * 4.35, H, 0)], 'atrium', s > 0), 1)]
        P += [beam((x, y0 + .02, s * 3.22), (x, H + .02, 0), .09, 'dsteel') for x in xs] + [beam((-4.4, (y0 + H) / 2 + .02, s * 1.6), (4.4, (y0 + H) / 2 + .02, s * 1.6), .06, 'dsteel'), beam((-4.45, y0, s * 3.24), (4.45, y0, s * 3.24), .13, 'dsteel'), beam((s * 4.4, y0, -3.2), (s * 4.4, y0, 3.2), .13, 'dsteel')]
    return P + [bx((0, H + .06, 0), (8.95, .08, .28), 'dsteel', skip='-y')] + [bx((x, y0 + .32, 2.35), (.9, .05, .14), 'galv', rot('x', .28)) for x in (-2.7, 2.7)]


def lattice():      # aerial mast 22 high, painted red and white, with dishes and sector antennas; top at 28
    H = 22; c = [(-.95, -.55), (.95, -.55), (0, 1.1)]; P = []; bays = 11; w = lambda y: 1 - .45 * y / H
    for i in range(3):
        a, b = np.array(c[i]), np.array(c[(i + 1) % 3]); P.append(bar((a[0], 0, a[1]), (a[0] * w(H), H, a[1] * w(H)), .075, 'band', 5))
        for k in range(bays):
            y, y2 = k * 2 + .3, k * 2 + 2.1; p, q = (a, b) if (k + i) % 2 else (b, a); P += [bar((a[0] * w(y), y, a[1] * w(y)), (b[0] * w(y), y, b[1] * w(y)), .035, 'band', 3), bar((p[0] * w(y), y, p[1] * w(y)), (q[0] * w(y2), y2, q[1] * w(y2)), .035, 'band', 3)]
        P.append(bx((a[0], .08, a[1]), (.6, .16, .6), 'conc', skip='-y'))
    P.append(bar((0, H - .5, 0), (0, H + 6, 0), .05, 'band', 5))
    for p in P: p.tint(lambda x, y, z: np.where((np.floor(y / 4.4) % 2 == 0)[:, None], (.80, .12, .08), (.90, .90, .87))) if p.mat == 'band' else None
    P += [bar((.12, .3, 0), (.10, 20, 0), .06, 'dark', 4), bx((1.7, .7, -.2), (.9, 1.4, .6), 'case'), bx((1.7, .75, .11), (.7, 1.0, .02), 'grille', skip='-z')] + dish((-.95, 9.0, .9), .85, (-.5, 0, 1)) + dish((.9, 12.6, .8), .62, (.8, 0, .8)) + dish((.2, 6.2, 1.3), .55, (.2, 0, 1))
    for k in range(3): a = k * TAU / 3 + .5; M = rot('y', -a); P += [bx(np.array((math.cos(a) * 1.15, 18.2, math.sin(a) * 1.15)), (.16, 2.0, .42), 'case', M), bar((.4 * math.cos(a), 18.8, .4 * math.sin(a)), (1.1 * math.cos(a), 18.8, 1.1 * math.sin(a)), .04, 'dsteel', 3), bar((.4 * math.cos(a), 17.6, .4 * math.sin(a)), (1.1 * math.cos(a), 17.6, 1.1 * math.sin(a)), .04, 'dsteel', 3)]
    return P


# ------------------------------------------------------------------ terrace
def parasol():      # table with a sunshade and three chairs; stands on the timber deck at y = 0
    P = [lathe([(.70, 0), (.70, .72), (.74, .74), (.78, .72), (.78, 0)], 'deckw', 16, 'y'), lathe([(0, .42), (.05, .42), (.08, .1), (.72, .06)], 'dsteel', 10, 'y'), bar((0, .7, 0), (0, 2.95, 0), .04, 'alu', 6)]; n = 8; R = 1.75
    for k in range(n):
        a0, a1 = k * TAU / n, (k + 1) * TAU / n; r = lambda a, q, y: (q * math.cos(a), y, q * math.sin(a)); m = 'fabric' if k % 2 else 'cream2'; am = (a0 + a1) / 2
        P += [grid_part([[r(a0, R, 2.16), r(am, R * .955, 2.13), r(a1, R, 2.16)], [r(a0, R, 2.30), r(am, R * .955, 2.27), r(a1, R, 2.30)], [r(a0, R * .5, 2.72), r(am, R * .47, 2.67), r(a1, R * .5, 2.72)], [r(a0, .05, 2.98), r(am, .05, 2.98), r(a1, .05, 2.98)]], m, 30, flip=True), bar(r(a0, .06, 2.90), r(a0, R, 2.27), .015, 'dsteel', 3)]
    P += [poly3([(1.6 * math.cos(-k * TAU / 8), 2.26, 1.6 * math.sin(-k * TAU / 8)) for k in range(8)], 'dark'), ball((0, 3.02, 0), .06, 'alu', 6, 4)]
    for k in range(3):      # chairs
        a = k * TAU / 3 + .3; M = rot('y', -a); C = [rbox((0, .46, 0), (.50, .06, .50), .025, 'cream2')] + [bar((x, 0, z), (x * .9, .9 if x > 0 else .45, z * .9), .022, 'dsteel', 3) for x in (-.22, .22) for z in (-.22, .22)] + [bx((.215, .74, 0), (.03, .30, .44), 'cream2')]; P += [q.moved(M, (1.08 * math.cos(a), 0, 1.08 * math.sin(a))) for q in C]
    return P + [lathe([(.78, .06), (.80, .07), (.92, .07)], 'glassy', 8, 'y', (.28, 0, .2)), ball((.28, .88, .2), .045, 'candle', 6, 4), lathe([(.78, .05), (.93, .06)], 'bottle2', 7, 'y', (-.3, 0, -.15)), lathe([(.78, .05), (.93, .06)], 'bottle', 7, 'y', (-.1, 0, .38))]
def shrub(seed, tall, flowers):
    g = np.random.default_rng(seed); P = [ball((0, .32, 0), .44, 'leaf', 9, 6, (1, .85 * tall, .85)).tint(lambda x, y, z: mix((.05, .11, .05), (.10, .21, .08), y))]; V, F, C = [], [], []
    for i in range(150):
        a, u = g.uniform(0, TAU), g.uniform(-.25, 1); r = math.sqrt(max(1 - u * u, 0)); n = np.array([r * math.cos(a), u, r * math.sin(a)]); p = n * np.array([.52, .47 * tall, .45]) * g.uniform(.88, 1.15) + (0, .34, 0); o = n + g.normal(size=3) * .42; o /= np.linalg.norm(o); d = np.cross(o, g.normal(size=3)); d /= np.linalg.norm(d); s = np.cross(o, d); L, W = g.uniform(.24, .38), g.uniform(.07, .10)
        b = len(V); V += [p - d * L * .5, p + s * W + o * .015, p + d * L * .5 - o * .04, p - s * W + o * .015]; F += [(b, b + 2, b + 1), (b, b + 3, b + 2)] if np.dot(np.cross(d * L, s * W), o) > 0 else [(b, b + 1, b + 2), (b, b + 2, b + 3)]; c = np.array([(.13, .28, .12), (.20, .39, .15), (.30, .48, .20)][g.integers(3)]) * g.uniform(.8, 1.2) * (.7 + .5 * max(u, 0)); C += [c, c]
    q = smooth_part(V, F, 'leaf', 20); V = np.array(V); fc = np.array(C); q.C = np.repeat(fc[:, None], 3, 1); P.append(q)
    if flowers: P += [ball((.5 * math.cos(a) * k, .62 + .28 * (1 - k * k), .42 * math.sin(a) * k), .065, 'band' if i % 3 else 'hred', 5, 3) for i, (a, k) in enumerate(zip(g.uniform(0, TAU, 9), g.uniform(.3, .95, 9)))]
    return P
def shrub1(): return shrub(3, 1., False)
def shrub2(): return shrub(4, 1.25, True)
def barc():      # bar counter 7 x 1.1 x 1.2, guests on the +Z side; stands on the deck at y = 0
    P = [bx((0, .52, 0), (6.8, 1.04, .9), 'deckw', skip='-y')] + [bx((-3.3 + .275 * i, .52, .47), (.20, .96, .05), 'ply' if i % 3 else 'deckw', skip='-z') for i in range(25)] + [rbox((0, 1.08, .06), (7.1, .09, 1.25), .03, 'dsteel'), bx((0, .98, .56), (6.7, .04, .04), 'candle'), tube([(-3.3, .22, .72), (3.3, .22, .72)], .03, 'copper', 5)]
    P += [bx((0, 1.45, -.95), (6.2, .06, .4), 'deckw'), bx((0, 1.95, -.95), (6.2, .06, .4), 'deckw'), bx((0, 1.7, -1.16), (6.3, 1.2, .04), 'warmdim')] + [bx((x, 1.15, -.95), (.08, 2.3, .42), 'dsteel') for x in (-3.1, 3.1)]
    for i in range(22): x = -2.8 + 5.6 * i / 21; y = 1.48 if i % 2 else 1.98; h = .26 + .1 * ((i * 7) % 5) / 5; P.append(lathe([(y, .055), (y + h * .6, .055), (y + h * .8, .02), (y + h, .022), (y + h, 0)], ['bottle', 'bottle2', 'glassy', 'hred'][(i * 3) % 4], 7, 'y', (x, 0, -.95)))
    for x in (-2.6, -1.3, 0, 1.3, 2.6): P += [lathe([(.72, 0), (.72, .19), (.80, .19), (.82, 0)], 'hred', 10, 'y', (x, 0, 1.25)), bar((x, 0, 1.25), (x, .72, 1.25), .035, 'alu', 5), lathe([(0, .2), (.04, .18), (.05, 0)], 'dsteel', 10, 'y', (x, 0, 1.25))]
    return P + [q for x in (-2.0, .8, 2.1) for q in (lathe([(1.125, .05), (1.28, .065)], 'glassy', 7, 'y', (x, 0, .2)),)] + [rbox((-3.0, 1.26, -.1), (.5, .28, .4), .04, 'alu')]


# ------------------------------------------------------------------ billboard frame (22.6 x 8.1, middle at y 7), its picture is laid on at z = .35
def billboard():
    bw, bh, by = 22, 7.5, 7; y0 = by - bh / 2; P = [lit(bx((0, by, 0), (bw + .5, bh + .5, .36), 'dsteel'), .8)]
    P += [rbox((0, by + s * (bh / 2 + .16), .2), (bw + .7, .34, .5), .08, 'galv') for s in (-1, 1)] + [rbox((s * (bw / 2 + .16), by, .2), (.34, bh + .66, .5), .08, 'galv') for s in (-1, 1)]
    for s in (-1, 1): x = s * bw * .32; P += [bx((x, y0 / 2, 0), (.5, y0, .5), 'dsteel', skip='-y'), bx((x, .08, 0), (1.3, .16, 1.3), 'conc', skip='-y'), beam((x, .2, -3.2), (x, y0 + 1.6, -.2), .24, 'dsteel'), bx((x, .08, -3.2), (.9, .16, .9), 'conc', skip='-y'), beam((x, y0 * .5, 0), (x, y0 * .45, -2.0), .14, 'dsteel')]
    P += [beam((s * bw * .32, .3, 0), (-s * bw * .32, y0 - .2, 0), .09, 'galv') for s in (-1, 1)] + [bx((0, y0 - .32, .95), (bw + .6, .07, 1.3), 'grille'), bx((0, y0 + .62, 1.58), (bw + .6, .05, .05), 'galv')] + [bar((x, y0 - .3, 1.58), (x, y0 + .62, 1.58), .025, 'galv', 3) for x in np.linspace(-bw / 2, bw / 2, 12)]
    for k in range(-2, 3): x = k * 4.5; P += [tube([(x, y0 - .3, 1.5), (x, y0 - .15, 2.5), (x, y0 + .15, 2.6)], .05, 'dsteel', 4, round_=.2, caps=False), rbox((x, y0 + .22, 2.5), (.9, .22, .4), .04, 'dsteel', M=rot('x', -.7)), bx((x, y0 + .31, 2.42), (.76, .03, .28), LED, rot('x', -.7), skip='-y')]
    return P + [bar((bw / 2 + .5, .1, z), (bw / 2 + .5, y0 + .5, z), .03, 'galv', 3) for z in (.6, 1.1)] + [bar((bw / 2 + .5, y, .6), (bw / 2 + .5, y, 1.1), .02, 'galv', 3) for y in np.arange(.4, y0, .4)]


# ------------------------------------------------------------------ the kicker: 12 long, 18.8 wide, rising from 0 at -X to 3.2 at +X
def kicker():
    L, W, h = 12, 18.8, 3.2; a = math.atan2(h, L); S = math.hypot(L, h); M = rot('z', a); P = []; g = np.random.default_rng(2); on = lambda s, y, z: (-L / 2 + s * math.cos(a) - y * math.sin(a), s * math.sin(a) + y * math.cos(a), z)
    for i in range(4):
        for k in range(6):
            s0, s1 = i * S / 4, (i + 1) * S / 4; z0 = -W / 2 + .8 + k * (W - 1.6) / 6; w = (W - 1.6) / 6; t = g.uniform(.80, 1.12); c = np.array(MAT['ply'][0]) * t * np.array([1, g.uniform(.95, 1.03), g.uniform(.9, 1.05)]); q = bx(on((s0 + s1) / 2, -.06, z0 + w / 2), (s1 - s0 - .035, .12, w - .035), 'ply', M, skip='-y'); P.append(q.tint(lambda x, y, z, c=c: np.tile(c, (len(x), 1))))
            P += [bx(on(s, .004, z), (.07, .01, .07), 'dsteel', M, skip='-y') for s in (s0 + .2, s1 - .2) for z in (z0 + .22, z0 + w - .22)]
    P.append(lit(bx(on(S / 2, -.16, 0), (S - .1, .06, W - .3), 'dark', M), .3))
    for s in (-1, 1):
        z = s * (W / 2 - .4)
        for i in range(14): P.append(bx(on((i + .5) * S / 14, -.02, z), (S / 14, .14, .78), 'yellow' if i % 2 else 'dark', M, skip='-y'))
        P += [beam(on(.2, -.32, z), on(S - .1, -.32, z), .22, 'galv')]
        for x in np.arange(-L / 2 + 2, L / 2 + .1, 2.4):
            y = (x + L / 2) / L * h - .3; P += [bar((x, 0, z), (x, y, z), .10, 'galv', 6), bx((x, .04, z), (.5, .08, .5), 'dsteel', skip='-y'), bar((x, 0, s * 4.6), (x, y, s * 4.6), .10, 'galv', 6), rbox((x, y * .55, z), (.26, .26, .26), .05, 'dsteel')]
            if y > .9: P += [bar((x, y * .55, z), (x, y * .55, s * 4.6), .07, 'galv', 5)]
        P += [bar((-L / 2 + 2, .15, z), (L / 2 - .4, h * .55, z), .07, 'galv', 5), bar((-L / 2 + 6.8, .15, z), (L / 2 - .4, h * .28, z), .07, 'galv', 5)]
    return P + [bx((L / 2 - .1, h - .14, 0), (.22, .34, W), 'galv'), bx((L / 2 - .3, h / 2 - .1, 0), (.12, h - .2, W - .3), 'dsteel')] + [bx((L / 2 + .02, h * .5, -W / 2 + 1.2 + i * 1.64), (.02, .7, .82), 'yellow', rot('x', .5)) for i in range(11)]


# ------------------------------------------------------------------ light helicopter: 11 long, rotor 10 across, nose towards +X, skids at y = 0
def heli():
    f = Field((-7.0, 3.4), (.3, 4.4), (-1.3, 1.3), .05); q = np.clip((f.X + 1.0) / -5.4, 0, 1); cab = smax(smax(f.side([(-1.9, 1.15, .5), (-2.2, 2.55, .5), (-.6, 2.95, .8), (1.0, 2.78, .8), (2.5, 1.85, .5), (3.05, 1.25, .4), (2.4, .82, .5), (-.6, .78, .6)], .4), f.plan(mirrored([(-2.6, 0), (-2.2, .72, .5), (-.4, 1.08, 1.0), (1.2, 1.0, .8), (2.7, .55, .5), (3.1, 0)]), .4), .55), f.front(mf([(0, .7), (.8, .75, .4), (1.10, 1.6, .7), (.72, 2.9, .5), (0, 3.0)]), .4), .25)
    boom = np.sqrt((f.Y - 2.25 - .25 * q) ** 2 + f.Z ** 2) - (.44 - .26 * q); boom = np.maximum(boom, np.maximum(f.X + 1.0, -6.3 - f.X)); fin = np.maximum(smax(f.side([(-6.75, 3.9, .1), (-6.15, 3.9, .1), (-5.2, 2.3, .3), (-5.9, 1.55, .3), (-6.35, 1.6, .1)], .1), np.abs(f.Z) - .11, .08), -(f.cyl_z(-5.95, 2.42, .46)))
    stab = smax(np.maximum(np.abs(f.X + 4.7) - .30, np.abs(f.Y - 2.45) - .045), np.abs(f.Z) - 1.15, .05); deck = smax(f.side([(-2.0, 2.4, .3), (-1.7, 3.12, .3), (.2, 3.2, .4), (.9, 2.6, .3)], .2), np.abs(f.Z) - .5, .25); d = smin(smin(smin(cab, boom, .5), fin, .12), smin(deck, stab, .05), .15); A = np.abs(f.Z)
    on = lambda reg, lift=.035, deep=.12: np.maximum(np.maximum(d - lift, -(d + deep)), reg); wind = np.maximum(f.side([(1.15, 2.74), (2.35, 1.9), (2.85, 1.42), (2.45, 1.30), (1.0, 1.32), (.72, 2.64)], .1), .05 - A); door = np.maximum(f.side([(.55, 2.5, .12), (.75, 1.45, .12), (-.35, 1.45, .12), (-.35, 2.55, .12)], .1), .4 - A); rear = np.maximum(f.side([(-.55, 2.55, .12), (-.55, 1.5, .12), (-1.55, 1.6, .12), (-1.5, 2.45, .12)], .1), .4 - A)
    red = lambda x, y, z: np.where(((y < 1.32 + .06 * (x < -1.5) * (-x - 1.5)) & (x > -1.7) | (x < -3.4) & (x > -4.1) | (x < -5.45))[:, None], (.74, .06, .07), (.93, .94, .95))
    P = [solid(f, d, 'hwhite', 1500, longest=.8).tint(red), solid(f, on(np.minimum(np.minimum(wind, door), rear)), 'glass', 420, longest=.7)]
    P += [lathe([(3.05, .30), (3.5, .16), (3.72, .14), (3.72, 0)], 'dsteel', 10, 'y', (-.45, 0, 0)), lathe([(3.62, .34), (3.74, .36), (3.80, .2), (3.86, 0)], 'galv', 10, 'y', (-.45, 0, 0))] + [lit(bx((-.45 + 2.75 * math.cos(b), 3.70 - .02, -2.75 * math.sin(b)), (4.9, .035, .27), 'dsteel', rot('y', b)), .8) for b in (.5, .5 + PI / 2, .5 + PI, .5 + 1.5 * PI)] + [bx((-.45 + 4.95 * math.cos(b), 3.68, -4.95 * math.sin(b)), (.5, .04, .275), 'yellow', rot('y', b)) for b in (.5, .5 + PI / 2, .5 + PI, .5 + 1.5 * PI)]
    P += [ring((-5.95, 2.42, 0), .47, .07, 'dsteel', 16, 5, 'z'), lathe([(-.08, .12), (.08, .12), (.09, 0)], 'galv', 8, 'z', (-5.95, 2.42, 0))] + [bx((-5.95 + .27 * math.cos(b), 2.42 + .27 * math.sin(b), 0), (.36, .08, .03), 'dsteel', rot('z', b)) for b in np.arange(7) * TAU / 7]
    for s in (-1, 1): P += [tube([(2.6, .32, s * 1.1), (2.2, .07, s * 1.1), (-1.9, .07, s * 1.1)], .06, 'dsteel', 6, round_=.4), tube([(1.2, .07, s * 1.1), (1.15, .55, s * .85), (1.1, .9, s * .4)], .055, 'dsteel', 5, round_=.3, caps=False), tube([(-1.1, .07, s * 1.1), (-1.1, .55, s * .85), (-1.1, .95, s * .4)], .055, 'dsteel', 5, round_=.3, caps=False), lathe([(0, .16), (.35, .14)], 'dark', 8, 'x', (-2.15, 2.85, s * .28)), ball((-4.7, 2.45, s * 1.2), .06, 'greenled' if s > 0 else 'redled', 6, 4)]
    return P + [ball((-6.45, 3.98, 0), .07, 'redled', 6, 4)]


def pigeon():
    return [ball((0, .02, 0), .12, 'bird', 8, 5, (1.55, .95, .95)), ball((.14, .11, 0), .055, 'neck', 6, 4, (1.05, 1.35, .95)), ball((.17, .20, 0), .052, 'bird', 6, 4), poly3([(-.12, .05, -.05), (-.12, .05, .05), (-.33, .0, .06), (-.33, .0, -.06)], 'bird'), smooth_part([(.215, .205, .015), (.215, .205, -.015), (.27, .185, 0), (.215, .185, 0)], [(0, 2, 1), (0, 3, 2), (1, 2, 3)], 'amber'), bar((.02, -.16, .04), (.02, -.08, .04), .012, 'amber', 3), bar((.02, -.16, -.04), (.02, -.08, -.04), .012, 'amber', 3)]


# ------------------------------------------------------------------ neon: letters and pictures drawn with strokes; each stroke is a black channel, its lit inside and a glass tube
def arc(cx, cy, rx, ry, a0, a1, n=9): t = np.radians(np.linspace(a0, a1, n)); return [(cx + rx * math.cos(k), cy + ry * math.sin(k)) for k in t]
ABC = {'S': (.62, [arc(.31, .755, .28, .245, 25, 270, 10) + arc(.31, .265, .30, .265, 90, -155, 10)[1:]]), 'K': (.62, [[(.04, 0), (.04, 1)], [(.60, 1), (.05, .42)], [(.24, .60), (.62, 0)]]), 'Y': (.66, [[(0, 1), (.33, .48), (.66, 1)], [(.33, .48), (.33, 0)]]),
       'B': (.60, [[(.04, 0), (.04, 1), (.32, 1)] + arc(.32, .765, .24, .235, 90, -90, 7)[1:] + [(.04, .53)], [(.32, .53)] + arc(.32, .265, .28, .265, 90, -90, 7)[1:] + [(.04, 0)]]), 'A': (.68, [[(0, 0), (.34, 1), (.68, 0)], [(.13, .34), (.55, .34)]]), 'R': (.62, [[(.04, 0), (.04, 1), (.32, 1)] + arc(.32, .74, .26, .26, 90, -90, 7)[1:] + [(.04, .48)], [(.32, .48), (.62, 0)]]),
       'M': (.78, [[(.02, 0), (.06, 1), (.39, .35), (.72, 1), (.76, 0)]]), 'E': (.54, [[(.54, 1), (.04, 1), (.04, 0), (.54, 0)], [(.04, .52), (.46, .52)]]), 'N': (.64, [[(.04, 0), (.04, 1), (.60, 0), (.60, 1)]]), '2': (.58, [arc(.29, .72, .27, .28, 165, -30, 9) + [(.02, 0), (.58, 0)]]), '4': (.62, [[(.46, 0), (.46, 1), (.0, .30), (.62, .30)]]),
       'H': (.62, [[(.04, 0), (.04, 1)], [(.58, 0), (.58, 1)], [(.04, .52), (.58, .52)]]), 'O': (.72, [arc(.36, .5, .34, .5, 90, 450, 17)]), 'T': (.62, [[(0, 1), (.62, 1)], [(.31, 1), (.31, 0)]]), 'L': (.52, [[(.04, 1), (.04, 0), (.52, 0)]]), 'X': (.62, [[(0, 0), (.62, 1)], [(0, 1), (.62, 0)]]), 'I': (.10, [[(.05, 0), (.05, 1)]]), 'P': (.60, [[(.04, 0), (.04, 1), (.32, 1)] + arc(.32, .73, .27, .27, 90, -90, 7)[1:] + [(.04, .46)]]), ' ': (.34, []), 'v': (.6, [[(.3, 1), (.3, .06)], [(.02, .36), (.3, .03), (.58, .36)]])}
def word(s, h, gap=.26, x0=0.):
    out, x = [], x0
    for ch in s: w, st = ABC[ch]; out += [[(x + a * h, b * h) for a, b in q] for q in st]; x += (w + gap) * h
    return out, x - gap * h
PINK, CYAN, GOLD, ROSE, RED, BLUE = (1, .16, .72), (.10, .80, 1), (1, .50, .06), (1, .16, .42), (1, .13, .08), (.16, .50, 1); S = {}      # sign -> [(colour, strokes)] with its middle at (0, 0)
def center(groups, w0, w1, h): return [(c, [[(x - (w0 + w1) / 2, y - h / 2) for x, y in q] for q in st]) for c, st in groups]
g_ = lambda cx, cy, s, pts: [(cx + a * s, cy + b * s) for a, b in pts]
a_, w_ = word('SKY BAR', 3.4, .30, 5.2); S['skybar'] = center([(PINK, a_), (CYAN, [g_(1.7, 1.9, 1.7, [(-1, .85), (1, .85), (0, -.15), (-1, .85)]), g_(1.7, 1.9, 1.7, [(0, -.15), (0, -1.05)]), g_(1.7, 1.9, 1.7, [(-.5, -1.08), (.5, -1.08)])]), (GOLD, [g_(1.7, 1.9, 1.7, [(.15, .35), (.80, 1.35)]), g_(1.7, 1.9, 1.7, arc(-.30, .55, .15, .15, 0, 360, 10))])], 0, w_, 3.4)
a_, w_ = word('RAMEN', 3.2, .28, 5.4); b_, w2 = word('24H', 3.2, .28, w_ + 1.5); S['ramen'] = center([(GOLD, a_), (RED, b_), (RED, [g_(1.9, 1.3, 1.8, [(-1, .15)] + [(math.sin(t) * .98, .15 - (1 - abs(math.sin(t)) ** 2.2) * .85) for t in np.linspace(-1.35, 1.35, 11)] + [(1, .15), (-1, .15)])]), (CYAN, [g_(1.9, 1.3, 1.8, [(k + .13 * math.sin(t * TAU), .40 + .72 * t) for t in np.linspace(0, 1, 9)]) for k in (-.42, 0, .42)])], 0, w2, 3.2)
a_, w_ = word('HOTEL', 5.0, .34); S['hotel'] = center([(CYAN, a_), (PINK, [[(0, -1.0), (w_, -1.0)]])], 0, w_, 5.0)
a_, w_ = word('KARAOKE', 4.2, .30, 5.6); S['karaoke'] = center([(ROSE, a_), (GOLD, [g_(2.1, 2.1, 2.2, [((.44 if i % 2 else 1) * math.sin(i * PI / 5), (.44 if i % 2 else 1) * math.cos(i * PI / 5)) for i in range(11)])])], 0, w_, 4.2)
a_, w_ = word('EXITv', .72, .30); S['exit'] = center([(CYAN, a_)], 0, w_, .72); a_, w_ = word('OPEN', .56, .30); S['open'] = center([(RED, a_), (CYAN, [[(-.28, -.22), (w_ + .28, -.22), (w_ + .28, .78), (-.28, .78), (-.28, -.22)]])], 0, w_, .56)
S['cat'] = [(CYAN, [g_(0, -.1, 2.7, [(0, -.88), (-.62, -.80), (-.95, -.42), (-1, .1), (-.92, .95), (-.42, .58), (0, .62), (.42, .58), (.92, .95), (1, .1), (.95, -.42), (.62, -.80), (0, -.88)])]), (GOLD, [g_(0, -.1, 2.7, arc(s * .42, .02, .15, .22, 0, 360, 12)) for s in (-1, 1)]), (PINK, [g_(0, -.1, 2.7, [(-.26, -.40), (-.12, -.52), (0, -.36), (.12, -.52), (.26, -.40)])]), (CYAN, [g_(0, -.1, 2.7, [(s * .64, -.26), (s * 1.26, -.16)]) for s in (-1, 1)] + [g_(0, -.1, 2.7, [(s * .62, -.42), (s * 1.24, -.52)]) for s in (-1, 1)])]
S['park'] = [(BLUE, [[(-1.1, -1.4)] + arc(1.1, -1.1, .3, .3, -90, 0, 4) + arc(1.1, 1.1, .3, .3, 0, 90, 4) + arc(-1.1, 1.1, .3, .3, 90, 180, 4) + arc(-1.1, -1.1, .3, .3, 180, 270, 4)]), ((.95, .97, 1), [[(x * 1.75 - .52, y * 1.75 - .875) for x, y in q] for q in ABC['P'][1]])]
S['arrow'] = [(GOLD, [[(-3.0, -.42), (.9, -.42), (.9, -1.25), (3.1, 0), (.9, 1.25), (.9, .42), (-3.0, .42), (-3.0, -.42)]]), (PINK, [[(x - .50, .13), (x - .22, 0), (x - .50, -.13)] for x in (-2.0, -.9, .2)])]
def neon(key):
    P = []; H = max(abs(y) for _, st in S[key] for q in st for _, y in q) * 2; w = {'exit': .10, 'open': .075, 'park': .20, 'arrow': .24}.get(key, .30); d = w * .9; r = w * .30
    for i, (c, st) in enumerate(S[key]):
        if key == 'arrow' and i == 1: w = .11; d = w * .9; r = w * .3
        core_ = tuple(.38 + .62 * k for k in c); glow(f'{key}{i}t', core_, 2.6); glow(f'{key}{i}c', c, .9)
        for q in st:
            p = np.array(q, float); shut = np.allclose(p[0], p[-1]) and len(p) > 3; t = np.diff(p, axis=0); t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9; n = np.stack([-t[:, 1], t[:, 0]], 1); a = n[-1] if shut else n[0]; b = n[0] if shut else n[-1]
            N = [a] + list(n[:-1] * 0) + [b]; N = np.array([a + n[0] if shut else n[0]] + [n[k] + n[k + 1] for k in range(len(n) - 1)] + [n[-1] + n[0] if shut else n[-1]]); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9; ref = np.r_[n[:1], n]; N /= np.maximum(np.sum(N * ref, 1), .45)[:, None]; T = np.zeros_like(p)
            if not shut: T[0], T[-1] = -t[0] * w * .8, t[-1] * w * .8
            o = p + T; row = lambda k, z: np.c_[o + N * k, np.full(len(o), z)]
            P += [grid_part(np.stack([row(-w, -d), row(-w, 0), row(w, 0), row(w, -d)], 1), 'dark', 20, flip=True), grid_part(np.stack([row(-w * .80, .004), row(w * .80, .004)], 1), f'{key}{i}c', 20, flip=True)]
            if not shut: P += [poly3([(*(o[e] + N[e] * k), z) for k, z in ((-w, -d), (w, -d), (w, 0), (-w, 0))], 'dark', e == -1) for e in (0, -1)]
            P.append(tube(np.c_[p, np.full(len(p), r * 1.5)], r, f'{key}{i}t', 5, closed=False))
    return [lit(p, .3) for p in P]


PROPS = dict(sedan=sedan, hatch=hatch, suv=suv, van=van, acbig=acbig, acsmall=acsmall, blades=blades, vent=vent, turbine=turbine, cone=cone, jersey=jersey, mast1=mast1, mast2=mast2, tower=tower, core=core, hut=hut, skylight=skylight, lattice=lattice,
             parasol=parasol, shrub1=shrub1, shrub2=shrub2, bar=barc, billboard=billboard, kicker=kicker, heli=heli, pigeon=pigeon, **{'neon_' + k: (lambda k=k: neon(k)) for k in S})
META = dict(neon={k: [[[round(v, 3) for v in c], [[[round(x, 3), round(y, 3)] for x, y in q] for q in st]] for c, st in g] for k, g in S.items()})      # the strokes again, for the glow and the reflections on the wet roof
