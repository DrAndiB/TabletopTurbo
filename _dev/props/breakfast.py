"""Breakfast table: food, the clockwork chick, cutlery, napkin, jam, shakers and the open cereal box, in table units."""
from vh_lib import *
RNG = np.random.default_rng(5)
# colour, roughness, metal, lacquer, surface detail (js/props.js: 10 crumb, 11 peel, 12 pastry, 13 banana, 14 apple)
MAT.update(crumb=((.86, .62, .34), .92, 0, 0, 10), crust=((.50, .27, .11), .80, 0, .05, 12), butter=((.98, .87, .52), .34, 0, .45, 0), pastry=((.80, .48, .16), .42, 0, .45, 12),
           berry=((.80, .04, .06), .30, 0, 1, 0), seed=((.93, .74, .30), .5, 0, .4, 0), leaf=((.27, .50, .16), .62, 0, .1, 0), banana=((.96, .78, .16), .48, 0, .25, 13), tip=((.23, .15, .08), .85, 0, 0, 0),
           peel=((.97, .52, .05), .42, 0, .45, 11), apple=((.72, .07, .09), .30, 0, .85, 14), stem=((.33, .21, .10), .8, 0, 0, 0), white=((.985, .975, .95), .28, 0, .8, 0), yolk=((1, .62, .04), .14, 0, 1, 0))
mix = lambda a, b, t: np.array(a, float)[None] * (1 - np.clip(t, 0, 1))[:, None] + np.array(b, float)[None] * np.clip(t, 0, 1)[:, None]
lay = lambda c, b, t: c * (1 - np.clip(t, 0, 1))[:, None] + np.array(b, float)[None] * np.clip(t, 0, 1)[:, None]
step = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
_W = [(RNG.normal(size=3) * f, RNG.uniform(0, TAU)) for f in (.5, .5, .8, .8, 1.3, 1.3, 2, 2)]
def wob(x, y, z, f=1.): return sum(np.sin((k[0] * x + k[1] * y + k[2] * z) * f + p) for k, p in _W) / 4      # smooth irregularity, about -1 to 1


def loaf(grow=0.):      # slice from above: X towards the domed top of the loaf
    P = [(-5.9, 0), (-5.95, 5.05, 1.0), (-1.2, 5.0, 3), (2.3, 4.85, .9), (3.3, 5.75, 1.3), (5.3, 5.35, 1.6), (6.35, 3.2, 2.5), (6.6, 0)]
    return mirrored(P)


def toast():
    f = Field((-6.3, 6.9), (-.9, .9), (-6.2, 6.2), .05); e = f.plan(loaf(), .8) + .07 * wob(f.X, 0, np.abs(f.Z), 1.3); top = .69 + .02 * wob(f.X, 0, np.abs(f.Z), .8)
    body = smax(e, np.abs(f.Y) - top, .42); inner = e + .40 + .05 * wob(f.X, 3, np.abs(f.Z), 2.2)
    crumb = solid(f, np.maximum(inner, np.abs(f.Y) - top + .035), 'crumb', 1500, longest=.8); crust = solid(f, smax(body, -(inner - .02), .10), 'crust', 1500, longest=1.6)
    def tc(x, y, z): r = np.hypot(x / 5.6, z / 4.9); c = mix((.93, .72, .42), (.70, .40, .16), .45 * step(.2, 1.05, r) + .30 * (wob(x, 0, z, .9) * .5 + .5)); return lay(c, (.93, .80, .56), .8 * step(.8, 1.0, r) * (wob(x, 5, z, 1.2) > .1))
    return [crumb.tint(tc), crust.tint(lambda x, y, z: mix((.58, .32, .13), (.36, .17, .06), .5 + .5 * wob(x, y, z, .7)))]


def butter():      # block under the raised end of the toast; its top follows the slope
    f = Field((-1.9, 1.9), (0, 3), (-3.4, 3.4), .04); d = f.box((0, 1.4, 0), (1.6, 1.4, 3.2), .22); d = smax(d, f.Y * .958 - (1.98 + f.X * .3) * .958, .2)
    d = d + .03 * wob(f.X, f.Y, f.Z, .9); d = smax(d, -(f.cyl_z(-1.75, 1.0, .35)), .1); return [solid(f, d, 'butter', 700, sym=False, longest=1.6)]


def pat():      # melting piece of butter for the toast on the plate
    f = Field((-2.6, 2.6), (-.1, 1.1), (-2.6, 2.6), .035); a = .35; x, z = f.X * math.cos(a) + f.Z * math.sin(a), f.Z * math.cos(a) - f.X * math.sin(a)
    q = [np.abs(x) - 1.2, np.abs(f.Y - .32) - .3, np.abs(z) - 1.1]; box = np.sqrt(sum(np.maximum(k + .2, 0) ** 2 for k in q)) + np.minimum(np.maximum(np.maximum(q[0], q[1]), q[2]) + .2, 0) - .2
    t = np.arctan2(f.Z, f.X); pool = np.sqrt((np.maximum(np.hypot(f.X, f.Z) - 1.75 - .28 * np.sin(3 * t + 1) - .16 * np.sin(5 * t), 0)) ** 2 + (f.Y / .8) ** 2) - .10
    return [solid(f, smax(smin(box, pool, .35), -f.Y, .02), 'butter', 900, sym=False, longest=1.)]


