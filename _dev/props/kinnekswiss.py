"""Kinnekswiss on Ice, the winter fair in the park: Villa Vauban with its museum wing, frozen fountain, bandstand with its brass band, the playground's pirate ship, the giant heart, ice resurfacer, skaters, penguin skating aids, bench with rental skates, signs, silver tray rim. 1 unit = 1 cm."""
from slippers import *
import slippers, xmas
from xmas import U, RNG
from stage import face
from watertable import two
from himmelsland import DOWN
from bakery import grid
MAT.update(any=((1, 1, 1), .62, 0, .1, 0), matt=((1, 1, 1), .9, 0, 0, 0), lac=((1, 1, 1), .24, 0, .8, 0), stonew=((.80, .75, .66), .85, 0, 0, 26), slatek=((.26, .30, .37), .5, 0, .25, 0), glow=((1, .74, .36), .44, 0, 0, 20), bulb=((1, .72, .34), .62, 0, 0, 20), copx=((.68, .39, .20), .36, .55, .3, 0), green2=((.20, .46, .38), .46, .1, .2, 0), ironk=((.07, .08, .09), .42, .3, .4, 0),
           silver=((.86, .88, .91), .20, 1, .2, 0), woodp=((.50, .32, .18), .62, 0, .15, 35), woodu=((.50, .32, .18), .62, 0, .15, 36), sail=((.95, .91, .82), .88, 0, 0, 0), ropek=((.62, .50, .34), .9, 0, 0, 0), brassy2=((.95, .73, .30), .20, 1, .4, 0), wool2=((1, 1, 1), .92, 0, 0, 0), tyre=((.075, .075, .08), .8, 0, 0, 0), glazing=((.42, .62, .74), .08, 0, 1, 0), icex=((.80, .91, .98), .08, 0, 1, 0), leatherw=((1, 1, 1), .34, 0, .5, 0))
A_ = np.array; CREAM, WHITEW, STONEG = A_((.93, .87, .73)), A_((.97, .95, .90)), A_((.74, .70, .63))
def B(c, s, mat='any', k=None, skip=(), l=.9, M=np.eye(3)): p = lit(bx(c, s, mat, M, skip) if M is not None else bx(c, s, mat, skip=skip), l); return p if k is None else lit(col(p, k), l)
def R(c, s, r=.08, mat='any', k=None, l=.75, M=np.eye(3), seg=1): p = rbox(c, s, r, mat, seg, M); return lit(p if k is None else col(p, k), l)
def rodx(P, r, mat, k=None, n=6, l=.8, **o): p = tube(P, r, mat, n, **o); return lit(p if k is None else col(p, k), l)
def snowy(p, l=.75): return lit(p.tint(lambda x, y, z: mix((.82, .89, .98), (.99, 1, 1), step(.0, .6, (y - y.min()) / max(.05, np.ptp(y))))), l)
def snowb(c, s, l=.75, M=np.eye(3)): return snowy(rbox(c, s, min(s) * .46, 'snow', 1, M), l)      # soft slab of snow on a ledge
def pillow(w, d, h, seed=0, tris=260, edge=.22, step_=None):      # snow lying on something flat: w x d, on y = 0
    f = Field((-w / 2 - .6, w / 2 + .6), (-.25, h * 1.5 + .2), (-d / 2 - .6, d / 2 + .6), step_ or max(.10, min(w, d) / 46)); s = seed * 1.7; th = h * (.86 + .28 * wob(f.X * .7 + s, 0 * f.Y, f.Z * .7 + s, 1.)); q = np.maximum(np.abs(f.X) - w / 2 - edge * np.sin(f.Z * 1.5 + s) * .7, np.abs(f.Z) - d / 2 - edge * np.sin(f.X * 1.3 + s) * .7)
    return snowy(solid(f, smax(smax(f.Y - th, q, h * .8), -f.Y - .06, .05), 'snow', tris, sym=False, longest=max(2.4, w / 6), hard=70))
def ici(P, lo, hi, r=.11, n=5): return [lit(lathe([(-U(lo, hi), .01), (-lo * .3, r * .7), (0, r)], 'glassi', n, 'y', tuple(p)), .85) for p in P]
def block(t, size, d, mat, c, width=None, side=.55, res=2):      # raised letters in the XY plane, back at z = 0, front at z = d
    font = bpy.data.fonts.load(os.path.join(os.path.dirname(os.path.abspath(xmas.__file__)), 'lilita-one.ttf'), check_existing=True); cu = bpy.data.curves.new('t', 'FONT'); cu.body = t; cu.font = font; cu.size = size; cu.align_x = 'CENTER'; cu.resolution_u = res; cu.extrude = d / 2; ob = bpy.data.objects.new('t', cu); bpy.context.scene.collection.objects.link(ob)
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.calc_loop_triangles(); V = np.array([v.co[:] for v in me.vertices]); F = np.array([k.vertices[:] for k in me.loop_triangles]); bpy.data.objects.remove(ob); bpy.data.curves.remove(cu); bpy.data.meshes.remove(me)
    V[:, :2] -= (V[:, :2].min(0) + V[:, :2].max(0)) / 2; w = np.ptp(V[:, 0]); V[:, 0] *= min(1, width / w) if width else 1; V[:, 2] += d / 2; n = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); F = F[~((V[F][:, :, 2].max(1) < 1e-4))]
    p = smooth_part(V, F, mat, 30); g = np.abs(p.N[..., 2:3]) > .5; p.C = np.where(g, A_(c, float), A_(c, float) * side); p.lit = .95; return p
def slated(A, B_, C, D, rows, per, base=(.26, .30, .37), seed=1, lift=.11):      # slates on the slope A, B (eaves, left and right seen from outside), C, D (top right, top left)
    A, B_, C, D = (A_(q, float) for q in (A, B_, C, D)); n = np.cross(B_ - A, D - A); n /= np.linalg.norm(n); rg = np.random.default_rng(seed); V, F, K = [], [], []; at = lambda a, u: (A + (D - A) * a) * (1 - u) + (B_ + (C - B_) * a) * u; L0 = np.linalg.norm(B_ - A)
    for i in range(rows):
        a, b = i / rows, min(1, (i + 1.12) / rows); k = max(1, round(per * np.linalg.norm(at(a, 1) - at(a, 0)) / L0))
        for j in range(-1 if i % 2 else 0, k):
            u, v = max(0, (j + .5 * (i % 2)) / k + .06 / k), min(1, (j + 1 + .5 * (i % 2)) / k - .06 / k)
            if v - u < .15 / k: continue
            o = len(V); V += [at(a, u) + n * lift, at(a, v) + n * lift, at(b, v) + n * .02, at(b, u) + n * .02, at(a, u), at(a, v)]; F += [[o, o + 1, o + 2], [o, o + 2, o + 3], [o + 4, o + 5, o + 1], [o + 4, o + 1, o]]; q = A_(base) * rg.uniform(.78, 1.22) + (A_((.03, .02, .05)) if rg.uniform() < .2 else 0); K += [q * .88, q * .88, q * 1.05, q * 1.05, q * .35, q * .35]
    p = smooth_part(V, F, 'slatek', 12); p.C = np.clip(A_(K)[p.F], 0, 1); u = lit(col(smooth_part([A, B_, C, D], [[0, 1, 2], [0, 2, 3]], 'slatek', 12), A_(base) * .5), .7); return [lit(p, .65), u]
def bulbs(P, r=.16, cs=((1, .70, .32),)): return [lit(col(ball(tuple(p), r, 'bulb', 6, 4), cs[i % len(cs)]), 1) for i, p in enumerate(P)]
def minifir(h=3.4, n=4):      # potted fir with snow, foot at y = 0
    out = [lit(col(lathe([(0, .0), (0, .55), (.8, .72), (.95, .78), (.95, .60), (.8, 0)], 'any', 12, 'y'), (.62, .30, .18)), .7)]
    for k in range(n): y = .8 + k * (h - .8) / n * .86; r = 1.15 * (1 - k / (n + .3)); q = lathe([(y, r), (y + .10, r * .96), (y + (h - .8) / n * 1.15, .10)], 'firn', 11, 'y', angle=60); out += [lit(q.tint(lambda x, yy, z: mix((.10, .30, .15), (.24, .50, .27), step(y - .1, y + .9, yy))), .55), snowy(lathe([(y + .20, r * .86), (y + .34, r * .72), (y + (h - .8) / n * 1.2, .06)], 'snow', 9, 'y', angle=60, a0=k * 1.1, a1=k * 1.1 + 3.9), .7)]
    return out


# ------------------------------------------------------------------ Villa Vauban: house 30 x 12, front +Z (z = 6), porch to z = 10.6, roof 16 high; museum wing at x = -24.5
def pane(w, h, ped=0, seed=0, sill=True):      # lit window facing +Z on the wall z = 0, centred on its middle
    rg = np.random.default_rng(seed); g = rg.uniform(.82, 1.1); out = [lit(B((0, 0, .03), (w, h, .04), 'glow', None, ('-z', '-x', '+x', '-y', '+y')).tint(lambda x, y, z: mix((1, .56, .20), (1, .82, .46), step(-h / 2, h / 2, y)) * g), 1)]
    out += [B((s * w * .39, h * .04, .055), (w * .20, h * .90, .02), 'glow', (.80, .36, .13), ('-z', '-x', '+x', '-y', '+y'), 1) for s in (-1, 1)]
    out += [B((s * (w / 2 + .11), 0, .09), (.24, h + .30, .20), 'any', WHITEW, ('-z', '-y')) for s in (-1, 1)] + [B((0, h / 2 + .13, .10), (w + .60, .28, .24), 'any', WHITEW, ('-z',)), B((0, h / 2 + .32, .16), (w + .85, .12, .36), 'any', WHITEW, ('-z',))]
    out += [B((0, 0, .08), (.09, h, .07), 'any', WHITEW, ('-z', '-y', '+y')), B((0, h * .20, .08), (w, .08, .07), 'any', WHITEW, ('-z', '-x', '+x')), B((0, -h * .16, .075), (w, .05, .05), 'any', WHITEW, ('-z', '-x', '+x'))]
    if sill: out += [B((0, -h / 2 - .14, .20), (w + .75, .20, .42), 'any', WHITEW, ('-z',)), snowb((0, -h / 2 + .03, .24), (w + .50, .20, .34))]
    if ped == 1: out += [lit(extr([(-w / 2 - .50, 0), (w / 2 + .50, 0), (0, .62)], 0, .34, 'any', WHITEW), .85).moved(t=(0, h / 2 + .40, 0)), snowb((0, h / 2 + .86, .20), (.9, .22, .36))]
    if ped == 0: out += [snowb((0, h / 2 + .42, .18), (w + .6, .16, .34))]
    return out
