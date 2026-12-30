"""Duck Triathlon: wooden spoon, open cookbook, flower pot, kettle on its hob, sponge, cup of tea, jam jar, washing-up bottle, bowl of peas, chef's knife, carrot, pea, sugar, cork, duckling, plates, cutlery."""
from topsy import *
import bathroom, breakfast


def wood_c(a=(.86, .63, .37), b=(.74, .50, .27)): return lambda x, y, z: mix(b, a, .5 + .5 * wob(x * .25, y * 1.5, z * 1.5, .9))


def spoon():      # rail beside the board: handle along x (31.5 long), bowl at -x; its middle at the origin
    f = Field((-24.0, 17.2), (-1.8, 1.8), (-3.4, 3.4), .16); h = cap(f, (-15, 0, 0), (15.6, 0, 0), .70, .92); b = f.ball((-18.6, 0, 0), 4.6, (1, .32, .66)); d = smin(h, b, 1.6); d = smax(d, -f.ball((-18.8, 1.15, 0), 3.7, (1, .34, .64)), .2); d = np.maximum(d, -f.cyl_y(14.6, 0, .35))
    return [solid(f, d, 'tw', 1700, longest=4).tint(wood_c())]


def cookbook():      # an open book as a ramp: 10 long, 27 wide, rising to 2.4 towards +x
    a = math.atan2(2.4, 10); M = rot('z', a); L = 10.28; at_ = lambda p, x=0, y=0, z=0: lit(p.moved(M, (-5 + x * cos(a) - y * sin(a), x * sin(a) + y * cos(a), z)), .9)
    out = [col(extr([(-5, 0), (5, 0), (5, 2.2), (4.95, 2.24)], -13.5, 13.5, 'tp'), (.78, .12, .09))]
    for s in (-1, 1): out += [at_(col(rbox((0, 0, 0), (9.7, .34, 12.6), .12, 'tm', 1), (.97, .94, .86)), 5.0, .16, s * 6.6), at_(col(rbox((0, 0, 0), (9.8, .06, 12.2), .02, 'tm', 1), (.80, .76, .66)), 5.0, .04, s * 6.7)]
    for k in range(9): out += [at_(col(rbox((0, 0, 0), (.16, .02, 9.4 - (k % 4 == 3) * 4 - (k % 3) * .6), .005, 'tm', 1), (.38, .36, .36)), 1.5 + .78 * k, .35, 6.9)]
    out += [at_(col(rbox((0, 0, 0), (.62, .02, 7.0), .005, 'tm', 1), (.78, .12, .09)), 8.9, .35, 6.9), at_(col(rbox((0, 0, 0), (5.4, .02, 9.0), .005, 'tm', 1), (.55, .80, .92)), 5.9, .35, -6.9)]
    # the picture: a cake. The recipe: lines of text
    out += [at_(turned([(0, 3.0), (.03, 0)], 'tm', (.98, .90, .94), 24), 5.5, .36, -6.9), at_(turned([(0, 2.1), (.03, 0)], 'tm', (.92, .46, .56), 24), 5.7, .39, -6.9)] + [at_(turned([(0, .34), (.03, 0)], 'tm', (.86, .10, .10), 10), 5.7 + 1.5 * cos(k * TAU / 6), .42, -6.9 + 1.5 * sin(k * TAU / 6)) for k in range(6)]
    return out + [at_(col(rbox((0, 0, 0), (10.4, .05, .7), .02, 'tso', 1), (.16, .42, .76)), 5.0, .37, .1)]


def pot():      # flower pot, 6.7 high, with a bush whose flowers have the colour given in the game
    out = [lathe([(0, 0), (0, 3.0), (.2, 3.2), (4.9, 4.05), (5.0, 4.55), (5.2, 4.7), (6.5, 4.8), (6.7, 4.65), (6.7, 4.3), (5.8, 4.2), (5.6, 0)], 'clay', 26, 'y', angle=40).tint(lambda x, y, z: claytint(x, y * 1.6, z)), turned([(5.5, 4.2), (5.85, 0)], 'soil', (.20, .135, .09), 16)]; L = []; g = np.random.default_rng(6); F = []
    for i in range(64):
        z = 1 - 1.05 * (i + .5) / 64; r = math.sqrt(max(0, 1 - z * z)); t = i * 2.39996; n = np.array([r * cos(t), z, r * sin(t)]); c = np.array([0, 7.6, 0]) + n * [4.4, 4.0, 4.4]; k = g.uniform(.75, 1.15)
        L.append(leafdisc((0, 0, 0), g.uniform(1.15, 1.6), 0, 0, (.24 * k, .50 * k, .16 * k), 7, True).moved(align(n + g.normal(size=3) * .22), c))
        if i % 4 == 1 and i < 50: F += [q.moved(align(n), c + n * .55) for q in [lit(floret((0, 0, 0), .95, 'im', (1, 1, 1), 5), .9)]]
    core = ball((0, 7.6, 0), 3.9, 'leafy', 12, 8, (1, .9, 1)).tint(lambda x, y, z: np.tile((.08, .17, .05), (len(x), 1))); fl = join(F); fl.C = np.clip(fl.C, 0, 1); return out + [core, join(L), fl]


