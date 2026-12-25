"""Barbara's Gallery: red-ore mine of the Minett on Saint Barbara's Day. Pit timber, rock, ore tubs and their track, headframe, blast furnaces, the saint in her grotto, miners and their houses. In table units (about 1 cm)."""
from xmas import *
import viichten as V, grund
from viichten import winl, lwin, at, capped, starflat, roofsnow, outward, finial
from grund import cottage
from toybox import extr, cap, chain
MAT.update(oreb=((.56, .22, .12), .92, 0, 0, 26), rockp=((1, 1, 1), .92, 0, 0, 25), slagb=((.30, .28, .30), .85, 0, 0, 26), logb=((.44, .29, .17), .88, 0, 0, 36), logh=((.46, .31, .18), .88, 0, 0, 35), cutb=((.80, .60, .36), .85, 0, 0, 0), ironb=((.17, .17, .19), .5, .55, 0, 0), steelb=((.36, .43, .50), .48, .35, .1, 0), rustb=((.43, .19, .10), .75, .25, 0, 0), railb=((.62, .64, .68), .28, .85, 0, 0),
           tubb=((.50, .17, .11), .55, .3, .1, 0), brassb=((.86, .62, .25), .30, .8, .2, 0), warmb=((1, .68, .30), .55, 0, 0, 20), hotb=((1, .36, .06), .95, 0, 0, 20), blackb=((.05, .04, .04), .95, 0, 0, 0), whiteb=((.94, .93, .90), .5, 0, .3, 0), redb=((.80, .10, .10), .5, 0, .3, 0), brickb=((.58, .25, .17), .9, 0, 0, 27), stoneb=((.62, .56, .48), .9, 0, 0, 26), blueb=((.12, .20, .50), .8, 0, 0, 0), gownb=((.95, .92, .84), .6, 0, .15, 0), cloakb=((.74, .07, .13), .5, 0, .25, 0), skinb=((.90, .68, .54), .55, 0, .1, 0), hairb=((.38, .22, .11), .6, 0, .1, 0), coati=((1, 1, 1), .75, 0, 0, 1), helmb=((.93, .70, .16), .35, 0, .5, 0), yellb=((.95, .74, .16), .55, 0, .2, 0), ballast=((.24, .15, .13), .95, 0, 0, 29), furb=((.44, .30, .25), .6, .35, 0, 0), houseb=((1, 1, 1), .9, 0, 0, 22), palmb=((.20, .46, .20), .6, 0, .1, 0))
I3 = np.eye(3); SNOW = (.95, .97, 1.); q3 = lambda p, c, l=.6: lit(col(p, c), l)


def snowl(x, y, z, a, h, b, n=12):      # a little drift of snow with an uneven rim, half axes a and b
    q = x * 3.1 + z * 1.7 + y; r = lambda t: 1 + .20 * sin(2 * t + q) + .13 * sin(3 * t + 2.3 * q) + .09 * sin(5 * t + q); G = [[(x + a * k * r(t) * cos(t), y + h * e * (1 + .18 * sin(4 * t + q)), z + b * k * r(t) * sin(t)) for t in np.linspace(0, TAU, n + 1)] for k, e in ((1.06, -.15), (.94, .55), (.62, .95), (0, 1.02))]; return lit(outward(G, 'snow', y - 1, 60), .7)



def strut(p, q, w, mat, d=None, c=None, l=.45):      # bar between two points, w x d
    p, q = np.array(p, float), np.array(q, float); u = q - p; L = np.linalg.norm(u); u /= L; v = np.cross((0, 0, 1.) if abs(u[2]) < .9 else (1., 0, 0), u); v /= np.linalg.norm(v); M = np.stack([u, v, np.cross(u, v)], 1); b = bx((0, 0, 0), (L, w, d or w), mat).moved(M, (p + q) / 2)
    return lit(b if c is None else col(b, c), l)


def rocky(seed, size, tris, mat, strata=.030, cuts=17, hard=15, base=None, step_=.075):      # split rock, radii `size`, middle at the origin
    rg = np.random.default_rng(seed); s = np.array(size, float); f = Field((-s[0] * 1.12, s[0] * 1.12), ((base if base is not None else -s[1] * 1.12), s[1] * 1.12), (-s[2] * 1.12, s[2] * 1.12), s.max() * step_); x, y, z = f.X / s[0], f.Y / s[1], f.Z / s[2]; d = np.sqrt(x * x + y * y + z * z) - 1.05
    for i in range(cuts): n = rg.normal(size=3); n /= np.linalg.norm(n); d = np.maximum(d, n[0] * x + n[1] * y + n[2] * z - rg.uniform(.50, .80))
    d = d + strata * np.sin(y * 13 + 2 * x + seed) + .02 * wob(x * 5, y * 5, z * 5 + seed, 1.); d = d * s.min()
    if base is not None: d = np.maximum(d, base - f.Y)
    return solid(f, d, mat, tris, sym=False, longest=None, hard=hard)


def crag(i):      # rock beside the gallery, radius about 1, stands in the ground, colour from the instance; a little snow
    p = rocky(20 + i, ((1.05, .95, .85), (.85, 1.2, .8), (1.2, .8, 1.0))[i], 200, 'rockp', base=-.35); p.tint(lambda x, y, z: grey(.70 + .34 * step(-.3, .8, y) + .16 * np.sin(y * 12 + 3 * x))); return [lit(p, .3)]


def stone(i): return [lit(rocky(40 + i, ((1, .72, .85), (.8, .8, .9), (1.1, .6, .75), (.8, .66, 1.1))[i], 46, 'rockp', 0., 7, 30, None, .11).tint(lambda x, y, z: grey(.78 + .26 * step(-.5, .6, y))), .35)]
def ore(): return [lit(rocky(61, (1, .92, .96), 240, 'oreb', .02, 13, 22).tint(lambda x, y, z: np.array(MAT['oreb'][0])[None] * (1.05 + .35 * np.sin(y * 9 + 3 * x) * .5)[:, None]), .5)]


# ------------------------------------------------------------------ the gallery: frames of pit timber across the road
def post():      # prop at the roadside, 9.2 high
    out = [lit(tube([(0, -.1, 0), (.06, 3, .04), (-.05, 6.2, .02), (0, 9.2, 0)], [.76, .70, .67, .64], 'logb', 9).tint(lambda x, y, z: np.array(MAT['logb'][0])[None] * (.72 + .36 * step(0, 3, y))[:, None]), .4), lathe([(9.15, .62), (9.2, .60), (9.21, 0)], 'cutb', 9, 'y'), lathe([(1.0, .76), (1.02, .82), (1.32, .81), (1.34, .74)], 'ironb', 9, 'y')]
    return out + [ball((.62, 5.0, .22), .16, 'cutb', 6, 3), ball((-.5, 3.4, .45), .15, 'cutb', 6, 3)] + [lit(col(rocky(70 + k, (.55, .42, .5), 34, 'oreb', 0, 7, 30, None, .12).moved(t=(.95 * cos(a), .22, .95 * sin(a))), (.42, .18, .11)), .4) for k, a in enumerate((.4, 3.4))]


def beam():      # cap piece on two props, along X, its middle at the origin; 20.2 long, props at x = -8.9 and 8.9; boards and snow over the props
    L = 10.1; out = [lit(tube([(-L, 0, 0), (-4, .05, .03), (3, -.04, -.02), (L, 0, 0)], [.70, .66, .65, .68], 'logh', 10, caps=False), .45)] + [disc(.66, .06, 'cutb', 10, 'x', (s * (L - .02), 0, 0)) for s in (-1, 1)]
    for s in (-1, 1):
        out += [lit(tube([(s * 8.7, -3.3, 0), (s * 6.0, -.35, 0)], .34, 'logh', 7), .45), strut((s * 9.4, -1.3, .66), (s * 8.4, .3, .66), .16, 'ironb', .08), strut((s * 9.4, -1.3, -.66), (s * 8.4, .3, -.66), .16, 'ironb', .08)]
        for k, (x, a, l) in enumerate(((7.0, .05, 5.6), (8.15, -.04, 6.6), (9.3, .03, 6.0))): out.append(lit(col(bx((0, 0, 0), (l, .26, 1.02), 'timber'), np.array(MAT['timber'][0]) * (.62 + .14 * k)).moved(rot('y', PI / 2 + a), (s * x, .82, .2 * (k - 1))), .5))
        out += [snowl(s * 8.4, .92, 1.1, 1.3, .32, 1.2), snowl(s * 7.4, .90, -1.4, .9, .26, 1.0)]
    return out + [snowl(0, .55, 0, 2.6, .22, .42), snowl(-4.6, .55, 0, 1.4, .18, .38)]