def croissant():
    f = Field((-9.2, 9.2), (0, 5.4), (-6.8, 5.2), .06); cx, cz, R0 = 0, 4.2, 7.
    dx, dz = f.X - cx, f.Z - cz; a = np.arctan2(dx, -dz); rho = np.hypot(dx, dz) + .35 * (a / 1.3) ** 2      # angle along the crescent, 0 in the middle
    u = np.clip(np.abs(a) / 1.33, 0, 1.2); r = 2.75 * np.clip(1 - u ** 1.9, 0, 1) ** .72 + .30; yc = r * .80; v, w = f.Y - yc, rho - R0; phi = np.arctan2(v, w)
    s = u * 4.3 + .16 * np.sin(phi + .6) * np.sign(a) + .05 * np.sin(3 * phi); n, fr = np.floor(s + .5), (s + .5) % 1      # rolled layers: each starts thick and tapers off towards the tip
    ridge = (1 - fr) ** 1.0 * step(0, .10, fr) * .34 + .05 * np.sin(fr * 9) * (1 - fr); q = r * (1 + ridge * np.clip(r / 2, .3, 1) * .62) + .05 * wob(f.X, f.Y, f.Z, 1.1)
    d = (np.hypot(w, v / .92) - q) * .75; d = np.where(np.abs(a) > 1.33, np.maximum(d, (np.abs(a) - 1.33) * 6), d); d = smax(d, .02 - f.Y, .35)
    def tc(x, y, z):
        a = np.arctan2(x, 4.2 - z); u = np.abs(a) / 1.33; r = 2.75 * np.clip(1 - np.clip(u, 0, 1) ** 1.9, 0, 1) ** .72 + .3; w, v = np.hypot(x, z - 4.2) + .35 * (a / 1.3) ** 2 - 7, y - r * .8; phi = np.arctan2(v, w)
        fr = (u * 4.3 + .16 * np.sin(phi + .6) * np.sign(a) + .05 * np.sin(3 * phi) + .5) % 1; c = mix((.90, .62, .27), (.66, .33, .09), .75 * step(.75, .1, fr) + .35 * wob(x, y, z, .8)); c = lay(c, (.97, .82, .52), .8 * step(.72, .97, fr)); c = lay(c, (.50, .23, .06), .6 * step(.8, 1.05, u)); return lay(c, (.80, .52, .22), step(1.0, .1, y))
    return [solid(f, d, 'pastry', 5200, sym=False, longest=1.4, hard=60).tint(tc)]


def strawberry():
    out = fillet(mf([(0, 0), (.62, .12, .4), (1.55, 1.75, 1.5), (2.12, 3.25, 1.1), (1.55, 4.25, .7), (.5, 4.05, .4), (0, 3.95)]), .3)      # (radius, along the axis from the tip)
    f = Field((-2.3, 2.3), (-.1, 4.5), (-2.3, 2.3), .04); t = np.arctan2(f.Z, f.X); rr = np.hypot(f.X, f.Z) * (1 - .035 * np.sin(2 * t + .5) - .02 * np.sin(5 * t)); d = f.look(out, rr, f.Y)
    seeds = []; ys = np.linspace(.35, 3.95, 62)
    for i, y in enumerate(ys):
        a = i * 2.39996; r = np.interp(y, [0, .12, .8, 1.75, 2.6, 3.25, 3.9, 4.2], [.2, .62, 1.05, 1.56, 1.94, 2.06, 1.78, 1.45]); r /= (1 - .035 * math.sin(2 * a + .5) - .02 * math.sin(5 * a)); g = .45 if y < 3.2 else -.5
        p = np.array([r * math.cos(a), y, r * math.sin(a)]); q = sample(np.broadcast_to(d, f.shape), f, p[None])[0]; nr = np.array([math.cos(a), -g, math.sin(a)]); nr /= np.linalg.norm(nr); p = p - nr * q; seeds.append((p, nr))
    for p, nr in seeds: d = smax(d, -f.ball(p + nr * .10, .19), .12)
    parts = [solid(f, d, 'berry', 2600, sym=False, longest=1.).tint(lambda x, y, z: lay(mix((.86, .05, .07), (.62, .01, .04), .5 + .5 * wob(x, y, z, .8)), (.95, .55, .38), .75 * step(3.75, 4.3, y)))]
    for p, nr in seeds:
        ax = np.array([0, 1., 0]) - nr * nr[1]; ax /= np.linalg.norm(ax); parts.append(ball((0, 0, 0), .10, 'seed', 5, 3, (.75, 1.35, .6)).moved(np.stack([np.cross(ax, nr), ax, nr], 1), p - nr * .03))
    for k in range(9):      # calyx
        a = k / 9 * TAU + RNG.uniform(-.15, .15); L = RNG.uniform(1.7, 2.3); s = np.linspace(0, 1, 6); lift = RNG.uniform(.1, .7); top = []
        for t_ in s: w = .42 * math.sin(PI * min(1, .18 + t_ * .82)) ** .8 * (1 - t_ ** 4); h = 4.22 + .28 * math.sin(t_ * 2.4) + lift * t_ ** 2 - .35 * t_; top.append([[t_ * L, h - .10 * (j != 1), w * (j - 1)] for j in range(3)])
        up = grid_part(top, 'leaf', 60); up = up if (np.cross(up.V[up.F[:, 1]] - up.V[up.F[:, 0]], up.V[up.F[:, 2]] - up.V[up.F[:, 0]])[:, 1].sum() > 0) else grid_part(top, 'leaf', 60, True)
        dn = Part(up.V - [0, .05, 0], up.F[:, ::-1], -up.N[:, ::-1], 'leaf'); parts += [q.moved(rot('y', a)) for q in (up, dn)]
    parts.append(tube([(0, 4.1, 0), (.05, 4.9, .05), (.35, 5.6, .1)], [.20, .15, .17], 'leaf', 7))
    M = rot('z', PI / 2 + .20); parts = [p.moved(M) for p in parts]; lo = min(p.V[:, 1].min() for p in parts if p.mat == 'berry'); return [p.moved(t=(2.1, -lo - .03, 0)) for p in parts]      # lying, tip pointing to +X