def mv(ps, x=0., y=0., z=0., ry=0.): M = rot('y', ry); return [lit(p.moved(M, (x, y, z)), p.lit if hasattr(p, 'lit') else .4) for p in ps]
def baluster2(x, y, z, h=.95): return lit(col(lathe([(0, .16), (.10, .16), (.16, .09), (h * .34, .17), (h * .55, .13), (h * .8, .08), (h * .92, .14), (h, .14)], 'any', 6, 'y', (x, y, z)), WHITEW), .8)
def villa():
    out = [R((0, .45, 0), (31.4, .9, 13.4), .12, 'stonew', None, .7)]
    for i in range(5): out.append(R((0, 1.42 + i * 1.0, 0), (30.1, .93, 12.1), .06, 'any', CREAM * (.97 + .03 * (i % 2)), .8))      # rusticated ground floor
    out += [B((0, 8.6, 0), (29.8, 5.2, 11.8), 'any', CREAM, ('-y', '+y'), .85), R((0, 6.05, 0), (30.7, .34, 12.7), .08, 'any', WHITEW, .85), snowb((0, 6.28, 6.2), (30.2, .16, .36)), R((0, 10.75, 0), (30.5, .34, 12.5), .08, 'any', WHITEW, .85), R((0, 11.28, 0), (31.4, .40, 13.4), .12, 'any', WHITEW, .85)]
    out += [B((x, 11.0, 6.45), (.26, .22, .34), 'any', WHITEW, ('-z', '+y')) for x in np.arange(-15, 15.1, .75) if abs(x) > 4.6]
    for sx in (-1, 1): out += [R((sx * 14.95, 6.65 + k * .76, sz * 5.95), (.75 + .35 * (k % 2), .68, .75 + .35 * ((k + 1) % 2)), .06, 'any', WHITEW * .98, .85) for k in range(5) for sz in (-1, 1)]
    xs = (6.5, 9.5, 12.5)
    for sx in (-1, 1):
        for i, x in enumerate(xs): out += mv(pane(1.35, 2.7, 0, i + 5 * sx + 9), sx * x, 3.55, 6.04) + mv(pane(1.35, 2.6, 1, i + 7 * sx + 20), sx * x, 8.35, 5.90)
        for z in (-3.4, 0, 3.4): out += mv(pane(1.35, 2.7, 2, int(z) + 40, False), sx * 15.04, 3.55, z, sx * PI / 2) + mv(pane(1.35, 2.6, 2, int(z) + 50, False), sx * 14.9, 8.35, z, sx * PI / 2)
    # middle bay with pediment, three tall windows on the balcony
    out += [B((0, 3.4, 6.8), (9, 5.2, 1.7), 'any', CREAM, ('-z', '-y', '+y'), .9), B((0, 8.9, 6.8), (9, 5.6, 1.7), 'any', CREAM, ('-z', '-y', '+y'), .9), R((0, 6.05, 6.9), (9.5, .36, 2.1), .08, 'any', WHITEW, .9), R((0, 11.85, 6.9), (9.9, .42, 2.3), .10, 'any', WHITEW, .9)] + [R((s * 4.2, 9.0, 7.72), (.62, 5.2, .22), .05, 'any', WHITEW, .9) for s in (-1, 1)] + [R((s * 1.55, 9.0, 7.70), (.36, 5.2, .18), .05, 'any', WHITEW, .9) for s in (-1, 1)]
    for x, w, s_ in ((0, 1.5, 1), (-2.85, 1.25, 2), (2.85, 1.25, 3)): out += mv(pane(w, 3.3, 1 if x == 0 else 0, 60 + s_, False), x, 8.4, 7.67)
    ped = lambda k, y: [(-4.95 * k, y), (4.95 * k, y), (0, y + 2.75 * k)]
    out += [lit(extr(ped(1, 12.05), 4.4, 7.85, 'any', CREAM), .85), lit(extr(ped(.70, 12.42), 7.85, 7.90, 'any', CREAM * .82), .9)] + [R((s * 2.52, 13.50, 7.30), (5.95, .30, 1.7), .08, 'any', WHITEW, .85, rot('z', -s * .507)) for s in (-1, 1)] + [lit(col(disc(.62, .16, 'any', 20, 'z', (0, 13.2, 7.98)), WHITEW), .95), lit(col(disc(.48, .06, 'any', 18, 'z', (0, 13.2, 8.09)), (.20, .30, .48)), 1), B((0, 13.36, 8.13), (.07, .34, .03), 'gilt', None, ('-z',)), B((.12, 13.2, 8.13), (.26, .07, .03), 'gilt', None, ('-z',))]
    for s in (-1, 1): out.append(lit(pillow(5.9, 4.0, .42, 3 + s, 170).moved(rot('z', -s * .507), (s * 2.60, 13.62, 6.0)), .75))
    # porch: steps, columns, balcony, door, wreath, lanterns, potted firs
    out += [R((0, .22 + .30 * k, 9.4 - .5 * k), (8.6 - .9 * k, .32, 2.6), .07, 'stonew', None, .8) for k in range(3)] + [snowb((s * 3.9, .55, 9.9), (.9, .22, 1.5)) for s in (-1, 1)]
    for s in (-1, 1):
        out += [lit(col(lathe([(.9, .58), (1.10, .58), (1.18, .46), (1.30, .42), (4.9, .35), (5.0, .44), (5.12, .44), (5.2, .56), (5.45, .56)], 'any', 14, 'y', (s * 2.6, 0, 9.3)), WHITEW), .8), R((s * 2.6, 3.3, 7.75), (.7, 4.6, .3), .06, 'any', WHITEW, .85)]
        out += mv(minifir(), s * 4.05, 0.0, 8.5) + [rodx([(s * 1.75, 4.4, 7.7), (s * 1.75, 4.5, 8.1), (s * 1.75, 4.2, 8.2)], .05, 'ironk', None, 5), lit(lathe([(-.42, .10), (-.36, .20), (.10, .24), (.16, .10)], 'glow', 6, 'y', (s * 1.75, 4.0, 8.2)), 1), lit(lathe([(.10, .30), (.32, .06), (.36, 0)], 'ironk', 6, 'y', (s * 1.75, 4.0, 8.2)), .9)]
    out += [R((0, 5.72, 8.75), (6.7, .50, 2.5), .10, 'any', WHITEW, .85), R((0, 7.02, 9.8), (6.5, .18, .34), .05, 'any', WHITEW, .9), snowb((0, 7.17, 9.8), (6.3, .18, .36)), snowb((0, 6.05, 8.7), (6.1, .24, 1.6))] + [R((s * 3.12, 7.02, 8.8), (.34, .18, 2.0), .05, 'any', WHITEW, .9) for s in (-1, 1)] + [baluster2(x, 6.0, 9.8) for x in np.linspace(-2.7, 2.7, 9)] + [baluster2(s * 3.12, 6.0, z) for s in (-1, 1) for z in (8.4, 9.1)] + [R((s * 3.12, 6.55, 9.8), (.46, 1.2, .46), .06, 'any', WHITEW, .9) for s in (-1, 1)]
    out += [B((0, 2.75, 7.68), (2.7, 3.9, .10), 'any', WHITEW, ('-z', '-y')), B((0, 4.35, 7.75), (2.1, .55, .05), 'glow', (1, .72, .34), ('-z',), 1)] + [R((s * .54, 2.45, 7.78), (1.04, 3.1, .14), .04, 'lac', (.07, .25, .19), .9) for s in (-1, 1)] + [R((s * .54, y, 7.87), (.66, h_, .07), .03, 'lac', (.10, .34, .26), .95) for s in (-1, 1) for y, h_ in ((3.15, 1.1), (1.75, 1.0))] + [lit(ball((.14, 2.35, 7.92), .08, 'gilt', 7, 5), 1)]
    t = np.linspace(0, TAU, 60)[:-1]; P = np.stack([.46 * np.cos(t), .46 * np.sin(t) + 3.15, 0 * t + 7.98], 1); out += [lit(needles(P, np.stack([np.cos(t), np.sin(t), .7 + 0 * t], 1) + RNG.normal(size=(59, 3)) * .3, .34, [(.12, .34, .16), (.18, .44, .22)], 3, .16), .7), lit(ball((0, 2.72, 8.05), .15, 'cope', 8, 5, (1.6, .8, .6)), .95), lit(ball((0, 2.72, 8.15), .08, 'cope', 6, 4), 1)]
    # mansard roof with slates, dormers, chimneys, snow on the flat top
    y0, y1 = 11.5, 15.5; E, T = [(-15.4, 6.4), (15.4, 6.4), (15.4, -6.4), (-15.4, -6.4)], [(-12.9, 3.9), (12.9, 3.9), (12.9, -3.9), (-12.9, -3.9)]
    for i, (rw, per) in enumerate(((7, 34), (7, 14), (5, 16), (7, 14))): a, b, c, d = E[i], E[(i + 1) % 4], T[(i + 1) % 4], T[i]; out += slated((a[0], y0, a[1]), (b[0], y0, b[1]), (c[0], y1, c[1]), (d[0], y1, d[1]), rw, per, seed=30 + i)
    out += [R((0, 15.55, 0), (26.3, .34, 8.3), .10, 'any', (.62, .66, .70), .8), lit(pillow(26.0, 8.0, .85, 5, 520).moved(t=(0, 15.68, 0)), .8)]
    out += [snowy(ball((x, 11.72, 6.30), 1, 'snow', 10, 4, (w, .34, .42), 0), .8) for x, w in ((-13.3, 1.7), (-8.4, 1.5), (-6.2, .9), (7.0, 1.2), (9.0, 1.1), (13.7, 1.4))] + ici([(x, 11.12, 6.72) for x in np.r_[np.linspace(-15.2, -5.2, 17), np.linspace(5.2, 15.2, 17)] + RNG.uniform(-.25, .25, 34)], .35, 1.25, .10)
    for sx in (-1, 1):
        for x in (7.4, 11.4):
            X = sx * x; out += [B((X, 13.2, 5.0), (2.1, 2.6, 2.0), 'any', CREAM, ('-z', '-y'), .85)] + mv(pane(1.15, 1.6, 2, int(X) + 80), X, 13.15, 6.02) + [lit(col(lathe([(3.9, 1.28), (6.35, 1.28), (6.35, 0)], 'any', 18, 'z', (X, 14.1, 0), a0=0, a1=PI), (.36, .40, .46)), .75), snowy(ball((X, 15.05, 5.1), 1, 'snow', 12, 5, (1.35, .55, 1.35), -.3), .8)]
        for z, h in ((-1.4, 17.7),): out += [B((sx * 9.6, 16.6, z), (1.7, 3.4, 1.5), 'any', (.60, .28, .21), ('-y',), .8)] + [B((sx * 9.6, y, z), (1.74, .06, 1.54), 'any', (.74, .55, .46), ('-y', '+y')) for y in (16.4, 16.9, 17.4, 17.9)] + [R((sx * 9.6, 18.35, z), (2.1, .34, 1.9), .06, 'any', (.70, .64, .55), .85), snowb((sx * 9.6, 18.64, z), (1.9, .32, 1.7))] + [lit(col(lathe([(18.7, .26), (19.3, .22), (19.36, .27), (19.36, .15), (19.0, 0)], 'any', 9, 'y', (sx * 9.6 + q, 0, z)), (.72, .36, .22)), .85) for q in (-.42, .42)]
    out += bulbs([(x, 10.38 - .16 * abs(sin(x * 1.05)), 6.45) for x in np.r_[np.arange(-14.6, -4.8, .75), np.arange(4.9, 14.7, .75)]], .13)
    # museum wing: copper fins, glass link, shop window with its poster
    X, Z = -24.5, -2.; out += [B((X, 4.5, Z), (13.7, 9, 9.7), 'copx', (.44, .24, .12), ('-y',), .8), R((X, 8.95, Z), (14.4, .5, 10.4), .08, 'copx', (.62, .36, .19), .85), lit(pillow(13.8, 9.8, .7, 8, 260).moved(t=(X, 9.16, Z)), .8), R((X, .25, Z), (14.4, .5, 10.4), .08, 'stonew', None, .8)]
    for i in range(32):
        x = X - 6.95 + i * 13.9 / 31; k = .84 + .32 * ((i * 7) % 5) / 4; win = -28.6 < x < -21.6; out.append(B((x, 7.4 if win else 4.6, Z + 5.0), (.20, 2.7 if win else 8.2, .42), 'copx', A_((.74, .42, .21)) * k, ('-z', '-y', '+y')))
    out += [B((X - 7.05, 4.6, Z - 4.6 + i * .66), (.42, 8.2, .20), 'copx', A_((.74, .42, .21)) * (.84 + .32 * ((i * 3) % 5) / 4), ('+x', '-y', '+y')) for i in range(15)]
    out += [B((-25.1, 3.35, Z + 4.92), (6.7, 4.7, .06), 'glow', None, ('-z',), 1).tint(lambda x, y, z: mix((1, .62, .28), (1, .86, .56), step(1, 5.6, y))), R((-25.1, 5.85, Z + 5.05), (7.3, .34, .5), .05, 'copx', (.50, .28, .14), .9), R((-25.1, .95, Z + 5.05), (7.3, .30, .6), .05, 'copx', (.50, .28, .14), .9)] + [B((x, 3.35, Z + 5.02), (.14, 4.7, .16), 'copx', (.40, .22, .11), ('-z', '-y', '+y')) for x in (-28.45, -26.2, -23.95, -21.75)]
    out += [B((-27.3, 3.3, Z + 4.98), (1.5, 2.3, .04), 'any', (.13, .26, .46), ('-z',), 1), lit(col(disc(.42, .03, 'any', 16, 'z', (-27.3, 3.6, Z + 5.02)), (.94, .74, .28)), 1), B((-27.3, 2.62, Z + 5.01), (1.0, .14, .02), 'any', (.95, .93, .86), ('-z',), 1), B((-25.1, 1.9, Z + 5.0), (.9, 1.5, .06), 'any', (.30, .16, .10), ('-z',), 1), lit(ball((-25.1, 3.0, Z + 5.02), .40, 'any', 9, 6, (1, 1.2, .5)), 1), B((-22.85, 3.3, Z + 4.98), (1.4, 1.8, .04), 'gilt', None, ('-z',), 1), B((-22.85, 3.3, Z + 5.01), (1.1, 1.5, .03), 'any', (.36, .52, .40), ('-z',), 1)]
    out += [lit(block('MUS\u00c9E', 1.35, .14, 'any', (.97, .94, .86), 5.0).moved(t=(-25.1, 6.95, Z + 5.22)), 1)]
    out += [B((-16.3, 3.6, Z), (2.9, 6.2, 4.6), 'glow', (.62, .50, .34), ('-y',), 1), R((-16.3, 6.85, Z), (3.2, .32, 5.0), .05, 'ironk', None, .9), snowb((-16.3, 7.1, Z), (3.0, .34, 4.8))] + [B((-17.6 + i * .87, 3.6, Z + 2.33), (.10, 6.2, .10), 'ironk', None, ('-z', '-y', '+y')) for i in range(4)] + [B((-16.3, y, Z + 2.34), (2.9, .10, .10), 'ironk', None, ('-z',)) for y in (2.6, 4.7)]
    return out