def pitlamp():      # miner's safety lamp under the beam: hook at y = 8.9, bottom at 5.6
    rg = [(.62 * cos(a), .62 * sin(a)) for a in np.arange(5) * TAU / 5]
    return [lathe([(5.6, .50), (5.62, .78), (6.2, .80), (6.28, .70), (6.42, .70), (6.42, .5)], 'brassb', 14, 'y'), lit(lathe([(6.42, .50), (6.6, .56), (7.2, .56), (7.36, .50)], 'warmb', 12, 'y'), 1), lathe([(7.36, .5), (7.38, .74), (7.52, .74), (7.56, .56), (8.2, .46), (8.24, .52), (8.36, .50), (8.44, .2), (8.46, 0)], 'ironb', 14, 'y'), tube([(-.16, 8.44, 0), (-.18, 8.75, 0), (0, 8.95, 0), (.18, 8.75, 0), (.16, 8.44, 0)], .06, 'brassb', 5)] + [tube([(x, 6.25, z), (x, 7.45, z)], .055, 'brassb', 4) for x, z in rg]


# ------------------------------------------------------------------ the track, 5.4 wide, along Z, rails at x = -1.5 and 1.5, their top at y = .5
def track(L, road):      # road: where the middle of the race road crosses
    f = 9; Z = np.linspace(-L / 2, L / 2, int(L / 1.6)); e = lambda z, s: s * (3.3 + .22 * sin(z * .7 + s) + .12 * sin(z * 1.7)); out = [lit(sheet([[(e(z, -1) * (1 - 2 * k / 3), .05, z) for k in range(4)] for z in Z], 'ballast', up=(0, 1, 0)), .8)]
    for i in range(int(L / 3.2) + 1): z = -L / 2 + .9 + i * 3.2; out += [lit(col(rbox((.12 * sin(i * 5), .15, z), (5.4, .30, 1.0), .05, 'timber'), np.array(MAT['timber'][0]) * (.50 + .16 * ((i * 7) % 5) / 4)), .5)] + [bx((s * 1.5 + e_ * .36, .34, z), (.22, .10, .42), 'ironb', skip=('-y',)) for s in (-1, 1) for e_ in (-1, 1)]
    for s in (-1, 1): out += [lit(bx((s * 1.5, .22, 0), (.52, .14, L), 'rustb'), .5), lit(bx((s * 1.5, .34, 0), (.16, .16, L), 'rustb'), .4), lit(bx((s * 1.5, .455, 0), (.34, .11, L), 'railb'), .7)] + [bx((s * 1.5 + s * .16, .36, z), (.12, .16, 1.9), 'ironb') for z in np.arange(-L / 2 + 11, L / 2 - 4, 16)]
    for x, w in ((-.62, 1.1), (.62, 1.1), (-2.55, 1.1), (2.55, 1.1)): out.append(lit(col(rbox((x, .30, road), (w, .22, 16.4), .04, 'timber', M=I3), np.array(MAT['timber'][0]) * (.78 + .1 * sin(x * 9))), .6))
    return out


def tubm():      # ore tub: steel box on a frame, along Z, 6.4 long, rail at y = 0 (its wheels are separate: axles at z = -1.9 and 1.9, y = .85)
    frame = [bx((s * 1.0, 1.35, 0), (.36, .55, 6.3), 'ironb') for s in (-1, 1)] + [bx((0, 1.35, z), (3.4, .5, .36), 'ironb') for z in (-3.0, 0, 3.0)]
    f = Field((-2.7, 2.7), (1.5, 5.2), (-3.3, 3.3), .10); w = 1.72 + .62 * step(1.8, 4.6, f.Y); l = 2.62 + .30 * step(1.8, 4.6, f.Y); o = smax(np.abs(f.X) - w, smax(np.abs(f.Z) - l, np.maximum(1.75 - f.Y, f.Y - 4.7), .12), .22); i = smax(np.abs(f.X) - w + .2, smax(np.abs(f.Z) - l + .2, 3.4 - f.Y, .12), .2)
    body = solid(f, np.maximum(o, -i), 'tubb', 420, longest=3, hard=35).tint(lambda x, y, z: mix((.34, .13, .09), (.56, .19, .12), step(1.6, 3.6, y + .5 * wob(x * 2, y * 2, z * 2, 1.)))); out = [lit(body, .5)] + frame
    for s in (-1, 1):
        out += [strut((s * 1.80, 1.8, z), (s * 2.40, 4.65, z), .30, 'ironb', .12) for z in (-1.9, 0, 1.9)] + [strut((x, 1.8, s * 2.70), (x * 1.3, 4.65, s * 2.98), .30, 'ironb', .12) for x in (-1.1, 1.1)] + [strut((s * 2.42, 4.72, -3.0), (s * 2.42, 4.72, 3.0), .26, 'rustb', .26), strut((-2.42, 4.72, s * 3.0), (2.42, 4.72, s * 3.0), .26, 'rustb', .26)]
        out += [tube([(0, 1.3, s * 3.0), (0, 1.3, s * 3.45)], .20, 'ironb', 6), tube([(-.2, 1.25, s * 3.45), (0, 1.0, s * 3.8), (.2, 1.25, s * 3.45)], .07, 'railb', 4), lit(text('ARBED', .82, 'whiteb', None, 2.7).moved(rot('x', -.10) if s > 0 else rot('y', PI) @ rot('x', -.10), (0, 3.4, s * 2.93)), .9)]
    chunk = rocky(61, (1, .92, .96), 90, 'oreb', .02, 13, 22).tint(lambda x, y, z: np.array(MAT['oreb'][0])[None] * (1.05 + .18 * np.sin(y * 9 + 3 * x))[:, None])
    g = Field((-2.4, 2.4), (3.4, 6.6), (-3.0, 3.0), .17); h = 5.75 - .20 * (g.X / 1.0) ** 2 - .13 * (g.Z / 1.0) ** 2; k = np.maximum((g.Y - h) * .8 + .26 * wob(g.X * 2.1, g.Y * 2.1, g.Z * 2.1, 1.) + .14 * wob(g.X * 4.6, g.Y * 4.6, g.Z * 4.6, 1.), np.maximum(np.maximum(np.abs(g.X) - 2.15, np.abs(g.Z) - 2.75), 3.6 - g.Y)); k = k.astype(float)
    out.append(lit(solid(g, k, 'oreb', 300, sym=False, longest=None, hard=24).tint(lambda x, y, z: np.array(MAT['oreb'][0])[None] * (.86 + .5 * wob(x * 2, y, z * 2, 1.))[:, None]), .4))
    return out + [lit(chunk.moved(I3 * r @ rot('y', a), (x, y, z)), .5) for x, y, z, r, a in ((-.9, 5.6, -1.3, .75, 0), (.8, 5.6, .4, .85, 1.2), (-.3, 5.7, 1.6, .70, 2.2), (1.0, 5.3, -1.9, .60, 3.0))]


def axle(): return [q for s in (-1, 1) for q in (lathe([(-.30, .30), (-.30, .72), (-.24, .84), (.10, .84), (.12, .98), (.24, .98), (.26, .34)] if s < 0 else [(-.26, .34), (-.24, .98), (-.12, .98), (-.10, .84), (.24, .84), (.30, .72), (.30, .30)], 'railb', 12, 'x', (s * 1.5, 0, 0), angle=30), disc(.72, .10, 'ironb', 12, 'x', (s * 1.79, 0, 0)), *[strut((s * 1.86, .25 * cos(a), .25 * sin(a)), (s * 1.86, .66 * cos(a), .66 * sin(a)), .13, 'railb', .08) for a in np.arange(4) * TAU / 4])] + [tube([(-1.9, 0, 0), (1.9, 0, 0)], .17, 'ironb', 6)]      # turns about X


