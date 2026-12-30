"""The Topsy-Turvy Cup: ride-on mower, horseshoe magnet, rubber duck, clockwork mouse. Moving parts (driver, nut, wing, key, tail) are
nodes that js/toycars.js moves; their places are those of the simple versions there."""
from cars_c import *

MAT.update({
    'straw': ((.90, .74, .40), .80, 0, 0, 0), 'skin': ((.95, .75, .58), .60, 0, .1, 0), 'denim': ((.20, .31, .55), .88, 0, 0, 0), 'hair': ((.90, .88, .84), .85, 0, 0, 0),
    'grass': ((.36, .60, .16), .85, 0, 0, 0), 'canvas': ((.24, .34, .22), .92, 0, 0, 0), 'yellow': ((.98, .77, .12), .34, 0, .7, 0),
    'polesteel': ((.88, .89, .91), .20, 1, .2, 0), 'copper': ((.90, .48, .26), .24, 1, .3, 0), 'brass': ((.90, .70, .32), .22, 1, .3, 0),
    'bill': ((1, .52, .07), .32, 0, .8, 0), 'billdark': ((.70, .26, .04), .5, 0, .2, 0), 'eyewhite': ((.98, .98, .96), .18, 0, 1, 0), 'eyeblack': ((.02, .02, .025), .08, 0, 1, 0),
    'pink': ((.96, .56, .64), .42, 0, .5, 0), 'vinyl': ((1, 1, 1), .36, 0, .75, 1), 'vinyld': ((1, 1, 1), .40, 0, .6, 2), 'tin': ((1, 1, 1), .24, .35, 1, 1), 'tind': ((1, 1, 1), .26, .35, 1, 2), 'tinw': ((.97, .95, .89), .26, .15, 1, 0),
})


def agri(r, w, rim, n, mat='yellow', bars=True):
    """Farm tyre: round shoulders, slanting bars that meet in the middle, dished coloured rim. Outer face at +Z."""
    out = [tyre(r - (.045 if bars else .02), w, rim, 28, 0, .035, .09)]
    if bars:
        for i in range(n):
            for s in (-1, 1): a = TAU * (i + (.25 if s > 0 else -.25)) / n; out.append(block(.08, .085, w * .56, 'tire', .82).moved(rot('x', s * .62)).moved(rot('z', a), ((r - .045) * math.cos(a), (r - .045) * math.sin(a), s * w * .24)))
    else: out += lugs(r - .025, w * .9, 16, size=(TAU * r / 16 * .55, .05), rows=3)
    out += [lathe([(-w * .3, 0), (-w * .3, rim * .8), (w * .10, rim * .80), (w * .34, rim * .92), (w * .47, rim * 1.02), (w * .50, rim * .98), (w * .40, rim * .84), (w * .20, rim * .70), (w * .16, rim * .30), (w * .30, rim * .28), (w * .32, rim * .22), (w * .32, 0)], mat, 24)]
    return out + [disc(rim * .055, .03, 'steel', 6, 'z', (rim * .5 * math.cos(a), rim * .5 * math.sin(a), w * .20)) for a in np.arange(5) * TAU / 5] + [disc(rim * .12, .05, 'chrome', 10, 'z', (0, 0, w * .33))]


