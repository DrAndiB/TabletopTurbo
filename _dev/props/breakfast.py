"""Breakfast table: toast, butter, croissant, strawberry, banana, orange, apple and fried egg, in table units."""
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


PROPS = dict(toast=toast, butter=butter, pat=pat, croissant=croissant, strawberry=strawberry, banana=banana, orange=orange, apple=apple, egg=egg)