def banana():
    f = Field((-12.6, 11.6), (-.1, 4.9), (-2.8, 7.2), .06); dx, dz = f.X, f.Z - 14; a = np.arctan2(dx, -dz); w = np.hypot(dx, dz) - 14; T = a / .75      # -1 to 1 along the fruit; stalk at -1
    r = 2.15 * np.clip(1 - np.abs(np.clip(T * .93, -1, 1)) ** 3.2, 0, 1) ** .55; r = np.maximum(r, np.where(T < 0, .50 + .1 * np.clip(-T - 1.02, 0, 1), .32)); v = f.Y - 2.12; ang = [PI / 2 + k * TAU / 5 + .2 for k in range(5)]
    d = None
    for k in ang: e = math.cos(k) * w + math.sin(k) * v; d = e if d is None else smax(d, e, .9)
    d = (d * .55 + np.hypot(w, v) * .45 - r * .97) * .9; d = smax(d, (T - 1.03) * 10, .15); d = smax(d, (-T - 1.15) * 10, .1); d = d + .025 * wob(f.X, f.Y, f.Z, .8)
    def tc(x, y, z):
        a = np.arctan2(x, 14 - z); T = a / .75; w = np.hypot(x, z - 14) - 14; v = y - 2.12; ph = np.arctan2(v, w); ed = np.abs(((ph - .2 - PI / 2) / (TAU / 5) + .5) % 1 - .5)
        c = mix((.985, .82, .20), (.95, .70, .12), .5 + .5 * wob(x, y, z, .5)); c = lay(c, (.72, .52, .14), .55 * step(.10, .0, ed)); c = lay(c, (.66, .72, .20), .85 * step(-.62, -.98, T)); c = lay(c, (.30, .20, .09), step(-1.08, -1.13, T)); return lay(c, (.20, .13, .07), step(.94, 1.0, T))
    return [solid(f, d, 'banana', 3400, sym=False, longest=1.3).tint(tc)]


def orange():
    f = Field((-3.9, 3.9), (-3.8, 3.8), (-3.9, 3.9), .06); t = np.arctan2(f.Z, f.X); rh = np.hypot(f.X, f.Z); d = np.sqrt(rh ** 2 + (f.Y / .965) ** 2) - 3.68; d = d + .07 * np.exp(-(rh / 1.1) ** 2) * (3 + np.cos(5 * t)) * (np.abs(f.Y) > 1) + .03 * wob(f.X, f.Y, f.Z, .4)
    skin = solid(f, d, 'peel', 2600, sym=False, longest=1.2).tint(lambda x, y, z: lay(mix((.98, .56, .06), (.93, .44, .03), .5 + .5 * wob(x, y, z, .35)), (.80, .62, .15), .5 * step(1.0, .2, np.hypot(x, z)) * (y > 0)))
    star = [(r * math.cos(k * PI / 5), r * math.sin(k * PI / 5), .04) for k in range(10) for r in [(.52, .24)[k % 2]]]; g = Field((-.7, .7), (3.1, 3.6), (-.7, .7), .02); cal = solid(g, smax(g.plan(star, .04), np.abs(g.Y - 3.32) - .09, .05), 'leaf', 160, sym=False, longest=0); return [skin, cal, disc(.17, .16, 'stem', 8, 'y', (0, 3.43, 0))]


