"""Christmas props shared by the Christmas tables: Kleeschen, the Housecker, Boxemännchen, fruit, presents, candles, chalets, snowy firs, Gëlle Fra, snowman, the new year in foil. 1 unit = 1 cm, figures face +X."""
from vh_lib import *
import garden, gingerbread
from garden import mix, lay, step, wob, grey, sheet, join, area, split, cut_base, align
from gingerbread import col, facet, bx, bow, needles, piping, snowman
from toybox import cap, chain, top
RNG = np.random.default_rng(612); U = RNG.uniform; garden.RNG = gingerbread.RNG = RNG
sin, cos = math.sin, math.cos
# surfaces (js/props.js): 1 times the instance's colour, 11 orange peel, 12 crust, 20 glowing, 26 stone, 28 weathered wood along X, 31 sugar and snow, 33 fur and wool, 41 gift wrap in the instance's colour, 42 glowing in the instance's colour
MAT.update(cope=((.70, .06, .13), .62, 0, .12, 0), linen=((.94, .92, .87), .86, 0, 0, 0), gilt=((.92, .69, .27), .27, 1, .3, 0), beardx=((.96, .95, .92), .92, 0, 0, 33), skinx=((.93, .72, .57), .50, 0, .3, 0), inkeye=((.04, .03, .03), .14, 0, 1, 0), bootx=((.12, .08, .06), .4, 0, .6, 0),
           robe=((.21, .145, .10), .93, 0, 0, 33), rope=((.66, .52, .33), .9, 0, 0, 0), twig=((.36, .24, .14), .8, 0, 0, 0), crust=((.70, .42, .16), .42, 0, .55, 12), raisin=((.13, .06, .045), .42, 0, .4, 0), nib=((.97, .95, .91), .55, 0, .3, 31), peel=((.95, .50, .08), .40, 0, .35, 11), leafx=((.16, .42, .17), .42, 0, .5, 0),
           nut=((.66, .48, .28), .72, 0, .08, 0), foil=((.75, .08, .14), .24, .62, .8, 0), foilw=((.95, .93, .88), .3, .35, .8, 0), giftw=((1, 1, 1), .36, 0, .55, 41), band=((1, 1, 1), .30, 0, .6, 1), timber=((.50, .32, .19), .84, 0, 0, 28), timberd=((.34, .21, .12), .84, 0, 0, 28), snow=((.95, .97, 1.0), .72, 0, .06, 31),
           lampl=((1, .66, .30), .34, 0, 0, 20), anyx=((1, 1, 1), .5, 0, .25, 1), waxi=((1, 1, 1), .42, 0, .35, 1), wick=((.05, .04, .04), .8, 0, 0, 0), flame2=((1, .62, .22), .50, 0, 0, 20), litany=((1, 1, 1), .60, 0, 0, 42), balloon=((.96, .74, .30), .13, 1, .8, 0), glassd=((.05, .07, .09), .1, .1, 1, 0), iron2=((.12, .12, .13), .5, .5, 0, 0), stonex=((.80, .75, .66), .85, 0, 0, 26),
           cloths=((.95, .94, .91), .8, 0, 0, 0), stickx=((.80, .70, .53), .6, 0, .2, 0), porcx=((.96, .95, .92), .14, 0, 1, 0), bark=((.36, .24, .16), .9, 0, 0, 28), firn=((.16, .38, .19), .85, 0, 0, 37))
RED, GOLD, WHITE = (.70, .06, .13), (.93, .70, .25), (.96, .95, .92)
LUXR, LUXW, LUXB = (.90, .16, .16), (.97, .97, .96), (.10, .62, .86)
def lit(p, k=.4): p.lit = k; return p
def wavy(a, y, n, k): return np.sin(a * n + .8 * np.sin(y * 1.3)) * k + .4 * k * np.sin(a * (n + 4) + 2 + y)


def text(t, size, mat='cloths', c=None, width=None, lift=0., spacing=1.):      # lettering in the game's display font (Lilita One, OFL): in the XY plane, facing +Z, centred on the origin, capitals about .7 size high; width: not wider than this
    font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lilita-one.ttf'), check_existing=True); cu = bpy.data.curves.new('t', 'FONT'); cu.body = t; cu.font = font; cu.size = size; cu.align_x = 'CENTER'; cu.space_character = spacing; cu.resolution_u = 3; ob = bpy.data.objects.new('t', cu); bpy.context.scene.collection.objects.link(ob)
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.calc_loop_triangles(); V = np.array([v.co[:] for v in me.vertices]); F = np.array([k.vertices[:] for k in me.loop_triangles]); bpy.data.objects.remove(ob); bpy.data.curves.remove(cu); bpy.data.meshes.remove(me)
    V[:, :2] -= (V[:, :2].min(0) + V[:, :2].max(0)) / 2; w = np.ptp(V[:, 0]); V[:, 0] *= min(1, width / w) if width else 1; V[:, 2] = lift; n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); F = np.where((n[:, 2] < 0)[:, None], F[:, ::-1], F)
    p = Part(V, F, np.tile([0., 0., 1.], (len(F), 3, 1)), mat); p.lit = .85; return p if c is None else col(p, c)


