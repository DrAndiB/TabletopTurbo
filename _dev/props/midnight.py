"""Stroke of Midnight: table bomb, tipped bottle of crémant, hands of the clock, sparklers, marzipan pig with a clover, horseshoe, gold lettering, paper streamers, confetti, corks. In table units (about 1 cm)."""
from xmas import *
import xmas, gingerbread, moselle
from toybox import extr
RG = np.random.default_rng(2359); R = RG.uniform
# 1 instance colour, 20 glowing (roughness: strength / 4)
MAT.update(lidb=((.09, .16, .50), .30, .1, .8, 0), redfoil=((.74, .05, .10), .26, .45, .9, 0), goldf=((.95, .72, .27), .24, 1, .4, 0), goldm=((.90, .66, .24), .42, 1, .1, 0), goldl=((.97, .74, .24), .36, .45, .5, 0), paperw=((.96, .93, .85), .72, 0, .05, 0), navy=((.07, .09, .26), .34, 0, .6, 0), blackm=((.05, .05, .06), .5, 0, .2, 0), cordx=((.30, .26, .22), .85, 0, 0, 0),
           bglass=((.055, .16, .085), .07, 0, 1, 0), bhole=((.02, .04, .03), .5, 0, .2, 0), lum=((.97, .92, .74), .34, 0, .6, 0), redl=((.80, .05, .08), .22, 0, 1, 0), redglow=((1, .10, .08), .30, 0, 0, 20), spark=((1, .84, .46), .95, 0, 0, 20), sparkw=((1, .97, .84), 1., 0, 0, 20),
           marz=((.96, .66, .70), .58, 0, .22, 0), marzd=((.90, .48, .56), .55, 0, .22, 0), eyek=((.04, .03, .03), .16, 0, 1, 0), clov=((.12, .46, .16), .42, 0, .4, 0), ironx=((.62, .65, .70), .32, .95, .2, 0), irond=((.20, .21, .24), .6, .7, 0, 0), satin=((.80, .05, .12), .34, 0, .5, 0),
           strm=((1, 1, 1), .62, 0, .08, 1), conf=((1, 1, 1), .34, .25, .5, 1), pewter=((.66, .68, .72), .30, .9, .3, 0), greyx=((.36, .35, .35), .95, 0, 0, 0), ashx=((.13, .12, .12), .95, 0, 0, 0))


def letters(t, size, mat, depth=.3, bev=.10, width=None, spacing=1.):      # solid letters in the display font: in the XY plane, front at +Z, back at 0, centred
    font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lilita-one.ttf'), check_existing=True); cu = bpy.data.curves.new('t', 'FONT'); cu.body = t; cu.font = font; cu.size = size; cu.align_x = 'CENTER'; cu.space_character = spacing; cu.resolution_u = 2; cu.extrude = depth / 2; cu.bevel_depth = bev; cu.bevel_resolution = 0
    ob = bpy.data.objects.new('t', cu); bpy.context.scene.collection.objects.link(ob); me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.calc_loop_triangles(); V = np.array([v.co[:] for v in me.vertices]); F = np.array([k.vertices[:] for k in me.loop_triangles]); bpy.data.objects.remove(ob); bpy.data.curves.remove(cu); bpy.data.meshes.remove(me)
    V[:, :2] -= (V[:, :2].min(0) + V[:, :2].max(0)) / 2; w = np.ptp(V[:, 0]); V[:, 0] *= min(1, width / w) if width else 1; V[:, 2] -= V[:, 2].min(); V = np.round(V, 4); u, inv = np.unique(V, axis=0, return_inverse=True); F = inv.reshape(-1)[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]
    keep = ~(u[F][:, :, 2].max(1) < 1e-3); p = smooth_part(u, F[keep], mat, 32); p.lit = .7; return p      # (without the back, which nobody sees)


def wrap(p, r):      # a flat part facing +Z laid round an upright cylinder of radius r
    a = p.V[:, 0] / r; q = r + p.V[:, 2]; V = np.stack([q * np.sin(a), p.V[:, 1], q * np.cos(a)], 1); f = p.F.reshape(-1); n = p.N.reshape(-1, 3); b = a[f]; N = np.stack([n[:, 2] * np.sin(b) + n[:, 0] * np.cos(b), n[:, 1], n[:, 2] * np.cos(b) - n[:, 0] * np.sin(b)], 1); p.V, p.N = V, N.reshape(p.N.shape); return p