def apple():
    f = Field((-4.4, 4.4), (-.1, 7.9), (-4.4, 4.4), .06); t = np.arctan2(f.Z, f.X); lob = 1 + .022 * np.cos(5 * t + .4) * np.clip((3.6 - f.Y) / 3.6, 0, 1) + .02 * np.cos(2 * t); rr = np.hypot(f.X, f.Z) / lob
    P = mf([(0, 1.0), (.75, .55, .5), (1.6, .05, .7), (2.9, .75, 2), (4.0, 3.7, 2.6), (3.75, 6.3, 1.7), (2.2, 7.35, 1.1), (.9, 6.75, .9), (0, 5.95)]); d = f.look(fillet(P, .4), rr, f.Y)
    def tc(x, y, z): t = np.arctan2(z, x); k = .5 + .5 * np.sin(t + .6) + .16 * wob(x * 2, y * .25, z * 2, 1.2); c = mix((.70, .06, .08), (.85, .16, .09), .5 + .5 * wob(x * 2.5, y * .2, z * 2.5, 1.5)); c = lay(c, (.90, .74, .26), .95 * step(.62, 1.05, k)); c = lay(c, (.76, .72, .28), .9 * step(1.5, .4, np.hypot(x, z))); return c
    st = tube([(0, 5.7, 0), (.1, 6.8, .05), (.55, 8.3, .2)], [.14, .11, .19], 'stem', 7); s = np.linspace(0, 1, 9); top = [[[.35 + q * 2.6, 7.75 + 1.0 * math.sin(q * 2.2) - .7 * q * q + (.16 if j != 1 else 0), .72 * math.sin(PI * min(1, .06 + .94 * q)) ** .8 * (j - 1) + .15] for j in range(3)] for q in s]
    up = grid_part(top, 'leaf', 60); up = up if np.cross(up.V[up.F[:, 1]] - up.V[up.F[:, 0]], up.V[up.F[:, 2]] - up.V[up.F[:, 0]])[:, 1].sum() > 0 else grid_part(top, 'leaf', 60, True); return [solid(f, d, 'apple', 2600, sym=False, longest=1.1).tint(tc), st, up, Part(up.V - [0, .06, 0], up.F[:, ::-1], -up.N[:, ::-1], 'leaf')]


def egg():
    f = Field((-7, 7), (-.1, 2.2), (-6.4, 6.4), .055); t = np.arctan2(f.Z, f.X); R = 5.0 + .55 * np.sin(2 * t + .7) + .5 * np.sin(3 * t + 2) + .28 * np.sin(5 * t) + .14 * np.sin(9 * t + 1) + .07 * np.sin(17 * t); e = np.hypot(f.X, f.Z) - R; in_ = np.clip(-e, 0, 9)
    top = .16 + .34 * step(0, .8, in_) - .16 * step(.8, 2.0, in_) + .22 * step(1.8, 3.4, in_) + .05 * wob(f.X, 0, f.Z, 1.4); d = smax(e * .8, (f.Y - top) * .85, .18); d = smax(d, -f.Y, .04)
    def tc(x, y, z): t = np.arctan2(z, x); R = 5.0 + .55 * np.sin(2 * t + .7) + .5 * np.sin(3 * t + 2) + .28 * np.sin(5 * t) + .14 * np.sin(9 * t + 1) + .07 * np.sin(17 * t); e = R - np.hypot(x, z); c = mix((.99, .98, .955), (.96, .94, .89), .5 + .5 * wob(x, 0, z, 1)); return lay(c, (.74, .45, .16), .85 * step(.75, .02, e + .25 * wob(x, 1, z, 1.6)))
    g = Field((-2.5, 1.7), (0, 2.2), (-2.6, 1.6), .045); y = g.ball((-.4, .55, -.5), 1.95, (1, .60, 1)); return [solid(f, d, 'white', 2600, sym=False, longest=1.).tint(tc), solid(g, smax(y, .3 - g.Y, .05), 'yolk', 700, sym=False, longest=.9)]


# ------------------------------------------------------------------ clockwork chick, cutlery, napkin, jar, shakers, box
# 15 printed tin (body), 16 the same around the head, 17 linen with a woven border, 18 gingham cloth
MAT.update(tin=((.97, .77, .16), .26, .30, .9, 15), tinhead=((.97, .77, .16), .26, .30, .9, 16), tinorange=((.94, .42, .08), .28, .35, .9, 0), tinred=((.80, .13, .09), .28, .35, .9, 0), brass=((.80, .62, .26), .26, 1, 0, 0),
           eyew=((.97, .97, .95), .2, 0, 1, 0), eyeb=((.03, .03, .035), .08, 0, 1, 0), silver=((.90, .91, .93), .15, 1, 0, 0), handle=((.20, .13, .09), .42, 0, .4, 0), jam=((.50, .02, .05), .10, 0, 1, 0), linen=((.95, .94, .90), .95, 0, 0, 17),
           gingham=((1, 1, 1), .92, 0, 0, 18), string=((.80, .68, .46), .9, 0, 0, 0), saltbody=((.97, .97, .955), .22, 0, .9, 0), pepperbody=((.12, .115, .115), .24, 0, .9, 0), card=((1, .74, .20), .62, 0, .1, 0), cardin=((.72, .60, .44), .9, 0, 0, 0))