def villaname():      # letters standing in the snow in front of the villa: flat on the ground, .7 high, 30 wide
    return [block('VILLA VAUBAN', 5.6, .75, 'lac', (.12, .22, .42), 29.5, .6).moved(DOWN)]


# ------------------------------------------------------------------ the fountain: stone basin 13.3 in radius, two bowls; the ice comes as a part of its own (clear)
def lobed(p, n, k, y0, y1): V = p.V.copy(); a = np.arctan2(V[:, 2], V[:, 0]); q = 1 + k * (np.abs(np.cos(a * n / 2)) - .5) * step(y0, y1, V[:, 1]); V[:, 0] *= q; V[:, 2] *= q; return smooth_part(V, p.F, p.mat, 40)
def fountain():
    out = [lathe([(0, 13.5), (.5, 13.5), (.62, 13.15), (.85, 12.95), (1.75, 12.85), (2.0, 13.1), (2.15, 13.5), (2.45, 13.6), (2.62, 13.45), (2.62, 11.7), (2.4, 11.5), (1.2, 11.4)], 'stonew', 72, 'y', angle=32)]; out[0].lit = .55
    for i in range(18):
        a = i * TAU / 18; M = rot('y', -a); out += [lit(p.moved(M), .7) for p in (rbox((13.05, 1.3, 0), (.42, 1.1, .62), .06, 'stonew'), lathe([(.95, 12.86), (1.0, 13.04), (1.6, 13.0), (1.65, 12.82)], 'stonew', 4, 'y', angle=30, a0=.055, a1=TAU / 18 - .055))]
    f = Field((-14.2, 14.2), (2.3, 3.7), (-14.2, 14.2), .2); r, a = np.hypot(f.X, f.Z), np.arctan2(f.Z, f.X); w = .80 + .14 * np.sin(a * 5 + 1) + .08 * np.sin(a * 13); h = .52 + .16 * np.sin(a * 4) + .10 * np.sin(a * 9 + 2); out.append(snowy(solid(f, smax((np.sqrt(((r - 12.55 - .1 * np.sin(a * 7)) / w) ** 2 + ((f.Y - 2.6) / h) ** 2) - 1) * .5, 2.6 - f.Y, .05), 'snow', 1100, sym=False, longest=1.8, hard=70), .7))
    out += [lathe([(1.0, 3.4), (1.5, 3.4), (1.7, 2.9), (2.0, 2.5), (2.3, 1.75), (3.6, 1.35), (4.2, 1.45), (4.5, 1.9), (4.8, 1.9), (5.0, 1.5)], 'stonew', 24, 'y', angle=35), lobed(lathe([(4.9, 1.3), (5.3, 2.2), (5.9, 3.9), (6.6, 5.1), (6.95, 5.6), (7.15, 5.65), (7.18, 5.35), (6.9, 4.9), (6.4, 3.4), (6.2, 1.2), (6.2, 0)], 'stonew', 72, 'y', angle=36), 12, .09, 5.0, 6.8), lathe([(6.1, 1.3), (6.5, 1.35), (6.8, 1.0), (8.3, .75), (8.8, .85), (9.0, 1.15), (9.2, 1.1), (9.3, .9)], 'stonew', 18, 'y', angle=35), lobed(lathe([(9.2, .8), (9.5, 1.4), (10.0, 2.4), (10.45, 3.0), (10.65, 3.05), (10.67, 2.8), (10.3, 2.2), (10.1, 0)], 'stonew', 48, 'y', angle=36), 8, .10, 9.3, 10.4)]
    out += [lathe([(10.0, .7), (10.6, .75), (10.8, .55), (11.0, .6), (11.5, .95), (12.0, .85), (12.5, .45), (12.75, .12), (12.8, 0)], 'stonew', 14, 'y', angle=60)] + [snowy(ball((r_ * cos(a_), y, r_ * sin(a_)), 1, 'snow', 9, 4, (s, .30, s * .8), 0).moved(np.eye(3)), .75) for r_, y, a_, s in ((4.0, 6.5, 1.9, 1.25), (4.1, 6.5, 3.3, 1.1), (3.9, 6.5, 4.6, 1.35), (4.1, 6.5, .2, 1.1), (2.0, 10.25, 2.4, .85), (2.0, 10.25, 5.2, .9), (.2, 12.1, 1.0, .75))]
    for i in range(6):      # globe lamps on the rim
        a = i / 6 * TAU + .5; c = (12.3 * cos(a), 0, 12.3 * sin(a)); out += [lit(lathe([(2.6, .42), (2.75, .42), (2.85, .16), (3.35, .12), (3.45, .34), (3.6, .38)], 'ironk', 9, 'y', c), .8), lit(col(ball((c[0], 4.02, c[2]), .52, 'bulb', 11, 7), (1, .78, .42)), 1), lit(lathe([(4.46, .22), (4.58, .10), (4.7, 0)], 'ironk', 7, 'y', c), .9)]
    return out
def fountainice():      # drawn clear by the game: curtains of icicles, the frozen jet, a mound in the basin
    out = []
    def drip(R0, y, l, r, a, foot=False): c = (R0 * cos(a), 0, R0 * sin(a)); return lathe(([(y - l, r * 2.0), (y - l + .15, r * 1.6), (y - l * .72, r * .75)] if foot else [(y - l, .01), (y - l * .72, r * .38)]) + [(y - l * .40, r * .72), (y - l * .15, r * 1.05), (y + .10, r * 1.15), (y + .16, 0)], 'icex', 7, 'y', c, angle=70)
    for i in range(38): a = i * TAU / 38 + U(-.05, .05); foot = i % 4 == 0; out.append(drip(5.35 + U(-.1, .15), 6.95, 5.4 if foot else U(1.4, 4.4), U(.34, .56) if foot else U(.20, .40), a, foot))
    for i in range(20): a = i * TAU / 20 + U(-.08, .08); foot = i % 5 == 1; out.append(drip(2.95 + U(-.06, .1), 10.45, 3.7 if foot else U(.9, 2.7), U(.22, .30) if foot else U(.13, .25), a, foot))
    for i in range(7):      # the jet, frozen as it falls
        a = i * TAU / 7 + .3; h, R_ = U(2.6, 3.6), U(1.9, 2.5); P = [(R_ * t * cos(a), 12.5 + h * 4 * t * (1 - t) * (1 - .35 * t) - 1.9 * t * t, R_ * t * sin(a)) for t in np.linspace(0, 1, 8)]; out.append(tube(P, [.30, .24, .20, .22, .30, .24, .05], 'icex', 6))
    out += [lathe([(12.4, .55), (13.6, .42), (14.8, .30), (15.6, .16), (16.2, .01)], 'icex', 7, 'y', angle=70), lathe([(12.3, .34), (13.8, .22), (14.9, .01)], 'icex', 6, 'y', (.35, 0, .2), 70), ball((0, 1.35, 0), 1, 'icex', 26, 6, (4.6, 1.15, 4.6), 0)] + [ball((5.6 * cos(a), 1.4, 5.6 * sin(a)), 1, 'icex', 9, 4, (1.2, .42, 1.0), 0) for a in np.arange(9) * TAU / 9 + .1]
    return [lit(p, 1) for p in out]


# ------------------------------------------------------------------ the bandstand: octagon, floor at y = 2, eaves at 11.6, 19 high; steps towards +Z; three musicians
def octo(r, y, a0=PI / 8): return [(r * cos(a0 + k * PI / 4), y, r * sin(a0 + k * PI / 4)) for k in range(8)]
def octring(rows, mat, k=None, ang=30, l=.75, sub=1):      # rows: (radius, y) around the octagon, outside with rising height
    P = []
    for r, y in rows: q = octo(r, y); P.append([tuple(A_(q[i]) * (1 - j / sub) + A_(q[(i + 1) % 8]) * j / sub) for i in range(8) for j in range(sub)] + [q[0]])
    p = grid_part(P, mat, ang); m = p.V[p.F].mean(1); n = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]); s = (n[:, 0] * m[:, 0] + n[:, 2] * m[:, 2]).sum() + n[:, 1].sum() * .5; p = p if s > 0 else grid_part(P, mat, ang, True); return lit(p if k is None else col(p, k), l)
def bandstand():
    IR = (.95, .94, .90); GR = (.16, .42, .34); out = [octring([(9.9, 0), (9.9, .35), (9.5, .5), (9.5, 1.55), (9.9, 1.7), (9.9, 2.0), (9.6, 2.05)], 'stonew', None, 25, .65)]
    fl = octring([(9.7, 2.04), (.01, 2.04)], 'woodp', None, 10, .8, 1); out.append(fl.tint(lambda x, y, z: np.tile((.60, .41, .25), (len(x), 1)))); out += [B((0, 2.055, z), (2 * min(9.0, 12.6 - abs(z)) - .3, .02, .06), 'ironk', (.25, .16, .10), ('-y', '-x', '+x', '-z', '+z'), 1) for z in np.arange(-8.4, 8.5, 1.2)]
    for i in range(8):      # panels of the base
        a = i * PI / 4; M = rot('y', -a); out += [lit(p.moved(M), .7) for p in [rbox((8.86, 1.02, z), (.16, .74, 1.5), .05, 'stonew') for z in ((-2.6, -.87, .87, 2.6) if i != 2 else (-2.9, 2.9))]]
    out += [R((0, .33 + k * .62, 10.6 - .75 * k), (4.6, .66 + 0 * k, 1.5), .08, 'stonew', None, .75) for k in range(3)] + [snowb((s * 1.9, .72 + .62 * k, 11.0 - .75 * k), (.7, .16, .5)) for k in range(2) for s in (-1, 1)]
    C = octo(8.9, 0); post = [(2.0, .52), (2.3, .52), (2.45, .34), (2.9, .30), (3.0, .40), (3.15, .40), (3.25, .24), (6.4, .20), (9.0, .19), (9.15, .30), (9.35, .30), (9.55, .22), (10.0, .40), (10.4, .52), (11.0, .52)]
    for x, _, z in C: out.append(lit(col(lathe(post, 'lac', 8, 'y', (x, 0, z), angle=35), IR), .8))
    for i in range(8):
        a, b = A_(C[i]), A_(C[(i + 1) % 8]); m = (a + b) / 2; u = (b - a) / np.linalg.norm(b - a); L = np.linalg.norm(b - a); at_ = lambda t, y: tuple(a + (b - a) * t + A_((0, y, 0)))
        # curved brackets and a lattice frieze under the eaves
        out += [rodx([at_(0, 8.4), at_(.05, 9.6), at_(.16, 10.35), at_(.30, 10.7)], .10, 'lac', IR, 5), rodx([at_(1, 8.4), at_(.95, 9.6), at_(.84, 10.35), at_(.70, 10.7)], .10, 'lac', IR, 5), rodx([at_(0, 10.75), at_(1, 10.75)], .13, 'lac', IR, 5)] + [rodx([tuple(A_(at_(t, 9.95)) + (u * cos(q) + A_((0, 1, 0)) * sin(q)) * .28) for q in np.linspace(0, TAU, 9)[:-1]], .05, 'lac', IR, 4, closed=True) for t in (.115, .885)]
        if abs(m[0]) < 1 and m[2] > 0: continue      # the way in
        out += [rodx([at_(.03, 4.6), at_(.97, 4.6)], .15, 'lac', GR, 6), rodx([at_(.03, 2.6), at_(.97, 2.6)], .09, 'lac', IR, 5), rodx([at_(.03, 4.1), at_(.97, 4.1)], .06, 'lac', IR, 4)] + [rodx([at_(t, 2.6), at_(t, 4.1)], .055, 'lac', IR, 4, caps=False) for t in np.linspace(.10, .90, 9)] + [rodx([tuple(A_(at_(t, 3.3)) + (u * cos(q) + A_((0, 1, 0)) * sin(q)) * .22) for q in np.linspace(0, TAU, 7)[:-1]], .05, 'lac', GR, 4, closed=True) for t in np.linspace(.15, .85, 4)] + [snowb(tuple(m + A_((0, 4.78, 0))), (L * .8, .16, .3), M=rot('y', -math.atan2(u[2], u[0])))]
    # roof: bell shape in green copper with standing seams, gutter with scallops, snow, lyre on top
    prof = [(10.9, 11.0), (11.0, 11.5), (10.4, 11.9), (8.6, 12.7), (6.4, 14.0), (4.4, 15.6), (2.9, 16.8), (1.9, 17.3), (1.5, 17.4)]; out += [octring(prof, 'green2', None, 20, .8, 2).tint(lambda x, y, z: mix((.15, .38, .31), (.38, .62, .52), .5 + .5 * wob(x, y, z, .8)) * 1.0), octring([(10.8, 11.05), (.01, 11.6)][::-1], 'any', None, 20, .9).tint(lambda x, y, z: np.tile((.72, .62, .46), (len(x), 1))), octring([(11.05, 11.05), (11.12, 11.25), (11.05, 11.5)], 'lac', IR, 30, .9)]
    for i in range(8):
        P = [octo(r, y)[i] for r, y in prof[1:]]; out.append(rodx([tuple(A_(p) + A_((0, .06, 0))) for p in P], .15, 'green2', (.22, .50, .41), 5)); a, b = A_(octo(11.0, 11.05)[i]), A_(octo(11.0, 11.05)[(i + 1) % 8]); n = 7
        for j in range(n): u0, u1 = a + (b - a) * j / n, a + (b - a) * (j + 1) / n; W = [tuple(u0 + (u1 - u0) * t + A_((0, -.72 * sin(PI * t) ** .7 - .02, 0))) for t in np.linspace(0, 1, 6)]; V = [tuple(u0), tuple(u1)] + W[1:-1]; nm = (a + b) / 2; F = [[0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 1]]; q = smooth_part(V, F, 'lac', 20); q = q if (q.N[:, 0] @ nm).sum() > 0 else smooth_part(V, [f[::-1] for f in F], 'lac', 20); out.append(lit(col(q, (.72, .10, .13) if j % 2 else IR), .95))
        out += bulbs([a + (b - a) * (t + .5) / 5 + A_((0, .52, 0)) + nm / np.linalg.norm(nm) * .16 for t in range(5)], .17)
    f = Field((-9.6, 9.6), (11.6, 18.3), (-9.6, 9.6), .2); a = np.arctan2(f.Z, f.X); ap = np.hypot(f.X, f.Z) * np.cos((a % (PI / 4)) - PI / 8) / cos(PI / 8); ys = np.interp(ap, [q[0] for q in prof[1:]][::-1], [q[1] for q in prof[1:]][::-1]); lim = 7.9 + .55 * np.sin(a * 3 + .5) + .35 * np.sin(a * 7) + .2 * np.sin(a * 13 + 1); th = .52 + .16 * wob(f.X, f.Y * 0, f.Z, .9)
    out.append(snowy(solid(f, np.maximum(smax((f.Y - ys - th) * .75, (ap - lim) * .8, .5), (ys - .05 - f.Y) * .75), 'snow', 1500, sym=False, longest=2.4, hard=60), .85))
    out += [lathe([(17.2, 1.55), (17.8, 1.35), (18.0, 1.5), (18.2, 1.1), (18.5, .5), (18.9, .35), (19.0, .55), (19.2, .3)], 'gilt', 14, 'y'), rodx([(-.25, 19.2, 0), (-.95, 19.8, 0), (-1.0, 20.6, 0), (-.65, 21.3, 0), (-.95, 21.8, 0)], .14, 'gilt', None, 6), rodx([(.25, 19.2, 0), (.95, 19.8, 0), (1.0, 20.6, 0), (.65, 21.3, 0), (.95, 21.8, 0)], .14, 'gilt', None, 6), rodx([(-.75, 21.1, 0), (.75, 21.1, 0)], .10, 'gilt', None, 5)] + [rodx([(x, 19.5, 0), (x, 21.1, 0)], .045, 'gilt', None, 4) for x in (-.3, 0, .3)]
    # the band: tuba, trumpet, drum
    for kind, x, z, s in ((0, -4.3, 4.6, 1.), (1, 0, 5.4, 1.), (2, 4.3, 4.6, 1.)): out += [lit(p.moved(rot('y', -.07 * x) * s, (x, 2.05, z)), getattr(p, 'lit', .4)) for p in bandman(kind)]
    for x in (-2.2, 2.2): out += [rodx([(x, 2.05, 6.6), (x, 4.6, 6.6)], .07, 'ironk', None, 4), R((x, 5.0, 6.62), (1.4, 1.0, .07), .02, 'ironk', None, .9, rot('x', .35)), R((x, 5.02, 6.56), (1.15, .82, .05), .02, 'any', (.96, .95, .90), 1, rot('x', .35))]
    return out