def kettle():      # enamel kettle, spout towards +x, base radius 11.5, knob at 18
    red = (.80, .10, .07); f = Field((-12.4, 20.5), (-.2, 19), (-12.4, 12.4), .32); r = np.hypot(f.X, f.Z); body = f.look(fillet(mf([(0, 0), (10.6, 0, .8), (11.6, 1.6, 1.4), (10.6, 8.0, 5), (7.2, 13.6, 3), (5.6, 14.4, .5), (0, 14.4)]), .4), r, f.Y); sp = chain(f, [(8.0, 5.0, 0, 2.7), (12.4, 7.6, 0, 1.9), (15.6, 12.2, 0, 1.45), (17.8, 14.6, 0, 1.35)], .8); d = smin(body, sp, 1.1); d = smax(d, (f.X * .72 + f.Y * .70) - 22.6, .15); d = np.maximum(d, -chain(f, [(14.6, 11.0, 0, .8), (19.6, 16.4, 0, .95)], .1))
    out = [col(solid(f, d, 'tc', 3800, longest=3.2), red), turned([(.5, 11.4), (.9, 11.86), (1.7, 11.90), (2.2, 11.5)], 'tk', STEEL, 44), turned([(14.2, 5.9), (14.7, 5.85), (15.6, 4.4), (16.2, 1.2), (16.3, 0)], 'tc', red, 34), turned([(14.1, 6.1), (14.35, 6.25), (14.6, 6.0)], 'tk', STEEL, 34), turned([(16.1, .7), (16.6, .6), (17.0, 1.25), (17.7, 1.5), (18.4, 1.2), (18.7, 0)], 'tg', (.07, .07, .08), 18)]
    H_ = [(7.9 * cos(a), 12.3 + 10.2 * sin(a), 0) for a in np.linspace(PI * .02, PI * .98, 15)]; out += [rod(H_, .42, 'tk', STEEL, 8), rod(H_[4:11], 1.02, 'tw', (.20, .11, .07), 10)] + [turned([(-1.2, .9), (1.2, .9), (1.3, 0)], 'tk', STEEL, 12, 'z', (s * 7.9, 12.3, 0)) for s in (-1, 1)]
    return out


def hob():      # glass hob with its glowing ring, radius 17
    return [turned([(0, 17), (.35, 17), (.5, 16.7), (.5, 0)], 'tc', (.035, .038, .042), 48), turned([(.36, 17.0), (.42, 17.25), (.1, 17.35)], 'tk', STEEL, 48)] + [lit(rod([(r * cos(a), .52, r * sin(a)) for a in np.arange(40) * TAU / 40], .30, 'tgl', (1, .22, .05), 5, closed=True), 1) for r in (12.4, 13.8, 15.2)]


def sponge():      # washing-up sponge as a raft, 13 x 9, top at 2.7
    f = Field((-6.9, 6.9), (-1.3, 2.4), (-4.9, 4.9), .15); w = 1 - .05 * np.cos(f.X * .5); d = f.box((0, .45, 0), (6.4, 1.55, 4.4), .5); d = smax(d, (np.abs(f.Z) - 4.4 * w), .3); g = np.random.default_rng(9); H_ = np.full(f.shape, 9.); P = []
    for i in range(80): u, v = g.uniform(-1, 1, 2); s = g.uniform(.16, .42); c = ((u * 5.8, v * 1.1 + .4, 4.35), (u * 5.8, v * 1.1 + .4, -4.35), (6.4, v * 1.1 + .4, u * 3.8), (-6.4, v * 1.1 + .4, u * 3.8))[i % 4]; H_ = np.minimum(H_, np.sqrt((f.X - c[0]) ** 2 + (f.Y - c[1]) ** 2 + (f.Z - c[2]) ** 2) - s); P.append((*c, s))
    d = smax(d, -H_, .08); P = np.array(P); tc = lambda x, y, z: lay(np.tile((.98, .80, .16), (len(x), 1)), (.66, .44, .05), step(.10, -.02, np.min(np.linalg.norm(np.stack([x, y, z], 1)[:, None] - P[None, :, :3], axis=2) - P[None, :, 3], 1)))
    h = Field((-6.8, 6.8), (1.7, 3.0), (-4.8, 4.8), .13); s = h.box((0, 2.3, 0), (6.3, .40, 4.3), .25) + .05 * wob(h.X * 3, h.Y, h.Z * 3, 2.); return [solid(f, d, 'tm', 1900, sym=False, longest=1.4).tint(tc), solid(h, s, 'tso', 900, sym=False, longest=1.5).tint(lambda x, y, z: mix((.08, .34, .16), (.16, .50, .26), .5 + .5 * wob(x * 2, y, z * 2, 3.)))]