def star5(r, k=.45, z0=0., z1=.12, mat='goldf', dome=.0, a0=PI / 2):      # five-pointed star in the XY plane, faceted like foil
    P = [((r if i % 2 == 0 else r * k) * cos(a0 + i * PI / 5), (r if i % 2 == 0 else r * k) * sin(a0 + i * PI / 5)) for i in range(10)]; V = [(x, y, z0) for x, y in P] + [(0, 0, z1 + dome)]; F = [(i, (i + 1) % 10, 10) for i in range(10)]; return lit(smooth_part(V, F, mat, 8), .6)


# ------------------------------------------------------------------ the table bomb: a paper drum full of confetti, 9 high, radius 4.6
def frill(y, r0, r1, dy, n=44, mat='goldf'):      # crimped paper collar
    A = np.linspace(0, TAU, 2 * n + 1); f = lambda r, k, yy: [((r + (.10 if i % 2 else -.10) * k) * cos(a), yy + (.05 if i % 2 else -.05) * k, (r + (.10 if i % 2 else -.10) * k) * sin(a)) for i, a in enumerate(A)]; P = [f(r0, .3, y), f((r0 + r1) / 2, .8, y + dy * .6), f(r1, 1.4, y + dy)]; a = sheet(P, mat, angle=20); b = sheet([[(x * .995, y_ - .02, z * .995) for x, y_, z in q] for q in P], mat, up=(0, -1, 0), angle=20); return [lit(a, .6), lit(b, .3)]


def bomb():
    red, gold_, cream = np.array((.76, .05, .10)), np.array((.95, .72, .27)), np.array((.96, .92, .80))
    out = [lathe([(.05, 0), (.05, 4.30), (.35, 4.45), (1.3, 4.45)], 'redfoil', 40, 'y'), lathe([(1.3, 4.47), (1.5, 4.50), (1.7, 4.47)], 'goldf', 40, 'y'), lathe([(1.7, 4.45), (6.9, 4.45)], 'redfoil', 40, 'y'), lathe([(6.9, 4.47), (7.1, 4.50), (7.3, 4.47)], 'goldf', 40, 'y'), lathe([(7.3, 4.45), (8.35, 4.45), (8.55, 4.35)], 'redfoil', 40, 'y')]
    out += [lathe([(8.5, 4.52), (8.95, 4.52), (9.10, 4.38), (9.16, 4.0), (9.28, 2.6), (9.40, 1.0), (9.44, 0)], 'lidb', 40, 'y')]
    out += frill(8.5, 4.48, 5.15, .42) + frill(.55, 4.44, 5.0, -.42)
    band = lathe([(2.35, 4.47), (2.4, 4.52), (6.2, 4.52), (6.25, 4.47)], 'paperw', 48, 'y'); out.append(lit(band, .5))
    for q in (0, PI): out.append(wrap(letters('PROSIT!', 3.3, 'redl', .10, .03, 7.9), 4.52).moved(rot('y', q), (0, 4.28, 0)))
    for q in (PI / 2, -PI / 2): out.append(star5(1.75, .45, 0, .26).moved(rot('y', q), (4.50 * sin(q), 4.28, 4.50 * cos(q))))
    for i in range(24):      # little stars along the two red bands
        a = (i + .5) / 24 * TAU; y = 7.82 if i % 2 else .98; out.append(star5(.30 if i % 2 else .27, .45, 0, .08).moved(rot('y', a), (4.46 * sin(a), y, 4.46 * cos(a))))
    up = rot('x', -PI / 2)      # a gold sunburst and a star on the lid
    for i in range(24):
        a = i / 24 * TAU; r1 = 3.85 if i % 2 == 0 else 3.2; w = .13 if i % 2 == 0 else .09; h = lambda r: np.interp(r, [0, 1.0, 2.6, 4.0], [9.44, 9.40, 9.28, 9.16]) + .03
        V = [(1.75 * cos(a), h(1.75), 1.75 * sin(a)), (r1 * .82 * cos(a - w / 2.2), h(r1 * .82), r1 * .82 * sin(a - w / 2.2)), (r1 * cos(a), h(r1), r1 * sin(a)), (r1 * .82 * cos(a + w / 2.2), h(r1 * .82), r1 * .82 * sin(a + w / 2.2)), (r1 * .8 * cos(a), h(r1 * .8) + .06, r1 * .8 * sin(a))]; out.append(lit(smooth_part(V, [(1, 0, 4), (2, 1, 4), (3, 2, 4), (0, 3, 4)], 'goldf', 8), .7))
    out.append(star5(1.6, .48, 0, .22).moved(up, (0, 9.46, 0)))
    out += [lathe([(9.4, .42), (9.75, .40), (9.85, .28), (9.85, 0)], 'goldm', 14, 'y')]
    P = [(.0, 9.7, 0), (-.06, 10.5, .05), (-.22, 11.3, .04), (-.40, 11.9, -.02), (-.5, 12.35, 0)]; F_ = tube(P, .15, 'cordx', 7); out.append(lit(F_.tint(lambda x, y, z: mix((.72, .64, .50), (.10, .09, .09), step(11.5, 12.2, y)) * (.82 + .30 * (np.sin(y * 16 + 2 * np.arctan2(z, x + .15)) > 0))[:, None]), .5))
    return out