# ------------------------------------------------------------------ figures
def kleeschen():      # Saint Nicholas, 6.3 high: red cope, alb, white beard, mitre, crosier in his left hand; faces +X
    f = Field((-1.75, 1.75), (0, 3.75), (-1.7, 1.7), .045); y = f.Y; a0 = np.arctan2(f.Z, f.X); r0 = np.hypot(f.X, f.Z)
    alb = r0 - np.interp(y, [0, .5, 2.4, 3.4], [1.30, 1.16, .90, .60]) - .05 * np.sin(a0 * 15) * np.clip((2.8 - y) / 2, 0, 1); alb = smax(alb * .92, np.maximum(.05 - y, y - 3.55), .08)
    A = solid(f, alb, 'linen', 900, hard=60, longest=.9).tint(lambda x, y, z: lay(np.tile(WHITE, (len(x), 1)), (.72, .66, .58), .5 * step(.5, .0, y) + .35 * step(0, 1, -np.sin(np.arctan2(z, x) * 15)) * step(3, 1, y))); out = []
    X = f.X + .14; a = np.arctan2(f.Z, X); r = np.hypot(X, f.Z); R = np.interp(y, [.3, 1.4, 2.8, 3.3, 3.6], [1.62, 1.44, 1.16, .95, .62]) + wavy(a, y, 9, .055) * np.clip((3.0 - y) / 2.2, 0, 1) * np.clip(np.abs(a) * 1.2 - .3, 0, 1)
    W = lambda y: np.interp(y, [.3, 1.6, 2.7, 3.3], [.66, .44, .22, .10])
    d = smax(smax(r - R, -(r - R + .15), .06), np.maximum(.28 - y, y - 3.55), .08); d = smax(d, (W(y) - np.abs(a)) * r, .07)
    C = solid(f, d, 'cope', 2300, hard=60, longest=.8); C.tint(lambda x, y, z: np.array(RED)[None] * (.74 + .34 * step(-1, 1, np.sin(np.arctan2(z, x + .14) * 9 + .8 * np.sin(y * 1.3))))[:, None])
    rad = lambda x, z: np.arctan2(z, x + .14)
    C = area(C, [lambda x, y, z: W(y) + .30 / np.maximum(np.hypot(x + .14, z), .3) - np.abs(rad(x, z)), lambda x, y, z: np.hypot(x + .14, z) - .5], GOLD); C = area(C, [lambda x, y, z: .52 - y], GOLD); out += [C, A]
    for s in (-1, 1):
        out.append(tube([((R_ := float(np.interp(q, [.3, 1.4, 2.8, 3.3], [1.62, 1.44, 1.16, .95]))) * cos(s * float(W(q)) + s * .02) - .13, q, R_ * sin(s * float(W(q)) + s * .02)) for q in np.linspace(.32, 3.25, 12)], .055, 'gilt', 5))
        out += [col(ball(((1.03 + .30 * (1.9 - q) / 1.6) * cos(s * (float(W(q)) + .12)) + .02, q, (1.10 + .30 * (1.9 - q) / 1.6) * sin(s * (float(W(q)) + .12))), .07, 'porcx', 6, 4), c) for q, c in zip((.85, 1.45, 2.05), ((.12, .36, .70), (.10, .48, .26), (.12, .36, .70)))]
    out += [ball((.80, 3.05, 0), .17, 'gilt', 10, 6, (.6, 1, 1.35)), col(ball((.90, 3.05, 0), .08, 'porcx', 8, 5), (.10, .30, .75))]
    # stole down the front of the alb
    for s in (-1, 1): out.append(rbox((1.02, 1.50, s * .24), (.05, 1.9, .20), .02, 'cope', M=rot('z', .155))); out.append(rbox((1.17, .64, s * .24), (.06, .16, .24), .02, 'gilt', M=rot('z', .155)))
    out += [ball((1.18, .10, s * .38), .24, 'bootx', 8, 5, (1.4, .7, .9)) for s in (-1, 1)]
    # head, beard, hair
    h = Field((-.9, 1.3), (2.3, 4.8), (-.95, .95), .04); s_ = lambda c, r, sc=(1, 1, 1): h.ball(c, r, sc)
    A_ = np.abs(h.Z); class_ = type('B', (), {})(); class_.X, class_.Y, class_.Z = h.X, h.Y, A_
    face = smin(s_((.10, 4.02, 0), .66, (.96, 1.05, .95)), s_((.76, 4.02, 0), .14, (1, .95, .9)), .08); face = smin(face, (np.sqrt((h.X - .52) ** 2 + (h.Y - 3.93) ** 2 + (A_ - .28) ** 2) - .17), .1)
    out.append(solid(h, face, 'skinx', 420, longest=.5).tint(lambda x, y, z: lay(np.tile(MAT['skinx'][0], (len(x), 1)), (.90, .42, .34), .75 * np.exp(-((y - 3.93) ** 2 + (np.abs(z) - .32) ** 2) / .03) * (x > .3) + .5 * np.exp(-((y - 4.0) ** 2 + z * z) / .02) * (x > .7))))
    b = smin(s_((.42, 3.52, 0), .52, (.9, 1, 1.12)), cap(h, (.62, 3.35, 0), (.86, 2.62, 0), .42, .14), .25); b = smin(b, cap(class_, (.34, 3.55, .42), (.02, 4.25, .60), .20, .15), .15); b = smin(b, s_((-.22, 3.95, 0), .64, (.85, 1.05, 1.08)), .1); b = smin(b, cap(class_, (.72, 3.80, .06), (.62, 3.70, .42), .13, .06), .06) + .03 * np.sin(h.Z * 17 + 3 * np.sin(h.Y * 2.2)) * np.clip((3.9 - h.Y) * 2, 0, 1)
    b = smax(b, -(s_((.62, 4.08, 0), .46, (1.2, .62, 1.05))), .08); out.append(lit(solid(h, b, 'beardx', 900, hard=65, longest=.5).tint(lambda x, y, z: grey(.86 + .12 * step(-1, 1, np.sin(z * 17 + 3 * np.sin(y * 2.2)))) * [1, .985, .95]), .35))
    out += [ball((.70, 4.15, s * .23), .075, 'inkeye', 8, 5) for s in (-1, 1)] + [tube([(.66, 4.29, s * .10), (.70, 4.34, s * .22), (.60, 4.31, s * .36)], [.04, .06, .03], 'beardx', 5) for s in (-1, 1)]
    # mitre: two horns, front and back
    m = Field((-.85, 1.05), (4.3, 6.45), (-.85, .85), .035); x_ = m.X - .1; fr = m.front(mf([(0, 6.34, .06), (.42, 5.72, .2), (.77, 5.05, .15), (.70, 4.40, .04), (0, 4.40)])); rr = np.sqrt((x_ / 1.0) ** 2 + m.Z ** 2); shell = smax(fr, np.hypot(x_, m.Z * .96) - np.interp(m.Y, [4.4, 5.05, 6.4], [.72, .76, .52]), .06); d = smax(shell, (np.clip(m.Y - 4.95, 0, 9) * .30 + .04 - np.abs(x_)) * .9, .06)
    M = solid(m, d, 'cope', 800, hard=50, longest=.6); M.tint(lambda x, y, z: np.tile((.74, .07, .14), (len(x), 1))); M = area(M, [lambda x, y, z: 4.70 - y], GOLD); M = area(M, [lambda x, y, z: .085 - np.abs(z), lambda x, y, z: y - 4.6], GOLD); M = area(M, [lambda x, y, z: .085 - np.abs(y - 5.32), lambda x, y, z: .36 - np.abs(z)], GOLD); out.append(M)
    out += [lathe([(4.36, .73), (4.40, .765), (4.46, .74)], 'gilt', 22, 'y', (.1, 0, 0)), lathe([(4.66, .745), (4.70, .785), (4.75, .75)], 'gilt', 22, 'y', (.1, 0, 0)), ball((.12 + .30, 6.33, 0), .09, 'gilt', 8, 5), ball((-.18, 6.33, 0), .09, 'gilt', 8, 5)] + [col(ball((.86, 4.55, z), .06, 'porcx', 6, 4), c) for z, c in ((0, (.10, .30, .75)), (.34, (.10, .50, .26)), (-.34, (.10, .50, .26)))]
    # arms: the left hand holds the crosier, the right one blesses
    for s, sh, el, ha in ((-1, (.05, 3.0, -.85), (.35, 2.35, -1.22), (.60, 2.55, -1.06)), (1, (.05, 3.0, .85), (.60, 2.35, 1.12), (.98, 2.95, .86))):
        out += [tube([sh, el, tuple(np.array(el) * .25 + np.array(ha) * .75)], [.32, .30, .24], 'cope', 9, round_=.2), tube([tuple(np.array(el) * .45 + np.array(ha) * .55), tuple(np.array(el) * .12 + np.array(ha) * .88)], [.27, .22], 'gilt', 9)]
        g = Field(*[(c - .4, c + .45) for c in ha], .03); q = g.ball(ha, .19, (1, .9, .9))
        if s > 0: q = smin(q, chain(g, [(ha[0] + .03, ha[1] + .08, ha[2] - .06, .075), (ha[0] + .06, ha[1] + .38, ha[2] - .07, .06)]), .05); q = smin(q, chain(g, [(ha[0] + .03, ha[1] + .08, ha[2] + .06, .075), (ha[0] + .06, ha[1] + .37, ha[2] + .06, .06)]), .05); q = smin(q, chain(g, [(ha[0] + .1, ha[1], ha[2] - .1, .07), (ha[0] + .20, ha[1] + .16, ha[2] - .18, .055)]), .05)
        out.append(lit(solid(g, q, 'linen', 150, sym=False, longest=None)))
    sx, sz = .66, -1.08; v = [(sx, 5.95, sz)] + [(sx, 6.35 + (.52 * (1 - t * .72)) * sin(PI - t * 9.2), sz + .52 + (.52 * (1 - t * .72)) * cos(PI - t * 9.2)) for t in np.linspace(0, 1, 26)]
    out += [tube([(sx, 0, sz), (sx, 6.0, sz)], .075, 'gilt', 8), tube(v, [.09, .09, .08, .07, .05], 'gilt', 7), lathe([(5.72, .08), (5.80, .16), (5.92, .17), (6.0, .08)], 'gilt', 10, 'y', (sx, 0, sz)), lathe([(3.4, .08), (3.45, .12), (3.55, .12), (3.6, .08)], 'gilt', 8, 'y', (sx, 0, sz))]
    return out