def cup():      # a cup of tea, radius 3.7, foot at 0, with a tea bag's label over the rim
    out = [turned([(0, 0), (0, 2.1), (.25, 2.2), (.4, 1.95), (.9, 2.4), (2.2, 3.2), (3.9, 3.65), (4.05, 3.7), (4.15, 3.62), (4.05, 3.52), (3.2, 3.3), (3.1, 0)], 'tc', (.97, .96, .92), 36), turned([(3.28, 3.35), (3.30, 0)], 'tc', (.62, .28, .07), 30), two_tone(lathe([(3.35, 3.545), (3.62, 3.61)], 'tc', 36, 'y'), lambda x, y, z: np.sin(np.arctan2(z, x) * 9), (.16, .38, .74), WHITE)]
    out += [rod([(3.3, 3.2, 0), (4.7, 3.4, 0), (5.2, 2.3, 0), (4.2, 1.35, 0), (2.7, 1.3, 0)], .30, 'tc', (.97, .96, .92), 8, round_=.8), rod([(-2.4, 3.3, 1.6), (-3.2, 4.1, 2.0), (-3.4, 3.2, 2.3), (-3.5, 2.2, 2.4)], .06, 'tm', WHITE, 4)]
    return out + [col(rbox((-3.35, 1.6, 2.35), (.12, 1.3, 1.2), .03, 'tm', 1, rot('y', .6)), (.86, .16, .12))]


def jar():      # jam jar, radius 4.2, 9 high without its lid; the jam in the colour given in the game
    cloth = lathe([(8.85, 0), (8.88, 4.25), (9.05, 4.5), (9.4, 4.28), (10.6, 4.24), (10.9, 3.9), (10.95, 0)], 'tm', 40, 'y', angle=30); th = lambda x, z: np.arctan2(z, x)
    cloth = two_tone(cloth, lambda x, y, z: np.where(y > 10.7, np.sin(x * 3.2) * np.sin(z * 3.2), np.sin(th(x, z) * 14) * np.sin((y - 9) * 3.6)), WHITE, (.82, .16, .14))
    out = [lathe([(0, 0), (0, 3.7), (.3, 4.1), (.7, 4.2), (7.4, 4.2), (8.2, 3.9), (8.6, 3.75), (8.9, 3.75), (8.95, 0)], 'ig', 34, 'y'), cloth, rod([(4.32 * cos(a), 9.5, 4.32 * sin(a)) for a in np.arange(28) * TAU / 28], .13, 'tso', (.78, .62, .36), 5, closed=True)]
    A = np.linspace(-.75, .75, 13); lab = two([[(4.235 * sin(a), y, 4.235 * cos(a)) for y in (2.0, 6.4)] for a in A], 'tm', (.97, .94, .84), (0, 0, 0)); lab = [p for p in lab if (p.N.mean((0, 1)) * [0, 0, 1]).sum() > 0]; fr = [col(ball((4.2 * sin(a), 4.4 + b, 4.2 * cos(a)), .55, 'tg', 10, 6, (1, 1, .35)), (.80, .10, .10)) for a, b in ((-.16, .3), (.16, .3), (0, -.45))]
    return out + lab + fr + [col(rbox((4.27 * sin(a), 2.75, 4.27 * cos(a)), (.5, .18, .06), .02, 'tm', 1, rot('y', a)), (.35, .25, .2)) for a in np.linspace(-.45, .45, 7)]


