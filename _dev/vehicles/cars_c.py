"""Mars rover, speedboat, hovercraft, bumper car, snowmobile, bobsleigh."""
from cars_b import *


def ring_sd(f, a, b, rc, yc, rh, rv):
    """Fat ring round a rounded rectangle in plan (bumpers)."""
    q = f.look(fillet(rrect(0, 0, a, b, rc), rc, 12), f.X, f.Z); return (np.sqrt((q / rh) ** 2 + ((f.Y - yc) / rv) ** 2) - 1) * min(rh, rv)


# ------------------------------------------------------------------ Mars rover
def rover():
    f = Field((-1.60, 1.62), (.76, 1.56), (-.98, .98)); d = f.box((.03, 1.17, 0), (1.32, .30, .78), .09); d = smax(d, f.side([(-1.4, .95, .06), (-1.4, 1.6), (1.5, 1.6), (1.5, 1.05, .05), (1.2, .85, .06), (-1.25, .85, .06)]), .04)
    for x in (-.55, .45): d = f.seam(d, np.abs(f.X - x), .010, .02)
    foil = lambda x, a: np.maximum(f.look(fillet(rrect(x, 1.12, a, .15, .03)), f.X, f.Y), .5 - np.abs(f.Z)); d, go = inlay(d, np.minimum(foil(-.05, .36), foil(.88, .28)), .03, .008)
    b = [solid(f, d, 'white', 1500), solid(f, go + .006 * np.sin(f.X * 38) * np.sin(f.Y * 41 + f.X * 9), 'gold', 900, longest=.12)]
    # deck in the player's colour with solar panels, instrument boxes and the calibration target
    g = Field((-1.72, 1.60), (1.44, 1.64), (-1.08, 1.08)); k = smax(g.plan(mirrored([(1.52, 0), (1.50, .78, .10), (1.20, 1.0, .10), (-1.45, 1.0, .12), (-1.60, .80, .10), (-1.60, 0)])), np.abs(g.Y - 1.53) - .05, .035)
    pan = np.minimum(g.look(fillet(rrect(.62, .74, .50, .17, .02)), g.X, np.abs(g.Z)), g.look(fillet(rrect(-1.12, .62, .34, .27, .02)), g.X, np.abs(g.Z))); k, sol = inlay(k, np.maximum(pan, 1.5 - g.Y), .02, .006); b += [solid(g, k, 'body', 700), solid(g, sol, 'panel', 200)]
    b += both(*[rbox((.12 + .125 * i, 1.578, .74), (.008, .006, .33), .002, 'alu') for i in range(1, 8)], *[rbox((-1.46 + .113 * i, 1.578, .62), (.008, .006, .53), .002, 'alu') for i in range(1, 6)], rbox((.62, 1.579, .74), (.98, .006, .008), .002, 'alu'), rbox((-1.12, 1.579, .62), (.66, .006, .008), .002, 'alu'), rbox((-.05, 1.545, .985), (2.5, .035, .02), .008, 'white'))
    b += [rbox((.40, 1.64, -.12), (.34, .14, .30), .03, 'white', 2), rbox((.40, 1.72, -.12), (.20, .03, .16), .01, 'alu'), disc(.09, .04, 'gold', 14, 'y', (.86, 1.60, -.30)), disc(.035, .08, 'black', 8, 'y', (.86, 1.62, -.30)), rbox((1.0, 1.615, .04), (.20, .08, .24), .02, 'alu'), rbox((-1.50, 1.62, 0), (.14, .10, .5), .02, 'alu')]
    b += [tube([(1.38, 1.52, z), (1.44, 1.42, z)], .035, 'black', 8) for z in (-.35, .35)] + [ball((1.45, 1.38, z), .045, 'glass', 8, 6) for z in (-.35, .35)]
    # camera mast
    b += [lathe([(1.56, .13), (1.60, .13), (1.62, .085), (2.02, .075), (2.04, .10), (2.12, .10), (2.14, .07), (2.44, .062), (2.46, .11), (2.54, .11), (2.55, 0)], 'alu', 12, 'y', (1.05, 0, .50)), tube([(.98, 1.58, .42), (.97, 2.0, .42), (1.0, 2.42, .43)], .014, 'black', 5), rbox((1.10, 2.68, .50), (.36, .26, .66), .05, 'white', 2), rbox((1.10, 2.835, .50), (.26, .06, .24), .02, 'alu'), rbox((1.285, 2.68, .50), (.02, .20, .60), .01, 'black')]
    for z, r in ((.31, .085), (.69, .085), (.50, .050)): b += [lathe([(0, r * 1.15), (.07, r * 1.15), (.075, r * .9), (.045, r * .8)], 'black', 14, 'x', (1.29, 2.69, z)), ball((1.315, 2.69, z), r * .80, 'glass', 10, 6, (.5, 1, 1))]
    # dish, whips, power unit with fins
    M = rot('z', .42) @ rot('x', -.45); at = (-.30, 1.92, -.58); b += [tube([(-.30, 1.57, -.58), (-.30, 1.86, -.58)], .045, 'alu', 8), ball((-.30, 1.87, -.58), .07, 'steel', 8, 6)]
    b += [q.moved(M, at) for q in [lathe([(0, 0), (.0, .10), (.05, .27), (.12, .41), (.135, .425), (.14, .41), (.075, .27), (.03, .10), (.025, 0)], 'white', 20, 'y'), disc(.045, .05, 'gold', 10, 'y', (0, .27, 0))] + [tube([(.36 * math.cos(a), .12, .36 * math.sin(a)), (.0, .27, .0)], .010, 'alu', 4) for a in (0, TAU / 3, 2 * TAU / 3)]]
    b += [tube([(-.92, 1.57, .30), (-.92, 2.44, .30)], [.022, .010], 'black', 6), disc(.045, .06, 'alu', 8, 'y', (-.92, 1.60, .30)), tube([(-.72, 1.57, -.20), (-.72, 2.02, -.20)], .03, 'white', 8)]; R = rot('z', .95)
    b += [q.moved(R, (-1.72, 1.40, 0)) for q in [lathe([(-.42, 0), (-.42, .17), (-.38, .21), (.38, .21), (.42, .17), (.42, 0)], 'darkrim', 16, 'y')] + [rbox((0, 0, 0), (.70, .72, .018), .006, 'steel', M=rot('y', PI * i / 4)) for i in range(4)] + [disc(.24, .04, 'alu', 16, 'y', (0, y, 0)) for y in (-.2, .2)]] + both(tube([(-1.30, 1.10, .22), (-1.62, 1.22, .14)], .035, 'alu', 6))
    # robot arm: shoulder, folded links, turret with tools
    b += [disc(.12, .20, 'gold', 14, 'y', (1.44, 1.02, .46)), tube([(1.50, 1.08, .46), (1.62, 1.14, -.42)], .055, 'alu', 8), disc(.09, .18, 'gold', 12, 'y', (1.62, 1.10, -.42)), tube([(1.62, 1.00, -.42), (1.66, .92, .22)], .048, 'alu', 8), disc(.075, .16, 'gold', 12, 'y', (1.66, .93, .24)), disc(.17, .16, 'steel', 14, 'x', (1.74, .92, .28)), disc(.055, .16, 'black', 8, 'x', (1.84, 1.0, .28)), rbox((1.82, .86, .34), (.12, .10, .10), .02, 'white'), rbox((1.82, .88, .20), (.14, .06, .06), .015, 'orange')]
    # rocker-bogie suspension
    leg = lambda P, r=.055: tube(P, r, 'alu', 8, round_=.08)
    b += both(leg([(.32, 1.06, 1.0), (1.02, 1.02, 1.0), (1.42, .84, .98), (1.5, .50, .98)]), leg([(.32, 1.06, 1.0), (-.72, .84, 1.0)]), leg([(-.72, .84, 1.0), (-.12, .74, .99), (0, .50, .98)]), leg([(-.72, .84, 1.0), (-1.32, .76, .99), (-1.45, .50, .98)]), disc(.13, .26, 'gold', 14, 'z', (.32, 1.06, .95)), disc(.10, .20, 'gold', 12, 'z', (-.72, .84, 1.0)), *[disc(.095, .16, 'gold', 12, 'z', (x, .50, 1.0)) for x in (1.5, 0, -1.45)], *[disc(.07, .16, 'white', 10, 'y', (x, .86, .98)) for x in (1.45, -1.36)], tube([(.32, 1.20, .80), (-.40, 1.34, .82)], .025, 'steel', 5))
    # wheel: thin aluminium drum with curved cleats and flexible spokes
    r, w = .5, .42; h = w / 2; wh = [lathe([(-h, r * .84), (-h, r * .93), (-h * .92, r * .955), (h * .92, r * .955), (h, r * .93), (h, r * .84), (h * .86, r * .86), (h * .80, r * .90), (-h * .8, r * .90), (-h, r * .84)], 'alu', 28)]
    for i in range(18): a = TAU * i / 18; wh.append(tube([(r * .968 * math.cos(a + o), r * .968 * math.sin(a + o), z) for z, o in ((-h * .98, -.09), (0, .09), (h * .98, -.09))], .020, 'steel', 4))
    for i in range(6): a = TAU * i / 6; wh.append(tube([(r * k * math.cos(a + o), r * k * math.sin(a + o), z) for k, o, z in ((.20, 0, .12), (.45, .22, .13), (.70, .28, .11), (.90, .20, .08))], [.034, .026, .024, .034], 'steel', 5))
    wh += [lathe([(-.16, .10), (.10, .12), (.15, .10), (.17, .05), (.17, 0)], 'gold', 14), disc(r * .5, .02, 'black', 14, 'z', (0, 0, -.10))]
    W = [dict(m='wheel', p=[x, .5, s * 1.24], r=.5, f=x > 1) for x in (1.5, 0., -1.45) for s in (-1, 1)]
    return dict(body=b, meshes=dict(wheel=wh), wheels=W, decals=[((-.33, 1.7, .32), .27, (0, -1, 0), (1, 0, 0))], decal_on=[p for p in b if p.mat == 'body'])


