"""Midnight Träipen: pan, black puddings, the served plate and cutlery, potato pot with masher, peelings, serving spoon, apple sauce, Bûche de Noël and its ramp, Advent wreath, alarm clock, shakers, leaves, potatoes and onions. In table units (about 1 cm)."""
import breakfast
from xmas import *
import xmas, gingerbread, slippers
from toybox import extr
from slippers import tri
MAT.update(iron=((.105, .105, .115), .42, .45, .15, 0), polish=((.82, .84, .87), .24, 1, .2, 0), steelb=((.62, .64, .67), .34, 1, 0, 0), grip=((.40, .23, .13), .46, 0, .5, 28), gripl=((.68, .45, .26), .5, 0, .4, 28), gripm=((.50, .29, .15), .30, 0, .8, 36),
           traip=((.17, .070, .052), .27, 0, .9, 0), crumb=((.30, .12, .085), .75, 0, .1, 12), fatbit=((.90, .82, .70), .45, 0, .4, 0), mash=((.96, .87, .60), .62, 0, .18, 0), sauce=((.88, .66, .26), .28, 0, .8, 0), butterp=((.98, .82, .32), .22, 0, .8, 0), chive=((.20, .48, .16), .5, 0, .2, 0), herb=((.16, .44, .15), .55, 0, .2, 0),
           skinp=((.62, .45, .26), .82, 0, 0, 0), flesh=((.95, .88, .62), .55, 0, .2, 0), choc=((.27, .145, .085), .50, 0, .35, 0), sponge=((.80, .56, .29), .9, 0, 0, 10), creamx=((.97, .94, .87), .5, 0, .2, 0), goldc=((.88, .68, .30), .35, 1, .2, 0), hollyl=((.10, .34, .14), .28, 0, .7, 0), berry=((.80, .06, .09), .16, 0, 1, 0), mering=((.96, .92, .84), .6, 0, .1, 0),
           enam=((.76, .09, .12), .16, 0, 1, 0), dial=((.97, .95, .88), .5, 0, .1, 0), inkp=((.09, .09, .10), .5, 0, 0, 0), leafany=((1, 1, 1), .40, 0, .45, 1), pot_=((.72, .55, .33), .82, 0, 0, 25), onion_=((.78, .47, .17), .26, 0, .7, 0), orangep=((.88, .46, .10), .4, 0, .4, 11), orangef=((.95, .62, .16), .35, 0, .6, 0), cinn=((.50, .27, .13), .8, 0, 0, 28), giltx=((.92, .69, .27), .27, 1, .3, 0))
MASH = ((.82, .67, .37), (.98, .90, .66)); SAUCE = ((.78, .54, .19), (.95, .78, .40))


# ------------------------------------------------------------------ the pan and the Träipen
def pan():      # frying pan, 21.1 in radius, 5.5 high, inside bottom at 1.1; handle towards +Z to 44.5
    out = [lathe([(.0, 0), (.0, 17.4), (.35, 18.2), (4.9, 20.8), (5.3, 21.1), (5.5, 21.0), (5.45, 20.6), (5.1, 20.25), (1.5, 17.7), (1.12, 17.0), (1.1, 0)], 'iron', 64, 'y', angle=30).tint(lambda x, y, z: lay(np.tile(MAT['iron'][0], (len(x), 1)), (.20, .12, .07), .55 * step(3.6, 1.2, y) * (np.hypot(x, z) < 20) * (np.hypot(x, z) > 15)))]
    f = Field((-2.6, 2.6), (3.2, 8.4), (19.6, 45), .10); z = f.Z; yc = np.interp(z, [19, 23, 30, 45], [4.3, 4.7, 5.6, 6.4]); w = np.interp(z, [19, 22, 26, 38, 45], [2.4, 1.5, 1.25, 1.65, 1.45])
    neck = smax(np.abs(f.X) - w, np.abs(f.Y - yc) - .42, .3); neck = smax(neck, np.maximum(20.4 - z, z - 29.5), .1); out.append(solid(f, neck, 'steelb', 420, sym=False, longest=4))
    g = np.sqrt((f.X / (w + .30)) ** 4 + ((f.Y - yc) / 1.05) ** 4) ** .5 - 1; g = smax(g, np.maximum(27.4 - z, z - 44.4), .8); g = smax(g, -(np.sqrt(f.X ** 2 + ((z - 42.0) / 1.5) ** 2) - .50), .25); out.append(solid(f, g, 'grip', 900, sym=False, longest=4))
    out += [ball((s * 1.1, 3.6, 19.35), .42, 'steelb', 8, 5, (1, 1, .5)) for s in (-1, 1)] + [ball((0, float(np.interp(q, [30, 45], [5.6, 6.4])) + 1.02, q), .34, 'goldc', 8, 4, (1, .4, 1)) for q in (31.5, 37.5)]
    return out