def housecker():      # Kleeschen's dark companion, 5.6 high: hooded robe, rope belt, bundle of twigs; faces +X
    f = Field((-1.7, 1.75), (0, 5.8), (-1.65, 1.65), .05); y = f.Y; a = np.arctan2(f.Z, f.X); r = np.hypot(f.X, f.Z)
    body = r - np.interp(y, [0, .6, 2.4, 2.6, 3.6, 4.1], [1.48, 1.30, .96, .93, .98, .55]) - wavy(a, y, 8, .07) * np.clip((2.5 - y) / 2, 0, 1) - .04 * np.sin(a * 11) * np.exp(-((y - 2.9) / .3) ** 2); d = smax(body * .9, np.maximum(.04 - y, y - 4.1), .2)
    hood = smin(f.ball((-.06, 4.42, 0), 1.0, (1, 1.12, .96)), cap(f, (-.35, 5.0, 0), (-.95, 5.05, 0), .45, .12), .4); d = smin(d, hood, .35); d = smax(d, -smin(f.ball((.98, 4.36, 0), .72, (1.05, 1.12, .92)), f.ball((.45, 4.36, 0), .56, (1, 1.1, .95)), .1), .1)
    out = [solid(f, d, 'robe', 1500, hard=60, longest=.9).tint(lambda x, y, z: np.array(MAT['robe'][0])[None] * (.75 + .5 * step(-1, 1, np.sin(np.arctan2(z, x) * 8 + .8 * np.sin(y * 1.3))) * step(3, 1.5, y) + .25 * step(2.5, 3, y))[:, None])]
    out += [ball((.36, 4.34, 0), .52, 'skinx', 12, 8, (.9, 1.08, .92)).tint(lambda x, y, z: np.tile((.70, .54, .44), (len(x), 1))), ball((.90, 4.28, 0), .13, 'skinx', 7, 5).tint(lambda x, y, z: np.tile((.80, .46, .38), (len(x), 1)))] + [ball((.78, 4.50, s * .20), .10, 'porcx', 8, 5) for s in (-1, 1)] + [ball((.86, 4.49, s * .20), .05, 'inkeye', 6, 4) for s in (-1, 1)] + [tube([(.78, 4.60, s * .06), (.86, 4.68, s * .20), (.74, 4.68, s * .36)], [.05, .08, .03], 'raisin', 5) for s in (-1, 1)]
    h = Field((-.1, 1.3), (3.0, 4.4), (-.7, .7), .04); b = smin(h.ball((.52, 3.94, 0), .46, (.95, .85, 1)), cap(h, (.70, 3.75, 0), (.92, 3.20, 0), .32, .08), .2) + .035 * np.sin(h.Z * 16 + 2 * np.sin(h.Y * 3)); out.append(solid(h, b, 'raisin', 420, hard=65, longest=None)); out[-1].mat = 'robe'; col(out[-1], (.09, .065, .05))
    out += [tube([(.99 * cos(t), 2.55 + .06 * sin(t * 2), .97 * sin(t)) for t in np.linspace(0, TAU, 21)[:-1]], .09, 'rope', 6, True)] + [tube([(.98, 2.55, z), (1.12, 2.1, z * 1.1), (1.20, 1.55, z * 1.5)], [.08, .07, .10], 'rope', 5) for z in (.10, .24)]
    ha = np.array((.98, 2.95, .92)); out += [tube([(.05, 3.55, .78), (.45, 2.75, 1.18), tuple(ha - [.12, .02, .02])], [.36, .34, .33], 'robe', 9, round_=.25), ball(ha, .20, 'skinx', 8, 6).tint(lambda x, y, z: np.tile((.70, .54, .44), (len(x), 1)))]
    out += [tube([(.05, 3.55, -.78), (.35, 2.75, -1.20), (.75, 2.62, -1.0)], [.36, .34, .33], 'robe', 9, round_=.25), ball((.88, 2.62, -.95), .20, 'skinx', 8, 6).tint(lambda x, y, z: np.tile((.70, .54, .44), (len(x), 1)))]
    tw = []
    for i in range(16):
        q = i * 2.4; s = .035 * i ** .5; p0 = ha + [cos(q) * s * .8, -.85, sin(q) * s * .8]; p1 = ha + [cos(q) * s, .15, sin(q) * s]; e = p1 + np.array((.25 + .55 * cos(q) * s * 6, U(1.9, 2.8), .62 * sin(q) * s * 6)); tw.append(tube([p0, p1, (p1 + e) / 2 + [.05, .1, 0], e], [.045, .045, .035, .012], 'twig', 4))
        if i % 2: m_ = (p1 + e) / 2 + [.05, .1, 0]; tw.append(tube([m_, m_ + [U(-.2, .5), U(.5, .8), U(-.4, .4)]], [.028, .010], 'twig', 3))
    return out + tw + [tube([ha + [.17 * cos(t), -.36 + .02 * t, .17 * sin(t)] for t in np.linspace(0, 4 * PI, 21)], .035, 'rope', 4), tube([(-.9, 3.7, .3), (.1, 3.62, 1.0)], .01, 'rope', 3)]