def bunker():      # loading bunker for the tubs: timber tower 9 x 7, 10 high, front +Z; its chute and roofed bay stand over the track up to z = 10
    T = np.array(MAT['timber'][0]); brd = lambda c, s, k=1.: lit(col(rbox(c, s, .05, 'timber'), T * k), .5); out = [lit(bx((0, 4.4, 0), (8.6, 8.8, 6.6), 'blackb', skip=('-y',)).tint(lambda x, y, z: np.tile((.10, .07, .05), (len(x), 1))), .4)]
    for i in range(8):
        y = .6 + i * 1.12; k = .72 + .26 * ((i * 5) % 7) / 6; out += [brd((s * 4.4, y, 0), (.24, 1.06, 6.9), k) for s in (-1, 1)] + [brd((0, y, -3.4), (9.0, 1.06, .24), k * .95)] + ([brd((0, y, 3.4), (9.0, 1.06, .24), k)] if y > 6.6 else [brd((s * 3.85, y, 3.4), (1.3, 1.06, .24), k) for s in (-1, 1)])
    out += [lit(tube([(x, 0, z), (x, 9.2, z)], .42, 'logb', 7), .4) for x in (-4.5, 4.5) for z in (-3.5, 3.5)] + [strut((s * 4.62, .8, -3.2), (s * 4.62, 8.6, 3.2), .4, 'timberd', .25) for s in (-1, 1)]
    # the hopper full of ore on top, half under a snowy roof
    out += [brd((0, 9.4, s * 3.5), (10, .9, .3), .8) for s in (-1, 1)] + [brd((s * 4.9, 9.4, 0), (.3, .9, 7), .8) for s in (-1, 1)]
    g = Field((-4.8, 4.8), (8.4, 12.2), (-3.4, 3.4), .26); h = 11.5 - .10 * g.X ** 2 - .16 * g.Z ** 2; out.append(lit(solid(g, np.maximum(np.maximum((g.Y - h) * .8 + .34 * wob(g.X * 1.7, g.Y * 1.7, g.Z * 1.7, 1.) + .16 * wob(g.X * 3.9, g.Y * 3.9, g.Z * 3.9, 1.), 8.6 - g.Y), np.maximum(np.abs(g.X) - 4.7, np.abs(g.Z) - 3.3)), 'oreb', 560, sym=False, longest=None, hard=24), .5)); out += [snowl(-2.2, 10.7, .8, 1.9, .42, 1.3), snowl(1.9, 10.8, -1.1, 1.5, .4, 1.2)]
    # steel chute and the bay
    M = rot('x', .55); out += [lit(bx((0, 0, 0), (3.6, .2, 4.4), 'rustb', M), .5).moved(t=(0, 7.55, 4.9))] + [lit(bx((s * 1.8, .4, 0), (.2, 1.0, 4.4), 'rustb').moved(M, (0, 7.55, 4.9)), .5) for s in (-1, 1)]
    for s in (-1, 1): out += [lit(tube([(s * 3.9, 0, z), (s * 3.9, 8.6, z)], .38, 'logb', 7), .4) for z in (6.4, 9.6)] + [brd((s * 3.9, 1.0 + i * 1.15, 6.6), (.2, 1.08, 6.2), .70 + .2 * ((i * 3) % 5) / 4) for i in range(6)] + [strut((s * 3.9, 6.4, 9.6), (s * 1.9, 8.4, 9.6), .36, 'timberd', .3)]
    out += [brd((0, 8.5, 9.6), (9.0, .55, .5), .9)] + [brd((x, 8.95, 7.1), (1.42, .2, 6.6), .7 + .1 * (i % 3)) for i, x in enumerate(np.arange(-3.6, 3.7, 1.44))]
    f = Field((-4.9, 4.9), (8.8, 10.4), (3.4, 11.0), .20); d = smax(np.maximum(np.abs(f.X) - 4.35 - .16 * np.sin(f.Z * 2), np.maximum(3.9 - f.Z, f.Z - 10.35 - .22 * np.sin(f.X * 1.9))), np.maximum(9.02 - f.Y, f.Y - 9.70 - .14 * wob(f.X, 0 * f.Y, f.Z, 1.)), .35); out.append(lit(solid(f, d, 'snow', 420, sym=False, longest=3, hard=60).tint(lambda x, y, z: mix((.84, .90, .98), (.99, 1, 1), step(9.0, 9.6, y))), .6))
    return out + [lit(col(bx((0, 6.9, 9.92), (5.0, 1.25, .2), 'whiteb'), (.14, .11, .10)), .8), lit(text('GRUBE BARBARA', .78, 'yellb', None, 4.5).moved(t=(0, 6.9, 10.04)), 1), lit(ball((3.0, 7.5, 10.1), .34, 'warmb', 8, 5), 1), lathe([(7.8, .5), (8.1, .16)], 'ironb', 8, 'y', (3.0, 0, 10.1))]


def mouth():      # where the tubs go: a walled tunnel mouth in a mound, 7.6 deep round the origin, open towards +Z
    f = Field((-6.4, 6.4), (-.3, 10.2), (-4.2, 4.2), .22); m = (np.sqrt((f.X / 6.0) ** 2 + (np.maximum(f.Y, 0) / 9.6) ** 2 + (np.minimum(f.Z - 1.2, 0) / 8.6) ** 2) - 1) * 4.4 + .32 * wob(f.X, f.Y * 1.4, f.Z, 1.) + .12 * wob(f.X * 2.7, f.Y * 3, f.Z * 2.7, 1.); m = np.maximum(m, np.maximum(f.Z - 3.2, -3.9 - f.Z)); hole = np.maximum(np.where(f.Y < 4.2, np.abs(f.X) - 3.2, np.sqrt(f.X ** 2 + ((f.Y - 4.2) * 1.05) ** 2) - 3.2), -2.9 - f.Z)
    p = cut_base(solid(f, np.maximum(m, -hole), 'oreb', 1500, sym=False, longest=None, hard=32), -.15); r_ = lambda x, y, z: step(.06, -.02, np.maximum(np.where(y < 4.2, np.abs(x) - 3.2, np.sqrt(x ** 2 + ((y - 4.2) * 1.05) ** 2) - 3.2), -2.95 - z) - .12)
    p.tint(lambda x, y, z: np.array(MAT['oreb'][0])[None] * (.74 + .30 * step(0, 6, y) + .14 * np.sin(y * 3 + x))[:, None] * (1 - .86 * r_(x, y, z) * step(3.4, 1.4, z))[:, None]); out = [lit(capped(p, .62), .35)]
    A = [((3.55) * cos(a), 4.2 + 3.55 * sin(a), a) for a in np.linspace(0, PI, 12)]
    out += [lit(col(rbox((0, 0, 0), (.95, .92, 1.0), .08, 'stoneb'), np.array(MAT['stoneb'][0]) * (.86 + .22 * ((i * 5) % 4) / 3)).moved(rot('z', a), (x, y, 3.0)), .6) for i, (x, y, a) in enumerate(A)] + [lit(col(rbox((s * 3.62, .5 + i * .98, 3.0), (1.05 if i % 2 else 1.3, .92, 1.0), .08, 'stoneb'), np.array(MAT['stoneb'][0]) * (.86 + .22 * ((i * 3) % 4) / 3)), .6) for s in (-1, 1) for i in range(4)]
    return out + [lit(rbox((0, 8.15, 3.05), (.9, 1.3, 1.2), .1, 'stoneb'), .7), lit(ball((0, 7.0, 3.8), .36, 'warmb', 8, 5), 1), lathe([(7.3, .5), (7.6, .16)], 'ironb', 8, 'y', (0, 0, 3.8))]


def crossing():      # post with a St Andrew's cross; the lamp at (0, 7.4, 0) is lit by the game, radius .6
    out = [lathe([(0, .62), (.25, .62), (.3, .30), (6.4, .24), (6.45, .5), (6.7, .55)], 'whiteb', 10, 'y')] + [lit(col(lathe([(y, .315), (y + 1.0, .30)], 'redb', 10, 'y'), (.80, .10, .10)), .6) for y in (1.0, 3.0)] + [lathe([(6.7, .55), (6.72, .30)], 'ironb', 10, 'y'), lathe([(-.30, .92), (-.32, .30), (-.42, 0)][::-1], 'ironb', 14, 'z', (0, 7.4, -.1)), lathe([(-.30, .92), (.30, .92), (.30, .80), (-.30, .80)], 'ironb', 14, 'z', (0, 7.4, -.1))]
    for s in (-1, 1): M = rot('z', s * .62); out += [lit(rbox((0, 0, 0), (3.7, .56, .12), .04, 'whiteb').moved(M, (0, 5.1, .30 + .06 * s)), .8)] + [lit(bx((e * 1.42, 0, .03), (.84, .57, .10), 'redb').moved(M, (0, 5.1, .30 + .06 * s)), .8) for e in (-1, 1)]
    return out + [snowl(0, 0, 0, 1.0, .3, .9)]