def chick():      # forward is +X; stands on y = 0, wing and tail feathers pressed out of the tin
    f = Field((-3.7, 3.3), (.7, 7.0), (-2.8, 2.8), .05); body = f.ball((0, 3.02, 0), 2.42, (1.14, .86, 1)); body = smin(body, f.ball((-1.5, 3.35, 0), 1.45, (1.15, .8, .9)), 1.1); head = f.ball((1.15, 5.15, 0), 1.74, (1, .97, .98)); neck = f.Y - (4.15 - .42 * (f.X - 1.1))
    az = np.abs(f.Z); wing = None
    for k, (x0, y0, L, a) in enumerate([(-.15, 3.35, 1.55, .20), (-.35, 2.85, 1.65, .32), (-.40, 2.38, 1.40, .46)]):
        x, y = f.X - x0, f.Y - y0; u, v = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a); e = np.sqrt(((u + .25) / L) ** 2 + (v / .50) ** 2) - 1; w = np.maximum(e * .5, az - 2.62 + .05 * k + .10 * (f.X + .3) ** 2 * .5); wing = w if wing is None else smin(wing, w, .06)
    shell = smin(body, head, .16); b = solid(f, smax(np.maximum(shell, neck - .02), -f.Y + 1.05, .2), 'tin', 2400, longest=.9); h = solid(f, np.maximum(head, -(neck - .02)), 'tinhead', 1500, longest=.8)
    wd = smax(wing, np.abs(body + .02) - .24, .12); wd = np.maximum(wd, 1.2 - az); parts = [b, h, solid(f, wd, 'tinorange', 1500, longest=.8)]
    tail = [Field((-4.6, -1.6), (2.8, 5.6), (-1.6, 1.6), .045)]; g = tail[0]; t = None
    for zc, a, L in ((0, .95, 1.45), (.55, .75, 1.2), (-.55, .75, 1.2)):
        x, y, z = g.X + 2.2, g.Y - 3.55, g.Z - zc * (1 + .35 * (-(g.X + 2.2)).clip(0)); u, v = -x * math.cos(a) + y * math.sin(a), x * math.sin(a) + y * math.cos(a); q = np.sqrt(((u - .75) / L) ** 2 + (z / .52) ** 2 + ((v - .12 * u * u) / .17) ** 2) - 1; t = q * .16 if t is None else smin(t, q * .16, .05)
    parts.append(solid(g, t, 'tinorange', 900, sym=False, longest=.8))
    g = Field((2.3, 4.2), (4.2, 5.7), (-1, 1), .035); x = (g.X - 2.55) / 1.35; w = np.clip(1 - x, .02, 1.3); up = np.sqrt((g.Z / (.66 * w ** .8)) ** 2 + ((g.Y - 5.03 + .22 * x * x) / (.42 * w ** .8)) ** 2) - 1; lo = np.sqrt((g.Z / (.54 * w ** .8)) ** 2 + ((g.Y - 4.80 + .05 * x) / (.30 * w ** .8)) ** 2) - 1
    beak = smax(np.minimum(np.maximum(up, (4.90 - .12 * x - g.Y) * 2), np.maximum(lo, (g.Y - 4.86 + .12 * x + .07 * x) * 2)) * .3, (g.X - 3.75) * .8, .1); parts.append(solid(g, beak, 'tinorange', 800, longest=.6))
    g = Field((-.2, 1.9), (6.3, 7.7), (-.4, .4), .035); c = None
    for x0, y0, r in ((.35, 6.72, .34), (.85, 6.98, .40), (1.35, 6.86, .32)): q = np.sqrt((g.X - x0) ** 2 + ((g.Y - y0) / 1.25) ** 2 + (g.Z / .5) ** 2) - r; c = q if c is None else smin(c, q, .10)
    parts.append(solid(g, c * .6, 'tinred', 500, longest=.6)); ring = lathe([(-.10, 2.26), (-.06, 2.44), (.06, 2.44), (.10, 2.26)], 'tinred', 44, 'y').moved(np.diag([1.13, 1, 1]), (0, 2.45, 0)); parts.append(ring)
    for sd in (1, -1):
        n = np.array([.80, .28, sd * .60]); n /= np.linalg.norm(n); p = np.array([1.15, 5.15, 0]) + n * 1.70; X = np.cross([0, 1, 0], n); X /= np.linalg.norm(X); M = np.stack([X, np.cross(n, X), n], 1); parts += [disc(.46, .14, 'eyew', 18, 'z', bev=.05).moved(M, p), ball((0, 0, 0), .31, 'eyeb', 14, 8, (1, 1, .5)).moved(M, p + n * .06), ball((0, 0, 0), .08, 'eyew', 8, 5).moved(M, p + n * .20 + M @ [-.10 * sd, .12, 0])]
    parts += [disc(.36, .16, 'brass', 16, 'x', (-2.95, 2.6, 0)), tube([(-2.8, 2.6, 0), (-3.35, 2.6, 0)], .15, 'brass', 8)]; return parts


