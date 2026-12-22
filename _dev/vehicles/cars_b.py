"""Formula car, 4x4 truck, monster truck, dune buggy."""
from cars_a import *


def coil(c, h, r, mat='alu', wire=.022, turns=4, n=8, M=np.eye(3)):
    """Coil spring standing on c."""
    t = np.linspace(0, TAU * turns, turns * n + 1); return tube(np.c_[r * np.cos(t), np.linspace(0, h, len(t)), r * np.sin(t)], wire, mat, 4).moved(M, c)


def damper(a, b, r, spring='dark'):
    """Spring and damper between two points."""
    a, b = np.array(a, float), np.array(b, float); L = np.linalg.norm(b - a); y = (b - a) / L; x = np.cross(y, [0, 0, 1]); x /= np.linalg.norm(x); M = np.stack([x, y, np.cross(x, y)], 1); return [tube([a, b], r * .35, 'alu', 6), coil(a + y * L * .12, L * .72, r, spring, r * .26, 4, 8, M), disc(r * 1.15, .03, 'black', 10, 'y').moved(M, a + y * L * .12), disc(r * 1.15, .03, 'black', 10, 'y').moved(M, a + y * L * .85)]


# ------------------------------------------------------------------ formula
def formula():
    f = Field((-2.12, 2.42), (.16, 1.44), (-.92, .92))
    nose = smax(f.side([(2.36, .30, .05), (2.36, .42, .05), (1.2, .74, .8), (.75, .80, .3), (.2, .84), (.2, .20, .05), (1.5, .24, .3)]), f.plan(mirrored([(2.40, .10, .08), (1.2, .27, .8), (.2, .40, .2), (.1, .40)])), .14)
    tub = smax(f.side([(.95, .20, .05), (.95, .78, .1), (.45, .86, .1), (-1.4, .76, .5), (-1.98, .56, .1), (-1.98, .26, .05)]), f.plan(mirrored([(1.0, .32, .1), (0, .43, .5), (-1.0, .40, .5), (-2.0, .17, .1)])), .14)
    pod = smax(smax(f.side([(.42, .24, .05), (.52, .70, .08), (-.3, .72, .5), (-1.55, .40, .3), (-1.6, .20, .04)]), f.plan(mirrored([(.46, .86, .12), (-.35, .86, .5), (-1.1, .56, .5), (-1.7, .22, .1)])), .16), f.front(mf([(0, .18), (.70, .18, .15), (.88, .46, .2), (.80, .72, .12), (0, .80)])), .06)
    cov = smax(smax(f.side([(-.02, .6), (-.06, 1.26, .08), (-.30, 1.33, .15), (-.75, 1.20, .5), (-1.72, .72, .3), (-1.7, .5)]), f.plan(mirrored([(.0, .19, .06), (-.45, .20, .4), (-1.0, .11, .5), (-1.75, .05, .03)])), .10), np.abs(f.Z) - .3, .02); fin = smax(f.side([(-.6, 1.0), (-.62, 1.24, .1), (-1.65, 1.02, .1), (-1.72, .60)]), np.abs(f.Z) - .022, .02)
    d = smin(smin(nose, tub, .10), pod, .10); d = smin(d, cov, .16); d = smin(d, fin, .04)
    well = smax(f.plan(mirrored([(.86, .15, .10), (.45, .27, .12), (.02, .27, .10)])), .50 - f.Y, .05); d = smax(d, -np.maximum(well, .02 - f.X * 1.), .04)
    for z0 in (1,): d, inl = inlay(d, np.maximum(f.look(fillet([(.50, .34, .05), (.80, .36, .06), (.77, .64, .05), (.50, .64, .05)]), np.abs(f.Z), f.Y), .28 - f.X), .18, .12)
    d, air = inlay(d, np.maximum(f.front(mf([(0, 1.08), (.10, 1.08, .05), (.13, 1.20, .05), (.06, 1.27, .04), (0, 1.275)])), -.22 - f.X), .12, .08)
    d = f.seam(d, np.maximum(np.abs(f.X - 1.28), .3 - f.Y), .009, .02); d, vt = inlay(d, np.maximum(np.abs((f.X + .55 + .35 * (np.abs(f.Z) - .5) + .055) % .11 - .055) - .020, np.maximum(np.maximum(f.look(fillet(rrect(-.55, .55, .20, .13, .04)), f.X, np.abs(f.Z)), .55 - f.Y), .3 - np.abs(f.Z))), .03, .015)
    # livery: white nose, dark flash along the flank
    d, wh = two_tone(d, np.minimum(np.maximum(1.62 - f.X, -(2.6 - f.X) * 0 - 1), 9)); d, dk = two_tone(d, np.minimum(np.maximum(np.maximum(1.50 - f.X, f.X - 1.60), -1), np.maximum(f.side([(.36, .30), (.30, .40), (-1.8, .40), (-1.8, .20), (.36, .20)]), .36 - np.abs(f.Z))))
    b = [solid(f, d, 'body', 5000), solid(f, inl, 'trim', 120), solid(f, air, 'trim', 40), solid(f, vt, 'trim', 200), solid(f, wh, 'white', 320), solid(f, dk, 'dark', 420)]
    b += [rbox((.44, .52, 0), (.80, .05, .46), .02, 'black'), rbox((.05, .72, 0), (.12, .45, .42), .05, 'cloth')] + driver((.22, .38, 0), .82, 'dark', (.56, .42, .10), .10, 1.12) + steering((.72, .80, 0), .10, .35)
    # halo, mirrors
    t = np.linspace(-2.2, 2.2, 13); b += [tube(np.c_[.30 + .56 * np.cos(t * .72), 1.17 - .05 * np.cos(t * .72), .30 * np.sin(t * .72) * 1.05], .030, 'black', 7), tube([(.86, 1.12, 0), (.98, .78, 0)], [.028, .045], 'black', 6)]
    b += both(rbox((.72, .93, .55), (.07, .09, .20), .025, 'body'), rbox((.683, .93, .55), (.01, .065, .16), .004, 'chrome'), tube([(.70, .80, .34), (.72, .92, .48)], .012, 'black', 5))
    # front wing: main plane, two flaps, end plates
    w = Field((1.62, 2.44), (.10, .52), (-1.30, 1.30)); sw = w.X + .16 * np.abs(w.Z) ** 1.5; el = lambda pts, z0=0.: smax(smax(w.side(pts, x=sw), np.abs(w.Z) - 1.22, .02), z0 - np.abs(w.Z), .02)
    b += [solid(w, el([(2.40, .175, .01), (2.05, .165, .02), (2.0, .19, .02), (2.38, .205, .01)]), 'dark', 280), solid(w, np.minimum(el([(2.10, .215, .01), (1.86, .30, .01), (1.87, .32, .01), (2.12, .24, .01)], .22), el([(1.93, .315, .01), (1.76, .42, .01), (1.775, .435, .01), (1.95, .34, .01)], .30)), 'white', 460)]
    b += both(rbox((1.95, .27, 1.235), (.74, .30, .028), .012, 'black', taper=lambda v: np.c_[v[:, 0], v[:, 1] * (1 - .35 * (v[:, 0] > 0)), v[:, 2]]), rbox((2.17, .27, .13), (.22, .16, .03), .012, 'white'))
    # rear wing, diffuser, rain light
    r_ = Field((-2.36, -1.55), (1.10, 1.52), (-1.02, 1.02)); q = lambda pts: smax(r_.side(pts), np.abs(r_.Z) - .97, .02); b += [solid(r_, q([(-1.62, 1.22, .02), (-1.95, 1.235, .1), (-2.10, 1.29, .01), (-1.98, 1.275, .1), (-1.64, 1.26, .02)]), 'dark', 160), solid(r_, q([(-2.02, 1.325, .01), (-2.20, 1.455, .01), (-2.215, 1.44, .01), (-2.05, 1.30, .02)]), 'white', 130)]
    b += both(rbox((-1.92, 1.13, .985), (.66, .70, .028), .012, 'black', taper=lambda v: np.c_[v[:, 0] - .10 * v[:, 1], v[:, 1:]])) + [tube([(-1.82, .58, 0), (-1.90, 1.24, 0)], .032, 'black', 7), rbox((-2.03, .50, 0), (.06, .14, .10), .02, 'tail'), rbox((-1.85, .28, 0), (.42, .04, .98), .012, 'black', M=rot('z', -.38))] + [rbox((-1.90, .28, z), (.40, .17, .016), .006, 'trim', M=rot('z', -.2)) for z in (-.42, -.21, .21, .42)]
    b += [lathe([(-.10, .055), (-.10, .075), (.12, .075)], 'steel', 12, 'x', (-2.0, .66, 0)), rbox((-.1, .19, 0), (2.7, .05, 1.36), .015, 'black')]
    # wishbones, push rods and brake ducts
    for x, y, zz, xb in ((1.45, .55, .92, 1.45), (-1.45, .60, .92, -1.40)):
        zi = .20 if x > 0 else .16
        for dy, dx in ((.13, .26), (-.17, .30)): b += both(*[tube([(xb + k * dx, y + dy * .8, zi), (x, y + dy, zz)], .017, 'black', 5) for k in (-1, 1)])
        b += both(tube([(xb, y + .22, zi), (x, y - .15, zz)], .015, 'alu', 5), disc(.20, .12, 'black', 14, 'z', (x, y, .90)))
    fw, rw = wheel(.55, .52, .33, 'five', 6, 'darkrim', deep=.07, nut='gold'), wheel(.61, .60, .33, 'five', 6, 'darkrim', deep=.09, nut='gold')
    ring = lambda r, w: [lathe([(w * .490, r * .80), (w * .5 + .006, r * .81), (w * .5 + .006, r * .845), (w * .488, r * .855)], 'amber', 30)]
    return dict(body=b, meshes=dict(wheel=fw + ring(.55, .52), rear=rw + ring(.61, .60)), wheels=car_wheels(1.45, -1.45, 1.16, .55, .55, rear='rear', y2=.61, r2=.61), decals=[((1.02, 1.2, 0), .185, (0, -1, 0), (1, 0, 0))] + [((-.28, .56, s), .15, (0, 0, -s), (0, 1, 0)) for s in (-1, 1)])


