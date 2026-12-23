"""Haunted Dollhouse: furniture of the doll's house, pumpkins, toys and clutter in the attic. In table units. Foot at y = 0 and front towards +Z unless noted; clock face, portraits, papers and light halos come from the game."""
from vh_lib import *
from garden import mix, lay, step, wob, sheet, join, split, paint, align
from gingerbread import col, facet, bx as _bx
from toybox import cap, chain, extr, fuzz
import toybox
from fouer import lit
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .82) if sorted(size)[1] > 2.4 else p      # large boxes stick in other parts with all their corners: fixed brightness instead of baked shade
cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing, 26 stone, 27 fired clay, 33 fur and wool, 35/36 wood along X / upright, 40 leather)
MAT.update(any=((1, 1, 1), .7, 0, 0, 0), gloss=((1, 1, 1), .25, 0, .7, 0), maho=((.40, .19, .10), .34, 0, .55, 36), mahx=((.40, .19, .10), .34, 0, .55, 35), oak=((.58, .39, .22), .62, 0, 0, 36), oakx=((.58, .39, .22), .62, 0, 0, 35), white=((.90, .86, .78), .55, 0, .1, 0), brass=((.86, .64, .28), .34, .66, 0, 0), gilt=((.80, .60, .25), .42, .55, 0, 0),
           iron=((.17, .17, .19), .55, .45, 0, 0), steel=((.70, .72, .76), .34, .6, 0, 0), wax=((.94, .88, .74), .5, 0, .3, 0), flame=((1, 1, 1), .62, 0, 0, 20), ember=((1, 1, 1), .40, 0, 0, 20), brew=((1, 1, 1), .28, 0, 0, 20), glim=((1, 1, 1), .45, 0, 0, 20), cloth=((1, 1, 1), .92, 0, 0, 33), satin=((1, 1, 1), .5, 0, 0, 0), china=((.93, .91, .86), .16, 0, .8, 0),
           marble=((.80, .77, .73), .35, 0, .4, 26), stone=((.42, .40, .39), .8, 0, 0, 26), clay=((.60, .27, .17), .85, 0, 0, 27), black=((.03, .028, .032), .7, 0, 0, 0), ink=((.045, .04, .055), .28, 0, .8, 0), bone=((.88, .83, .70), .55, 0, .2, 0), paper=((.90, .85, .72), .92, 0, 0, 0), hide=((.36, .21, .12), .6, 0, .15, 40), rind=((1, 1, 1), .42, 0, .4, 1), rindb=((.92, .44, .09), .42, 0, .4, 0),
           dyed=((1, 1, 1), .55, 0, .3, 1), dyedm=((1, 1, 1), .8, 0, 0, 1), sugar=((1, 1, 1), .16, 0, .9, 1), wool=((1, 1, 1), .95, 0, 0, 33), leafy=((1, 1, 1), .85, 0, 0, 0), leafd=((1, 1, 1), .85, 0, 0, 1), straw=((.72, .55, .27), .9, 0, 0, 0), planks=((.50, .34, .21), .8, 0, 0, 28))
MAHO, RED, GOLD, CREAM = np.array((.40, .19, .10)), (.50, .10, .13), (.80, .60, .25), (.93, .88, .76)
G0 = np.eye(3)


def at(ps, x=0., y=0., z=0., ry=0., s=1.): M = rot('y', ry) * s; return [lit(p.moved(M, (x, y, z)), p.lit) for p in ps]
def leg(x, z, h, r, mat='maho', y=0., n=9): return lathe([(y + h * a, r * b) for a, b in ((0, 0), (0, .7), (.05, .95), (.10, .6), (.40, .8), (.62, 1.), (.70, .62), (.73, 1.02), (.78, 1.02), (.81, .7), (.84, 1.1), (1, 1.1))], mat, n, 'y', (x, 0, z), angle=40)
def rects(rows, cx, cy, mat, ang=25):      # rectangles (half width, half height, z), one behind the other; front towards +Z
    return grid_part([[(cx - a, cy - b, z), (cx + a, cy - b, z), (cx + a, cy + b, z), (cx - a, cy + b, z), (cx - a, cy - b, z)] for a, b, z in rows], mat, ang)
def raised(cx, cy, z, w, h, mat='maho', d=.16, b=.3): a, e = w / 2, h / 2; return rects([(a, e, z), (a, e, z + d * .4), (a - .1, e - .1, z + d * .3), (a - b, e - b, z + d), (0, 0, z + d)], cx, cy, mat)
def mould(w, h, prof, mat, cx=0., cy=0.): return rects([(w / 2 + o, h / 2 + o, z) for o, z in prof], cx, cy, mat, 30)      # frame round an opening w x h; prof from outside to inside (how far out, z)
def knob(x, y, z, r=.2, mat='brass'): return lathe([(0, r * .5), (r * .6, r * .45), (r * 1.1, r), (r * 1.7, r * .8), (r * 1.9, 0)], mat, 8, 'z', (x, y, z), 60)
def flame(x, y, z, s=1.):      # centre at y
    p = lathe([(-.42 * s, 0), (-.34 * s, .13 * s), (-.12 * s, .22 * s), (.10 * s, .19 * s), (.36 * s, .09 * s), (.62 * s, 0)], 'flame', 8, 'y', (x, y, z), 80); return p.tint(lambda X, Y, Z: mix((1, .46, .10), (1, .86, .46), np.clip((Y - y + .42 * s) / (.55 * s), 0, 1)))
def candle(x, y, z, h=1.6, r=.30, k=0, mat='wax', fl=1.):      # flame centre .42 above the wax
    t = y + h; out = [lit(lathe([(y, r * 1.05), (t - .15, r * .97), (t, r * .82), (t - .07, r * .5), (t - .07, 0)], mat, 10, 'y', (x, 0, z), 50), .9), flame(x, t + .42, z, fl)]
    for q in range(3): a = q * 2.3 + k; l = h * (.35 + .2 * ((q * 7 + k * 3) % 3)); out.append(lit(tube([(x + r * .8 * cos(a), t, z + r * .8 * sin(a)), (x + r * 1.02 * cos(a), t - l * .4, z + r * 1.02 * sin(a)), (x + r * 1.02 * cos(a), t - l, z + r * 1.02 * sin(a))], [r * .22, r * .2, r * .32], mat, 5), .8))
    return out
def holder(x, y, z, r=.75, mat='brass'): return [lathe([(y, 0), (y, r * .9), (y + .08, r), (y + .2, r * 1.05), (y + .14, r * .85), (y + .1, r * .55), (y + .32, r * .5), (y + .36, r * .4)], mat, 14, 'y', (x, 0, z), 40), lit(tube([(x + (r + .22) + .22 * cos(a), y + .24 + .2 * sin(a), z) for a in np.linspace(2.6, -2.6, 8)], .06, mat, 5), .8)]
def skullp(x, y, z, s=1., ry=0.):      # about 2 wide, looking towards +Z
    f = Field((-1.15, 1.15), (-.1, 2.2), (-1.4, 1.3), .06); A = np.abs(f.X); d = f.ball((0, 1.28, -.18), .86, (.94, .92, 1.16)); d = smin(d, f.box((0, .62, .50), (.36, .42, .36), .22), .35); d = smin(d, np.sqrt((A - .55) ** 2 + (f.Y - .82) ** 2 + (f.Z - .50) ** 2) - .20, .25)
    d = smax(d, -(np.sqrt(((A - .33) / 1.1) ** 2 + (f.Y - 1.02) ** 2 + ((f.Z - .92) / 1.3) ** 2) - .235), .08); d = smax(d, -(np.sqrt((f.X / .8) ** 2 + ((f.Y - .68) / 1.2) ** 2 + ((f.Z - .95) / 1.4) ** 2) - .13), .05); d = np.maximum(d, .02 - f.Y)
    def tc(X, Y, Z): a = np.abs(X); c = np.tile((.88, .83, .70), (len(X), 1)); c = lay(c, (.10, .07, .05), step(.27, .17, np.sqrt((a - .33) ** 2 + (Y - 1.02) ** 2)) * step(.45, .6, Z)); c = lay(c, (.12, .08, .06), step(.15, .08, np.sqrt(X ** 2 + ((Y - .68) * .8) ** 2)) * step(.6, .7, Z)); return lay(c, (.42, .34, .24), .8 * step(.05, .02, np.abs(Y - .30)) * step(.5, .7, Z))
    p = solid(f, d, 'bone', 620, sym=False, longest=.5, hard=70).tint(tc); return at([p] + [bx((i * .12, .34, .865 - abs(i) * .018), (.018, .26, .03), 'black', skip=('-z',)) for i in range(-2, 3)], x, y, z, ry, s)
def openbook(x, y, z, w=3.6, d=2.6, c=RED, ry=0.):
    out = [col(bx((0, .06, 0), (w + .2, .12, d + .2), 'hide'), c)]
    for s in (-1, 1): X = np.linspace(0, w / 2, 7); P = [[(s * q, .12 + .30 * (math.sin(min(1, q / (w / 2) * 1.25) * PI * .62) ** .6 if q > 0 else 0) * (1 - .55 * q / (w / 2)), zz) for q in X] for zz in (-d / 2, d / 2)]; out.append(lit(sheet(P, 'paper'), .9)); out.append(lit(grid_part([[(s * w / 2, .1, zz) for zz in (-d / 2, d / 2)], [(s * w / 2, .27, zz) for zz in (-d / 2, d / 2)]], 'paper', 30, s < 0), .8))
    for s in (-1, 1):
        for i in range(6): out.append(lit(bx((s * w * .27, .395 - .01 * (i % 2), -d * .36 + i * d * .14), (w * .30 * (1, .8, .95)[i % 3], .012, .06), 'black', skip=('-y', '-x', '+x', '-z', '+z')), .9))
    return at(out, x, y, z, ry)


# ------------------------------------------------------------------ dining room
def dtable():      # top 22 x 8 up to 4.75; runner on top
    out = [rbox((0, 4.52, 0), (22, .46, 8), .18, 'mahx', 2), lit(rbox((0, 4.22, 0), (21.4, .22, 7.4), .08, 'mahx'), .8)] + [lit(bx((0, 3.75, s * 3.25), (19.4, .85, .22), 'mahx'), .7) for s in (-1, 1)] + [lit(bx((s * 10.0, 3.75, 0), (.22, .85, 6.2), 'maho'), .7) for s in (-1, 1)]
    for x in (-10, 10):
        for z in (-3.2, 3.2): out += [lit(rbox((x, 3.75, z), (.95, .9, .95), .08, 'maho'), .8), leg(x, z, 3.35, .5)]
    n = 57; X = np.linspace(-9, 9, n); e = 2.0 + .16 * np.abs(np.sin((X + 9) / 18 * PI * 14)); out.append(lit(sheet([[(x, 4.775, s * k) for x, k in zip(X, e)] for s in (-1, 1)], 'cloth', np.tile(CREAM, (2, n, 1))), 1))
    for s in (-1, 1): out.append(lit(col(bx((0, 4.785, s * 1.55), (18, .012, .14), 'satin', skip=('-y', '-x', '+x', '-z', '+z')), RED), 1)); out += [lit(col(bx((s * 9.18, 4.78, z), (.40, .03, .10), 'satin'), (.72, .55, .26)), 1) for z in np.linspace(-1.8, 1.8, 10)]
    return out
def dchair():      # back towards +X at x = 1.6, 9.4 high
    out = [rbox((0, 2.45, 0), (3.3, .42, 3.5), .12, 'mahx'), col(rbox((-.1, 2.85, 0), (2.9, .55, 3.1), .25, 'cloth', 2), RED)]
    for z in (-1.42, 1.42):
        out += [leg(-1.35, z, 2.3, .24), tube([(1.2, 0, z), (1.42, 1.4, z), (1.45, 2.6, z), (1.62, 5.5, z), (1.95, 8.7, z)], [.18, .22, .24, .22, .20], 'maho', 8), lathe([(8.6, .24), (8.75, .34), (9.0, .36), (9.25, .22), (9.55, .0)], 'maho', 9, 'y', (1.98, 0, z)), lit(tube([(-1.35, 2.5, z), (-1.35, 4.0, z), (-1.6, 4.65, z), (-.4, 4.75, z), (1.55, 4.9, z)], [.16, .17, .22, .24, .17], 'maho', 7, round_=.4), .8)]
        out.append(lit(tube([(-1.35, .8, z), (1.3, .8, z)], .13, 'mahx', 6), .7))
    M = rot('z', -.105); back = [rbox((0, 6.1, 0), (.42, 5.0, 2.7), .12, 'maho'), col(rbox((-.22, 6.0, 0), (.36, 3.7, 1.95), .17, 'cloth'), RED)] + [lit(ball((-.22, y, z), .10, 'brass', 6, 4), .9) for z in (-1.12, 1.12) for y in np.linspace(4.4, 7.6, 3)]
    crest = extr([(-1.35, 8.5), (1.35, 8.5), (1.3, 8.95), (.75, 9.2), (.3, 9.75), (0, 10.0), (-.3, 9.75), (-.75, 9.2), (-1.3, 8.95)], -.2, .2, 'maho').moved(rot('y', PI / 2)); trefoil = [lit(disc(.26, .05, 'black', 9, 'x', (-.22, 9.2, 0)), .8)]
    return out + [lit(p.moved(M, (1.02, 0.0, 0)), max(p.lit, .6)) for p in back + [crest] + trefoil]
def setting():      # plate with a gold rim, goblet, cutlery, napkin; table top at y = 0
    out = [lathe([(0, .55), (.06, .62), (.16, 1.18), (.20, 1.22), (.20, 1.14), (.11, .72), (.09, 0)], 'china', 24, 'y', angle=40), lit(lathe([(.205, 1.22), (.21, 1.17), (.19, 1.10)], 'gilt', 24, 'y'), 1), lathe([(0, 0), (0, .52), (.08, .50), (.18, .14), (.9, .10), (1.05, .20), (1.2, .42), (1.6, .58), (2.1, .62), (2.1, .56), (1.6, .50), (1.45, 0)], 'gilt', 14, 'y', (1.8, 0, -.2), 45), lit(col(disc(.52, .02, 'gloss', 14, 'y', (1.8, 1.72, -.2)), (.34, .02, .05)), 1)]
    for x, w in ((-1.5, .16), (-1.75, .16), (1.42, .13)): out += [lit(rbox((x, .05, .35), (.10, .06, 1.1), .03, 'steel'), .9), lit(rbox((x, .06, -.45), (w, .05, .7), .02, 'steel'), .9)]
    return out + [lit(col(rbox((-2.15, .07, .1), (.55, .12, 1.3), .05, 'cloth'), CREAM), .9)]
def candelabra():      # cups at x = 0 (5.2) and +-1.6, +-3.2 (4.0); flame centres 2.7 above the cups' rim
    out = [lathe([(0, 0), (0, 1.5), (.14, 1.55), (.3, 1.2), (.42, .55), (.7, .30), (1.0, .42), (1.2, .30), (1.9, .24), (2.3, .46), (2.6, .34), (2.8, .22), (4.6, .19), (4.9, .30), (5.0, .20)], 'brass', 18, 'y', angle=40)]
    for s in (-1, 1): out += [tube([(0, 2.5, 0), (s * .7, 2.25, 0), (s * 1.35, 2.5, 0), (s * 1.6, 3.2, 0), (s * 1.6, 3.9, 0)], .13, 'brass', 8, round_=.35), tube([(0, 2.45, 0), (s * 1.2, 1.7, 0), (s * 2.6, 1.9, 0), (s * 3.2, 2.9, 0), (s * 3.2, 3.9, 0)], .14, 'brass', 8, round_=.5), lit(ball((s * .75, 1.85, 0), .2, 'brass', 7, 5), .8)]
    for i, x in enumerate((-3.2, -1.6, 0, 1.6, 3.2)): y = 5.0 if x == 0 else 3.8; out += [lathe([(y, .12), (y + .12, .52), (y + .2, .62), (y + .16, .45), (y + .1, .32), (y + .42, .34), (y + .42, .2)], 'brass', 12, 'y', (x, 0, 0), 40)] + candle(x, y + .25, 0, 2.55, .28, i, fl=1.25)
    return out
def sideboard():      # 14 x 3.6 x 3.4, doors on both sides; things on top at y = 3.65
    out = [rbox((0, 3.46, 0), (14.4, .34, 3.7), .12, 'mahx'), bx((0, 1.9, 0), (13.6, 2.9, 3.1), 'mahx', skip=('+y',)), rbox((0, .25, 0), (14.1, .5, 3.4), .1, 'mahx')]
    for s in (0, PI):
        q = [raised(x, 1.72, 1.55, 3.9, 2.1, 'maho', .2, .4) for x in (-4.6, 4.6)] + [raised(0, y, 1.55, 4.4, .95, 'mahx', .16, .2) for y in (1.2, 2.3)] + [knob(x, 1.75, 1.72, .16) for x in (-2.9, 2.9)] + [knob(x, y, 1.70, .14) for x in (-1.1, 1.1) for y in (1.2, 2.3)]; out += [lit(p, .8) for p in at(q, ry=s)]
    out += [lit(col(bx((0, 3.64, 0), (8.4, .03, 2.5), 'cloth'), CREAM), 1)]; return out + skullp(-4, 3.63, 0, 1.05, .3) + holder(4, 3.63, 0) + candle(4, 3.75, 0, 1.6, .30, 1) + [lathe([(3.65, 0), (3.65, .55), (3.8, .62), (4.6, .72), (5.0, .5), (5.3, .22), (6.1, .18), (6.2, .26), (6.25, 0)], 'gloss', 14, 'y', (1.4, 0, -.4), 45)]