# ------------------------------------------------------------------ speedboat (waterline at Y = 0)
def boat():
    f = Field((-2.36, 2.66), (-.46, .86), (-1.14, 1.14)); X, Y, az = f.X, f.Y, np.abs(f.Z); u = np.clip((X + .4) / 3.0, 0, 1); beam = 1.04 * (1 - u ** 2.6) + .02 - .05 * np.clip((-X - 1.2) / 1.1, 0, 1); sheer = .50 + .16 * u ** 1.6; t = np.clip((Y + .42) / .9, 0, 1)
    keel = -.40 + .62 * np.clip((X - .9) / 1.7, 0, 1) ** 2.2; side_ = (az - beam * (.70 + .30 * t ** .8)) * .86; vee = (keel + az * (.26 + .30 * u) - Y) * .92; d = smax(smax(side_, vee, .04), smax(Y - sheer - .05 * (1 - (az / 1.05) ** 2), -2.22 - X + .10 * (Y - .2), .06), .07); d = smax(d, X - 2.58, .05)
    for y in (.02, -.12): d = smin(d, np.maximum(np.maximum(np.abs(side_) - .028, np.abs(Y - y - .16 * u ** 2) - .016), np.maximum(X - 2.1, -2.15 - X)), .02)
    cock = smax(f.plan(mirrored([(.42, 0), (.36, .60, .16), (.02, .78, .15), (-1.72, .78, .16), (-1.76, 0)])), .16 - Y, .05); d = smax(d, -cock, .04); d, inn = two_tone(d, np.maximum(cock - .07, Y - .50), .03)
    d, deck = two_tone(d, sheer - .035 - Y, .05); d, boot = two_tone(d, np.maximum(np.abs(Y - .035 - .10 * u ** 2) - .045, .3 - az), .03)
    deck, pl = two_tone(deck, np.maximum(np.minimum(np.abs(az - .26), np.abs(az - .52)) - .012, np.maximum(.55 - X, X - 2.2)), .02); deck, wst = two_tone(deck, np.maximum(np.abs(az) - .10, 1.75 - X), .02)
    b = [solid(f, d, 'white', 2600), solid(f, deck, 'body', 1700), solid(f, boot, 'dark', 420), solid(f, inn, 'cream', 420), solid(f, pl, 'white', 300), solid(f, wst, 'white', 60)]
    # wrap-around windscreen
    g = Field((-.32, .62), (.46, 1.06), (-.90, .90)); arc = g.X + .62 * g.Z ** 2 + .62 * (g.Y - .56); sh = np.maximum(np.abs(arc - .36) - .022, np.maximum(g.Y - .94 + .16 * np.abs(g.Z), .5 - g.Y)); b.append(solid(g, smax(sh, np.abs(g.Z) - .80, .02), 'glass', 260))
    z = np.linspace(-.80, .80, 13); y = .945 - .16 * np.abs(z); b.append(tube(np.c_[.36 - .62 * z ** 2 - .62 * (y - .56), y, z], .020, 'chrome', 6)); b += both(tube([(-.031, .55, .80), (-.196, .817, .80)], .020, 'chrome', 6))
    # dash, wheel, seats, driver, sun pad
    b += [rbox((.10, .50, 0), (.20, .18, 1.10), .06, 'wood', 2)] + [disc(.05, .03, 'chrome', 10, 'x', (-.005, .52, z)) for z in (.20, .33, .46)] + steering((-.10, .56, .34), .14, .35, 'white')
    seat = lambda x, z, m: [rbox((x, .30, z), (.46, .22, .54), .08, m, 2), rbox((x - .25, .54, z), (.15, .50, .54), .07, m, 2, rot('z', .16)), rbox((x - .19, .56, z), (.05, .34, .16), .02, 'dark', M=rot('z', .16))]
    b += seat(-.56, .34, 'white') + seat(-.56, -.34, 'white') + [rbox((-1.42, .36, 0), (.52, .26, 1.40), .10, 'white', 2), rbox((-1.42, .495, 0), (.40, .02, 1.16), .01, 'dark')] + driver((-.58, .34, .34), .86, 'dark', (.46, .36, .12), .02)
    # rail, cleats, lamps, rub rail, flag
    zs = lambda x: 1.04 * (1 - np.clip((x + .4) / 3.0, 0, 1) ** 2.6) + .02; sy = lambda x: .50 + .16 * np.clip((x + .4) / 3.0, 0, 1) ** 1.6; px = np.linspace(.75, 2.36, 9)
    b += both(tube([(x, sy(x) + .20, max(zs(x) - .15, .0)) for x in px], .020, 'chrome', 6), tube([(.62, sy(.62) + .03, zs(.62) - .13), (.75, sy(.75) + .20, zs(.75) - .15)], .020, 'chrome', 6), *[tube([(x, sy(x), zs(x) - .13), (x, sy(x) + .20, zs(x) - .15)], .014, 'chrome', 5) for x in (1.2, 1.7, 2.1)], *[tube([(x - .09, sy(x) + .075, z), (x + .09, sy(x) + .075, z)], .017, 'chrome', 5) for x, z in ((-1.95, .80), (.62, .72))])
    rx = np.linspace(-2.2, 2.50, 20); b += both(tube([(x, sy(x) - .065, max(zs(x) + .012 - .05 * np.clip((-x - 1.2) / 1.1, 0, 1), .0)) for x in rx], .026, 'chrome', 6)); b += [rbox((2.34, .74, .07), (.10, .06, .07), .02, 'head'), rbox((2.34, .74, -.07), (.10, .06, .07), .02, 'tail'), tube([(-2.05, .55, -.62), (-2.18, 1.22, -.62)], .014, 'chrome', 6)]
    P = [[(-2.15 - .02 * k - x, 1.18 - .22 * k - .03 * math.sin(x * 9), -.62 + .045 * math.sin(x * 10)) for x in np.linspace(0, .42, 5)] for k in (0, 1)]; b += [grid_part(P, 'body'), grid_part(P, 'body', flip=True)]
    # outboard: cowl with stripe, midsection, cavitation plate, propeller
    o = Field((-2.92, -2.16), (.30, 1.20), (-.34, .34)); c = smax(smax(o.side([(-2.80, .42, .08), (-2.86, .92, .16), (-2.62, 1.10, .14), (-2.30, 1.04, .10), (-2.24, .44, .06)]), np.abs(o.Z) - .25, .20), o.Y - 1.12, .05); c, cs = two_tone(c, np.maximum(np.abs(o.Y - .60 + .12 * (o.X + 2.5)) - .035, .1 - np.abs(o.Z)))
    b += [solid(o, c, 'dark', 620), solid(o, cs, 'white', 160), rbox((-2.52, .40, 0), (.44, .07, .40), .03, 'black'), rbox((-2.34, .34, 0), (.22, .34, .42), .04, 'black'), rbox((-2.54, .08, 0), (.24, .62, .14), .05, 'black'), rbox((-2.60, -.10, 0), (.44, .035, .28), .012, 'black'), lathe([(-.24, 0), (-.20, .05), (.10, .08), (.24, .06), (.30, 0)], 'black', 10, 'x', (-2.60, -.26, 0))]
    b += [rbox((-2.86, -.26 + .10 * math.cos(TAU * i / 3), .10 * math.sin(TAU * i / 3)), (.02, .26, .09), .008, 'alu', M=rot('x', TAU * i / 3) @ rot('y', .5)) for i in range(3)]
    return dict(body=b, wheels=[], decals=[((1.24, .9, 0), .25, (0, -1, 0), (1, 0, 0))] + [((-1.05, .29, s), .17, (0, 0, -s), (0, 1, 0)) for s in (-1, 1)], decal_on=b[:6])


