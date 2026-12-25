"""Am Himmelsland, Kleeschen's letter office: conveyor belts, date stamp on its post, ink pad, inkwell and quill, glue pot, cardboard ramp, mail sack, pigeonholes with the towns' names, banker's lamp, letters, parcels, golden book, mitre, postage stamps. 1 unit = 1 cm."""
from slippers import *
import slippers, xmas
from xmas import U, RNG
from bakery import drape, grid, topfn, blot
MAT.update(alum=((.70, .72, .75), .34, .85, .1, 0), rubk=((.055, .055, .06), .82, 0, 0, 0), hazy=((.96, .76, .10), .45, 0, .4, 0), ironb=((.050, .052, .060), .26, .15, 1, 0), redl=((.60, .045, .08), .15, 0, 1, 0), inkb=((.030, .045, .22), .05, 0, 1, 0), inkf=((.055, .075, .32), .42, 0, .35, 33), oakc=((.44, .255, .135), .44, 0, .45, 28), oaku=((.42, .24, .125), .46, 0, .45, 36),
           oakin=((.20, .115, .065), .75, 0, 0, 28), kraftp=((.76, .57, .36), .86, 0, .05, 0), twine=((.94, .90, .80), .8, 0, 0, 0), tapeb=((.70, .50, .27), .22, 0, .8, 0), sackg=((.80, .75, .62), .95, 0, 0, 43), greeng=((.035, .42, .20), .13, 0, 1, 20), warml=((1, .78, .46), .42, 0, 0, 20), wall=((.40, .21, .10), .30, 0, .8, 36), leath=((.52, .07, .09), .45, 0, .35, 40), gluew=((.95, .93, .87), .10, 0, 1, 0), quillw=((.96, .95, .92), .7, 0, .1, 0))
DOWN = rot('x', -PI / 2)      # lettering lying flat, read from the south
def flat(t, s, mat, c, x, y, z, w=None, a=0.): return lit(text(t, s, mat, c, w).moved(rot('y', a) @ DOWN, (x, y, z)), 1)
def flipped(p): q = Part(p.V, p.F[:, ::-1], -p.N[:, ::-1], p.mat); q.lit = p.lit; q.C = None if p.C is None else p.C[:, ::-1]; return q
def shape(P, c, y=0., mat='paperx'): q = lit(col(tri(P, y), c), 1); q.mat = mat; return q
def starp(x, z, r, k=.42): return [(x + r * (1 if i % 2 == 0 else k) * sin(i * PI / 5), z - r * (1 if i % 2 == 0 else k) * cos(i * PI / 5)) for i in range(10)]
def ring(x, z, r, y, w, c, mat='paperx', n=28): return lit(sheet([[(x + q * cos(t), y, z + q * sin(t)) for t in np.linspace(0, TAU, n + 1)] for q in (r - w, r)], mat, [[c] * (n + 1)] * 2), 1)


# ------------------------------------------------------------------ conveyor belt (the rubber itself moves and comes from the game), along X
def belt(L, w):
    z1 = w / 2; out = []
    for s in (-1, 1):
        zz = s * (z1 + .42); out += [rbox((0, .50, zz), (L + 2, 1.0, .80), .14, 'alum'), lit(bx((0, 1.004, zz), (L - 9, .02, .20), 'dark', skip=('-y',)), .9), lit(bx((0, .52, zz + s * .402), (L + 1, .22, .02), 'dark'), .9)]
        out += [lit(disc(.17, .10, 'steel', 8, 'y', (x, 1.02, zz)), .9) for x in np.arange(-L / 2 + 6.5, L / 2 - 5, 7.5)] + [lit(disc(.30, .95, 'steel', 8, 'z', (x, .22, s * (z1 - .40))), .7) for x in np.arange(-L / 2 + 2.4, L / 2 - 2, 2.2)]
        out.append(lit(col(bx((0, .185, s * (z1 - .45)), (L - 1, .02, 1.3), 'rubk', skip=('-y',)), (.04, .04, .045)), 1))
        for e in (-1, 1):
            for k in range(6): x = e * (L / 2 + .6 - k * .8); out.append(lit(col(bx((x, 1.012, zz), (.8, .03, .74), 'hazy', skip=('-y',)), (.96, .76, .10) if k % 2 == 0 else (.06, .06, .065)), .9))
    for e in (-1, 1):
        x = e * (L / 2 - .1); out += [lit(rbox((x, .20, 0), (2.4, .46, w - .02), .10, 'alum'), .8), lit(col(bx((x + e * .85, .434, 0), (.34, .02, w - .3), 'hazy', skip=('-y',)), (.96, .76, .10)), 1)] + [lit(bx((x - e * .25, .434, z), (1.5, .02, .13), 'dark', skip=('-y',)), 1) for z in np.arange(-z1 + .5, z1 - .3, .62)]
    return out


# ------------------------------------------------------------------ the date stamp: post, and the arm that turns about X at the top of the post (0, 20, 0); the stamp sits 26 to the south
def stamppost():
    out = [lathe([(0, 0), (0, 5.95), (.35, 6.15), (.85, 6.05), (1.15, 5.5), (1.35, 4.7), (1.9, 3.5), (2.6, 2.5), (3.2, 2.1), (3.5, 2.45), (3.95, 2.45), (4.25, 1.85), (6, 1.62), (13.6, 1.45), (15.0, 1.7), (15.4, 2.3), (16.0, 2.3), (16.2, 0)], 'ironb', 36, 'y', angle=35)]
    out += [lit(lathe([(a, b), (a + h, c)], 'gilt', 36, 'y'), .9) for a, h, b, c in ((1.165, .09, 5.50, 5.30), (3.62, .16, 2.475, 2.475), (15.6, .16, 2.325, 2.325))] + [lit(tube([(1.50 * cos(t), 5.2 + k * 8.0 / 60, 1.50 * sin(t)) for k in range(61) for t in [k * .52 + q]], .07, 'gilt', 4, caps=False), .8) for q in (0, PI)]
    out += [rbox((0, 16.9, 0), (5.8, 1.5, 4.6), .5, 'ironb', 2)] + [rbox((s * 2.35, 19.2, 0), (.95, 5.2, 4.0), .42, 'ironb', 2) for s in (-1, 1)] + [q for s in (-1, 1) for q in (disc(1.05, .5, 'brassx', 6, 'x', (s * 3.0, 20, 0)), disc(.45, .8, 'steel', 12, 'x', (s * 3.1, 20, 0)))]
    out += [rbox((0, 21.9, -.2), (5.7, .75, 3.4), .32, 'ironb', 2), lathe([(22.1, 1.7), (22.5, 1.75), (22.9, 1.55), (23.0, 1.3)], 'brassx', 22, 'y')] + [tube([(1.42 * sin(p) * cos(a), 23.6 + 1.42 * cos(p), 1.42 * sin(p) * sin(a)) for p in np.linspace(0, 2.0, 9)], .085, 'brassx', 5) for a in (0, PI / 2, PI, 3 * PI / 2)] + [ball((0, 25.05, 0), .2, 'brassx', 8, 5)]
    return out