# ------------------------------------------------------------------ ride-on mower
def mower():
    f = Field((.12, 2.22), (.54, 1.54), (-.68, .68)); az = np.abs(f.Z)
    d = smax(f.side([(2.08, .62, .06), (2.12, 1.02, .20), (1.86, 1.32, .26), (1.0, 1.42, .6), (.30, 1.46, .07), (.24, .62, .05)], x=f.X + .22 * f.Z ** 2, y=f.Y + .10 * f.Z ** 2), f.front(mf([(0, .5), (.55, .5), (.57, 1.0, .2), (.47, 1.44, .18), (0, 1.52)])), .12)
    d = smin(d, smax(smax(az - .20, np.abs(f.Y - 1.36 + .10 * np.clip(f.X - 1, 0, 2) ** 2) - .10, .08), smax(.40 - f.X, f.X - 1.86, .05), .08), .06)      # power bulge
    d = f.seam(d, f.Y - .80 - .05 * f.X, .010, .025); d = f.seam(d, np.maximum(np.abs(f.X - .52), .80 - f.Y), .010, .025)
    grid, gl = inlay(d, np.maximum(f.look(fillet(rrect(0, .90, .30, .17, .07)), f.Z + 0 * f.X, f.Y), 1.55 - f.X), .06, .03); d = grid
    d, vent = inlay(d, np.maximum(np.maximum(f.look(fillet(rrect(1.12, 1.03, .36, .13, .04)), f.X, f.Y), np.abs((f.X + .5 * f.Y) % .11 - .055) - .032), .35 - az), .04, .02)
    d, fl = two_tone(d, np.maximum(f.side([(2.3, .98), (1.75, 1.15, .2), (.60, 1.25, .05), (.60, 1.18, .03), (1.70, 1.07, .2), (2.3, .90)]), .30 - az)); d, low = two_tone(d, f.Y - .78 - .05 * f.X)
    b = [solid(f, d, 'body', 3600), solid(f, gl, 'trim', 200), solid(f, vent, 'trim', 260), solid(f, fl, 'white', 260), solid(f, low, 'black', 700)]
    b += [rbox((2.055 - .03 * (y > .95), y, 0), (.03, .028, .54), .008, 'chrome') for y in (.80, .87, .94, 1.01)] + both(*lamp((2.03, 1.13, .345), .125, 'chrome'))
    b += [tube([(1.30, 1.28, .46), (1.30, 1.42, .60), (1.30, 1.72, .60), (1.24, 1.80, .60)], .042, 'chrome', 8, round_=.08), lathe([(0, .060), (.26, .060), (.28, .045)], 'steel', 10, 'y', (1.30, 1.46, .60)), ball((1.62, 1.375, 0), .05, 'chrome', 8, 5, (1, .8, 1))]
    # frame, footboards, dashboard, steering wheel
    b += [rbox((0, .60, 0), (3.5, .20, .74), .04, 'black'), tube([(1.35, .42, -.80), (1.35, .42, .80)], .055, 'steel', 8), tube([(-1.2, .72, -.86), (-1.2, .72, .86)], .09, 'steel', 8), rbox((2.10, .60, 0), (.16, .22, 1.06), .05, 'black', 2)]
    b += both(rbox((-.02, .70, .62), (.92, .05, .46), .02, 'dark'), *[rbox((-.34 + .13 * i, .735, .62), (.05, .025, .36), .008, 'rubber') for i in range(6)])
    b += [rbox((.20, 1.22, 0), (.26, .62, .70), .09, 'black', 2, rot('z', .10)), rbox((.12, 1.50, 0), (.24, .10, .62), .04, 'body', 2, rot('z', .45))] + [disc(.065, .03, 'chrome', 12, 'x').moved(rot('z', 2.0), (.035, 1.485, z)) for z in (-.18, .18)] + [tube([(.10, 1.50, 0), (-.10, 1.74, 0)], .030, 'steel', 8)] + steering((-.11, 1.755, 0), .27, 1.05, 'black') + [tube([(.10, 1.42, -.30), (.02, 1.66, -.36)], .018, 'steel', 6), ball((.02, 1.67, -.36), .045, 'red', 8, 6)]
    # cutting deck: pressed steel with two raised blade housings, belt covers, chute with its flap, gauge wheels
    g = Field((-.98, 1.02), (.14, .66), (-1.46, 1.46), .015); pl = g.look(fillet(rrect(.02, 0, .82, 1.36, .46), .46, 10), g.X, g.Z); k = smax(pl, np.abs(g.Y - .33) - .13, .07); k = smin(k, smax(np.minimum(g.cyl_y(.02, .66, .50), g.cyl_y(.02, -.66, .50)), g.Y - .53, .07), .05); k = np.minimum(k, np.maximum(pl - .04, np.abs(g.Y - .22) - .035)); k = np.maximum(k, -np.maximum(pl + .06, g.Y - .30))
    b += [solid(g, k, 'dark', 1500)] + both(disc(.27, .06, 'black', 18, 'y', (.02, .555, .66)), disc(.05, .10, 'steel', 6, 'y', (.02, .58, .66)), *[ball((.02 + .40 * math.cos(a), .53, .66 + .40 * math.sin(a)), .030, 'steel', 6, 4) for a in (.8, 2.35, 3.95, 5.5)], rbox((.86, .30, 1.10), (.10, .16, .10), .02, 'steel'), disc(.13, .09, 'tire', 16, 'z', (.92, .14, 1.12)), disc(.06, .11, 'yellow', 10, 'z', (.92, .14, 1.12)))
    b += [rbox((-.10, .36, 1.52), (.80, .24, .44), .06, 'black', 2, rot('x', .28)), rbox((-.10, .47, 1.56), (.60, .02, .22), .008, 'amberpaint', M=rot('x', .28))]
    # rear: mudguards, seat, tank, tail lamps
    h = Field((-2.08, -.30), (.66, 1.62), (-1.36, 1.36), .015); az = np.abs(h.Z); r = h.cyl_z(-1.2, .72, 0); mg = smax(smax(np.abs(r - .885) - .055, np.abs(az - 1.0) - .33, .04), .98 - h.Y, .05); cen = smax(h.side([(-1.92, .72, .05), (-1.95, 1.18, .12), (-.62, 1.18, .12), (-.52, .72, .05)]), az - .74, .08); mg = smin(mg, cen, .06)
    mg, wl = two_tone(mg, np.maximum(np.abs(az - 1.0) - .06, 1.30 - h.Y)); b += [solid(h, mg, 'body', 1900), solid(h, wl, 'white', 160)]
    b += [rbox((-.80, 1.24, 0), (.60, .15, .74), .06, 'cloth', 2), rbox((-1.12, 1.50, 0), (.15, .62, .72), .06, 'cloth', 2, rot('z', .16)), rbox((-1.045, 1.52, 0), (.03, .44, .48), .012, 'yellow', M=rot('z', .16)), rbox((-.79, 1.318, 0), (.42, .02, .48), .008, 'yellow')] + both(rbox((-1.98, 1.02, .52), (.04, .10, .20), .015, 'tail'), disc(.075, .05, 'black', 12, 'y', (-1.46, 1.21, .50)))
    # grass bag full of cuttings
    q = Field((-2.92, -1.66), (.50, 1.60), (-.86, .86), .016); bag = q.box((-2.28, 1.02, 0), (.52, .46, .76), .16); bag = smin(bag, q.ball((-2.36, .92, 0), 1, (.62, .42, .74)), .2); bag = np.maximum(bag, -q.box((-2.28, 1.52, 0), (.43, .30, .66), .10)); b += [solid(q, bag, 'canvas', 900), tube(np.c_[-2.28 + .485 * np.array([1, 1, -1, -1.]), np.full(4, 1.475), .725 * np.array([1, -1, -1, 1.])], .035, 'steel', 6, closed=True)]
    heap = q.ball((-2.28, 1.20, 0), 1, (.44, .34, .68)) + .030 * np.sin(q.X * 19) * np.sin(q.Z * 17 + 1) + .022 * np.sin(q.X * 31 + q.Z * 23); b.append(solid(q, heap, 'grass', 900, sym=False)); R = np.random.default_rng(4)
    for i in range(46): a, u = R.uniform(0, TAU), R.uniform(0, .92); x, z = -2.28 + .42 * u * math.cos(a), .64 * u * math.sin(a); y = 1.20 + .33 * math.sqrt(max(0, 1 - u * u)); l = R.uniform(.10, .20); b.append(tube([(x, y - .03, z), (x + R.uniform(-.09, .09), y + l, z + R.uniform(-.09, .09))], [.022, .006], 'grass', 3, caps=False))
    b += both(rbox((-1.80, 1.10, .60), (.40, .05, .05), .015, 'steel'), tube([(-.70, 1.24, .17), (-.30, 1.30, .25), (.02, .92, .34), (.02, .80, .40)], [.12, .125, .10, .09], 'denim', 8, round_=.14), rbox((.10, .78, .42), (.32, .12, .16), .05, 'leather', 2))
    # the driver: dungarees, shirt in the player's colour, white moustache, straw hat
    t = Field((-.34, .40), (-.08, .70), (-.42, .42)); body = t.box((0, .27, 0), (.17, .27, .22), .13); body = smin(body, t.ball((.02, .16, 0), 1, (.23, .22, .24)), .08); body = smin(body, t.ball((0, .44, 0), 1, (.17, .13, .31)), .08); body, bib = two_tone(body, np.minimum(t.Y - .20, np.maximum(np.maximum(np.abs(t.Z) - .15, t.Y - .46), -.02 - t.X)))
    who = [solid(t, body, 'body', 420, longest=0), solid(t, bib, 'denim', 420, longest=0)] + both(tube([(.17, .44, .11), (.10, .565, .13), (-.12, .54, .13), (-.18, .22, .10)], .026, 'denim', 5, round_=.04), disc(.028, .02, 'brass', 8, 'x', (.185, .43, .11)))
    who += both(tube([(.02, .46, .27), (.24, .28, .36), (.50, .44, .24)], [.085, .08, .068, .06], 'body', 8, round_=.12), ball((.55, .46, .23), .070, 'skin', 8, 6))
    who += [ball((.02, .80, 0), .25, 'skin', 16, 10, (1, 1.06, .94)), ball((.27, .79, 0), .062, 'skin', 8, 6)] + both(ball((.225, .86, .09), .030, 'eyeblack', 8, 5), ball((.02, .80, .24), .06, 'skin', 8, 5, (.8, 1, .5)), tube([(.25, .735, .015), (.255, .715, .10), (.20, .69, .17)], [.046, .040, .012], 'hair', 6)) + [ball((-.05, .80, 0), .255, 'hair', 14, 8, (1, .9, 1), -.5, .5)]
    a = np.linspace(0, TAU, 25); prof = [(.27, .955), (.40, .925), (.56, .93), (.585, .945), (.56, .955), (.40, .955), (.29, .975), (.275, 1.02), (.265, 1.12), (.215, 1.175), (.10, 1.165), (0, 1.16)]
    who += [grid_part([np.c_[.02 + r_ * np.cos(a) * 1.05, y_ + .045 * np.cos(2 * a) * max(0, r_ - .35) * 3.4, r_ * np.sin(a)] for r_, y_ in prof], 'straw', 42), tube(np.c_[.02 + .285 * np.cos(a[:-1]) * 1.05, np.full(24, 1.005), .285 * np.sin(a[:-1])], .030, 'black', 6, closed=True)]
    n_ = who[-2].N.mean(1)[:, 1]; top_ = who[-2].V[who[-2].F].mean(1)[:, 1] > 1.1
    if n_[top_].mean() < 0: p = who[-2]; p.F, p.N = p.F[:, ::-1], -p.N[:, ::-1]
    W = car_wheels(1.35, -1.2, .92, .42, .42, 'wheel', 'rear', 1.02, .72, .72)
    return dict(body=b, meshes=dict(wheel=agri(.42, .36, .24, 0, bars=False), rear=agri(.72, .50, .42, 13), driver=who), wheels=W, nodes=[dict(m='driver', p=[-.72, 1.3, 0])], decals=[((1.10, 1.6, 0), .33, (0, -1, 0), (1, 0, 0))], decal_on=b[:1])