def fireplace():      # 13.4 wide, front at z = 1.4; fire in the middle
    out = [bx((s * 4.75, 3.6, -.1), (2.5, 7.2, 1.9), 'marble') for s in (-1, 1)] + [bx((0, 6.15, -.1), (7.2, 2.1, 1.9), 'marble'), rbox((0, 7.5, .05), (13.4, .5, 2.7), .12, 'marble'), rbox((0, 7.1, .0), (12.6, .35, 2.3), .1, 'marble'), rbox((0, .14, .55), (13.2, .28, 3.0), .08, 'stone')]
    for s in (-1, 1): out += [lathe([(.3, .66), (.6, .68), (.75, .5), (1.0, .46), (5.6, .40), (5.8, .52), (6.0, .66), (6.5, .7), (6.9, .75)], 'marble', 12, 'y', (s * 4.75, 0, .95), 40)]
    a = np.linspace(0, PI, 13); arch = [(3.45 * cos(t), 3.1 + 1.9 * sin(t)) for t in a]; P = [(3.45, .28)] + arch + [(-3.45, .28)]; O = [(3.6, .28)] + [(3.6 * np.clip(1.25 * cos(t), -1, 1), 3.1 + 2.25 * np.clip(1.3 * sin(t), 0, 1)) for t in a] + [(-3.6, .28)]
    out += [lit(grid_part([[(x, y, .86) for x, y in P], [(x, y, .86) for x, y in O]], 'marble', 30, True), .8), col(lit(grid_part([[(x, y, -.7) for x, y in P], [(x, y, .86) for x, y in P]], 'stone', 50, True), .35), (.20, .13, .11)), col(lit(bx((0, 2.6, -.72), (6.9, 4.8, .05), 'stone', skip=('-z',)), .45), (.16, .10, .09)), lit(rbox((0, 5.6, .98), (1.3, 1.25, .3), .12, 'marble', 2), .9), lit(raised(-2.6, 6.45, .85, 2.6, .8, 'marble', .1, .12), .9), lit(raised(2.6, 6.45, .85, 2.6, .8, 'marble', .1, .12), .9)]
    for x, z, r in ((-.2, .3, .30), (.3, .75, .28)): out += [lit(col(lathe([(-2.0, 0), (-2.0, r), (2.0, r * .9), (2.0, 0)], 'planks', 8, 'x', (x, .85, z)), (.24, .13, .08)), .7)]
    out += [lit(col(lathe([(-1.7, 0), (-1.7, .26), (1.7, .24), (1.7, 0)], 'planks', 8, 'x').moved(rot('y', .5) @ rot('z', .12), (.1, 1.32, .5)), (.26, .14, .08)), .7), lit(col(rbox((0, .48, .5), (3.6, .3, .9), .12, 'ember', 2), (1, .28, .05)), 1)]
    for x in (-1.7, 1.7): out += [lit(tube([(x, .3, 1.35), (x, 1.5, 1.35)], .12, 'iron', 6), .9), lit(ball((x, 1.62, 1.35), .2, 'brass', 8, 6), 1), lit(bx((x, .62, .6), (.14, .14, 1.4), 'iron'), .8)]
    for x, y, z, s in ((-.9, 1.75, .55, 2.0), (-.1, 2.1, .4, 2.6), (.8, 1.7, .6, 1.9), (-.45, 1.45, .95, 1.3), (.4, 1.5, .95, 1.4)): out.append(flame(x, y, z, s))
    out += [lathe([(7.75, 0), (7.75, .42), (7.9, .45), (8.1, .16), (8.8, .14), (8.95, .32), (9.0, .2)], 'brass', 10, 'y', (x, 0, .1)) for x in (-5.4, 5.4)]; return out + [q for x in (-5.4, 5.4) for q in candle(x, 8.95, .1, 1.1, .2, x, fl=.01)[:1]]


# ------------------------------------------------------------------ stair hall
def clock():      # longcase clock, 27.6 high; the painted face sits at y = 21, z = 2.25, the pendulum swings between z = .4 and 1.4 below y = 16
    out = [rbox((0, .3, 0), (6.4, .6, 4.5), .12, 'mahx'), bx((0, 1.75, 0), (5.9, 2.4, 4.0), 'mahx', skip=('-y',)), lit(raised(0, 1.75, 2.0, 4.6, 1.8, 'mahx', .2, .3), .9), rbox((0, 3.05, 0), (6.2, .3, 4.3), .12, 'mahx')]
    out += [bx((0, 10, -1.0), (5.0, 13.8, 1.4), 'maho', skip=('-y', '+y')), col(lit(bx((0, 10, -.27), (4.2, 13.4, .05), 'any', skip=('-z',)), .5), (.12, .055, .035))] + [bx((s * 2.3, 10, .55), (.42, 13.8, 2.3), 'maho', skip=('-y', '+y')) for s in (-1, 1)] + [lit(bx((0, y, .7), (4.4, h, 2.0), 'mahx'), .8) for y, h in ((3.6, .8), (16.4, 1.0))] + [lit(leg(s * 2.55, 1.55, 13.4, .28, y=3.3, n=8), .8) for s in (-1, 1)]
    for x, y in ((-1.25, 12.6), (1.25, 11.2)): out += [lit(lathe([(y - 1.1, 0), (y - 1.1, .32), (y + 1.1, .34), (y + 1.25, .1), (y + 1.25, 0)], 'brass', 10, 'y', (x, 0, .1)), .8), lit(tube([(x, y + 1.2, .1), (x, 16.2, .1)], .04, 'brass', 4), .7)]
    out += [rbox((0, 17.1, 0), (6.2, .5, 4.4), .14, 'mahx'), bx((0, 20.7, -.1), (5.9, 6.9, 4.1), 'maho', skip=('-y', '+y')), mould(5.0, 5.4, [(.35, 1.95), (.35, 2.25), (.15, 2.42), (0, 2.38), (-.02, 2.0)], 'maho', 0, 20.9)]
    out += [lit(lathe([(2.18, 2.72), (2.34, 2.66), (2.42, 2.52), (2.36, 2.40), (2.27, 2.38)], 'brass', 32, 'z', (0, 21, 0), 50), 1)] + [lit(col(ball((x, y, 2.05), .34, 'brass', 7, 5, (1, 1, .5)), GOLD), .9) for x in (-2.15, 2.15) for y in (18.7, 23.3)]
    out += [lit(lathe([(17.4, .26), (17.6, .34), (17.8, .24), (23.4, .22), (23.6, .34), (23.9, .3)], 'maho', 8, 'y', (s * 2.95, 0, 1.95)), .9) for s in (-1, 1)] + [rbox((0, 24.35, 0), (6.9, .6, 4.9), .2, 'mahx')]
    for s in (-1, 1): out.append(lit(extr([(0, 24.6), (3.3, 24.6), (3.3, 24.95), (2.4, 25.5), (1.3, 26.6), (.75, 26.9), (.5, 26.5), (.75, 26.0), (0, 25.2)][::1] if s > 0 else [(-0, 25.2), (-.75, 26.0), (-.5, 26.5), (-.75, 26.9), (-1.3, 26.6), (-2.4, 25.5), (-3.3, 24.95), (-3.3, 24.6), (0, 24.6)], 1.2, 2.2, 'maho'), .8))
    out += [lathe([(25.0, .3), (25.9, .3), (26.1, .5), (26.6, .52), (26.9, .3), (27.6, 0)], 'brass', 10, 'y', (0, 0, 1.7))] + [lathe([(24.6, .25), (24.8, .36), (25.3, .34), (26.0, 0)], 'brass', 8, 'y', (s * 3.1, 0, 1.7)) for s in (-1, 1)]; return out
def pendulum():      # hangs from the origin, bob at y = -5.6
    return [lit(tube([(0, 0, 0), (0, -5.2, 0)], .07, 'brass', 6), .9), lit(lathe([(-.12, 0), (-.1, .55), (0, .66), (.1, .55), (.16, 0)], 'brass', 20, 'z', (0, -5.6, 0), 60), 1), lit(knob(0, -6.35, -.1, .1), .9)]
def piano():      # upright, 13 wide, 9.5 high, keys towards +Z; the back (cloth and posts) faces -Z
    out = [bx((0, 4.6, -.2), (13, 8.9, 3.7), 'maho'), rbox((0, 9.2, -.1), (13.5, .4, 4.4), .12, 'mahx'), rbox((0, .3, .2), (13.2, .6, 4.8), .12, 'mahx'), rbox((0, 3.95, 3.0), (13.0, .5, 3.0), .12, 'mahx')] + [rbox((s * 6.25, 4.6, 3.0), (.5, 1.1, 3.0), .12, 'maho') for s in (-1, 1)]
    out += [lit(col(bx((0, 4.45, 3.3), (11.9, .42, 2.3), 'gloss'), (.93, .90, .82)), .9)] + [lit(col(bx((-5.95 + i * 11.9 / 21, 4.665, 3.3), (.03, .012, 2.3), 'any', skip=('-y',)), (.12, .10, .09)), .9) for i in range(1, 21)]
    for i in range(21):
        if i % 7 not in (2, 6): out.append(lit(rbox((-5.95 + (i + 1) * 11.9 / 21, 4.78, 2.75), (.30, .30, 1.35), .07, 'ink'), .9))
    out += [lit(col(bx((0, 4.72, 2.1), (11.9, .06, .1), 'cloth'), RED), .9)] + [lit(raised(x, 6.9, 1.65, 3.8, 3.0, 'maho', .2, .35), .9) for x in (-4.3, 0, 4.3)] + [leg(s * 6.2, 4.15, 3.8, .42) for s in (-1, 1)] + [lit(bx((0, 5.45, 2.35), (6.4, .16, .7), 'mahx'), .9)]
    out += [lit(col(bx((x, 6.55, 2.32), (2.6, 2.1, .04), 'paper', rot('x', -.16)), CREAM), 1) for x in (-1.36, 1.36)] + [lit(bx((x, 5.85 + k * .32, 2.45 - (5.85 + k * .32 - 6.55) * .16), (2.0, .05, .02), 'black', rot('x', -.16)), 1) for x in (-1.36, 1.36) for k in range(5)]
    out += [lit(rbox((x, .45, 2.9), (.4, .14, 1.0), .06, 'brass'), .8) for x in (-.6, .6)]
    # back
    out += [col(lit(bx((0, 4.7, -2.08), (12.0, 7.6, .04), 'cloth', skip=('+z',)), .8), (.38, .14, .15))] + [lit(bx((x, 4.6, -2.2), (.55, 8.4, .34), 'maho', skip=('+z',)), .8) for x in (-6.1, -3.05, 0, 3.05, 6.1)] + [lit(bx((0, y, -2.16), (12.6, .5, .26), 'mahx', skip=('+z',)), .8) for y in (.9, 8.5)]
    for x in (-4.5, 4.5): out += holder(x, 9.38, 0, .6) + candle(x, 9.5, 0, 1.5, .28, x, fl=1 if x > 0 else .01)
    return out + [col(lathe([(9.4, 0), (9.4, .5), (9.7, .62), (10.6, .75), (11.2, .42), (11.6, .5), (11.7, .4)], 'gloss', 14, 'y', (1.2, 0, 0), 45), (.16, .24, .40))]
def fern():      # pot 2.4 wide, fronds to about 6; drawn from both sides
    out = [lathe([(0, 0), (0, 1.5), (.2, 1.6), (2.8, 2.15), (3.0, 2.4), (3.6, 2.45), (3.6, 2.2), (3.2, 2.1), (3.2, 0)], 'clay', 20, 'y', angle=35), lit(col(disc(2.1, .1, 'any', 16, 'y', (0, 3.2, 0)), (.12, .08, .06)), .9)]; V, F, C = [], [], []; g = np.random.default_rng(13)
    for k in range(19):
        a = k * 2.4 + g.uniform(-.2, .2); L = g.uniform(4.2, 6.4); up = 1.45 - .8 * (k / 19) + g.uniform(-.1, .1); x = .3; y = 3.2; n = 9; P = []
        for i in range(n + 1): P.append((x, y)); up -= .16 + .06 * i / n; x += cos(up) * L / n; y += sin(up) * L / n
        R = rot('y', -a)
        for i in range(1, n):
            (x0, y0), (x1, y1) = P[i], P[i + 1]; w = 1.15 * math.sin(PI * min(1, .25 + .72 * i / n)) ** .8 * (1.05 - .55 * i / n)
            for s in (-1, 1):
                q = np.array([(x0, y0, 0), (x0 + (x1 - x0) * .7, y0 + (y1 - y0) * .7, 0), (x1 + .22, y1 - .12, s * w), (x0 + .25, y0 + .02, s * w * .62)]) @ R.T; j = len(V); V += list(q); F += [[j, j + 1, j + 2], [j, j + 2, j + 3]] if s < 0 else [[j, j + 2, j + 1], [j, j + 3, j + 2]]; c = np.array((.24, .42, .17)) * (1.25 - .5 * (i < 3)) * g.uniform(.85, 1.15); C += [c * .8, c * .85, c * 1.35, c * 1.1]
    p = smooth_part(V, F, 'leafy', 20); p.lit = .55; Vq = np.array(V); idx = [int(np.abs(Vq - v).sum(1).argmin()) for v in p.V]; p.C = np.clip(np.array(C)[np.array(idx)][p.F], 0, 1); return out + [p]
def raven():      # marble pedestal 7.2 high and the bird on it, looking towards +X
    out = [rbox((0, .35, 0), (4.4, .7, 4.4), .12, 'marble'), lathe([(.65, 2.0), (.95, 2.05), (1.2, 1.6), (1.5, 1.2), (1.8, 1.15), (5.4, .98), (5.6, 1.25), (5.75, 1.15), (6.0, 1.7), (6.3, 1.9)], 'marble', 20, 'y', angle=35), rbox((0, 6.75, 0), (4.0, .85, 4.0), .14, 'marble')]
    f = Field((-4.8, 4.0), (7.3, 12.4), (-1.6, 1.6), .1); d = chain(f, [(-1.8, 8.75, 0, .62), (-.3, 9.05, 0, 1.12), (.75, 9.75, 0, 1.05), (1.35, 10.75, 0, .72), (1.65, 11.25, 0, .74)], .5); tail = f.box((-3.1, 8.35, 0), (1.5, .16, .62), .12, .26); d = smin(d, tail, .5)
    w = np.sqrt(((f.X + .75) * .92 + (f.Y - 9.0) * .39) ** 2 / 2.3 ** 2 + ((f.Y - 9.0) * .92 - (f.X + .75) * .39) ** 2 / .85 ** 2 + ((np.abs(f.Z) - .82) / .42) ** 2) - 1; d = smin(d, w * .42, .15); d = smin(d, chain(f, [(1.9, 11.25, 0, .48), (2.75, 11.12, 0, .30), (3.45, 10.78, 0, .06)], .1), .2)
    b = solid(f, d, 'ink', 1000, hard=70, longest=1.2).tint(lambda x, y, z: lay(np.tile((.075, .07, .11), (len(x), 1)) * (1 + .5 * np.clip(np.sin(x * 5 + y * 3), 0, 1))[:, None], (.20, .19, .20), step(2.15, 2.3, x) * step(10.4, 10.6, y))); out.append(b)
    for s in (-1, 1):
        out += [lit(ball((2.0, 11.42, s * .56), .17, 'glim', 8, 6), 1), tube([(-.1, 8.4, s * .45), (.05, 7.6, s * .5), (.05, 7.28, s * .5)], .13, 'black', 6)]; out[-2].C = np.tile((1, .74, .16), (len(out[-2].F), 3, 1))
        out += [lit(tube([(.05, 7.25, s * .5), (.05 + .75 * cos(q), 7.22, s * .5 + .75 * sin(q))], .08, 'black', 4), .8) for q in (-.4, 0, .4, PI)]
    return out
def baluster(): return [lathe([(0, .30), (.22, .30), (.26, .17), (.42, .15), (.75, .27), (1.1, .30), (1.5, .17), (1.9, .13), (2.1, .22), (2.2, .15), (2.35, .28), (2.6, .28)], 'white', 8, 'y', angle=45)]
def newel(): return [rbox((0, .5, 0), (1.9, 1.0, 1.9), .12, 'maho'), rbox((0, 2.8, 0), (1.45, 4.0, 1.45), .1, 'maho')] + [lit(p, .9) for k in range(4) for p in at([raised(0, 2.8, .72, .9, 2.8, 'maho', .12, .16)], ry=k * PI / 2)] + [rbox((0, 4.9, 0), (2.0, .4, 2.0), .12, 'maho'), lathe([(5.05, .7), (5.2, .45), (5.35, .5), (5.55, .85), (6.0, 1.08), (6.45, .95), (6.8, .5), (6.95, .28), (7.15, .3), (7.3, 0)], 'maho', 18, 'y', angle=60)]