def stamparm():
    out = [disc(1.45, 3.0, 'ironb', 22, 'x'), disc(.75, 3.4, 'brassx', 14, 'x')]; z0 = 26.
    for s in (-1, 1): out += [tube([(s * .95, 0, 0), (s * .95, -.9, 6), (s * .95, -5.0, 15.5), (s * .95, -9.4, 22), (s * .95, -10.4, 25.4)], .64, 'redl', 10, round_=3.0)]
    out += [tube([(-.95, y, z), (.95, y, z)], .30, 'brassx', 8) for y, z in ((-1.6, 7.6), (-5.0, 15.5))] + [tube([(.0 + .62 * cos(t * 2.6), -.4 - t * .33, 2.0 + t * .72 + .5 * sin(t * 2.6)) for t in np.linspace(0, 17, 110)], .13, 'steel', 5)]
    # the stamp itself: 9 along the road, 11 across; rubber face at y = -19.7
    y = lambda h: -20. + h; out += [rbox((0, y(.75), z0), (9.0, .9, 11.0), .12, 'rubk'), rbox((0, y(1.4), z0), (9.4, .45, 11.4), .12, 'brassx'), rbox((0, y(2.95), z0), (10.0, 2.7, 12.0), .75, 'wall', 2), rbox((0, y(5.4), z0 - .6), (8.2, 3.2, 8.4), .7, 'ironb', 2), disc(2.1, 1.3, 'ironb', 22, 'y', (0, y(9.6), z0)), lathe([(y(6.6), 2.6), (y(7.4), 2.4), (y(8.2), 1.5), (y(9.2), 1.35)], 'brassx', 24, 'y', (0, 0, z0))]
    out += [lathe([(y(10.1), 0), (y(10.1), 1.35), (y(10.6), 1.5), (y(11.2), 1.05), (y(12.3), .95), (y(13.2), 1.35), (y(14.3), 2.15), (y(15.4), 2.35), (y(16.4), 1.95), (y(17.05), 1.05), (y(17.25), 0)], 'redl', 26, 'y', (0, 0, z0)), lit(lathe([(y(10.95), 1.24), (y(11.05), 1.24)], 'gilt', 20, 'y', (0, 0, z0)), .9)]
    M = rot('x', .62); at = lambda x, d, l=0.: tuple(np.array((0, y(6.35), z0 + 3.95)) + M @ np.array((x, l, d))); out += [rbox(at(0, 0), (8.0, 1.3, 4.8), .35, 'brassx', 2, M)] + [lit(rbox(at(x, 0, .62), (w, .16, 3.5), .07, 'enamel', 1, M), .8) for x, w in ((-2.35, 2.3), (1.3, 4.5))] + [lit(text(t, s_, 'enamel', c, w).moved(M @ DOWN, at(x, .05, .74)), 1) for t, s_, c, x, w in (('6', 3.5, (.72, .06, .12), -2.35, 2), ('DEC', 2.9, (.07, .07, .09), 1.3, 4.0))]
    out += [q for s in (-1, 1) for q in (disc(1.35, .7, 'brassx', 18, 'x', (s * 4.45, y(5.5), z0 - .8)), disc(.5, .9, 'ironb', 10, 'x', (s * 4.5, y(5.5), z0 - .8)))]
    out += [flipped(flat(t, s_, 'inkb', (.60, .06, .11), 0, y(.27), z0 + z, w)) for t, s_, z, w in (('6 DEC', 4.0, -1.0, 7.6), ('AM HIMMELSLAND', 1.4, 3.0, 7.6))]
    out += [flipped(shape([(x - a / 2, z0 + z - b / 2), (x + a / 2, z0 + z - b / 2), (x + a / 2, z0 + z + b / 2), (x - a / 2, z0 + z + b / 2)], (.60, .06, .11), y(.27), 'inkb')) for x, z, a, b in ((0, -5, 8.4, .4), (0, 5, 8.4, .4), (-4, 0, .4, 10.4), (4, 0, .4, 10.4))]; return out


# ------------------------------------------------------------------ ink and glue
def inkpad():      # tin 14 x 9, hinged lid leaning back to the north, soaked pad, ink over the rim at the north-west corner
    out = [lit(rbox((0, .68, 0), (14, 1.36, 9), .32, 'ironb', 2), .6), lit(rbox((0, 1.36, 0), (12.7, .62, 7.7), .26, 'inkf', 2).tint(lambda x, y, z: lay(np.tile((.055, .075, .32), (len(x), 1)), (.02, .03, .13), .8 * step(.1, .9, wob(x * .35, 0 * x, z * .4, 1.)))), .7)] + [tube([(sx * 6.75, 1.40, sz * 4.25) for sx, sz in ((1, 1), (1, -1), (-1, -1), (-1, 1))], .16, 'ironb', 6, True, round_=.4)]
    M, t = rot('x', 1.36), (0, 1.42, -4.55); L = [rbox((0, -.10, -4.6), (14, .42, 9), .2, 'redl', 2), tube([(sx * 6.8, .14, -4.6 + sz * 4.3) for sx, sz in ((1, 1), (1, -1), (-1, -1), (-1, 1))], .22, 'redl', 6, True, round_=.4), lit(rbox((0, .13, -4.6), (11.8, .06, 6.8), .02, 'paperx'), .9), flat('T\u00cbNT', 4.2, 'paperx', (.06, .10, .38), 0, .18, -5.5, 9), flat('BLO \u00b7 BLEU', 1.7, 'paperx', (.70, .07, .12), 0, .18, -2.5, 9)]
    out += [p.moved(M, t) for p in L] + [tube([(x, 1.42, -4.62), (x + 3, 1.42, -4.62)], .26, 'steel', 8) for x in (-5.6, 2.6)]
    return out + [lit(ball((-6.7, .75, -3.6), 1, 'inkb', 14, 8, (1.15, .85, 1.3)), .6), lit(ball((-5.6, 1.5, -2.9), 1, 'inkb', 12, 6, (1.6, .28, 1.2)), .8), lit(ball((-7.5, .15, -4.4), 1, 'inkb', 14, 6, (1.8, .28, 1.6)), .8)]