# ------------------------------------------------------------------ things to eat
def boxemann():      # glazed brioche man, 15 long, lying on its back, head towards +X
    f = Field((-7.8, 7.9), (-.02, 3.0), (-5.6, 5.6), .1); A = np.abs(f.Z); B = type('B', (), {})(); B.X, B.Y, B.Z = f.X, f.Y / .62, A
    c = lambda P, k=.7: chain(B, [(x, y / .62, z, r) for x, y, z, r in P], k) * .72
    d = f.ball((.3, 1.05, 0), 2.75, (1.32, .55, 1)); head = f.ball((5.15, 1.10, 0), 2.45, (.98, .55, 1.02)); d = smin(d, head, .35); d = smin(d, c([(2.0, .95, 2.2, 1.05), (.6, .90, 3.8, 1.0), (.0, .85, 4.45, .92)]), .45); d = smin(d, c([(-2.0, .95, 1.35, 1.35), (-4.6, .95, 1.75, 1.22), (-6.3, .90, 2.0, 1.12)]), .40)
    d = d + .06 * wob(f.X, f.Y, f.Z, .9); d = smax(d, .02 - f.Y, .12)
    for z in (-2.1, 2.1): d = smax(d, -(np.hypot((f.X - 6.85), (f.Z - z) * 1.0) - .16), .1)
    snip = lambda x, z, w: np.hypot(np.maximum(np.abs(f.Z - z) - w, 0), np.hypot(f.X - x, (f.Y - 2.62) * .7)) - .14
    for x in (3.35,): d = smax(d, -snip(x, 0, 1.7), .15)
    def tint(x, y, z): k = step(.25, 1.9, y + .30 * wob(x, y, z, .8)); q = mix((.90, .66, .34), (.62, .33, .11), k); return lay(q, (.42, .19, .06), .55 * step(1.75, 2.6, y + .35 * wob(x + 4, y, z, .7)))
    out = [solid(f, d, 'crust', 1500, sym=False, longest=3.2, hard=60).tint(tint)]; T = lambda x, z: top(f, d, x, z)
    out += [ball((x, T(x, z) + .02, z), .36, 'raisin', 7, 5, (1.05, .72, .9)).moved() for x, z in ((5.75, .82), (5.75, -.82), (2.1, 0), (.6, .05), (-.9, -.05))] + [tube([(4.25 - .32 * cos(t * .95), T(4.25 - .32 * cos(t * .95), .95 * sin(t * .95)) + .0, .95 * sin(t * .95)) for t in np.linspace(-1, 1, 7)], .10, 'raisin', 5)]
    nib = []
    for k in range(46):
        a, q = k * 2.4, (k / 46) ** .5; x, z = -.1 + 3.3 * q * cos(a), 2.1 * q * sin(a)
        if k % 5 == 0: x, z = -4.6 + U(-1.6, 1.6), (1.7 if k % 2 else -1.7) + U(-.6, .6)
        s = U(.15, .27); nib.append(bx((x, T(x, z) + s * .35, z), (s * 1.3, s, s), 'nib', rot('y', U(0, 3)) @ rot('x', U(-.5, .5)), ('-y',)))
    return out + [join(nib)]


def boxegold():      # the golden one to collect: stands 6 high on y = 0, faces +Z, few triangles
    f = Field((-7.8, 7.9), (-.02, 3.0), (-5.6, 5.6), .12); A = np.abs(f.Z); B = type('B', (), {})(); B.X, B.Y, B.Z = f.X, f.Y / .62, A; c = lambda P, k=.7: chain(B, [(x, y / .62, z, r) for x, y, z, r in P], k) * .72
    d = smin(f.ball((.3, 1.25, 0), 2.75, (1.32, .62, 1)), f.ball((5.15, 1.25, 0), 2.45, (.98, .62, 1.02)), .35); d = smin(d, c([(2.0, 1.1, 2.2, 1.15), (.6, 1.1, 3.8, 1.1), (.0, 1.1, 4.45, 1.0)]), .45); d = smin(d, c([(-2.0, 1.1, 1.35, 1.45), (-4.6, 1.1, 1.75, 1.3), (-6.3, 1.1, 2.0, 1.2)]), .40)
    out = [lit(solid(f, d, 'gilt', 420, longest=None, hard=60).tint(lambda x, y, z: np.tile((.98, .68, .18), (len(x), 1))), .6)] + [ball((x, top(f, d, x, z) + .02, z), .42, 'raisin', 6, 4, (1.05, .72, .9)) for x, z in ((5.75, .85), (5.75, -.85), (2.0, 0), (.5, .1), (-1.0, 0))]
    M = np.array([[0, 0, 1.], [1, 0, 0], [0, 1, 0]]) * .4; return [p.moved(M, (0, 3.0, -.5)) for p in out]


def clementine():      # radius 2.8, stalk and one leaf
    r = 2.8; f = Field((-3, 3), (-.05, 5.3), (-3, 3), .13); a = np.arctan2(f.Z, f.X); q = np.hypot(f.X, f.Z); d = f.ball((0, 2.5, 0), 2.8, (1, .885, 1)) + .05 * np.cos(a * 10) * np.exp(-((q - .7) / .7) ** 2) * (f.Y > 3) + .32 * np.exp(-(q / .55) ** 2) + .03 * wob(f.X, f.Y, f.Z, .7)
    out = [solid(f, d, 'peel', 620, sym=False, longest=1.6).tint(lambda x, y, z: lay(mix((.93, .42, .05), (.98, .58, .12), step(-1, 1, wob(x, y, z, .6))), (.70, .62, .16), .55 * np.exp(-((x * x + z * z) / .9)) * (y > 3)))]
    out += [col(bx((0, 0, 0), (.46, .06, .22), 'leafx').moved(rot('y', k * 1.257) @ rot('z', .12), (.22 * cos(k * 1.257), 4.86, -.22 * sin(k * 1.257))), (.40, .46, .17)) for k in range(5)] + [tube([(0, 4.75, 0), (.05, 5.1, .02), (.18, 5.35, .05)], [.13, .11, .14], 'twig', 6)]
    P = []
    for t in np.linspace(0, 1, 8): w = .78 * sin(PI * t ** .85) ** .8 + .02; x = .15 + 2.7 * t; yy = 5.25 + .55 * sin(t * 2.6) - .5 * t * t; P.append([(x, yy + .16 * abs(j) * 1, w * j) for j in (-1, -.5, 0, .5, 1)])
    c = [[np.array((.15, .40, .15)) * (1.25 if abs(j) == 0 else 1 - .1 * abs(j)) for j in range(-2, 3)] for _ in range(8)]; s = sheet(P, 'leafx', c); b = sheet([[(x, y_ - .04, z) for x, y_, z in row] for row in P], 'leafx', c, up=(0, -1, 0)); return out + [p.moved(rot('y', .5)) for p in (s, b)]


def walnut():      # radius 1.6, seam upright, ridges from tip to tip
    p = ball((0, 0, 0), 1, 'nut', 26, 18); V = p.V; n = V / (np.linalg.norm(V, axis=1)[:, None] + 1e-9); x, y, z = n.T; t = np.arctan2(y, z); w = wob(x * 3, y * 3, z * 3, 1.); g = np.abs(np.sin(t * 4 + 1.6 * w + 1.5 * x)); seam = np.exp(-(z / .10) ** 2)
    k = 1 + .055 * (g - .5) * (1 - seam) * np.clip(1.5 - np.abs(x) * 1.2, 0, 1) + .03 * w + .085 * seam + .14 * np.exp(-((x - 1) ** 2 + y * y) / .03)
    q = smooth_part(n * k[:, None] * [1.72, 1.45, 1.45], p.F, 'nut', 60); c = mix((.47, .32, .18), (.77, .60, .38), step(.1, .9, g)) * (1 - .22 * seam)[:, None]; q.C = np.clip(c[p.F], 0, 1); return [q.moved(t=(0, 1.46, 0))]