# ------------------------------------------------------------------ quarry face, charge, ramp of slag
def face():      # 46 along X, the wall towards -Z from z = 1.5, going back to z = 12.5, up to 11 high in three benches
    f = Field((-24, 24), (-.4, 13), (0, 14.5), .36); X, Y, Z = f.X, f.Y, f.Z; w = wob(X * .42, 0 * Y, Z * .3, 1.); e = step(24, 15.5, np.abs(X) + 1.6 * wob(X * .3, 0 * Y, Z * .5, 1.)); z = Z - .9 * w - 1.1 * np.abs(np.sin(X * .62)) * step(0, 4, Y); H = (3.4 * step(1.7, 2.3, z) + 3.7 * step(4.6, 5.1, z) + 3.4 * step(7.9, 8.4, z) + .5 * w) * e * step(13.6, 11.6, Z) - .9 * (1 - e * step(14.2, 12.8, Z) * step(1.2, 1.7, z))
    d = (Y - H) * .62; g = Y * .30; d = np.maximum(d + .10 * np.sin(Y * 3.6 + .6 * w) + .24 * wob(X * 1.1, Y * .5, Z * 1.1, 1.) * step(.2, 1.4, Y) + .16 * wob(X * 2.6, Y * 2.1, Z * 2.6, 1.) * step(.2, 1., Y), -.3 - Y); scree = (Y - (1.7 + .3 * wob(X * 2, 0 * Y, Z * 2, 1.)) * step(26, 19, np.abs(X)) * step(.3, 1.8, Z) * step(5.0, 2.4, Z) + .7) * .8; d = np.minimum(d, np.maximum(scree, -.3 - Y))
    ob = np.array(MAT['oreb'][0]); band = lambda y, x: .5 + .5 * np.sin(y * 1.9 + .35 * np.sin(x * .25)); p = cut_base(solid(f, d, 'oreb', 3000, sym=False, longest=6, hard=30), -.1).tint(lambda x, y, z_: mix(ob * .66, ob * 1.34, band(y, x)) * (.84 + .22 * wob(x * .8, y * 2, z_ * .8, 1.))[:, None]); n_ = p.N.mean(1); n_ /= np.linalg.norm(n_, axis=1)[:, None] + 1e-9; p.C[(n_[:, 1] > .84) & (p.V[p.F].mean(1)[:, 1] > 2.2)] = SNOW; out = [lit(p, .35)]; rg = np.random.default_rng(4); out += [lit(rocky(80 + i, (s, s * .8, s * .9), 70, 'oreb', .02, 8, 28, None, .12).moved(rot('y', i), (x, s * .45, z_)), .4) for i, (x, z_, s) in enumerate([(-17, 1.4, 1.2), (-11.5, .8, .8), (-7, 1.5, 1.3), (6.5, 1.2, 1.1), (11, .7, .75), (15.5, 1.6, 1.4), (19.5, 3.5, 1.1), (-20.5, 4, 1.2)])]
    # drill holes with a stick of dynamite in each, wired together
    H = [(-4.4, 2.55), (-2.2, 2.75), (0, 2.6), (2.2, 2.8), (4.4, 2.6)]; out += [p_ for x, y in H for p_ in (lit(tube([(x, y, .55), (x, y, 2.4)], .24, 'redb', 7), .8), lit(disc(.25, .05, 'cutb', 7, 'z', (x, y, .53)), .9))] + [lit(tube([(x, y - (.0 if i % 2 == 0 else .55), .45) for i, (x, y) in enumerate(sorted([*H, *[((a[0] + b[0]) / 2, 2.6) for a, b in zip(H, H[1:])]]))], .06, 'yellb', 4), .9)]
    return out


def charge():      # bundle of dynamite and the post with the warning lamp (radius .8 at y = 5.2, from the game)
    out = [p for i, (x, z) in enumerate([(0, 0)] + [(.72 * cos(a), .72 * sin(a)) for a in np.arange(6) * PI / 3]) for p in (lit(lathe([(0, .30), (.05, .35), (2.75, .35), (2.8, .30), (2.8, 0)], 'redb', 9, 'y', (x, 0, z)), .6), lit(tube([(x, 2.8, z), (x * .5, 3.3, z * .5), (0, 3.7, .1)], .045, 'whiteb', 3), .8))]
    out += [lit(lathe([(y, 1.09), (y + .4, 1.09)], 'blackb', 14, 'y').tint(lambda x, y_, z: np.tile((.10, .09, .09), (len(x), 1))), .5) for y in (.55, 1.9)] + [lit(text('TNT', .85, 'whiteb', None, 1.3).moved(rot('x', -.0), (0, 1.42, 1.10)), 1), tube([(0, 3.7, .1), (.5, 3.9, .5), (1.0, 3.2, .9), (1.6, .4, 1.4), (2.8, .1, 1.7)], .06, 'yellb', 4, round_=.3)]
    return out + [tube([(0, 0, -1.5), (0, 3.9, -1.5), (0, 4.2, 0)], .20, 'yellb', 7, round_=.6), lathe([(4.1, .5), (4.15, .9), (4.45, .92), (4.5, .6)], 'ironb', 12, 'y')] + [tube([(.88 * cos(a), 4.4, .88 * sin(a)), (.92 * cos(a), 5.4, .92 * sin(a)), (.0, 6.15, .0)], .05, 'ironb', 4, round_=.3) for a in np.arange(4) * PI / 2 + .4]


def slagramp():      # rises from 0 at x = -4.5 to 2.5 at x = 4.5, 16 wide, falls off over .8: slag with a deck of boards
    f = Field((-5.0, 6.2), (-.3, 2.9), (-9.6, 9.6), .16); y1 = 2.5 * (f.X + 4.5) / 9 - .16; d = np.maximum((f.Y - y1) * .96, np.maximum(f.X - 4.7 - .7 * (1 - f.Y / 2.5) - .22 * wob(f.Z * 1.6, f.Y * 2, 0 * f.X, 1.), np.abs(f.Z) - 8.2 - .55 * (1 - f.Y / 2.5) - .22 * wob(f.X * 1.7, f.Y * 2, 0 * f.Z, 1.))); d = np.maximum(d + .06 * wob(f.X * 4, f.Y * 4, f.Z * 4, 1.) * step(.1, .4, np.abs(f.Y - y1)), -.05 - f.Y); a = math.atan2(2.5, 9); L = math.hypot(9, 2.5); R = rot('z', a); T = np.array(MAT['timber'][0])
    out = [lit(solid(f, d, 'slagb', 1500, sym=False, longest=None, hard=30).tint(lambda x, y, z: np.array(MAT['slagb'][0])[None] * (.8 + .5 * wob(x, y, z, 2.))[:, None]), .4)]
    for i in range(9): k = .74 + .30 * ((i * 5) % 7) / 6; out.append(lit(col(rbox((0, 0, 0), (L + .25 * ((i * 3) % 3 - 1) * .5, .20, 1.70), .04, 'timber'), T * k).moved(R, (.0, 1.25 - .06, -7.1 + i * 1.775)), .6))
    out += [lit(col(bx((0, 0, z), (.55, .06, 1.33), 'inkv'), (.93, .92, .88) if i % 2 else (.80, .10, .10)).moved(R, (4.15, 2.5 * 8.65 / 9 + .055, 0)), 1) for i, z in enumerate(np.arange(-7.33, 7.4, 1.333))] + [lit(ball((x * cos(a), 2.5 * (x + 4.5) / 9 + .05, z), .10, 'ironb', 5, 3), .6) for x in (-3.9, 3.3) for z in np.arange(-7.4, 7.5, 1.775)]
    return out + [lit(rocky(90 + i, (s, s * .7, s * .9), 80, 'slagb', .02, 8, 28, None, .12).moved(rot('y', i), (x, .2, z)), .4) for i, (x, z, s) in enumerate([(5.6, -6.6, .9), (5.9, -1.5, .7), (5.6, 4.0, 1.0), (4.2, 8.9, 1.1), (1.2, 9.0, .8), (3.9, -9.0, 1.2), (.4, -8.9, .8), (-2.4, 8.7, .55)])] + [snowl(5.7, .5, 1.2, .8, .3, 1.0), snowl(3.0, 1.2, 8.7, .9, .25, .4)]