def inkwell():      # square glass bottle with a quill in it; 2.6 in radius
    out = [rbox((0, 1.55, 0), (4.3, 3.1, 4.3), .62, 'inkb', 2), lathe([(2.9, 1.55), (3.15, 1.25), (3.7, 1.2), (3.75, 1.45), (4.05, 1.45), (4.1, 1.2), (3.9, 1.05), (3.6, .9), (3.55, 0)], 'inkb', 20, 'y'), lathe([(3.18, 1.27), (3.25, 1.36), (3.5, 1.36), (3.6, 1.24)], 'brassx', 20, 'y')]
    out += [lit(rbox((0, 1.5, 2.13), (3.0, 1.8, .10), .04, 'paperx'), .9), lit(text('T\u00cbNT', 1.2, 'paperx', (.06, .10, .38), 2.5).moved(t=(0, 1.5, 2.2)), 1)]
    A, B, C_ = np.array((.1, 1.6, 0)), np.array((3.0, 9.0, -1.6)), np.array((8.6, 15.2, -2.2)); q = lambda t: (1 - t) ** 2 * A + 2 * t * (1 - t) * B + t * t * C_; ts = np.linspace(0, 1, 17); out.append(tube([q(t) for t in ts], [.17 - .13 * t for t in ts], 'quillw', 6))
    side = np.array((.35, -.10, .93)); side /= np.linalg.norm(side); tt = np.linspace(.30, 1, 40)
    for s, k in ((1, 1.0), (-1, .72)):
        P, T = [], []
        for i, t in enumerate(tt):
            u = (t - .30) / .70; w = k * 1.75 * (sin(PI * min(1, .10 + .90 * u) ** .75)) ** .75 * (1 - .30 * (i % 7 == 3)) + .03 if u < 1 else .03; d = q(min(1, t + .02)) - q(t - .02); d /= np.linalg.norm(d); row = [q(t) + side * s * w * v + d * w * .75 * v + np.array((0, .22, 0)) * v * v * (1 if i % 2 else .8) for v in (0, .5, 1)]; P.append(row); c = np.array((.97, .96, .93)) * (1 - .10 * (i % 2)); g = np.array((.88, .66, .24)); m = float(np.clip((u - .80) / .16, 0, 1)); T.append([c * (1 - m) + g * m] * 3)
        a = sheet(P, 'quillw', T, up=(-.4, .3, .5), angle=20); a.lit = .8; out.append(a)
    return out
def gluepot():      # white jar lying along X, mouth at +X, blue bands, label on top, glue in the mouth; brush beside it
    c = (0, 3.5, 0); out = [lathe([(-4.3, 0), (-4.3, 2.9), (-4.0, 3.42), (-3.4, 3.5), (2.5, 3.5), (3.2, 3.2), (3.6, 2.6), (4.2, 2.5), (4.3, 2.72), (4.8, 2.72), (4.9, 2.5), (4.8, 2.25)], 'glazew', 34, 'x', c, angle=40), lit(lathe([(4.8, 2.25), (3.4, 2.15), (3.0, 2.4), (1.0, 2.6), (.9, 0)], 'glazew', 26, 'x', c), .5)] + [lit(lathe([(a, 3.512), (a + .32, 3.512)], 'glazeb', 34, 'x', c), .9) for a in (-3.5, 2.0)]
    def on(p, l):      # wraps a flat part round the jar
        q = grid(p, .8); x, z = q.V[:, 0], q.V[:, 2] / 3.5; r = 3.53 + l; V = np.stack([x, 3.5 + r * np.cos(z), r * np.sin(z)], 1); a = z[q.F]; o = Part(V, q.F, np.stack([0 * a, np.cos(a), np.sin(a)], 2), 'paperx'); o.C, o.lit = q.C, 1; return o
    out += [on(shape([(-2.9, -2.6), (1.5, -2.6), (1.5, 2.6), (-2.9, 2.6)], (.95, .92, .82)), .0), on(flat('PECH', 2.3, 'paperx', (.10, .24, .52), -.7, 0, -.5, 3.9), .04), on(flat('100 ml', .95, 'paperx', (.72, .08, .13), -.7, 0, 1.4, 3), .04)]
    g = Field((2.6, 8.6), (-.02, 3.6), (-3.2, 3.2), .13); d = smin(g.ball((3.6, 2.3, 0), 1.5, (1.5, .85, 1.35)), g.ball((5.7, .55, 0), 1.9, (1.3, .45, 1.15)), 1.0); d = smax(d, .0 - g.Y, .1); out.append(lit(solid(g, d, 'gluew', 420, longest=1.5), .7))
    B = lambda x: (x, .55, 5.1 + .05 * x); out += [tube([B(-6.0), B(-2), B(1.6), B(2.6)], [.30, .46, .34, .42], 'stickx', 9), tube([B(2.5), B(3.9)], .52, 'brassx', 12)] + [lit(tube([np.array(B(3.8)) + (0, r * sin(a), r * cos(a)), np.array(B(5.6)) + (0, .8 * r * sin(a) - .1, 1.25 * r * cos(a))], [.10, .05], 'gluew', 3), .7) for a, r in [(k * 2.4, .40 * (k / 26) ** .5) for k in range(26)]]
    return out