# ------------------------------------------------------------------ pickups: shared by truck and monster
def pickup(y0, zw, W, ra, zin, arch, top=.74, front_x=2.12, tris=4600):
    """Cab-over-bonnet pickup body with an open bed. y0: underside, zw: half width."""
    f = Field((-2.36, 2.36), (y0 - .05, y0 + 1.52), (-zw - .14, zw + .14)); Z2 = f.Z ** 2; Y = f.Y - y0
    d = f.side([(-2.20, 0, .05), (-2.28, .12, .06), (-2.28, .70, .05), (.95, .70, .1), (1.95, .64, .14), (front_x + .08, .52, .10), (front_x + .10, .10, .05), (front_x, 0, .04)], x=f.X + .05 * Z2 * np.sign(f.X), y=Y + .02 * Z2)
    d = smax(d, f.front(mf([(0, -.1), (zw - .06, -.1, .1), (zw, .36, .4), (zw - .05, .71, .08), (0, .9)]), y=Y), .10); d = smax(d, f.plan(mirrored([(-2.4, zw - .02, .06), (.8, zw, .8), (2.4, zw - .16, .3)])), .08); d = pads(f, d, W, arch + .10, zw - .48, zw + .10, .05, y0 + top)
    cab = f.side([(1.06, .68, .05), (.62, 1.28, .14), (.1, 1.33, .5), (-.46, 1.29, .10), (-.56, .68, .05), (-.4, .4), (.8, .4)], x=f.X + .08 * Z2 * np.sign(f.X - .2), y=Y + .025 * Z2); cab = smax(cab, f.front(mf([(0, .3), (zw - .05, .3), (zw - .08, .70, .1), (zw - .26, 1.38, .12), (0, 1.45)]), y=Y), .11); d = smin(d, cab, .05)
    bed = smax(f.box((-1.43, y0 + .75, 0), (.74, .42, zw - .16), .06), -9 * np.ones(1, np.float32), .01); d = smax(d, -bed, .03); d = arches(f, d, W, arch, zin)
    side = np.maximum(f.side([(.76, .76, .04), (.48, 1.18, .07), (-.36, 1.20, .06), (-.40, .76, .04)], y=Y), zw * .5 - np.abs(f.Z)); ws = np.maximum(f.front(mf([(0, .765), (zw - .22, .765, .05), (zw - .36, 1.20, .06), (0, 1.22)]), y=Y), .45 - f.X); rw = np.maximum(f.front(mf([(0, .84), (zw - .34, .84, .06), (zw - .40, 1.18, .06), (0, 1.19)]), y=Y), f.X + .38); d, glass = inlay(d, np.maximum(np.minimum(np.minimum(side, ws), np.maximum(rw, -.8 - f.X)), cab - .03), .035, .014)
    d = f.seam(d, np.maximum(np.abs(f.side([(.80, .10, .05), (.86, .66, .05), (.80, .74, .02), (-.46, .74, .02), (-.46, .10, .05)], y=Y)), .6 - np.abs(f.Z)), .011, .026); d = f.seam(d, np.maximum(np.abs(f.plan(mirrored([(1.04, 0), (1.02, zw - .16, .05), (1.98, zw - .24, .08), (2.0, 0)]))), y0 + .45 - f.Y), .011, .024); d = f.seam(d, np.maximum(np.maximum(np.abs(f.X + .61), .6 - np.abs(f.Z)), Y - .72), .011, .026)
    d, gr = inlay(d, np.maximum(f.front(mf([(0, .16), (zw - .20, .16, .05), (zw - .20, .50, .05), (0, .50)]), y=Y), 1.7 - f.X), .07, .04); d, tail = inlay(d, np.maximum(f.look(fillet([(zw - .26, .28, .02), (zw - .10, .28, .02), (zw - .10, .58, .02), (zw - .26, .58, .02)]), np.abs(f.Z), Y), f.X + 2.05), .04, .006); return f, d, glass, gr, tail