def skull(c, r=.62, hat=None, hatc=RED, look=0.):      # friendly head facing +X, with ears, eyes, nose, cheeks, smile
    x, y, z = c; T = lambda p, l=.7: lit(p.moved(rot('y', look), c), l); out = [T(ball((0, 0, 0), r, 'skinx', 14, 9), .9), T(ball((r * 1.0, -.04 * r, 0), r * .17, 'skinx', 6, 4)), T(tube([(r * .84, -r * .36, -r * .30), (r * .94, -r * .45, 0), (r * .84, -r * .36, r * .30)], r * .06, 'cope', 4))]
    for s in (-1, 1): out += [T(ball((r * .87, r * .20, s * r * .32), r * .12, 'inkeye', 7, 5), .9), T(col(ball((r * .78, -r * .20, s * r * .52), r * .17, 'skinx', 6, 4, (.5, .8, 1)), (.95, .48, .40))), T(ball((0, 0, s * r * .97), r * .20, 'skinx', 6, 4, (1, 1.2, .6)))]
    return out
def cap_(c, r, mat, k, pom=(.96, .95, .92), M=np.eye(3)):      # knitted hat with a turned-up brim and a bobble
    P = [lathe([(.16 * r, 1.06 * r), (.55 * r, 1.04 * r), (.95 * r, .78 * r), (1.22 * r, .36 * r), (1.28 * r, 0)], mat, 16, 'y', angle=60).tint(lambda x, y, z: np.outer(.88 + .16 * (np.sin(np.arctan2(z, x) * 16) > 0), k)), lathe([(.02 * r, 1.05 * r), (.08 * r, 1.20 * r), (.38 * r, 1.20 * r), (.46 * r, 1.05 * r)], 'fluff', 16, 'y', angle=60), ball((0, 1.45 * r, 0), .34 * r, 'fluff', 9, 6)]; P[1], P[2] = col(P[1], pom), col(P[2], pom); return [lit(p.moved(M, c), .75) for p in P]
def bandman(kind):      # 5.6 high, faces +Z; navy greatcoat, red scarf, peaked cap
    NAVY = (.10, .15, .32); o = [col(tube([(0, .9, s * .34), (.02, .25, s * .36)], .27, 'wool2', 7), (.07, .09, .18)) for s in (-1, 1)] + [ball((.16, .16, s * .37), .28, 'bootx', 8, 5, (1.4, .7, .85)) for s in (-1, 1)]
    o += [col(lathe([(.62, .0), (.62, .86), (.8, .90), (1.9, .72), (2.9, .74), (3.35, .56), (3.55, .30), (3.6, 0)], 'wool2', 16, 'y', angle=45), NAVY), col(lathe([(1.72, .78), (1.76, .81), (1.98, .80), (2.02, .75)], 'any', 16, 'y'), (.85, .72, .30)), col(tube([(.46 * cos(t), 3.55 + .05 * sin(2 * t), .46 * sin(t)) for t in np.linspace(0, TAU, 13)[:-1]], .17, 'wool2', 6, True), (.78, .08, .12)), col(rbox((.62, 3.05, -.22), (.12, .95, .28), .05, 'wool2', M=rot('z', .10)), (.78, .08, .12))]
    o += [lit(ball((.79, y, .22), .06, 'gilt', 6, 4), 1) for y in (1.4, 2.35, 2.8)] + skull((.04, 4.25, 0)) + [col(lathe([(4.52, .60), (4.62, .66), (4.95, .72), (5.12, .70), (5.18, 0)], 'wool2', 16, 'y', angle=40), NAVY), col(lathe([(4.56, .655), (4.76, .69)], 'any', 16, 'y'), (.78, .08, .12)), col(ball((.52, 4.55, 0), 1, 'lac', 12, 3, (.42, .06, .52)), (.04, .04, .05)), lit(ball((.72, 4.82, 0), .10, 'gilt', 6, 4), 1)]
    arm = lambda P, s: [col(tube([(0, 3.2, s * .62)] + P, [.26, .22, .18], 'wool2', 7), NAVY), col(ball(P[-1], .20, 'fluff', 7, 5), (.95, .94, .90))]
    if kind == 0:      # tuba
        o += arm([(.55, 2.6, -.95), (1.05, 2.5, -.45)], -1) + arm([(.6, 2.5, .95), (1.1, 2.9, .55)], 1) + [lit(lathe([(2.0, .20), (3.2, .28), (4.0, .46), (4.6, .82), (4.95, 1.30), (5.02, 1.36), (5.02, 1.28), (4.6, .72), (4.0, .30), (3.8, 0)], 'brassy2', 18, 'y', (1.15, 0, .55), angle=45), .85)] + [lit(p, .85) for p in (tube([(1.15, 2.1, .55), (1.15, 1.55, .35), (1.15, 1.35, -.1), (1.15, 1.6, -.5), (1.15, 2.3, -.6), (1.15, 3.1, -.45), (1.15, 3.4, -.05), (1.12, 3.2, .3)], .20, 'brassy2', 8, round_=.3), tube([(1.3, 1.9, .3), (1.3, 1.7, -.05), (1.3, 1.95, -.35), (1.3, 2.7, -.35), (1.3, 2.95, 0), (1.3, 2.6, .25)], .10, 'brassy2', 6, True), tube([(1.0, 3.35, -.2), (.95, 3.85, -.1), (.74, 4.02, 0)], .07, 'brassy2', 5), ball((.70, 4.03, 0), .11, 'silver', 7, 4))] + [lit(disc(.10, .6, 'silver', 7, 'y', (1.38, 2.55, z)), .9) for z in (-.12, .06, .24)]
    if kind == 1:      # trumpet
        o += arm([(.75, 2.85, -.72), (1.25, 3.75, -.22)], -1) + arm([(.75, 2.85, .72), (1.45, 3.65, .20)], 1) + [lit(lathe([(.72, 0), (.72, .11), (.80, .05), (2.2, .07), (2.6, .13), (2.9, .30), (3.05, .56), (3.08, .60), (3.06, .52), (2.7, .1), (2.6, 0)], 'brassy2', 14, 'x', (0, 4.02, 0), angle=45), .95), lit(tube([(1.1, 3.92, .02), (2.1, 3.92, .02), (2.25, 3.78, .02), (2.1, 3.62, .02), (1.2, 3.62, .02), (1.05, 3.76, .02)], .06, 'brassy2', 5, True), .95)] + [lit(disc(.07, .62, 'silver', 6, 'y', (x, 3.92, 0)), .95) for x in (1.45, 1.62, 1.79)]
    if kind == 2:      # drum
        o += arm([(.55, 2.7, -.98), (1.0, 2.65, -.5)], -1) + arm([(.55, 2.9, .98), (1.0, 3.05, .55)], 1) + [lit(p.moved(rot('z', -.18), (1.35, 1.85, 0)), .8) for p in (col(lathe([(-.62, 0), (-.62, .98), (.62, .98)], 'lac', 22, 'y'), (.76, .09, .13)), col(lathe([(.60, 1.03), (.78, 1.03), (.78, .92), (.70, .90)], 'lac', 22, 'y'), (.96, .94, .88)), col(lathe([(-.74, .92), (-.74, 1.03), (-.56, 1.03)], 'lac', 22, 'y'), (.96, .94, .88)), col(lathe([(.72, .93), (.73, 0)], 'any', 22, 'y'), (.95, .92, .84)))]
        o += [lit(tube([(1.35 + .99 * cos(k * TAU / 16), 1.85 + (.55 if k % 2 else -.55) - .18 * cos(k * TAU / 16), .99 * sin(k * TAU / 16)) for k in range(16)], .035, 'lace', 4, True), .9)] + [lit(tube([(1.0, 2.62, -.5), (1.75, 2.62, -.15)], .05, 'stickx', 4), .9), lit(tube([(1.0, 3.05, .55), (1.75, 3.35, .25)], .05, 'stickx', 4), .9), lit(ball((1.80, 2.62, -.13), .09, 'stickx', 6, 4), .9), lit(ball((1.80, 3.37, .23), .09, 'stickx', 6, 4), .9)]
    M = rot('y', -PI / 2); return [lit(p.moved(M), getattr(p, 'lit', .55) or .55) for p in o]


# ------------------------------------------------------------------ pirate ship of the playground: bow +X, x -17 to 19, deck at 4.6, on the ground; masts at -1.5 and 8.2; slide at (-12.8, +4.6 to +14)
PL = ([-17, -10, 0, 8, 14, 17.2, 19], [3.7, 4.45, 4.75, 4.3, 2.75, 1.25, .12]); hb = lambda x: float(np.interp(x, np.linspace(-17, 19, 60), np.convolve(np.pad(np.interp(np.linspace(-17, 19, 60), *PL), 2, 'edge'), np.ones(5) / 5, 'valid'))); shr = lambda x: 5.9 + .0058 * (x - 1) ** 2
def hp(x, y, d=0.): k = .80 + .20 * min(1, max(0, y / 5.2)) ** .6; u = max(0, (x - 10) / 9); return A_((x - 1.7 * u ** 2 * max(0, 1 - y / 6.5), y, hb(x) * k + d))
def wallp(x0, x1, ya, yb, m, n, base, mat='woodp', gapd=.10):
    xs, out = np.linspace(x0, x1, n), []; rg = np.random.default_rng(int(abs(x0 * 7 + m)))
    for s in (-1, 1):
        for j in range(m): out.append(col(face([[tuple(hp(x, ya(x) + (yb(x) - ya(x)) * (j + e) / m, q) * (1, 1, s)) for x in xs] for e, q in ((0., -gapd), (.09, 0), (.91, 0), (1., -gapd))], mat, 30, (0, 0, s), .75), A_(base) * (1 + .09 * (-1) ** j) * rg.uniform(.93, 1.07)))
    return out