# ------------------------------------------------------------------ hall
def halltable():      # 8 x 3.4, top at y = 4.45; vase with dead branches, candle, letters
    out = [rbox((0, 4.25, 0), (8, .4, 3.4), .14, 'mahx', 2), lit(bx((0, 3.75, 0), (7.0, .7, 2.6), 'mahx'), .8), lit(raised(0, 3.75, 1.3, 3.0, .5, 'mahx', .1, .1), .9), lit(knob(0, 3.75, 1.4, .13), 1), lit(rbox((0, .9, 0), (6.6, .22, 2.4), .08, 'mahx'), .7)] + [leg(x, z, 3.6, .3) for x in (-3.4, 3.4) for z in (-1.2, 1.2)]
    out += [col(lathe([(4.45, 0), (4.45, .62), (4.6, .72), (5.1, .95), (5.7, 1.05), (6.3, .8), (6.7, .5), (7.0, .55), (7.15, .72), (7.15, .6), (6.7, .38), (6.7, 0)], 'gloss', 20, 'y', (-2, 0, 0), 45), (.22, .30, .46)), lit(col(lathe([(5.5, 1.045), (5.75, 1.065), (5.9, 1.03)], 'gloss', 20, 'y', (-2, 0, 0)), GOLD), 1)]
    g = np.random.default_rng(5)
    for k in range(6):
        a = k * 1.05 + .3; p = np.array([-2, 6.7, 0.]); d = np.array([.28 * cos(a), 1, .28 * sin(a)]); P = [p]
        for i in range(4): p = p + d * (.95 - .1 * i); d = d + np.array([.16 * cos(a) + g.uniform(-.3, .3), 0, .16 * sin(a) + g.uniform(-.3, .3)]); P.append(p)
        out.append(lit(col(tube(P, [.07, .06, .05, .04, .02], 'any', 5), (.20, .13, .09)), .8))
        for i in (2, 3): e = g.uniform(-.7, .7, 3); out.append(lit(col(tube([P[i], P[i] + np.array([e[0], .55, e[2]])], [.045, .015], 'any', 4), (.20, .13, .09)), .8));
        out.append(lit(col(ball(P[4], .11, 'any', 5, 3), (.46, .10, .10)), 1))
    return out + holder(2.5, 4.45, 0) + candle(2.5, 4.55, 0, 1.6, .3, 2) + [lit(col(bx((.4, 4.47 + .03 * i, .3), (1.5, .03, 1.0), 'paper', rot('y', .3 * i - .3)), CREAM), 1) for i in range(3)] + [lit(col(disc(.17, .06, 'gloss', 8, 'y', (.4, 4.57, .3)), (.55, .06, .07)), 1)]
def coatstand():      # pole with hooks, cloak and top hat; 15.3 high
    out = [lathe([(.8, .3), (1.6, .42), (1.8, .30), (6, .27), (12.4, .24), (12.7, .4), (13, .3), (13.0, 0)], 'maho', 10, 'y')] + [tube([(.25 * cos(a), 1.7, .25 * sin(a)), (1.0 * cos(a), 1.5, 1.0 * sin(a)), (1.7 * cos(a), .5, 1.7 * sin(a)), (2.2 * cos(a), .16, 2.2 * sin(a))], .17, 'maho', 7) for a in (.3, 2.4, 4.5)]
    for k in range(4): a = k * PI / 2 + .5; out += [tube([(.2 * cos(a), 11.6, .2 * sin(a)), (1.1 * cos(a), 11.2, 1.1 * sin(a)), (1.55 * cos(a), 11.9, 1.55 * sin(a))], .11, 'brass', 6), lit(ball((1.55 * cos(a), 12.0, 1.55 * sin(a)), .17, 'brass', 7, 5), .9)]
    n = 37; A = np.linspace(0, TAU, n); P = []; T = []
    for y, r, w in ((11.9, .35, 0), (11.6, .75, .04), (10.6, 1.15, .09), (8.6, 1.45, .13), (6.2, 1.75, .17), (4.2, 1.95, .2)): f_ = np.sin(A * 9) * w * r; P.append([((r + q) * cos(a) * 1.15, y - (.35 * abs(sin(a * 4.5)) if y < 5 else 0), (r + q) * sin(a) * .85 + .55) for a, q in zip(A, f_)]); T.append([np.array((.13, .12, .20)) * (1 + 2.2 * q / r) for q in f_])
    c = grid_part(P[::-1], 'cloth', 70); c.C = np.clip(np.array(T[::-1]).reshape(-1, 3)[c.F], 0, 1) if len(c.V) == 6 * n else np.tile((.13, .12, .20), (len(c.F), 3, 1)); out += [lit(c, .5), lit(col(ball((0, 11.4, 1.35), .18, 'brass', 7, 5), GOLD), 1)]
    return out + [col(lathe([(13.0, 0), (13.0, 1.5), (13.12, 1.72), (13.25, 1.6), (13.2, .95), (13.5, .86), (14.9, .98), (15.15, .9), (15.2, 0)], 'satin', 20, 'y', angle=40), (.11, .105, .13)), lit(col(lathe([(13.25, .92), (13.75, .90)], 'satin', 20, 'y'), RED), 1)]
def door():      # leaf 9 high along Z from 0 to 8, outside towards +X
    M = rot('y', PI / 2); q = [bx((4, 4.5, 0), (8, 9, .5), 'any')] + [raised(x, y, .25, 2.9, h, 'any', .14, .3) for x in (2.2, 5.8) for y, h in ((2.0, 2.9), (6.4, 4.2))]; q += [raised(8 - x, y, .25, 2.9, h, 'any', .14, .3).moved(rot('y', PI), (8, 0, 0)) for x in (2.2, 5.8) for y, h in ((2.0, 2.9), (6.4, 4.2))]
    q = [col(p, (.40, .09, .15)) for p in q] + [knob(.8 if s > 0 else 7.2, 4.3, .25, .26).moved(rot('y', 0 if s > 0 else PI), (0 if s > 0 else 8, 0, 0)) for s in (1, -1)] + [lit(tube([(4 + .55 * sin(a), 6.2 - .55 * cos(a), .5) for a in np.linspace(-2.4, 2.4, 9)], .10, 'brass', 6), .9), lit(ball((4, 6.75, .42), .26, 'brass', 8, 6), .9), lit(rbox((4, 4.2, .27), (1.5, .4, .1), .04, 'brass'), .9)]
    return [lit(p.moved(M, (.3, 0, 8)), .8) for p in q]
def lantern():      # 1.8 wide, 3.9 high, warm glass
    out = [rbox((0, .15, 0), (1.9, .3, 1.9), .08, 'iron'), rbox((0, 2.42, 0), (1.8, .22, 1.8), .07, 'iron'), lit(col(bx((0, 1.32, 0), (1.3, 2.0, 1.3), 'flame', skip=('-y', '+y')), (1, .62, .24)), 1), lathe([(2.5, 1.42), (2.62, 1.40), (3.2, .5), (3.35, .55), (3.5, .2), (3.6, 0)], 'iron', 4, 'y', angle=20).moved(rot('y', PI / 4)), lit(tube([(.32 * cos(a), 3.72 + .3 * sin(a), 0) for a in np.linspace(-.4, PI + .4, 9)], .07, 'iron', 5), .8)]
    out += [bx((x, 1.3, z), (.2, 2.1, .2), 'iron') for x in (-.72, .72) for z in (-.72, .72)]
    for k in range(4): out += [lit(p, .9) for p in at([bx((0, 1.35, .70), (1.3, .08, .06), 'iron'), bx((0, 1.35, .70), (.08, 2.0, .06), 'iron')], ry=k * PI / 2)]
    return out + [flame(0, 1.35, z, 1.3) for z in ()]


# ------------------------------------------------------------------ kitchen
def range_():      # iron range 14.6 x 5.6, hob at y = 6.85, pipe at x = 5; the fire shows behind the grate at x = -3.5
    out = [bx((0, 3.6, 0), (14, 5.6, 5), 'iron', skip=('+y',)), rbox((0, 6.6, 0), (14.6, .5, 5.6), .14, 'iron'), rbox((0, .55, .1), (14.3, .5, 5.3), .12, 'iron')] + [lathe([(0, .4), (.1, .5), (.5, .3), (.6, .45)], 'iron', 8, 'y', (x, 0, z)) for x in (-6.5, 6.5) for z in (-2, 2)]
    out += [lit(col(bx((-3.5, 3.1, 2.52), (4.2, 3.0, .04), 'ember', skip=('-z',)), (1, .36, .07)), 1), mould(4.2, 3.0, [(.5, 2.5), (.5, 2.72), (.1, 2.82), (0, 2.7), (0, 2.5)], 'iron', -3.5, 3.1)] + [lit(tube([(x, 1.6, 2.72), (x, 4.6, 2.72)], .10, 'iron', 6), .9) for x in np.linspace(-5.1, -1.9, 7)]
    out += [lit(raised(2.0, 3.2, 2.5, 4.4, 4.0, 'iron', .3, .3), .9), lit(raised(5.6, 4.3, 2.5, 1.9, 1.7, 'iron', .24, .2), .9), lit(raised(5.6, 2.1, 2.5, 1.9, 1.9, 'iron', .24, .2), .9), lit(tube([(.4, 4.6, 2.75), (.4, 4.6, 3.05), (3.6, 4.6, 3.05), (3.6, 4.6, 2.75)], .10, 'brass', 7, round_=.12), .9), lit(tube([(-7.0, 6.1, 3.15), (7.0, 6.1, 3.15)], .12, 'brass', 7), .9)] + [lit(ball((x, 6.1, 3.15), .2, 'brass', 7, 5), .9) for x in (-7, 7)] + [lit(knob(x, y, 2.7, .15), 1) for x, y in ((5.0, 4.3), (5.0, 2.1))]
    out += [lathe([(6.8, 1.35), (6.93, 1.35), (6.95, 1.2), (6.9, 1.1), (6.92, 0)], 'iron', 20, 'y', (x, 0, .4)) for x in (-5, -1.6)] + [lathe([(6.8, 1.15), (7.1, 1.1), (7.2, .82), (12.0, .8), (12.05, .92), (12.5, .92), (12.55, .8), (20, .8), (20, 0)], 'iron', 14, 'y', (5, 0, -1.5), 35)]
    # pot with a lid, kettle
    out += [col(lathe([(6.95, 0), (6.95, 1.6), (7.15, 1.8), (9.0, 1.9), (9.1, 2.0), (9.2, 1.9), (9.5, 1.2), (9.75, .3), (9.9, .22), (10.1, .32), (10.25, 0)], 'steel', 20, 'y', (1.9, 0, .4), 40), (.62, .34, .20))] + [lit(tube([(1.9 + s * 1.85, 8.5, 0.0), (1.9 + s * 2.35, 8.55, .1), (1.9 + s * 2.35, 8.55, .7), (1.9 + s * 1.85, 8.5, .8)], .11, 'brass', 6, round_=.15), .9) for s in (-1, 1)]
    c = (.24, .36, .44); out += [col(lathe([(6.95, 0), (6.95, 1.35), (7.1, 1.55), (7.9, 1.5), (8.7, 1.05), (9.0, .6), (9.1, .55), (9.25, .2), (9.45, .22), (9.55, 0)], 'gloss', 18, 'y', (-1.6, 0, .4), 45), c), col(tube([(-2.9, 7.6, .4), (-3.6, 8.1, .4), (-3.9, 8.8, .4)], [.32, .22, .15], 'gloss', 8), c), lit(tube([(-1.6 + 1.25 * cos(a), 8.6 + 1.5 * sin(a), .4) for a in np.linspace(.25, PI - .25, 9)], .10, 'brass', 6), .9)]
    return out
def ktable():      # 14 x 8, top at y = 4.5; pie at x = -3, board and rolling pin
    c = (.60, .43, .27); out = [col(rbox((0, 4.25, -2.68 + i * 2.68), (14, .5, 2.62), .12, 'oakx'), np.array(c) * k) for i, k in enumerate((1, .92, 1.06))] + [lit(bx((0, 3.65, s * 3.1), (12.6, .8, .3), 'oakx'), .7) for s in (-1, 1)] + [lit(bx((s * 6.1, 3.65, 0), (.3, .8, 6.0), 'oak'), .7) for s in (-1, 1)] + [lathe([(0, .3), (.4, .42), (.6, .32), (2.6, .5), (2.9, .38), (3.1, .55), (4.0, .55)], 'oak', 9, 'y', (x, 0, z), 40) for x in (-6, 6) for z in (-3, 3)]
    # pie: dish, crimped rim, lattice
    x0 = -3; out += [lathe([(4.5, 0), (4.5, 1.7), (4.62, 1.85), (5.35, 2.35), (5.45, 2.35), (5.4, 2.1)], 'china', 28, 'y', (x0, 0, 0), 40), lit(col(lathe([(5.3, 2.1), (5.45, 1.6), (5.5, 0)], 'gloss', 24, 'y', (x0, 0, 0), 60), (.36, .06, .13)), .9)]; n = 49; A = np.linspace(0, TAU, n)
    rim = grid_part([[(x0 + (R + .07 * sin(a * 24)) * cos(a), y + .05 * sin(a * 24) * k, (R + .07 * sin(a * 24)) * sin(a)) for a in A] for R, y, k in ((1.72, 5.42, 0), (1.95, 5.72, 1), (2.25, 5.72, 1), (2.42, 5.45, 1))][::-1], 'any', 70); out.append(lit(col(rim, (.84, .57, .28)), .9))
    for i in range(-2, 3):
        L = math.sqrt(1.9 ** 2 - (i * .72) ** 2); out += [lit(col(rbox((x0 + i * .72, 5.58 + .05 * (i % 2), 0), (.34, .14, 2 * L), .06, 'any'), (.86, .60, .30)), 1), lit(col(rbox((x0, 5.62 - .05 * (i % 2), i * .72), (2 * L, .14, .34), .06, 'any'), (.82, .55, .27)), 1)]
    out += [lit(p, .9) for p in at([col(lathe([(-1.5, 0), (-1.5, .34), (1.5, .34), (1.5, 0)], 'oakx', 12, 'x', (0, .36, 0)), (.78, .60, .38)), col(lathe([(-2.4, 0), (-2.35, .16), (-1.5, .13), (1.5, .13), (2.35, .16), (2.4, 0)], 'oakx', 8, 'x', (0, .36, 0)), (.55, .22, .16))], .4, 4.5, 2.7, .35)] + [lit(p, 1) for p in at([col(rbox((0, .09, 0), (3.2, .18, 2.2), .07, 'oakx'), (.72, .54, .34)), rbox((.2, .22, .1), (1.7, .05, .34), .02, 'steel'), col(rbox((-1.1, .24, .1), (.95, .16, .28), .06, 'oakx'), (.22, .13, .09))] + [col(ball((.6 + .5 * i, .38, -.6), .24, 'gloss', 8, 6), (.62, .10, .09)) for i in range(2)], .2, 4.5, -2.5, -.2)]
    return out
def cauldron():      # 5.6 wide, 3.9 high, glowing brew at y = 3.15; also 1.79 times as large in the attic
    out = [lathe([(.45, 0), (.45, .9), (.6, 1.6), (1.1, 2.35), (1.9, 2.78), (2.5, 2.70), (3.1, 2.35), (3.4, 2.2), (3.65, 2.35), (3.85, 2.5), (3.9, 2.42), (3.75, 2.2), (3.3, 2.02), (3.0, 2.1)], 'iron', 26, 'y', angle=40)] + [lathe([(0, 0), (0, .16), (.2, .26), (1.0, .34)], 'iron', 7, 'y', (1.55 * cos(a), 0, 1.55 * sin(a))) for a in (.5, 2.6, 4.7)]
    for s in (-1, 1): out += [lit(tube([(s * (2.85 + .1 * abs(cos(a))), 2.6 - .55 + .55 * cos(a), .55 * sin(a)) for a in np.linspace(0, TAU, 13)[:-1]], .10, 'iron', 5, closed=True), .8), lit(ball((s * 2.72, 2.62, 0), .22, 'iron', 7, 5), .8)]
    b = lathe([(3.10, 2.12), (3.16, 1.5), (3.12, .8), (3.18, 0)], 'brew', 26, 'y', angle=80).tint(lambda x, y, z: mix((.10, .72, .16), (.55, 1, .45), .5 + .5 * np.sin(np.hypot(x, z) * 4 + 3 * np.arctan2(z, x)))); out.append(lit(b, 1))
    for x, z, r in ((.5, .3, .42), (-.8, .7, .3), (-.3, -.9, .36), (1.2, -.5, .24), (1.0, 1.1, .2), (-1.4, -.2, .22)): out.append(lit(col(ball((x, 3.15, z), r, 'brew', 9, 4, lo=0), (.62, 1, .52)), 1))
    return out
def jarshelf():      # 12 wide, 2.7 deep, boards at y = 3, 6.5, 10; jars, books and a bell jar on them
    out = [bx((0, 5.2, -1.2), (12, 10.4, .3), 'oak', skip=('-z',))] + [rbox((0, y, 0), (12, .4, 2.6), .08, 'oakx') for y in (.4, 3, 6.5, 10)] + [bx((s * 5.85, 5.2, 0), (.3, 10.2, 2.4), 'oak') for s in (-1, 1)]; g = np.random.default_rng(7); C = [(.48, .22, .54), (.24, .50, .30), (.80, .64, .26), (.56, .17, .17), (.26, .38, .55)]
    for y in (3.2, 6.7):
        for k in range(6):
            x = -4.7 + k * 1.88; r, h = g.uniform(.58, .82), g.uniform(1.5, 2.3); c = np.array(C[(k * 2 + int(y)) % 5]); out += [lit(lathe([(y, 0), (y, r * .9), (y + .1, r), (y + h * .78, r), (y + h * .92, r * .72), (y + h, r * .72)], 'gloss', 12, 'y', (x, 0, .15), 45).tint(lambda X, Y, Z, c=c, t=y + h * .68: np.where((Y < t)[:, None], c, (.60, .66, .66))), .8), lit(col(lathe([(y + h, r * .84), (y + h + .28, r * .8), (y + h + .3, 0)], 'any', 10, 'y', (x, 0, .15)), (.60, .43, .26)), .9), lit(col(grid_part([[(x + (r + .015) * sin(a), yy, .15 + (r + .015) * cos(a)) for a in (-.6, -.2, .2, .6)] for yy in (y + h * .22, y + h * .56)], 'paper', 60), CREAM), 1)]
    x = -5.2
    for k in range(5): w = g.uniform(.5, .8); h = g.uniform(1.6, 2.2); out.append(lit(col(bx((x + w / 2, 10.2 + h / 2, 0), (w - .04, h, 1.7), 'hide'), np.array(C[k]) * .8), .9)); x += w
    out += skullp(-.6, 10.18, .1, .8, .25) + [lit(col(lathe([(10.2, .9), (10.4, .95), (10.45, .8)], 'oakx', 16, 'y', (2.4, 0, 0)), (.24, .13, .08)), .9), lit(col(lathe([(10.4, .5), (10.7, .62), (11.2, .45), (11.6, .55), (11.75, 0)], 'gloss', 10, 'y', (2.4, 0, 0)), (.55, .75, .35)), .9), lit(lathe([(10.2, 0), (10.2, .7), (10.5, .85), (11.3, .75), (11.7, .35), (12.0, .3), (12.1, .42), (12.1, 0)], 'clay', 12, 'y', (4.5, 0, 0)), .9)]
    return out