# ------------------------------------------------------------------ Saint Barbara in her grotto, front +Z; steps 9 in radius, floor at y = 2, 18 high
def grotto():
    S = np.array(MAT['stoneb'][0]); out = [lit(lathe([(0, 9.0), (.80, 8.95), (.95, 8.7), (.96, 8.1)], 'stoneb', 40, 'y'), .5), lit(lathe([(.95, 8.15), (1.85, 8.1), (2.0, 7.9), (2.0, 0)], 'stoneb', 40, 'y'), .5)]
    out += [lit(col(bx((0, 0, 0), (.07, .82, .06), 'stoneb', skip=('-z',)), S * .55).moved(rot('y', a), (r * sin(a), y, r * cos(a))), .6) for r, y, n in ((8.98, .4, 26), (8.12, 1.42, 23)) for a in np.arange(n) * TAU / n]
    f = Field((-7.8, 7.8), (1.8, 18.4), (-7.8, 2.4), .21); X, Y, Z = f.X, f.Y, f.Z; yy = np.maximum(Y - 9.5, 0); m = (np.sqrt((X / 7.3) ** 2 + (yy / 8.3) ** 2 + (Z / 7.4) ** 2) - 1) * 6.4 + .36 * wob(X * .8, Y * .9, Z * .8, 1.) + .15 * wob(X * 2.3, Y * 2.7, Z * 2.3, 1.); m = np.maximum(m, np.maximum(Z - 1.6 - .25 * wob(X, Y, 0 * Z, 1.), 1.9 - Y)); yi = np.maximum(Y - 9.3, 0); hole = (np.sqrt((X / 5.3) ** 2 + (yi / 6.2) ** 2 + (np.minimum(Z - .6, 0) / 5.6) ** 2) - 1) * 4.6
    p = solid(f, np.maximum(m, -hole), 'oreb', 2600, sym=False, longest=None, hard=36); ins = lambda x, y, z: step(.42, .22, np.abs((np.sqrt((x / 5.3) ** 2 + (np.maximum(y - 9.3, 0) / 6.2) ** 2 + (np.minimum(z - .6, 0) / 5.6) ** 2) - 1) * 4.6)) * step(1.55, 1.15, z)
    out.append(lit(capped(p.tint(lambda x, y, z: mix(np.array(MAT['oreb'][0])[None] * (.76 + .24 * step(2, 12, y) + .18 * np.sin(y * 1.7 + .5 * x))[:, None], mix((.08, .15, .42), (.20, .34, .72), step(3, 15, y)), ins(x, y, z))), .70), .5))
    rg = np.random.default_rng(2)      # gold stars on the blue wall
    for i in range(24):
        a = rg.uniform(-1.25, 1.25); y = 4.4 + 10.0 * ((i * .618) % 1); k = math.sqrt(max(0, 1 - (max(y - 9.3, 0) / 6.2) ** 2)); r = .36 if i % 4 == 0 else .22; P = [((r if j % 2 == 0 else r * .42) * sin(j * PI / 5), (r if j % 2 == 0 else r * .42) * cos(j * PI / 5)) for j in range(9, -1, -1)]; x, z = 5.18 * k * sin(a), .6 - 5.45 * k * cos(a); out.append(lit(extr(P, 0, .06, 'yellb'), 1).moved(rot('y', -a * .9), (x, y, z + .10)))
    A = [(5.75 * cos(t), 9.3 + 6.7 * sin(t), 1.55) for t in np.linspace(0, PI, 25)]; out += [lit(tube([(5.75, 2, 1.55)] + A + [(-5.75, 2, 1.55)], .34, 'stoneb', 7), .7), lit(tube([(5.32, 2, 1.8)] + [(x * .925, 9.3 + (y - 9.3) * .93, 1.8) for x, y, z in A] + [(-5.32, 2, 1.8)], .12, 'gilt', 6), .9)]
    return out + [lit(p, .7) for p in (ball((-6.6, 2.0, 3.2), 1, 'snow', 9, 3, (1.4, .35, 1.6), 0), ball((6.9, 2.0, 2.6), 1, 'snow', 9, 3, (1.0, .3, 1.5), 0), ball((-2, .95, 8.4), 1, 'snow', 9, 3, (2.0, .2, .5), 0))]


def saint():      # painted wood, 11.6 high on a small plinth, faces +Z: crown, red cloak, her tower at her left, palm in her right hand
    out = [lit(lathe([(0, 2.7), (.35, 2.7), (.5, 2.5), (.8, 2.4), (.8, 0)], 'stoneb', 20, 'y'), .6)]; Y0 = .8
    def gown(rows, n, a0, a1, fold, k, mat, dz=0): G = [[((r + fold * r * sin(k * a) * min(1, max(0, (hi - y) / 4 + .15))) * sin(a), Y0 + y, (r * .82 + fold * r * sin(k * a) * min(1, max(0, (hi - y) / 4 + .15))) * cos(a) + dz) for a in np.linspace(a0, a1, n)] for y, r in rows]; return lit(outward(G, mat, Y0 + 4, 70), .5)
    hi = 8.6; out += [gown([(0, 2.15), (.25, 2.2), (2.2, 1.72), (4.6, 1.20), (5.6, 1.08), (6.4, 1.22), (7.4, 1.28), (8.1, .95), (8.5, .42)], 49, 0, TAU, .055, 11, 'gownb').tint(lambda x, y, z: mix((.80, .74, .66), (.97, .94, .87), step(0, 4, y))), lit(tube([(1.12 * sin(a), Y0 + 5.5, .95 * cos(a)) for a in np.linspace(0, TAU, 19)[:-1]], .14, 'gilt', 6, True), .8), lit(tube([(2.24 * sin(a) * (1 + .05 * sin(11 * a)), Y0 + .22, 1.86 * cos(a) * (1 + .05 * sin(11 * a))) for a in np.linspace(0, TAU, 45)[:-1]], .11, 'gilt', 5, True), .8)]
    # the cloak, open in front, gold along its edge
    R = [(.05, 2.75), (.3, 2.78), (2.4, 2.25), (4.6, 1.72), (6.2, 1.55), (7.3, 1.62), (8.0, 1.30), (8.45, .75)]; out.append(gown(R, 41, .72, TAU - .72, .06, 9, 'cloakb', -.12).tint(lambda x, y, z: mix((.42, .03, .07), (.80, .08, .14), step(.5, 6, y))))
    out.append(gown([(y, r - .10) for y, r in R], 41, .74, TAU - .74, .06, 9, 'cloakb', -.12)); q_ = out[-1]; q_.F = q_.F[:, ::-1]; q_.N = -q_.N[:, ::-1] if q_.N is not None and q_.N.ndim == 3 else q_.N; q_.tint(lambda x, y, z: np.tile((.86, .64, .28), (len(x), 1)))
    for s in (-1, 1): out.append(lit(tube([(s * r * sin(.72), Y0 + y, r * .82 * cos(.72) - .12) for y, r in R], .13, 'gilt', 5), .8))
    out.append(lit(rbox((0, Y0 + 8.15, 1.08), (.62, .62, .2), .1, 'gilt', M=rot('z', PI / 4)), .9))
    # head: face, hair, crown, halo
    h = Y0 + 9.55; out += [lit(ball((0, h, .08), 1, 'skinb', 14, 10, (.80, 1.0, .82)), .7), lit(tube([(0, Y0 + 8.2, 0), (0, Y0 + 9, .02)], .36, 'skinb', 8), .6), lit(ball((0, h + .10, -.22), 1, 'hairb', 14, 9, (.98, 1.08, .86)), .5), lit(tube([(.80, h + .1, .15), (1.02, h - .9, .05), (1.05, h - 2.0, .25), (.85, h - 2.7, .35)], [.30, .32, .26, .10], 'hairb', 7), .5), lit(tube([(-.80, h + .1, .15), (-1.02, h - .9, .05), (-1.05, h - 2.0, .25), (-.85, h - 2.7, .35)], [.30, .32, .26, .10], 'hairb', 7), .5)]
    out += [lit(col(ball((s * .29, h + .08, .84), .10, 'whiteb', 6, 4), (.10, .10, .16)), 1) for s in (-1, 1)] + [lit(ball((0, h - .10, .92), .10, 'skinb', 6, 4), .9), lit(col(ball((0, h - .42, .82), 1, 'redb', 6, 4, (.20, .07, .08)), (.78, .22, .22)), 1)] + [lit(col(ball((s * .46, h - .20, .72), 1, 'skinb', 6, 4, (.18, .15, .08)), (.93, .56, .46)), 1) for s in (-1, 1)]
    cy = h + .72; out += [lit(lathe([(cy, .86), (cy + .05, .92), (cy + .40, .94), (cy + .45, .86)], 'gilt', 18, 'y', (0, 0, -.05), angle=30), .8)] + [q for i in range(8) for a in (i * PI / 4,) for q in (lit(strut((.90 * sin(a), cy + .35, .90 * cos(a) - .05), (.98 * sin(a), cy + .86, .98 * cos(a) - .05), .30, 'gilt', .12), .8), lit(ball((.99 * sin(a), cy + .92, .99 * cos(a) - .05), .15, 'redb' if i % 2 else 'gilt', 6, 4), .9))]
    out.append(lit(tube([(1.75 * sin(a), h + .45 + 1.75 * cos(a), -.95) for a in np.linspace(0, TAU, 33)[:-1]], .10, 'gilt', 6, True), .9)); out += [lit(strut((1.85 * sin(a), h + .45 + 1.85 * cos(a), -.95), (2.35 * sin(a), h + .45 + 2.35 * cos(a), -.95), .12, 'gilt', .06), .9) for a in np.arange(16) * TAU / 16 if cos(a) > -.7]
    # arms: sleeves in the red of the cloak, hands
    for s, E, H_ in ((1, (2.05, 5.6, .55), (2.0, 5.5, 1.75)), (-1, (-2.05, 5.4, .5), (-1.7, 6.0, 1.75))): out += [lit(tube([(s * 1.15, Y0 + 7.6, .1), (E[0], Y0 + E[1], E[2]), (H_[0], Y0 + H_[1], H_[2] - .3)], [.50, .55, .62], 'cloakb', 9, round_=.6), .5), lit(ball((H_[0], Y0 + H_[1], H_[2]), .34, 'skinb', 8, 6), .7), lit(tube([(H_[0] + .60 * cos(a), Y0 + H_[1] + .60 * sin(a), H_[2] - .28) for a in np.linspace(0, TAU, 13)[:-1]], .08, 'gilt', 4, True), .9)]
    tx, tz = 2.55, 1.9; W_ = np.array(MAT['stoneb'][0]) * 1.32; out += [lit(col(lathe([(Y0 + 4.9, .85), (Y0 + 5.0, 1.0), (Y0 + 5.2, .84), (Y0 + 8.0, .78), (Y0 + 8.1, 1.0), (Y0 + 8.4, 1.02), (Y0 + 8.4, 0)], 'stoneb', 14, 'y', (tx, 0, tz)), W_), .7)] + [lit(col(bx((tx + .9 * sin(a), Y0 + 8.62, tz + .9 * cos(a)), (.30, .45, .30), 'stoneb', rot('y', a)), W_), .7) for a in np.arange(8) * PI / 4] + [lit(lathe([(Y0 + 8.4, .74), (Y0 + 10.1, 0)], 'slatev', 12, 'y', (tx, 0, tz)), .6), lit(ball((tx, Y0 + 10.15, tz), .14, 'gilt', 6, 4), .9)]
    out += [lit(col(bx((tx + .80 * sin(a), Y0 + y, tz + .80 * cos(a)), (.26, .72, .10), 'blackb', rot('y', a)), (1, .75, .35)), 1) for a, y in ((-.45, 6.9), (.45, 6.9), (0, 5.95))]      # the three windows of her tower
    for i in range(9):      # the palm branch
        t = i / 8; b = np.array((-1.9 - .8 * t * t, Y0 + 5.4 + 5.0 * t, 1.85)); out += [lit(strut(b, b + np.array((s * (1.05 - .7 * t), .75, .05)), .24, 'palmb', .05, (.20, .46, .20)), .7) for s in (-1, 1)] if i > 1 else []
    return out + [lit(col(tube([(-1.62, Y0 + 4.6, 1.8), (-1.9, Y0 + 5.6, 1.85), (-2.2, Y0 + 8.2, 1.85), (-2.72, Y0 + 10.6, 1.85)], [.11, .11, .09, .04], 'palmb', 5), (.30, .50, .20)), .7)]