def traip(L, bend, bits=22, seed=1):      # one Träip along X, lying on y = 0, 2.1 thick, tied at both ends, its skin split on top
    rg = np.random.default_rng(seed); f = Field((-L / 2 - 4.4, L / 2 + 4.4), (0, 5.4), (-4.4, 4.4), .12); h = L / 2; zc = lambda x: bend * ((x / h) ** 2 - .45)
    P = [(x, 2.12 + .05 * sin(x * 2), float(zc(x)), 2.12 if abs(x) < h * .93 else 1.72) for x in np.linspace(-h, h, 9)]; d = chain(f, P, .25) + .07 * wob(f.X, f.Y, f.Z, 1.0)
    for s in (-1, 1): x = s * (h + 1.55); d = smin(d, chain(f, [(x, 2.1, float(zc(x)), .62), (x + s * .85, 2.15, float(zc(x)) + .1, .28), (x + s * 1.75, 2.35, float(zc(x)) + .35, .52)], .2), .55)
    x0, x1 = -h * .35, h * .30; mid = lambda g: bend * ((g.X / h) ** 2 - .45) + .35 + .25 * np.sin(g.X * 1.1); far = lambda g: np.maximum(np.maximum(x0 - g.X, g.X - x1), 0)
    body = smax(d, -(np.hypot(far(f) * .5, np.hypot(f.Z - mid(f), (f.Y - 4.45) * .7)) - .50), .18)
    def tint(x, y, z): c = lay(np.tile(MAT['traip'][0], (len(x), 1)), (.36, .16, .085), .55 * step(.1, 1.1, wob(x * .7, y, z * .7, 1.1)) * step(1.2, 3.2, y)); return lay(c, (.045, .022, .02), .8 * step(.25, 1.0, wob(x + 9, y, z, .9)) * step(3.4, 1.6, y))
    out = [solid(f, body, 'traip', 1250, sym=False, longest=2.4, hard=60).tint(tint)]; T = lambda x, z: top(f, body, x, z)
    e = Field((x0 - 1, x1 + 1), (2.2, 4.7), (-2.6 - abs(bend), 2.6 + abs(bend)), .10); q = np.hypot(far(e) * .6, np.hypot(e.Z - mid(e), e.Y - 3.15)) - .78 + .10 * wob(e.X * 2, e.Y * 2, e.Z * 2, 1.1); out.append(lit(solid(e, q, 'crumb', 320, sym=False, longest=None), .45))
    for k in range(bits):
        x = rg.uniform(-h, h); z = float(zc(x)) + rg.uniform(-1.35, 1.35); s = rg.uniform(.13, .30); out.append(lit(col(ball((x, T(x, z) - s * .12, z), s, 'fatbit', 6, 3, (1.25, .38, 1)), (.86, .72, .56) if k % 3 else (.62, .40, .26)), .7))
    return out + [tube([(s * (h + 2.35), 2.1 + .5 * cos(t), float(zc(h + 1.9)) + .1 + .5 * sin(t)) for t in np.linspace(0, TAU, 9)[:-1]], .13, 'fatbit', 4, True) for s in (-1, 1)]
def slice_(M, t, seed):      # a slice, 2.1 in radius, .9 thick, standing on its edge before it is moved
    rg = np.random.default_rng(seed); out = [lathe([(-.45, 0), (-.45, 1.9), (-.34, 2.08), (.34, 2.08), (.45, 1.9), (.45, 0)], 'crumb', 18, 'x').tint(lambda x, y, z: np.where((np.hypot(y, z) > 1.95)[:, None], (.12, .05, .04), (.27, .105, .075)))]
    for k in range(13): a, r = rg.uniform(0, TAU), 1.75 * rg.uniform(0, 1) ** .5; s = rg.uniform(.14, .32); out.append(lit(ball((.44, r * cos(a), r * sin(a)), s, 'fatbit', 6, 3, (.35, 1, rg.uniform(.7, 1.3))), .8))
    return [p.moved(M, t) for p in out]


# ------------------------------------------------------------------ the plate that is served
def meal():      # plate 28 in radius with mash, apple sauce, two Träipen and parsley
    k = 28 / 15.4; out = [p.moved(np.diag([k, k * .92, k])) for p in slippers.plate()]; y0 = 1.02
    f = Field((-18, 2), (.8, 7), (-14, 6), .15); x, z = f.X + 8.2, f.Z + 4.2; r = np.hypot(x, z); a = np.arctan2(z, x); R = 8.6 + .5 * np.sin(a * 3 + 1) + .35 * np.sin(a * 5); H = 4.6 * np.clip(1 - (r / R) ** 2.6, 0, 1) ** .55 + .30 * np.sin(a * 2 + r * 1.35) * np.clip(1.4 - r / R, 0, 1) - 1.7 * np.exp(-(r / 2.4) ** 2)
    d = smax((f.Y - y0 - H) * .72, r - R, .8) + .07 * wob(f.X * 1.4, f.Y, f.Z * 1.4, 1.2); d = smax(d, y0 - f.Y, .1); out.append(lit(solid(f, d, 'mash', 1500, sym=False, longest=2.2, hard=70).tint(lambda x, y, z: mix(*MASH, step(1.0, 4.4, y))), .35)); T = lambda x, z: top(f, d, x, z)
    out += [lit(ball((-8.2, y0 + 3.05, -4.2), 1, 'butterp', 16, 4, (2.3, .42, 2.0)), .7), lit(rbox((-8.5, y0 + 3.65, -4.4), (1.7, .7, 1.6), .22, 'butterp', 2, rot('y', .5) @ rot('z', .12)), .5)]
    for i in range(30): a, q = i * 2.4, 2.6 + 5.2 * (i / 30) ** .6; x, z = -8.2 + q * cos(a), -4.2 + q * sin(a); out.append(lit(tube([(x - .3 * cos(i), T(x, z) + .1, z - .3 * sin(i)), (x + .3 * cos(i), T(x, z) + .14, z + .3 * sin(i))], .10, 'chive', 5), .7))
    g = Field((-2, 19.5), (.8, 3.6), (-14, 2.4), .13); x, z = (g.X - 8.6) / 1.18, (g.Z + 6) / .86; r = np.hypot(x, z); a = np.arctan2(z, x); R = 8.4 + .7 * np.sin(a * 4 + .6) + .4 * np.sin(a * 7); H = 1.55 * np.clip(1 - (r / R) ** 3, 0, 1) ** .6 + .22 * wob(g.X * 1.5, 0 * g.Y, g.Z * 1.5, 1.1) - .35 * np.sin(a + r * 1.1) * np.clip(1 - r / R, 0, 1)
    e = smax((g.Y - y0 - H) * .8, (r - R) * .9, .7); e = smax(e, y0 - g.Y, .1); out.append(lit(solid(g, e, 'sauce', 900, sym=False, longest=2.4, hard=70).tint(lambda x, y, z: lay(mix(*SAUCE, step(1.2, 2.6, y + .3 * wob(x, y, z, 1.3))), (.46, .25, .11), .75 * step(.35, .95, wob(x * 1.3 + 3, 0 * y, z * 1.3, 1.1)) * np.exp(-((x - 9) ** 2 + (z + 6) ** 2) / 16))), .4)); S = lambda x, z: top(g, e, x, z)
    for i in range(12): a, q = i * 2.4, 6.6 * (i / 12) ** .5; x, z = 8.6 + 1.15 * q * cos(a), -6 + .84 * q * sin(a); out.append(lit(col(rbox((x, S(x, z) + .02, z), (1.1 + .4 * (i % 3), .7, .9), .22, 'sauce', 1, rot('y', i) @ rot('x', .3)), (.96, .82, .46)), .5))
    out += [p.moved(rot('y', -.16), (-2.5, y0 - .05, 7.4)) for p in traip(12.5, .9, 18, 5)] + [p.moved(rot('y', .38), (5.2, y0 - .05, 13.0)) for p in traip(6.6, .3, 8, 6)]
    for i in range(3): out += slice_(rot('y', .62 + .06 * i) @ rot('z', .92 - .10 * i), (11.6 + 1.5 * i, y0 + 1.42, 8.6 - 1.5 * i), 20 + i)
    return out + parsley((-15.0, y0 + .2, 5.8), 1.0) + parsley((-12.6, y0 + .2, 7.6), .8)