# ------------------------------------------------------------------ horseshoe magnet on wheels, poles in front
def magnet():
    f = Field((-2.0, 2.02), (.46, 1.28), (-1.42, 1.42)); az = np.abs(f.Z); r = np.where(f.X < -.55, np.sqrt((f.X + .55) ** 2 + f.Z ** 2), az)
    d = smax(np.abs(r - .97) - .355, np.abs(f.Y - .87) - .345, .20); d = smax(d, f.X - 1.94, .07); d = arches(f, d, [(1.10, .46), (-1.15, .50)], .585, .84, .03)
    d = f.seam(d, f.X - 1.00, .014, .03); d, pole = two_tone(d, 1.00 - f.X, .4); d, ban = two_tone(d, np.maximum(np.abs(f.X - .915) - .055, -9)); d, top = two_tone(d, np.maximum(np.abs(r - .97) - .045, np.maximum(1.0 - f.Y, f.X - .72)))
    b = [solid(f, d, 'body', 3600), solid(f, pole, 'polesteel', 1300), solid(f, ban, 'dark', 300), solid(f, top, 'white', 420)]
    b += both(*liner(1.10, .46, .565, .86, 1.24, a0=.12, a1=PI - .12), *liner(-1.15, .50, .565, .86, 1.00, a0=.12, a1=2.1))
    # N and S on the poles
    L = lambda x, z, l, a, w=.045: rbox((x, 1.222, z), (l, .018, w), .006, 'trim', M=rot('y', a))
    b += [L(1.48, -1.08, .36, 0), L(1.48, -.86, .36, 0), L(1.48, -.97, .42, .55)] + [tube([(1.60, 1.222, 1.08), (1.655, 1.222, 0.97), (1.60, 1.222, 0.87), (1.52, 1.222, 0.90), (1.48, 1.222, 0.97), (1.44, 1.222, 1.05), (1.36, 1.222, 1.07), (1.30, 1.222, 0.97), (1.36, 1.222, 0.86)], .022, 'trim', 6, round_=.05)]
    # copper windings round both arms, cables into the pod
    P = fillet(rrect(0, 0, .405, .395, .17), .17, 5); m = len(P); turns = 8; path = [(-.42 + .84 * i / (turns * m), .87 + P[i % m][1], .97 + P[i % m][0]) for i in range(turns * m)]
    b += both(tube(path, .045, 'copper', 5), rbox((-.47, .87, .97), (.05, .84, .86), .02, 'black'), rbox((.47, .87, .97), (.05, .84, .86), .02, 'black'), tube([(-.42, 1.26, .80), (-.42, 1.34, .62), (-.50, 1.22, .40)], .035, 'red', 6, round_=.08))
    # pod between the arms: tub, screen, dash, driver, battery
    g = Field((-1.42, .96), (.44, 1.24), (-.66, .66)); pod = smax(g.plan(mirrored([(.86, .16, .14), (.60, .46, .25), (-.70, .56, .3), (-1.28, .30, .3)])), g.side([(.86, .52, .06), (.80, .78, .14), (.12, 1.08, .3), (-1.0, 1.14, .15), (-1.30, .92, .2), (-1.26, .52, .06)]), .12); cock = smax(g.plan(mirrored([(.08, .24, .2), (-.20, .42, .2), (-.86, .42, .22), (-.98, .2, .15)])), .70 - g.Y, .05); pod = smax(pod, -cock, .05); pod, inn = two_tone(pod, np.maximum(cock - .03, g.Y - 1.02)); pod, st = two_tone(pod, np.maximum(np.abs(np.abs(g.Z) - .12) - .035, .10 - g.X))
    b += [solid(g, pod, 'dark', 1500), solid(g, inn, 'black', 300), solid(g, st, 'white', 120)]; w = Field((-.22, .34), (.96, 1.36), (-.44, .44)); arc = w.X + .55 * w.Z ** 2 + .8 * (w.Y - 1.06); b.append(solid(w, np.maximum(np.maximum(np.abs(arc - .13) - .016, 1.0 - w.Y), smax(np.abs(w.Z) - .36, w.Y - 1.30 + .7 * w.Z ** 2, .08)), 'glass', 240))
    b += [rbox((-.72, .98, 0), (.12, .46, .56), .05, 'leather', 2, rot('z', .2))] + steering((-.08, 1.04, 0), .14, .5) + driver((-.52, .72, 0), .95, 'dark', (.36, .32, .12), -.06, 1.05) + [rbox((-1.12, 1.18, 0), (.22, .14, .40), .03, 'black', 2)] + both(lathe([(0, .035), (.07, .032), (.07, 0)], 'copper', 8, 'y', (-1.12, 1.25, .12)))
    # floor, axles, lamps
    b += [rbox((-.15, .50, 0), (2.5, .12, 1.0), .04, 'black'), tube([(1.10, .46, -1.0), (1.10, .46, 1.0)], .06, 'steel', 8), tube([(-1.15, .50, -1.0), (-1.15, .50, 1.0)], .06, 'steel', 8), rbox((.98, .58, 0), (.22, .16, 1.3), .05, 'black', 2)] + both(*lamp((1.10, .60, .30), .095, 'chrome'), *lamp((-1.80, .90, .42), .085, 'chrome', 'tail', .05, rot('y', PI + .42)))
    # what has already stuck to it: a paper clip, a screw, two tacks
    b += [tube([(1.20, .66, 1.345), (1.74, .66, 1.345), (1.80, .74, 1.345), (1.74, .82, 1.345), (1.28, .82, 1.345), (1.24, .76, 1.345), (1.28, .70, 1.345), (1.64, .70, 1.345)], .016, 'chrome', 6, round_=.04)]
    M = rot('x', -.5) @ rot('z', .12); b += [p.moved(M, (1.60, .90, -1.36)) for p in [tube([(-.16, 0, 0), (.20, 0, 0), (.27, 0, 0)], [.040, .040, .006], 'steel', 8), disc(.085, .05, 'steel', 12, 'x', (-.18, 0, 0))] + [disc(.050, .016, 'steel', 8, 'x', (-.10 + .055 * i, 0, 0)) for i in range(6)]] + [q for x, y, z in ((1.965, .98, .98), (1.965, .76, -1.02)) for q in (lathe([(0, .075), (.025, .060), (.035, 0)], 'brass', 12, 'x', (x, y, z)),)]
    nut = [lathe([(-.128, .160), (-.128, .262), (-.088, .315), (.088, .315), (.128, .262), (.128, .160), (-.128, .160)], 'brass', 6, 'z', angle=25), lathe([(-.129, .165), (-.095, .130), (.095, .130), (.129, .165)][::-1], 'gold', 20, 'z')] + [lathe([(z - .02, .131), (z, .115), (z + .02, .131)][::-1], 'gold', 16, 'z') for z in (-.06, 0, .06)]
    W = car_wheels(1.10, -1.15, 1.08, .46, .46, 'wheel', 'rear', 1.12, .50, .50)
    return dict(body=b, meshes=dict(wheel=wheel(.46, .34, .33, 'split', 5, tris=360, brake=False), rear=wheel(.50, .40, .35, 'split', 5, tris=360, brake=False), nut=nut), wheels=W, nodes=[dict(m='nut', p=[2.02, .95, 0], shade=False)], decals=[((-1.50, 1.6, 0), .29, (0, -1, 0), (1, 0, 0))], decal_on=b[:1])