# ------------------------------------------------------------------ hovercraft
def hover():
    f = Field((-2.24, 2.24), (.0, .66), (-1.30, 1.30), .015); a, bb, rc = 1.86, .93, .84; seg = 26; P = fillet(rrect(0, 0, a, bb, rc), rc, 16); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.r_[P, P[:1]], axis=0), axis=1))]
    # way round the skirt: position of the nearest point on the outline
    best = np.full((len(f.ax[0]), len(f.ax[2])), 9., np.float32); way = np.zeros_like(best); gx, gz = f.ax[0][:, None], f.ax[2][None]
    for i in range(len(P)):
        p, q = P[i], P[(i + 1) % len(P)]; e = q - p; t = np.clip(((gx - p[0]) * e[0] + (gz - p[1]) * e[1]) / max(e @ e, 1e-9), 0, 1); dd = np.hypot(gx - p[0] - t * e[0], gz - p[1] - t * e[1]); m = dd < best; best = np.where(m, dd, best); way = np.where(m, L[i] + t * (L[i + 1] - L[i]), way)
    fold = np.abs(np.sin(PI * seg * way[:, None, :] / L[-1])) ** .45; q = f.look(P, f.X, f.Z); d = (np.sqrt((q / (.20 + .075 * fold)) ** 2 + ((f.Y - .30) / (.26 + .04 * fold)) ** 2) - 1) * .22; b = [solid(f, d, 'rubber', 5000, relax=1, longest=0)]
    g = Field((-2.06, 2.06), (.46, .80), (-1.16, 1.16)); D = .68; k = smax(g.look(fillet(rrect(0, 0, 1.93, 1.0, .87), .87, 12), g.X, g.Z), np.abs(g.Y - .60) - .085, .04); k, trim = two_tone(k, np.maximum(np.abs(g.Y - .60) - .035, -g.look(fillet(rrect(0, 0, 1.6, .7, .6), .6, 12), g.X, g.Z)), .03); k = g.seam(k, np.maximum(np.abs(g.look(fillet(rrect(0, 0, 1.82, .89, .77), .77, 12), g.X, g.Z)), .62 - g.Y), .010, .02); b += [solid(g, k, 'white', 900), solid(g, trim, 'body', 420)]
    # cabin: player's colour round the windows and on the roof (that is what the race camera sees), white below
    c = Field((-1.00, 1.58), (.62, 1.58), (-.74, .74)); cab = smax(smax(c.side([(-.92, .6), (-.90, 1.50, .06), (1.02, 1.52, .10), (1.40, 1.02, .10), (1.50, .86, .06), (1.50, .6)], x=c.X + .18 * c.Z ** 2 * (c.X > 0)), c.front(mf([(0, .5), (.68, .5), (.66, 1.0, .3), (.60, 1.54, .10), (0, 1.56)])), .08), c.plan(mirrored([(-1.0, .70, .06), (.9, .70, .4), (1.6, .52, .2)])), .08); win = 9.
    for i in range(6): win = np.minimum(win, np.maximum(c.look(fillet(rrect(-.68 + i * .295, 1.20, .118, .135, .035)), c.X, c.Y), .4 - np.abs(c.Z)))
    wsm = np.maximum(np.minimum(c.front(rrect(0, 1.21, .20, .165, .04)), c.look(fillet(rrect(.40, 1.21, .155, .160, .04)), np.abs(c.Z), c.Y)), 1.02 - c.X); cab, glass = inlay(cab, np.minimum(win, wsm), .035, .010); cab = c.seam(cab, np.maximum(np.abs(c.look(fillet(rrect(-.68, 1.05, .165, .335, .05)), c.X, c.Y)), .4 - np.abs(c.Z)), .009, .02); cab, low = two_tone(cab, c.Y - .97); cab, roof = two_tone(cab, 1.435 - c.Y)
    b += [solid(c, cab, 'body', 1300), solid(c, glass, 'glass', 520), solid(c, low, 'white', 420), solid(c, roof, 'body', 420)]
    # roof gear, deck gear
    b += [rbox((.74, 1.55, -.34), (.24, .09, .18), .03, 'white'), tube([(.74, 1.56, -.34), (.74, 2.10, -.34)], [.030, .020], 'white', 7), rbox((.74, 1.94, -.34), (.03, .03, .36), .01, 'white'), rbox((.74, 2.13, -.34), (.07, .05, .34), .02, 'darkrim'), ball((.74, 2.0, -.34), .035, 'amber', 8, 6), ball((.40, 1.56, .36), .10, 'white', 12, 6, (1, .8, 1)), rbox((-.62, 1.54, 0), (.26, .08, .34), .03, 'alu')] + [q for z in (-.16, .16) for q in lamp((1.05, 1.58, z), .06, 'chrome')]
    for x, z, l, ww in ((.62, .83, .54, .22), (-.28, .83, .54, .22), (1.64, .56, .28, .20)): b += both(rbox((x, D + .025, z), (l, .06, ww), .015, 'white'), rbox((x, D + .056, z), (l - .07, .012, ww - .06), .003, 'trim'), *[rbox((x - l / 2 + .07 + i * .10, D + .062, z), (.026, .024, ww - .05), .006, 'white') for i in range(int((l - .08) / .10))])
    b += both(*[lathe([(0, .034), (.07, .030), (.075, .046), (.10, .046), (.105, 0)], 'darkrim', 8, 'y', (x, D, z)) for x, z in ((1.84, .30), (1.06, .92), (.17, .93), (-.76, .93))], tube([(1.88, D, .55), (1.88, D + .24, .55), (1.93, D + .24, 0)], .016, 'chrome', 5, round_=.05), rbox((-1.12, D + .02, .30), (.26, .05, .24), .015, 'white'), lathe([(-.05, .10), (-.05, .17), (.05, .17), (.05, .10), (-.05, .10)], 'orange', 14, 'z', (-.10, .86, .715))) + [rbox((1.66, D + .02, 0), (.30, .05, .42), .015, 'white')]
    # twin ducted fans
    Fx, Fy, Ro, Ri, h = -1.55, 1.36, .50, .41, .20; b.append(rbox((Fx, D + .05, 0), (.52, .14, 1.64), .05, 'white', 2)); duct = [(-h - .02, Ri + .02), (-h, Ro - .02), (.02, Ro), (h, Ro), (h + .05, Ro - .03), (h + .05, Ri + .035), (h - .01, Ri + .002), (-h * .4, Ri), (-h - .02, Ri + .02)]
    b += both(lathe(duct, 'white', 30, 'x', (Fx, Fy, .52)), lathe([(.03, Ro + .006), (.13, Ro + .006)], 'body', 30, 'x', (Fx, Fy, .52)), lathe([(-.08, Ro + .003), (-.03, Ro + .005)], 'body', 30, 'x', (Fx, Fy, .52)), rbox((Fx, .84, .52), (.28, .16, .16), .04, 'white'), lathe([(-.16, 0), (-.14, .06), (-.02, .10), (.02, .10)], 'darkrim', 12, 'x', (Fx, Fy, .52)), *[rbox((Fx - .10, Fy, .52), (.05, 2 * Ri, .026), .008, 'darkrim', M=rot('x', PI / 6 + PI * i / 3)) for i in range(3)])
    prop = [ball((.02, 0, 0), .078, 'chrome', 12, 8, (1.4, 1, 1)), disc(.05, .06, 'darkrim', 10, 'x', (-.03, 0, 0))]; rr = np.linspace(.05, .385, 7); ch = np.array([.07, .10, .125, .13, .12, .10, .05]); tw = np.linspace(1.0, .42, 7)
    up = np.array([[(s * c_ / 2 * math.sin(t_) + z_, r, s * c_ / 2 * math.cos(t_)) for s, z_ in ((-1, 0), (-.4, .012), (.4, .010), (1, 0))] for r, c_, t_ in zip(rr, ch, tw)]); dn = up.copy(); dn[:, 1:3, 0] -= .014
    for i in range(5): M = rot('x', TAU * i / 5); prop += [grid_part(up, 'darkrim', 60, flip=True).moved(M), grid_part(dn, 'darkrim', 60).moved(M)]
    rud = [rbox((-.13, 0, 0), (.26, .84, .035), .015, 'white', taper=lambda v: np.c_[v[:, :2], v[:, 2] * np.clip(1.15 + v[:, 0] * 3.2, .35, 1)]), rbox((-.15, .25, 0), (.20, .12, .040), .004, 'body'), tube([(0, -.46, 0), (0, .46, 0)], .018, 'darkrim', 6)]
    nodes = [dict(m='fan', p=[Fx + .07, Fy, s * .52]) for s in (-1, 1)] + [dict(m='rudder', p=[Fx - h - .055, Fy, s * .52], steer=-.6) for s in (-1, 1)]
    return dict(body=b, meshes=dict(fan=prop, rudder=rud), wheels=[], nodes=nodes, decals=[((.10, 1.7, 0), .36, (0, -1, 0), (1, 0, 0))])