def parsley(c, s):      # curly sprig: stalk and many small ruffled leaves
    out = [tube([(0, 0, 3.2), (0, .5, 1.2), (.2, 1.0, 0)], .14, 'chive', 5)]
    for i in range(22):
        a, q = i * 2.4, 2.1 * (i / 22) ** .5; P = [[(u * .75, .22 * sin(u * 5 + v * 3 + i) + .10, v * .62) for u in np.linspace(-1, 1, 4)] for v in np.linspace(-1, 1, 4)]; w = sheet(P, 'herb', [[(.10 + .14 * ((i * 7 + p + n) % 4) / 3, .36 + .20 * ((i * 5 + p * 2 + n) % 4) / 3, .10) for p in range(4)] for n in range(4)], angle=40); w.lit = .5
        out.append(w.moved(rot('y', a) @ rot('z', .5), (q * cos(a), .9 + .9 * (1 - q / 2.4), q * sin(a))))
    return [p.moved(np.diag([s, s, s]), c) for p in out]


def fork():      # tines towards -Z, handle to +Z, 21 long
    f = Field((-11, 11), (-.7, 1.6), (-1.7, 1.7), .055); x = f.X; yc = np.interp(x, [-10.6, -6, -2, 1.5, 3.4, 5.5, 8, 10.6], [.42, .72, .62, .30, .10, .04, .20, .78]); hw = np.interp(x, [-10.6, -9, -5, -1, 1.8, 3.0, 4.4, 5.6, 10.6], [.85, .95, .62, .36, .34, .70, 1.28, 1.36, 1.22])
    d = smax(np.abs(f.Z) - hw, np.abs(f.Y - yc) - np.interp(x, [-10, 1, 5, 10.5], [.17, .22, .12, .07]), .10); d = smax(d, np.maximum(-10.7 - x + .35 * f.Z ** 2, x - 10.4), .12)
    for z in (-.69, 0, .69): d = np.maximum(d, -smax(np.abs(f.Z - z) - .155, 5.6 - x, .15))
    return [solid(f, d, 'silver', 1500, sym=False, longest=1.6).moved(rot('y', PI / 2))]
def knife(): return [p.moved(rot('y', PI / 2) @ np.diag([1.12] * 3), (0, .46, 0)) for p in breakfast.knife()]
def mashspoon():      # serving spoon, bowl at the origin, handle towards +X, mash in it
    out = [p.moved(np.diag([1.42] * 3), (0, 1.55, 0)) for p in breakfast.spoon()]; f = Field((-4.6, 4.8), (.4, 4.2), (-2.9, 2.9), .11); r = np.sqrt((f.X / 4.0) ** 2 + (f.Z / 2.35) ** 2); d = smax((f.Y - .7 - 2.5 * np.clip(1 - r ** 2, 0, 1) ** .6 - .22 * np.sin(f.X * 1.9 + f.Z)) * .7, (r - 1) * 2.2, .5) + .09 * wob(f.X * 1.5, f.Y, f.Z * 1.5, 1.2); d = smax(d, .55 - f.Y, .2)
    return out + [lit(solid(f, d, 'mash', 620, sym=False, longest=1.6, hard=70).tint(lambda x, y, z: mix(*MASH, step(.8, 2.8, y))), .4)]
def dollop(i):      # lump of mash, 1 in radius
    f = Field((-1.4, 1.4), (-.05, .8), (-1.4, 1.4), .06); a = np.arctan2(f.Z, f.X); r = np.hypot(f.X, f.Z) / (1 + .16 * np.sin(a * 3 + i * 2) + .1 * np.sin(a * 5 + i)); d = smax((f.Y - .62 * np.clip(1 - r ** 2.4, 0, 1) ** .6 - .06 * np.sin(f.X * 5 + i) * np.sin(f.Z * 4)) * .7, r - 1, .3); d = smax(d, .0 - f.Y, .05)
    return [lit(solid(f, d, 'mash', 150, sym=False, longest=None, hard=75).tint(lambda x, y, z: mix(*MASH, step(.05, .6, y))), .5)]