def bottle():      # washing-up liquid, 22 high, flat, label to both sides
    f = Field((-5.8, 5.8), (-.1, 20.2), (-3.8, 3.8), .2); w = np.interp(f.Y, [0, .6, 5, 9.5, 14, 17, 18.6, 20.2], [4.6, 5.2, 5.3, 4.35, 5.1, 3.9, 1.9, 1.7]); t = np.interp(f.Y, [0, .6, 5, 14, 17, 18.6, 20.2], [2.7, 3.2, 3.3, 3.2, 2.7, 1.8, 1.7]); d = (np.sqrt((f.X / w) ** 2 + (f.Z / t) ** 2) - 1) * np.minimum(w, t); d = smax(smax(d, -f.Y, .3), f.Y - 18.9, .15)
    green = (.10, .62, .24); p = col(solid(f, d, 'tg', 1900, longest=2.6), green); p = area(p, [lambda x, y, z: 3.6 - np.abs(y - 6.0), lambda x, y, z: 1.0 - (x / 5.0) ** 2 - .0 * y], WHITE); p = area(p, [lambda x, y, z: 1.15 - np.abs(y - 3.6), lambda x, y, z: 1.0 - (x / 5.0) ** 2], (.98, .78, .10))
    out = [p, turned([(18.5, 1.95), (18.8, 2.1), (20.0, 2.0), (20.4, 1.2), (21.6, 1.05), (21.8, .8), (22.0, 0)], 'tg', (.98, .98, .96), 20)]
    for s in (-1, 1): M = rot('y', 0 if s > 0 else PI); out += [q.moved(M) for q in (flatword('QUACK', 2.5, .16, 'tg', (.08, .34, .70), 6.6).moved(t=(0, 7.2, 3.16)),)]
    return out


def bowl():      # bowl of peas, radius 13, rim at 6
    out = [turned([(0, 0), (0, 7), (.5, 7.4), (.7, 6.6), (1.6, 9.6), (3.6, 12.1), (5.7, 13.0), (6.05, 12.9), (5.9, 12.5), (3.8, 11.5), (2.8, 9.5), (2.6, 0)], 'tc', (.90, .94, .97), 48), two_tone(lathe([(4.5, 12.60), (5.35, 12.93)], 'tc', 64, 'y'), lambda x, y, z: np.sin(np.arctan2(z, x) * 16), (.14, .36, .72), (.92, .95, .97))]; g = np.random.default_rng(2); P = []
    for i in range(118): r = 10.6 * math.sqrt((i + .5) / 118); a = i * 2.39996; P.append((r * cos(a) + g.uniform(-.2, .2), 5.1 + 1.7 * (1 - (r / 11) ** 2) + g.uniform(-.22, .22), r * sin(a) + g.uniform(-.2, .2)))
    k = [g.uniform(.82, 1.12) for _ in P]; return out + [turned([(4.2, 11.6), (5.6, 5.0), (5.9, 0)], 'tm', (.16, .34, .07), 24)] + [lit(join([col(ball(p, 1.02, 'tp', 8, 4, lo=-.3), (.36 * q, .64 * q, .16 * q)) for p, q in zip(P, k)]), .55)]


def knife():      # chef's knife along x: handle at -x, tip at 19
    f = Field((-3.6, 19.4), (-.1, .7), (-3.4, 3.0), .1); P = fillet([(-3.2, -1.5, .3), (4, -1.7, 3), (12, -.9, 6), (19, 1.9, .15), (10, 2.5, 8), (-3.2, 2.6, .3)], .2); d = smax(f.plan(P), np.abs(f.Y - .32) - (.05 + .13 * np.clip((2.6 - f.Z) / 3.4, 0, 1)), .06)
    b = solid(f, d, 'tk', 900, sym=False, longest=2.4); b.C = None; b = col(b, (.90, .92, .94)); out = [area(b, [lambda x, y, z: z - (1.55 - .0 * x) - .10 * np.clip(x - 8, 0, 9) ** 1.05 * .4], (.72, .74, .77)), col(rbox((-3.7, .45, .2), (1.1, 1.1, 3.4), .2, 'tk', 2), STEEL)]
    h = Field((-17.2, -3.6), (-.1, 1.9), (-2.3, 2.3), .12); q = h.plan([(-4.0, -1.5, .3), (-9, -1.15, 3), (-14.5, -1.4, 2), (-16.8, -1.9, .8), (-16.6, 1.5, 1.4), (-10, 1.25, 4), (-4.0, 1.7, .3)]); out.append(col(solid(h, smax(q, np.abs(h.Y - .85) - .82, .45), 'tw', 700, sym=False, longest=2.4), (.17, .10, .07)))
    return out + [turned([(1.55, .42), (1.72, .40), (1.75, 0)], 'tk', (.96, .76, .34), 12, c0=(x, 0, -.0)) for x in (-6, -10, -14)]