# ------------------------------------------------------------------ the jump: a parcel folded flat, rises from 0 at x = -4.5 to 2.6 at x = 4.5, 16.5 wide
def chute():
    L, h, W = 9., 2.6, 16.5; a = math.atan2(h, L); ls = math.hypot(L, h); M = rot('z', a); at = lambda x, z, y=0.: tuple(np.array([-L / 2, 0, 0]) + M @ np.array([x, y, z])); k = np.array(MAT['kraftp'][0]); T = lambda p, x, z, y=.035: lit(p.moved(M @ rot('y', PI), at(x, z, y)), 1)
    tone = lambda x, y, z: k[None] * (.94 + .07 * wob(x * .5, 0 * x, z * .35, 1.) + .05 * np.sin(z * 3.2))[:, None]
    out = [lit(rbox((0, 0, 0), (ls + .25, .05, W), .02, 'kraftp').tint(tone), .9).moved(M, at(ls / 2, 0, 0)), lit(col(rbox((0, 0, 0), (ls + .15, .05, W), .02, 'kraftp'), k * .85), .7).moved(M, at(ls / 2, 0, -.38))]
    for s in (-1, 1):      # corrugated edges
        out += [lit(col(tube([at(x, s * (W / 2 - .1), -.20 + .12 * (1 if i % 2 else -1)) for i, x in enumerate(np.linspace(.3, ls - .1, 60))], .045, 'kraftp', 3, caps=False), k * .75), .8), lit(col(tube([(-4.0 + 8.4 * t, .06 + .11 * (i % 2) * 1, s * (W / 2 - .15)) for i, t in enumerate(np.linspace(0, 1, 60))], .045, 'kraftp', 3, caps=False), k * .75), .8)]
    out += [lit(col(tube([at(ls + .02, z, -.20 + .12 * (1 if i % 2 else -1)) for i, z in enumerate(np.linspace(-W / 2 + .1, W / 2 - .1, 100))], .045, 'kraftp', 3, caps=False), k * .75), .8)]
    out += [lit(extr([(-L / 2 + .6, .02), (L / 2 - .25, .02), (L / 2 - .25, h - .52)], -W / 2 + .25, W / 2 - .25, 'kraftp', k * .72), .5)]
    out += [lit(col(rbox((L / 2 + .12 + .10 * abs(s), 1.18, s * 4.15), (.12, 2.15, 8.05), .04, 'kraftp', M=rot('z', .10)), k * (.96 if s > 0 else .9)), .7) for s in (-1, 1)]      # end flaps
    out += [lit(rbox((0, 0, 0), (ls + .3, .05, 2.5), .02, 'tapeb'), .9).moved(M, at(ls / 2, 0, .03)), rbox((L / 2 + .24, 1.9, 0), (.06, 1.2, 2.5), .02, 'tapeb', M=rot('z', .10))]
    red, y = (.72, .07, .12), .06; D = lambda P: shape(P, red, 0, 'kraftp')      # drawn as seen from the south; T turns it round
    out += [T(flat('FRAGIL', 3.0, 'kraftp', red, 0, 0, 0, 8.2), ls / 2, 5.6, y)]
    for z in (3.1, -3.2): out += [T(D(P).moved(rot('y', PI)), ls / 2 + .4, z, y) for P in ([(-1.7, -.42), (.55, -.42), (.55, .42), (-1.7, .42)], [(.5, -1.15), (2.1, 0), (.5, 1.15)])]
    glass = [D([(-1.0, -1.5), (1.0, -1.5), (.85, -.3), (.3, .35), (-.3, .35), (-.85, -.3)]), D([(-.13, .3), (.13, .3), (.13, 1.2), (-.13, 1.2)]), D([(-.75, 1.15), (.75, 1.15), (.75, 1.45), (-.75, 1.45)])]; um = [D([(1.5 * cos(t), -.1 - 1.35 * sin(t)) for t in np.linspace(0, PI, 13)]), D([(-.10, -.1), (.10, -.1), (.10, 1.3), (-.10, 1.3)]), D([(.1, 1.1), (.75, 1.1), (.75, 1.32), (.1, 1.32)])]
    return out + [T(p, ls / 2 + dx, -6.2, y) for g, dx in ((glass, 2.2), (um, -2.0)) for p in g]


def mailsack():      # canvas mail sack lying along X, 17 long, 10 wide, 6.6 high; tied at +X, letters look out
    f = Field((-9.2, 9.6), (-.15, 7.4), (-5.8, 5.8), .17); x = f.X; R = np.interp(x, [-8.4, -7.6, -5, 0, 3.2, 5.2, 6.2, 7.0, 8.6], [.8, 3.0, 4.75, 5.0, 4.2, 2.3, 1.35, 1.9, 2.7]); yc = np.interp(x, [-8, 3, 6, 8.6], [2.9, 3.0, 3.1, 3.3]); an = np.arctan2(f.Y - yc, f.Z); r = np.hypot((f.Y - yc) / .72, f.Z); fold = .42 * np.exp(-((x - 5.2) / 2.2) ** 2) * np.sin(an * 9) + .25 * wob(x * .45, f.Y * .45, f.Z * .45, 1.) + .30 * np.exp(-((x + 7) / 1.5) ** 2) * np.sin(an * 7)
    d = (r - R - fold) * .72; d = smax(d, np.abs(x + .0) - 8.5, .5); d = smax(d, .03 - f.Y, 1.1); T_ = topfn(f, d); d = smax(d, -smax((r - R - fold + .55) * .72, 7.0 - x, .3), .25)
    k = np.array(MAT['sackg'][0]); p = solid(f, d, 'sackg', 1700, sym=False, longest=3, hard=65).tint(lambda x, y, z: k[None] * (.76 + .28 * step(0, 3.5, y) - .16 * np.exp(-((x - 6.1) / .9) ** 2))[:, None])
    for z0 in (-2.9, 2.9): p = area(p, [lambda x, y, z, z0=z0: z - z0 + .32, lambda x, y, z, z0=z0: z0 + .32 - z, lambda x, y, z: y - 3.0, lambda x, y, z: 4.4 - x, lambda x, y, z: x + 6.8], (.16, .28, .52))
    out = [p]; q = lambda t, s, c, x_, z_, w: drape(flat(t, s, 'sackg', c, x_, 0, z_, w), T_, .07, .9); out += [q('POST', 4.0, (.16, .28, .52), -1.6, -.45, 8.2)] + [drape(shape(starp(-1.6, 1.95, .75), (.74, .08, .13), 0, 'sackg'), T_, .07, .6)]
    out += [lit(tube([(6.15 + .12 * k_, 3.1 + 1.08 * sin(t), 1.55 * cos(t)) for t in np.linspace(0, TAU, 19)[:-1]], .26, 'cope', 7, True), .6) for k_ in (-1.4, 1.4)] + [lit(b.moved(rot('z', -.5), (6.1, 4.25, 0), mat='cope'), .6) for b in [col(b, (.76, .08, .14)) for b in bow(.8, .7, 2.0)]]
    out += [lit(col(rbox((8.4 + dx, 3.4 + dy, dz), (4.4, .22, 3.0), .06, 'paperx', M=rot('x', ax) @ rot('z', .12)), c), .6) for dx, dy, dz, ax, c in ((.6, -.4, -.7, .3, (.95, .92, .84)), (.1, .1, .8, -.35, (.94, .86, .86)), (.9, .6, .0, .05, (.86, .90, .95)))]; return out