# ------------------------------------------------------------------ crémant: the bottle lies along X, neck towards -X, axis 4.2 high
def bottle():
    B = [(7.0, 0), (6.6, 1.0), (6.5, 1.8), (7.0, 2.9), (7.45, 3.45), (7.5, 3.75), (7.35, 4.08), (6.9, 4.2), (-6.4, 4.2), (-8.2, 4.05), (-10.0, 3.55), (-11.6, 2.72), (-12.9, 1.95), (-14.0, 1.50), (-15.4, 1.36), (-16.9, 1.33)]; a = lathe(B[::-1], 'bglass', 44, 'x', angle=60).tint(lambda x, y, z: mix((.045, .13, .07), (.10, .27, .12), step(-6, -13, x) * .8 + .2 * step(.2, 1, y / 4.2)))
    out = [a, lathe([(-18.2, .95), (-18.3, 1.15), (-18.25, 1.42), (-17.95, 1.56), (-17.35, 1.56), (-17.1, 1.40), (-16.8, 1.36)], 'bglass', 26, 'x'), lathe([(-15.6, 0), (-15.6, .95), (-18.2, .95)], 'bhole', 18, 'x')]
    # crinkled gold foil round the neck, torn open at the top
    n = 52; A = np.linspace(0, TAU, n + 1); X = np.array([-16.75, -16.0, -14.8, -13.7, -12.7, -11.6, -10.75]); rr = np.interp(X, [-16.9, -15.4, -14.0, -12.9, -11.6, -10.0], [1.33, 1.36, 1.50, 1.95, 2.72, 3.55]) + .09; J = RG.normal(size=(len(X), n)) * .035; J = np.c_[J, J[:, :1]]; E0 = .22 * np.sin(A * 7) + .16 * np.sin(A * 12 + 1); E1 = .10 * np.where(np.arange(n + 1) % 2, 1, -1)
    P = [[(x + (E0[i] if k == 0 else E1[i] if k == len(X) - 1 else 0), (rr[k] + J[k, i] + (.05 if k == 0 else 0)) * cos(q), (rr[k] + J[k, i]) * sin(q)) for i, q in enumerate(A)] for k, x in enumerate(X)]; foil = grid_part(P, 'goldf', 24); fn = np.cross(foil.V[foil.F[:, 1]] - foil.V[foil.F[:, 0]], foil.V[foil.F[:, 2]] - foil.V[foil.F[:, 0]]); c = foil.V[foil.F].mean(1); c[:, 0] = 0
    if (fn * c).sum() < 0: foil = grid_part(P, 'goldf', 24, True)
    out.append(foil); out.append(lathe([(-11.05, 2.98), (-10.98, 3.08), (-10.75, 3.20), (-10.66, 3.18)], 'redl', 36, 'x'))
    # label: upright bottle coordinates first (Y along the bottle, front +Z), then laid down with its front turned up towards the camera
    L = []; r = 4.23; lab = lambda y0, y1, w, k, mat: wrap(sheet([[(x, y, k) for x in np.linspace(-w / 2, w / 2, 25)] for y in np.linspace(y0, y1, 3)], mat, up=(0, 0, 1)), r)
    L += [lab(1.6, 9.6, 12.4, 0., 'goldm'), lab(1.8, 9.4, 12.0, .012, 'paperw'), lab(2.05, 2.2, 11.4, .02, 'goldm'), lab(9.0, 9.15, 11.4, .02, 'goldm'), lab(4.0, 5.3, 11.4, .02, 'navy')]
    put = lambda t, s, y, w, m, k=.03: wrap(text(t, s, m, None, w, k), r).moved(np.eye(3), (0, y, 0)); L += [put('CRÉMANT', 2.7, 7.35, 9.2, 'navy'), put('DE LUXEMBOURG', 1.25, 4.65, 9.6, 'goldm', .04), put('BRUT', 1.35, 3.0, 4.2, 'redl')]
    lay_ = rot('z', PI / 2) @ rot('y', .95)      # Y (towards the neck) to -X, front turned up and a little towards the camera
    return [p.moved(np.eye(3), (0, 4.2, 0)) for p in out] + [lit(p.moved(lay_, (7.0, 4.2, 0)), .5) for p in L]