def truck():
    W = [(1.38, .74), (-1.38, .74)]; f, d, glass, gr, tail = pickup(.74, 1.06, W, .74, .70, .785, .88); fl = .80 - np.abs(f.Z)
    d, wh = two_tone(d, np.maximum(f.side([(2.4, 1.18), (.4, 1.10, .3), (-2.4, 1.28), (-2.4, 1.13), (.4, .97, .3), (2.4, 1.08)]), fl)); b = [solid(f, d, 'body', 4600), solid(f, glass, 'glass', 460), solid(f, gr, 'trim', 90), solid(f, tail, 'tail', 60), solid(f, wh, 'white', 260)]
    b += [rbox((2.13, y, 0), (.05, .035, 1.60), .012, 'chrome') for y in (.965, 1.06, 1.155)] + both(*lamp((2.17, 1.06, .72), .14)) + both(*lamp((2.135, .87, .82), .055, 'black', 'amber', .04))
    # chassis, axles, bumper with winch, bull bar, side steps
    b += both(rbox((0, .70, .42), (3.9, .14, .12), .03, 'black')) + [q for x, y in W for q in (tube([(x, y, -.95), (x, y, .95)], .075, 'black', 8), ball((x, y, .12), .17, 'steel', 10, 6))] + both(*[q for x, y in W for q in damper((x * .94, y + .05, .66), (x * .88, y + .52, .52), .075, 'dark')])
    b += [rbox((2.30, .80, 0), (.22, .20, 1.86), .05, 'black'), disc(.075, .40, 'steel', 12, 'z', (2.38, .93, 0)), rbox((-2.30, .82, 0), (.16, .16, 1.90), .04, 'black')] + both(rbox((2.38, .93, .24), (.18, .16, .05), .02, 'black'), tube([(2.36, .86, .62), (2.42, 1.22, .62), (2.34, 1.36, .50), (2.34, 1.36, 0)], .036, 'chrome', 7, round_=.10), tube([(2.40, 1.12, .62), (2.40, 1.12, 0)], .028, 'chrome', 6), rbox((.12, .66, 1.12), (1.10, .05, .17), .02, 'black'), rbox((2.42, .80, .72), (.03, .10, .09), .02, 'red'))
    # bed: roll bar with lamps, spare wheel, snorkel, mirrors, roof basket
    b += both(tube([(-.80, 1.42, .86), (-.80, 2.13, .70), (-.80, 2.13, 0)], .045, 'chrome', 8, round_=.16), tube([(-.80, 2.02, .72), (-1.80, 1.46, .82)], .036, 'chrome', 7), rbox((.70, 1.62, 1.10), (.15, .17, .20), .05, 'black', 2), rbox((.625, 1.62, 1.105), (.012, .12, .15), .004, 'chrome')) + [q for z in (-.48, -.16, .16, .48) for q in lamp((-.70, 2.245, z), .105)]
    b += [p.moved(rot('x', PI / 2) @ rot('z', .3), (-1.50, 1.36, 0)) for p in tyre(.50, .26, .26, 18, 0).__class__ and [tyre(.50, .26, .26, 20, 0)] + lugs(.485, .25, 14, size=(.13, .05), rows=2) + [lathe([(-.06, .26), (.05, .24), (.05, .09), (.10, .08), (.10, 0)], 'steel', 14)]]
    b += [tube([(1.02, 1.40, 1.02), (.90, 1.62, 1.02), (.60, 2.12, .84), (.62, 2.22, .84)], .045, 'black', 7, round_=.08), rbox((.67, 2.25, .84), (.13, .12, .10), .03, 'black')]
    b += [rbox((-.02, .70, -.40), (.7, .16, .3), .04, 'steel')] + [q for x, y in W for q in liner(x, y, .775, .705, 1.10)]
    return dict(body=b, meshes=dict(wheel=wheel(.74, .56, .42, 'star', 6, 'rim', 'off', deep=.08, blocks=(15, 2))), wheels=car_wheels(1.38, -1.38, 1.16, .74, .74), decals=[((.06, 2.2, 0), .34, (0, -1, 0), (1, 0, 0))] + [((.16, 1.09, s), .23, (0, 0, -s), (0, 1, 0)) for s in (-1, 1)])