# ------------------------------------------------------------------ bumper car
def bumper():
    f = Field((-2.10, 2.10), (.20, 1.98), (-1.32, 1.32), .015); pl = lambda a, b_, rc: f.look(fillet(rrect(0, 0, a, b_, rc), rc, 10), f.X, f.Z)
    d = smax(pl(1.86, 1.15, .84), f.front(mf([(0, .22), (1.02, .22, .1), (1.14, .60, .3), (1.05, 1.02, .16), (0, 1.12)])), .22); d = smax(d, f.side([(-2.0, .2, .1), (-1.92, 1.04, .1), (.8, 1.00, .8), (1.5, .98, .5), (1.94, .66, .3), (1.92, .2, .1)]), .16)
    back = smax(smax(f.side([(-1.98, .7), (-1.98, 1.36, .35), (-1.62, 1.90, .28), (-1.10, 1.86, .22), (-.82, 1.10, .15), (-.80, .7)]), np.abs(f.Z) - 1.0 + .16 * np.clip(f.Y - 1, 0, 1) ** 2, .45), pl(1.86, 1.12, .8), .15); d = smin(d, back, .14); d = smin(d, f.ball((1.08, .94, 0), 1, (.62, .32, .84)), .10)
    cock = smax(f.look(fillet([(.72, -.74, .30), (.72, .74, .30), (-.84, .80, .25), (-.84, -.80, .25)], .3, 8), f.X, f.Z), .62 - f.Y, .06); d = smax(d, -cock, .07); d, inner = two_tone(d, np.maximum(cock - .035, f.Y - .94), .03)
    # white flash on the flanks, dark lower half, white bonnet stripes
    d, lowp = two_tone(d, f.side([(-2.4, .1), (-2.4, .70, .05), (-.4, .70, .2), (.6, .56, .2), (2.4, .56, .05), (2.4, .1)])); d, wh = two_tone(d, np.maximum(f.side([(-1.7, .86, .01), (.30, .86, .03), (.95, .70, .01), (.10, .76, .05), (-1.7, .76, .01)]), .7 - np.abs(f.Z))); d, bw = two_tone(d, np.maximum(np.abs(np.abs(f.Z) - .20) - .055, np.maximum(1.05 - f.X, .8 - f.Y)))
    b = [solid(f, d, 'body', 3600), solid(f, lowp, 'dark', 900), solid(f, inner, 'black', 420), solid(f, wh, 'white', 160), solid(f, bw, 'white', 260)]
    g = Field((-2.12, 2.12), (.06, .56), (-1.40, 1.40), .015); r1 = ring_sd(g, 1.78, 1.08, .82, .31, .25, .215); r1 = np.maximum(r1, -np.maximum(np.abs(np.abs(g.Y - .31) - .075) - .016, -(r1 + .03))); b.append(solid(g, r1, 'rubber', 2400, relax=1)); P = fillet(rrect(0, 0, 1.885, 1.175, .87), .87, 9); b.append(tube(np.c_[P[:, 0], np.full(len(P), .605), P[:, 1]], .034, 'chrome', 6, closed=True))
    Q = fillet([(.76, -.78, .32), (.76, .78, .32), (-.80, .84, .27), (-.80, -.84, .27)], .3, 5); b.append(tube(np.c_[Q[:, 0], 1.02 + .03 * (Q[:, 0] < -.5), Q[:, 1]], .060, 'rubber', 7, closed=True))
    # bulbs round the front, lamps, tail lamps, dash
    for a in np.linspace(-1.05, 1.05, 7): e = .36; b.append(ball((1.08 + .62 * math.cos(e) * math.cos(a), .95 + .32 * math.sin(e), .84 * math.cos(e) * math.sin(a)), .046, 'head', 8, 5))
    b += both(*lamp((1.90, .74, .62), .135, 'chrome'), *lamp((-1.92, 1.06, .56), .105, 'chrome', 'tail', .06, BACK)) + [rbox((-.42, .72, 0), (.56, .24, 1.34), .09, 'leather', 2), rbox((-.72, 1.06, 0), (.18, .74, 1.34), .08, 'leather', 2, rot('z', .20))] + [rbox((-.625, 1.06, z), (.012, .56, .014), .004, 'black', M=rot('z', .20)) for z in (-.44, -.22, 0, .22, .44)]
    b += [disc(.06, .03, 'chrome', 10, 'x', (.69, .92, z)) for z in (-.34, .34)] + driver((-.36, .84, 0), 1.0, 'dark', (.62, .40, .17), .02, 1.0) + [tube([(.66, .86, 0), (.32, 1.17, 0)], .032, 'chrome', 6)]
    # collector pole on a rubber boot
    b += [lathe([(-.10, .20), (.0, .20), (.03, .15), (.07, .16), (.10, .125), (.14, .135), (.17, .10), (.21, .11), (.26, .07), (.30, .06)], 'rubber', 14, 'y', (-1.62, 1.88, 0)), disc(.215, .05, 'chrome', 18, 'y', (-1.62, 1.865, 0))]
    H = 5.2; pole = [tube([(0, 0, 0), (0, H * .5, 0), (0, H, 0)], [.050, .042, .034], 'chrome', 8), lathe([(.16, .036), (.18, .062), (.46, .056), (.48, .036)], 'dark', 10, 'y'), rbox((-.12, H, 0), (.62, .045, .05), .012, 'chrome'), rbox((-.12, H + .055, 0), (.42, .06, .20), .02, 'steel'), rbox((-.12, H + .092, 0), (.36, .02, .14), .006, 'gold'), tube([(.10, H - .02, 0), (.02, H - .34, 0)], .016, 'alu', 5)]
    t = np.linspace(0, TAU, 17)[:-1]; sw = [tube(np.c_[.21 * np.cos(t), np.zeros(16), .21 * np.sin(t)], .032, 'black', 6, closed=True), disc(.055, .05, 'chrome', 10, 'y')] + [tube([(0, 0, 0), (.20 * math.cos(a), 0, .20 * math.sin(a))], .020, 'chrome', 5) for a in (PI / 2, -PI / 2, PI)]
    nodes = [dict(m='pole', p=[-1.62, 1.95, 0], shade=False), dict(m='steer', p=[.30, 1.19, 0], rot=[0, 0, .70], steer=1.6)]
    return dict(body=b, meshes=dict(pole=pole, steer=sw), wheels=[], nodes=nodes, meta=dict(spark=[-.12, H + .16, 0], poleLean=.1), decals=[((-1.27, 2.2, 0), .20, (0, -1, 0), (1, 0, 0))] + [((-1.30, 1.32, s), .20, (0, 0, -s), (0, 1, 0)) for s in (-1, 1)], decal_on=b[:1])