def chocsanta():      # hollow chocolate Kleeschen in printed foil, 8 high, faces +X
    f = Field((-2.2, 2.3), (0, 8.4), (-2.2, 2.2), .07); y = f.Y; a = np.arctan2(f.Z, f.X); r = np.hypot(f.X, f.Z)
    d = (r - np.interp(y, [0, .35, 2.2, 4.0, 4.6], [1.72, 1.80, 1.62, 1.28, .9])) * .95; d = smax(d, np.maximum(-y + .02, y - 4.7), .5); B = type('B', (), {})(); B.X, B.Y, B.Z = f.X, f.Y, np.abs(f.Z)
    d = smin(d, chain(B, [(0, 3.7, 1.0, .52), (.75, 2.7, 1.45, .46), (1.45, 3.0, .75, .38)], .2), .25); d = smin(d, f.ball((0, 5.0, 0), 1.18, (1, 1.02, 1)), .3); d = smin(d, chain(f, [(.55, 4.65, 0, .72), (1.02, 3.55, 0, .42)], .2), .25); d = smin(d, f.ball((1.12, 5.12, 0), .24), .1)
    m = smax(f.front(mf([(0, 8.25, .25), (.75, 7.3, .3), (1.12, 6.35, .2), (1.10, 5.75, .1), (0, 5.75)])), np.abs(f.X) - np.interp(y, [5.7, 6.4, 8.3], [1.08, .92, .22]), .5); d = smin(d, m, .10); d = d + .018 * np.sin(9 * wob(f.X, f.Y, f.Z, 1.4)) + .012 * np.sin(14 * wob(f.X + 5, f.Y, f.Z, 1.2))
    p = solid(f, d, 'foil', 1900, sym=False, longest=2, hard=65).tint(lambda x, y, z: np.tile((.78, .07, .13), (len(x), 1))); rr = lambda x, z: np.hypot(x, z)
    p = area(p, [lambda x, y, z: 5.72 - y, lambda x, y, z: y - (4.55 - .25 * step(0, 1, x)), lambda x, y, z: x - .25], (.95, .76, .62)); p = area(p, [lambda x, y, z: x - .42 - .10 * np.abs(z), lambda x, y, z: .92 - (((y - 4.45) / 1.35) ** 2 + (z / .95) ** 2) ** .5, lambda x, y, z: 4.92 + .28 * np.abs(z) - y], (.97, .95, .92)); p = area(p, [lambda x, y, z: 5.72 - y, lambda x, y, z: y - 4.5, lambda x, y, z: .25 - x], (.97, .95, .92))
    p = area(p, [lambda x, y, z: 6.05 - y, lambda x, y, z: y - 5.70], GOLD); p = area(p, [lambda x, y, z: .13 - np.abs(z), lambda x, y, z: y - 6.0], GOLD); p = area(p, [lambda x, y, z: .42 - y], GOLD); p = area(p, [lambda x, y, z: .16 - np.abs(np.abs(z) - .55), lambda x, y, z: x - .9, lambda x, y, z: 2.5 - y, lambda x, y, z: y - .42], GOLD)
    return [p] + [ball((1.02, 5.36, s * .38), .11, 'inkeye', 7, 4) for s in (-1, 1)] + [tube([(1.60, .1, -1.35), (1.60, 6.3, -1.35)] + [(1.60, 6.3 + .45 * sin(PI - t), -.90 + .45 * cos(PI - t)) for t in np.linspace(.3, 4.2, 9)], .10, 'gilt', 6)]


def gold(): return [lathe([(0, 1.55), (.10, 1.70), (.34, 1.70), (.44, 1.55), (.40, 1.35)], 'gilt', 26, 'y', angle=30), lit(lathe([(.40, 1.35), (.44, .5), (.48, 0)], 'gilt', 20, 'y'), .8), lit(tube([(.62 * cos(t) * (1 if k % 2 else .45), .47, .62 * sin(t) * (1 if k % 2 else .45)) for k, t in enumerate(np.linspace(0, TAU, 11)[:-1])], .06, 'gilt', 4, True))]


# ------------------------------------------------------------------ presents: made 5 x 4 x 5, stretched in the game
def gift():
    out = [rbox((0, 2, 0), (5, 4, 5), .10, 'giftw', 1)]
    for s in (-1, 1): out += [sheet([[(-2.2 * k, .15 + .02, s * 2.53), (2.2 * k, .15 + .02, s * 2.53)], [(-.15, 2.05, s * 2.55), (.15, 2.05, s * 2.55)]], 'giftw', up=(0, 0, s)) for k in (1,)]
    return [col(p, (1, 1, 1)) if i == 0 else col(p, (.90, .90, .90)) for i, p in enumerate(out)]
def ribbon(): e = .05; return [lit(rbox((0, 2 + e / 2, 0), (5 + 2 * e, 4 + e, .62), .05, 'band'), .3), lit(rbox((0, 2 + e / 2, 0), (.62, 4 + e, 5 + 2 * e), .05, 'band'), .3)]
def bowm():
    out = []
    for p in bow(.72, .62, 1.55): k = np.ones(len(p.F) * 3) if p.C is None else p.C.reshape(-1, 3)[:, 0] / .80; q = p.moved(t=(0, .02, 0), mat='band'); q.C = np.repeat(np.clip(k, 0, 1)[:, None], 3, 1).reshape(-1, 3, 3); q.lit = .45; out.append(q)
    return out
def tag(): return [col(rbox((0, 0, 0), (1.5, .05, .9), .02, 'cloths'), (.96, .93, .86)), tube([(-.62, .03, 0), (-1.0, .3, .1), (-1.3, .2, 0)], .025, 'rope', 3)]


# ------------------------------------------------------------------ candle, flag, snow
def candle(): f = lambda a: 1.36 + .05 * sin(3 * a) ; return [lathe([(0, 1.4), (.3, 1.42), (8.3, 1.36), (8.85, 1.34), (9.0, 1.2), (8.82, .95), (8.55, .55), (8.50, 0)], 'waxi', 20, 'y', angle=50).tint(lambda x, y, z: grey(.86 + .14 * step(0, 6, y)) + .10 * step(7.6, 8.8, y)[:, None])] + [col(tube([(1.30 * cos(a), 8.92, 1.30 * sin(a)), (1.42 * cos(a), 8.7, 1.42 * sin(a)), (1.46 * cos(a), 8.7 - l * .6, 1.46 * sin(a)), (1.45 * cos(a), 8.7 - l, 1.45 * sin(a))], [.10, .15, .13, .20], 'waxi', 5), (1, 1, 1)) for a, l in ((.4, 3.2), (1.5, 1.6), (2.4, 4.4), (3.7, 2.2), (5.1, 3.6))] + [tube([(0, 8.4, 0), (.05, 9.1, 0), (.12, 9.35, 0)], .07, 'wick', 5)]
def flame(): return [lathe([(-.42, 0), (-.36, .20), (-.12, .36), (.20, .33), (.62, .16), (1.0, .04), (1.08, 0)], 'flame2', 10, 'y').tint(lambda x, y, z: mix((1, .34, .05), (1, .66, .20), step(-.4, .3, y)))]


def flag():      # Luxembourg flag on a stick, 7 high, cloth 2.8 x 1.8 towards +X
    out = [lathe([(0, .10), (6.98, .085)], 'stickx', 7, 'y'), ball((0, 7.05, 0), .15, 'gilt', 8, 6)]; w = lambda x: .13 * sin(x * 3.6) * (x / 2.8) + .02
    for k, c in enumerate((LUXR, LUXW, LUXB)):
        P = [[(.08 + 2.75 * i / 9, 6.95 - .6 * (k + j) - .03 * i / 9 * (k + j), w(2.8 * i / 9)) for j in (0, 1)] for i in range(10)]
        for s in (1, -1): p = sheet([[(x, y, z + s * .012) for x, y, z in r] for r in P], 'cloths', up=(0, 0, s)); out.append(col(p, c, lambda x, y, z, s=s: .92 + .16 * np.cos(x * 3.6) * s)); out[-1].lit = .5
    return out