def flat(p, h=0.): return p.moved(rot('x', -PI / 2), (0, h, 0))      # XY plane with its front +Z laid on the table, text to be read from +Z


# ------------------------------------------------------------------ the clock's hands, along +X from the middle of the dial
def handshape(P, h0, h1, mat, bev=.12):      # outline (x, half width) of a flat hand with a ridge along the middle
    V, F = [], []; n = len(P)
    for x, w in P: V += [(x, h0, w), (x, h0 + (h1 - h0) * .55, w), (x, h1, 0), (x, h0 + (h1 - h0) * .55, -w), (x, h0, -w)]
    for i in range(n - 1): a, b = 5 * i, 5 * (i + 1); F += [q for k in range(4) for q in ((a + k, b + k, b + k + 1), (a + k, b + k + 1, a + k + 1))]
    p = smooth_part(V, F, mat, 14); c = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]])
    if c[:, 1].sum() < 0: p = smooth_part(V, [f[::-1] for f in F], mat, 14)
    return lit(p, .7)


def clockhand(L, w, h):      # gold with a luminous inlay
    a, b = -.1 * L, .9 * L; g = [(a, .02), (a + .02 * L, w * .34), (0, w * .30), (.10 * L, w * .30), (.42 * L, w * .56), (b - .10 * L, w * .34), (b, .02)]; k = [(.14 * L, .02), (.17 * L, w * .16), (.42 * L, w * .36), (b - .13 * L, w * .20), (b - .05 * L, .02)]
    def fine(P):      # rounded off, the points at both ends stay
        x0, v0 = np.array(P).T; x = np.unique(np.r_[np.linspace(x0[0], x0[-1], 34), x0[1], x0[-2]]); v = np.interp(x, x0, v0)
        for _ in range(3): v[2:-2] = (v[1:-3] + 2 * v[2:-2] + v[3:-1]) / 4
        return [(a_, max(.02, b_)) for a_, b_ in zip(x, v)]
    return [handshape(fine(g), h, h + .24, 'goldl'), handshape(fine(k), h + .12, h + .29, 'lum')]
def hourhand(): return clockhand(26, 3.6, .02)
def minhand(): return clockhand(44, 2.7, .28) + [lathe([(.0, 2.0), (.40, 2.0), (.52, 1.85), (.55, 0)], 'goldm', 28, 'y')]

def hands(): return [p.moved(rot('y', PI / 2 + .04)) for p in hourhand()] + [p.moved(rot('y', PI / 2 + TAU / 60)) for p in minhand()]      # a minute to twelve; twelve is towards -Z


def sechand():      # red lacquer with a glowing line, ring as a counterweight at -10, gold boss; from -10 to 57
    out = [handshape([(-8.2, .62), (-3, .80), (3, .86), (30, .78), (52, .62), (55.6, .44), (57, .03)], -.25, .36, 'redl'), lit(bx((29.5, .335, 0), (47, .16, .34), 'redglow'), 1)]
    out.append(lathe([(-.28, 2.28), (.12, 2.30), (.36, 1.95), (.36, 1.55), (.12, 1.30), (-.28, 1.35)], 'redl', 30, 'y', (-10, 0, 0)))
    out += [lathe([(-.6, 3.0), (.50, 3.0), (.74, 2.82), (.80, 2.5), (.80, 1.9), (.98, 1.75), (1.12, 1.35), (1.16, 0)], 'goldf', 36, 'y'), rbox((0, 1.17, 0), (2.0, .06, .26), .02, 'irond', M=rot('y', .5))]
    return out