# ------------------------------------------------------------------ snowmobile
def snowmobile():
    f = Field((-.52, 2.36), (.24, 1.44), (-.82, .82)); Z2 = f.Z ** 2
    d = smax(f.side([(2.26, .50, .10), (2.10, .70, .25), (1.45, .98, .5), (.62, 1.26, .20), (.30, 1.30, .08), (.10, 1.10, .1), (-.42, .92, .1), (-.42, .60, .08), (.4, .34, .15), (1.9, .34, .15)], x=f.X + .30 * Z2, y=f.Y + .16 * Z2), f.plan(mirrored([(2.34, .28, .22), (1.5, .60, .5), (.5, .66, .5), (-.5, .36, .2)])), .20)
    d = smin(d, smax(f.side([(1.9, .36, .1), (1.6, .62, .2), (.5, .74, .3), (-.36, .56, .1), (-.3, .36, .06)]), smax(np.abs(f.Z) - .72, .3 - np.abs(f.Z), .1), .12), .10); d = np.maximum(d, -f.side([(-.6, .92), (-.02, 1.0, .1), (.10, 1.5), (-.6, 1.5)]))
    d, lens = inlay(d, np.maximum(f.look(fillet([(.10, .655, .02), (.43, .70, .03), (.45, .84, .04), (.10, .80, .02)]), np.abs(f.Z), f.Y), 1.3 - f.X), .06, .018); d, vt = inlay(d, np.maximum(np.maximum(f.side([(.30, .66, .03), (.95, .60, .04), (.86, .80, .04), (.36, .92, .03)]), np.abs((f.X + .4 * f.Y) % .13 - .065) - .038), .35 - np.abs(f.Z)), .04, .02)
    d, wh = two_tone(d, np.maximum(f.side([(2.3, .56), (1.2, .86, .3), (.1, 1.06), (.05, 1.0), (1.0, .72, .3), (2.2, .46)]), .22 - np.abs(f.Z))); d, dk = two_tone(d, f.Y - .47)
    b = [solid(f, d, 'body', 3200), solid(f, lens, 'glass', 110), solid(f, vt, 'trim', 300), solid(f, wh, 'white', 420), solid(f, dk, 'dark', 420)] + both(*[ball((1.90 - .22 * (z - .2), .745, z), .055, 'head', 10, 6) for z in (.20, .345)])
    g = Field((-.12, .72), (1.10, 1.74), (-.60, .60)); arc = g.X + .55 * g.Z ** 2 + .75 * (g.Y - 1.2); sh = np.maximum(np.maximum(np.abs(arc - .44) - .020, 1.14 - g.Y), smax(np.abs(g.Z) - .52 + .28 * np.clip(g.Y - 1.2, 0, 1), g.Y - 1.68 + .5 * g.Z ** 2, .08)); b.append(solid(g, sh, 'glass', 300))
    # tunnel, seat, rack, flap, running boards
    h = Field((-2.36, .24), (.50, 1.24), (-.66, .66)); tn = smax(h.side([(-2.22, .66, .06), (-2.22, .90, .08), (.1, .96), (.1, .60)]), np.abs(h.Z) - .52, .08); tn = np.minimum(tn, smax(h.side([(-1.95, .53, .02), (-1.95, .59, .02), (.18, .59), (.18, .53)]), np.abs(h.Z) - .62, .02)); b.append(solid(h, tn, 'dark', 420))
    st = smax(h.side([(-1.62, .88, .05), (-1.66, 1.10, .10), (-1.10, 1.09, .3), (-.50, 1.02, .3), (.06, 1.10, .1), (.14, .88, .05)]), np.abs(h.Z) - .30, .14); st, sp = two_tone(st, np.maximum(np.abs(h.X + 1.30) - .055, .9 - h.Y)); b += [solid(h, st, 'cloth', 620), solid(h, sp, 'white', 90)]
    b += both(tube([(-1.60, .92, .40), (-1.72, 1.04, .40), (-2.28, 1.04, .40), (-2.32, 1.04, 0)], .026, 'chrome', 6, round_=.07), *[rbox((-1.8 + .28 * i, .60, .57), (.16, .012, .07), .004, 'alu') for i in range(7)], rbox((-2.262, .82, .28), (.04, .08, .18), .015, 'tail')) + [rbox((-2.34, .50, 0), (.03, .44, .92), .012, 'black', M=rot('z', -.25)), rbox((-2.0, 1.055, 0), (.50, .02, .74), .008, 'black')]
    # track: belt round the wheels with cross lugs
    x0, x1, r0 = -1.92, -.12, .215; per = [(x, .045) for x in np.linspace(x0, x1, 8)] + [(x1 + r0 * math.sin(a), .26 - r0 * math.cos(a)) for a in np.linspace(0, PI, 9)[1:]] + [(x, .475) for x in np.linspace(x1, x0, 8)[1:]] + [(x0 - r0 * math.sin(a), .26 + r0 * math.cos(a)) for a in np.linspace(0, PI, 9)[1:]]; per = np.array(per); mid = np.array([(x0 + x1) / 2, .26]); belt = lambda k, z: np.c_[mid[0] + (per[:, 0] - mid[0]) * (1 + (k - 1) * .25), mid[1] + (per[:, 1] - mid[1]) * k, np.full(len(per), z)]
    bp = grid_part([belt(.72, -.44), belt(1, -.45), belt(1, .45), belt(.72, .44)], 'tire', 40); outward = np.sum(bp.N.mean(1)[:, :2] * (bp.V[bp.F].mean(1)[:, :2] - mid), 1).sum()
    if outward < 0: bp.F, bp.N = bp.F[:, ::-1], -bp.N[:, ::-1]
    b.append(bp); Ls = np.r_[0, np.cumsum(np.linalg.norm(np.diff(per, axis=0), axis=1))]
    for i in range(30):
        s = Ls[-1] * i / 30; x, y, x2, y2 = (np.interp(s + o, Ls, per[:, j]) for o in (0, .02) for j in (0, 1)); a = math.atan2(y2 - y, x2 - x); b += [block(.05, .055, .27, 'tire', .8).moved(rot('z', a - PI / 2), (x + .035 * math.sin(a), y - .035 * math.cos(a), z)) for z in ((-.30, .30) if i % 2 else (0,))]
    b += both(*[disc(r_, .05, 'rim', 14, 'z', (x, y, .43)) for x, y, r_ in ((-.12, .26, .16), (-.62, .19, .11), (-1.02, .19, .11), (-1.42, .19, .11), (-1.92, .26, .16))], *[disc(r_ * .45, .07, 'black', 10, 'z', (x, y, .43)) for x, y, r_ in ((-.12, .26, .16), (-1.92, .26, .16))], rbox((-1.02, .20, .465), (1.7, .045, .03), .012, 'alu'))
    # handlebar, rider, ski struts
    b += both(tube([(.02, 1.26, 0), (-.02, 1.40, .10), (-.06, 1.44, .30), (-.14, 1.42, .50)], .028, 'black', 6, round_=.06), tube([(-.06, 1.44, .34), (-.16, 1.415, .54)], .042, 'rubber', 7)) + [tube([(.12, 1.10, 0), (.02, 1.28, 0)], .045, 'black', 7), rbox((.0, 1.39, 0), (.10, .09, .22), .03, 'black')]
    b += driver((-.72, 1.08, 0), 1.08, 'dark', (.58, .30, .40), -.22, 1.06) + both(tube([(-.70, 1.16, .16), (-.22, 1.08, .32), (-.30, .66, .50)], [.115, .115, .105, .10, .09], 'dark', 8, round_=.18), rbox((-.24, .655, .50), (.32, .13, .15), .05, 'black', 2)) + [rbox((-.86, 1.56, 0), (.16, .42, .40), .07, 'white', 2, rot('z', -.22)), rbox((-.95, 1.56, 0), (.03, .10, .30), .01, 'orange', M=rot('z', -.22))]
    b += both(tube([(1.25, .40, .40), (1.25, .36, .78)], .034, 'black', 6), tube([(.95, .44, .40), (1.25, .36, .74)], .028, 'black', 6), *damper((1.25, .36, .70), (1.18, .74, .42), .062, 'body'))
    ski = Field((-1.02, 1.42), (-.10, .46), (-.22, .22)); lift = .30 * np.clip((ski.X - .62) / .72, 0, 1.2) ** 2 + .10 * np.clip((-.80 - ski.X) / .2, 0, 1) ** 2; w_ = .165 - .07 * np.clip((ski.X - .7) / .6, 0, 1); sk = smax(np.abs(ski.Y + .035 - lift) - .026, smax(np.abs(ski.Z) - w_, np.abs(ski.X - .18) - 1.12, .08), .02); sk = np.minimum(sk, np.maximum(np.maximum(np.abs(np.abs(ski.Z) - w_ + .025) - .016, np.abs(ski.Y + .005 - lift) - .038), np.abs(ski.X - .12) - .95))
    k = [solid(ski, sk, 'dark', 700), rbox((-.05, -.088, 0), (1.1, .02, .03), .006, 'steel'), rbox((0, .10, 0), (.42, .16, .07), .03, 'black', 2), disc(.035, .13, 'chrome', 8, 'z', (0, .12, 0)), tube([(0, .12, 0), (0, .40, 0)], .038, 'steel', 7), tube([(1.12, .20, -.08), (1.30, .36, -.05), (1.02, .30, 0), (1.30, .36, .05), (1.12, .20, .08)], .016, 'black', 5)]
    nodes = [dict(m='ski', p=[1.25, .10, s * .80], steer=.45, flip=bool(s < 0)) for s in (-1, 1)]
    return dict(body=b, meshes=dict(ski=k), wheels=[], nodes=nodes, decals=[((-2.0, 1.2, 0), .22, (0, -1, 0), (1, 0, 0))], decal_on=[p for p in b if p.mat == 'black'])