def heap(i):      # snow heap of radius 1, 1 high before it is flattened
    p = ball((0, 0, 0), 1, 'snow', 16, 6, lo=0); V = p.V.copy(); a = np.arctan2(V[:, 2], V[:, 0]); k = 1 + .16 * np.sin(a * 2 + i * 2) + .10 * np.sin(a * 3 + i * 5) + .05 * np.sin(a * 5 + i); V[:, 0] *= k; V[:, 2] *= k; V[:, 1] *= 1 + .14 * np.sin(V[:, 0] * 3 + i * 2) + .10 * np.sin(V[:, 2] * 4 + i); q = smooth_part(V, p.F, 'snow', 80); q.lit = .75
    return [q.tint(lambda x, y, z: mix((.84, .90, .98), (.99, 1, 1), step(0, .5, y)))]


# ------------------------------------------------------------------ chalet of a Christmas market: 15 x 10 on the ground, walls 8 high, front +Z, sign and awning in the instance's colour
def chalet(kind):
    W, D, H = 15., 10., 8.; out = []; z1 = D / 2; board = lambda c, s, m='timber', k=1.: lit(col(rbox(c, s, .06, m), np.array(MAT[m][0]) * k), .55)
    for i in range(8): y = .5 + i * 1.0; k = .88 + .24 * ((i * 7) % 5) / 5; out += [board((0, y, -z1 + .2), (W, .97, .4), k=k)] + [board((s * (W / 2 - .2), y, 0), (.4, .97, D), k=k * .97) for s in (-1, 1)]
    for i in range(4): out.append(board((0, .5 + i, z1 - .2), (W - .7, .97, .4), k=.9 + .2 * ((i * 3) % 4) / 4))
    out += [board((s * (W / 2 - 1.0), 6.0, z1 - .2), (1.8, 4, .4), k=1.0) for s in (-1, 1)] + [board((0, 7.55, z1 - .2), (W - .6, .9, .42), 'timberd')] + [rbox((s * (W / 2 - .1), H / 2, z * (z1 - .1)), (.6, H, .6), .06, 'timberd') for s in (-1, 1) for z in (-1, 1)]
    out += [lit(col(bx((0, 6.0, -z1 + .55), (W - 1.2, 4.2, .1), 'lampl', skip=('-z',)), (1, .70, .36)), 1), rbox((0, 4.16, z1 + .55), (W - 1.4, .34, 2.4), .1, 'timberd'), lit(col(bx((0, 4.05, 1.0), (W - 1.6, .2, 7), 'timber'), (.62, .42, .25)), .5)] + [rbox((s * 5.2, 3.6, z1 + .7), (.3, .3, 1.9), .06, 'timberd', M=rot('x', -.7)) for s in (-1, 1)]
    out += [lit(col(bx((0, 5.0 + k * 1.15, -z1 + 1.3), (W - 2.4, .14, 1.2), 'timber'), (.55, .36, .20)), .6) for k in range(2)]
    # what it sells
    G = []; cols = [(.78, .08, .12), (.12, .46, .22), (.95, .72, .18), (.94, .92, .86), (.16, .36, .72), (.62, .32, .12)]
    if kind == 0:      # mulled wine: mugs, kettle
        for i in range(7): x = -5.4 + i * 1.5; G += [col(lathe([(4.33, .36), (4.4, .42), (5.15, .44), (5.15, .36), (4.7, .34), (4.7, 0)], 'porcx', 10, 'y', (x, 0, z1 + .9 + .3 * (i % 2))), cols[i % 2 * 5 if i % 3 else 0]), col(tube([(x + .40, 5.0, z1 + .9 + .3 * (i % 2)), (x + .72, 4.95, z1 + .9 + .3 * (i % 2)), (x + .66, 4.58, z1 + .9 + .3 * (i % 2)), (x + .38, 4.52, z1 + .9 + .3 * (i % 2))], .06, 'porcx', 4), cols[i % 2 * 5 if i % 3 else 0])]
        G += [lathe([(4.3, 1.2), (4.5, 1.32), (6.0, 1.32), (6.1, 1.42), (6.2, 1.36), (6.35, .5), (6.6, .22), (6.8, 0)], 'gilt', 18, 'y', (4.6, 0, z1 - 1.3)), lathe([(4.3, 1.0), (4.4, 1.1), (5.7, 1.1), (5.8, 1.2), (5.95, .4), (6.2, 0)], 'gilt', 16, 'y', (1.6, 0, z1 - 1.5))]
    if kind == 1:      # gingerbread hearts and sweets
        for i in range(6):
            x = -5.0 + i * 2.0; t = np.linspace(0, TAU, 19)[:-1]; P = [(.052 * 16 * sin(a) ** 3, .052 * (13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a))) for a in t]; from toybox import extr; h_ = extr(P[::-1], 0, .22, 'crust', (.50, .26, .10)); G += [h_.moved(t=(x, 6.35, z1 + .12))] + [tube([(a * .84 + x, b * .84 + 6.35, z1 + .36) for a, b in P], .05, 'nib', 4, True), tube([(x, 7.0, z1 + .22), (x, 7.5, z1 + .1)], .03, 'cope', 3)]
        for i in range(8): x = -6 + i * 1.7; G += [col(ball((x, 4.62 + .1 * (i % 2), z1 + .9), .46, 'porcx', 10, 7), cols[i % 6]), lathe([(4.33, .5), (4.45, .62), (4.5, .58)], 'stickx', 10, 'y', (x, 0, z1 + .9))]
    if kind == 2:      # baubles, stars, wooden toys
        for i in range(9): x = -5.6 + i * 1.4; G += [col(ball((x, 6.6 - .5 * (i % 2), z1 - .1), .45, 'foil', 10, 7), cols[i % 5]), tube([(x, 7.0 - .5 * (i % 2), z1 - .1), (x, 7.5, z1 - .1)], .025, 'gilt', 3)]
        for i in range(5): x = -5.2 + i * 2.6; G += present_((x, 4.33, z1 + .8), (1.3, .9 + .4 * (i % 2), 1.0), cols[(i * 2 + 1) % 6], cols[(i * 2 + 4) % 6])
    out += [lit(p, max(p.lit, .55)) for p in G]
    # shelf goods behind the counter
    for k in range(2):
        for i in range(9): x = -5.6 + i * 1.4; out.append(lit(col(lathe([(0, .38), (.7, .40), (.8, .2), (1.0 - .2 * (i % 2), 0)], 'porcx', 8, 'y', (x, 5.07 + k * 1.15, -z1 + 1.3)), cols[(i * 5 + k * 2 + kind) % 6]), .7))
    # roof: gable towards +X and -X, ridge along X
    rl, tilt = 6.7, .56; ridge = H + 3.45
    for s in (-1, 1):
        M = rot('x', s * tilt); at = lambda y, z: (0, ridge - sin(tilt) * z + cos(tilt) * y, s * (cos(tilt) * z + sin(tilt) * y)); out += [rbox(at(-.2, rl / 2), (W + 2, .4, rl), .06, 'timberd', M=M)]
        f = Field((-W / 2 - 1.3, W / 2 + 1.3), (-.2, 1.5), (-.4, rl + .6), .13); th = .62 + .22 * wob(f.X * .8, 0 * f.Y, f.Z, 1.) + .25 * np.exp(-((f.Z - rl) / .8) ** 2); d = smax(np.abs(f.Y - th / 2) - th / 2, np.maximum(np.abs(f.X) - W / 2 - 1.05 - .12 * np.sin(f.Z * 2.1), np.maximum(-.35 - f.Z, f.Z - rl - .25 - .18 * np.sin(f.X * 1.3) - .10 * np.sin(f.X * 2.9))), .45)
        p = lit(solid(f, d, 'snow', 520, sym=False, longest=2.6, hard=60).tint(lambda x, y, z: mix((.82, .89, .98), (.99, 1, 1), step(.1, .8, y))), .45); q = p.moved(np.diag([1, 1, s * 1.])); out.append(q.moved(M, (0, ridge, 0)))
        out += [lit(lathe([(0, .10), (-U(.6, 1.5), .012)][::-1], 'glassi', 5, 'y'), .8).moved(t=(x, at(0, rl + .1)[1] - .02, at(0, rl + .1)[2])) for x in np.linspace(-7, 7, 11) + RNG.uniform(-.4, .4, 11)]
    for s in (-1, 1):      # gables with boards
        out += [extr_([(s * 0 - 5.0 + 0, H - .05), (5.0, H - .05), (0, H + 3.15)], s * (W / 2 - .35), s)]
        out += [rbox((s * (W / 2 + .95), ridge - 1.75 - .1, q * 2.9), (.24, .7, 6.9), .06, 'timberd', M=rot('x', q * tilt)) for q in (-1, 1)]
    out.append(ball((0, 0, 0), 1, 'snow', 18, 6, (W / 2 + 1.15, .55, .95), 0).moved(t=(0, ridge + .22, 0)))
    # sign board and scalloped awning in the instance's colour
    out += [lit(col(rbox((0, 9.35, z1 + 1.45), (7.6, 1.5, .24), .08, 'anyx'), (1, 1, 1)), .5), lit(col(rbox((0, 9.35, z1 + 1.60), (6.4, .16, .05), .02, 'cloths'), (.97, .93, .84)), .6), lit(col(rbox((0, 9.68, z1 + 1.60), (4.2, .14, .05), .02, 'cloths'), (.97, .93, .84)), .6), lit(col(rbox((0, 9.05, z1 + 1.60), (5.0, .14, .05), .02, 'cloths'), (.97, .93, .84)), .6)]
    for i in range(14):
        x = -W / 2 + .85 + i * (W - 1.7) / 13; w = (W - 1.7) / 13; c = (1, 1, 1) if i % 2 else (.97, .96, .93); m = 'anyx' if i % 2 else 'cloths'; P = [[(x - w / 2 + w * j / 4, 7.75, z1 + .05) for j in range(5)], [(x - w / 2 + w * j / 4, 7.10, z1 + 1.75) for j in range(5)], [(x - w / 2 + w * j / 4, 6.72 - .26 * sin(PI * j / 4), z1 + 1.82) for j in range(5)]]; p = sheet(P, m, up=(0, 1, .4), angle=40); q = sheet([[(a, b - .03, c_ - .03) for a, b, c_ in r] for r in P], m, up=(0, -1, -.4), angle=40); out += [lit(col(p, c), .5), lit(col(q, tuple(np.array(c) * .8)), .5)]
    # bough garland with lights along the eaves
    P = np.array([(x, 7.95 - .30 * abs(sin(x * .62)), z1 + 1.95) for x in np.linspace(-W / 2 - .6, W / 2 + .6, 80)]); N = RNG.normal(size=(80, 3)); out.append(lit(needles(P, N, .55, gingerbread.FIR, 3, .16), .5)); out += [lit(col(ball((x, 7.80 - .30 * abs(sin(x * .62)), z1 + 2.2), .17, 'lampl', 6, 4), (1, .80, .46)), 1) for x in np.linspace(-W / 2 - .3, W / 2 + .3, 17)]
    # lantern over the counter, snow drift at the foot
    out += [lit(lathe([(6.55, .10), (6.6, .34), (7.05, .34), (7.2, .08)], 'lampl', 8, 'y', (s * 3.2, 0, z1 + .6)), 1) for s in (-1, 1)]
    out += [ball((x, 0, z), 1, 'snow', 10, 4, (a, .55, b), 0) for x, z, a, b in ((-7.6, 3, 1.4, 2.6), (7.7, -1, 1.2, 3.4), (-3, -5.3, 4.2, 1.1), (4.5, -5.2, 3.0, 1.0), (6.6, 5.2, 1.6, .9), (-6.9, 5.3, 1.3, .8))]
    return out
