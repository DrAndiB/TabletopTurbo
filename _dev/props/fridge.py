"""Fridge Door: wedge magnet, pin magnets, felt pen, fruit magnets, letters, handles, badge, tomato timer, bottle opener, thermometer, souvenir, foam shapes. The door is the ground: y points out of it, -z is up on the door."""
from topsy import *
import breakfast


def wedge():      # 9 long (rises to 2.2 towards +x), 22 wide
    a = math.atan2(2.2, 9); out = [lit(col(extr([(-4.5, 0), (4.5, 0), (4.5, 2.05), (4.3, 2.16)], -11, 11, 'tg'), (.84, .12, .08)), .9)]; M = rot('z', a); L = 9.26; P = lambda x, z, l, w, ang, c: col(rbox((0, 0, 0), (l, .10, w), .04, 'tm', 1, rot('y', ang)), c).moved(M, (0, 0, 0)).moved(t=(-4.5 + x * cos(a), x * sin(a) + .03, z))
    for x in (2.0, 4.5, 7.0):
        for s in (-1, 1): out += [P(x, s * 1.9, .95, 5.0, -s * .62, WHITE), P(x, s * 7.0, .95, 2.9, -s * .62, WHITE)]
    for s in (-1, 1): out += [P(4.7, s * 10.5, 8.6, .7, 0, (.10, .10, .11))] + [turned([(0, .38), (.14, .36), (.20, .22), (.20, 0)], 'tk', STEEL, 10, c0=(-4.5 + x * cos(a), x * sin(a) + .02, s * 9.4)) for x in (1.6, 7.6)]
    return out


def pin():      # round magnet in the colour given in the game, radius 2
    return [lathe([(0, 1.95), (.22, 2.05), (.9, 1.98), (1.12, 1.72), (1.02, 1.45), (1.02, 1.2), (1.22, .95), (1.36, .5), (1.38, 0)], 'ig', 30, 'y', angle=40)]


def pen():      # felt pen with its tip at the origin, body towards -z, a ring for the string at z = -16
    blue = (.10, .34, .80); out = [turned([(-13.4, 0), (-13.4, 1.0), (-13.1, 1.24), (-9.0, 1.27), (-4.6, 1.27), (-4.4, 1.1), (-2.9, .92), (-2.7, .62)], 'tg', blue, 20, 'z', angle=30), turned([(-2.9, .60), (-1.2, .42), (-.9, .30), (.0, .16), (.05, 0)], 'tm', (.03, .05, .10), 12, 'z'), two_tone(lathe([(-12.0, 1.30), (-5.6, 1.30)], 'tp', 20, 'z'), lambda x, y, z: y - .15 + .25 * np.sin(z * 1.4), WHITE, (.98, .78, .10))]
    out += [turned([(-13.5, 0), (-13.5, 1.25), (-13.2, 1.38), (-12.4, 1.38), (-12.3, 1.28)], 'tg', (.05, .15, .40), 20, 'z', angle=30), flatword('GIGA MARKER', 1.05, .05, 'tm', (.05, .12, .32), 5.6).moved(rot('x', -PI / 2) @ rot('z', 0)).moved(rot('y', PI / 2), (.0, 1.26, -8.8)), rod([(.0 + .55 * cos(a), .0 + .55 * sin(a), -13.9) for a in np.arange(12) * TAU / 12], .14, 'tk', STEEL, 6, closed=True)]
    return out


def apple():      # flat glossy magnet: half an apple in relief
    f = Field((-3.9, 3.9), (-.15, 2.5), (-3.9, 3.9), .085); d = smin(f.ball((-1.15, 0, .1), 1, (2.45, 1.9, 3.3)), f.ball((1.15, 0, .1), 1, (2.45, 1.9, 3.3)), .5); d = smin(d, f.ball((0, 0, -.9), 1, (3.4, 2.0, 2.2)), .5); d = smax(d, -f.ball((0, 1.5, -3.6), 1, (1.0, 1.6, 1.3)), .5); d = smax(d, -f.Y, .1)
    out = [col(solid(f, d, 'tg', 1300, sym=False, longest=1.2), (.84, .09, .07)).tint(lambda x, y, z: mix((.86, .10, .07), (.92, .62, .16), .8 * step(-1.2, -3.0, z + .25 * np.abs(x))))]
    g = Field((-.3, 3.2), (.6, 2.2), (-5.2, -2.6), .06); lf = g.look(fillet([(.2, -3.0, .1), (1.2, -3.0, 1.2), (2.9, -4.4, .1), (1.5, -4.7, 1.4)]), g.X, g.Z); out.append(col(solid(g, smax(lf, np.abs(g.Y - 1.35 - .12 * np.abs((g.Z + 3.0) + .8 * (g.X - .2)) * .8) - .20, .15), 'tg', 260, sym=False, longest=.9), (.28, .58, .16)))
    return out + [rod([(0, .9, -2.6), (.05, 1.4, -3.6), (.25, 1.6, -4.4)], [.22, .20, .30], 'tp', (.32, .19, .08), 7)]