def monster():
    W = [(1.45, 1.0), (-1.45, 1.0)]; f, d, glass, gr, tail = pickup(1.58, 1.14, W, 1.0, .70, 1.06); d_ = f.Y - 1.58; fl = .75 - np.abs(f.Z)
    # flames from the nose along bonnet and flanks
    fx = f.X; tongue = lambda c, w, tip, v: np.maximum(np.abs(v - c - .035 * np.sin(fx * 5)) - w * np.clip((fx - tip) / (2.3 - tip), 0, 1) ** .8, tip - fx); az = np.abs(f.Z)
    flank = np.minimum(np.minimum(np.minimum(tongue(.14, .10, -.1, d_), tongue(.34, .13, -.75, d_)), tongue(.54, .11, .15, d_)), 1.72 - fx); top = np.minimum(np.minimum(np.minimum(tongue(0, .16, 1.12, az), tongue(.36, .15, 1.24, az)), tongue(.72, .15, 1.10, az)), 1.92 - fx); d, wh = two_tone(d, np.minimum(np.maximum(flank, fl), np.maximum(np.maximum(top, .55 - d_), .02 - (f.X - 1.05))))
    b = [solid(f, d, 'body', 4600), solid(f, glass, 'glass', 460), solid(f, gr, 'trim', 90), solid(f, tail, 'tail', 60), solid(f, wh, 'amberpaint', 900)]
    b += [rbox((2.13, 1.58 + y, z), (.05, .30, .035), .012, 'chrome') for y in (.33,) for z in np.linspace(-.44, .44, 7)] + both(*lamp((2.12, 1.91, .74), .15)) + [rbox((2.26, 1.66, 0), (.16, .16, 1.9), .05, 'chrome'), rbox((-2.28, 1.68, 0), (.14, .14, 2.0), .05, 'chrome')]
    # tube chassis, axles, links, dampers in pairs
    b += both(tube([(1.95, 1.42, .40), (.9, 1.18, .46), (-.9, 1.18, .46), (-1.95, 1.42, .40)], .065, 'alu', 8, round_=.3), tube([(1.95, 1.60, .52), (-1.95, 1.60, .52)], .05, 'alu', 7), *[tube([(x, 1.60, .52), (x2, 1.18, .46)], .040, 'alu', 6) for x, x2 in ((1.7, .9), (.5, .9), (.5, -.1), (-.5, -.1), (-.5, -.9), (-1.7, -.9))])
    for x, y in W:
        s = np.sign(x); b += [tube([(x, y, -1.05), (x, y, 1.05)], .10, 'black', 9), ball((x, y, 0), .25, 'steel', 12, 8), tube([(x, y, 0), (s * .35, 1.12, 0)], .045, 'steel', 7)] + both(tube([(x, y - .06, .55), (s * .55, 1.10, .46)], .036, 'chrome', 6), *damper((x + .16, y + .06, .74), (x - .02 * s, y + .74, .60), .085, 'dark'), *damper((x - .16, y + .06, .74), (x - .26 * s, y + .74, .60), .085, 'dark'))
    b += [rbox((.12, 1.24, 0), (.9, .30, .56), .08, 'steel'), rbox((1.02, 2.30, 0), (.55, .16, .52), .05, 'black'), lathe([(0, .17), (.10, .19), (.14, .16), (.15, 0)], 'chrome', 14, 'y', (1.02, 2.38, 0))]      # blown engine through the bonnet
    b += both(*[tube([(1.18 - .16 * i, 2.26, .24), (1.20 - .16 * i, 2.40, .40), (1.12 - .16 * i, 2.52, .47)], .034, 'chrome', 6, round_=.06) for i in range(3)], tube([(-.80, 2.28, .92), (-.80, 3.02, .74), (-.80, 3.02, 0)], .05, 'chrome', 8, round_=.18), tube([(-.80, 2.90, .77), (-2.0, 2.32, .90)], .042, 'chrome', 7), rbox((.70, 2.46, 1.18), (.15, .17, .20), .05, 'dark', 2)) + [q for z in (-.51, -.17, .17, .51) for q in lamp((-.70, 3.13, z), .105)]
    b += both(tube([(-1.2, 1.55, .66), (-1.15, 2.4, .66), (-1.15, 3.0, .66)], .055, 'chrome', 8, round_=.1)) + [q for x, y in W for q in liner(x, y, 1.052, .705, 1.18, a0=.25, a1=PI - .25)]
    return dict(body=b, meshes=dict(wheel=wheel(1.0, .84, .50, 'star', 8, 'dark', 'off', deep=.14, blocks=(16, 2), tris=560, nut='chrome', brake=False)), wheels=car_wheels(1.45, -1.45, 1.36, 1.0, 1.0), decals=[((.08, 3.1, 0), .36, (0, -1, 0), (1, 0, 0))] + [((-1.45, 2.18, s), .001, (0, 0, -s), (0, 1, 0)) for s in ()])