# ------------------------------------------------------------------ bedroom, nursery, study (foot on the upper floor)
def bed():      # four-poster 16.4 x 11 and 16 high, head at -Z
    out = [bx((0, 1.9, 0), (15.8, 2.3, 10.6), 'mahx', skip=('+y',)), lit(raised(0, 1.9, 5.3, 14.6, 1.7, 'mahx', .2, .3), .9)]
    f = Field((-8, 8), (2.4, 6.6), (-5.6, 5.8), .2); d = f.box((0, 3.7, -.1), (7.5, .85, 5.1), .6); out.append(col(solid(f, d, 'cloth', 300, sym=False, longest=8), (.86, .82, .74)))
    q = f.box((0, 4.35, 1.6), (7.75, .55, 3.75), .5); q = smin(q, f.box((0, 3.6, 5.15), (7.6, 1.2, .22), .2), .5); q = q + .10 * np.sin(f.X * 1.5 + .8 * np.sin(f.Z)) * np.sin(f.Z * .9 + 1) - .07; out.append(solid(f, q, 'cloth', 900, sym=False, longest=3).tint(lambda x, y, z: lay(np.tile((.44, .13, .22), (len(x), 1)), (.72, .55, .28), .9 * step(.32, .22, np.abs(np.abs(x) - 6.6)) + .7 * step(.35, .2, np.abs(np.abs((x + z) % 3.0 - 1.5) - 1.5) * 2) * step(6.2, 6.0, np.abs(x)))))
    out.append(col(rbox((0, 4.95, -1.9), (15.2, .5, 1.1), .24, 'cloth', 2), (.90, .87, .80)))
    for x in (-3.9, 3.9): f = Field((-3.2, 3.2), (-1.2, 1.4), (-1.8, 1.8), .16); w = 1 - .12 * (np.abs(f.X) / 2.9) ** 3; p = (np.sqrt((np.abs(f.X) / 2.75) ** 3.2 + (np.abs(f.Z) / 1.35) ** 3.2 + 1e-9) ** .62); d = (np.sqrt(p ** 2 + (f.Y / .78) ** 2) - 1) * .7; out.append(col(solid(f, d, 'cloth', 340, sym=False, longest=3), (.93, .90, .84)).moved(rot('x', .32), (x, 5.35, -3.6)))
    for x in (-7.6, 7.6):
        for z in (-5, 5): out += [rbox((x, 1.9, z), (1.3, 3.8, 1.3), .1, 'maho'), lathe([(3.7, .5), (4.0, .62), (4.3, .42), (5.2, .7), (6.0, .5), (6.2, .36), (10.5, .34), (13.8, .30), (14.0, .5), (14.4, .5)], 'maho', 10, 'y', (x, 0, z), 40), lathe([(15.6, .42), (15.9, .6), (16.3, .5), (16.6, .2), (17.0, 0)], 'brass', 9, 'y', (x, 0, z))]
    # canopy: frame, sagging cloth, valance with scallops
    out += [rbox((0, 15.0, s * 5), (16.6, .8, .9), .16, 'mahx') for s in (-1, 1)] + [rbox((s * 7.75, 15.0, 0), (.9, .8, 9.4), .16, 'maho') for s in (-1, 1)]; X, Z = np.linspace(-7.5, 7.5, 21), np.linspace(-4.7, 4.7, 9); c = sheet([[(x, 15.35 - .55 * cos(x / 7.5 * PI / 2) * cos(z / 4.7 * PI / 2) + .07 * sin(x * 2.5), z) for x in X] for z in Z], 'cloth', [[np.array((.46, .12, .19)) * (1 + .22 * sin(x * 2.5)) for x in X] for z in Z]); out.append(lit(c, .9))
    n = 81; X = np.linspace(-7.7, 7.7, n); w = .12 * np.sin(X * 5.2); lo = 12.75 - .55 * np.abs(np.sin((X + 7.7) / 15.4 * PI * 7)); rows = [[(x, l + (14.7 - l) * t, 5.5 + ww * (1 - t * .4)) for x, l, ww in zip(X, lo, w)] for t in (0, .12, 1)]; v = grid_part(rows, 'cloth', 70); t0 = np.array([[(.76, .58, .28)] * n, [np.array((.44, .11, .18)) * (1 + 2 * ww) for ww in w], [np.array((.40, .10, .16)) * (1 + 2 * ww) for ww in w]]).reshape(-1, 3); v.C = np.clip(t0[v.F], 0, 1) if len(v.V) == 3 * n else np.tile((.44, .11, .18), (len(v.F), 3, 1)); out.append(lit(v, .8))
    for s in (-1, 1):      # curtains tied back to the front posts
        A = np.linspace(0, TAU, 19); P = [[(s * 7.6 + r * cos(a) * (1 + .16 * sin(a * 6)) - s * o, y, 4.2 + r * 1.3 * sin(a) * (1 + .16 * sin(a * 6))) for a in A] for y, r, o in ((3.4, .95, .1), (5.4, .9, 0), (7.4, .62, 0), (8.0, .42, 0), (8.6, .62, .1), (11.0, 1.0, .4), (14.6, 1.15, .6))]; p = grid_part(P, 'cloth', 70, True); out += [lit(col(p, (.44, .11, .18)), .6), lit(col(lathe([(7.8, .52), (8.0, .62), (8.2, .52)], 'satin', 12, 'y', (s * 7.6, 0, 4.2)), GOLD), 1)]
    out += [extr([(-7.2, 3), (7.2, 3), (7.2, 9.0), (5.2, 9.6), (3.4, 11.0), (1.6, 11.4), (0, 12.4), (-1.6, 11.4), (-3.4, 11.0), (-5.2, 9.6), (-7.2, 9.0)], -5.5, -4.95, 'maho')] + [lit(raised(x, 7.0, -4.96, 4.0, 2.6, 'maho', .2, .3), .9) for x in (-4.6, 0, 4.6)] + [lit(at(skullp(0, 0, 0, .55), 0, 10.0, -5.0)[0], .9)]; return out
def nightstand():      # 4 x 3.4, top at y = 4; candle, medicine bottle
    out = [bx((0, 2.2, 0), (3.6, 3.0, 3.0), 'maho'), rbox((0, 3.85, 0), (4.1, .32, 3.5), .11, 'mahx', 2), rbox((0, .55, 0), (4.0, .3, 3.4), .1, 'mahx')] + [lathe([(0, .2), (.3, .3), (.45, .2)], 'maho', 8, 'y', (x, 0, z)) for x in (-1.6, 1.6) for z in (-1.3, 1.3)] + [lit(raised(0, y, 1.5, 3.1, 1.2, 'mahx', .16, .2), .9) for y in (1.45, 2.9)] + [knob(0, y, 1.64, .15) for y in (1.45, 2.9)]
    return out + holder(0, 4.0, 0) + candle(0, 4.1, 0, 1.5, .3, 4) + [lit(col(lathe([(4.0, 0), (4.0, .3), (4.8, .3), (5.0, .12), (5.3, .12)], 'gloss', 10, 'y', (1.2, 0, -.7)), (.20, .32, .20)), .9), lit(col(lathe([(5.25, .15), (5.5, .15), (5.5, 0)], 'any', 8, 'y', (1.2, 0, -.7)), (.55, .38, .22)), .9)]
def blanketbox():      # 10 x 3.5 x 4.4, iron bands, domed lid
    P = [(2.2, 2.15)] + [(2.2 * cos(a), 2.15 + 1.25 * sin(a)) for a in np.linspace(.12, PI - .12, 11)] + [(-2.2, 2.15)]; lid = grid_part([[(x, y, -z) for z, y in P] for x in (-5, 5)], 'mahx', 40, True); out = [bx((0, 1.15, 0), (9.8, 2.0, 4.2), 'mahx'), lit(lid, .8)] + [lit(extr([(z, y) for z, y in P], -.02, .02, 'maho').moved(rot('y', PI / 2), (s * 4.98, 0, 0)), .8) for s in (-1, 1)]
    for x in (-3.6, 3.6): out += [lit(tube([(x, y + .02, -z) for z, y in P], .10, 'iron', 4), .9)] + [lit(bx((x, 1.15, s * 2.13), (.6, 2.1, .06), 'iron'), .9) for s in (-1, 1)] + [lit(ball((x, y, 2.17), .09, 'iron', 5, 3), .9) for y in (.5, 1.2, 1.9)]
    return out + [lit(rbox((0, 2.1, 2.18), (1.0, 1.1, .14), .05, 'brass'), .9), lit(bx((0, 1.95, 2.26), (.12, .34, .03), 'black'), .9)] + [lathe([(0, .3), (.2, .36), (.3, .2)], 'maho', 8, 'y', (x, 0, z)) for x in (-4.4, 4.4) for z in (-1.6, 1.6)]
def rocker():      # rocking chair looking towards +X, shawl over the back; rocks on y = .2
    out = []; w = 'oak'
    for s in (-1, 1):
        out += [tube([(7.1 * sin(t) - .2, 7.35 - 7.1 * cos(t), s * 2.0) for t in np.linspace(-.62, .56, 13)], [.18] + [.27] * 11 + [.18], 'oakx', 7)] + [leg(x, s * 2.0, 2.45, .24, w, y=.55, n=8) for x in (-1.6, 1.6)]
        out += [lit(leg(1.7, s * 2.05, 1.6, .17, w, y=3.05, n=8), .9), lit(rbox((.1, 4.72, s * 2.1), (4.5, .28, .72), .12, 'oakx', 2), .9), lit(tube([(-1.6, 1.45, s * 2.0), (1.6, 1.45, s * 2.0)], .13, 'oakx', 6), .8), tube([(-1.85, 3.0, s * 1.95), (-2.15, 5.8, s * 1.95), (-2.9, 9.2, s * 1.95)], .22, w, 8), lit(ball((-2.95, 9.4, s * 1.95), .32, w, 8, 6), .9)]
    out += [rbox((0, 2.95, 0), (4.3, .38, 4.5), .15, 'oakx', 2), lit(tube([(1.6, 1.1, -2), (1.6, 1.1, 2)], .13, w, 6), .8), lit(rbox((-2.72, 8.55, 0), (.34, 1.2, 3.8), .14, w, 2, M=rot('z', .21)), .9)] + [lit(tube([(-1.85, 3.1, z), (-2.1, 5.8, z * 1.05), (-2.6, 8.1, z * 1.1)], [.11, .15, .10], w, 6), .9) for z in (-1.3, -.65, 0, .65, 1.3)]
    out.append(col(rbox((.1, 3.3, 0), (3.6, .5, 3.8), .24, 'cloth', 2), (.52, .20, .22)))
    f = Field((-4.2, -1.2), (4.0, 10), (-2.6, 2.6), .11); u = f.X + 2.72 + (f.Y - 8.55) * .22; lo = 5.2 + .55 * np.abs(np.sin(f.Z * 2.2)); body = np.maximum(np.maximum(np.abs(np.abs(u) - .30) - .10, lo + .7 * (u > 0) - f.Y), np.abs(f.Z) - 2.0); capt = np.maximum(np.sqrt(u ** 2 + (f.Y - 9.05) ** 2) - .42, np.abs(f.Z) - 2.0); d = smin(np.maximum(body, f.Y - 9.1), capt, .2) + .05 * np.sin(f.Z * 5 + f.Y) ; out.append(solid(f, d, 'cloth', 700, sym=False, longest=1.6).tint(lambda x, y, z: lay(np.tile((.42, .50, .58), (len(x), 1)), (.72, .76, .80), .8 * step(.2, .6, np.sin(y * 4.2)))))
    return out
def horse():      # dappled rocking horse looking towards +X
    f = Field((-4.2, 6.2), (.4, 10.4), (-2.1, 2.1), .13); Z = np.abs(f.Z); d = chain(f, [(-2.5, 5.0, 0, 1.3), (0, 4.75, 0, 1.22), (2.0, 5.1, 0, 1.3)], .6); d = smin(d, chain(f, [(2.3, 5.6, 0, 1.15), (3.2, 7.3, 0, .82), (3.75, 8.5, 0, .72)], .5), .7); d = smin(d, chain(f, [(3.8, 8.6, 0, .72), (4.8, 7.9, 0, .52), (5.45, 7.35, 0, .44)], .4), .35)
    class B: pass
    m = B(); m.X, m.Y, m.Z = f.X, f.Y, Z; d = smin(d, cap(m, (3.45, 9.0, .32), (3.4, 9.85, .42), .24, .06), .15)
    for x, x2, x3 in ((2.0, 2.9, 3.35), (-2.6, -3.1, -3.55)): d = smin(d, cap(m, (x, 4.6, .75), (x2, 2.7, 1.15), .62, .32), .5); d = smin(d, cap(m, (x2, 2.7, 1.15), (x3, 1.25, 1.42), .32, .30), .2)
    def tc(x, y, z): c = lay(np.tile((.86, .82, .74), (len(x), 1)), (.52, .50, .50), .75 * step(.25, .7, wob(x * 1.7, y * 1.7, z * 1.7, 2.6)) * step(2.6, 3.6, y)); c = lay(c, (.22, .15, .12), step(1.75, 1.5, y)); return lay(c, (.60, .30, .30), .7 * step(5.45, 5.75, x))
    out = [solid(f, d, 'gloss', 1500, hard=70, longest=1.6).tint(tc)]
    for s in (-1, 1): out += [tube([(8.2 * sin(t), 8.75 - 8.2 * cos(t), s * 1.5) for t in np.linspace(-.66, .66, 15)], .28, 'mahx', 8), lit(ball((4.25, 8.65, s * .60), .15, 'ink', 7, 5), 1), lit(tube([(3.1, 7.6, s * .82), (4.6, 7.7, s * .62), (5.0, 7.75, s * .55)], .06, 'satin', 4), .9)]; out[-1] = lit(col(out[-1], RED), .9)
    out += [lit(rbox((x, .95 if abs(x) > 2 else .66, 0), (.7, .2, 3.0), .06, 'maho'), .8) for x in (-3.3, 0, 3.3)]
    f = Field((-1.8, 1.9), (3.0, 7.4), (-1.9, 1.9), .12); a = np.sqrt((f.Y - 4.78) ** 2 + f.Z ** 2); sd = np.maximum(a - 1.42 - .28 * np.clip(np.abs(f.X) - .5, 0, 1), np.maximum(np.abs(f.X) - 1.25 + .16 * np.abs(f.Z), 4.2 - f.Y)); sd = smax(sd, 1.2 - a, .1); out.append(col(solid(f, sd, 'hide', 320, longest=1.5), (.62, .12, .13))); out += [lit(tube([(.0, 4.78 + 1.36 * cos(t), 1.36 * sin(t)) for t in np.linspace(1.0, TAU - 1.0, 11)], .13, 'hide', 4), .7)]
    for i in range(16): t = i / 15; x, y = np.interp(t, [0, .75, 1], [2.05, 3.05, 3.75]), np.interp(t, [0, .75, 1], [6.55, 8.7, 9.35]); s = 1 if i % 2 else -1; out.append(lit(col(tube([(x, y, 0), (x - .45, y + .1, s * .4), (x - .5, y - .7, s * .95), (x - .35, y - 1.35, s * 1.05)], [.12, .22, .17, .03], 'wool', 5), (.20, .13, .10)), .8))
    out += [lit(col(tube([(-3.6, 5.6, z * .3), (-4.4, 5.5, z * .5), (-4.7, 4.2, z), (-4.5, 2.9, z * 1.2)], [.16, .28, .24, .04], 'wool', 6), (.20, .13, .10)), .8) for z in (-.3, 0, .3)]; return out
def block(k):      # alphabet block, 1.8, origin at the middle, in the instance's colour with cream fields
    out = [rbox((0, 0, 0), (1.8, 1.8, 1.8), .16, 'dyed')]; L = [[(-.5, -.55, .5, -.35), (-.5, -.55, -.26, .55), (-.5, .33, .5, .55), (-.5, -.1, .3, .1)], [(-.12, -.55, .12, .55), (-.5, .33, .5, .55)], [(-.5, -.55, -.26, .55), (.26, -.55, .5, .55), (-.5, -.1, .5, .1)]][k]
    F = [G0, rot('y', PI / 2), rot('y', PI), rot('y', -PI / 2), rot('x', -PI / 2)]
    for i, M in enumerate(F): out += [lit(p.moved(M), 1) for p in [col(rects([(.66, .66, .88), (.64, .64, .925), (0, 0, .925)], 0, 0, 'any'), CREAM)] + [col(bx(((a + c) / 2, (b + d) / 2, .935), (c - a, d - b, .03), 'any', skip=('-z',)), (.18, .13, .12)) for a, b, c, d in L]]
    return out