def shrine(): return grotto() + [p.moved(t=(0, 2, -.9)) for p in saint()] + [p.moved(t=(0, 0, 15)) for p in board('GLÉCK OP!  ·  4.12.', 26, 6.5, (.20, .13, .09), None, 'yellb', 3.4)]


def board(txt, w, d, c, ct, mat, size):      # lettering on a board lying on the ground, read from +Z
    R = rot('x', -PI / 2); out = [lit(col(rbox((0, .22, 0), (w, .44, d), .12, 'timber'), np.array(c)), .7)] + [lit(rbox((0, .46, s * (d / 2 - .32)), (w - .3, .16, .24), .06, mat), .9) for s in (-1, 1)] + [lit(rbox((s * (w / 2 - .32), .46, 0), (.24, .16, d - .3), .06, mat), .9) for s in (-1, 1)]
    return out + [lit(text(txt, size, mat, ct, w - 2.2, .10).moved(R, (0, .47, 0)), 1)] + [lathe([(.44, .24), (.54, .20), (.56, 0)], 'ironb', 7, 'y', (s * (w / 2 - .8), 0, e * (d / 2 - .8))) for s in (-1, 1) for e in (-1, 1)]


def miner(k):      # 5 high, faces +Z: helmet with a lit lamp, work jacket in the instance's colour; 0: pick on the shoulder, 1: lamp in hand
    out = [p for s in (-1, 1) for p in (lit(tube([(s * .42, .3, 0), (s * .44, 1.75, -.05)], [.36, .42], 'pantv', 8), .4), lit(col(rbox((s * .44, .20, .18), (.62, .40, 1.05), .14, 'ironb'), (.13, .10, .09)), .4))]
    out += [lit(ball((0, 2.55, 0), 1, 'coati', 12, 8, (.92, 1.12, .66)), .4), lit(lathe([(1.62, .84), (1.80, .86), (1.82, .80)], 'ironb', 12, 'y').moved(np.diag([1, 1, .76]), (0, .05, 0)), .5), lit(rbox((0, 1.76, .66), (.34, .28, .10), .05, 'brassb'), .8), lit(col(tube([(.50 * cos(t), 3.52, .42 * sin(t)) for t in np.linspace(0, TAU, 11)[:-1]], .17, 'redb', 5, True), (.72, .12, .12)), .6)]
    out += [lit(ball((0, 3.98, .02), 1, 'skinb', 11, 8, (.54, .62, .56)), .6), lit(ball((0, 3.92, .58), .12, 'skinb', 6, 4), .8), lit(ball((0, 3.98, -.10), 1, 'hairb', 10, 6, (.60, .50, .56)), .5), lit(tube([(-.30, 3.68, .48), (0, 3.80, .58), (.30, 3.68, .48)], [.07, .13, .07], 'hairb', 5), .7)] + [lit(col(ball((s * .20, 4.08, .52), .065, 'blackb', 5, 3), (.06, .06, .08)), 1) for s in (-1, 1)]
    out += [lit(lathe([(4.20, .86), (4.26, .88), (4.34, .70), (4.62, .66), (4.86, .46), (4.96, 0)], 'helmb', 14, 'y', (0, 0, .02), angle=45), .6), lit(rbox((0, 4.88, .02), (.16, .20, 1.05), .06, 'helmb'), .7), lit(lathe([(.62, .20), (.86, .24), (.90, .24)], 'ironb', 9, 'z', (0, 4.55, 0)), .6), lit(lathe([(.88, .22), (.94, .12), (.95, 0)], 'warmb', 9, 'z', (0, 4.55, 0)), 1)]
    if k == 0: out += [lit(tube([(.80, 3.2, 0), (1.18, 2.4, .10), (.80, 2.35, .85)], [.29, .26, .22], 'coati', 7, round_=.3), .4), lit(ball((.74, 2.40, 1.0), .21, 'skinb', 7, 5), .6), lit(tube([(-.80, 3.2, 0), (-1.12, 2.4, .05), (-1.05, 1.75, .15)], [.29, .26, .21], 'coati', 7, round_=.3), .4), lit(ball((-1.05, 1.60, .18), .21, 'skinb', 7, 5), .6), lit(tube([(.72, 1.75, 1.25), (.80, 4.9, -1.15)], .10, 'cutb', 6), .6), lit(tube([(-.35, 4.55, -1.05), (.2, 4.92, -1.12), (.8, 5.02, -1.16), (1.4, 4.92, -1.12), (1.95, 4.55, -1.05)], [.05, .15, .19, .15, .05], 'railb', 6), .7)]
    else: out += [lit(tube([(s * .80, 3.2, 0), (s * 1.14, 2.4, .15), (s * .34, 2.25, .85)], [.29, .26, .22], 'coati', 7, round_=.3), .4) for s in (-1, 1)] + [lit(ball((s * .22, 2.28, .92), .21, 'skinb', 7, 5), .6) for s in (-1, 1)] + [q.moved(I3 * .62, (0, -3.15, 1.12)) for q in pitlamp()]
    return out