def chickleg():      # hangs from the hip at the origin, foot 1.25 below
    f = Field((-.8, 1.5), (-1.3, -.85), (-.95, .95), .03); a = np.arctan2(f.Z, f.X + .35); r = np.hypot(f.X + .35, f.Z); R = 1.12 + .42 * np.cos(np.clip(a, -.75, .75) * 8.4); d = smax((r - R) * .6, np.abs(a) * r - .80 * r, .15); d = smin(d, np.hypot(f.X + .3, f.Z) - .32, .15); d = smax(d, np.abs(f.Y + 1.15) - (.09 + .05 * np.clip(1 - r, 0, 1)), .06)
    return [solid(f, d, 'tinorange', 600, longest=.6), tube([(0, .1, 0), (.06, -.6, 0), (-.08, -1.1, 0)], .16, 'tinorange', 8)]


def chickkey():      # turns about X; its wings are two rings in one flat piece
    g = Field((-1.0, .5), (-.25, .25), (-1.6, 1.6), .03); az = np.abs(g.Z); q = np.hypot((g.X + .38) / .82, az - .76); d = np.abs(q - .50) - .17; d = smin(d, np.maximum(np.abs(g.X + .35) - .26, az - .3), .12); d = smax(d, np.abs(g.Y) - .10, .08); return [solid(g, d, 'brass', 900, longest=.6), tube([(1.15, 0, 0), (-.2, 0, 0)], .15, 'brass', 8)]


def blade(f, L, w):      # knife blade along +X with a rounded tip and a thin lower edge at -Z
    P = [(-.3, -.42), (1.0, -w * .62, .8), (L - 1.6, -w * .72, 1.5), (L, w * .05, .7), (L - 1.3, w * .52, 1.4), (1.0, w * .48, 1), (-.3, .42)]; e = f.plan(P, .2); return smax(e, np.abs(f.Y) - (.045 + .075 * np.clip((f.Z + w * .7) / w, 0, 1)), .05)


def knife():      # silver table knife on the napkin
    f = Field((-9.4, 10.4), (-.55, .55), (-1.2, 1.2), .045); b = blade(f, 10.2, 1.55); u = np.clip((-f.X) / 9.1, 0, 1); w = .30 + .42 * u ** 1.3; h = .22 + .20 * u; hd = (np.sqrt((f.Z / w) ** 2 + (f.Y / h) ** 2) - 1) * .22; hd = smax(hd, np.maximum(-9.1 - f.X, f.X - .1), .3); hd = smax(hd, -(np.abs(np.sqrt((f.Z / w) ** 2 + ((f.X + 7.6) / 1.1) ** 2) - .62) - .07) * .4 - np.maximum(0, .30 - np.abs(f.Y)) * 5, .04); col = np.sqrt(((f.X + .05) / .30) ** 2 + (f.Z / .52) ** 2 + (f.Y / .36) ** 2) - 1
    return [solid(f, smin(smin(b, hd, .15), col * .3, .1), 'silver', 2200, sym=False, longest=1.4)]


def spreader():      # knife by the jam jar: dark handle with rivets, jam on the blade
    f = Field((-.6, 9.4), (-.4, .8), (-1.3, 1.3), .045); e = blade(f, 9.1, 1.75); j = np.sqrt(((f.X - 6.4) / 2.2) ** 2 + ((f.Z + .05) / .72) ** 2 + ((f.Y - .06) / .42) ** 2) - 1 + .16 * wob(f.X, f.Y, f.Z, 2.2); g = Field((-8.9, .3), (-.7, .7), (-.9, .9), .05); u = np.clip(-g.X / 8.5, 0, 1); w = .52 + .20 * np.sin(u * 2.6 + .3) + .08 * u; h = smax(np.sqrt((g.Z / w) ** 4 + (g.Y / .42) ** 4) ** .5 * .5 - .5, np.maximum(-8.5 - g.X, g.X - .05), .35)
    return [solid(f, e, 'silver', 700, sym=False, longest=1.4), solid(f, smax(j * .4, -.02 - f.Y, .05), 'jam', 800, sym=False, longest=.8), solid(g, h, 'handle', 900, longest=1.4), disc(.60, .28, 'silver', 16, 'x', (-.02, 0, 0)).moved(np.diag([1, .72, 1.05]))] + [disc(.17, .92, 'brass', 10, 'y', (x, 0, 0)) for x in (-2, -4.2, -6.4)]