# ------------------------------------------------------------------ the potato pot
def pot():      # steel pot, 22 in radius, 22.6 high, full of half-mashed potatoes, masher standing in it
    out = [lathe([(.0, 0), (.0, 20.4), (.5, 21.4), (1.6, 21.7), (20.6, 21.7), (21.4, 21.8), (22.0, 22.5), (22.45, 22.6), (22.6, 22.3), (22.5, 21.6), (21.6, 20.9), (20, 20.7), (13.5, 20.7)], 'polish', 64, 'y', angle=30)] + [lathe([(y - .16, 21.72), (y, 21.86), (y + .16, 21.72)], 'steelb', 64, 'y') for y in (3.2, 18.6)]
    for s in (-1, 1):
        out += [tube([(s * 21.4, 17.2, -4.4), (s * 24.6, 18.0, -4.4), (s * 26.0, 18.6, -2.6), (s * 26.0, 18.6, 2.6), (s * 24.6, 18.0, 4.4), (s * 21.4, 17.2, 4.4)], .78, 'iron', 9, round_=1.4)] + [lit(rbox((s * 21.75, 17.0, z), (.7, 2.6, 3.0), .25, 'polish'), .4) for z in (-4.4, 4.4)]
    f = Field((-20.8, 20.8), (12, 21.4), (-20.8, 20.8), .32); r = np.hypot(f.X, f.Z); top_ = 16.6 + .9 * wob(f.X * .28, 0 * f.Y, f.Z * .28, 1.1) + .5 * wob(f.X * .8 + 4, 0 * f.Y, f.Z * .8, 1.0) - 1.6 * np.exp(-((f.X + 3) ** 2 + (f.Z - 4) ** 2) / 34); d = smax((f.Y - top_) * .8, r - 20.72, .5)
    for x, z, a, b, c, s in ((-9, 8, 5.4, 3.6, 4.2, .4), (9, -7, 5.8, 3.8, 4.4, 1.2), (-6, -11, 4.6, 3.4, 5.0, 2.0), (12.5, 6.5, 4.0, 3.2, 4.8, .8), (3, 13.5, 4.6, 3.0, 3.8, 2.6), (-14.5, -3, 3.8, 3.0, 4.6, 1.6), (2.0, -16, 3.6, 2.6, 3.2, .2), (15.8, -2.6, 3.0, 2.6, 3.6, .5)):
        u, v = (f.X - x) * cos(s) + (f.Z - z) * sin(s), (f.Z - z) * cos(s) - (f.X - x) * sin(s); d = smin(d, (np.sqrt((u / a) ** 2 + ((f.Y - 16.9) / b) ** 2 + (v / c) ** 2) - 1) * 2.9, .35)
    d = np.maximum(d + .10 * wob(f.X, f.Y, f.Z, 1.3), r - 20.72); M = solid(f, d, 'mash', 3000, sym=False, longest=4, hard=65).tint(lambda x, y, z: lay(mix((.80, .66, .36), (.97, .89, .62), step(15.4, 18.8, y + .4 * wob(x, y, z, .8))), (.99, .94, .76), .5 * step(19, 20.4, y))); out.append(lit(cut_base(M, 14.0), .30))
    out += [lit(ball((6.2, 17.4, 3.6), 1, 'butterp', 14, 4, (2.6, .45, 2.2)), .6), lit(rbox((5.8, 17.9, 3.3), (2.4, 1.0, 2.2), .3, 'butterp', 2, rot('y', .4) @ rot('x', .1)), .5)]
    P = []      # masher: wire head, two rods, wooden handle, leaning towards +X
    for i in range(7): x = -4.2 + i * 1.4; w = math.sqrt(4.7 ** 2 - x * x); P += [(x, 0, w * (1 if i % 2 else -1))] + ([(x + 1.0, 0, w * (1 if i % 2 else -1))] if i < 6 else [])
    head = [tube(P, .34, 'polish', 6, round_=.6)] + [tube([(s * 3.8, 0, 0), (s * 3.4, 4, 0), (s * .5, 9, 0), (s * .5, 15.5, 0)], .36, 'polish', 7, round_=2) for s in (-1, 1)] + [lathe([(13.6, 0), (13.6, 1.15), (14.2, 1.25), (15.0, 1.1)], 'steelb', 14, 'y'), lathe([(14.8, .9), (15.0, 1.25), (18.5, 1.75), (22.5, 1.85), (25.5, 1.45), (26.6, 1.55), (27.6, 1.15), (28.0, 0)], 'gripl', 16, 'y')]
    return out + [p.moved(rot('z', -.30) @ rot('x', .10), (-3.6, 16.2, 4.2)) for p in head]


def peel(i):      # curl of potato peel, skin side brown, 3.4 long
    L = 3.4; w = lambda t: .52 * sin(PI * (.12 + .80 * t)) ** .5; c = (1.7, 1.0, 2.6)[i]; P, Q, A, B = [], [], [], []
    for t in np.linspace(0, 1, 9):
        a = (t - .5) * c; R = L / c; e = np.array([cos(a), sin(a), 0]); n = np.array([-sin(a), cos(a), 0]); tw = .8 * (t - .5) * (1 if i else -1); s = np.array([0, 0, 1]) * cos(tw) + n * sin(tw); m = np.cross(s, e); m *= np.sign(m @ n); o = np.array([R * sin(a), R * (1 - cos(a)), .5 * sin(t * 3) - .3])
        P.append([o + s * w(t) * j + m * .05 for j in (-1, 0, 1)]); Q.append([o + s * w(t) * j - m * .05 for j in (-1, 0, 1)]); A.append([(.95, .87, .60)] * 3); B.append([(.50 + .10 * sin(t * 9), .35 + .07 * sin(t * 9), .20)] * 3)
    y0 = min(p[1] for r in Q for p in r); mv = lambda G: [[tuple(p - [0, y0 - .04, 0]) for p in r] for r in G]; return [lit(sheet(mv(P), 'flesh', A, up=(0, 1, 0)), .7), lit(sheet(mv(Q), 'skinp', B, up=(0, -1, 0)), .5)]