def alongs(f, r, x0, x1, n, mat, k, d=.05): return [rodx([tuple(hp(x, f(x), d) * (1, 1, s)) for x in np.linspace(x0, x1, n)], r, mat, k, 6) for s in (-1, 1)]
def planks(x0, x1, y, w, k, n=9): return [R(((x0 + x1) / 2, y, z), (x1 - x0, .16, 2 * w / n - .05), .03, 'woodp', A_(k) * (1 + .10 * ((i * 3) % 4 - 1.5) / 1.5), .8) for i, z in enumerate((np.arange(n) + .5) / n * 2 * w - w)]
def furled(x, y, w, seed):      # yard with a rolled-up sail, tied, snow on top
    f = Field((-1.3, 1.3), (-1.5, 1.2), (-w / 2, w / 2), .13); r = .74 + .10 * np.sin(f.Z * 2.6 + seed) + .07 * np.sin(f.Z * 5.3 + seed) - .22 * np.exp(-((np.abs(f.Z) - w * .28) / .22) ** 2) - .22 * np.exp(-(f.Z / .22) ** 2); r = r * np.sqrt(np.clip(1.05 - (np.abs(f.Z) / (w / 2)) ** 6, 0, 1)); d = (np.hypot(f.X, f.Y * .86) - r) + .035 * np.sin(np.arctan2(f.Y, f.X) * 7 + f.Z)
    o = [col(tube([(-.0, .62, -w / 2 - .9), (0, .62, 0), (0, .62, w / 2 + .9)], [.18, .32, .18], 'woodp', 8), (.44, .27, .15)), lit(solid(f, d, 'sail', 620, sym=False, longest=1.4, hard=60).tint(lambda x, y_, z: mix((.74, .68, .56), (.97, .93, .84), step(-.6, .5, y_ + .15 * np.sin(z * 5)))), .7)] + [rodx([(.80 * cos(t), .80 * sin(t) * 1.05 + .06, z) for t in np.linspace(0, TAU, 11)[:-1]], .10, 'ropek', (.50, .36, .20), 5, closed=True) for z in (-w * .28, 0, w * .28)]
    o += [snowy(ball((0, .82, z), 1, 'snow', 9, 4, (.36, .26, a), 0), .85) for z, a in ((-w * .40, w * .10), (-w * .14, w * .12), (w * .15, w * .12), (w * .42, w * .09))]; return [lit(p.moved(t=(x, y, 0)), getattr(p, 'lit', .7)) for p in o]
def ship():
    H1, H2, DK, DE = (.56, .36, .20), (.64, .43, .25), (.36, .21, .12), (.76, .58, .37); out = wallp(-17, 18.8, lambda x: .15, shr, 7, 15, H1) + wallp(-17, -8.5, shr, lambda x: 8.3 + .012 * max(0, -8.5 - x) ** 1.5, 2, 6, H2)
    out += alongs(shr, .30, -8.4, 18.6, 15, 'woodp', DK) + alongs(lambda x: 3.55 + .0045 * (x - 1) ** 2, .22, -17, 18.4, 15, 'woodp', DK) + alongs(lambda x: 8.4 + .012 * max(0, -8.5 - x) ** 1.5, .26, -17, -8.4, 6, 'woodp', DK) + alongs(lambda x: .35, .34, -17, 16.6, 12, 'woodp', DK)
    out += [lit(col(tube([(16.2, .2, 0), (17.6, 2.0, 0), (18.7, 4.6, 0), (19.1, 7.6, 0), (19.0, 8.4, 0)], [.42, .42, .40, .34, .30], 'woodp', 8), DK), .75), ball((19.0, 8.7, 0), .52, 'gilt', 10, 7)]
    # inner side of the bulwark, waist deck, snow blown against it
    for s in (-1, 1): out.append(col(face([[tuple(hp(x, y, -.28) * (1, 1, s)) for x in np.linspace(-8.5, 17.4, 10)] for y in (4.5, 6.2)], 'woodp', 30, (0, 0, -s), .8), H2))
    for i, z in enumerate(np.arange(-4.2, 4.21, .7)):
        X = [x for x in np.linspace(-8.6, 17.5, 60) if hb(x) - .25 > abs(z) + .2]
        if len(X) > 2: out.append(R(((X[0] + X[-1]) / 2, 4.55, z), (X[-1] - X[0], .16, .65), .03, 'woodp', A_(DE) * (1 + .09 * ((i * 3) % 4 - 1.5) / 1.5), .8))
    out += [snowy(ball((x, 4.62, z), 1, 'snow', 12, 4, (a, .42, b), 0), .8) for x, z, a, b in ((-3.6, -3.0, 3.2, 1.2), (4.4, -3.1, 3.0, 1.0), (13.6, .2, 2.2, 1.5), (2.4, 3.3, 2.0, .8), (-6.8, 3.0, 1.2, 1.2))] + [snowy(rbox(tuple(hp(x, shr(x), 0) * (1, 1, s) + A_((0, .30, 0))), (l, .22, .46), .10, 'snow', 1, rot('y', s * math.atan2(hb(x + .5) - hb(x - .5), 1) * -1)), .85) for x, l, s in ((-5.5, 4.4, 1), (.5, 4.8, 1), (6.2, 3.6, 1), (-3, 5, -1), (4.5, 5, -1), (11.6, 3.2, 1), (11.6, 3.2, -1))]
    # stern castle: planked front, door, lit windows aft, deck, rail, wheel, lantern
    yc = 8.05; out += [R((-8.55, 6.35, (i + .5) / 8 * 8.0 - 4.0), (.24, 3.5, .95), .04, 'woodu', A_(H2) * (1 + .08 * (-1) ** i), .8) for i in range(8)] + [R((-8.38, 5.95, 0), (.18, 2.5, 1.7), .05, 'woodu', DK, .9), lit(ball((-8.25, 5.8, .5), .12, 'gilt', 6, 4), 1)] + planks(-17.0, -8.3, yc, 4.0, DE, 8)
    T_ = [[(-17.05 - .10 * j, y, q * (hb(-17) * (.82 + .045 * j))) for q in np.linspace(-1, 1, 7)] for j, y in enumerate((.15, 2.2, 4.2, 6.2, 8.4))]; out.append(col(face(T_, 'woodp', 30, (-1, 0, 0), .75), A_(H1) * .95))
    for z in (-2.2, 0, 2.2): out += [R((-17.52, 6.4, z), (.16, 1.9, 1.5), .04, 'woodu', DK, .95), B((-17.62, 6.4, z), (.06, 1.5, 1.1), 'glow', None, ('+x',), 1), B((-17.67, 6.4, z), (.05, 1.5, .10), 'woodu', DK, ('+x',), 1), B((-17.67, 6.4, z), (.05, .10, 1.1), 'woodu', DK, ('+x',), 1)]
    rl = [(-8.7, 3.9), (-12.0, 4.1), (-16.8, 3.7)]
    for s in (-1, 1): out += [rodx([(x, yc + 1.75, s * z) for x, z in rl if s < 0 or x > -11.4 or x < -14.3], .18, 'woodp', DK, 6)] if s < 0 else [rodx([(-8.7, yc + 1.75, 3.9), (-11.2, yc + 1.75, 4.05)], .18, 'woodp', DK, 6), rodx([(-14.4, yc + 1.75, 3.95), (-16.8, yc + 1.75, 3.7)], .18, 'woodp', DK, 6)]; out += [lit(col(lathe([(0, .17), (.3, .17), (.45, .10), (.85, .20), (1.3, .10), (1.65, .15)], 'woodu', 7, 'y', (x, yc + .05, s * z)), H2), .85) for x, z in ((-8.7, 3.9), (-9.95, 3.98), (-11.2, 4.05), (-14.4, 3.95), (-15.6, 3.85), (-16.8, 3.7)) + (((-12.8, 4.05),) if s < 0 else ())]
    out += [rodx([(-16.8, yc + 1.75, -3.7), (-16.8, yc + 1.75, 3.7)], .18, 'woodp', DK, 6)] + [lit(col(lathe([(0, .17), (.3, .17), (.45, .10), (.85, .20), (1.3, .10), (1.65, .15)], 'woodu', 7, 'y', (-16.8, yc + .05, z)), H2), .85) for z in (-2.2, -.7, .7, 2.2)] + [snowb((-16.8, yc + 1.98, 0), (.34, .20, 6.6)), snowb((-14.0, yc + 2.0, -3.95), (4.6, .18, .34)), lit(pillow(3.6, 6.6, .42, 4, 200).moved(t=(-14.9, yc + .06, 0)), .85)]
    W = [col(tube([(1.0 * cos(a), 1.0 * sin(a), 0) for a in np.arange(16) / 16 * TAU], .13, 'woodp', 6, True), (.62, .38, .20)), disc(.26, .34, 'gilt', 10, 'z')] + [col(tube([(1.42 * cos(a), 1.42 * sin(a), 0), (-1.42 * cos(a), -1.42 * sin(a), 0)], .075, 'woodp', 5), (.62, .38, .20)) for a in np.arange(4) / 4 * PI]; out += [lit(p.moved(rot('y', PI / 2), (-9.9, yc + 1.75, 0)), .9) for p in W] + [R((-10.3, yc + .95, 0), (.5, 1.9, .7), .08, 'woodu', DK, .85)]
    out += [rodx([(-16.9, yc + 1.6, 0), (-17.6, yc + 2.6, 0), (-17.7, yc + 3.0, 0)], .12, 'ironk', None, 6), lit(lathe([(yc + 3.0, .32), (yc + 3.1, .44), (yc + 4.1, .50), (yc + 4.15, .3)], 'glow', 8, 'y', (-17.7, 0, 0)), 1), lit(lathe([(yc + 4.1, .62), (yc + 4.5, .22), (yc + 4.8, .06), (yc + 4.85, 0)], 'ironk', 8, 'y', (-17.7, 0, 0)), .9)]
    # forecastle, bowsprit
    out += [col(tube([(12.0, 6.4, 0), (19.0, 8.9, 0), (26.0, 11.6, 0)], [.52, .46, .22], 'woodp', 9), (.44, .27, .15)), rodx([(26.0, 11.6, 0), (8.2, 20.6, 0)], .07, 'ropek', None, 4), rodx([(19.0, 8.8, 0), (8.2, 14.6, 0)], .07, 'ropek', None, 4)]
    # masts with furled sails, crow's nest, flags, rope ladders
    for x, h, w, sd in ((-1.5, 27.8, 12, 1.), (8.2, 22.4, 9.4, 2.)):
        out += [col(tube([(x, 4.5, 0), (x, h, 0)], [.62, .36], 'woodu', 11), (.50, .31, .17))] + [lit(col(lathe([(y, .64), (y + .5, .62)], 'any', 11, 'y', (x, 0, 0)), (.30, .20, .13)), .9) for y in (5.8, 11.0, h * .68)] + furled(x + .75, h - 5.0, w, sd)
        for s in (-1, 1):
            f = [hp(x + d, shr(x) + .2, .15) * (1, 1, s) for d in (-1.5, 0, 1.5)]; g = A_((x, h - 6.6, s * .4)); out += [rodx([tuple(p), tuple(p * .12 + g * .88)], .085, 'ropek', (.46, .33, .20), 4) for p in f]
            for k in np.linspace(.07, .74, 9): a, b = f[0] + (g - f[0]) * k, f[2] + (g - f[2]) * k; out.append(rodx([tuple(a), tuple(b)], .10, 'woodp', (.58, .40, .24), 5))
    out += [lit(lathe([(23.6, .5), (23.7, 1.5), (23.85, 1.6), (25.3, 1.95), (25.4, 2.05), (25.55, 2.05), (25.55, 1.8), (23.95, 1.45), (23.9, 0)], 'woodu', 16, 'y', (-1.5, 0, 0), 30).tint(lambda x, y, z: np.outer(.82 + .30 * (np.sin(np.arctan2(z, x) * 8) > 0), (.60, .40, .23))), .8), snowy(lathe([(25.5, 2.1), (25.72, 2.0), (25.75, 1.85), (25.5, 1.75)], 'snow', 14, 'y', (-1.5, 0, 0), a0=.5, a1=4.4), .9)]
    fl = lambda u, v, L, D, x, y: (x + L * u, y - D * v + .25 * sin(u * 4), .42 * sin(u * 5.2 + v * .6) * (.25 + u)); out += two([[fl(u, v, 5.0, 3.3, -1.2, 31.6) for u in np.linspace(0, 1, 11)] for v in np.linspace(0, 1, 5)], 'any', (.075, .07, .08), (0, 0, .03), 60) + [rodx([(-1.5, 27.5, 0), (-1.5, 32.2, 0)], [.24, .14], 'woodu', (.50, .31, .17), 6, .9), lit(ball((-1.5, 32.3, 0), .26, 'gilt', 7, 5), 1)] + two([[fl(u, v * (1 - u * .85) + .42 * u, 4.2, 1.8, 8.4, 25.2) for u in np.linspace(0, 1, 9)] for v in np.linspace(0, 1, 4)], 'any', (.80, .11, .14), (0, 0, .03), 60) + [rodx([(8.2, 22.2, 0), (8.2, 25.6, 0)], [.22, .12], 'woodu', (.50, .31, .17), 6, .9)]
    zf = lambda x: .42 * np.sin((x + 1.2) / 5.0 * 5.2 + .3) * (.25 + (x + 1.2) / 5.0); C_ = (.96, .95, .90); G = lambda p: grid(p, .8); J = [col(disc(.80, .05, 'any', 18, 'z', (0, .30, 0)), C_), col(G(rbox((0, -.42, 0), (.84, .5, .05), .02, 'any')), C_)] + [col(disc(.22, .07, 'any', 9, 'z', (s * .32, .26, .01)), (.07, .07, .08)) for s in (-1, 1)] + [col(G(rbox((0, -.98, 0), (2.6, .24, .05), .02, 'any', M=rot('z', s * .42))), C_) for s in (-1, 1)]
    for q in (1, -1):      # the skull follows the folds of the flag, on both sides
        for p in J: V = p.V @ np.diag((1., 1., q)) + A_((1.25, 30.2, 0)); V[:, 2] += zf(V[:, 0]) + q * .10; k = smooth_part(V, p.F if q > 0 else p.F[:, ::-1], 'any', 40); k.C = p.C if q > 0 else p.C[:, ::-1]; out.append(lit(k, 1)) if len(k.F) == len(p.F) else out.append(lit(col(k, tuple(p.C.reshape(-1, 3)[0])), 1))
    # yellow slide, climbing ramp with rungs, portholes, ship's wheel, crates
    n = 12; ang = np.linspace(-1.15, 1.15, 7); S = lambda t: (0, 8.15 - 7.7 * (t - .10 * sin(PI * 2 * t)), 4.1 + 10.0 * t); P = [[(-12.8 + 1.35 * sin(a) * 1.0, S(t)[1] + 1.1 * (1 - cos(a)) + .15, S(t)[2]) for a in ang] for t in np.linspace(0, 1, n)]; Y = (.98, .74, .10); out += [lit(q, .9) for q in two(P, 'lac', Y, (0, .05, 0), 60)] + [rodx([P[i][j] for i in range(n)], .16, 'lac', (.93, .56, .06), 6) for j in (0, 6)] + [rodx([(-12.8 + s * 1.05, 0, z), (-12.8 + s * 1.05, y, z)], .13, 'ironk', None, 5) for s in (-1, 1) for y, z in ((3.9, 9.6),)] + [snowy(ball((-12.8, .0, 14.6), 1, 'snow', 12, 4, (2.0, .6, 1.3), 0), .8), rodx([(-14.1, yc + .1, 4.0), (-14.1, yc + 2.6, 4.1), (-11.5, yc + 2.6, 4.1), (-11.5, yc + .1, 4.0)], .14, 'lac', (.80, .11, .14), 6, round_=.5)]
    Q = lambda t: (3.0, 6.2 * (1 - t) + .05, -4.7 - 6.4 * t); out += [rodx([(3 + s * 1.6, Q(t)[1], Q(t)[2]) for t in (0, 1)], .20, 'woodp', DK, 6) for s in (-1, 1)] + [rodx([(1.3, Q(t)[1], Q(t)[2]), (4.7, Q(t)[1], Q(t)[2])], .15, 'woodp', H2, 6) for t in np.linspace(.08, .94, 9)]
    for x in (-13.5, -6.2, -1, 4.2, 9.4):
        for s in (-1, 1):
            c = hp(x, 2.3) * (1, 1, s); a = math.atan2(hb(x + .4) - hb(x - .4), .8); o = [lathe([(-.1, .62), (.12, .82), (.24, .80), (.26, .62), (.14, .56)], 'gilt', 14, 'z'), lit(col(lathe([(.10, .58), (.17, 0)], 'glow', 12, 'z'), (.96, .56, .20)), 1)]; out += [lit(p.moved(rot('y', -a if s > 0 else PI + a), tuple(c)), .9) for p in o]
    out += [R((6.2, 5.35, 2.4), (1.5, 1.4, 1.5), .08, 'woodp', (.66, .46, .28), .85, rot('y', .3)), snowb((6.2, 6.12, 2.4), (1.4, .26, 1.4), .85, rot('y', .3)), lit(lathe([(4.6, .62), (5.0, .78), (5.6, .82), (6.2, .76), (6.5, .62), (6.52, 0)], 'woodu', 12, 'y', (4.0, 0, -2.4)).tint(lambda x, y, z: np.outer(.86 + .22 * (np.sin(np.arctan2(z + 2.4, x - 4) * 9) > 0), (.58, .38, .22))), .8)] + [lit(col(lathe([(y, .82), (y + .16, .83)], 'any', 12, 'y', (4.0, 0, -2.4)), (.16, .16, .18)), .95) for y in (5.05, 5.95)]
    return out