def cradle():      # 7.4 long, hood at -X, on rockers
    n = 25; rows = []; A = np.linspace(0, TAU, n)
    for y, k in ((1.5, .80), (2.4, .92), (3.6, 1.0), (3.75, 1.02), (3.75, .94), (2.6, .84)): rows.append([(np.sign(cos(a)) * abs(cos(a)) ** .5 * 3.5 * k, y, np.sign(sin(a)) * abs(sin(a)) ** .5 * 2.0 * k) for a in A][::-1])
    out = [col(grid_part(rows, 'oakx', 35), (.80, .72, .60))]; h = []
    for x, r in ((-3.45, .7), (-3.4, 1), (-1.0, 1.0), (-.9, .96), (-1.0, .90), (-3.2, .88)): h.append([(x, 3.6 + 2.5 * r * sin(a), 1.98 * r * cos(a)) for a in np.linspace(0, PI, 13)])
    out += [col(lit(grid_part(h, 'oakx', 40, True), .6), (.80, .72, .60))]
    if True: p = extr([(1.98 * cos(a), 2.5 * sin(a)) for a in np.linspace(0, PI, 13)], -.08, .08, 'oak').moved(rot('y', PI / 2), (-3.38, 3.6, 0)); out.append(col(p, (.76, .68, .56)))
    for x in (-2.4, 2.4): out += [tube([(x, 3.4 - 3.1 * cos(t), 3.1 * sin(t)) for t in np.linspace(-.85, .85, 11)], .24, 'oak', 7)]; out[-1] = col(out[-1], (.62, .50, .36)); out.append(lit(col(bx((x, 1.15, 0), (.3, 1.0, 2.4), 'oak'), (.62, .50, .36)), .7))
    f = Field((-3.6, 3.6), (2.2, 5.2), (-2.1, 2.1), .13); d = f.box((1.1, 3.35, 0), (2.1, .62, 1.55), .5) + .08 * np.sin(f.X * 2.6 + f.Z) * np.sin(f.Z * 2.2); out.append(solid(f, d, 'cloth', 420, sym=False, longest=1.6).tint(lambda x, y, z: lay(np.tile((.66, .72, .84), (len(x), 1)), (.90, .88, .84), step(.0, .15, np.sin(x * 3.0) * np.sin(z * 3.0)))))
    return out + [lit(col(rbox((-2.0, 3.55, 0), (1.7, .8, 2.6), .38, 'cloth', 3), (.93, .91, .86)), .7)]
def bookcase(k):      # 12 x 18 x 3.6
    g = np.random.default_rng(40 + k); out = [bx((0, 9, -1.65), (11.6, 17.4, .3), 'maho', skip=('-z',)), rbox((0, 17.8, .05), (12.5, .6, 4.0), .16, 'mahx', 2), rbox((0, 17.3, .05), (12.1, .4, 3.7), .1, 'mahx'), rbox((0, .4, .05), (12.2, .8, 3.8), .12, 'mahx')] + [bx((s * 5.8, 9, 0), (.5, 17.2, 3.5), 'maho') for s in (-1, 1)] + [lit(lathe([(.8, .3), (1.1, .34), (1.3, .24), (16.4, .22), (16.6, .34), (17.1, .32)], 'maho', 8, 'y', (s * 5.8, 0, 1.75)), .9) for s in (-1, 1)]
    out.append(extr([(-4.2, 18.0), (4.2, 18.0), (2.6, 18.5), (1.0, 18.8), (0, 19.7), (-1.0, 18.8), (-2.6, 18.5)], .8, 1.4, 'maho')); C = np.array([(.46, .13, .13), (.15, .28, .20), (.17, .18, .32), (.50, .35, .15), (.30, .14, .28), (.34, .22, .14), (.60, .54, .42)])
    for r in range(4):
        y = 1.0 + r * 4.1; out.append(lit(bx((0, y, .1), (11.2, .36, 3.3), 'mahx'), .7)); x = -5.45; gap = (k * 2 + r) % 4; lean = 0
        while x < 5.0:
            w, h, d = g.uniform(.42, .95), g.uniform(2.3, 3.35), g.uniform(1.9, 2.5)
            if gap == 1 and -1.2 < x < .6: x += 2.6; gap = 9; out += [lit(p, .8) for p in (skullp(x - 1.25, y + .18, .4, .95, .2) if r % 2 else [lathe([(y + .18, 0), (y + .18, .7), (y + .5, .8), (y + 1.3, 1.0), (y + 1.9, .45), (y + 2.4, .55), (y + 2.4, 0)], 'china', 14, 'y', (x - 1.25, 0, .4), 45)])]; continue
            if x + w > 5.45: break
            c = C[g.integers(7)] * g.uniform(.8, 1.2); M = rot('z', -.16) if g.random() < .06 and x > -5 else G0; X = x + w / 2 + (.25 if M is not G0 else 0); z1 = 1.45 - g.uniform(0, .35)
            q = [col(bx((0, h / 2, z1 - d / 2), (w, h, d), 'hide', skip=('-y', '-z')), c)] + [col(bx((0, h * t, z1 + .015), (w * .96, .09, .03), 'gilt', skip=('-z', '-x', '+x', '-y', '+y')), GOLD) for t in (.16, .80)] + ([col(bx((0, h * .56, z1 + .015), (w * .8, h * .18, .03), 'any', skip=('-z', '-x', '+x', '-y', '+y')), (.20, .07, .06) if c.sum() > .8 else CREAM)] if g.random() < .5 else []); out += [lit(p.moved(M, (X, y + .18, 0)), .75) for p in q]; x += w + (.55 if M is not G0 else .03)
    return out
def desk():      # 12 x 5, top at y = 4.7; skull, open book, candle, ink and quill
    out = [rbox((0, 4.45, 0), (12.2, .5, 5.2), .16, 'mahx', 2), lit(col(bx((0, 4.71, 0), (10.6, .03, 3.8), 'hide', skip=('-y',)), (.16, .28, .20)), 1)]
    for x in (-4.4, 4.4):
        out += [bx((x, 2.2, 0), (3.0, 3.9, 4.4), 'maho', skip=('+y',)), rbox((x, .2, 0), (3.3, .4, 4.7), .1, 'mahx')]
        for s in (0, PI): out += [lit(p, .9) for i in range(3) for p in at([raised(x if s == 0 else -x, .95 + i * 1.2, 2.2, 2.6, 1.05, 'mahx', .16, .16), knob(x if s == 0 else -x, .95 + i * 1.2, 2.34, .14)], ry=s)]
    out += [lit(bx((0, 3.8, -1.9), (6, .9, .2), 'mahx'), .7)] + skullp(-3.6, 4.7, .2, 1.1, .35) + openbook(.3, 4.72, .2, 3.4, 2.4, (.40, .10, .12), -.1) + holder(3.5, 4.7, 0) + candle(3.5, 4.8, 0, 1.5, .3, 5)
    q = sheet([[(x, y, z) for x, y, z in ((0, 0, 0), (.3, 1.3, 0), (.9, 2.4, .02), (1.8, 3.1, .05))], [(x, y, z) for x, y, z in ((0, .0, .02), (.55, 1.2, .12), (1.25, 2.1, .18), (1.85, 3.05, .06))]], 'paper', up=(1, -1, 1)); q2 = sheet([[(x, y, z) for x, y, z in ((0, 0, 0), (.3, 1.3, 0), (.9, 2.4, .02), (1.8, 3.1, .05))], [(x, y, z) for x, y, z in ((0, .0, .02), (.08, 1.45, .10), (.6, 2.7, .14), (1.75, 3.15, .06))]], 'paper', up=(-1, 1, 1))
    return out + [lit(p.moved(G0, (2.2, 5.0, -1.2)), 1) for p in (q, q2)] + [lit(col(lathe([(4.72, 0), (4.72, .45), (5.0, .5), (5.2, .25), (5.35, .28), (5.35, 0)], 'ink', 12, 'y', (2.2, 0, -1.2)), (.06, .06, .12)), .9)] + [lit(col(bx((-1.4 + i * .3, 4.735 + i * .012, -1.6 + .2 * i), (1.5, .012, 1.0), 'paper', rot('y', .4 * i)), CREAM), 1) for i in range(3)]
def globe():      # on a tripod foot, 9.6 high
    out = [lathe([(.9, .3), (1.2, .5), (1.4, .3), (2.6, .35), (3.0, .55), (3.2, .3), (4.1, .3), (4.3, .5), (4.4, 0)], 'maho', 12, 'y', angle=45)] + [tube([(.3 * cos(a), 1.2, .3 * sin(a)), (1.1 * cos(a), 1.2, 1.1 * sin(a)), (1.7 * cos(a), .4, 1.7 * sin(a)), (2.2 * cos(a), .16, 2.2 * sin(a))], .18, 'maho', 7) for a in (.4, 2.5, 4.6)]
    b = ball((0, 0, 0), 2.35, 'gloss', 36, 24).tint(lambda x, y, z: lay(lay(np.tile((.36, .46, .44), (len(x), 1)), (.74, .62, .38), step(-.02, .12, wob(x + 3, y, z + 1, 1.15) + .25 * wob(x, y, z, 3.0))), (.50, .36, .20), .6 * step(.1, .5, wob(x, y + 4, z, 2.2)) * step(.1, .2, wob(x + 3, y, z + 1, 1.15)))); T = rot('z', .4); out += [b.moved(T, (0, 7.0, 0))]
    out += [lit(tube([(2.62 * cos(t), 7 + 2.62 * sin(t), 0) for t in np.linspace(PI / 2 + .55, PI * 1.5 + .7, 17)], .12, 'brass', 6), .9), lit(p := lathe([(-2.62, .1), (-2.5, .2), (-2.35, .1)], 'brass', 8, 'y').moved(T, (0, 7, 0)), .9), lit(lathe([(2.3, .1), (2.5, .2), (2.75, 0)], 'brass', 8, 'y').moved(T, (0, 7, 0)), .9), lit(tube([(0, 4.3, 0), (0, 4.4, 0)], .3, 'brass', 8), .8)]; return out


# ------------------------------------------------------------------ on the walls
def pframe():      # gilded frame for a picture of 7 x 9; origin at the middle of the picture
    out = [mould(7, 9, [(.75, 0), (.78, .42), (.60, .62), (.45, .50), (.30, .52), (.12, .40), (0, .30), (-.02, .10)], 'gilt')]
    for sx in (-1, 1):
        for sy in (-1, 1): c = (sx * 3.9, sy * 4.9); out += [lit(ball((c[0], c[1], .45), .55, 'gilt', 9, 5, (1, 1, .45)), 1)] + [lit(ball((c[0] - sx * a, c[1] - sy * b, .50), .30, 'gilt', 7, 4, (1.5 if b == 0 else 1, 1 if b == 0 else 1.5, .5)), 1) for a, b in ((.85, 0), (0, .85))]
    return out + [lit(ball((0, s * 4.95, .45), .5, 'gilt', 9, 5, (1.7, .8, .5)), 1) for s in (-1, 1)] + [lit(ball((s * 3.95, 0, .45), .42, 'gilt', 8, 5, (.8, 1.6, .5)), 1) for s in (-1, 1)]
def sconce():      # origin 1.4 above the middle of the plate; flame at y = .75, z = .55
    return [lathe([(-.42, .75), (-.25, .72), (-.18, .5), (-.12, .22), (0, 0)], 'brass', 14, 'z', (0, -1.3, 0), 40), lit(tube([(0, -1.4, -.1), (0, -1.75, .35), (0, -1.5, .62), (0, -1.0, .55)], .10, 'brass', 6, round_=.15), .9), lathe([(-1.1, .1), (-.95, .42), (-.85, .48), (-.88, .3), (-.6, .28), (-.6, .15)], 'brass', 12, 'y', (0, 0, .55), 40)] + candle(0, -.75, .55, 1.1, .24, 1)
def window():      # opening 5 x 9 round the origin, the pane .24 behind it; sill, glazing bars, curtains
    out = [mould(5, 9, [(.75, -.3), (.75, .35), (.55, .5), (.2, .42), (0, .3), (0, -.24)], 'white'), rbox((0, 5.35, .15), (7.2, .5, 1.3), .14, 'white'), rbox((0, -5.0, .3), (6.9, .45, 1.7), .14, 'white')] + [lit(bx((0, 0, .0), (.22, 9, .3), 'white'), .9)] + [lit(bx((0, y, .0), (5, .2, .28), 'white'), .9) for y in (-1.5, 1.5)]
    out += [lit(tube([(-5.2, 5.6, .95), (5.2, 5.6, .95)], .12, 'brass', 6), .9)] + [lit(ball((s * 5.25, 5.6, .95), .26, 'brass', 8, 6), .9) for s in (-1, 1)]; n = 17
    for s in (-1, 1):
        U_ = np.linspace(0, 1, n); P, T = [], []
        for y, w, o in ((-5.7, 1.5, .5), (-3.6, 1.35, .55), (-1.6, .8, .85), (-1.2, .75, .88), (1.0, 1.4, .45), (5.5, 2.3, 0)): q = np.sin(U_ * PI * 7); P.append([(s * (4.75 - w * (1 - u) - o * .15) if s > 0 else -4.75 + w * u + o * .15, y, .95 + .17 * k) for u, k in zip(U_, q)]); T.append([np.array((.42, .10, .16)) * (1 + .35 * k) for k in q])
        p = grid_part(P, 'cloth', 75); p.C = np.clip(np.array(T).reshape(-1, 3)[p.F], 0, 1) if len(p.V) == 6 * n else np.tile((.42, .10, .16), (len(p.F), 3, 1)); out += [lit(p, .8), lit(col(rbox((s * 4.25, -1.4, 1.05), (1.0, .28, .45), .1, 'satin'), GOLD), 1)]
    return out


# ------------------------------------------------------------------ pumpkins
def pumpkin(R, face, tris, mat, ribs=10, h=None, seed=0):      # foot at y = 0, 1.56 R high, face cut out towards +Z; [rind, floor of the cuts, stem]
    q = .78 * R; h = h or R / 46; f = Field((-R * 1.05, R * 1.05), (-R * .05, R * 1.62), (-R * 1.05, R * 1.05), h); a = np.arctan2(f.Z, f.X); k = 1.02 - .085 * np.abs(np.cos(a * ribs / 2)) ** .6 * np.ones_like(f.Y); y = (f.Y - q) / q; r = np.sqrt(f.X ** 2 + f.Z ** 2) / R
    k = 1 + (k - 1) * np.clip(r * 2.2, 0, 1); e = np.sqrt((r / k) ** 2 + y ** 2); d = (e - 1) * R * .85; d = smin(d, d, 0); d = smax(d, .10 * R - np.sqrt((r * R) ** 2 * 1.0 + (f.Y - 1.66 * R) ** 2) + .06 * R, .12 * R); A, B = np.broadcast_arrays(f.X, f.Y); hole = None
    for P in face: g = poly_sd(np.array(P) * R, A.astype(np.float32), B.astype(np.float32)); hole = g if hole is None else np.minimum(hole, g)
    d = np.maximum(d, -np.maximum(np.maximum(hole, (.865 - e) * R * .85), -f.Z)); d = np.maximum(d, .004 * R - f.Y); p = solid(f, d, mat, tris, sym=False, longest=R * .5, hard=42)
    def ee(x, y, z): r = np.hypot(x, z) / R; k = 1 - (.085 * np.abs(np.cos(np.arctan2(z, x) * ribs / 2)) ** .6 - .02) * np.clip(r * 2.2, 0, 1); return np.sqrt((r / k) ** 2 + ((y - q) / q) ** 2)
    c = p.V[p.F].mean(1).T; fl = (np.abs(ee(*c) - .865) < .035) & (c[2] > .3 * R); wall = (ee(*c) < .982) & (c[2] > .2 * R) & (c[1] > .3 * R) & (c[1] < 1.42 * R) & ~fl
    def sub(k, m): o = Part(p.V, p.F[k], p.N[k], m); return o
    rind = sub(~fl & ~wall, mat); base = np.array((.93, .43, .08)) if mat == 'rindb' else np.ones(3); V = rind.V[rind.F]; an = np.arctan2(V[..., 2], V[..., 0]); gr = np.abs(np.cos(an * ribs / 2)) ** (6 if R > 2 else 2) * np.clip(np.hypot(V[..., 0], V[..., 2]) / R * 1.6, 0, 1); hi = np.clip((V[..., 1] / R - 1.3) * 3, 0, 1); rind.C = np.clip(base * (1.06 - (.42 if R > 2 else .20) * gr - .25 * hi)[..., None], 0, 1)
    out = [rind, lit(col(sub(wall, 'ember'), (1, .50, .12)), 1), lit(sub(fl, 'flame').tint(lambda x, y, z: mix((1, .55, .14), (1, .84, .40), np.clip(1.25 - y / R, 0, 1))), 1)]
    t = 1.40 * R; s = R; A = np.linspace(0, TAU, 13); st = [[((w * (1 + .16 * cos(a_ * 6))) * s * cos(a_) + ox * s, t + yy * s, (w * (1 + .16 * cos(a_ * 6))) * s * sin(a_)) for a_ in A][::-1] for yy, w, ox in ((-.02, .23, 0), (.06, .13, 0), (.22, .095, .03), (.36, .10, .10), (.38, .0, .10))]; out.append(lit(col(grid_part(st, 'any', 45), (.36, .38, .16)), .8)); return out