# ------------------------------------------------------------------ sparklers
def sparkler():      # in a pewter foot; the wire leans towards -X and ends at (-1.7, 18.6)
    q = lambda y: (-(y - 2) * 1.7 / 16.6, y, 0); out = [lathe([(0, 3.0), (.25, 3.05), (.55, 2.95), (.80, 2.2), (1.2, 1.35), (1.65, 1.05), (1.80, 1.15), (2.05, 1.10), (2.15, .85), (2.15, 0)], 'pewter', 30, 'y'), lathe([(.28, 3.06), (.36, 3.09), (.44, 3.03)], 'goldf', 30, 'y')]
    out += [tube([q(1.9), q(9.5)], .10, 'irond', 6)]; C = tube([q(y) for y in np.linspace(9.2, 18.3, 15)], [.12] + [.31 * (1 + .10 * R(-1, 1)) for _ in range(12)] + [.24, .10], 'greyx', 8)
    out.append(lit(C.tint(lambda x, y, z: lay(np.tile((.42, .41, .42), (len(x), 1)) * (.86 + .22 * wob(x * 6, y * 6, z * 6, 1.6))[:, None], (1., .55, .20), step(17.2, 18.2, y))), .5)); return out


def sparkstar():      # the burning tip: rays with little stars at their ends, radius about 3
    out = [ball((0, 0, 0), .55, 'sparkw', 8, 6)]; n = 34; S, W = [], []
    for i in range(n):
        z = 1 - 2 * (i + .5) / n; a = i * 2.399963; d = np.array([sqrt_(1 - z * z) * cos(a), z, sqrt_(1 - z * z) * sin(a)]); L = R(1.5, 3.1); e = np.cross(d, (0, 1, .3)); e /= np.linalg.norm(e); f = np.cross(d, e); w = .065; b = d * .35
        V = np.array([b + e * w, b - e * w * .5 + f * w * .87, b - e * w * .5 - f * w * .87, d * L]); S.append(smooth_part(V, [(0, 1, 3), (1, 2, 3), (2, 0, 3)], 'spark', 10))
        if i % 2 == 0:
            c = d * (L + .1); u = R(.14, .24); T_ = []
            for g, h in ((e, f), (f, d), (d, e)): T_ += [[c + g * u, c + h * u * .22, c - g * u, c - h * u * .22]]
            for t in T_: S.append(smooth_part(np.array(t), [(0, 1, 2), (0, 2, 3), (2, 1, 0), (3, 2, 0)], 'spark', 5))
    return out + [lit(join(S), 1)]
def sqrt_(v): return math.sqrt(max(0, v))