def carrot():      # lying along x, tip at 7.5, green at -7.5, radius 2.2
    f = Field((-8.0, 8.4), (-.1, 4.4), (-2.6, 2.6), .11); u = np.clip((f.X + 7.5) / 15.2, 0, 1); R = 2.15 * (1 - u) ** .55 * (.98 + .04 * np.sin(f.X * 2.7) + .03 * np.sin(f.X * 6.1 + 1)) + .10; y0 = R * .98 + .02; d = np.sqrt((f.Y - y0) ** 2 + f.Z ** 2) - R; d = smax(d, -7.5 - f.X, .7) * .85
    out = [solid(f, d, 'tp', 1300, sym=False, longest=1.6).tint(lambda x, y, z: lay(mix((.96, .43, .06), (.99, .56, .12), .5 + .5 * wob(x, y, z, .8)), (.74, .28, .03), .55 * step(.55, .95, np.sin(x * 2.7 + 1.2 * np.sin(np.arctan2(y - 1.8, z))))))]; g = np.random.default_rng(3); L = []
    for i in range(26): a = i * 2.4; L.append(strap((0, 0, 0), a, g.uniform(3.4, 6.4), .30, g.uniform(.12, .6), g.uniform(.1, 1.0), [(.28, .56, .16), (.38, .66, .22), (.22, .46, .12)][i % 3], n=4))
    return out + [join(L).moved(rot('z', PI / 2 - .12), (-7.1, 2.1, 0))]


def pea(): return [col(ball((0, 1, 0), 1, 'tp', 14, 9), (.42, .74, .20)), col(ball((.0, 1.93, .12), .13, 'tm', 6, 3, (1.6, .5, 1)), (.28, .52, .12))]
def sugar():
    f = Field((-1.95, 1.95), (-.1, 3.6), (-1.95, 1.95), .075); d = f.box((0, 1.7, 0), (1.7, 1.7, 1.7), .22) + .035 * wob(f.X * 5, f.Y * 5, f.Z * 5, 1.6); return [col(solid(f, d, 'ice', 800, sym=False, longest=1.2), (.97, .97, .96))]
MAT.update(ice=((1, 1, 1), .7, 0, 0, 31))
def cork(): return [turned([(-1.35, 0), (-1.35, 1.0), (-1.2, 1.14), (1.2, 1.32), (1.35, 1.2), (1.35, 0)], 'tco', (.80, .58, .36), 20, 'z', (0, .3, 0))]
def duckling(): return at(bathroom.duck(), 0, 0, 0, 0, .82)


def plate():      # dinner plate, radius 11.6
    return [turned([(0, 0), (0, 5.8), (.35, 6.2), (.5, 6.8), (1.4, 9), (2.3, 11.4), (2.55, 11.6), (2.6, 11.4), (1.75, 9), (1.0, 7), (.75, 6.2), (.7, 0)], 'tc', (.96, .95, .90), 48), two_tone(lathe([(1.92, 9.4), (2.50, 11.1)], 'tc', 72, 'y'), lambda x, y, z: np.sin(np.arctan2(z, x) * 18) - 2.2 * (np.hypot(x, z) - 10.2), (.15, .36, .70), (.96, .95, .90))]


def fork():      # along x, tines at +x, 20 long
    f = Field((-10.4, 10.4), (-.5, 1.4), (-1.6, 1.6), .07); u = np.clip((f.X + 10) / 12, 0, 1); hw = .75 - .45 * np.sin(u * PI * .5); yc = .2 + .5 * np.sin(np.clip((f.X + 2) / 12, 0, 1) * PI); h = smax(np.abs(f.Z) - np.where(f.X < 2.4, hw, np.interp(f.X, [2.4, 4.4, 9], [.32, 1.25, 1.2])), np.abs(f.Y - yc) - .13, .12); h = smax(h, np.abs(f.X) - 10.1, .4); sl = np.abs((f.Z + 1.32) % .66 - .33) - .13; h = smax(h, -np.maximum(np.abs(np.abs(f.Z) - .0) % .7 - .15, 5.4 - f.X), .05)
    return [col(solid(f, h, 'tk', 1300, longest=2), STEEL)]


def kitchenspoon(): return at(breakfast.spoon(), -4.5)


PROPS = dict(spoon=spoon, cookbook=cookbook, pot=pot, kettle=kettle, hob=hob, sponge=sponge, cup=cup, jar=jar, bottle=bottle, bowl=bowl, knife=knife, carrot=carrot, pea=pea, sugar=sugar, cork=cork, duckling=duckling, plate=plate, fork=fork, tspoon=kitchenspoon)