def orange():      # a slice of orange, radius 3.6
    out = [turned([(0, 3.45), (.25, 3.6), (1.25, 3.6), (1.5, 3.4), (1.5, 3.25)], 'tg', (.97, .48, .05), 40), turned([(1.42, 3.30), (1.48, 3.0), (1.48, 0)], 'tp', (.98, .93, .78), 40)]
    for k in range(9):
        a0 = k * TAU / 9 + .06; a1 = (k + 1) * TAU / 9 - .06; am = (a0 + a1) / 2; P = [(.42 * cos(am), .42 * sin(am), .1)] + [(2.92 * cos(a), 2.92 * sin(a), .25) for a in np.linspace(a0 + .02, a1 - .02, 4)]; q = fillet([(p[0], p[1], p[2] if i in (1, 4) else .08) for i, p in enumerate(P)], .1, 3); out.append(col(slab([(x, z) for x, z in q], 1.4, 1.78, 'tg', .16), (.99, .60, .10)).tint(lambda x, y, z: mix((1, .74, .22), (.98, .50, .05), step(.6, 2.6, np.hypot(x, z)))))
    return out


def banana(): return at(breakfast.banana(), 0, 0, -1.2, .0, .38)


def letter(ch, size=6.4, d=1.15):      # chunky plastic letter in the colour given in the game, bevelled, lying flat with its top towards -z
    font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lilita-one.ttf'), check_existing=True); cu = bpy.data.curves.new('t', 'FONT'); cu.body = ch; cu.font = font; cu.size = size; cu.align_x = 'CENTER'; cu.resolution_u = 3; b = .20; cu.extrude = d / 2 - b; cu.bevel_depth = b; cu.bevel_resolution = 1; cu.offset = -.10; ob = bpy.data.objects.new('t', cu); bpy.context.scene.collection.objects.link(ob)
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.calc_loop_triangles(); V = np.array([v.co[:] for v in me.vertices]); F = np.array([k.vertices[:] for k in me.loop_triangles]); bpy.data.objects.remove(ob); bpy.data.curves.remove(cu); bpy.data.meshes.remove(me)
    V, inv = np.unique(np.round(V, 4), axis=0, return_inverse=True); F = inv.reshape(-1)[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]; V[:, :2] -= (V[:, :2].min(0) + V[:, :2].max(0)) / 2; V[:, 2] += d / 2; F = F[~(V[F][:, :, 2].max(1) < 1e-3)]
    return [lying(smooth_part(V, F, 'ig', 50))]


def handle(L):      # chrome door handle along z, reaching up from the door, red inlay
    f = Field((-3.4, 3.4), (-.4, 10), (-L / 2 - 1, L / 2 + 1), .3); h = L / 2; d = chain(f, [(0, 0, -h + 2.4, 2.4), (0, 3.6, -h + 2.6, 1.9), (0, 6.2, -h + 6.5, 1.9), (0, 7.0, -h + 13, 2.3), (0, 7.0, h - 13, 2.3), (0, 6.2, h - 6.5, 1.9), (0, 3.6, h - 2.6, 1.9), (0, 0, h - 2.4, 2.4)], .8); d = smax(d, -f.Y - .1, .1); p = col(solid(f, d, 'tk', 1300, longest=6), (.93, .94, .96))
    return [p, col(rbox((0, 9.2, 0), (1.5, .5, L - 24), .24, 'tg', 2), (.80, .10, .08))] + [turned([(0, 3.4), (.35, 3.3), (.5, 2.8)], 'tk', (.80, .82, .85), 22, c0=(0, 0, s * (h - 2.4))) for s in (-1, 1)]


def badge():      # the maker's badge: chrome letters on a red plate, 34 x 8.6
    out = [col(rbox((0, .1, 0), (34, .8, 8.6), .38, 'tg', 2), (.80, .10, .08)), rod([(x, .5, z) for x, z in fillet(rrect(0, 0, 16.4, 3.8, .8), .1, 4)], .28, 'tk', STEEL, 6, closed=True)]
    return out + [lit(lying(flatword('POLAR KING', 5.6, .55, 'tg', WHITE, 27, .62)).moved(t=(0, .45, .2)), 1)]