MAT['glassi'] = ((.86, .93, 1.0), .12, 0, 1, 0)
def extr_(P, x, s):      # triangle (z, y) closing the gable at x, seen from outside
    V = [(x, b, a) for a, b in P]; F = [[0, 1, 2]] if s < 0 else [[0, 2, 1]]; n = np.cross(np.array(V[F[0][1]]) - V[F[0][0]], np.array(V[F[0][2]]) - V[F[0][0]]); F = F if n[0] * s > 0 else [F[0][::-1]]; return lit(col(smooth_part(V, F, 'timber', 10), (.46, .29, .17)), .4)
def present_(c, size, a, b): w, h, d = size; return [col(rbox((c[0], c[1] + h / 2, c[2]), (w, h, d), .05, 'porcx'), a), col(rbox((c[0], c[1] + h / 2 + .02, c[2]), (w + .05, h + .04, .18), .02, 'porcx'), b), col(rbox((c[0], c[1] + h / 2 + .02, c[2]), (.18, h + .04, d + .05), .02, 'porcx'), b)]


# ------------------------------------------------------------------ fir, 18 high, without lights (they come from the game); snow: tips under snow
PROF = lambda y: np.interp(y, [2.4, 3.5, 17.0, 18.4], [6.6, 6.9, 1.35, .15])
def fir(snow, dens=1.):
    out = [lathe([(-.1, 1.25), (.6, 1.0), (3.6, .8)], 'bark', 9, 'y')]; tiers = 7
    for k in range(tiers):
        y0 = 2.3 + k * 2.1; h = 3.5; r0 = float(PROF(y0 + .7)) * 1.02; r1 = float(PROF(y0 + h)) * .5; n = 24; P, T = [], []
        for q, c in ((0, .30), (.5, .5), (1, .78)):
            row, tr = [], []
            for j in range(n + 1): a = j / n * TAU + k * .7; s = 1 + .13 * sin(a * 7 + k * 2); r = r1 + (r0 - r1) * q * (s if q else 1); row.append((r * cos(a), y0 + h * (1 - q) ** 1.15 - .45 * q * (s - 1) * 5, r * sin(a))); tr.append(np.array((.11, .33, .16)) * c)
            P.append(row); T.append(tr)
        s = sheet(P, 'firn', T); out.append(s); m = int((165 * (r0 / 7) ** .9 + 24) * dens); t = RNG.uniform(.12, 1, m) ** .6; a = np.arange(m) * 2.399963 + k; r = r1 + (r0 - r1) * t * (1 + .13 * np.sin(a * 7 + k * 2)); Q = np.stack([r * np.cos(a), y0 + h * (1 - t) ** 1.15, r * np.sin(a)], 1)
        out.append(needles(Q, np.stack([np.cos(a), -.10 + .45 * (1 - t), np.sin(a)], 1) + RNG.normal(size=(m, 3)) * .22, 1.30, [(.17, .44, .22), (.22, .52, .26), (.14, .38, .19)], 2, .20))
        if snow:
            sl = math.atan2(h * .9, r0 - r1)
            for j in range(7):      # snow lying on the boughs, following their slope
                a = (j + .5) * TAU / 7 + k * .7 + U(-.12, .12); q = U(.62, .80); s = 1 + .13 * sin(a * 7 + k * 2); r = r1 + (r0 - r1) * q * s; b = ball((0, 0, 0), 1, 'snow', 8, 3, (r0 * U(.17, .24), .30, r0 * U(.12, .19)), 0).moved(rot('y', -a) @ rot('z', -sl * .75), (r * cos(a), y0 + h * (1 - q) ** 1.15 + .18, r * sin(a))); b.lit = .55; out.append(b)
            m = int(50 * (r0 / 7) + 12); t = RNG.uniform(.3, 1, m) ** .6; a = np.arange(m) * 2.399963 + k + 1; r = r1 + (r0 - r1) * t * (1 + .13 * np.sin(a * 7 + k * 2)); Q = np.stack([r * np.cos(a), y0 + h * (1 - t) ** 1.15 + .05, r * np.sin(a)], 1); w = needles(Q, np.stack([np.cos(a), .25 + .45 * (1 - t), np.sin(a)], 1) + RNG.normal(size=(m, 3)) * .22, 1.15, [(.80, .86, .92)], 2, .24); w.C = np.clip(w.C * [1.1, 1.08, 1.05], 0, 1); out.append(w)
    if snow: out.append(ball((0, 16.9, 0), 1, 'snow', 8, 4, (.55, 1.0, .55), 0)); out.append(ball((0, 0, 0), 1, 'snow', 16, 4, (3.2, .5, 3.0), 0))
    return out