E1 = [[(-.54, 1.02), (-.18, 1.08), (-.36, 1.36)], [(.18, 1.08), (.54, 1.02), (.36, 1.36)]]
MOUTH = [(-.66, .80), (-.52, .56), (-.30, .43), (-.24, .56), (-.10, .55), (-.05, .40), (.16, .40), (.20, .54), (.34, .56), (.40, .48), (.52, .56), (.66, .80), (.50, .70), (.36, .76), (.28, .64), (.12, .62), (.06, .74), (-.12, .74), (-.18, .62), (-.34, .64), (-.42, .74)]
def bigpumpkin():
    F = [[(-.56, 1.00), (-.14, 1.06), (-.40, 1.36)], [(.14, 1.06), (.56, 1.00), (.40, 1.36)], [(-.09, .84), (.09, .84), (0, 1.0)], MOUTH]; p = pumpkin(13., F, 5600, 'rindb', 14, h=.2); return [p[0], p[1], p[3]]      # the glow behind the cuts comes from the game
def mini(k):
    F = [E1 + [[(-.08, .84), (.08, .84), (0, .97)], MOUTH], [[(-.52, 1.0), (-.36, .92), (-.18, 1.02), (-.22, 1.22), (-.38, 1.30), (-.52, 1.18)], [(.18, 1.02), (.36, .92), (.52, 1.0), (.52, 1.18), (.38, 1.30), (.22, 1.22)], [(-.55, .66), (-.30, .48), (0, .42), (.30, .48), (.55, .66), (.28, .62), (.20, .74), (.06, .60), (-.28, .62)]], [[(-.56, 1.26), (-.50, .98), (-.14, 1.02)], [(.14, 1.02), (.50, .98), (.56, 1.26)], [(-.16, .50), (0, .42), (.16, .50), (.20, .66), (.08, .78), (-.08, .78), (-.20, .66)]]][k]
    return pumpkin(1., F, 1500, 'rind', 8, h=1 / 40)
def gourd(k):      # origin at the middle, about 4.4 wide; for rolling
    c = [(.88, .66, .18), (.40, .52, .18)][k]; n = 33; A = np.linspace(0, TAU, n); P = [[(r * (1 - .07 * abs(cos(a * 4)) ** .7) * cos(a), y, r * (1 - .07 * abs(cos(a * 4)) ** .7) * sin(a)) for a in A][::-1] for y, r in [(-1.6 * cos(t), 2.2 * sin(t) ** .8 if 0 < t < PI else 0) for t in np.linspace(0, PI, 11)]]; p = grid_part(P, 'gloss', 70)
    p.tint(lambda x, y, z: lay(np.tile(c, (len(x), 1)), (.93, .86, .62) if k else (.40, .50, .16), .8 * step(.55, .9, np.abs(np.cos(np.arctan2(z, x) * 2))) * step(1.5, 1.2, np.abs(y)))); return [p, lit(col(tube([(0, 1.4, 0), (.1, 2.0, 0), (.45, 2.5, .1)], [.34, .24, .26], 'any', 7), (.38, .32, .15)), .9)]
def pail():      # plastic pumpkin pail tipped over towards -X, sweets in its mouth
    n = 33; A = np.linspace(0, TAU, n); P = [[((r * (1 - .05 * abs(cos(a * 5)) ** .6)) * cos(a), y, (r * (1 - .05 * abs(cos(a * 5)) ** .6)) * sin(a)) for a in A][::-1] for y, r in ((0, 0), (0, 2.6), (.4, 3.1), (2.0, 3.85), (4.0, 4.0), (5.6, 3.7), (6.2, 3.55), (6.4, 3.7), (6.45, 3.55), (6.2, 3.3), (4.2, 3.6), (1.0, 3.2), (.9, 0))]; M = rot('z', PI / 2 - .12); b = grid_part(P, 'gloss', 45); q = [col(b, (.90, .43, .09))]
    for s in (-1, 1): q.append(lit(tube([(s * 3.75 * cos(t), 6.0 + 3.6 * sin(t) * .75, 3.6 * sin(t) * .8) for t in np.linspace(0, .01, 2)], .3, 'black', 6), .9))
    q += [lit(tube([(3.8 * cos(t), 6.0 + 2.2 * sin(t), 3.4 * sin(t)) for t in np.linspace(0, PI, 15)], .18, 'black', 6), .9)]
    for s in (-1, 1): q.append(lit(col(grid_part([[(3.98 * sin(a) * 1.0, 3.9 + .0, 3.98 * cos(a))for a in (s * .16, s * .52)], [(3.96 * sin(a), 5.0, 3.96 * cos(a)) for a in (s * .33, s * .35)]], 'black', 40, s < 0), (.05, .04, .04)), 1))
    out = [lit(p.moved(M, (2.6, 3.95, 0)), max(p.lit, .5)) for p in q]; g = np.random.default_rng(3); C = [(.85, .18, .30), (.55, .24, .72), (.20, .70, .42), (.94, .64, .14), (.18, .48, .85), (.90, .90, .88)]
    for i in range(26): t = g.random(); x = -4.2 - 3.2 * t if i > 9 else -2.6 - g.random() * 1.2; z = g.uniform(-1, 1) * (2.0 + 1.6 * t); y = (.5 + max(0, 1.7 - 1.9 * t - .25 * abs(z)) * g.random()) if i > 9 else 1.4 + g.random() * 1.6 - .16 * z * z; out += [lit(p, .9) for p in at([col(ball((0, 0, 0), .62, 'gloss', 8, 5, (1.3, .85, .85)), C[i % 6])] + [col(lathe([(s * .70, .10), (s * 1.25, .42)][::s], 'gloss', 6, 'x'), C[i % 6]) for s in (1, -1)], x, y, z, g.uniform(0, TAU))]
    return out


# ------------------------------------------------------------------ attic: big old things
def dummy():      # dressmaker's dummy, 46 high
    out = [tube([(.4 * cos(a), 5.5, .4 * sin(a)), (2.6 * cos(a), 4.2, 2.6 * sin(a)), (4.9 * cos(a), 1.2, 4.9 * sin(a)), (6.0 * cos(a), .45, 6.0 * sin(a))], [.45, .5, .45, .55], 'maho', 9) for a in (.3, 2.4, 4.5)] + [lathe([(3.6, .3), (3.9, .7), (4.6, .9), (6.2, .9), (6.6, .55), (18, .5), (18.4, .9), (19.4, .95), (19.8, .5), (23, .5)], 'maho', 12, 'y', angle=40)]
    f = Field((-7.2, 7.2), (21.4, 45.4), (-5.6, 6.2), .24); Y = f.Y; w = np.interp(Y, [21, 22, 24, 27, 31.5, 35.5, 38.5, 40.6, 42, 43, 45.4], [3.9, 4.3, 5.3, 5.5, 3.9, 4.9, 5.5, 5.0, 2.4, 1.5, 1.45]); dp = np.interp(Y, [21, 24, 27, 31.5, 35.5, 38.5, 41, 42.5, 45.4], [3.0, 3.9, 4.0, 2.8, 3.5, 3.3, 2.4, 1.5, 1.45]); d = (np.sqrt((f.X / w) ** 2 + (f.Z / dp) ** 2) - 1) * 2.8
    for s in (-1, 1): d = smin(d, f.ball((s * 2.3, 36.2, 2.4), 2.0), 1.6)
    d = smax(d, np.maximum(22 - Y, Y - 44.2), .4); lo = lambda x, y, z: y - (33.6 + 1.3 * np.abs(np.sin(np.arctan2(z, x) * 5.5)) - 3.4 * np.clip(-z / 3, 0, 1)); fr = lambda x, y, z: np.where(z > 0, np.abs(x) - .30 * (41.5 - y), 3.0); X, YY, Z = np.broadcast_arrays(f.X, f.Y, f.Z); shawl = np.maximum(np.maximum(d - .5, -lo(X, YY, Z)), np.maximum(-fr(X, YY, Z), YY - 41.6)); D = np.minimum(d, shawl + .12 * np.sin(np.arctan2(Z, X) * 13 + YY * .5))
    b = solid(f, D, 'cloth', 2300, sym=False, longest=3.2, hard=70); own = lambda x, y, z: np.minimum(np.minimum(lo(x, y, z), fr(x, y, z)), 41.6 - y); b = paint(b, (.70, .60, .46), [(own, (.40, .24, .48))]); out.insert(0, b)
    out += [lathe([(44.1, 1.55), (44.4, 1.6), (44.7, 1.1), (45.2, .55), (45.6, .7), (46.2, .5), (46.4, 0)], 'maho', 14, 'y', angle=45)] + [lit(p, .9) for s in (-1, 1) for p in [disc(1.5, .3, 'maho', 14, 'x', (s * 5.75, 38.6, 0))][:0]]
    tp = [(-1.6, 31.0, 4.0), (-2.0, 35, 4.75), (-1.9, 39.5, 4.0), (-1.7, 42.1, 1.2), (0, 42.7, -1.9), (1.7, 42.1, 1.2), (2.0, 39.5, 4.0), (2.4, 36, 5.0), (2.1, 33.0, 4.1), (1.9, 28.4, 4.55)]; out.append(lit(col(tube(tp, .20, 'satin', 4, round_=.8), (.92, .74, .24)), .9))
    return out + [lit(ball((x, y, z), .16, 'steel', 6, 4), 1) for x, y, z in ((.6, 27, 4.1), (.9, 27.6, 4.08), (.4, 28.0, 3.95))] + [lit(col(disc(.32, .12, 'satin', 9, 'z', (0, y, z)), GOLD), 1) for y, z in ((24, 3.95), (30, 3.05))]
def trunk():      # open steamer trunk 30 x 16 and 14 high, lid behind; clothes, boa over the front edge; free field for the label at x = -8.75
    M = rot('x', -.12); out = [bx((0, 7, 0), (29.4, 13.4, 15.4), 'hide', skip=('+y',))] + [rbox((0, y, s * 7.85), (30, .9, .5), .12, 'oakx') for y in (.5, 13.6) for s in (-1, 1)] + [rbox((s * 14.85, y, 0), (.5, .9, 16), .12, 'oakx') for y in (.5, 13.6) for s in (-1, 1)] + [lit(bx((x, 7, s * 7.85), (1.4, 12.4, .4), 'oak'), .9) for x in (-13, -4.5, 4.5, 13) for s in (-1, 1)] + [lit(bx((s * 14.85, 7, z), (.4, 12.4, 1.4), 'oak'), .9) for s in (-1, 1) for z in (-3.5, 3.5)]
    out += [lit(p, .9) for x in (-14.7, 14.7) for z in (-7.7, 7.7) for y in (1.1, 12.9) for p in [rbox((x, y, z), (1.7, 2.0, 1.7), .3, 'brass')]] + [lit(ball((x, y, 8.08), .16, 'brass', 5, 3), 1) for x in (-13, -4.5, 4.5, 13) for y in (2.2, 5.4, 8.6, 11.8)] + [lit(rbox((0, 12.2, 8.05), (2.6, 2.8, .4), .12, 'brass', 2), .9), lit(disc(.5, .3, 'iron', 10, 'z', (0, 11.8, 8.3)), .9)] + [lit(tube([(s * 15.1, 9.2, -1.8), (s * 15.7, 8.4, -1.2), (s * 15.7, 8.4, 1.2), (s * 15.1, 9.2, 1.8)], .28, 'hide', 7, round_=.4), .8) for s in (-1, 1)]
    lid = [bx((0, 7, -1.4), (29.6, 14, 2.6), 'hide'), lit(col(bx((0, 7, .02), (27.6, 12, .2), 'cloth', skip=('-z',)), (.50, .18, .25)), .8), mould(27.6, 12, [(1.2, -.1), (1.2, .35), (.2, .35), (0, .1)], 'oakx', 0, 7)] + [lit(tube([(-13.4, 3.0, .35), (13.4, 3.0, .35)], .16, 'satin', 4), .9)] + [lit(p, .9) for x in (-14.2, 14.2) for y in (.9, 13.1) for p in [rbox((x, y, -1.2), (1.6, 1.8, 3.2), .3, 'brass')]] + [lit(rbox((x, 7, -2.75), (1.4, 14, .3), .08, 'oak'), .8) for x in (-9, 0, 9)]
    lid[-4 - 4 + 0] = lid[-8]; out += [lit(p.moved(M, (0, 14.0, -7.3)), max(p.lit, .5)) for p in lid]
    # clothes
    f = Field((-14.8, 14.8), (10.5, 18.5), (-7.6, 7.6), .30); g = lambda x, y, z, a, b, c, p: f.ball((x, y, z), 1, (a, b, c)) * min(a, b, c) if p else 0
    def heap(x, y, z, a, b, c, ry, n, tr, colr, fz): X = (f.X - x) * cos(ry) + (f.Z - z) * sin(ry); Z = -(f.X - x) * sin(ry) + (f.Z - z) * cos(ry); d = (np.sqrt((np.abs(X) / a) ** 3 + (np.abs(Z) / c) ** 3 + (np.abs(f.Y - y) / b) ** 3 + 1e-9) ** .67 - 1) * b * .8 + .22 * np.sin(X * fz + 1.1 * np.sin(Z * .7) + n) + .16 * np.sin(Z * 1.3 + X * .4 + n); return col(solid(f, np.maximum(d, 11 - f.Y), 'cloth', tr, sym=False, longest=4, hard=70), colr)
    out += [heap(-8.2, 13.2, .5, 6.0, 3.0, 6.6, .1, 0, 480, (.55, .15, .20), 1.1), heap(6.4, 13.0, 1.0, 7.4, 2.7, 6.2, -.12, 2, 480, (.22, .32, .52), 1.0), heap(-.6, 14.4, -2.2, 5.0, 2.4, 4.4, .5, 4, 420, (.80, .74, .60), 1.4)]
    boa = tube([(-1.5, 16.4, 1.5), (2, 15.9, 4), (6, 16.0, 6.4), (9.4, 15.0, 8.6), (10.8, 11, 9.8), (11.4, 5.5, 9.9), (12.6, 1.6, 10.6), (16, .95, 12.6), (20, .95, 13), (23, .95, 11)], .95, 'wool', 9, round_=1.4); boa = col(boa, (.48, .20, .56)); out += [boa, fuzz(boa, 800, 1.35, w=.18, lean=.55, k=(.75, 1.3))]
    return out
def ghostchair():      # armchair under a dust sheet, 16 high, facing +Z
    f = Field((-11.6, 11.6), (-.3, 16.8), (-10.6, 11.6), .34); d = f.box((0, 4.6, 1.0), (6.2, 3.6, 6.2), 1.2); d = smin(d, f.box((0, 8.4, -5.6), (6.2, 6.9, 1.5), 1.4), 2.2)
    for s in (-1, 1): d = smin(d, f.box((s * 7.0, 5.4, .2), (1.3, 4.0, 6.2), 1.2), 1.8); d = smin(d, f.ball((s * 6.3, 13.6, -5.4), 1.9), 1.5)
    a = np.arctan2(f.Z, f.X); low = np.clip((8.5 - f.Y) / 8.5, 0, 1); d = d - 1.15 * low ** 1.5 + .42 * low * np.sin(a * 15 + .7 * np.sin(a * 4)) + .10 * wob(f.X, f.Y, f.Z, .9) + .16 * np.clip(1 - np.abs(np.abs(f.X) - 5.4) / 2, 0, 1) * np.sin(f.Y * 1.3 + f.X); d = np.maximum(d, .03 - f.Y)
    return [solid(f, d, 'cloth', 2300, sym=False, longest=4, hard=70).tint(lambda x, y, z: np.tile((.74, .74, .78), (len(x), 1)) * (.88 + .12 * step(0, 4, y))[:, None])]
def catstatue():      # black glazed cat, 11.8 high, sits on y = 0
    f = Field((-4.4, 4.4), (-.1, 12.2), (-4.0, 3.4), .15); A = np.abs(f.X)
    class B: pass
    m = B(); m.X, m.Y, m.Z = A, f.Y, f.Z; d = chain(f, [(0, 2.0, -1.0, 2.15), (0, 4.4, -.3, 1.75), (0, 6.4, .3, 1.3), (0, 7.8, .45, 1.05)], .8); d = smin(d, np.sqrt(((A - 1.75) / .9) ** 2 + ((f.Y - 1.75) / 1.15) ** 2 + ((f.Z + .2) / 1.25) ** 2) * 1.0 - 1.45, .5); d = smin(d, cap(m, (.75, 5.6, .85), (.80, .7, 1.75), .62, .44), .35); d = smin(d, np.sqrt((A - .82) ** 2 + ((f.Y - .42) / .8) ** 2 + ((f.Z - 2.05) / 1.35) ** 2) - .52, .2)
    h = f.ball((0, 9.3, .75), 1.75, (1.08, .92, .95)); h = smin(h, f.ball((0, 8.85, 2.05), .72, (1.15, .8, .9)), .4); h = smin(h, cap(m, (1.05, 10.3, .5), (1.42, 11.7, .4), .62, .10), .3); d = smin(d, h, .5); d = smin(d, chain(f, [(1.2, .6, -2.4, .5), (3.0, .55, -1.6, .48), (3.55, .5, .3, .45), (2.7, .48, 1.7, .38), (1.7, .45, 2.4, .25)], .3), .2); d = np.maximum(d, .02 - f.Y)
    out = [col(solid(f, d, 'ink', 1700, sym=False, longest=2, hard=70), (.085, .078, .11)), lit(lathe([(7.55, 1.22), (7.75, 1.34), (7.95, 1.22)], 'gilt', 18, 'y', (0, 0, .45), 60), 1), lit(ball((0, 7.35, 1.78), .28, 'gilt', 8, 6), 1), lit(col(ball((0, 9.02, 2.68), .17, 'gloss', 7, 5, (1.2, .8, .7)), (.45, .20, .24)), 1)]
    for s in (-1, 1): e = ball((s * .72, 9.55, 2.08), .40, 'glim', 10, 7, (1, .78, .7)); out += [lit(col(e, (1, .80, .16)), 1), lit(ball((s * .74, 9.55, 2.31), .16, 'black', 6, 5, (.42, 1.6, .5)), 1)]
    return out