# ------------------------------------------------------------------ bobsleigh
def bob():
    """Two-man bob: bullet cowl, open cockpit and tail, fairings over the runners, pilot and brakeman."""
    f = Field((-2.44, 2.62), (.16, 1.42), (-.84, .84)); az = np.abs(f.Z)
    hull = f.plan(mirrored([(2.50, .20, .20), (2.05, .47, .5), (1.1, .62, .9), (-.4, .69, .9), (-2.26, .60, .16)])); prof = f.side([(2.50, .56, .16), (2.42, .74, .25), (1.70, 1.10, .7), (.98, 1.25, .30), (.66, 1.27, .08), (.44, 1.12, .20), (-.10, 1.00, .5), (-1.60, .99, .4), (-2.24, 1.06, .10), (-2.34, .72, .12), (-2.16, .36, .10), (1.95, .33, .25), (2.36, .42, .15)], y=f.Y + .20 * f.Z ** 2)
    d = smax(prof, hull, .26); d = smax(d, .30 - f.Y + .0 * f.X, .10)
    # fairings on the flanks, over the runners
    for x0, x1 in ((.86, 2.02), (-2.18, -.92)): w = f.plan([(x1, .40, .05), (x1 - .34, .76, .20), (x0 + .20, .78, .16), (x0, .50, .05)], z=az); d = smin(d, smax(smax(w, f.side([(x1 + .1, .40), (x1 - .15, .56, .1), (x0, .60, .06), (x0, .34, .04), (x1, .34, .03)]), .07), -(az - .3), .02), .07)
    # open cockpit and tail, with a gap ring where the front cowl meets the rear body
    cock = smax(f.plan(mirrored([(.60, .30, .28), (.28, .49, .30), (-1.0, .55, .8), (-2.7, .50, .02)])), .50 - f.Y, .10); d = smax(d, -cock, .06); d = f.seam(d, f.X - .30 + .10 * f.Y, .012, .03)
    d, inner = two_tone(d, np.maximum(cock - .040, f.Y - .93), .03)
    d, low = two_tone(d, f.side([(-2.6, .1), (-2.6, .52), (-.9, .50, .3), (.5, .44, .3), (1.6, .56, .3), (2.7, .60), (2.7, .1)])); d, fl = two_tone(d, np.maximum(f.side([(-2.30, .90, .01), (-1.9, .90, .1), (-.2, .86, .6), (1.05, .98, .5), (2.28, .82, .02), (1.2, .84, .5), (-.1, .73, .6), (-1.9, .78, .1), (-2.30, .78, .01)]), .30 - az))
    d, st = two_tone(d, np.maximum(np.maximum(np.abs(az - .105) - .042, .74 - f.X), .60 - f.Y))
    b = [solid(f, d, 'body', 9000), solid(f, low, 'dark', 2400), solid(f, inner, 'black', 800), solid(f, fl, 'white', 1300), solid(f, st, 'white', 420)] + both(rbox((-2.185, .475, .635), (.05, .085, .17), .02, 'tail'), rbox((-2.325, .80, .565), (.04, .26, .055), .015, 'tail'))
    # windscreen lip, padded cockpit rim, floor, seat pads, tail frame
    g = Field((.30, .86), (1.06, 1.52), (-.52, .52)); arc = g.X + .85 * g.Z ** 2 + .9 * (g.Y - 1.2); b.append(solid(g, np.maximum(np.maximum(np.abs(arc - .64) - .018, 1.12 - g.Y), smax(np.abs(g.Z) - .43, g.Y - 1.45 + .7 * g.Z ** 2, .10)), 'glass', 420))
    rim = [(-2.20, 1.075, .515), (-1.6, 1.01, .545), (-.6, 1.01, .545), (.05, 1.06, .50), (.36, 1.15, .36)]; b += both(tube(rim, .040, 'rubber', 7, round_=.1))
    b += [rbox((-.86, .52, 0), (2.5, .05, .92), .02, 'dark'), rbox((-.52, .78, 0), (.10, .50, .70), .05, 'leather', 2, rot('z', .22)), rbox((-1.62, .80, 0), (.10, .52, .70), .05, 'leather', 2, rot('z', .22)), rbox((-2.20, .56, 0), (.12, .12, .96), .03, 'steel')]
    # push bars: upright pair at the tail with grips and a cross bar, one retracted grip on each flank
    b += both(tube([(-2.18, .62, .50), (-2.26, 1.02, .50), (-2.42, 1.44, .50), (-2.30, 1.50, .50)], .040, 'chrome', 8, round_=.10), tube([(-2.27, 1.06, .50), (-2.405, 1.41, .50)], .062, 'rubber', 8), tube([(.44, .92, .655), (.42, .99, .80), (.10, .99, .81), (.06, .90, .69)], .030, 'chrome', 6, round_=.06), tube([(.36, .99, .803), (.16, .99, .808)], .046, 'rubber', 7))
    b += [tube([(-2.245, .92, -.50), (-2.245, .92, .50)], .032, 'chrome', 7)]
    # brake: claw under the tail with its lever between the brakeman's feet, axles
    b += [rbox((-2.06, .24, 0), (.30, .16, .60), .03, 'steel')] + [rbox((-2.12 + .0 * z, .13, z), (.05, .13, .05), .012, 'steel', M=rot('z', .35)) for z in np.linspace(-.24, .24, 5)]
    b += [tube([(x, .30, -.62), (x, .30, .62)], .055, 'steel', 8) for x in (1.40, -1.35)] + both(*[lathe([(-.05, .05), (-.05, .10), (.05, .10), (.06, .06), (.06, 0)], 'gold', 10, 'z', (x, .30, .64)) for x in (1.40, -1.35)])
    # crew: the pilot low behind the cowl, the brakeman tucked in behind, hands on the rails
    b += driver((-.16, .60, 0), 1.10, 'body', (.42, .42, .20), -.26, 1.06) + driver((-1.26, .64, 0), 1.10, 'body', (.42, .42, .44), -.20, 1.06)
    b += both(tube([(-.30, .62, .16), (.30, .66, .20), (.62, .60, .18)], [.115, .105, .09], 'body', 7), tube([(-1.38, .64, .22), (-.76, .70, .40), (-.40, .62, .40)], [.115, .105, .09], 'body', 7, round_=.1))
    b += [rbox((x, 1.13, 0), (.02, .26, .34), .008, 'white', M=rot('z', -.24)) for x in (-1.352,)] + [ball((2.44, .60, 0), .085, 'chrome', 10, 6, (.5, 1, 1))]
    # runner: round steel bar with an upturned tip, held in a shoe on two bolts
    q = Field((-.86, 1.22), (-.08, .40), (-.13, .13), .010); lift = .30 * np.clip((q.X - .60) / .55, 0, 1.2) ** 2 + .10 * np.clip((-.66 - q.X) / .14, 0, 1.3) ** 2; bar = smax(np.sqrt((q.Y - lift) ** 2 + q.Z ** 2) - .048, np.abs(q.X - .17) - .95, .03)
    shoe = smax(q.side([(.62, .02, .02), (.40, .17, .1), (.16, .25, .06), (-.16, .25, .06), (-.48, .17, .1), (-.66, .02, .02)]), np.abs(q.Z) - .062 + .05 * q.Y, .03)
    r = [solid(q, bar, 'chrome', 560, longest=0), solid(q, shoe, 'dark', 300), rbox((0, .25, 0), (.24, .12, .16), .03, 'black', 2)] + [disc(.032, .15, 'chrome', 8, 'z', (x, .13, 0)) for x in (-.26, .26)]
    b += [p.moved(M, (-1.35, .06, s * .62)) for s, M in ((1, np.eye(3)), (-1, MZ)) for p in r]
    nodes = [dict(m='runner', p=[1.40, .06, s * .62], steer=.3, flip=bool(s < 0)) for s in (-1, 1)]
    return dict(body=b, meshes=dict(runner=r), wheels=[], nodes=nodes, decals=[((1.42, 1.30, 0), .33, (0, -1, 0), (1, 0, 0))] + [((-.42, .66, s), .17, (0, 0, -s), (0, 1, 0)) for s in (-1, 1)], decal_on=b[:2] + b[3:5])