# ------------------------------------------------------------------ the giant heart over the lane: posts at x = -10.5 and 10.5, tip at y = 5, 23 high; front +Z. The bulbs come from the game
def heartpt(a, k=1., z=0.): hx, hy = 16 * sin(a) ** 3, 13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a); return (hx / 16 * 10.71 * k, 15.5 + (hy * k + 1.5 * (1 - k)) * .62, z)
def heart():
    n = 72; t = np.arange(n) / n * TAU; RD = (.78, .06, .13); out = [lit(col(tube([heartpt(a, 1., z) for a in t], .27, 'lac', 7, True), RD), .8) for z in (-.62, .62)] + [lit(col(tube([heartpt(a, .86, 0) for a in t], .22, 'lac', 6, True), RD), .8)]
    for i in range(0, n, 2): a, b = t[i], t[(i + 1) % n]; out += [rodx([heartpt(a, 1., .62), heartpt(b, .86, 0), heartpt(a, 1., -.62)], .085, 'lac', (.92, .30, .34), 4, caps=False), rodx([heartpt(a, 1., .62), heartpt(b, 1., -.62)], .075, 'lac', (.92, .30, .34), 4, caps=False)]
    for s in (-1, 1):
        X = s * 10.5; out += [lit(col(lathe([(0, 1.25), (.15, 1.35), (1.1, 1.30), (1.25, 1.15), (1.25, 0)], 'stonew', 18, 'y', (X, 0, 0)), (.72, .70, .67)), .8), snowy(ball((X, 1.2, 0), 1, 'snow', 14, 4, (1.15, .42, 1.15), 0), .8), lit(col(lathe([(1.0, .55), (9, .50), (17.2, .46), (17.5, .3), (17.55, 0)], 'lac', 12, 'y', (X, 0, 0)), RD), .8)]
        out += [lit(col(tube([(X + .50 * cos(k * .55 + q), 1.6 + k * 14.9 / 110, .50 * sin(k * .55 + q)) for k in range(111)], .16, 'lac', 5, caps=False), (.97, .95, .92)), .9) for q in (0,)] + [lit(lathe([(y, .66), (y + .5, .66)], 'gilt', 12, 'y', (X, 0, 0)), .9) for y in (1.5, 16.6)]
        out += [rodx([(X, 14.4, 0), (s * 7.75, 14.4, 0)], .15, 'lac', RD, 6), rodx([(X, 11.2, 0), (s * 5.55, 11.2, 0)], .15, 'lac', RD, 6), R((s * 10.55, 17.4, 0), (.5, .5, 1.7), .1, 'gilt', None, .9)]
    return out + [snowy(tube([(heartpt(a)[0], heartpt(a)[1] + .30, 0) for a in np.linspace(m - .42, m + .42, 9)], [.05, .26, .30, .33, .34, .33, .28, .22, .05], 'snow', 8).moved(np.diag((1., 1., 2.7))), .85) for m in (.80, TAU - .80)]


# ------------------------------------------------------------------ the ice resurfacer: drives +X, 8.4 long, 4.6 wide; the amber beacon sits at (0, 6.9, 0)
def resurfacer():
    BL_, WH = (.10, .34, .78), (.96, .96, .95); f = Field((-4.1, 4.3), (.6, 3.3), (-2.3, 2.3), .10)
    core = np.sqrt(np.maximum(np.abs(f.X - .26) - 3.5, 0) ** 2 + np.maximum(np.abs(f.Y - 1.98) - .75, 0) ** 2 + np.maximum(np.abs(f.Z) - 1.82, 0) ** 2) - .36
    for x in (-2.35, 2.55): core = smax(core, 1.34 - np.hypot(f.X - x, f.Y - 1.05), .06)
    body = solid(f, core, 'lac', 1300, longest=2.6); out = [lit(col(body, BL_), .7), lit(col(rbox((.2, 1.5, 0), (7.2, 1.2, 3.0), .1, 'any'), (.05, .05, .055)), .8)]
    for x in (-2.35, 2.55):
        for s in (-1, 1):
            z = s * 1.72; T = [lathe([(-.42, .55), (-.42, .92), (-.34, 1.05), (.34, 1.05), (.42, .92), (.42, .55)], 'tyre', 20, 'z', angle=40), col(lathe([(-.40, 0), (-.40, .56), (.36, .56), (.30, .50), (.26, .2), (.34, .18), (.36, 0)], 'lac', 16, 'z', angle=30), WH)] + [B((1.05 * cos(a), 1.05 * sin(a), 0), (.12, .10, .62), 'tyre', None, (), .8, rot('z', a)) for a in np.arange(16) / 16 * TAU] + [ball((.33 * cos(a), .33 * sin(a), .31), .05, 'steel', 5, 3) for a in np.arange(5) / 5 * TAU]
            out += [lit(p.moved(np.eye(3) if s > 0 else rot('y', PI), (x, 1.05, z)), .75) for p in T]
    # snow tank in front, open on top, heaped with shaved ice
    out += [lit(col(extr([(4.22, 3.05), (4.22, 4.5), (3.9, 5.35), (.55, 5.35), (.35, 3.05)], -2.12, 2.12, 'lac', WH), WH), .85)] + [R((2.2, 5.42, s * 2.06), (3.7, .22, .26), .08, 'lac', BL_, .9) for s in (-1, 1)] + [R((x, 5.42, 0), (.26, .22, 4.3), .08, 'lac', BL_, .9) for x in (.45, 4.0)] + [lit(col(bx((2.2, 5.37, 0), (3.3, .02, 3.9), 'any', skip=('-y',)), (.80, .87, .95)), 1)]
    g = Field((.5, 3.95), (5.2, 6.6), (-2.0, 2.0), .11); q = 5.36 + .78 * np.clip(1 - ((g.X - 2.2) / 1.75) ** 4, 0, 1) * np.clip(1 - (g.Z / 2.0) ** 4, 0, 1) + .16 * wob(g.X * 1.6, 0 * g.Y, g.Z * 1.6, 1.4) - .12; out.append(snowy(solid(g, np.maximum((g.Y - q) * .7, 5.30 - g.Y), 'snow', 420, sym=False, longest=1.4, hard=60), .85))
    out += [lit(block('KINNEKSWISS', 1.05, .05, 'lac', (.78, .08, .13), 3.3, res=1).moved(np.eye(3) if s > 0 else rot('y', PI), (2.3, 4.2, s * 2.12)), 1) for s in (-1, 1)] + [B((.3, 2.55, s * 2.20), (7.2, .22, .03), 'lac', WH, (), 1) for s in (-1, 1)]
    # headlights, bumper, front brush
    out += [q for s in (-1, 1) for q in (lit(lathe([(4.0, .42), (4.28, .46), (4.34, .40)], 'silver', 14, 'x', (0, 2.45, s * 1.45)), .9), lit(lathe([(4.30, .39), (4.40, .28), (4.44, 0)], 'glow', 12, 'x', (0, 2.45, s * 1.45)), 1))] + [R((4.18, 1.35, 0), (.34, .5, 4.2), .14, 'any', (.07, .07, .08), .85, seg=2)] + [B((4.16, 2.45, z), (.06, .5, .12), 'silver', None, (), 1) for z in np.linspace(-.8, .8, 6)]
    # the driver: seat, console, wheel
    out += [R((-1.9, 3.35, 0), (3.2, .3, 4.0), .08, 'any', (.10, .10, .11), .85), R((-2.6, 3.95, 0), (1.3, .5, 1.5), .16, 'any', (.08, .08, .09), .85, seg=2), R((-3.2, 4.65, 0), (.34, 1.5, 1.4), .14, 'any', (.08, .08, .09), .85, rot('z', .12), 2), R((-.35, 4.15, 0), (.7, 1.6, 1.7), .12, 'lac', BL_, .85), R((-.55, 5.0, 0), (.6, .12, 1.4), .04, 'any', (.07, .07, .08), .95, rot('z', .5))]
    M = rot('z', .75); out += [lit(p.moved(M, (-1.02, 5.05, 0)), .9) for p in (col(tube([(.52 * cos(a), 0, .52 * sin(a)) for a in np.arange(14) / 14 * TAU], .07, 'any', 5, True), (.06, .06, .07)), tube([(0, 0, 0), (.0, -.75, 0)], .07, 'silver', 5), tube([(-.5, 0, 0), (.5, 0, 0)], .045, 'silver', 4), disc(.14, .10, 'silver', 8, 'y'))]
    OR = (.96, .50, .08); D = [col(lathe([(4.15, 0), (4.15, .55), (4.6, .62), (5.4, .56), (5.75, .30), (5.8, 0)], 'wool2', 14, 'y', (-2.45, 0, 0), angle=50), OR), col(lathe([(4.85, .615), (5.02, .60)], 'any', 14, 'y', (-2.45, 0, 0)), (.93, .95, .60))] + [col(tube([(-2.4, 5.35, s * .5), (-1.85, 4.95, s * .72), (-1.30, 5.08, s * .42)], [.20, .18, .15], 'wool2', 7), OR) for s in (-1, 1)] + [col(ball((-1.22, 5.1, s * .42), .17, 'any', 7, 5), (.10, .10, .12)) for s in (-1, 1)] + [col(tube([(-2.4, 4.25, s * .3), (-1.6, 4.25, s * .36), (-1.45, 3.6, s * .36)], .24, 'wool2', 7, round_=.3), (.12, .15, .26)) for s in (-1, 1)]
    out += [lit(p, .8) for p in D] + skull((-2.4, 6.2, 0), .50) + cap_((-2.42, 6.30, 0), .50, 'wool2', A_((.76, .08, .12)))
    # beacon post, exhaust, conditioner behind with its towel, side brush, hydraulic arms
    out += [rodx([(.0, 5.3, 0), (0, 6.42, 0)], .10, 'ironk', None, 6), lit(lathe([(6.38, .62), (6.55, .62), (6.6, .5)], 'ironk', 12, 'y'), .9), rodx([(-3.35, 3.0, -1.7), (-3.35, 5.4, -1.7), (-3.65, 5.75, -1.7)], .15, 'silver', None, 7)]
    out += [R((-4.25, .62, 0), (1.5, .85, 4.9), .14, 'lac', WH, .8, seg=1), R((-4.25, 1.10, 0), (1.2, .16, 4.6), .05, 'silver', None, .9), R((-5.05, .28, 0), (.18, .46, 4.8), .06, 'any', (.10, .10, .11), .9), lit(face([[(-5.10, .40, z) for z in np.linspace(-2.35, 2.35, 13)], [(-5.28, .20, z) for z in np.linspace(-2.35, 2.35, 13)], [(-5.55, .10 + .03 * (k % 2), z) for k, z in enumerate(np.linspace(-2.35, 2.35, 13))]], 'matt', 40, (-.3, 1, 0), .9).tint(lambda x, y, z: np.tile((.20, .26, .36), (len(x), 1))), .9)] + [B((-4.96, .62, s * 1.2), (.04, .5, 1.6), 'any', c, ('+x',), 1) for s, c in ((-1, (.78, .08, .13)), (1, (.78, .08, .13)))]
    return out + [rodx([(-3.4, 2.1, s * 1.3), (-4.2, 1.15, s * 1.3)], .15, 'silver', None, 6) for s in (-1, 1)]