# ------------------------------------------------------------------ luck: marzipan pig, horseshoe
def pig():      # sitting on its trotters, about 14 long and 9 high, faces +X with a four-leaf clover in its mouth
    f = Field((-7.2, 9.8), (-.3, 10.6), (-5.0, 5.0), .17); body = f.ball((-.6, 4.5, 0), 1, (5.5, 4.1, 4.2)); head = f.ball((5.2, 5.9, 0), 1, (3.15, 2.95, 3.0)); d = smin(body, head, 1.3); d = smin(d, cap(f, (6.4, 5.35, 0), (8.0, 5.2, 0), 1.55, 1.35), .8); d = smax(d, f.X - 8.75, .2)
    for x, z in ((-3.4, 2.1), (2.6, 2.2)): d = smin(d, np.minimum(cap(f, (x, 2.6, z), (x + .15, .7, z), 1.30, 1.05), cap(f, (x, 2.6, -z), (x + .15, .7, -z), 1.30, 1.05)), .7)
    d = smin(d, np.minimum(f.ball((5.9, 4.6, 1.75), 1, (1.3, 1.1, 1.0)), f.ball((5.9, 4.6, -1.75), 1, (1.3, 1.1, 1.0))), .9)      # cheeks
    d = smax(d, -f.Y, .25)
    d = smax(d, -(np.sqrt((f.X - 7.75) ** 2 * 1.4 + (f.Y - 4.05) ** 2 * 7 + (np.maximum(np.abs(f.Z) - 1.2, 0)) ** 2) - .42), .22)      # mouth
    def tc(x, y, z):
        c = mix((.95, .60, .65), (.99, .74, .76), .5 + .45 * wob(x * .5, y * .5, z * .5, 1.) + .25 * step(3, 8, y)); c = lay(c, (.92, .42, .50), .75 * np.exp(-(((x - 6.1) / 1.0) ** 2 + ((y - 4.9) / .85) ** 2 + ((np.abs(z) - 2.55) / .8) ** 2))); c = lay(c, (.88, .44, .52), .6 * step(1.1, .5, y)); return lay(c, (.80, .34, .42), .6 * step(.6, .1, np.abs(np.sqrt((x - 7.75) ** 2 * 1.4 + (y - 4.05) ** 2 * 7) - .2)) * step(1.9, 1.3, np.abs(z)))
    out = [solid(f, d, 'marz', 4200, longest=2.2, hard=70).tint(tc)]
    out.append(lathe([(-.45, 1.30), (-.05, 1.52), (.20, 1.46), (.32, 1.20), (.30, 0)], 'marzd', 28, 'x', (8.62, 5.2, 0)))
    for s in (-1, 1):
        out += [ball((8.92, 5.28, s * .52), 1, 'eyek', 10, 6, (.08, .42, .26))]
        out += [ball((7.18, 7.12, s * 1.46), 1, 'eyek', 16, 10, (.46, .60, .46)), ball((7.52, 7.42, s * 1.58), .17, 'paperw', 8, 6), tube([(6.72, 8.44, s * .72), (6.62, 8.40, s * 1.10), (6.42, 8.20, s * 1.52), (6.22, 7.92, s * 1.90)], .10, 'marzd', 6)]
        # ear: a pointed leaf, folded over forwards
        T, K = np.linspace(0, 1, 13), np.linspace(-1, 1, 11); w = lambda t: 1.7 * (1 - t ** 2.2) ** .8 * (.82 + .5 * t * (1 - t)) + .02; mid = lambda t: np.array([.1 + .3 * t + 1.35 * t * t, 2.7 * t - .8 * t ** 3, 0]); G = np.array([[mid(t) + np.array([-.42 * k * k * (1 - .5 * t), 0, k * w(t)]) for k in K] for t in T])
        nrm = np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1)); nrm /= np.linalg.norm(nrm, axis=2)[..., None]; edge = np.array([[.27 * max(0, 1 - abs(k) ** 4) ** .5 * (1 - t ** 6) ** .5 for k in K] for t in T])[..., None]; put_ = lambda p_: p_.moved(rot('y', -s * .50) @ rot('x', s * .55), (4.5, 8.0, s * 1.75))
        for sg in (1, -1):
            pin = [[np.array((.97, .68, .72)) * (1 - k_) + np.array((.86, .40, .50)) * k_ for k in K for k_ in [float(np.clip(1.5 - 2.1 * abs(k), 0, 1) * np.clip(4 * t, 0, 1) * np.clip(5 - 5.5 * t, 0, 1))]] for t in T]; H = G + sg * nrm * edge; a_ = grid_part(H, 'marz', 70, False); fn = np.cross(a_.V[a_.F[:, 1]] - a_.V[a_.F[:, 0]], a_.V[a_.F[:, 2]] - a_.V[a_.F[:, 0]]).sum(0); want = sg * nrm.reshape(-1, 3).sum(0); a_ = a_ if fn @ want > 0 else grid_part(H, 'marz', 70, True); front = want[0] > 0
            a_.C = np.array([c_ for r_ in pin for c_ in r_])[a_.F] if front else np.tile((.97, .68, .72), (len(a_.F), 3, 1)); out.append(lit(put_(a_), .6))
    t = np.linspace(0, 1, 26); out.append(tube([(-5.7 - 2.1 * u, 5.5 + .5 * u + .62 * sin(u * 9.4) * min(1, u * 4), .62 * (1 - cos(u * 9.4)) * min(1, u * 4) - .5 * u) for u in t], list(np.interp(t, [0, .8, 1], [.36, .27, .10])), 'marzd', 8))
    # red satin ribbon round the neck with a gold coin
    c, n_ = np.array((2.75, 5.35, 0)), rot('z', .28); A = np.linspace(0, TAU, 45); out.append(lit(grid_part([[tuple(c + n_ @ np.array([k * .55, (3.70 + .10 * (1 - k * k)) * cos(a), (3.66 + .10 * (1 - k * k)) * sin(a)])) for a in A] for k in (1, 0, -1)], 'satin', 60), .5)); out.append(lit(grid_part([[tuple(c + n_ @ np.array([k * .55, (3.70 + .10 * (1 - k * k)) * cos(a), (3.66 + .10 * (1 - k * k)) * sin(a)])) for a in A] for k in (-1, 0, 1)], 'satin', 60), .5))
    for s in (-1, 1): out += [lit(p, .6) for p in loop((1.95, 9.25, 0), s, 2.3, .78)]
    out.append(ball((1.95, 9.2, 0), 1, 'satin', 10, 7, (.55, .42, .5)))
    # the clover
    stem = tube([(7.7, 4.0, 1.0), (8.6, 3.95, 1.9), (9.3, 4.5, 2.7)], .13, 'clov', 6); out.append(stem); Q = align_((.55, .62, .56)); o = np.array((9.35, 4.6, 2.75))
    for k in range(4):
        a = k * PI / 2 + PI / 4; T = np.linspace(0, TAU, 25); hr = lambda t: (.98 - .42 * max(0, cos(t)) ** 6 + .12 * cos(2 * t)) ; G = [[tuple(o + Q @ np.array([(1.05 + u * hr(t) * cos(t)) * cos(a) - u * hr(t) * sin(t) * sin(a), .22 * u * u + .10 * abs(u * sin(t)), (1.05 + u * hr(t) * cos(t)) * sin(a) + u * hr(t) * sin(t) * cos(a)])) for t in T] for u in (.0, .50, .62, .72, 1.)]; col_ = [[c_] * 25 for c_ in ((.10, .42, .15), (.13, .52, .19), (.50, .76, .42), (.13, .52, .19), (.09, .40, .13))]
        for up in (Q @ np.array([0, 1., 0]), -(Q @ np.array([0, 1., 0]))): out.append(lit(sheet(G, 'clov', col_, up=tuple(up)), .6))
    return out