# ------------------------------------------------------------------ headframe over the shaft, front +Z; the wheels (radius 4.6) turn at y = 35.9, z = -2.4 and 2.4
def headframe():
    st, dk = (.40, .47, .54), (.26, .31, .37); out = []; g = lambda p, q, w, c=st, d=None: out.append(strut(p, q, w, 'steelb', d, c, .5)); leg = lambda sx, sz, y: (sx * (5.4 - .055 * y), y, sz * (4.1 - .030 * y)); Yb = (6.4, 12.3, 18.2, 24.1, 30.0)
    for sx in (-1, 1):
        for sz in (-1, 1): p, q = np.array(leg(sx, sz, 5.4)), np.array(leg(sx, sz, 30.2)); g(p, q, .95, st, .22); g(p, q, .22, st, .95)      # legs with a cross-shaped section
    for a, b in zip(Yb, Yb[1:]):
        for sz in (-1, 1): g(leg(-1, sz, b), leg(1, sz, b), .55); g(leg(-1, sz, a), leg(1, sz, b), .34, dk); g(leg(1, sz, a), leg(-1, sz, b), .34, dk); out.append(lit(col(disc(.62, .5, 'steelb', 8, 'z', tuple((np.array(leg(-1, sz, a)) + leg(1, sz, b)) / 2)), st), .6))
        for sx in (-1, 1): g(leg(sx, -1, b), leg(sx, 1, b), .55); g(leg(sx, -1, a), leg(sx, 1, b), .34, dk); g(leg(sx, 1, a), leg(sx, -1, b), .34, dk)
    for y in Yb: out += [lit(col(rbox(leg(sx, sz, y), (1.35, 1.35, 1.35), .08, 'steelb'), st), .55) for sx in (-1, 1) for sz in (-1, 1)]
    # back-stays towards the winding house
    for z in (-3, 3): g((20.0, .2, z), (5.0, 30.0, z), 1.05, st, .24); g((20.0, .2, z), (5.0, 30.0, z), .24, st, 1.05); out.append(lit(rbox((20.1, .35, z), (2.6, .9, 2.2), .1, 'stoneb'), .6))
    S = lambda t, z: (20.0 - 15 * t, .2 + 29.8 * t, z)
    for i in range(5): t = .10 + i * .18; g(S(t, -3), S(t, 3), .42, dk); (g(S(t, -3), S(t + .18, 3), .28, dk), g(S(t, 3), S(t + .18, -3), .28, dk)) if i < 4 else None
    # platform with railings, bearings of the wheels
    out += [lit(col(rbox((0, 30.6, 0), (13.4, .55, 10.2), .08, 'steelb'), dk), .6), lit(rbox((-.4, 30.95, 0), (12.6, .22, 9.4), .1, 'snow'), .7)] + [strut((x, 30.8, z), (x, 33.0, z), .20, 'yellb') for x in (-6.5, -2.2, 2.2, 6.5) for z in (-4.9, 4.9)] + [strut((s * 6.5, 30.8, 0), (s * 6.5, 33, 0), .20, 'yellb') for s in (-1, 1)]
    out += [strut((-6.5, y, s * 4.9), (6.5, y, s * 4.9), .20, 'yellb') for s in (-1, 1) for y in (32.0, 33.0)] + [strut((s * 6.5, y, -4.9), (s * 6.5, y, 4.9), .20, 'yellb') for s in (-1, 1) for y in (32.0, 33.0)]
    for z in (-3.95, -.85, .85, 3.95): out += [strut((s * 2.9, 30.8, z), (0, 35.9, z), .55, 'steelb', .40, st) for s in (-1, 1)] + [lit(col(rbox((0, 35.9, z), (1.7, 1.5, .55), .2, 'steelb'), dk), .6)]
    out += [tube([(0, 35.9, -4.6), (0, 35.9, 4.6)], .42, 'railb', 9)]
    for z in (-2.4, 2.4): out += [tube([(-4.45, 6, z), (-4.45, 35.9, z)], .13, 'ironb', 5), tube([(4.0, 38.0, z), (21.5, 3.5, z)], .13, 'ironb', 5)]
    # the pit-head building: brick with arched windows, a gate, snow on the roof
    out += [lit(bx((0, 3, 0), (12, 6, 10), 'brickb', skip=('-y',)).tint(lambda x, y, z: np.array(MAT['brickb'][0])[None] * (.76 + .26 * step(0, 4, y))[:, None]), .5), lit(rbox((0, 6.15, 0), (12.9, .5, 10.9), .1, 'stoneb'), .6), lit(rbox((0, 6.55, 0), (12.3, .55, 10.3), .22, 'snow'), .8), lit(bx((0, .35, 0), (12.4, .7, 10.4), 'stoneb', skip=('-y',)), .5)] + [lit(rbox((sx * 5.85, 3.2, sz * 4.85), (.75, 5.6, .75), .06, 'stoneb'), .6) for sx in (-1, 1) for sz in (-1, 1)]
    out += [p for x in (-4.0, 4.0) for p in at(lwin(1.5, 2.2), x, 3.2, 5.0)] + [p for z in (-2.6, 0, 2.6) for s in (-1, 1) for p in at(lwin(1.3, 2.1), s * 6.0, 3.2, z, s * PI / 2)]
    out += [lit(col(extr([(-1.7, 0), (1.7, 0), (1.7, 3.1)] + [(1.7 * cos(a), 3.1 + 1.3 * sin(a)) for a in np.linspace(.3, PI - .3, 6)] + [(-1.7, 3.1)], 0, .20, 'timberd'), (.24, .33, .26)), .8).moved(t=(0, .1, 5.0)), lit(bx((0, 2.2, 5.24), (.10, 4.2, .06), 'ironb'), .8)] + [lit(ball((0, 5.2, 5.5), .34, 'warmb', 8, 5), 1)]
    out += [lit(col(rbox((0, 28.0, 4.0), (8.4, 1.9, .25), .06, 'whiteb'), (.13, .16, .20)), .8), lit(text('BARBARA', 1.6, 'yellb', None, 7.4).moved(t=(0, 28.0, 4.15)), 1)]
    return out + [snowl(-6, 0, 5.6, 1.6, .5, .9), snowl(6.2, 0, 4.4, .8, .5, 1.8), snowl(3.6, 0, 5.8, 1.4, .4, .7)]


def sheave():      # rope wheel, turns about Z round the origin
    out = [lathe([(-.42, 4.15), (-.45, 4.75), (-.30, 4.80), (-.12, 4.42), (.12, 4.42), (.30, 4.80), (.45, 4.75), (.42, 4.15), (-.42, 4.15)], 'redb', 34, 'z', angle=35), lathe([(-.62, 0), (-.62, .75), (-.3, .95), (.3, .95), (.62, .75), (.62, 0)], 'ironb', 12, 'z')]
    return out + [strut((.8 * cos(a), .8 * sin(a), 0), (4.25 * cos(a), 4.25 * sin(a), 0), .34, 'whiteb', .28) for a in np.arange(8) * PI / 4]