def tome(k):      # closed book 8 x 1.8 x 6 lying flat, in the instance's colour; k = 0: back towards +Z, 1: pages
    s = 1 if k == 0 else -1; out = [rbox((0, y, -s * .05), (8, .17, 6), .06, 'dyedm') for y in (.09, 1.71)]; P = [(s * (2.7 + .42 * cos(a)), .9 + .81 * sin(a)) for a in np.linspace(-PI / 2, PI / 2, 8)]; b = grid_part([[(x, y, z) for z, y in P] for x in (-4, 4)], 'dyedm', 40, s > 0); out.insert(0, lit(b, .9)); out.append(lit(bx((0, .9, -s * .15), (7.7, 1.5, 5.6), 'paper', skip=('-y', '+y')), .8))
    for x in (-3.0, -1.5, 1.5, 3.0): out.append(lit(tube([(x, y, z + s * .02) for z, y in P], .085, 'gilt', 4), 1))
    return out + [lit(col(mould(6.6, 4.6, [(.1, 0), (.1, .02), (0, .02), (0, 0)], 'gilt'), GOLD).moved(rot('x', -PI / 2), (0, 1.79, -s * .05)), 1)]
def bear():
    import vh_lib; vh_lib.LOD = .5
    try: T = toybox.teddy()
    finally: vh_lib.LOD = 1
    return [p.moved(G0 * .385) for p in T] + [lit(col(p, (.55, .10, .12)), .9) for s in (-1, 1) for p in [ball((s * 1.0, 7.9, 3.2), .8, 'cloth', 8, 6, (1.15, .7, .45))]] + [lit(col(ball((0, 7.9, 3.4), .38, 'cloth', 7, 5), (.42, .07, .09)), 1)]
def jackbox():      # box 6, spring, clown; 17.4 high
    out = [col(bx((0, 3, 0), (5.7, 5.7, 5.7), 'gloss', skip=('+y',)), (.18, .36, .66))]
    for k in range(4): out += [lit(p, .9) for p in at([col(mould(4.6, 4.6, [(.7, 2.86), (.7, 3.06), (.1, 3.06), (0, 2.88)], 'gloss', 0, 3), (.86, .64, .20)), col(rects([(1.5, 1.5, 0), (1.45, 1.45, .08), (0, 0, .08)], 0, 0, 'gloss').moved(rot('z', PI / 4), (0, 3, 2.86)), [(.80, .16, .18), (.92, .88, .78)][k % 2])], ry=k * PI / 2)]
    out += [lit(col(bx((0, 5.9, 0), (5.4, .1, 5.4), 'any', skip=('-y',)), (.10, .07, .09)), .7)] + [lit(p, .9) for p in [q.moved(rot('x', -.28), (0, 6.0, -3.0)) for q in [col(rbox((0, 3.0, -.15), (6.0, 6.0, .3), .1, 'gloss'), (.18, .36, .66)), col(mould(4.6, 4.6, [(.7, 0), (.7, .1), (.1, .1), (0, 0)], 'gloss', 0, 3.0), (.86, .64, .20))]]]
    t = np.linspace(0, 1, 91); out.append(lit(tube([((1.35 - .3 * q) * cos(q * TAU * 6), 5.9 + 5.3 * q, (1.35 - .3 * q) * sin(q * TAU * 6)) for q in t], .13, 'steel', 5), .8)); n = 33; A = np.linspace(0, TAU, n)
    for y, r, c in ((11.0, 2.4, (.86, .64, .20)), (11.35, 2.0, (.80, .16, .18))): out.append(lit(col(grid_part([[(q * cos(a), y + h + .16 * sin(a * 12) * (q > 1), q * sin(a)) for a in A][::-1] for q, h in ((.4, -.15), (r, -.05), (r, .1), (.4, .25))], 'satin', 60), c), .9))
    out += [col(ball((0, 13.1, 0), 1.9, 'gloss', 18, 12), (.95, .87, .80)), lit(col(ball((0, 13.0, 1.95), .52, 'gloss', 9, 7), (.85, .12, .12)), 1), lit(col(tube([(1.0 * sin(a), 12.75 - .72 * cos(a) + .1, 1.62 + .22 * cos(a)) for a in np.linspace(-1.2, 1.2, 9)], .13, 'gloss', 6), (.80, .10, .12)), 1)]
    for s in (-1, 1): out += [lit(ball((s * .68, 13.65, 1.62), .28, 'ink', 8, 6, (1, 1.2, .6)), 1), lit(col(ball((s * .68, 13.68, 1.52), .5, 'gloss', 8, 5, (.8, 1.5, .5)), (.24, .46, .74)), 1), lit(col(ball((s * 1.75, 12.7, .75), .42, 'gloss', 8, 5), (.94, .56, .52)), 1)] + [lit(col(ball((s * (1.75 + .3 * (i % 2)), 13.4 + .55 * i, -.1 - .3 * (i % 2)), .72, 'wool', 8, 6), (.90, .42, .10)), .8) for i in range(3)]
    out += [col(lathe([(0, 1.75), (.12, 1.8), (1.8, 1.0), (3.4, .12), (3.45, 0)], 'satin', 16, 'y', (0, 0, 0), 45), (.46, .20, .56)).moved(rot('z', -.12), (0, 14.35, 0)), lit(col(ball((.42, 17.9, 0), .42, 'wool', 8, 6), (.94, .80, .30)), 1)] + [lit(p, .9) for p in [tube([(3.0, 3, 0), (3.8, 3, 0), (3.8, 4.3, 0)], .13, 'steel', 6, round_=.15), col(ball((3.8, 4.5, 0), .34, 'gloss', 8, 6), (.80, .16, .18))]]; return out
def drum():      # toy drum with cords and two sticks
    out = [lit(col(lathe([(.4, 3.9), (4.7, 3.9)], 'gloss', 36, 'y'), (.70, .15, .16)), .85), lathe([(0, 0), (0, 4.1), (.08, 4.22), (.6, 4.22), (.68, 4.1), (.68, 3.85)], 'gilt', 36, 'y'), lathe([(4.5, 3.85), (4.5, 4.12), (4.58, 4.24), (5.12, 4.24), (5.2, 4.1), (5.15, 3.98)], 'gilt', 36, 'y'), lit(col(lathe([(5.08, 4.0), (5.12, 0)], 'any', 36, 'y'), (.90, .85, .72)), 1)]; n = 12
    for i in range(n): a, b, c = [(i + q) / n * TAU for q in (0, .5, 1)]; out += [lit(col(tube([(4.05 * cos(a), .7, 4.05 * sin(a)), (4.03 * cos(b), 4.5, 4.03 * sin(b))], .09, 'any', 4), CREAM), .9), lit(col(tube([(4.03 * cos(b), 4.5, 4.03 * sin(b)), (4.05 * cos(c), .7, 4.05 * sin(c))], .09, 'any', 4), CREAM), .9)]
    for s in (-1, 1): out += [lit(p.moved(rot('y', s * .45 + .2), (s * .7, 5.36, .3)), .9) for p in [col(tube([(-3.4, .05, 0), (2.8, .05, 0)], [.17, .12], 'oakx', 7), (.80, .62, .40)), col(ball((3.0, .08, 0), .28, 'oakx', 8, 6, (1.4, 1, 1)), (.84, .66, .44))]]
    return out
def sweet():      # wrapped sweet along X, 3.4 long, origin at the middle, in the instance's colour with white bands
    out = [ball((0, 0, 0), .60, 'sugar', 12, 8, (1.45, 1, 1))]; n = 17; A = np.linspace(0, TAU, n)
    for s in (-1, 1): p = grid_part([[(s * x, r * (1 + k * sin(a * 8)) * cos(a), r * (1 + k * sin(a * 8)) * sin(a)) for a in A] for x, r, k in ((.70, .22, 0), (.92, .14, .1), (1.62, .56, .16))], 'sugar', 50, s < 0); out += [lit(p, .9), lit(grid_part([[(s * 1.62, .56 * (1 + .16 * sin(a * 8)) * cos(a), .56 * (1 + .16 * sin(a * 8)) * sin(a)) for a in A], [(s * 1.2, .06 * cos(a), .06 * sin(a)) for a in A]], 'sugar', 50, s < 0), .8), lit(lathe([(-.09, .575), (0, .60), (.09, .575)], 'china', 12, 'x', (s * .34, 0, 0)), 1)]
    return out
def corn():      # candy corn lying flat, 1.6 long, tip at +X
    f = Field((-1.0, 1.1), (-.05, .75), (-.8, .8), .05); d = smax(f.plan([(-.78, -.66, .2), (.85, -.12, .1), (.85, .12, .1), (-.78, .66, .2)], .1), np.abs(f.Y - .30) - .28, .22); return [paint(solid(f, d, 'gloss', 130, longest=1, hard=70), (.96, .60, .10), [(lambda x, y, z: x - .32, (.96, .93, .84)), (lambda x, y, z: -.32 - x, (.95, .78, .16))])]


# ------------------------------------------------------------------ attic: hazards and markers
def spider():      # body with eyes, looking towards -Z
    f = Field((-2.1, 2.1), (-1.0, 2.6), (-2.2, 3.2), .1); d = smin(f.ball((0, .75, 1.0), 1.5, (1.12, .92, 1.22)), f.ball((0, .5, -.85), .88, (1.05, .85, 1.1)), .22); d = d + .02 * wob(f.X, f.Y, f.Z, 4)
    def tc(x, y, z): c = np.tile((.17, .12, .22), (len(x), 1)); a = np.abs(x); c = lay(c, (.72, .30, .16), step(.12, .0, np.abs(a - .42 - .18 * np.sin((z - 1) * 5)) - .06) * step(1.2, 1.5, y) * step(.1, .4, z)); return lay(c, (.42, .34, .52), .5 * step(.1, .5, wob(x, y, z, 5)))
    b = solid(f, d, 'wool', 620, sym=False, longest=1.2, hard=70).tint(tc); out = [b, fuzz(b, 420, .42, lean=.7)]
    for x, y, r in ((-.27, .78, .21), (.27, .78, .21), (-.58, .92, .13), (.58, .92, .13), (-.2, 1.12, .10), (.2, 1.12, .10)): out.append(lit(col(ball((x, y, -1.68 + .35 * abs(x) + (.18 if y > 1 else 0)), r, 'glim', 8, 6), (1, .22, .12)), 1))
    return out + [lit(tube([(s * .22, .22, -1.55), (s * .28, -.05, -1.85), (s * .14, -.32, -1.8)], [.14, .11, .02], 'black', 6), .9) for s in (-1, 1)]
def spiderlegs():
    out = []
    for s in (-1, 1):
        for k in range(4): M = rot('y', s * (.5 - k * .32) + (PI if s < 0 else 0)); q = [tube([(-.2, 0, 0), (.9, .75, 0), (1.85, 1.25, 0)], [.17, .15, .13], 'wool', 6), ball((1.88, 1.25, 0), .17, 'wool', 6, 4), tube([(1.88, 1.25, 0), (2.55, .30, 0), (3.0, -.82, 0)], [.13, .10, .03], 'wool', 6)] + [tube([(x, y, 0), (x + .22, y + .16, z)], [.03, .005], 'wool', 3) for x, y in ((.8, .78), (1.4, 1.1), (2.3, .75), (2.6, .2)) for z in (-.18, .18)]; out += [lit(col(p.moved(M, (s * .7, .5, -.6 + k * .55)), (.15, .11, .17) if i != 1 else (.62, .26, .14)), .8) for i, p in enumerate(q)]
    return out
def trapleaf(w, l):      # w along X, from the hinge at z = 0 towards -Z; top at y = .16
    n = 4; b = l / n; g = np.random.default_rng(int(w * 10)); out = [col(rbox((0, 0, -b * (i + .5)), (w, .28, b - .07), .06, 'planks'), np.array((.52, .36, .22)) * g.uniform(.85, 1.15)) for i in range(n)]
    for s in (-1, 1): x = s * w * .34; out += [lit(extr([(-.24, -l * .86), (0, -l * .94), (.24, -l * .86), (.24, -.05), (-.24, -.05)], .12, .19, 'iron').moved(np.array([[1, 0, 0], [0, 0, 1], [0, 1, 0]], float) @ np.diag([-1., 1, 1]), (x, 0, 0)), .9)] + [lit(ball((x, .18, -l * t), .09, 'iron', 6, 3), 1) for t in (.15, .42, .7)] + [lit(tube([(x - .3, .12, -.02), (x + .3, .12, -.02)], .13, 'iron', 7), .9)]
    return out + [lit(tube([(.42 * cos(a), .22, -l * .8 + .42 * sin(a)) for a in np.linspace(0, TAU, 13)[:-1]], .07, 'iron', 5, closed=True), 1)]
def candlestick():      # start: brass stick with a black candle, flame at y = 12.5
    out = [lathe([(0, 0), (0, 2.5), (.2, 2.62), (.5, 2.5), (.75, 1.6), (1.1, 1.0), (1.4, .62), (1.8, .95), (2.2, .6), (3.6, .48), (4.0, .8), (4.4, .82), (4.8, .5), (5.7, .56), (6.1, 1.25), (6.5, 1.5), (6.62, 1.45), (6.4, 1.05), (6.4, .92), (7.1, .94), (7.1, .8)], 'brass', 20, 'y', angle=40)]; return out + [q if i != 0 else q for i, q in enumerate(candle(0, 6.8, 0, 5.1, .78, 1, 'ink', 1.6))][:1] + [flame(0, 12.5, 0, 1.7)] + [lit(tube([(.74 * cos(a), 11.8, .74 * sin(a)), (.86 * cos(a), 11.8 - l * .5, .86 * sin(a)), (.86 * cos(a), 11.8 - l, .86 * sin(a))], [.14, .15, .24], 'ink', 6), .9) for a, l in ((.4, 1.6), (1.7, 3.0), (2.9, 2.0), (4.1, 3.6), (5.3, 1.3))] + [lit(tube([(0, 11.7, 0), (0, 12.1, 0)], .07, 'black', 4), .9)]
def ghost():      # sheet, 11.6 high; two raised arms; eyes and mouth come from the game at (+-1.2, 8.4, 3.7) and (0, 6.6, 4.1)
    n = 61; A = np.linspace(0, TAU, n); H = [0, .5, 1.2, 2.2, 3.4, 4.6, 5.6, 6.4, 7.2, 8.0, 8.8, 9.6, 10.3, 10.9, 11.3, 11.45]; Rr = [5.2, 4.9, 4.6, 4.3, 4.05, 3.9, 3.8, 3.75, 3.7, 3.62, 3.4, 3.0, 2.4, 1.55, .7, 0]; P = []
    for h, r in zip(H, Rr):
        w = max(0, 1 - h / 6.5) ** 1.1; row = []
        for a in A:
            arm = sum(math.exp(-((math.remainder(a - q, TAU)) / .26) ** 2) for q in (.45, PI - .45)) * math.exp(-((h - 6.4) / 1.05) ** 2) * 2.4; q = r * (1 + .11 * w * sin(a * 9 + .5 * sin(a * 2)) + .05 * w * sin(a * 5)) + arm; row.append((q * cos(a), h + (.55 * sin(a * 9) * max(0, 1 - h / .9)) + arm * .28, q * sin(a)))
        P.append(row[::-1])
    return [lit(col(grid_part(P, 'any', 80), (1, 1, 1)), 1)]
def potion():      # bottle lying along X, neck towards +X; body between x = -3 and 3, radius 2.6; the cork beside it
    c = (.16, .46, .26); M = rot('z', -PI / 2); b = lathe([(-3.1, 0), (-3.1, 2.2), (-2.9, 2.5), (-2.5, 2.6), (1.9, 2.6), (2.7, 2.3), (3.5, 1.4), (4.1, 1.0), (5.6, .92), (5.7, 1.2), (6.2, 1.22), (6.3, 1.0), (6.25, .72), (5.4, .7), (5.4, 0)], 'gloss', 26, 'x', (0, 2.6, 0), 45); b.tint(lambda x, y, z: mix((.10, .34, .18), (.30, .72, .38), np.clip((y - .6) / 4, 0, 1)))
    return [b, lit(col(disc(.68, .03, 'brew', 14, 'x', (5.43, 2.6, 0)), (.30, 1, .40)), 1)] + [p.moved(rot('y', .7), (5.6, .82, -3.6)) for p in [col(lathe([(-.9, 0), (-.9, .62), (-.8, .7), (.75, .82), (.9, .74), (.9, 0)], 'any', 14, 'x'), (.62, .44, .27))]]