def align_(d): d = np.array(d, float) / np.linalg.norm(d); e = np.cross(d, (0, 0, 1)); e /= np.linalg.norm(e); return np.stack([e, d, np.cross(e, d)], 1)      # turns +Y towards d


def loop(o, s, L, w, mat='satin'):      # one loop of a bow, towards s * Z, standing up a little
    o = np.array(o, float); T = np.linspace(0, 1, 13); C = [(0, .15, 0), (0, .9, .45), (0, 1.25, .85), (0, .95, 1.08), (0, .35, .95), (0, 0, .45), (0, .05, 0)]; K = np.array(C) * L; t = np.linspace(0, 6, 17); P = np.stack([np.interp(t, range(7), K[:, i]) for i in range(3)], 1); P[1:-1] = (P[:-2] + 2 * P[1:-1] + P[2:]) / 4; ww = w * np.interp(t, [0, 1.5, 4.5, 6], [.45, 1, 1, .45]); G = [[tuple(o + np.array([k * ww[i] + 0, p[1], s * p[2]])) for k in (-1, 0, 1)] for i, p in enumerate(P)]
    a = grid_part(G, mat, 60); b = grid_part(G, mat, 60, True); return [a, b]


def horseshoe():      # lying, radius 4.4, open towards +X; fullered groove, nail holes, a red bow at the toe
    S = np.linspace(-1, 1, 61) * 2.16; S = np.r_[-2.34 + .18 * (1 - np.cos(np.linspace(0, PI / 2, 6)[:-1])), S, (2.34 - .18 * (1 - np.cos(np.linspace(0, PI / 2, 6)[:-1])))[::-1]]; rows, G = [], []; h = 1.12
    for q in S:
        a = abs(q); w = np.interp(a, [0, 1.4, 2.0, 2.2, 2.34], [1.30, 1.12, .86, 1.02, .95]); rc = np.interp(a, [0, 1.2, 2.34], [4.55, 4.38, 3.95]); e = math.sqrt(max(0, 1 - max(0, (a - 2.16) / .18) ** 2)); w = max(.03, w * e); hh = h * (.35 + .65 * e); g = .30 * float(np.clip((a - .28) / .10, 0, 1) * np.clip((1.92 - a) / .12, 0, 1))
        G.append(g / .30); rows.append([(-(rc + u * w) * cos(q), y, (rc + u * w) * sin(q)) for u, y in ((1, 0), (1, .70 * hh), (.90, .93 * hh), (.76, hh), (.40, hh), (.32, hh - g), (.02, hh - g), (-.06, hh), (-.76, hh), (-.90, .93 * hh), (-1, .70 * hh), (-1, 0))])
    p = grid_part(rows, 'ironx', 40); p = p if np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]])[:, 1].sum() > 0 else grid_part(rows, 'ironx', 40, True); kd = np.tile([(.60, .63, .68), (.72, .75, .80), (.80, .83, .88), (.78, .81, .86), (.74, .77, .82), (.26, .28, .32), (.26, .28, .32), (.74, .77, .82), (.78, .81, .86), (.80, .83, .88), (.72, .75, .80), (.60, .63, .68)], (len(S), 1)); kd = kd * (1 + .10 * wob(*p.V.T, 1.3))[:, None]; kd = np.where((np.tile(np.isin(np.arange(12), (5, 6)), len(S)))[:, None], lay(np.tile((.76, .79, .84), (len(kd), 1)), (.26, .28, .32), np.repeat(G, 12)), kd); p.C = np.clip(kd[p.F], 0, 1); out = [lit(p, .6)]
    for k in (-1, 1):
        for q in (.55, .90, 1.25, 1.60): rr = np.interp(q, [0, 1.2, 2.34], [4.55, 4.38, 3.95]) + .17 * np.interp(q, [0, 1.4], [1.3, 1.12]); out.append(rbox((-rr * cos(q), h - .24, k * rr * sin(q)), (.34, .16, .46), .06, 'irond', M=rot('y', k * q)))
    for s_ in (-1, 1): out += [lit(p.moved(rot('z', 1.0), (-4.3, 1.35, 0)), .6) for p in loop((0, 0, 0), s_, 2.5, .62)]
    out.append(ball((-4.4, 1.5, 0), 1, 'satin', 10, 7, (.62, .46, .52)))
    for s_ in (-1, 1): G = [[(-4.6 - 2.6 * t - .3 * sin(t * 5), 1.3 - .95 * t ** .6 + .18 * sin(t * 7), s_ * (.2 + 2.3 * t) + k * .5) for k in (-1, 0, 1)] for t in np.linspace(0, 1, 9)]; out += [lit(grid_part(G, 'satin', 60), .5), lit(grid_part(G, 'satin', 60, True), .5)]
    return out