# ------------------------------------------------------------------ blast furnace of Belval, 6.6 in radius, 38 high; stoves at its west side, tap hole towards +Z
def furnace(k):
    F_ = np.array(MAT['furb'][0]); rs = lambda x, y, z: F_[None] * (.72 + .34 * wob(x * .7, y * .35, z * .7, 1.) * .6 + .30 * step(0, 9, y))[:, None]; out = []
    out += [lit(lathe([(0, 6.3), (.5, 6.4), (5.6, 6.0), (5.8, 5.3), (9.4, 6.2), (9.6, 6.4), (10.0, 6.2), (20.6, 4.3), (24.2, 3.4), (24.6, 3.6), (25.4, 3.6), (25.6, 2.4), (28, 2.2), (28.2, 0)], 'furb', 26, 'y', angle=35).tint(rs), .45)] + [lit(lathe([(y - .16, r), (y - .16, r + .22), (y + .16, r + .20), (y + .16, r)], 'ironb', 26, 'y', angle=30), .5) for y, r in ((1.6, 6.3), (3.8, 6.1), (12.4, 5.75), (14.9, 5.3), (17.4, 4.85), (19.8, 4.4))]
    # bustle pipe with its tuyeres
    out += [lit(tube([(7.0 * cos(a), 7.9, 7.0 * sin(a)) for a in np.linspace(0, TAU, 29)[:-1]], .62, 'steelb', 9, True), .5)] + [tube([(6.9 * cos(a), 7.6, 6.9 * sin(a)), (6.5 * cos(a), 6.2, 6.5 * sin(a)), (5.5 * cos(a), 5.4, 5.5 * sin(a))], .26, 'rustb', 6, round_=.3) for a in np.arange(10) * TAU / 10 + .3]
    # three galleries with railings and snow
    for y, r in ((11.2, 6.1), (18.6, 4.7), (25.6, 3.4)):
        n = 14 if r > 5 else 11; e = r + 1.7; out += [lit(lathe([(y - .15, r - .5), (y - .15, e), (y + .15, e), (y + .15, r - .5)], 'ironb', 26, 'y', angle=30), .5)] + [strut((e * .97 * cos(a), y, e * .97 * sin(a)), (e * .97 * cos(a), y + 1.7, e * .97 * sin(a)), .14, 'yellb') for a in np.arange(n) * TAU / n] + [lit(tube([(e * .97 * cos(a), y + h, e * .97 * sin(a)) for a in np.linspace(0, TAU, 25)[:-1]], .09, 'yellb', 4, True), .6) for h in (.9, 1.7)]
        out += [lit(lathe([(y + .15, e - .15), (y + .36, e - .35), (y + .42, r - .3)], 'snow', 26, 'y'), .7)]
    # top: uptakes into the downcomer, which runs down to the dust catcher in the east
    out += [tube([(1.7 * cos(a), 27.6, 1.7 * sin(a)), (2.1 * cos(a), 31, 2.1 * sin(a)), (.4, 35.6, 0)], .62, 'steelb', 8, round_=.5) for a in np.arange(4) * PI / 2 + PI / 4] + [lit(tube([(.4, 35.0, 0), (1.6, 36.6, 0), (4.0, 35.6, 0), (9.6, 16.5, 0), (9.6, 13.4, 0)], .85, 'steelb', 10, round_=1.2), .5), lathe([(35.4, 1.0), (37.6, .85), (37.7, 1.15), (38.4, 1.15), (38.5, .6)], 'ironb', 12, 'y', (.4, 0, 0)), lit(ball((.4, 38.9, 0), .3, 'redb', 7, 5), 1)]
    out += [lit(lathe([(3.4, .5), (5.6, 1.9), (11.6, 1.9), (13.6, .9), (14.2, .85)], 'furb', 16, 'y', (9.6, 0, 0)).tint(rs), .5)] + [strut((9.6 + 1.5 * a, 0, 1.4 * b), (9.6 + 1.5 * a, 6.2, 1.4 * b), .32, 'steelb') for a in (-1, 1) for b in (-1, 1)]
    # skip hoist from behind
    for x in (-.9, .9): out.append(strut((x, 1.0, -9.6), (x, 28.0, -1.2), .42, 'steelb', .34))
    out += [strut((-.9, 1 + 27 * t, -9.6 + 8.4 * t), (.9, 1 + 27 * t, -9.6 + 8.4 * t), .22, 'steelb') for t in np.linspace(.05, .95, 11)] + [lit(rbox((0, 15.6, -4.75), (1.7, 1.5, 2.0), .15, 'tubb', M=rot('x', -1.27)), .5)]
    # two hot-blast stoves with domes
    for x, z, h in ((-9.0, 2.6, 17.0), (-9.0, -3.4, 18.6)): out += [lit(lathe([(0, 2.7), (.6, 2.7), (.7, 2.45), (h, 2.45), (h + .1, 2.7), (h + .5, 2.7), (h + 1.5, 2.3), (h + 2.4, 1.3), (h + 2.8, 0)], 'furb', 18, 'y', (x, 0, z), angle=40).tint(rs), .45)] + [lit(lathe([(y, 2.46), (y, 2.60), (y + .3, 2.60), (y + .3, 2.46)], 'ironb', 18, 'y', (x, 0, z), angle=30), .5) for y in (4.5, 9.0, 13.5)] + [lit(lathe([(h + 1.5, 2.36), (h + 1.62, 2.42), (h + 2.5, 1.42), (h + 2.98, 0)], 'snow', 16, 'y', (x, 0, z)), .7), tube([(x + 2.2, 3.2, z), (-6.4, 7.0, z * .55)], .42, 'steelb', 7)]
    # cast house with lit windows round the tap hole, the glowing runner
    out += [lit(bx((0, 2.2, 6.6), (7.4, 4.4, 2.2), 'brickb', skip=('-y', '-z')), .5), lit(rbox((0, 4.6, 6.6), (8.0, .4, 2.8), .08, 'ironb', M=rot('x', .10)), .5), lit(rbox((0, 4.92, 6.6), (7.6, .34, 2.5), .14, 'snow', M=rot('x', .10)), .8)] + [p for s in (-1, 1) for p in at(lwin(1.2, 1.7), s * 2.6, 2.2, 7.7)]
    out += [lit(col(extr([(-1.25, 0), (1.25, 0), (1.25, 1.6)] + [(1.25 * cos(a), 1.6 + 1.0 * sin(a)) for a in np.linspace(.3, PI - .3, 6)] + [(-1.25, 1.6)], 0, .10, 'blackb'), (.10, .05, .03)), 1).moved(t=(0, .2, 7.7)), lit(tube([(1.42 * cos(a), 1.8 + 1.15 * sin(a), 7.78) for a in np.linspace(0, PI, 9)], .18, 'stoneb', 6), .7)] + [lit(rbox((s * .62, .22, 8.8), (.36, .44, 2.4), .08, 'stoneb'), .6) for s in (-1, 1)] + [lit(bx((0, .26, 8.8), (.9, .10, 2.3), 'hotb', skip=('-y',)), 1)]
    return out + [snowl(5.4, 0, 6.2, 1.6, .5, 1.2), snowl(-5.6, 0, 5.6, 1.5, .45, 1.2)]


def propstack():      # pit props, 11 long along X, seven logs, tied; a little snow
    P = [(-2.3, .72), (-.77, .72), (.77, .72), (2.3, .72), (-1.54, 2.02), (0, 2.02), (1.54, 2.02)]; out = []
    for i, (z, y) in enumerate(P): L = 5.5 - .22 * ((i * 3) % 4); c = np.array(MAT['logh'][0]) * (.82 + .34 * ((i * 5) % 7) / 6); out += [lit(col(tube([(-L, y, z), (0, y + .04, z + .04 * (-1) ** i), (L, y, z)], [.72, .70, .67], 'logh', 9, caps=False), c), .45)] + [lit(p, .6) for s in (-1, 1) for p in (disc(.69, .06, 'cutb', 9, 'x', (s * (L - .01), y, z)), disc(.30, .06, 'logh', 7, 'x', (s * (L + .015), y, z)))]
    H = [(0, .02, -3.05), (0, .8, -3.05), (0, 2.6, -1.9), (0, 2.78, 0), (0, 2.6, 1.9), (0, .8, 3.05), (0, .02, 3.05)]; out += [lit(tube([(x, y, z) for _, y, z in H], .10, 'ironb', 4, round_=.2), .5) for x in (-3.4, 3.4)] + [rbox((x, .06, 0), (.7, .14, 6.8), .04, 'timberd') for x in (-4.4, 4.4)]
    return out + [snowl(-1.2, 2.62, .8, 1.9, .28, .7), snowl(2.4, 2.60, -1.2, 1.4, .25, .7), snowl(-3.6, 1.35, 2.2, 1.2, .22, .6)]


def cite(k):      # semi-detached miners' houses, 13 x 10, front +Z
    V._n[0] = k * 4 + 1; A, B = cottage(k % 2), cottage((k + 1) % 2); w, d = 6.5 / 8.4, 9.6 / 7.; A += roofsnow(8.6, 7., 5.8, 3.5, .42, .70, 240, k + 1); B += roofsnow(8.6, 7., 5.8, 3.5, .42, .70, 240, k + 4); ca, cb = (((.86, .52, .36), (.93, .80, .55)), ((.90, .84, .70), (.76, .42, .34)))[k]; out = []
    for q, s, c in ((A, -1, ca), (B, 1, cb)):
        for p in q:
            if p.mat == 'wall': p = p.moved(I3, mat='houseb'); p.C = np.clip((np.ones((len(p.F), 3, 3)) if p.C is None else p.C) * c, 0, 1); p.lit = .6
            out.append(p.moved(np.diag([w, 1.12, d]), (s * 3.25, 0, 0)))
    n = len(A); cast = join([out[0], out[n]]); out = [cast] + out[1:n] + out[n + 1:]
    out += [lit(ball((x_, 0, z_), 1, 'snow', 10, 3, (a, .55, b), 0), .7) for x_, z_, a, b in ((-5.0, 5.0, 1.5, .8), (.2, 5.1, 1.3, .7), (6.4, 4.0, .7, 1.4), (-6.7, -1, .7, 3.0), (0, -4.9, 5, .8))]
    return out


PROPS = dict(crag1=lambda: crag(0), crag2=lambda: crag(1), crag3=lambda: crag(2), stone1=lambda: stone(0), stone2=lambda: stone(1), stone3=lambda: stone(2), stone4=lambda: stone(3), ore=ore, post=post, beam=beam, pitlamp=pitlamp, track80=lambda: track(80, 3.), track66=lambda: track(66, -8.), tub=tubm, axle=axle, bunker=bunker, mouth=mouth, crossing=crossing, face=face, charge=charge, slagramp=slagramp,
             shrine=shrine, shotsign=lambda: board('SCHÉISSEN!', 12, 6, (.95, .74, .16), (.10, .09, .09), 'whiteb', 3.0), miner1=lambda: miner(0), miner2=lambda: miner(1), headframe=headframe, sheave=sheave, furnace=lambda: furnace(0), propstack=propstack, cite1=lambda: cite(0), cite2=lambda: cite(1))