def firlow():      # for the distance and whole forests: 300 triangles
    out = [lathe([(-.1, 1.1), (3.2, .9)], 'bark', 6, 'y')]
    for k in range(5):
        y0 = 2.3 + k * 2.95; h = 4.4; r0 = float(PROF(y0 + .7)) * 1.05; n = 14; P, T = [], []
        for q, c, w in ((0, .5, 0), (.62, .72, .75), (1, .9, 0)):
            row, tr = [], []
            for j in range(n + 1): a = j / n * TAU + k; s = 1 - .20 * (j % 2); r = .25 + r0 * q * (s if q else 1); row.append((r * cos(a), y0 + h * (1 - q) ** 1.1 - .5 * q * (j % 2 == 0), r * sin(a))); g = np.array((.13, .36, .18)) * c; tr.append(g * (1 - w * (j % 2 == 0)) + np.array((.93, .96, 1)) * w * (j % 2 == 0) if q else (np.array((.93, .96, 1)) if k == 4 else g))
            P.append(row); T.append(tr)
        out.append(sheet(P, 'fir', T)); out[-1].lit = .4
    return out
def star():      # five points, radius 1.5, around the origin, glowing; faces +Z
    s = [((1.5 if k % 2 == 0 else .62) * sin(k * PI / 5), (1.5 if k % 2 == 0 else .62) * cos(k * PI / 5)) for k in range(10)]; V = [(0, 0, .42), (0, 0, -.42)] + [(a, b, 0) for a, b in s]; F = [[0, 2 + (k + 1) % 10, 2 + k] for k in range(10)] + [[1, 2 + k, 2 + (k + 1) % 10] for k in range(10)]; p = smooth_part(V, F, 'flame2', 10); return [facet(p, lambda x, y, z: np.array((1, .74, .30)) * (.8 + .35 * (sin(math.atan2(y, x) * 5) > 0)))]


def gellefra():      # the golden lady with her wreath, 30 high, obelisk on a stepped base 9 wide; faces +Z
    import oldtown; return [p.moved(np.diag([30 / 25.5] * 3)) for p in oldtown.gellefra()]


# ------------------------------------------------------------------ New Year: foil balloons, on two poles, 24 wide; faces +Z
def digits(text='2027'):
    out = []; Z = {'2': [(-1.55, 2.0), (-1.25, 3.0), (-.1, 3.45), (1.15, 3.0), (1.45, 1.9), (.9, .75), (-.4, -.75), (-1.5, -2.1), (-1.45, -3.0), (0, -3.1), (1.6, -3.1)], '0': [(1.55 * sin(t), 3.3 * cos(t)) for t in np.linspace(0, TAU, 19)], '7': [(-1.55, 3.2), (0, 3.25), (1.55, 3.2), (1.1, 1.8), (.35, 0), (-.25, -1.6), (-.55, -3.3)], '6': [(1.2, 3.2), (0, 2.4), (-1.1, .9), (-1.55, -.9), (-1.2, -2.6), (0, -3.3), (1.2, -2.7), (1.5, -1.5), (1.0, -.4), (0, 0), (-1.2, -.7)], '8': [(1.35 * sin(t * 1) * (1 if cos(t / 2 * 0 + t) else 1), 0) for t in (0,)]}
    for i, ch in enumerate(text):
        f = Field((-3.2, 3.2), (-4.9, 4.9), (-1.45, 1.45), .13); P = [(x, y, 0, .5) for x, y in Z[ch]]; line = chain(f, P, .5) + .5; r = 1.22; flat = np.abs(f.Z); d = np.sqrt(np.maximum(line ** 2 - f.Z ** 2, 0)); rad = 1 - np.clip(d / r, 0, 1) ** 2.6; body = flat - 1.18 * rad ** .55 + .0; pucker = .05 * np.sin(np.arctan2(f.Y - .3 * np.sign(f.Y), f.X) * 26) * np.clip((d - .6) / .6, 0, 1); q = smax(body * .62 + pucker, d - r, .12)
        p = solid(f, q, 'balloon', 1300, sym=False, longest=1.4, hard=60); out.append(p.moved(rot('y', (-.10, .06, -.05, .10)[i % 4]) @ rot('z', (.05, -.04, .03, -.05)[i % 4]), ((i - (len(text) - 1) / 2) * 6.0, 0, .3 * (i % 2)))); out[-1].lit = .45
    return out
def yearsign():
    out = [p.moved(rot('x', -.12), (0, 10.2, 0)) for p in digits()]
    for x in (-9, -3, 3, 9): out += [tube([(x, .6, .6), (x, 5.6, .55), (x, 6.6, .5)], .13, 'steel', 7)]
    return out + [rbox((0, .55, .5), (22.5, 1.1, 4.0), .35, 'glassd', 2), rbox((0, 1.14, .5), (21.6, .10, 3.2), .04, 'gilt')] + [col(tube([(x, 1.1, 1.6 + .4 * sin(x)), (x + .4, 2.0 + .4 * cos(x * 3), 2.4), (x + 1.1 * sin(x * 5), 1.25, 3.0), (x + 1.6 * sin(x * 5), .9, 3.4)], .07, 'cloths', 4), c) for x, c in zip(np.linspace(-9.5, 9.5, 9), [(.9, .15, .2), (.1, .6, .85), (.96, .75, .2)] * 3)]


PROPS = dict(kleeschen=kleeschen, housecker=housecker, boxemann=boxemann, boxegold=boxegold, clementine=clementine, walnut=walnut, chocsanta=chocsanta, coin=gold, gift=gift, ribbon=ribbon, bow=bowm, tag=tag, candle=candle, flame=flame, flag=flag, heap1=lambda: heap(0), heap2=lambda: heap(1), heap3=lambda: heap(2),
             chalet1=lambda: chalet(0), chalet2=lambda: chalet(1), chalet3=lambda: chalet(2), fir=lambda: fir(True), firgreen=lambda: fir(False), firlow=firlow, star=star, gellefra=gellefra, snowman=snowman, yearsign=yearsign)