# ------------------------------------------------------------------ skaters, about 6 high, gliding towards +Z (built towards +X)
def skate(x, y, z, k, M=np.eye(3), s=1.):      # ice skate with its boot, sole at the origin
    P = [col(tube([(-.28, 1.0, 0), (-.27, .62, 0), (-.20, .36, 0), (.25, .27, 0), (.62, .24, 0)], [.27, .25, .27, .24, .20], 'leatherw', 8), k), col(rbox((.16, .06, 0), (1.12, .10, .36), .04, 'any'), (.10, .07, .06)), tube([(-.50, -.24, 0), (.70, -.24, 0), (.86, -.08, 0)], .055, 'silver', 5)] + [rbox((a, -.10, 0), (.12, .26, .08), .02, 'silver') for a in (-.28, .46)] + [lit(tube([(.02 + .11 * i, .56 - .075 * i, -.13), (.05 + .11 * i, .60 - .07 * i, .13)], .03, 'lace', 4), .9) for i in range(4)]; return [lit(p.moved(M * s, (x, y, z)), .75) for p in P]
def skater(kind):
    out = []; leg = lambda P, r, k: lit(col(tube(P, r, 'wool2', 8), k), .7)
    if kind == 0:      # girl in a red coat, one leg up behind, arms wide
        K = A_((.80, .09, .13)); out += [leg([(.05, 2.35, -.22), (.14, 1.7, -.20), (.03, 1.15, -.18)], [.30, .26, .24], (.16, .14, .22)), leg([(-.1, 2.35, .22), (-.95, 1.95, .34), (-1.75, 2.05, .40)], [.30, .25, .20], (.16, .14, .22))] + skate(.30, .33, -.18, (.97, .97, .96)) + skate(-2.56, 1.62, .42, (.97, .97, .96), rot('z', -1.4))
        f = Field((-1.7, 1.7), (1.4, 4.4), (-1.6, 1.6), .08); xx = f.X - .20 * (f.Y - 1.8) * .55; r = np.hypot(xx, f.Z * 1.02); a = np.arctan2(f.Z, xx); d = smax(r - np.interp(f.Y, [1.6, 1.95, 2.6, 3.3, 3.95, 4.2], [1.42, 1.16, .66, .66, .50, .28]) - .07 * np.sin(a * 8) * np.clip(2.5 - f.Y, 0, 1), np.maximum(1.62 - f.Y, f.Y - 4.15), .16); out += [lit(col(solid(f, d, 'wool2', 620, sym=False, longest=1., hard=60), K), .65)]
        out += [lit(col(tube([(1.36 * cos(t) - .03, 1.72 + .05 * sin(t * 3), 1.36 * sin(t)) for t in np.linspace(0, TAU, 21)[:-1]], .19, 'fluff', 6, True), (.96, .95, .92)), .75)] + [lit(col(tube([(.30, 3.75, s * .45), (.40, 3.55, s * 1.25), (.35, 3.75, s * 2.05)], [.27, .23, .19], 'wool2', 7), K), .75) for s in (-1, 1)] + [lit(col(tube([(.36 + .17 * cos(t), 3.72 + .17 * sin(t), s * 1.92) for t in np.linspace(0, TAU, 8)[:-1]], .10, 'fluff', 5, True), (.96, .95, .92)), .8) for s in (-1, 1)] + [lit(col(ball((.34, 3.80, s * 2.22), .22, 'wool2', 8, 5), (.95, .78, .25)), .9) for s in (-1, 1)]
        c = (.62, 4.85, 0); out += skull(c, .62) + cap_((.58, 4.95, 0), .62, 'wool2', A_((.95, .78, .25)), M=rot('z', -.12)) + [lit(col(tube([(.62 + .50 * cos(t), 4.24, .50 * sin(t)) for t in np.linspace(0, TAU, 13)[:-1]], .18, 'fluff', 6, True), (.95, .78, .25)), .8)] + [lit(col(tube([(.42, 4.75, s * .60), (.05, 4.5, s * .80), (-.35, 4.35, s * .90)], [.17, .15, .06], 'beardx', 6), (.60, .36, .14)), .8) for s in (-1, 1)]
    if kind == 1:      # boy bent forward, hands on his back, scarf flying
        K = A_((.12, .36, .78)); J = (.14, .17, .28); out += [leg([(-.35, 2.25, -.26), (.46, 1.75, -.24), (.02, 1.15, -.22)], [.36, .30, .25], J), leg([(-.45, 2.25, .26), (-1.05, 1.75, .62), (-1.76, 1.32, 1.08)], [.36, .30, .25], J)] + skate(.28, .33, -.22, (.10, .10, .12)) + skate(-1.90, .42, 1.05, (.10, .10, .12), rot('y', -.35) @ rot('z', -.42))
        out += [lit(col(tube([(-.75, 2.15, 0), (-.35, 2.65, 0), (.35, 3.30, 0), (.85, 3.75, 0), (1.0, 3.9, 0)], [.62, .74, .72, .52, .2], 'wool2', 14), K), .65), lit(col(tube([(-.70 + .50 * cos(t), 2.20 - .40 * cos(t), .64 * sin(t)) for t in np.linspace(0, TAU, 15)[:-1]], .13, 'any', 6, True), (.96, .95, .92)), .7)] + [lit(col(tube([(.62, 3.62, s * .52), (-.05, 3.35, s * 1.02), (-.62, 3.10, s * .32)], [.27, .23, .19], 'wool2', 7), K), .75) for s in (-1, 1)] + [lit(col(ball((-.70, 3.14, s * .14), .22, 'wool2', 8, 5), (.78, .09, .13)), .9) for s in (-1, 1)]
        out += skull((1.35, 4.35, 0), .62) + cap_((1.28, 4.45, 0), .62, 'wool2', A_((.78, .09, .13)), M=rot('z', -.16)) + [lit(col(tube([(1.05 + .50 * cos(t), 3.86 + .2 * cos(t) * -1, .50 * sin(t)) for t in np.linspace(0, TAU, 13)[:-1]], .19, 'wool2', 6, True), (.95, .78, .25)), .8)]
        for w, q in ((0, .30), (.35, .62)): out += [lit(col(tube([(.65 - 2.6 * u, 4.0 + .32 * sin(u * 5 + w) - w * .5, q - .45 + .22 * sin(u * 6 + w)) for u in np.linspace(0, 1, 8)], [.17, .19, .20, .20, .16], 'wool2', 6), (.95, .78, .25)), .85)]
    if kind == 2:      # small child in a green snowsuit, arms up for balance
        K = A_((.12, .52, .34)); out += [leg([(-.05, 1.95, s * .28), (.02 + .10 * s, 1.60, s * .50), (-.08 + .22 * s, 1.16, s * .62)], [.38, .32, .25], K * .9) for s in (-1, 1)] + skate(.42, .33, .62, (.95, .95, .94)) + skate(-.02, .33, -.62, (.95, .95, .94))
        f = Field((-1.1, 1.1), (1.2, 3.9), (-1.1, 1.1), .07); out += [lit(col(solid(f, smax(np.hypot((f.X - .08 * (f.Y - 1.6)) * 1.08, f.Z) - np.interp(f.Y, [1.3, 1.7, 2.4, 3.2, 3.7], [.62, .82, .86, .70, .36]) + .05 * np.exp(-((f.Y - 2.35) / .10) ** 2), np.maximum(1.35 - f.Y, f.Y - 3.65), .2), 'wool2', 460, sym=False, longest=1., hard=60), K), .65), lit(col(tube([(.20 + .80 * cos(t) - .10, 2.32, .84 * sin(t)) for t in np.linspace(0, TAU, 17)[:-1]], .08, 'any', 5, True), (.10, .12, .12)), .8), lit(col(rbox((.86, 2.9, 0), (.08, 1.0, .10), .03, 'any', M=rot('z', .10)), (.95, .93, .88)), .9)]
        out += [lit(col(tube([(.15, 3.25, s * .52), (.30, 3.15, s * 1.20), (.35, 3.75 + .25 * s, s * 1.80)], [.28, .25, .21], 'wool2', 7), K), .75) for s in (-1, 1)] + [lit(col(ball((.36, 3.98 + .25 * s, s * 1.92), .25, 'wool2', 8, 5), (.80, .09, .13)), .9) for s in (-1, 1)]
        out += skull((.32, 4.32, 0), .66) + cap_((.26, 4.42, 0), .66, 'fluff', A_((.96, .95, .92)), (.80, .09, .13), rot('z', .06)) + [lit(col(tube([(.27 + .50 * cos(t), 3.70, .50 * sin(t)) for t in np.linspace(0, TAU, 13)[:-1]], .20, 'wool2', 6, True), (.80, .09, .13)), .8), lit(col(tube([(-.1, 3.7, .35), (-.55, 3.55, .55), (-.95, 3.2, .55)], [.18, .18, .15], 'wool2', 6), (.80, .09, .13)), .8)]
    M = rot('y', -PI / 2); return [lit(p.moved(M), p.lit) for p in out]      # towards +Z, as the game turns them