def timer():      # kitchen timer as a tomato, radius 6, lying on its back
    f = Field((-6.8, 6.8), (-.1, 6.6), (-6.8, 6.8), .15); t = np.arctan2(f.Z, f.X); r = np.hypot(f.X, f.Z) / (1 + .045 * np.cos(5 * t) * np.clip((f.Y - 3.4) / 1.6, 0, 1)); d = f.look(fillet(mf([(0, 0), (4.6, 0, .6), (6.3, 2.6, 2.6), (5.0, 5.6, 2), (1.6, 5.9, 1.2), (0, 5.4)]), .4), r, f.Y); p = col(solid(f, d, 'tg', 1500, sym=False, longest=1.8), (.86, .13, .07))
    p = area(p, [lambda x, y, z: .10 - np.abs(y - 2.25)], (.97, .95, .9)); out = [p]
    for k in range(5): a = k * TAU / 5 + .3; out += [col(q.moved(rot('y', -a), (0, 5.85, 0)), (.24, .52, .16)) for q in two([[(.2, .25, -.45), (.2, .25, .45)], [(1.8, .36, -.75), (1.8, .36, .75)], [(3.6, .02, -.05), (3.6, .02, .05)]], 'tp', (1, 1, 1))]
    out += [rod([(0, 5.4, 0), (0, 6.9, 0), (.6, 7.9, .2)], [.5, .38, .5], 'tp', (.24, .46, .14), 8)]
    for k in range(24): a = k * TAU / 24; b = k % 2 == 0; r0 = 6.12; out.append(col(rbox((r0 * cos(a), 3.0, r0 * sin(a)), (.5, .8 if b else .45, .13), .03, 'tm', 1, rot('y', -a)), WHITE))
    return out + [col(rbox((0, 1.5, 6.2), (.9, 1.3, .5), .1, 'tm'), (.05, .05, .06))]


def opener():      # bottle opener with a wooden grip, 19 long along x
    P = fillet([(1.0, -1.1, .4), (4.6, -1.3, .8), (5.6, -2.5, 1.4), (9.4, -2.4, 1.8), (9.8, 0, 1.8), (9.4, 2.4, 1.8), (5.6, 2.5, 1.4), (4.6, 1.3, .8), (1.0, 1.1, .4)], .3, 5); f = Field((.8, 10.2), (.2, 1.3), (-2.8, 2.8), .07); d = smax(f.plan(P), np.abs(f.Y - .75) - .28, .12); hole = f.plan([(5.9, -1.2, .9), (8.6, -1.3, .9), (8.6, 1.3, .9), (5.9, 1.2, .9), (6.7, 0, .4)]); d = smax(d, -hole, .12)
    return [col(solid(f, d, 'tk', 900, longest=1.8), (.90, .91, .93)), turned([(-9.4, 0), (-9.35, .7), (-8.8, 1.15), (-6, 1.25), (-2, 1.0), (.4, .95), (1.2, 1.15), (1.5, .9), (1.5, 0)], 'tw', (.66, .36, .17), 18, 'x', (0, 1.05, 0)), turned([(1.3, 1.0), (1.4, 1.18), (2.0, 1.12), (2.1, .8)], 'tk', (.96, .76, .34), 18, 'x', (0, 1.0, 0)), col(ball((-8.3, 2.1, 0), .28, 'tk', 8, 5), (.96, .76, .34))]


def thermo():      # round thermometer, radius 5, needle in the green
    out = [turned([(0, 4.8), (.3, 5.0), (1.5, 5.0), (1.9, 4.6), (1.7, 4.35)], 'tk', STEEL, 40), turned([(1.45, 4.5), (1.5, 0)], 'tp', (.97, .97, .95), 40)]
    def arc(a0, a1, r0, r1, c, y=1.56): A = np.linspace(a0, a1, 14); return two([[(r * cos(a), y, r * sin(a)) for r in (r0, r1)] for a in A], 'tm', c, (0, .01, 0))[0]
    for a0, a1, c in ((2.4, 3.9, (.20, .48, .88)), (3.9, 5.1, (.22, .66, .28)), (5.1, 7.0, (.88, .16, .10))): out.append(arc(a0, a1, 3.0, 4.0, c)); q = out[-1]; n = np.cross(q.V[q.F[0, 1]] - q.V[q.F[0, 0]], q.V[q.F[0, 2]] - q.V[q.F[0, 0]])[1]; out[-1] = q if n > 0 else two([[(r * cos(a), 1.56, r * sin(a)) for r in (4.0, 3.0)] for a in np.linspace(a0, a1, 14)], 'tm', c, (0, .01, 0))[0]
    out += [col(rbox((4.25 * cos(a), 1.6, 4.25 * sin(a)), (.4, .08, .12), .03, 'tm', 1, rot('y', -a)), BLACK) for a in np.linspace(2.4, 7.0, 13)] + [col(rbox((1.3 * cos(4.5), 1.75, 1.3 * sin(4.5)), (3.8, .12, .32), .05, 'tg', 1, rot('y', -4.5)), (.85, .10, .06)), turned([(1.5, .5), (2.0, .45), (2.05, 0)], 'tk', STEEL, 14)]
    return out + [lying(flatword('°C', 1.7, .08, 'tm', BLACK)).moved(t=(0, 1.52, 2.4))]