# ------------------------------------------------------------------ apple sauce jar lying down, mouth towards -Z; the glass comes from the game
def jarfill():      # sauce left in the jar (radius 3.95, axis along Z at y = 4.5) and running out of its neck
    f = Field((-4.4, 4.4), (.2, 8.6), (-8.4, 5.6), .12); r = np.hypot(f.X, f.Y - 4.5); R = np.interp(f.Z, [-8, -5.2, -3.6, -2.4, 4.6, 5.3], [3.0, 3.0, 3.1, 3.92, 3.92, 3.4]); lev = 4.4 + .20 * (f.Z + 1) + .22 * wob(f.X, 0 * f.Y, f.Z, 1.2) - .55 * np.clip(-3 - f.Z, 0, 5); d = smax(r - R, (f.Y - lev) * .85, .3); d = smax(d, np.maximum(-7.8 - f.Z, f.Z - 5.2), .4)
    S = solid(f, d, 'sauce', 900, sym=False, longest=2.2, hard=65).tint(lambda x, y, z: lay(mix(*SAUCE, step(1, 5, y + .5 * wob(x, y, z, 1.2))), (.52, .30, .12), .5 * step(.4, 1, wob(x * 1.4, y, z * 1.4 + 5, 1.)))); T = lambda x, z: top(f, d, x, z)
    return [lit(S, .4)] + [lit(col(rbox((x, T(x, z), z), (1.2, .8, 1.0), .25, 'sauce', 1, rot('y', x * 3)), (.97, .84, .50)), .5) for x, z in ((-1.8, 2.6), (1.4, 3.4), (.2, .4), (-1.2, -1.8), (1.7, -.6))]
def jarlabel():      # printed label round the jar; axis along Z at y = 4.5, writing read from the south
    A = np.linspace(-.95, .95, 15) + PI / 2
    def band(z0, z1, r, c): q = sheet([[(r * cos(a), 4.5 + r * sin(a), z) for a in A] for z in np.linspace(z0, z1, 3)], 'cloths', angle=60); return lit(col(q, c), .9)
    def wrap(p, lift): V = p.V; a = PI / 2 - V[:, 0] / 4.52; r = 4.52 + lift; q = Part(np.stack([r * np.cos(a), 4.5 + r * np.sin(a), 1.1 - V[:, 1]], 1), p.F, np.tile([0., 1., 0.], (len(p.F), 3, 1)), p.mat); q.C, q.lit = p.C, .95; return q
    return [band(-2.0, 4.2, 4.52, (.96, .93, .84)), band(-1.8, -1.5, 4.55, (.74, .08, .13)), band(3.7, 4.0, 4.55, (.74, .08, .13)), wrap(text('ÄPPEL-', 1.5, 'cloths', (.74, .08, .13), 5.4).moved(t=(0, .95, 0)), .05), wrap(text('KOMPOTT', 1.5, 'cloths', (.14, .40, .18), 6.6).moved(t=(0, -.95, 0)), .05)]
def lid():      # red screw lid lying on the table, 4.6 in radius
    n = 36; return [lathe([(0, 4.2), (.1, 4.5), (1.15, 4.55), (1.45, 4.3), (1.5, 3.9), (1.42, 0)], 'enam', n, 'y', angle=40)] + [lit(bx((4.52 * cos(a), .62, 4.52 * sin(a)), (.16, .8, .22), 'enam', rot('y', -a)), .6) for a in np.arange(n) * TAU / n] + [lit(col(tri([((2.6 if k % 2 else 1.5) * cos(k * PI / 6), (2.6 if k % 2 else 1.5) * sin(k * PI / 6)) for k in range(12)], 1.52), (.96, .93, .84)), 1)]


# ------------------------------------------------------------------ Bûche de Noël
def bark(a, x): return .36 * np.abs(np.sin(a * 5.5 + .55 * np.sin(x * .55) + .35 * np.sin(x * 1.3 + 2 * np.sin(a * 2)))) ** .7 + .10 * np.abs(np.sin(a * 13 + .9 * np.sin(x * .8 + 1)))
def swirl(R, M, c):      # cut end, R in radius: sponge with a spiral of cream, facing +X before it is moved
    t = np.linspace(0, 1, 46); P = [(.05, (R * .10 + R * .80 * u) * cos(u * TAU * 2.6), (R * .10 + R * .80 * u) * sin(u * TAU * 2.6)) for u in t]
    out = [lit(col(lathe([(0, R), (.02, 0)], 'sponge', 28, 'x'), (.84, .62, .34)), .8), lit(tube(P, R * .075, 'creamx', 5).moved(np.diag([.25, 1, 1])), .85), lit(tube([(0, R * .97 * cos(a), R * .97 * sin(a)) for a in np.linspace(0, TAU, 27)[:-1]], R * .06, 'choc', 5, True).moved(np.diag([.5, 1, 1])), .7)]
    return [p.moved(M, c) for p in out]
def mushroom(c, s, ry=0.): return [p.moved(rot('y', ry) @ rot('z', .16) @ np.diag([s] * 3), c) for p in (lathe([(0, .62), (.4, .52), (1.5, .46), (2.2, .56)], 'mering', 12, 'y'), lathe([(1.75, 0), (1.72, 1.3), (1.95, 1.52), (2.35, 1.35), (2.85, .75), (3.0, 0)], 'mering', 18, 'y', angle=50).tint(lambda x, y, z: lay(np.tile((.95, .90, .80), (len(x), 1)), (.52, .32, .18), .9 * step(2.2, 2.7, y) * step(-.4, .6, wob(x * 2, y, z * 2, 1.2)))))]
def holly(c, s, ry, n=2):      # spiky leaves with red berries, lying on top of something
    out = []
    for k in range(n):
        O = [(.35 + 3.3 * i / 8, (.95 if i % 2 else .50) * sin(PI * min(1, .12 + .88 * i / 8)) ** .5 if 0 < i < 8 else .06) for i in range(9)]; P = [[(x, .16 + .55 * abs(j) * w * .5 + .22 * sin(x * 1.1), j * w) for j in (-1, -.5, 0, .5, 1)] for x, w in O]
        out.append(lit(sheet(P, 'hollyl', [[np.array((.10, .36, .15)) * (1.5 if j == 2 else 1 + .12 * (j % 2)) for j in range(5)] for _ in O], angle=35), .55).moved(rot('y', k * (2.4 if n == 2 else TAU / n) + ry)))
    return [p.moved(np.diag([s] * 3), c) for p in out + [ball((.42 * cos(k * 2.1 + ry), .42, .42 * sin(k * 2.1 + ry)), .40, 'berry', 9, 6) for k in range(3)]]