# ------------------------------------------------------------------ rubber duck with wheels and wings
def duck():
    f = Field((-2.50, 1.92), (.22, 2.84), (-1.20, 1.20), .016)
    d = f.ball((-.30, 1.04, 0), 1, (1.66, .80, 1.10)); d = smin(d, f.ball((.55, 1.10, 0), 1, (.88, .72, .86)), .30); d = smin(d, f.ball((-1.62, 1.40, 0), 1, (.58, .36, .62)), .35); d = smin(d, f.ball((-2.0, 1.72, 0), 1, (.24, .24, .36)), .30); d = smin(d, f.ball((-2.16, 1.98, 0), 1, (.07, .09, .18)), .26); d = smax(d, .40 - f.Y, .22)
    d = smin(d, f.ball((.88, 1.62, 0), 1, (.54, .50, .54)), .28); d = smin(d, f.ball((1.0, 2.10, 0), 1, (.72, .68, .69)), .16); d = smin(d, f.ball((1.40, 1.98, 0), 1, (.34, .26, .42)), .16)      # cheeks
    d = smin(d, f.ball((.72, 2.78, 0), 1, (.10, .12, .09)), .22)      # a tuft on the crown
    d, low = two_tone(d, f.Y - .74 - .04 * np.sin(f.X * 4.2)); b = [solid(f, d, 'vinyl', 5200, longest=.36), solid(f, low, 'vinyld', 1200)]
    g = Field((1.28, 2.32), (1.62, 2.24), (-.50, .50)); X = g.X; az = np.abs(g.Z); up = smax(g.plan(mirrored([(1.30, .44, .1), (1.62, .42, .3), (2.02, .36, .26), (2.18, .10, .2)])), np.abs(g.Y - 1.945 - .16 * np.clip(X - 1.8, 0, 1) ** 2 * 3 + .62 * az ** 2) - .125 + .05 * np.clip(X - 1.6, 0, 1), .09); lo = smax(g.plan(mirrored([(1.30, .34, .1), (1.60, .34, .3), (1.92, .26, .22), (2.02, .08, .14)])), np.abs(g.Y - 1.80 + .20 * az ** 2) - .065, .06)
    up = np.maximum(up, -g.ball((1.72, 2.055, .13), .035)); up = np.maximum(up, -g.ball((1.72, 2.055, -.13), .035)); b += [solid(g, up, 'bill', 1700, longest=0), solid(g, lo, 'bill', 700, longest=0), rbox((1.58, 1.855, 0), (.50, .05, .50), .02, 'billdark', 2)]
    for s in (-1, 1): R = rot('y', -s * .62); b += [ball((0, 0, 0), .165, 'eyewhite', 16, 10, (.55, 1.12, 1)).moved(R, (1.49, 2.29, s * .40)), ball((.062, .005, 0), .112, 'eyeblack', 14, 8, (.52, 1.12, 1)).moved(R, (1.49, 2.29, s * .40)), ball((.118, .055, -s * .035), .034, 'eyewhite', 8, 5, (.6, 1, 1)).moved(R, (1.49, 2.29, s * .40))]
    # flying goggles pushed up on the forehead, neckerchief with its knot at the back
    a = np.linspace(0, TAU, 27)[:-1]; T = rot('z', .52); c = np.array([1.0, 2.10, 0]); ring = lambda r, y: np.c_[r * np.cos(a) * 1.02, np.full(26, y), r * np.sin(a) * .98] @ T.T + c
    strap = grid_part([np.r_[q, q[:1]] for q in (ring(.585, .29), ring(.650, .29), ring(.622, .385), ring(.555, .385))], 'black', 60);
    if np.sum(strap.N.mean(1) * (strap.V[strap.F].mean(1) - c), 1).sum() < 0: strap.F, strap.N = strap.F[:, ::-1], -strap.N[:, ::-1]
    b.append(strap)
    for s in (-1, 1): M = T @ rot('y', -s * .30) @ rot('z', .30); at = c + T @ np.array([.655, .34, s * .205]); b += [q.moved(M, at) for q in (lathe([(-.05, .13), (-.04, .195), (.05, .205), (.075, .19), (.07, .165)], 'leather', 18, 'x'), lathe([(.070, .172), (.085, .165), (.10, .10), (.105, 0)], 'visor', 18, 'x'), lathe([(.045, .208), (.078, .205), (.082, .17)], 'chrome', 18, 'x'))]
    b.append(rbox(c + T @ np.array([.72, .33, 0]), (.05, .06, .12), .02, 'chrome', M=T)); t = np.linspace(0, TAU, 25)[:-1]; b.append(tube(np.c_[.92 + .60 * np.cos(t), 1.60 + .10 * np.cos(t) * -1, .60 * np.sin(t)], .085, 'white', 8, closed=True))
    for s in (-1, 1): b.append(rbox((.22, 1.76, s * .13), (.34, .05, .16), .02, 'white', 2, rot('y', s * .5) @ rot('z', -.35)))
    b.append(ball((.34, 1.74, 0), .11, 'white', 10, 6))
    # axles under the belly
    b += [tube([(x, .42, -1.0), (x, .42, 1.0)], .075, 'steel', 8) for x in (.95, -1.15)] + both(*[rbox((x, .52, .52), (.26, .30, .10), .04, 'black', 2) for x in (.95, -1.15)])
    # wing: three rows of rounded feathers, hinge at z = 0, tip outwards
    w = Field((-1.05, .74), (-.12, .16), (-.10, 1.20), .0125); camber = .06 * (1 - ((w.X + .1) / .8) ** 2) - .05 * np.clip(w.Z, 0, 2) ** 2; thick = lambda k: np.abs(w.Y - camber) - k
    out = [(.58, -.06, .02), (.62, .45, .3), (.44, .86, .25), (.06, 1.10, .2), (-.22, 1.10, .13), (-.32, .93, .03), (-.56, .94, .13), (-.62, .70, .03), (-.80, .66, .12), (-.80, .42, .03), (-.96, .34, .12), (-.92, .02, .1), (-.86, -.06, .02)]
    o2 = [(.50, -.06, .02), (.53, .40, .3), (.34, .72, .2), (.08, .80, .12), (-.02, .66, .03), (-.24, .68, .12), (-.30, .46, .03), (-.50, .44, .12), (-.52, .20, .03), (-.64, .12, .1), (-.60, -.06, .02)]
    wd = smax(w.look(fillet(out), w.X, w.Z), thick(.045), .035); wb = smax(w.look(fillet(o2), w.X, w.Z), np.abs(w.Y - camber - .02) - .062, .035); wd = np.maximum(wd, -(np.maximum(np.abs(np.abs((w.X + .62 * w.Z + .4) % .26 - .13) - .13) - .008, np.maximum(-(wd + .016), wb - .03))))
    wing = [solid(w, wd, 'vinyld', 2400, sym=False), solid(w, wb, 'vinyl', 1500, sym=False), ball((-.12, .0, -.02), .13, 'vinyl', 12, 8, (3.6, .8, 1))]
    def tyre_(r_, w_): return [tyre(r_, w_, r_ * .60, 26, 2, .03, .08), lathe([(-w_ * .3, 0), (-w_ * .3, r_ * .54), (w_ * .16, r_ * .52), (w_ * .44, r_ * .60), (w_ * .49, r_ * .62), (w_ * .50, r_ * .57), (w_ * .30, r_ * .46), (w_ * .26, r_ * .22), (w_ * .40, r_ * .18), (w_ * .42, 0)], 'bill', 22)] + [rbox((r_ * .36 * math.cos(k), r_ * .36 * math.sin(k), w_ * .27), (r_ * .30, r_ * .13, .05), .02, 'white', M=rot('z', k)) for k in np.arange(5) * TAU / 5]
    W = car_wheels(.95, -1.15, 1.12, .42, .42, 'wheel', 'rear', 1.15, .46, .46)
    return dict(body=b, meshes=dict(wheel=tyre_(.42, .34), rear=tyre_(.46, .38), wing=wing), wheels=W, nodes=[dict(m='wing', p=[.02, 1.40, s * 1.0], flip=bool(s < 0), shade=False) for s in (-1, 1)], meta=dict(fold=1.16), decals=[((-.72, 2.2, 0), .40, (0, -1, 0), (1, 0, 0))], decal_on=b[:1])