# ------------------------------------------------------------------ penguin skating aid: faces +Z, 1.7 in radius, 5.4 high, two handles, on a sledge
def penguin():
    BK, OR = (.075, .085, .11), (.98, .56, .08); f = Field((-1.7, 1.7), (.2, 5.3), (-1.75, 1.75), .09); Y = f.Y; r = np.interp(Y, np.linspace(.2, 5.2, 26), np.interp(np.linspace(.2, 5.2, 26), [.2, .6, 1.4, 2.4, 3.2, 3.7, 4.3, 4.8, 5.05], [1.0, 1.35, 1.52, 1.38, 1.08, 1.02, 1.04, .72, .2])); d = (np.hypot(f.X, f.Z) - r) * .8; d = smax(d, np.maximum(.35 - Y, Y - 5.05), .3); b = solid(f, d, 'lac', 700, longest=1.1)
    out = [lit(col(b, BK), .7)]; g = Field((.2, 1.8), (.5, 5.1), (-1.5, 1.5), .08); rg = np.interp(g.Y, np.linspace(.2, 5.2, 26), np.interp(np.linspace(.2, 5.2, 26), [.2, .6, 1.4, 2.4, 3.2, 3.7, 4.3, 4.8, 5.05], [1.0, 1.35, 1.52, 1.38, 1.08, 1.02, 1.04, .72, .2])); shell = (np.hypot(g.X, g.Z) - rg - .05) * .8
    belly = np.sqrt((g.Z / 1.02) ** 2 + ((g.Y - 1.95) / 1.42) ** 2) - 1; fc = np.minimum(np.sqrt(((g.Z - .36) / .40) ** 2 + ((g.Y - 4.18) / .46) ** 2), np.sqrt(((g.Z + .36) / .40) ** 2 + ((g.Y - 4.18) / .46) ** 2)) - 1; out.append(lit(col(solid(g, smax(shell, np.minimum(belly, fc) * .6, .05), 'lac', 620, longest=1.), (.97, .97, .95)), .85))
    out += [lit(ball((1.02, 4.22, s * .36), .155, 'inkeye', 9, 6, (.6, 1.2, 1)), 1) for s in (-1, 1)] + [lit(ball((1.13, 4.30, s * .33), .045, 'porcx', 5, 3), 1) for s in (-1, 1)] + [lit(col(lathe([(.85, .30), (1.15, .24), (1.65, .03), (1.68, 0)], 'lac', 10, 'x', (0, 0, 0)), OR).moved(np.diag((1., .75, 1.35)), (0, 3.86, 0)), .9)]
    out += [lit(col(tube([(1.13 * cos(t), 3.42 + .05 * sin(2 * t), 1.13 * sin(t)) for t in np.linspace(0, TAU, 19)[:-1]], .21, 'wool2', 7, True), (.80, .09, .13)), .8), lit(col(rbox((1.32, 2.85, .52), (.16, 1.15, .42), .06, 'wool2', M=rot('z', .16)), (.80, .09, .13)), .85), lit(col(rbox((1.42, 2.33, .52), (.14, .22, .44), .03, 'wool2', M=rot('z', .16)), (.96, .95, .92)), .95)]
    out += [lit(col(ball((0, 0, 0), 1, 'lac', 10, 6, (.42, 1.15, .22)).moved(rot('x', -s * .40), (.05, 2.35, s * 1.50)), BK), .8) for s in (-1, 1)] + [lit(col(ball((.95, .34, s * .62), 1, 'lac', 10, 5, (.72, .26, .46)), OR), .85) for s in (-1, 1)]
    out += [lit(col(rbox((.05, .14, s * .72), (3.3, .22, .42), .10, 'lac'), (.80, .09, .13)), .85) for s in (-1, 1)] + [lit(col(tube([(-.75, 3.3, 0), (-1.45, 3.75, 0), (-1.55, 3.85, 0)], .13, 'lac', 6), (.80, .09, .13)), .9), lit(col(tube([(-1.55, 3.85, -1.35), (-1.55, 3.85, 1.35)], .15, 'lac', 8), (.80, .09, .13)), .9)] + [lit(col(tube([(-1.55, 3.85, s * .85), (-1.55, 3.85, s * 1.42)], .20, 'any', 8), (.10, .10, .11)), .9) for s in (-1, 1)]
    M = rot('y', -PI / 2); return [lit(p.moved(M), p.lit) for p in out]


# ------------------------------------------------------------------ bench along X with rental skates, sign behind it (-Z)
def skatebench():
    out = [R((0, 2.10, z), (9.0, .28, .62), .08, 'woodp', A_((.62, .40, .23)) * k, .8) for z, k in ((-.78, .95), (0, 1.06), (.78, 1.0))]
    for s in (-1, 1): out += [rodx([(s * 3.6, 1.95, -1.1), (s * 3.6, 1.0, -.62), (s * 3.6, .1, -1.15)], .17, 'ironk', None, 6), rodx([(s * 3.6, 1.95, 1.1), (s * 3.6, 1.0, .62), (s * 3.6, .1, 1.15)], .17, 'ironk', None, 6), rodx([(s * 3.6, 1.0, -.62), (s * 3.6, 1.0, .62)], .13, 'ironk', None, 5), rodx([(s * 3.6, 1.92, -1.1), (s * 3.6, 1.92, 1.1)], .14, 'ironk', None, 5)]
    for x, k, a in ((-2.1, (.97, .97, .96), .25), (.35, (.80, .09, .13), -.15), (2.5, (.10, .11, .14), .1)):
        for q in (-1, 1): out += skate(x + q * .42, 2.62, .25 + .1 * q, k, rot('y', a - PI / 2 + q * .12), 1.18)
    out += [snowy(ball((x, 2.22, z), 1, 'snow', 10, 4, (a, .26, b), 0), .85) for x, z, a, b in ((-4.0, .1, .6, .9), (3.9, -.3, .8, .8), (-.9, -.85, .9, .35))] + [snowy(ball((x, 0, z), 1, 'snow', 10, 4, (a, .4, b), 0), .7) for x, z, a, b in ((-3.7, .9, 1.1, .6), (3.6, -1.0, 1.2, .6))]
    out += [lit(col(lathe([(0, .16), (5.5, .14), (5.7, .20), (5.85, 0)], 'woodu', 8, 'y', (s * 3.3, 0, -1.45)), (.50, .31, .18)), .8) for s in (-1, 1)] + [R((0, 4.7, -1.32), (7.9, 1.7, .20), .08, 'lac', (.09, .19, .38), .9), R((0, 4.7, -1.20), (7.6, 1.4, .06), .02, 'lac', (.12, .25, .48), .95), lit(block('SCHLITTSCHONG', 1.45, .07, 'any', (.98, .95, .86), 7.0, res=1).moved(t=(0, 4.7, -1.17)), 1), snowb((0, 5.62, -1.32), (7.8, .26, .36))]
    return out


# ------------------------------------------------------------------ the fair's sign, flat on the snow and tilted a little towards the south: 44 x 9
def parksign():
    M = rot('x', .10); t = (0, .75, 0); W, D = 44., 9.; o = [R((0, 0, 0), (W, .7, D), .22, 'woodp', (.34, .20, .12), .8, seg=2), R((0, .33, 0), (W - 1.0, .12, D - 1.0), .04, 'lac', (.06, .13, .27), .9)] + [R((0, .42, s * (D / 2 - .62)), (W - .9, .16, .26), .06, 'gilt', None, .95) for s in (-1, 1)] + [R((s * (W / 2 - .62), .42, 0), (.26, .16, D - .9), .06, 'gilt', None, .95) for s in (-1, 1)]
    o += [block('WANTERPARK', 4.1, .34, 'lac', (.98, .95, .88), 24).moved(DOWN, (0, .38, -1.15)), block('KINNEKSWISS', 2.5, .28, 'lac', (.96, .72, .24), 24).moved(DOWN, (0, .38, 2.15))]
    for x in (-17.2, 17.2):      # snow crystals
        for k in range(6): a = k * PI / 3; e = lambda r, w=0.: (x + r * cos(a) - w * sin(a), .52, r * sin(a) + w * cos(a)); o += [rodx([e(0), e(2.7)], .17, 'lac', (.80, .90, .98), 5, .95)] + [rodx([e(1.5), e(2.3, s * .85)], .13, 'lac', (.80, .90, .98), 4, .95) for s in (-1, 1)]
    P = [(x, .48, s * (D / 2 - .62)) for s in (-1, 1) for x in np.linspace(-W / 2 + .7, W / 2 - .7, 25)] + [(s * (W / 2 - .62), .48, z) for s in (-1, 1) for z in np.linspace(-2.3, 2.3, 4)]; o += bulbs(P, .24, ((1, .70, .32), (1, .32, .22), (.45, .75, 1), (1, .85, .5)))
    o += [snowy(ball((x, .30, z), 1, 'snow', 10, 4, (a, .42, b), 0), .85) for x, z, a, b in ((-21, -3.9, 1.8, .9), (20.6, -3.7, 2.2, 1.1), (-12.6, -4.25, 1.5, .5), (9.0, -4.3, 1.9, .5), (21.4, 3.6, 1.0, .9), (-21.3, 3.3, .9, 1.1))]
    return [lit(p.moved(M, t), getattr(p, 'lit', .6)) for p in o] + [snowy(ball((x, 0, z), 1, 'snow', 12, 4, (a, .8, b), 0), .7) for x, z, a, b in ((-18, 4.7, 3.6, 1.0), (4, 4.9, 6.5, .8), (17, 4.7, 4.0, 1.0), (-22.2, 0, .9, 3.4), (22.2, .4, .9, 3.6), (-6, -4.6, 9, .9), (12, -4.6, 7, 1.0))]


# ------------------------------------------------------------------ rim of the silver tray: inner edge at x = 186, z = 126, 4 wide, 5 high, with the snow blown against it
def around(d, y, r0=3., seg=8, step_=14.):      # points around the tray at distance d outside the inner edge
    X, Z = 186., 126.; r = r0 + d; P = []
    for sx, sz, a0 in ((1, 1, 0), (-1, 1, PI / 2), (-1, -1, PI), (1, -1, 3 * PI / 2)):
        cx, cz = sx * (X - r0), sz * (Z - r0); P += [(cx + r * cos(a0 + t), y, cz + r * sin(a0 + t)) for t in np.linspace(0, PI / 2, seg)]
    out = []
    for a, b in zip(P, P[1:] + P[:1]):
        k = max(1, int(round(math.dist(a, b) / step_))) if math.dist(a, b) > 20 else 1; out += [tuple(A_(a) + (A_(b) - A_(a)) * j / k) for j in range(k)]
    return out + [out[0]]
def rim():
    prof = [(-.15, 0), (0, 2.6), (.25, 3.7), (.8, 4.5), (1.5, 4.85), (2.0, 4.72), (2.35, 4.72), (3.0, 4.6), (3.6, 4.1), (3.95, 3.2), (3.7, 1.0), (3.4, -.3)]; P = [around(d, y) for d, y in prof]; p = face(P, 'silver', 42, (0, 1, 0), .9); out = [p]
    B_ = A_(around(2.18, 4.80, step_=1.)); s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(B_, axis=0), axis=1))]; at = np.linspace(0, s_[-1], round(s_[-1] / 4.2) + 1)[:-1]; out += [lit(lathe([(-.12, .86), (.32, .64), (.52, 0)], 'silver', 8, 'y', tuple(np.interp(t, s_, B_[:, k]) for k in range(3)), angle=80), .95) for t in at]      # evenly spaced beads
    rg = np.random.default_rng(4); Q = around(0, 0, step_=5.); n = len(Q) - 1; ph = rg.uniform(0, TAU, 6); L = np.arange(n + 1) / n * TAU; h = .95 + .45 * np.sin(L * 9 + ph[0]) + .35 * np.sin(L * 23 + ph[1]) + .2 * np.sin(L * 41 + ph[2]); h = np.clip(h, .15, 2); w = 3.2 + 1.3 * np.sin(L * 13 + ph[3]) + .9 * np.sin(L * 31 + ph[4]); h[-1], w[-1] = h[0], w[0]
    rows = [[], [], [], [], []]
    for i in range(n + 1):
        q = A_(Q[i]); c = A_((np.clip(q[0], -183, 183), 0, np.clip(q[2], -123, 123))); d = q - c; d /= np.linalg.norm(d)
        for j, (a, b) in enumerate(((.05, 1.0), (.18, .93), (.42, .60), (.72, .22), (1.0, -.04))): rows[j].append(tuple(q - d * w[i] * a + A_((0, h[i] * b, 0))))
    return out + [snowy(face(rows, 'snow', 75, (0, 1, 0), .9), .9)]


PROPS = dict(villa=villa, villaname=villaname, fountain=fountain, fountainice=fountainice, bandstand=bandstand, ship=ship, heart=heart, resurfacer=resurfacer, skater1=lambda: skater(0), skater2=lambda: skater(1), skater3=lambda: skater(2), penguin=penguin, skatebench=skatebench, parksign=parksign, rim=rim)