def buche():      # yule log along X on a gold board, 42 x 15, with a stump, holly, mushrooms and icing sugar
    f = Field((-20.6, 20.6), (.3, 15.6), (-7.6, 7.6), .17); a = np.arctan2(f.Y - 7.2, f.Z); r = np.hypot(f.Y - 7.2, f.Z); d = r - 6.35 - bark(a, f.X) + .10 * wob(f.X * .3, f.Y * .3, f.Z * .3, 1.); d = smax(d, np.abs(f.X) - 19.7, .5); d = smax(d, .62 - f.Y, .3)
    c0, ax = np.array((-8.0, 7.6, -1.4)), np.array((-.25, .86, -.45)); ax = ax / np.linalg.norm(ax); q = [f.X - c0[0], f.Y - c0[1], f.Z - c0[2]]; t = q[0] * ax[0] + q[1] * ax[1] + q[2] * ax[2]; R2 = np.sqrt(np.maximum(q[0] ** 2 + q[1] ** 2 + q[2] ** 2 - t * t, 0)); d = smin(d, smax(R2 - 3.1 - .18 * np.abs(np.sin(np.arctan2(q[2], q[0]) * 4)), np.maximum(-t, t - 7.9), .35), .9)
    def tint(x, y, z): n = wob(x * .8, y * .8, z * .8, 1.2); g = bark(np.arctan2(y - 7.2, z), x); c = mix((.13, .062, .036), (.37, .205, .12), step(.08, .42, g + .05 * n)); return lay(c, (.98, .97, .95), .95 * step(12.0, 13.0, y + .6 * n + 2.2 * g) * step(20.5, 18.5, np.abs(x)))
    out = [solid(f, d, 'choc', 6500, sym=False, longest=1.9, hard=60).tint(tint), rbox((0, .31, 0), (42.2, .62, 15.4), .28, 'goldc', 2)] + swirl(6.0, np.eye(3), (19.72, 7.2, 0)) + swirl(6.0, np.diag([-1., 1, 1]), (-19.72, 7.2, 0))
    e = c0 + ax * 7.93; u = np.cross(ax, (0, 0, 1.)); u /= np.linalg.norm(u); v = np.cross(ax, u); out += swirl(2.9, np.stack([ax, u, v], 1), tuple(e)); T = lambda x, z: top(f, d, x, z)
    return out + holly((3.6, T(3.6, -.5) - .1, -.5), 1.0, .5) + holly((8.6, T(8.6, 1.6) - .1, 1.6), .8, 2.4) + holly((-16.4, T(-16.4, 1.4) - .15, 1.4), .75, 4.2) + mushroom((14.2, T(14.2, -.3) - .15, -.3), 1.05, .3) + mushroom((15.9, T(15.9, 1.8) - .15, 1.8), .75, 1.5) + mushroom((-14.2, .55, 6.6), .9, 2.6)
def bucheramp():      # slab of the same cake as a jump: 0 at x = -4.5 to 2.5 at 4.5, then down over .8; 16 wide, arrows of cream, piped edges
    f = Field((-4.7, 5.5), (-.05, 2.9), (-8.2, 8.2), .10); s = 2.5 / 9; y = (f.X + 4.5) * s; n = math.hypot(1, s); g = .07 * np.abs(np.sin(f.X * 2.4 + .5 * np.sin(f.Z * .7) + .3 * np.sin(f.Z * 1.7))) ** .7; d = smax((f.Y - y - g) / n, (f.X - 4.5) * .952 + f.Y * .3047 - .7617, .14); d = smax(d, np.maximum(np.abs(f.Z) - 7.95, -f.Y), .22)
    out = [solid(f, d, 'choc', 1500, sym=False, longest=2.4, hard=50).tint(lambda x, y, z: lay(mix((.21, .11, .062), (.37, .21, .125), step(-.4, .8, wob(x, y, z * .4, 1.2) + .6 * np.sin(x * 4.8))), (.97, .96, .94), .75 * step(6.3, 7.8, np.abs(z) + .5 * wob(x, y, z, 1.4))))]; M = rot('z', math.atan(s))
    for x0 in (2.6, 5.8):
        for k in (-1, 1): p = tri([(x0 + 1.7, 0), (x0, 0), (x0 - 2.1, k * 3.9), (x0 - .4, k * 3.9)], 0); p.mat = 'creamx'; out.append(lit(p.moved(M, (-4.5, .14, 0)), 1))
    return out + [lit(gingerbread.piping([(x, (x + 4.5) * s + .10, q * 7.7) for x in np.linspace(-3.9, 4.3, 14)], .36, .72, 6, 'creamx'), .5) for q in (-1, 1)]