# ------------------------------------------------------------------ dune buggy
def buggy():
    f = Field((-1.75, 2.24), (.26, 1.20), (-.90, .90)); Z2 = f.Z ** 2
    d = f.side([(-1.55, .40, .1), (-1.62, .74, .15), (-1.15, .88, .2), (-.55, .80, .4), (.10, .86, .2), (.36, 1.05, .10), (.62, .98, .15), (1.45, .84, .6), (2.02, .68, .16), (2.12, .50, .08), (1.9, .32, .1), (-1.3, .32, .1)], x=f.X + .22 * Z2 * (f.X > 0), y=f.Y + .10 * Z2); d = smax(d, f.plan(mirrored([(-1.7, .60, .2), (-1.0, .80, .3), (.2, .82, .5), (1.0, .56, .5), (2.2, .50, .3)])), .20)
    d = smax(d, -smax(f.side([(-1.05, .52, .10), (-1.18, 1.3), (.26, 1.3), (.20, .95, .05), (.12, .52, .10)]), np.abs(f.Z) - .66, .08), .06); d = smax(d, -f.ball((1.12, .98, 0), 1, (.43, .16, .43)), .04)
    d, st = two_tone(d, np.maximum(np.maximum(np.abs(f.Z) - .64, .48 - np.abs(f.Z)), .60 - f.Y)); b = [solid(f, d, 'body', 3400), solid(f, st, 'white', 420)]
    g = Field((.70, 2.16), (.36, 1.18), (.62, 1.24)); fen = np.maximum(np.maximum(np.abs(g.cyl_z(1.42, .47, .60 + 0)) - .035, g.look(fillet([(.4, .46), (.52, .9, .1), (1.4, 1.3), (2.2, 1.0), (2.2, .62)]), g.X, g.Y)), smax(np.abs(g.Z - .95) - .24, -9 * np.ones(1, np.float32), .01)); fen = smin(fen, smax(np.abs(g.cyl_z(1.42, .47, .60)) - .05, np.abs(g.Z - 1.19) - .02, .02) + 9 * (g.Y < .60), .03); b += both(solid(g, smax(fen, g.Y * 0 - 1, .01), 'body', 420, sym=False)) + both(tube([(1.42, 1.04, .60), (1.35, .78, .45)], .025, 'black', 6))
    # seats, driver, dash
    for z in (-.33, .33): b += [rbox((-.55, .62, z), (.52, .16, .50), .06, 'black', 2), rbox((-.86, .92, z), (.15, .66, .48), .06, 'black', 2, rot('z', .22)), rbox((-.95, 1.28, z), (.12, .18, .28), .05, 'black', 1, rot('z', .22)), rbox((-.775, .92, z), (.04, .50, .13), .015, 'dark', M=rot('z', .22))]
    b += driver((-.60, .60, .33), .92, 'dark', (.50, .52, .12), .10) + steering((-.06, 1.06, .33), .15, .45) + [rbox((.17, .93, 0), (.10, .16, 1.18), .04, 'black')] + [disc(.045, .02, 'chrome', 10, 'x', (.115, .95, z)) for z in (-.1, .02, .14)] + [tube([(-.35, .60, 0), (-.28, .92, 0)], .016, 'chrome', 5), ball((-.28, .94, 0), .035, 'red', 8, 6)]
    # roll cage with light bar
    c = lambda P, r=.036, rr=.12: tube(P, r, 'dark', 7, round_=rr); b += both(c([(-1.12, .78, .70), (-1.06, 1.74, .56), (-1.06, 1.74, 0)], .042, .18), c([(-1.06, 1.72, .53), (-.10, 1.66, .50), (.48, .92, .62)], .040, .22), c([(-1.06, 1.60, .58), (-1.62, .92, .56), (-2.06, .78, .46)], .036, .1), c([(-.10, 1.655, .50), (-.10, 1.655, 0)], .034), c([(-1.10, 1.02, .68), (.42, .98, .64)], .030), c([(-1.06, 1.74, .10), (-1.62, .95, .52)], .026)) + [rbox((-.40, 1.73, 0), (.62, .03, .98), .012, 'body')]
    b += [rbox((-.10, 1.75, 0), (.07, .05, .98), .02, 'black')] + [q for z in (-.36, -.12, .12, .36) for q in lamp((-.04, 1.845, z), .092, 'black')] + both(*lamp((2.02, .86, .40), .125), tube([(1.92, .66, .40), (1.97, .78, .40)], .025, 'black', 5), *lamp((-1.70, .86, .60), .06, 'black', 'tail', .04, BACK))
    # flat-four engine in the open: case, finned cylinders, fan housing, twin carburettors, stinger exhaust
    b += [rbox((-1.80, .62, 0), (.46, .36, .44), .08, 'steel', 2), rbox((-1.72, .98, 0), (.16, .42, .52), .07, 'black', 2), lathe([(0, .16), (.05, .16), (.06, .13), (.02, .11), (.02, 0)], 'alu', 14, 'x', (-1.80, 1.0, 0), 38).moved(BACK, (-3.60, 0, 0)), disc(.085, .06, 'black', 12, 'x', (-2.02, .72, 0)), disc(.055, .05, 'black', 10, 'x', (-2.0, 1.0, 0))]
    b += both(*[disc(.135 if i % 2 else .10, .035, 'alu', 10, 'z', (x, .62, .26 + i * .034)) for x in (-1.68, -1.92) for i in range(7)], rbox((-1.80, .62, .535), (.42, .24, .08), .03, 'dark'), disc(.115, .13, 'chrome', 14, 'y', (-1.80, 1.02, .37)), disc(.045, .24, 'alu', 8, 'y', (-1.80, .86, .37)), *[tube([(x, .52, .44), (x - .05, .40, .40), (-2.12, .44, .16), (-2.22, .66, .07)], .034, 'chrome', 6, round_=.08) for x in (-1.68, -1.92)]) + [tube([(-2.18, .62, 0), (-2.24, .80, 0), (-2.34, 1.16, 0)], [.06, .075, .095], 'chrome', 10), disc(.088, .02, 'trim', 10, 'x').moved(rot('z', PI / 2 + .25), (-2.342, 1.165, 0))]
    # suspension, bumpers, skid plate, spare wheel in its dish
    b += both(*[tube([(1.42, .46 + dy, .28), (1.42, .46 + dy * .8, .86)], .032, 'black', 6) for dy in (-.09, .09)], *damper((1.40, .44, .72), (1.36, .88, .48), .07, 'dark'), tube([(-.72, .46, .52), (-1.32, .607, .82)], .055, 'black', 7), *damper((-1.26, .60, .74), (-1.18, 1.10, .60), .07, 'dark'), tube([(-1.75, .58, .10), (-1.32, .607, .90)], .035, 'steel', 6), tube([(2.02, .38, .30), (2.24, .46, .30), (2.24, .46, 0)], .038, 'chrome', 7, round_=.07), tube([(2.0, .60, .30), (2.24, .66, .30), (2.24, .66, 0)], .038, 'chrome', 7, round_=.07), tube([(2.24, .46, .30), (2.24, .66, .30)], .030, 'chrome', 6), tube([(-1.9, .40, .30), (-2.36, .46, .34), (-2.36, .46, 0)], .034, 'chrome', 7, round_=.08))
    b += [rbox((1.90, .36, 0), (.50, .03, .60), .012, 'alu', M=rot('z', .45))] + [p.moved(rot('x', -PI / 2), (1.12, .99, 0)) for p in [tyre(.36, .22, .21, 20, 2), lathe([(-.05, .21), (.06, .19), (.05, 0)], 'white', 16)]] + [rbox((1.12, 1.095, z), (.74, .02, .045), .008, 'dark') for z in (-.27, .27)]
    b += [tube([(-1.06, 1.72, -.5), (-1.12, 2.2, -.52), (-1.22, 2.55, -.53)], .010, 'black', 5), grid_part([[(-1.12, 2.28, -.52), (-1.36, 2.32, -.56), (-1.60, 2.33, -.50)], [(-1.20, 2.48, -.53), (-1.40, 2.50, -.57), (-1.63, 2.46, -.50)]], 'amberpaint'), grid_part([[(-1.12, 2.28, -.52), (-1.36, 2.32, -.56), (-1.60, 2.33, -.50)], [(-1.20, 2.48, -.53), (-1.40, 2.50, -.57), (-1.63, 2.46, -.50)]], 'amberpaint', flip=True)]
    lug = lambda r, w, n, rows, tr: wheel(r, w, r * .52, 'steel', 8, 'white', 'off', deep=.05, blocks=(n, rows), brake=False, tris=tr)
    return dict(body=b, meshes=dict(wheel=wheel(.46, .30, .28, 'steel', 8, 'white', deep=.04, brake=False, tris=360), rear=lug(.607, .56, 16, 2, 360)), wheels=car_wheels(1.42, -1.32, .98, .46, .46, rear='rear', z2=1.08, y2=.607, r2=.607), decals=[((1.12, 1.2, 0), .175, (0, -1, 0), (1, 0, 0))] + [((-.42, .58, s), .20, (0, 0, -s), (0, 1, 0)) for s in (-1, 1)], decal_on=[p for p in b if p.mat in ('body', 'white')])