# ------------------------------------------------------------------ pigeonholes, 212 x 39, a town on every pair of slots; front +Z at z = 4
TOWNS = ['Stad', 'Esch-Uelzecht', 'Diddeleng', 'D\u00e9ifferdeng', 'R\u00e9imech', 'Gr\u00e9iwemaacher', 'Iechternach', 'Diekrech', 'Ettelbr\u00e9ck', 'Wolz', 'Klierf', 'Veianen']
PAPER = [(.95, .92, .84), (.93, .85, .72), (.94, .86, .86), (.86, .90, .95), (.88, .93, .86), (.96, .94, .90)]
def cabinet():
    out = [lit(bx((0, 20, -9.7), (208, 33, .4), 'oakin', skip=('-z',)), .5), rbox((0, 1.85, -3.0), (213, 3.7, 14.4), .5, 'oakc', 2), rbox((0, .55, -2.6), (215, 1.1, 15.4), .35, 'oakc')]
    for y in (19.8, 36.6): out += [lit(rbox((0, y, -3), (208, .9, 13.2), .15, 'oakc'), .5), rbox((0, y - 1.7, 3.2), (208, 3.5, 1.3), .3, 'oakc')]
    out += [rbox((x, 20, -2.9), (1.9 if abs(x) < 100 else 3.2, 33.6, 14.0), .45, 'oaku', 1) for x in np.arange(7) * 34. - 102] + [rbox((x, y, -3.2), (.75, 13.0, 12.4), .2, 'oaku') for x in np.arange(6) * 34. - 85 for y in (10.2, 26.6)]
    for y, w, h, d in ((37.5, 213, .8, 14.6), (38.35, 215.4, 1.0, 16.2), (39.15, 217, .7, 17.2)): out.append(rbox((0, y, -3), (w, h, d), .28, 'oakc', 1))
    for i, t in enumerate(TOWNS):
        x, y = -85 + (i % 6) * 34, 34.9 - (i // 6) * 16.8; out += [rbox((x, y, 3.95), (26.4, 3.0, .35), .14, 'brassx'), lit(rbox((x, y, 4.12), (24.6, 2.3, .16), .05, 'paperx'), 1), lit(text(t, 2.75, 'paperx', (.30, .10, .07), 22.5).moved(t=(x, y - .02, 4.24)), 1)] + [ball((x + s * 12.75, y, 4.14), .24, 'brassx', 7, 4) for s in (-1, 1)]
    # letters in the slots: lying in piles or standing in a row
    env = lambda c, s, M=np.eye(3), t=(0, 0, 0): lit(col(bx((0, 0, 0), s, 'paperx'), c).moved(M, t), .5); q = np.random.default_rng(6)
    for i in range(24):
        x0, y0 = -93.6 + (i % 12) * 17 + (.2 if i % 2 else 0), 20.35 if i < 12 else 3.75; kind = i * 7 % 5
        if kind in (0, 2, 3):
            y = y0
            for k in range(int(q.integers(4, 11))): h = q.uniform(.30, .62); out.append(env(PAPER[q.integers(6)], (14 - q.uniform(0, 2.2), h * .86, 9.2), rot('y', q.uniform(-.06, .06)), (x0 + q.uniform(-.4, .4), y + h / 2, -1.2 + q.uniform(-1.2, 1.6)))); y += h
            if kind == 2: out += [lit(tube([(x0 - 7.4, y0 + .05, 1), (x0 - 7.4, y + .1, 1), (x0 + 7.4, y + .1, 1), (x0 + 7.4, y0 + .05, 1)], .13, 'cope', 5), .7), lit(tube([(x0, y0 + .05, 4.3), (x0, y + .1, 4.3), (x0, y + .1, -5)], .13, 'cope', 5), .7)]
        else:
            x = x0 - 7.2; lean = q.uniform(.05, .13) * (1 if kind == 1 else -1)
            while x < x0 + 6.4: w = q.uniform(.35, .75); h = q.uniform(7.6, 9.8); out.append(env(PAPER[q.integers(6)], (w * .85, h, 9.4), rot('z', -lean), (x + w / 2 + lean * h / 2, y0 + h / 2 + .05, -1.4 + q.uniform(-.8, 1.2)))); x += w * 1.12
    out += [rbox((0, 42.4, -1.2), (84, 6.0, 1.5), .5, 'oakc', 2), rbox((0, 42.4, -.42), (81, 4.9, .2), .08, 'leath'), lit(text('BR\u00c9IWER UN DE KLEESCHEN', 4.6, 'paperx', (.96, .76, .30), 72).moved(t=(0, 42.35, -.28)), 1)] + [ball((s * 42.5, 42.4, -1.2), 1.5, 'gilt', 14, 9) for s in (-1, 1)] + [lit(shape(starp(s * 38.6, 0, 1.6), (.96, .76, .30), 0, 'paperx').moved(rot('x', PI / 2), (0, 42.4, -.28)), 1) for s in (-1, 1)]
    return out
def garland():      # fir boughs hanging along the cornice, 204 long, bows at the uprights; middle of the cabinet
    x = RNG.uniform(-102, 102, 1500); sag = lambda x: 40.3 - 1.5 * np.abs(np.sin((x + 102) / 34 * PI)); a = RNG.uniform(0, TAU, 1500); P = np.stack([x, sag(x) + .45 * np.sin(a), 6.0 + .45 * np.cos(a)], 1); N = np.stack([RNG.uniform(-.9, .9, 1500), np.sin(a), np.cos(a) + .3], 1); X_ = np.linspace(-102, 102, 121)
    out = [col(tube([(q, float(sag(q)), 6.0) for q in X_], .42, 'firn', 5), (.07, .19, .09)), lit(needles(P, N, 1.9, gingerbread.FIR, 2, .14), .6)]
    for k in range(7): out += [lit(p.moved(rot('x', PI / 2), (-102 + 34 * k, 40.5, 6.9), mat='cope'), .6) for p in [col(p, (.76, .08, .14)) for p in bow(1.5, 1.1, 3.6)]]
    return out + [col(ball((x_, float(sag(x_)) - .5, 7.0), .85, 'foil', 12, 8), c) for x_, c in zip(np.arange(18) * 11.33 - 96.3, [(.92, .70, .28), (.80, .06, .10), (.86, .88, .92)] * 6)]


# ------------------------------------------------------------------ banker's lamp, foot on the origin, shade along Z over x = 7; light side down
def lamp():
    out = [lathe([(0, 7.4), (.3, 7.7), (.9, 7.7), (1.4, 7.2), (1.7, 6.2), (2.2, 4.4), (2.8, 3.2), (3.4, 1.9), (4.0, 1.5), (4.6, 1.9), (5.1, 1.9), (5.6, 1.05), (12, .92), (18.2, .92), (18.6, 1.4), (19.4, 1.5), (20.2, 1.1), (20.4, 0)], 'brassx', 40, 'y', angle=40)]
    x0, y0, R, S = 7., 20.6, 7., 26.; out += [tube([(0, 19.6, 0), (1.6, 23.4, 0), (4.4, 28.4, 0), (x0, 28.6, 0)], .62, 'brassx', 10, round_=2.0), lathe([(27.0, 1.5), (27.6, 1.7), (28.6, 1.5), (29.1, .9), (29.7, .7), (30.1, 0)], 'brassx', 20, 'y', (x0, 0, 0))]
    t = np.linspace(-1.42, 1.42, 25); zs = np.r_[-S / 2, -S / 2 + .5, np.linspace(-S / 2 + 2, S / 2 - 2, 7), S / 2 - .5, S / 2]; rr = lambda z, k: R * k * (1 - .10 * max(0, abs(z) - (S / 2 - 1.5)) / 1.5)
    sh = lambda k, dy=0.: [[(x0 + rr(z, k) * sin(a), y0 + rr(z, k) * cos(a) * 1.02 + dy, z) for a in t] for z in zs]
    glow = [[np.array((.05, .50, .25)) * (.55 + .75 * cos(a) ** 2 * (1 - .5 * (z / (S / 2)) ** 2)) for a in t] for z in zs]; g = sheet(sh(1.), 'greeng', glow); g.lit = .9; i = sheet(sh(.955), 'warml', [[np.array((1, .80, .50)) * (.55 + .45 * cos(a) ** 2) for a in t] for z in zs], up=(0, -1, 0)); i.lit = 1; out += [g, i]
    out += [tube([(x0 + rr(z, .98) * sin(a), y0 + rr(z, .98) * cos(a) * 1.02, z) for a in t], .26, 'brassx', 6) for z in (-S / 2, S / 2)] + [tube([(x0 + s * rr(z, .99) * sin(1.42), y0 + rr(z, .99) * cos(1.42), z) for z in zs], .22, 'brassx', 6) for s in (-1, 1)]
    out += [lit(sheet([[(x0 + R * .9 * sin(a) * k, y0 + 1.0 + (R * .9 * cos(a) * 1.02 - 1.0) * k, s * (S / 2 - .1)) for a in t] for k in (0, 1)], 'greeng', [[(.03, .34, .17)] * 25] * 2, up=(0, 0, s)), .9) for s in (-1, 1)]
    out += [lit(tube([(x0, y0 + 3.2, -S * .36), (x0, y0 + 3.2, S * .36)], 1.25, 'warml', 12), 1), tube([(x0 + 3.2, y0 + 5.4, 8), (x0 + 3.2, y0 - 4.0, 8)], .10, 'brassx', 5), lathe([(-.7, 0), (-.5, .42), (.1, .36), (.6, .12)], 'brassx', 10, 'y', (x0 + 3.2, y0 - 4.4, 8))]; return out


# ------------------------------------------------------------------ letters: the written side comes from the game (himmelsland.js uses the same height)
def lift(u, v): return .24 + .05 * np.cos(u * 2.4) + .9 * np.maximum(0, u * .8 + v - 1.35) ** 1.5 + .5 * np.maximum(0, -u - v * .7 - 1.30) ** 1.5
def letter():      # rim of an envelope 14 x 9, the top is left open; in the instance's colour
    n = 12; g = np.linspace(-1, 1, n); out = []
    for P, up in (([(u, -1) for u in g], (0, 0, -1)), ([(u, 1) for u in g], (0, 0, 1)), ([(-1, v) for v in g], (-1, 0, 0)), ([(1, v) for v in g], (1, 0, 0))): out.append(lit(col(sheet([[(7 * u, float(lift(u, v)) * k + .004, 4.5 * v) for u, v in P] for k in (0, 1)], 'anyx', up=up), (.86, .86, .86)), .8))
    return out
def envelope(): return [lit(col(rbox((0, .24, 0), (16, .46, 10), .12, 'anyx'), (.97, .97, .97)), .6)]      # one of a stack
def twine():      # string round a stack 16 x 10; 1 high, stretched in the game
    return [lit(tube([(8.35, 0, 0), (8.35, 1, 0), (-8.35, 1, 0), (-8.35, 0, 0)], .16, 'cope', 5), .8), lit(tube([(0, 0, 5.4), (0, 1, 5.4), (0, 1, -5.4), (0, 0, -5.4)], .16, 'cope', 5), .8)]
def knot(): return [lit(p.moved(mat='cope'), .8) for p in [col(p, (.76, .08, .14)) for p in bow(.55, .6, 2.0)]]
def pstamp(k):      # postage stamp 2.5 x 2.9, picture in the instance's colour, lies on y = 0
    w, h, n, m = 1.25, 1.45, 9, 11; side = lambda a, b, n: [(a[0] + (b[0] - a[0]) * (i + q) / n, a[1] + (b[1] - a[1]) * (i + q) / n, d) for i in range(n) for q, d in ((0, 0), (.27, 0), (.5, .11), (.73, 0))]; P = []
    for a, b, c, nn in (((-w, -h), (w, -h), (0, 1), n), ((w, -h), (w, h), (-1, 0), m), ((w, h), (-w, h), (0, -1), n), ((-w, h), (-w, -h), (1, 0), m)): P += [(x + c[0] * d, z + c[1] * d) for x, z, d in side(a, b, nn)]
    out = [shape(P, (.96, .94, .88), 0), shape([(-.95, -1.15), (.95, -1.15), (.95, 1.15), (-.95, 1.15)], (1, 1, 1), .012, 'anyx')]; c = (.98, .95, .84)
    out += [shape(starp(0, -.15, .72), c, .024)] if k == 0 else [shape([(0, -1.0), (.42, -.45), (.52, .35), (-.52, .35), (-.42, -.45)], c, .024), shape([(-.05, -.8), (.05, -.8), (.05, .25), (-.05, .25)], (.85, .62, .18), .03), shape([(-.3, -.35), (.3, -.35), (.3, -.25), (-.3, -.25)], (.85, .62, .18), .03)]
    out += [shape([(-.75, .82), (.75, .82), (.75, .98), (-.75, .98)], c, .024)]; res = []
    for p in out: q = grid(p, .7); V = q.V.copy(); V[:, 1] += .03 + .10 * V[:, 0] ** 2 * (1 if k else .5) + .06 * np.maximum(0, V[:, 2]) ** 2; r = Part(V, q.F, q.N, q.mat); r.C, r.lit = q.C, 1; res.append(r)
    return res


# ------------------------------------------------------------------ parcels in brown paper, on y = 0
def parcel(w, h, d, name, seed, knot_=True, tape=False, red=False):
    f = Field((-w / 2 - .5, w / 2 + .5), (-.1, h + .6), (-d / 2 - .5, d / 2 + .5), .22 if w > 13 else .18); b = f.box((0, h / 2, 0), (w / 2, h / 2, d / 2), .55) + .10 * wob(f.X * .35 + seed, f.Y * .4, f.Z * .35, 1.) - .16 * np.clip(1 - (2 * f.X / w) ** 2, 0, 1) * np.clip(1 - (2 * f.Z / d) ** 2, 0, 1); b = smax(b, .02 - f.Y, .1); T_ = topfn(f, b); k = np.array(MAT['kraftp'][0]) * (1.0 if seed % 2 else .92)
    out = [solid(f, b, 'kraftp', 700, sym=False, longest=4, hard=45).tint(lambda x, y, z: k[None] * (.93 + .09 * wob(x * .5 + seed, y * .5, z * .5, 1.) + .05 * wob(x * 1.6, y * 1.6, z * 1.6, 1.))[:, None])]
    for s in (-1, 1):      # paper folded over the ends
        e = s * (w / 2 + .10); out += [lit(col(sheet([[(e, .3, -d / 2 + .5), (e, .3, d / 2 - .5)], [(e + s * .06, h * .52, -.3), (e + s * .06, h * .52, .3)]], 'kraftp', up=(s, 0, 0)), k * .82), .8), lit(col(sheet([[(e, h - .4, -d / 2 + .5), (e, h - .4, d / 2 - .5)], [(e + s * .05, h * .50, -.3), (e + s * .05, h * .50, .3)]], 'kraftp', up=(s, 0, 0)), k * 1.06), .8)]
    zs, xs, st = -d * .10, w * .06, 'cope' if red else 'twine'; r = .17
    for o in ((-.22, .22) if not tape else ()):
        out += [lit(tube([(w / 2 + .22, .1, zs + o), (w / 2 + .24, h, zs + o)] + [(x, float(T_(x, zs + o)) + .14, zs + o) for x in np.linspace(w / 2 - .4, -w / 2 + .4, 9)] + [(-w / 2 - .24, h, zs + o), (-w / 2 - .22, .1, zs + o)], r, st, 5), .7), lit(tube([(xs + o, .1, d / 2 + .22), (xs + o, h, d / 2 + .24)] + [(xs + o, float(T_(xs + o, z)) + .14, z) for z in np.linspace(d / 2 - .4, -d / 2 + .4, 9)] + [(xs + o, h, -d / 2 - .24), (xs + o, .1, -d / 2 - .22)], r, st, 5), .7)]
    if tape:
        tc = [(.88, .14, .18), (.96, .95, .92), (.10, .55, .80), (.96, .95, .92)]; n = int(w - .8); s0 = -n / 2
        for i in range(n): x = s0 + i + .5; out.append(drape(shape([(x - .5, zs - .9), (x + .5, zs - .9), (x + .5, zs + .9), (x - .5, zs + .9)], tc[i % 4], 0), T_, .05, 1.5))
        for s in (-1, 1): out += [lit(col(rbox((s * (w / 2 + .17), h - 1.0 - i, zs), (.05, 1, 1.8), .01, 'paperx'), tc[(i + 1) % 4]), .8) for i in range(int(h - 1.5))]
    elif knot_: out += [lit(p.moved(np.diag([.55, .6, .55]), (xs, float(T_(xs, zs)) + .25, zs), mat=st), .7) for p in [col(p, MAT[st][0]) for p in bow(1.2, 1.5, 4.2)]]
    # label, stamps with a postmark
    P = lambda p, l=.05: drape(p, T_, l, 1.4); lx, lz, lw, lh = -w * .24, d * .22, min(8.2, w * .47), d * .36; out += [P(shape([(lx - lw / 2, lz - lh / 2), (lx + lw / 2, lz - lh / 2), (lx + lw / 2, lz + lh / 2), (lx - lw / 2, lz + lh / 2)], (.96, .94, .88)), .15), P(flat(name, lh * .50, 'paperx', (.13, .22, .50), lx, 0, lz - lh * .12, lw * .86), .18)] + [P(shape([(lx - lw * .38, lz + lh * a_), (lx + lw * q_, lz + lh * a_), (lx + lw * q_, lz + lh * (a_ + .05)), (lx - lw * .38, lz + lh * (a_ + .05))], (.35, .32, .30)), .18) for a_, q_ in ((.18, .36), (.30, .15))]
    for i, c in enumerate(((.80, .10, .16), (.12, .36, .66))[:2 if w > 13 else 1]):
        for j, p in enumerate(pstamp(i)): p.V = p.V * [1, 0, 1] + [w * .5 - 1.9 - i * 2.7, 0, -d * .5 + 2.2]; p.mat = 'paperx'; out.append(P(col(p, c) if j == 1 else p, .13 + .02 * j))
    out.append(P(ring(w * .5 - 3.3, -d * .5 + 3.4, 1.35, 0, .16, (.12, .12, .16), n=20), .23)); return out
def mitre():      # Kleeschen's own, 10 high, front +Z, on y = 0; the lappets hang to the back
    m = Field((-.95, .95), (4.32, 6.45), (-.85, .85), .035); x_ = m.X; fr = m.front(mf([(0, 6.34, .06), (.42, 5.72, .2), (.77, 5.05, .15), (.70, 4.40, .04), (0, 4.40)])); shell = smax(fr, np.hypot(x_, m.Z * .96) - np.interp(m.Y, [4.4, 5.05, 6.4], [.72, .76, .52]), .06); d = smax(shell, (np.clip(m.Y - 4.95, 0, 9) * .30 + .04 - np.abs(x_)) * .9, .06)
    M = solid(m, d, 'cope', 1500, hard=50, longest=.5); M.tint(lambda x, y, z: np.tile((.72, .06, .12), (len(x), 1))); M = area(M, [lambda x, y, z: 4.76 - y], GOLD); M = area(M, [lambda x, y, z: .085 - z, lambda x, y, z: z + .085, lambda x, y, z: y - 4.6], GOLD); M = area(M, [lambda x, y, z: 5.405 - y, lambda x, y, z: y - 5.235, lambda x, y, z: .36 - z, lambda x, y, z: z + .36], GOLD); out = [M]
    out += [lathe([(4.36, .73), (4.40, .775), (4.47, .745)], 'gilt', 30, 'y'), lathe([(4.70, .752), (4.75, .795), (4.81, .757)], 'gilt', 30, 'y')] + [ball((s * .32, 6.36, 0), .10, 'gilt', 10, 7) for s in (-1, 1)]
    out += [col(ball((.775 * cos(a), 4.58, .775 * sin(a)), .075, 'porcx', 9, 6, (1, 1, 1)), c) for a, c in zip(np.arange(12) * TAU / 12, [(.10, .30, .75), (.95, .93, .88), (.10, .50, .26), (.95, .93, .88)] * 3)] + [col(ball((s * .72, 5.32, 0), .11, 'porcx', 10, 7, (.7, 1, 1)), (.10, .30, .75)) for s in (-1, 1)]
    out += [lit(col(sheet([[(-.74 - .5 * t, 4.52 - .13 * min(1, t * 3), z + s * (.26 + .10 * t)) for z in (-.14, .14)] for t in np.linspace(0, 1, 7)], 'cope'), (.72, .06, .12)), .8) for s in (-1, 1)] + [lit(col(sheet([[(-1.24 - .13 * t, 4.392, z + s * .36) for z in (-.15, .15)] for t in (0, 1)], 'gilt'), GOLD), .8) for s in (-1, 1)]
    K_ = rot('y', -PI / 2) * 4.9; return [p.moved(rot('y', -PI / 2)).moved(np.diag([4.9] * 3), (0, -4.36 * 4.9, 0)) for p in out]


# ------------------------------------------------------------------ Kleeschen's golden book on its desk stand, 31 x 17, leaning towards the south
def page_(x, z=0): x = np.abs(x); return .55 + 1.15 * (1 - np.exp(-x / 1.1)) * (1 - .38 * (x / 15) ** 1.5)
def book():
    out = [rbox((s * 7.9, .16, 0), (15.6, .34, 17.2), .14, 'leath') for s in (-1, 1)] + [disc(.55, 17.0, 'leath', 12, 'z', (0, .22, 0))] + [lit(shape([(s * 15.6, e * 8.5), (s * 15.6, e * 5.9), (s * 13.0, e * 8.5)], GOLD, .345, 'gilt'), .9) for s in (-1, 1) for e in (-1, 1)]
    xs = np.r_[np.linspace(.02, 2.4, 8), np.linspace(3.5, 14.8, 8)]
    for s in (-1, 1):
        for e in (-1, 1): out.append(lit(sheet([[(s * x, .34 + (float(page_(x)) - .34) * k, e * 7.95) for x in xs] for k in (0, 1)], 'gilt', up=(0, 0, e)), .8))
        out += [lit(sheet([[(s * 14.8, .34 + (float(page_(14.8)) - .34) * k, z) for z in (-7.95, 7.95)] for k in (0, 1)], 'gilt', up=(s, 0, 0)), .8), lit(sheet([[(s * x, float(page_(x)), z) for z in np.linspace(-7.95, 7.95, 5)] for x in xs], 'page', [[np.array((.97, .93, .82)) * (.72 + .28 * step(0, 2.2, np.array(x))) for z in range(5)] for x in xs]), .9)]
    ink, red, gold_ = (.22, .14, .11), (.70, .06, .11), (.85, .60, .16)
    def P(p, l=.035): p.mat = 'page'; return drape(p, page_, l, 1.6)
    for s, N in ((-1, ('Lena', 'Noah', 'Mia', 'Ben', 'Emma', 'Luca')), (1, ('L\u00e9a', 'Tom', 'Zo\u00e9', 'Paul', 'Lisa', 'Finn'))):
        out += [P(flat('BRAV', 3.4, 'page', red, s * 7.8, 0, -5.4, 9)), P(shape([(s * 7.8 - 5.6, -3.45), (s * 7.8 + 5.6, -3.45), (s * 7.8 + 5.6, -3.27), (s * 7.8 - 5.6, -3.27)], gold_))]
        for i, n in enumerate(N): cx, cz = s * 7.8 + (-3.0 if i < 3 else 3.1), -1.1 + (i % 3) * 3.2; t = text(n, 2.3, 'page', ink, 4.4); t = lit(t.moved(DOWN, (cx - 1.4 + np.ptp(t.V[:, 0]) / 2, 0, cz)), 1); out += [P(t), P(shape(starp(cx - 2.35, cz, .85), gold_))]
        for a in (14.0, 1.6): out.append(P(shape([(s * a - .1, -7.4), (s * a + .1, -7.4), (s * a + .1, 7.4), (s * a - .1, 7.4)], gold_)))
    out.append(lit(col(sheet([[(x + .25 * sin(z * .5), 1.25 - (z - 7) * .28, z) for x in (.5, 1.4)] for z in np.linspace(7.9, 11.6, 6)], 'cope'), (.74, .06, .12)), .9))
    M = rot('x', .35); out = [p.moved(M, (0, 3.5, 0)) for p in out]; S = lambda z: 3.5 - z * math.tan(.35) - .1
    out += [rbox((0, .45, 0), (27, .9, 14.6), .3, 'oakc', 2), rbox((0, .3, 0), (28, .6, 15.6), .25, 'oakc')] + [lit(extr([(-6.6, .5), (6.6, .5), (6.6, S(6.6)), (-6.6, S(-6.6))], -.6, .6, 'oaku'), .5).moved(rot('y', -PI / 2), (x, 0, 0)) for x in (-11.5, 0, 11.5)] + [rbox((0, .95, 8.75), (25, 1.5, .9), .3, 'oakc', M=M)] + [ball((s * 12.2, 1.1, 9.0), .55, 'brassx', 10, 7) for s in (-1, 1)]
    return out


def tooling():      # gilt border pressed into the leather: 312 x 222 between the lines' middles, flat at y = 0
    b, d = 156., 111.; g = lambda x, z, w, h: lit(bx((x, .02, z), (w, .04, h), 'gilt', skip=('-y',)), 1); out = []
    for o, w in ((0, .62), (1.5, .20)): out += [q for s in (-1, 1) for q in (g(0, s * (d - o), 2 * (b - o) - 13, w), g(s * (b - o), 0, w, 2 * (d - o) - 13))]
    for sx in (-1, 1):
        for sz in (-1, 1):
            c = lambda u, v: (sx * (b - u), .03, sz * (d - v)); cur = lambda P, r: lit(tube([c(*p) for p in P], [r * (.55 + .45 * sin(PI * t)) for t in np.linspace(.12, .88, len(P))], 'gilt', 5), 1)
            for m in (lambda u, v: (u, v), lambda u, v: (v, u)): out += [cur([m(7.6, 0)] + [m(7.0 - 4.2 * t + 2.1 * sin(t * 5.6) * t, 1.0 + 3.0 * t + 1.7 * (1 - cos(t * 5.6)) * t) for t in np.linspace(0, 1, 13)], .26), cur([m(6.4 + 3.4 * sin(t), 3.0 + 2.2 * (1 - cos(t)) * .8) for t in np.linspace(0, 3.8, 11)], .20)]
    return out


PROPS = dict(belt1=lambda: belt(88, 18), belt2=lambda: belt(92, 8.5), stamppost=stamppost, stamparm=stamparm, inkpad=inkpad, inkwell=inkwell, gluepot=gluepot, chute=chute, mailsack=mailsack, cabinet=cabinet, garland=garland, lamp=lamp, letter=letter, envelope=envelope, twine=twine, knot=knot, pstamp1=lambda: pstamp(0), pstamp2=lambda: pstamp(1),
             parcel1=lambda: parcel(18, 10, 14, 'Kleeschen', 1, False), parcel2=lambda: parcel(12, 8, 10, 'Zo\u00e9', 2, red=True), parcel3=lambda: parcel(14, 9, 12, 'Lena', 3, tape=True), parcel4=lambda: parcel(16, 8, 12, 'Noah', 4), parcel5=lambda: parcel(12, 10, 12, 'Mia', 5, red=True), mitre=mitre, book=book, tooling=tooling)