# ------------------------------------------------------------------ Advent wreath, 17 in radius; the four candles (at 45 degrees, base 2 high) and the flames come from the game
def wreath():
    R = 17.0; n = 1150; a = np.arange(n) * 2.399963; b = RNG.uniform(-.7, PI + .55, n); d = np.stack([np.cos(a) * np.cos(b), np.sin(b), np.sin(a) * np.cos(b)], 1); P = np.stack([np.cos(a) * R, 0 * a + 1.7, np.sin(a) * R], 1) + d * [2.6, 1.7, 2.6]; t = np.stack([-np.sin(a), 0 * a, np.cos(a)], 1); C = [k * PI / 2 + PI / 4 for k in range(4)]
    keep = np.min([np.hypot(P[:, 0] - R * cos(q), P[:, 2] - R * sin(q)) for q in C], 0) > 1.7; P, d, t = P[keep], d[keep], t[keep]; m = len(P)
    out = [col(tube([(R * cos(q), 1.75, R * sin(q)) for q in np.linspace(0, TAU, 45)[:-1]], 1.75, 'firn', 8, True), (.07, .20, .09)).moved(np.diag([1, .78, 1]), (0, .05, 0)), needles(P, d + t * RNG.uniform(.2, 1.1, (m, 1)) + RNG.normal(size=(m, 3)) * .25, 2.1, gingerbread.FIR, 3, .14)]
    for q in C: out += [lathe([(1.9, 1.0), (2.3, 1.75), (2.75, 2.5), (3.0, 2.6), (2.95, 2.35), (2.6, 1.7), (2.6, 0)], 'giltx', 20, 'y', (R * cos(q), 0, R * sin(q)))]
    for k in range(12):
        q = k * TAU / 12 + .15; q += .16 if min(abs((q - c + PI) % TAU - PI) for c in C) < .13 else 0
        r = R + (-1.7, 1.9, .2)[k % 3]; s = (1.25, 1.0, 1.1)[k % 3]; out += [col(ball((r * cos(q), 3.6, r * sin(q)), s, 'foil', 12, 8), [(.80, .06, .10), (.92, .70, .28), (.86, .88, .92)][k % 3]), lathe([(0, .30), (.35, .28), (.36, 0)], 'giltx', 8, 'y', (r * cos(q), 3.55 + s, r * sin(q)))]
    for k in range(6): q = k * TAU / 6 + .42; r = R + 1.4 - 2.4 * (k % 2); out += gingerbread.pinecone((cos(q) * r, 2.9, sin(q) * r), 1.0, 2.6, rot('y', -q + .6 + k) @ rot('z', -1.15))
    for k in range(5): q = k * TAU / 5 + 1.0; out += [p.moved(rot('y', -q) @ rot('z', .35 + .2 * (k % 2)), (cos(q) * (R - .4), 4.15, sin(q) * (R - .4))) for p in orange()]
    for k in range(4):      # bundles of cinnamon
        q = k * TAU / 4 + .12; e, o, c = np.array((-sin(q), .06, cos(q))), np.array((cos(q), 0, sin(q))), np.array((cos(q) * R, 3.9, sin(q) * R)); out += [tube([c + e * u + o * (j * .55) + [0, .5 * (j == 0), 0] for u in (-1.9, 1.9)], .30, 'cinn', 7) for j in (-1, 0, 1)] + [tube([c + [0, .15, 0] + o * cos(u) + np.array((0, .62, 0)) * sin(u) for u in np.linspace(0, TAU, 11)[:-1]], .13, 'cope', 5, True)]
    return out
def orange():      # dried slice, 1.7 in radius, lying flat
    out = [lathe([(-.12, 0), (-.12, 1.6), (0, 1.72), (.12, 1.6), (.12, 1.42)], 'orangep', 20, 'y'), lit(col(lathe([(.10, 1.45), (.11, 0)], 'fatbit', 20, 'y'), (.96, .84, .58)), .9)]
    for k in range(9): p = tri([(.22, 0), (1.32, -.36), (1.40, 0), (1.32, .36)], .16).moved(rot('y', (k + .5) * TAU / 9)); p.mat = 'orangef'; out.append(lit(col(p, (.90, .47, .10)), 1))
    return out


# ------------------------------------------------------------------ twin-bell alarm clock at twelve; faces +Z, leaning back, feet on y = 0
def clock():
    out = [lathe([(-2.3, 0), (-2.3, 10.6), (-1.7, 12.2), (-.6, 12.9), (1.2, 13.0), (1.6, 12.6)], 'enam', 48, 'z', angle=30), lathe([(1.2, 12.9), (1.7, 13.2), (2.2, 12.9), (2.3, 12.3), (1.7, 11.75), (1.3, 11.7)], 'polish', 48, 'z', angle=40), lit(lathe([(1.30, 11.8), (1.32, 0)], 'dial', 48, 'z'), .8)]; Z = 1.36
    for k in range(60): b = k % 5 == 0; l, w = (1.25, .34) if b else (.65, .13); out.append(lit(bx((0, 11.2 - l / 2, Z), (w, l, .05), 'inkp', skip=('-z',)).moved(rot('z', -k * TAU / 60)), 1))
    for h in range(1, 13): a = h * TAU / 12; out.append(lit(text(str(h), 2.9, 'inkp', (.10, .10, .12)).moved(t=(8.35 * sin(a), 8.35 * cos(a), Z + .02)), 1))
    out.append(lit(text('KICHEN', 1.2, 'inkp', (.76, .09, .12)).moved(t=(0, -3.6, Z + .02)), 1))
    hand = lambda L, w, z, c, tail=1.4: lit(col(smooth_part([(-w * .55, -tail, z), (w * .55, -tail, z), (w, L * .62, z), (0, L, z), (-w, L * .62, z)], [[0, 1, 2], [0, 2, 3], [0, 3, 4]], 'inkp'), c), 1)
    out += [hand(6.2, .62, Z + .28, (.08, .08, .09)), hand(10.2, .40, Z + .42, (.08, .08, .09)).moved(rot('z', -.012)), hand(9.6, .10, Z + .55, (.80, .08, .10), 2.6).moved(rot('z', 2.2)), lathe([(Z, .75), (Z + .7, .7), (Z + .85, .4), (Z + .9, 0)], 'polish', 16, 'z')]
    for s in (-1, 1):      # bells, feet
        M = rot('z', -s * .52); out += [p.moved(M, (s * 6.6, 11.4, 0)) for p in (tube([(0, 0, 0), (0, 2.6, 0)], .42, 'polish', 8), lathe([(1.7, 4.3), (1.9, 4.45), (2.6, 4.25), (4.0, 3.2), (4.8, 1.5), (5.0, .55), (5.4, .5), (5.5, 0)], 'polish', 28, 'y', angle=40), lit(lathe([(1.75, 4.3), (1.95, 0)], 'steelb', 28, 'y').moved(np.diag([1, -1, 1]), (0, 3.7, 0)), .3))]
        out += [tube([(s * 7.6, -9.6, .4), (s * 9.8, -13.2, .8)], [.75, .55], 'polish', 9), ball((s * 9.8, -13.2, .8), .85, 'iron', 10, 7)]
    out += [tube([(0, 12.6, 0), (0, 16.6, 0)], .26, 'polish', 6), rbox((0, 16.9, 0), (2.7, 1.0, 1.0), .35, 'iron'), tube([(-5.9, 15.6, 0), (-3.6, 19.4, 0), (3.6, 19.4, 0), (5.9, 15.6, 0)], .42, 'polish', 8, round_=2.2)]
    L = rot('x', -.42); low = min((p.V @ L.T)[:, 1].min() for p in out); return [p.moved(L, (0, -low, 0)) for p in out] + [tube([(0, 7.0, -5.0), (0, .4, -8.4)], .35, 'polish', 7), ball((0, .5, -8.4), .6, 'iron', 8, 6)]