def spoon():      # bowl of the spoon around the origin, handle towards +X
    f = Field((-3.7, 13.4), (-1.3, 1.1), (-2.2, 2.2), .05); x = f.X; w = np.where(x < 0, 1.0, 1 + .12 * x / 3); out = np.sqrt((x / 3.35) ** 2 + (f.Z * w / 1.95) ** 2); dish = -1.05 * np.clip(1 - out ** 2, 0, 1) ** .8 + .02; b = smax((out - 1) * 1.6, np.abs(f.Y - dish) - .085, .06)
    u = np.clip((x - 2.6) / 10.4, 0, 1); hw = .30 + .52 * u ** 2.2; yc = .10 + .75 * np.sin(np.clip((x - 2.2) / 11, 0, 1) * 2.4) * .8; h = smax(np.abs(f.Z) - hw, np.abs(f.Y - yc) - (.14 - .03 * u), .10); h = smax(h, x - 12.9 + .55 * f.Z ** 2, .1); h = np.maximum(h, 2.4 - x); return [solid(f, smin(b, h, .28), 'silver', 2600, longest=1.2)]


def napkin():      # linen folded twice: three layers, the open edges a little apart
    f = Field((-11.6, 11.6), (0, 1.6), (-7.1, 7.1), .06); d = None
    for k, (dx, dz, a) in enumerate([(0, 0, 0), (.25, .18, .012), (-.15, .42, -.014)]):
        x, z = f.X * math.cos(a) + f.Z * math.sin(a) - dx, f.Z * math.cos(a) - f.X * math.sin(a) - dz; y = f.Y - (.20 + .34 * k + .05 * wob(f.X * .35, k * 3, f.Z * .35) + .10 * k * np.clip((z - 3) / 3, 0, 1) ** 2); q = smax(np.abs(x) - 10.9, np.abs(z) - 6.3, .7); e = smax(q, np.abs(y) - .15, .22); d = e if d is None else np.minimum(d, e)
    fold = np.maximum(np.hypot((f.Z + 6.1) * .8, f.Y - .56) - .52, np.abs(f.X) - 10.75); return [solid(f, smin(d, smax(fold, f.Z + 5.7, .1), .10), 'linen', 4200, sym=False, longest=1.6)]


def jamfill():      # what is left in the jar: a scooped hollow, bits of fruit
    J = .72; f = Field((-5, 5), (.4, 7.6), (-5, 5), .06); r = np.hypot(f.X, f.Z); top = 6.75 + .22 * wob(f.X, 0, f.Z, 1.1) - 1.5 * np.exp(-((f.X - 1.2) ** 2 + (f.Z + .6) ** 2) / 3.2) + .35 * np.clip((r - 4.2) / .7, 0, 1); d = smax(r - 6.85 * J, (f.Y - top) * .8, .15); d = smax(d, .55 - f.Y, .3)
    for x, z in ((-2.4, 1.2), (-1.4, -2.7), (2.6, 2.3), (-.6, 3.0), (3.2, -2.2)): d = smin(d, f.ball((x, 6.75, z), .75, (1.1, .6, .9)), .35)
    sd = [ball((0, 0, 0), .10, 'seed', 5, 3, (1.4, .5, .8)).moved(rot('y', a), (x, y, z)) for x, z, a in [(R * math.cos(t), R * math.sin(t), t * 3) for R, t in [(1.0 + 3.2 * ((i * .618) % 1), i * 2.4) for i in range(26)]] for y in [float(sample(np.broadcast_to(top, f.shape), f, np.array([[x, 3, z]]))[0]) + .03]]
    return [solid(f, d, 'jam', 2400, sym=False, longest=1.2)] + sd


def jamlump():      # piece of fruit in the spill
    f = Field((-1.4, 1.4), (-.1, 1.1), (-1.2, 1.2), .04); d = f.ball((0, .2, 0), 1.0, (1.1, .62, .85)) + .10 * wob(f.X, f.Y, f.Z, 2.4); return [solid(f, smax(d, -f.Y, .05), 'jam', 420, sym=False, longest=.7)] + [ball((x, y, z), .09, 'seed', 5, 3, (1.3, .7, .8)) for x, y, z in ((.3, .80, .2), (-.4, .74, -.2), (.05, .82, -.4), (-.2, .78, .4), (.7, .60, -.1))]


def jarlid():      # lid with its gingham cloth cap, tied with string
    f = Field((-5.4, 5.4), (0, 1.9), (-5.4, 5.4), .05); t = np.arctan2(f.Z, f.X); r = np.hypot(f.X, f.Z); fl = np.sin(17 * t) + .5 * np.sin(29 * t + 1); low = np.clip((.85 - f.Y) / .7, 0, 1); R = 4.42 + (.42 + .16 * fl) * low; cap = smax(r - R, f.Y - 1.42 - .05 * np.cos(r * .8) - .03 * wob(f.X, 0, f.Z, .9), .35); cap = smax(cap, .06 + .10 * (fl * .3 + .5) - f.Y, .05)
    s = [((4.50 + .03 * math.sin(9 * a)) * math.cos(a), .86, (4.50 + .03 * math.sin(9 * a)) * math.sin(a)) for a in np.linspace(0, TAU, 37)[:-1]]; bow = [tube([(4.5, .86, 0), (5.0, 1.05, sg * .5), (5.2, .8, sg * 1.0), (4.8, .75, sg * .9), (4.5, .86, 0)], .09, 'string', 5) for sg in (1, -1)]; return [solid(f, cap * .8, 'gingham', 3600, sym=False, longest=1.1), tube(s, .11, 'string', 6, closed=True)] + bow