def souvenir():      # holiday souvenir: the old town in relief, 15 x 11
    out = [col(rbox((0, .45, 0), (15, .9, 11), .35, 'tg', 2), (.95, .92, .84)), col(rbox((0, .92, -1.0), (13.8, .12, 7.6), .05, 'tp'), (.50, .76, .92)), col(rbox((0, .95, 2.0), (13.8, .16, 1.9), .06, 'tm'), (.30, .54, .22))]; st = (.86, .74, .52); ro = (.30, .33, .40)
    B = lambda x, z, w, h, d=.7: col(rbox((x, 1.0 + d / 2 - .1, z), (w, d, h), .10, 'tm'), st); out += [B(0, .6, 12.6, 1.3, .8)] + [B(x, 1.35 - h / 2, w, h, d) for x, w, h, d in ((-5.2, 1.7, 4.2, 1.1), (-2.4, 2.6, 3.0, .8), (.2, 1.4, 5.0, 1.2), (2.6, 2.4, 3.2, .8), (5.3, 1.8, 4.0, 1.1))]
    for x, w, h, d in ((-5.2, 2.1, 4.2, 1.1), (.2, 1.8, 5.0, 1.2), (5.3, 2.2, 4.0, 1.1)): z = 1.35 - h; out.append(col(slab([(x - w / 2, z + .1), (x + w / 2, z + .1), (x, z - 1.9)], 1.0, 1.0 + d, 'tp', .15), ro))
    out += [col(rbox((x, 1.75, .8), (.45, .1, .75), .04, 'tm'), (.25, .18, .12)) for x in (-4.0, -1.4, 1.5, 4.0)]
    return out + [lying(flatword('LUXEMBOURG', 2.1, .35, 'tg', (.80, .10, .08), 12.6)).moved(t=(0, .88, 4.1)), col(ball((5.6, .95, -3.8), .8, 'tg', 12, 6, (1, .4, 1)), (.99, .82, .22))]


def foam(kind):      # soft rubber shape with a face, about 7 across, in the colour given in the game
    P = {'star': [(q * cos(a), q * sin(a), .7 if k % 2 == 0 else .5) for k in range(10) for q, a in [((3.9, 2.05)[k % 2], k * PI / 5 - PI / 2)]], 'heart': [(0, 3.4, .5), (-3.4, -.2, 1.8), (-2.6, -3.1, 1.6), (0, -1.5, .2), (2.6, -3.1, 1.6), (3.4, -.2, 1.8)], 'cloud': None}[kind]
    if P is None: f = Field((-4.4, 4.4), (-.05, 1.3), (-3.0, 3.0), .1); d = None; q = [(-2.4, .6, 1.6), (-.7, -.9, 1.9), (1.5, -.5, 1.7), (2.8, .8, 1.35), (0, 1.0, 1.5)]; r = np.minimum.reduce([f.cyl_y(x, z, a) for x, z, a in q]); p = solid(f, smax(smax(r, f.Z - 2.1, .3), np.abs(f.Y - .6) - .6, .25), 'im', 700, sym=False, longest=1.4)
    else: p = slab(fillet(P, .5, 5), 0, 1.2, 'im', .22)
    return [p] + [col(ball((s * .95, 1.2, -.35), .30, 'tg', 10, 5, (1, .5, 1.25)), BLACK) for s in (-1, 1)] + [rod([(1.0 * cos(a), 1.22, .15 + .8 * sin(a)) for a in np.linspace(.4, PI - .4, 7)], .11, 'tg', BLACK, 5), ] + [col(ball((s * 1.75, 1.18, .45), .38, 'tm', 8, 4, (1, .25, .7)), (.96, .50, .52)) for s in (-1, 1)]


PROPS = dict(wedge=wedge, pin=pin, pen=pen, apple=apple, banana=banana, orange=orange, handle1=lambda: handle(46), handle2=lambda: handle(62), badge=badge, timer=timer, opener=opener, thermo=thermo, souvenir=souvenir, star=lambda: foam('star'), heart=lambda: foam('heart'), cloud=lambda: foam('cloud'), ladybird=ladybird,
             **{f'l_{c}': (lambda c=c: letter(c)) for c in 'TURBOMILKAC'})