# ------------------------------------------------------------------ shakers, leaves, vegetables
def shaker(m, n): return [p.moved(np.diag([1.28] * 3)) for p in breakfast.shaker(m, n)]
def mill(): return [lathe([(0, 0), (0, 3.1), (.3, 3.35), (1.0, 3.3), (1.8, 2.7), (3.4, 2.15), (4.8, 2.3), (6.0, 2.75), (6.6, 2.6)], 'gripm', 26, 'y', angle=40), lathe([(6.55, 2.45), (6.75, 2.5), (6.9, 2.45)], 'polish', 26, 'y'), lathe([(6.85, 2.5), (7.2, 2.75), (8.2, 2.85), (9.4, 2.4), (10.2, 1.4), (10.5, .8)], 'gripm', 26, 'y', angle=40), lathe([(10.4, .7), (10.6, .85), (11.2, .95), (11.8, .6), (11.95, 0)], 'polish', 16, 'y')]
def bay(i):      # bay leaf along X, 3.4 long, in the instance's colour, slightly curled
    P, C = [], []
    for u in np.linspace(0, 1, 9): x = -1.7 + 3.4 * u; w = .72 * sin(PI * u ** .85) ** .75 if 0 < u < 1 else .04; P.append([(x, .10 + (.28, .12)[i] * (2 * u - 1) ** 2 + .30 * j * j * w + (.06 if i else .02) * (1 + sin(u * 5 + j * 2)), j * w) for j in (-1, -.55, -.07, .07, .55, 1)]); C.append([(k, k, k) for k in (.80, .98, 1.25, 1.25, .98, .80)])
    return [lit(sheet(P, 'leafany', C, angle=40), .7), tube([(-2.3, .22, .08), (-1.6, .36 if i == 0 else .2, 0)], .07, 'leafany', 4)]
def potato():      # 1 in radius (1.25 long), middle at the origin: eyes, earth
    f = Field((-1.45, 1.45), (-1.05, 1.05), (-1.2, 1.2), .06); d = f.ball((0, 0, 0), 1, (1.25, .85, 1)) + .055 * wob(f.X * 1.6, f.Y * 1.6, f.Z * 1.6, 1.1)
    for k in range(9): a, y = k * 2.4, 1 - 2 * (k + .5) / 9; q = math.sqrt(1 - y * y); d = smax(d, -f.ball((1.25 * q * cos(a), .85 * y, q * sin(a)), .16, (1.5, .6, .8)), .12)
    return [solid(f, d, 'pot_', 420, sym=False, longest=None, hard=70).tint(lambda x, y, z: lay(mix((.95, .74, .46), (.72, .50, .28), step(-.4, .8, wob(x * 1.5, y * 1.5, z * 1.5, 1.6))), (.42, .28, .16), .7 * step(.45, 1.0, wob(x * 2 + 5, y * 2, z * 2, 1.7))))]
def onion():      # 1 in radius, middle at the origin, dry neck up, rootlets below
    o = lathe([(-.96, .12), (-.90, .34), (-.62, .76), (-.15, 1.0), (.25, .95), (.60, .66), (.84, .28), (1.02, .11), (1.26, .07), (1.42, .12)], 'onion_', 28, 'y', angle=70); V = o.V.copy(); a = np.arctan2(V[:, 2], V[:, 0]); V[:, [0, 2]] *= (1 + .018 * np.cos(a * 14))[:, None]; V[:, 0] += .12 * np.clip(V[:, 1] - .9, 0, 1) * 1.4; o = smooth_part(V, o.F, 'onion_', 70)
    o.tint(lambda x, y, z: lay(lay(mix((.68, .36, .11), (.90, .62, .28), step(-.6, .9, np.sin(np.arctan2(z, x) * 14) + .6 * wob(x, y, z, 1.4))), (.93, .82, .58), .8 * step(.8, 1.3, y)), (.40, .22, .09), .5 * step(-.6, -.95, y))); return [o] + [tube([(0, -.92, 0), (.22 * cos(k * 1.3), -1.06, .22 * sin(k * 1.3)), (.40 * cos(k * 1.3 + .3), -1.02, .40 * sin(k * 1.3 + .3))], [.035, .02, .01], 'fatbit', 3) for k in range(7)]


PROPS = dict(pan=pan, traip1=lambda: traip(12.6, .8, 24, 1), traip2=lambda: traip(13.6, -1.0, 26, 2), traip3=lambda: traip(8.4, .5, 14, 3), meal=meal, fork=fork, knife=knife, spoon=mashspoon, dollop1=lambda: dollop(0), dollop2=lambda: dollop(1), pot=pot, peel1=lambda: peel(0), peel2=lambda: peel(1), peel3=lambda: peel(2), jarfill=jarfill, jarlabel=jarlabel, lid=lid, buche=buche, bucheramp=bucheramp, wreath=wreath,
             clock=clock, salt=lambda: shaker('saltbody', 7), pepper=lambda: shaker('pepperbody', 4), mill=mill, bay1=lambda: bay(0), bay2=lambda: bay(1), potato=potato, onion=onion)