def tealight():      # tin cup 1.25, flame centre at y = 1.7
    n = 41; A = np.linspace(0, TAU, n); r = lambda k, a: k * (1 + .018 * sin(a * 20)); cup = grid_part([[(r(k, a) * cos(a), y, r(k, a) * sin(a)) for a in A][::-1] for y, k in ((0, 1.12), (.95, 1.22), (1.02, 1.32), (1.05, 1.26), (.85, 1.16))], 'steel', 45); w = lathe([(.78, 1.17), (.84, .9), (.80, .45), (.80, 0)], 'ember', 16, 'y', angle=80).tint(lambda x, y, z: mix((.95, .62, .26), (.44, .26, .13), np.clip(np.hypot(x, z) / 1.05, 0, 1)))
    return [cup, lit(w, 1), lit(tube([(0, .8, 0), (.03, 1.25, 0)], .05, 'black', 4), .9), flame(0, 1.68, 0, 1.25)]
def lampold():      # broken standard lamp, shade slipped to one side
    f = Field((-5.6, 6.4), (8.6, 16.6), (-5.4, 5.4), .2); out = [lathe([(0, 0), (0, 3.2), (.2, 3.45), (.7, 3.4), (1.0, 2.4), (1.3, .9), (1.8, .5), (2.4, .62), (2.8, .42), (6.6, .38), (7.0, .6), (7.4, .38), (12.4, .36), (12.6, .7), (13.2, .7), (13.3, 0)], 'iron', 18, 'y', angle=40)]; M = rot('z', .5); n = 49; A = np.linspace(0, TAU, n); P = []
    for y, r in ((0, 4.5), (.25, 4.62), (2.2, 3.5), (4.4, 2.2), (4.6, 2.2)): P.append([((r * (1 + .035 * sin(a * 12)) * cos(a)), y - (.35 * abs(sin(a * 6)) if y == 0 else 0), r * (1 + .035 * sin(a * 12)) * sin(a)) for a in A][::-1])
    s = [lit(grid_part(P, 'cloth', 60).tint(lambda x, y, z: lay(np.tile((.60, .50, .32), (len(x), 1)), (.40, .16, .16), step(.5, .3, y) + step(4.1, 4.3, y))), .7), lit(col(grid_part([r[::-1] for r in P[1:4]], 'cloth', 60), (.36, .29, .19)), .5)]; return out + [lit(p.moved(M, (1.6, 10.6, 0)), p.lit) for p in s] + [lit(col(ball((0, 13.6, 0), .7, 'gloss', 10, 8, (1, 1.2, 1)), (.70, .70, .66)), .9)]


# ------------------------------------------------------------------ attic: clutter
def witchhat():      # 13 wide, 11 high, tip bent towards -X
    f = Field((-7.2, 7.2), (-.3, 11.6), (-7.1, 7.1), .2); r = np.sqrt(f.X ** 2 + f.Z ** 2); a = np.arctan2(f.Z, f.X); y0 = .45 + .32 * np.sin(a * 3 + .6) * np.clip(r / 6.5, 0, 1) ** 2; brim = np.maximum(np.abs(f.Y - y0) - .20, r - 6.5) * .9; c = chain(f, [(0, .4, 0, 3.3), (-.3, 3.4, 0, 2.45), (-.9, 6.2, .1, 1.7), (-1.9, 8.6, .2, 1.1), (-3.4, 10.1, .1, .65), (-5.0, 10.2, 0, .22)], .8); c = np.maximum(c, .35 - f.Y); d = smin(brim, c, .7) + .10 * np.sin(f.Y * 2.1 + a * 2) * np.clip(1 - np.abs(f.Y - 5.5) / 3.5, 0, 1)
    p = solid(f, d, 'cloth', 1500, sym=False, longest=2.4, hard=70); p = paint(p, (.27, .17, .38), [(lambda x, y, z: np.minimum(np.minimum(y - 1.15, 2.35 - y), 4.6 - np.hypot(x, z)), (.86, .62, .20))]); return [p] + [lit(q, 1) for q in [mould(1.0, .9, [(.3, 3.05), (.3, 3.45), (0, 3.45), (0, 3.2)], 'brass', -.1, 1.75), rbox((-.1, 1.75, 3.35), (.16, .9, .12), .04, 'brass')]]
def lean(w, h, k):      # old picture leaning against the wall, w x h, canvas darkened by age
    fr = [((.72, .55, .24), 'gilt'), ((.22, .13, .09), 'maho'), ((.50, .34, .20), 'oak')][k]; out = [col(mould(w - 3, h - 3, [(1.5, -.5), (1.5, .45), (1.15, .75), (.8, .5), (.4, .55), (0, .25), (0, .05)], fr[1]), fr[0]), lit(bx((0, 0, -.45), (w - .4, h - .4, .1), 'oak', skip=('+z',)), .5)]; nx, ny = 23, 27; X, Y = np.linspace(-1, 1, nx), np.linspace(-1, 1, ny); T = np.zeros((ny, nx, 3))
    for j, y in enumerate(Y):
        for i, x in enumerate(X):
            if k == 0:      # house on a hill under the moon
                c = np.array((.10, .13, .20)) + np.array((.16, .17, .18)) * float(np.clip(.5 - y * .4, 0, 1)); c = np.array((.92, .88, .70)) if math.hypot(x - .4, (y - .5) * h / w) < .20 else c; hill = -.45 + .3 * math.exp(-((x + .2) / .5) ** 2); c = np.array((.07, .08, .07)) if y < hill else c; c = np.array((.045, .04, .05)) if (abs(x + .25) < .22 and y < .1) or (abs(x + .4) < .08 and y < .32) else c; c = np.array((.95, .70, .25)) if abs(x + .2) < .06 and abs(y + .02) < .06 else c
            elif k == 1: c = np.array((.20, .16, .10)); c = np.array((.74, .58, .46)) if math.hypot(x / .30, (y - .25) / .36) < 1 else c; c = np.array((.10, .09, .13)) if y < -.18 and abs(x) < .62 + .3 * (-.18 - y) else c; c = np.array((.13, .09, .06)) if y > .45 and math.hypot(x / .38, (y - .42) / .30) < 1 else c
            else: c = np.array((.38, .42, .42)) * (1 + .25 * y) if y > -.25 else np.array((.12, .20, .22)) * (1 + .3 * sin(x * 9 + y * 20)); c = np.array((.14, .09, .06)) if abs(y + .27) < .1 and abs(x + .1) < .34 else c; c = np.array((.72, .66, .54)) if -.12 < y < .55 and abs(x + .1) < .26 * (1 - (y + .12) / .9) else c
            T[j, i] = c
    out.append(lit(sheet([[(x * (w - 3) / 2, y * (h - 3) / 2, .1) for x in X] for y in Y], 'gloss', T, up=(0, 0, 1)), 1)); return [lit(p.moved(rot('x', -.18), (0, h / 2 * cos(.18) + .1, 0)), max(p.lit, .5)) for p in out]
def hatboxes():      # two round boxes with stripes and a bow
    def box(r, h, c0, c1, lidc): p = lathe([(0, 0), (0, r)] + [(h, r)], 'paper', 48, 'y', angle=30); A = np.arctan2(p.V[p.F].mean(1)[:, 2], p.V[p.F].mean(1)[:, 0]); p.C = np.repeat(np.where((np.floor((A + PI) / TAU * 48 + 1e-6) // 2 % 2 == 0)[:, None], np.array(c0), np.array(c1))[:, None], 3, 1); return [lit(p, .85), col(lathe([(h - .9, r + .02), (h - .9, r + .26), (h - .1, r + .30), (h + .1, r + .15), (h + .12, 0)], 'paper', 36, 'y', angle=35), lidc)]
    out = box(5, 6.4, (.84, .66, .74), (.94, .88, .82), (.48, .20, .36)) + at(box(3.8, 4.8, (.24, .38, .46), (.80, .74, .60), (.88, .80, .62)), .6, 6.5, 0, .3)
    for a in (0, PI / 2): out.append(lit(col(tube([(.6 + 4.15 * cos(a), 6.8, 4.15 * sin(a)), (.6 + 4.15 * cos(a), 11.42, 4.15 * sin(a)), (.6 - 4.15 * cos(a), 11.42, -4.15 * sin(a)), (.6 - 4.15 * cos(a), 6.8, -4.15 * sin(a))], .16, 'satin', 4), (.62, .14, .18)), .9))
    return out + [lit(col(tube([(.6, 11.5, 0), (.6 + s * .8, 12.2, .3), (.6 + s * 1.9, 12.0, .1), (.6 + s * 1.7, 11.6, -.2), (.6, 11.5, 0)], [.1, .22, .28, .22, .1], 'satin', 6), (.66, .15, .19)), .9) for s in (-1, 1)] + [lit(col(ball((.6, 11.65, 0), .32, 'satin', 7, 5), (.56, .12, .16)), 1)]
def broom():      # besom leaning, handle top at x = -3.3, y = 25, twigs on the floor at x = 2.5
    M = rot('z', .235); g = np.random.default_rng(2); p = [col(tube([(0, 5, 0), (.15, 12, .1), (-.1, 19, 0), (0, 26, 0)], [.36, .34, .36, .30], 'oak', 8), (.52, .37, .22)), lathe([(.3, 2.2), (2.0, 2.0), (4.4, 1.3), (6.4, .8), (7.2, .55)], 'straw', 14, 'y', angle=60)] + [lit(col(lathe([(y, r), (y + .15, r + .14), (y + .3, r)], 'any', 14, 'y'), (.34, .12, .10)), .9) for y, r in ((5.0, 1.12), (5.8, .92))]
    V = [];
    for i in range(70): a = g.uniform(0, TAU); r = 2.3 * math.sqrt(g.random()) ; p.append(lit(col(tube([(.45 * r * cos(a), 5.2, .45 * r * sin(a)), (.95 * r * cos(a), 2.4, .95 * r * sin(a)), (1.2 * r * cos(a + .1), g.uniform(-.1, .7), 1.2 * r * sin(a + .1))], [.10, .09, .03], 'any', 3), np.array((.70, .53, .27)) * g.uniform(.7, 1.2)), .8))
    return [lit(q.moved(M, (2.7, .55, 0)), max(q.lit, .4)) for q in p]
def rugroll():      # rolled carpet along Z, 40 long, radius 2.2; fringe and the spiral at the ends
    t = np.linspace(0, 1, 97); sp = [(2.2 - 1.75 * q, q * TAU * 3.5 + .5) for q in t]; out = [lathe([(-20, 0), (-20, 2.2), (20, 2.2), (20, 0)], 'cloth', 26, 'z', (0, 2.2, 0)).tint(lambda x, y, z: lay(lay(np.tile((.46, .15, .16), (len(x), 1)), (.76, .60, .32), step(.05, .0, np.abs(np.abs(z) - 18.4) - .35)), (.20, .17, .30), step(.05, 0, np.abs(np.abs(z) - 17.2) - .4)))]
    out = [lathe([(z, 2.2) for z in (-20, -18.9, -18.7, -18.1, -17.9, -17.6, -17.4, -16.8, -16.6, 16.6, 16.8, 17.4, 17.6, 17.9, 18.1, 18.7, 18.9, 20)], 'cloth', 26, 'z', (0, 2.2, 0)).tint(lambda x, y, z: lay(lay(np.tile((.46, .15, .16), (len(x), 1)), (.76, .60, .32), (np.abs(np.abs(z) - 18.4) < .45).astype(float)), (.20, .17, .30), (np.abs(np.abs(z) - 17.1) < .45).astype(float)))]
    for s in (-1, 1): out += [lit(col(disc(2.15, .1, 'cloth', 26, 'z', (0, 2.2, s * 19.95)), (.30, .12, .12)), .8), lit(col(tube([(r * cos(a), 2.2 + r * sin(a), s * 20.0) for r, a in sp], .10, 'cloth', 4), (.66, .48, .30)), .9)] + [lit(col(tube([(2.15 * cos(a), 2.2 + 2.15 * sin(a), s * 19.9), (2.15 * cos(a) + .1, max(.1, 2.2 + 2.1 * sin(a)), s * 20.9)], .07, 'any', 3), CREAM), .9) for a in np.linspace(0, TAU, 22)[:-1]]
    return out + [lit(col(lathe([(-.35, 2.24), (-.3, 2.36), (.3, 2.36), (.35, 2.24)], 'any', 26, 'z', (0, 2.2, z)), (.70, .58, .38)), .9) for z in (-9, 9)]
def oilcrate():      # crate 8 x 6 x 8 with a lit oil lamp
    g = np.random.default_rng(8); out = [col(bx((0, 3, 0), (7.5, 5.6, 7.5), 'planks'), (.22, .15, .10))]
    for k in range(4): out += [lit(p, .8) for p in at([col(rbox((0, .75 + i * 1.5, 3.85), (7.7, 1.38, .3), .06, 'planks'), np.array((.56, .40, .25)) * g.uniform(.85, 1.15)) for i in range(4)] + [col(rbox((-3.45, 3, 4.05), (.9, 5.9, .25), .05, 'oak'), (.50, .35, .21))] + [ball((-3.45, y, 4.18), .1, 'iron', 5, 3) for y in (.7, 2.2, 3.7, 5.2)], ry=k * PI / 2)]
    out += [lit(col(rbox((0, 6.0, -3 + i * 2.0), (8.2, .3, 1.9), .07, 'planks'), np.array((.58, .42, .26)) * g.uniform(.85, 1.15)), .9) for i in range(4)]
    out += [lathe([(6.15, 0), (6.15, 1.5), (6.35, 1.6), (6.5, 1.0), (6.9, .6), (7.2, 1.5), (7.9, 1.8), (8.6, 1.4), (8.8, .7), (9.1, .8), (9.3, .75), (9.3, 0)], 'brass', 20, 'y', angle=45), lit(knob(1.55, 9.0, 0, .2).moved(G0), .9), lit(lathe([(9.3, .72), (9.8, 1.05), (10.6, 1.15), (11.5, .85), (12.6, .62), (13.2, .66)], 'flame', 16, 'y', angle=80).tint(lambda x, y, z: mix((1, .74, .36), (.62, .36, .16), np.clip((y - 10.4) / 2.6, 0, 1))), 1), lit(lathe([(13.2, .70), (13.3, .62), (13.1, 0)], 'black', 14, 'y'), .9)]; return out
def deadleaf(k):      # curled maple leaf, 3 long, in the instance's colour; seen from both sides
    P = [[(1.6, 0), (1.0, .28), (1.05, .75), (.5, .55), (.2, 1.0), (-.1, .55), (-.6, .6), (-.7, .12), (-.8, 0)], [(1.7, 0), (1.2, .35), (.9, .28), (.7, .62), (.35, .42), (.1, .72), (-.25, .42), (-.6, .3), (-.9, 0)]][k]; Q = P + [(x, -y) for x, y in P[-2:0:-1]]; V = [(0, .02, 0)] + [(x, .10 + .22 * (x * x * .3 + y * y) * (1.2 if i % 2 else .7), y) for i, (x, y) in enumerate(Q)]; n = len(Q); F = [[0, 1 + (i + 1) % n, 1 + i] for i in range(n)]; p = smooth_part(V, F, 'leafd', 80); p.lit = 1; g = np.where(np.linalg.norm(p.V[p.F], axis=2)[..., None] < .1, .62, 1.05); p.C = np.clip(np.ones((len(p.F), 3, 3)) * g, 0, 1)
    fn = np.cross(p.V[p.F[0, 1]] - p.V[p.F[0, 0]], p.V[p.F[0, 2]] - p.V[p.F[0, 0]]);
    if fn[1] < 0: q = smooth_part(V, [f[::-1] for f in F], 'leafd', 80); q.lit = 1; q.C = p.C; p = q
    return [p, lit(col(tube([(-.75, .1, 0), (-1.5, .22, .12)], .045, 'leafy', 3), (.34, .22, .12)), 1)]


PROPS = dict(dtable=dtable, dchair=dchair, setting=setting, candelabra=candelabra, sideboard=sideboard, fireplace=fireplace, clock=clock, pendulum=pendulum, piano=piano, fern=fern, raven=raven, baluster=baluster, newel=newel, halltable=halltable, coatstand=coatstand, door=door, lantern=lantern, range=range_, ktable=ktable, cauldron=cauldron, jarshelf=jarshelf,
             bed=bed, nightstand=nightstand, blanketbox=blanketbox, rocker=rocker, horse=horse, block0=lambda: block(0), block1=lambda: block(1), block2=lambda: block(2), cradle=cradle, bookcase0=lambda: bookcase(0), bookcase1=lambda: bookcase(1), desk=desk, globe=globe, pframe=pframe, sconce=sconce, window=window,
             bigpumpkin=bigpumpkin, mini0=lambda: mini(0), mini1=lambda: mini(1), mini2=lambda: mini(2), gourd0=lambda: gourd(0), gourd1=lambda: gourd(1), pail=pail, dummy=dummy, trunk=trunk, ghostchair=ghostchair, catstatue=catstatue, tome0=lambda: tome(0), tome1=lambda: tome(1), bear=bear, jackbox=jackbox, drum=drum, sweet=sweet, corn=corn,
             spider=spider, spiderlegs=spiderlegs, trapleaf=lambda: trapleaf(6.8, 2.78), trapleafl=lambda: trapleaf(10.8, 3.38), candlestick=candlestick, ghost=ghost, potion=potion, tealight=tealight, lampold=lampold, witchhat=witchhat, lean0=lambda: lean(18, 24, 0), lean1=lambda: lean(12, 15, 1), lean2=lambda: lean(16, 12, 2), hatboxes=hatboxes, broom=broom, rugroll=rugroll, oilcrate=oilcrate, deadleaf0=lambda: deadleaf(0), deadleaf1=lambda: deadleaf(1))