def shaker(mat, holes):
    f = Field((-2.8, 2.8), (0, 8.8), (-2.8, 2.8), .045); t = np.arctan2(f.Z, f.X); r = np.hypot(f.X, f.Z); rib = .05 * np.cos(12 * t) * step(.6, 1.2, f.Y) * step(6.2, 5.2, f.Y); d = f.look(fillet(mf([(0, .05), (2.25, 0, .3), (2.62, .9, 1.5), (2.45, 5.0, 3), (2.05, 6.6, .8), (2.05, 7.1, .1), (0, 7.1)]), .2), r - rib, f.Y); body = solid(f, d, mat, 2000, sym=False, longest=1.4)
    c = f.look(fillet(mf([(0, 6.75), (2.18, 6.75, .06), (2.24, 7.45, .25), (1.75, 8.15, 1.2), (.7, 8.45, 1.5), (0, 8.5)]), .1), r - .035 * np.cos(40 * t) * step(6.8, 6.9, f.Y) * step(7.4, 7.3, f.Y), f.Y); P = [(0, 0)] * (holes % 2) + [(.95 * math.cos(k * TAU / (holes // 2 * 2)), .95 * math.sin(k * TAU / (holes // 2 * 2))) for k in range(holes // 2 * 2)]
    top = lambda x, z: 8.5 - .13 * math.hypot(x, z) ** 2; return [body, solid(f, c, 'silver', 1500, sym=False, longest=1.2)] + [disc(.17, .05, 'eyeb', 10, 'y', (0, 0, 0)).moved(rot('z', -.26 * x) @ rot('x', .26 * z), (x, float(8.37 if x or z else 8.49) + .02, z)) for x, z in P]


def boxtop():      # opened flaps of the cereal box, around the middle of its upper edge (28 x 9)
    out = []
    def flap(p, q, n, h, inset=.5):      # sheet from the edge p-q along direction n, both sides
        p, q, n = (np.array(k, float) for k in (p, q, n)); e = (q - p) / np.linalg.norm(q - p); m = np.cross(e, n); m /= np.linalg.norm(m); m *= np.sign(m[1]) or 1; g = lambda s, t: p + (q - p) * s + e * (inset * t * (1 - 2 * s)) + n * h * t - m * (.55 * t * t)
        top = [[g(s, t) + m * .06 for s in np.linspace(0, 1, 7)] for t in np.linspace(0, 1, 5)]; bot = [[g(s, t) - m * .06 for s in np.linspace(0, 1, 7)] for t in np.linspace(0, 1, 5)]; A = grid_part(top, 'card', 60); up = (np.cross(A.V[A.F[:, 1]] - A.V[A.F[:, 0]], A.V[A.F[:, 2]] - A.V[A.F[:, 0]]) @ m).sum() > 0; out.extend([grid_part(top, 'card', 60, not up), grid_part(bot, 'cardin', 60, up)])
    flap((-13.9, 0, 4.4), (13.9, 0, 4.4), (0, .42, .91), 5.2); flap((13.9, 0, -4.4), (-13.9, 0, -4.4), (0, .80, -.60), 5.2); flap((-13.9, 0, -4.4), (-13.9, 0, 4.4), (-.88, .47, 0), 4.2, .9); flap((13.9, 0, 4.4), (13.9, 0, -4.4), (.55, .83, 0), 4.2, .9)
    f = Field((-13.4, 13.4), (-2.4, 3.6), (-3.9, 3.9), .11); y = 1.7 + .5 * np.sin(f.X * 1.1) * .6 + .5 * np.sin(f.X * 2.7 + 1) * .3 + .25 * wob(f.X * .6, 0, f.Z, 1.2); bag = smax(np.abs(f.Z) - (.35 + 2.9 * np.clip((y - f.Y) / 3.4, 0, 1) ** .8), np.maximum(f.Y - y, np.abs(f.X) - 12.6), .3); out.append(solid(f, bag * .6, 'saltbody', 1800, sym=False, longest=1.8)); return out


PROPS = dict(toast=toast, butter=butter, pat=pat, croissant=croissant, strawberry=strawberry, banana=banana, orange=orange, apple=apple, egg=egg,
             chick=chick, chickleg=chickleg, chickkey=chickkey, knife=knife, spreader=spreader, spoon=spoon, napkin=napkin, jamfill=jamfill, jamlump=jamlump, jarlid=jarlid,
             salt=lambda: shaker('saltbody', 7), pepper=lambda: shaker('pepperbody', 4), boxtop=boxtop)