# ------------------------------------------------------------------ clockwork mouse of printed tin
def mouse():
    kx = np.array([-2.02, -1.94, -1.76, -1.45, -1.05, -.55, 0, .5, 1.0, 1.4, 1.75, 1.95, 2.04]); kr = np.array([.0, .30, .60, .87, 1.03, 1.08, 1.02, .88, .68, .49, .30, .165, .0])
    def spline(x):      # Catmull-Rom through the radii
        i = np.clip(np.searchsorted(kx, x) - 1, 0, len(kx) - 2); g = np.gradient(kr, kx); g[0], g[-1] = 3.0, -2.6; h_ = kx[i + 1] - kx[i]; t = np.clip((x - kx[i]) / h_, 0, 1); return (2 * t ** 3 - 3 * t ** 2 + 1) * kr[i] + (t ** 3 - 2 * t ** 2 + t) * h_ * g[i] + (3 * t ** 2 - 2 * t ** 3) * kr[i + 1] + (t ** 3 - t ** 2) * h_ * g[i + 1]
    f = Field((-2.10, 2.12), (.30, 1.94), (-1.14, 1.14), .0145); rr = np.sqrt(((f.Y - .86) / .94) ** 2 + f.Z ** 2); Rx = spline(f.ax[0].astype(float))[:, None, None]; sl = np.gradient(Rx[:, 0, 0], f.h)[:, None, None]; d = ((rr - Rx) / np.sqrt(1 + np.clip(sl, -4, 4) ** 2)).astype(np.float32); d = smax(d, .40 - f.Y, .10)
    base = d; az = np.abs(f.Z); d = f.seam(d, f.X - 1.02 - .22 * (f.Y - .86) ** 2, .008, .02)
    # print: dark bands with dots between them, a white saddle for the number, white muzzle, cream belly
    saddle = lambda k: np.maximum(np.maximum(f.look(fillet(rrect(.06, 0, .58 + k, .70 + k, .26), .26, 8), f.X, f.Z), 1.2 - f.Y), -9); d, sd = two_tone(d, saddle(-.07)); d, rim = two_tone(d, saddle(0)); d, muz = two_tone(d, 1.52 + .55 * np.clip(1.0 - f.Y, -.5, 1) * -1 - f.X); d, band = two_tone(d, np.minimum(np.abs(f.X + 1.34) - .075, np.abs(f.X + .82) - .035)); d, bel = two_tone(d, f.Y - .74)
    b = [solid(f, d, 'tin', 4200), solid(f, sd, 'tinw', 320), solid(f, rim, 'tind', 300), solid(f, muz, 'tinw', 300), solid(f, band, 'tind', 700), solid(f, bel, 'tind', 900)]
    b.append(solid(f, np.maximum(np.maximum(base - .055, -(base + .02)), np.abs(f.Y - .76) - .022), 'brass', 900, longest=0)); y0 = .76; b += [ball((x, y0 + .035, s * (float(spline(np.array([x]))[0]) + .035)), .030, 'brass', 6, 4) for x in (-1.45, -.85, -.25, .35, .9, 1.35) for s in (-1, 1)]
    b += [q for i in range(9) for a in [PI * (i + 1) / 10] for q in (ball((-1.08, .86 + .94 * 1.045 * math.sin(a), 1.045 * math.cos(a)), .042, 'yellow', 8, 5, (1, 1, 1)),)]      # printed dots between the bands
    # face
    b += [ball((2.06, .90, 0), .125, 'pink', 12, 8), rbox((1.88, .66, .042), (.06, .15, .078), .015, 'eyewhite'), rbox((1.88, .66, -.042), (.06, .15, .078), .015, 'eyewhite')]
    for s in (-1, 1): M = rot('y', -s * .85) @ rot('z', .35); at = (1.36, 1.22, s * .36); b += [q.moved(M, at) for q in (ball((0, 0, 0), .135, 'eyewhite', 14, 8, (.5, 1.1, 1)), ball((.045, 0, .0), .098, 'eyeblack', 14, 8, (.55, 1.1, 1)), ball((.095, .045, s * -.03), .028, 'eyewhite', 6, 4))]
    b += both(*[tube([(1.80, .86 + k * .10, .24), (1.98, .90 + k * .22, .58), (1.96, .88 + k * .34, .98)], [.014, .011, .006], 'black', 4, round_=.1) for k in (-1, 0, 1)])
    for s in (-1, 1): M = rot('y', -s * .42) @ rot('z', .38); at = (.70, 1.88, s * .64); b += [q.moved(M, at) for q in (lathe([(-.05, 0), (-.05, .40), (-.02, .54), (.035, .565), (.06, .545), (.045, .50), (.01, .42)], 'tin', 26, 'x'), lathe([(.012, .425), (-.012, .25), (-.018, 0)], 'pink', 24, 'x'), disc(.035, .03, 'brass', 8, 'x', (-.01, 0, 0)))] + [tube([(.66, 1.45, s * .50), (.68, 1.62, s * .58)], .07, 'tin', 8)]
    # chassis plate, axles, cog that turns in the open underside, socket of the key
    b += [rbox((-.05, .42, 0), (3.0, .07, 1.30), .025, 'black'), tube([(1.0, .36, -.66), (1.0, .36, .66)], .05, 'steel', 8), tube([(-1.05, .46, -.86), (-1.05, .46, .86)], .06, 'steel', 8), lathe([(-.06, .20), (.02, .20), (.05, .15), (.10, .14), (.10, 0)], 'brass', 16, 'y', (-.75, 1.88, 0))]
    b += [lathe([(-.05, .15), (.06, .16), (.10, .11), (.10, 0)], 'brass', 12, 'x').moved(rot('y', PI), (-1.92, .80, 0))]
    # key: shaft and two flat lobes with a hole each
    k = Field((-.72, .72), (-.10, 1.02), (-.10, .10), .0125); lobe = lambda s: np.sqrt(((k.X - s * .31) / 1.05) ** 2 + (k.Y - .62) ** 2); kd = np.minimum(np.abs(lobe(1) - .235) - .105, np.abs(lobe(-1) - .235) - .105); kd = smin(kd, k.side(rrect(0, .52, .10, .16, .05)), .05); kd = smax(kd, np.abs(k.Z) - .060, .035); key = [solid(k, kd, 'brass', 2000, sym=False), lathe([(-.10, .085), (.40, .085), (.44, .13), (.50, .13), (.54, .08), (.54, 0)], 'brass', 14, 'y')]
    tail = [lathe([(-.47, 0), (-.46, .070), (-.24, .088), (-.04, .098), (.03, .085), (.055, 0)], 'rubber', 10, 'x'), lathe([(-.46, .085), (-.44, .098), (-.40, .098), (-.38, .085)], 'brass', 12, 'x')]
    W = car_wheels(1.0, -1.05, .72, .36, .36, 'wheel', 'rear', .95, .46, .46); tin = lambda r_, w_: [tyre(r_, w_, r_ * .72, 26, 1, .015, .05), lathe([(-w_ * .3, 0), (-w_ * .3, r_ * .66), (w_ * .2, r_ * .66), (w_ * .44, r_ * .72), (w_ * .48, r_ * .74), (w_ * .48, r_ * .68), (w_ * .34, r_ * .60), (w_ * .30, r_ * .26), (w_ * .44, r_ * .20), (w_ * .46, 0)], 'brass', 22)] + [disc(r_ * .085, .02, 'tind', 8, 'z', (r_ * .44 * math.cos(a), r_ * .44 * math.sin(a), w_ * .33)) for a in np.arange(6) * TAU / 6]
    return dict(body=b, meshes=dict(wheel=tin(.36, .26), rear=tin(.46, .32), key=key, tail=tail), wheels=W, nodes=[dict(m='key', p=[-.75, 1.90, 0])] + [dict(m='tail', p=[-.42, 0, 0] if i else [-1.99, .80, 0], chain=i > 0, s=.90 if i else 1, shade=False) for i in range(7)], decals=[((.06, 2.4, 0), .36, (0, -1, 0), (1, 0, 0))], decal_on=[b[0], b[1], b[2]])