# ------------------------------------------------------------------ PROSIT NEIJOER! in gold card, 74 x 11, lying to be read from +Z
def greeting():
    out = []; t = 'PROSIT NEIJOER!'; P = [letters(c, 11.5, 'goldl', .42, .16) if c != ' ' else None for c in t]; w = [np.ptp(p.V[:, 0]) if p else 3.2 for p in P]; gap = .75; W_ = sum(w) + gap * (len(t) - 1); k = 71 / W_; x = -35.5
    for i, p in enumerate(P):
        if p:
            q = lit(p, .8); hh = np.ptp(p.V[:, 1]); q = q.moved(rot('z', R(-.045, .045)), (0, R(-.3, .3), 0)); q.V[:, 0] = q.V[:, 0] * k; q.V[:, 0] += x + w[i] * k / 2; out.append(flat(q, .03))
        x += (w[i] + gap) * k
    return out


# ------------------------------------------------------------------ paper: streamers and confetti in the instance's colour, thin
def ringlet(turns, r, L, w, seed=0., n=12):      # corkscrew of a streamer lying along X on the cloth
    N = int(turns * n) + 1; t = np.linspace(0, 1, N); a = t * turns * TAU + seed; rr = r * (.75 + .35 * np.sin(t * 3 + seed)); G = [[(x_ + k * w, rr[i] + rr[i] * sin(a[i]) + .05, rr[i] * 1.0 * cos(a[i]) + .25 * sin(t[i] * 5 + seed)) for k in (-.5, .5)] for i, x_ in enumerate((t - .5) * L)]; p = grid_part(G, 'strm', 60); sh = .82 + .18 * np.sin(a); p.C = np.repeat(np.repeat(sh, 2)[p.F][..., None], 3, 2); return [lit(p, .5)]
def curl(): return ringlet(3.1, .95, 5.2, .62)
def conf1(): return [lit(sheet([[(.62 * u * cos(a), .05 + .16 * (u * cos(a)) ** 2, .62 * u * sin(a)) for a in np.linspace(0, TAU, 10)] for u in (0, 1)], 'conf'), .8)]
def conf2(): p = star5(.80, .45, .03, .16, 'conf'); return [lit(flat(p), .8)]
def conf3(): return [lit(sheet([[(x, .06 + .16 * (1 + sin(x * 3.2)), k * .20 + .12 * sin(x * 2)) for k in (-1, 1)] for x in np.linspace(-1.1, 1.1, 8)], 'conf'), .8)]
def cork(): return moselle.mush()


PROPS = dict(bomb=bomb, bottle=bottle, hands=hands, sechand=sechand, sparkler=sparkler, sparkstar=sparkstar, pig=pig, horseshoe=horseshoe, greeting=greeting, curl=curl, conf1=conf1, conf2=conf2, conf3=conf3, mcork=cork)
