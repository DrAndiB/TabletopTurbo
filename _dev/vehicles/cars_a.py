"""Shared pieces (inlays, arches, wheels, drivers) and the road cars: sports, rally, drifter, suv."""
from vh_lib import *


def inlay(d, mask, depth=.03, gap=.012, edge=.008):
    """Cuts a shallow pocket where mask < 0 and returns (body, insert): windows, lamps and grilles sit a little below the paint."""
    return np.maximum(d, -np.maximum(mask, -(d + depth))), np.maximum(np.maximum(d + gap, mask + edge), -(d + depth + .05))


def two_tone(d, mask, depth=.04): return inlay(d, mask, depth, 0., 0.)      # (rest of the body, painted area), flush


def lamp(c, r, mat='chrome', lens='head', depth=.09, M=np.eye(3), n=14):
    """Round lamp with bowl, bezel and domed lens, facing +X."""
    return [p.moved(M, c) for p in (lathe([(-depth, 0), (-depth, r * .5), (-depth * .35, r * .95), (0, r * 1.02), (.022, r * 1.02), (.026, r * .90)], mat, n, 'x'), lathe([(.004, r * .92), (.026, r * .74), (.040, r * .42), (.045, 0)], lens, n, 'x'))]


def pads(f, d, W, r, z0, z1, k=.12, top=9.):
    """Flared arches: a drum round each wheel, blended into the body."""
    for x, y in W: d = smin(d, smax(smax(smax(f.cyl_z(x, y, r), np.abs(f.Z) - z1, .10), z0 - np.abs(f.Z), .08), f.Y - top, .1), k)
    return d


BACK = rot('y', PI)


def arches(f, d, wheels, r, zin, k=0.):
    for x, y in wheels: d = smax(d, -np.maximum(f.cyl_z(x, y, r), zin - np.abs(f.Z)), k)
    return d


def liner(x, y, r, z0, z1, mat='black', n=14, a0=-.35, a1=PI + .35):
    """Inside of a wheel arch: half a drum open to the outside, both sides of the car."""
    t = np.linspace(a0, a1, n + 1); g = lambda q, z: np.stack([x + q * np.cos(t), y + q * np.sin(t), np.full(n + 1, z)], 1); p = grid_part([g(.05, z0), g(r, z0), g(r, z1)], mat, 40)
    c = np.array([x, y, (z0 + z1) / 2]); cen = p.V[p.F].mean(1); out = np.sum(p.N.mean(1) * (c - cen), 1)
    if out.sum() < 0: p.F, p.N = p.F[:, ::-1], -p.N[:, ::-1]
    return both(p)


def both(*ps): return [q for p in ps for q in (p, p.moved(MZ))]


def tyre(r, w, rim, n=30, grooves=3, bulge=.03, shoulder=.055, mat='tire', gd=.016):
    """Road tyre: side walls with a raised ring, round shoulders, grooves round the tread."""
    s = shoulder; h = w / 2; p = [(-h * .80, rim), (-h * .93, rim + .015), (-h - bulge * .3, rim + (r - rim) * .45), (-h * .97, r - s), (-h * .97 + s * .35, r - s * .3), (-h + s, r)]
    g = [q for i in range(grooves) for c in [(-h + s) + (w - 2 * s) * (i + 1) / (grooves + 1)] for q in ((c - .016, r), (c - .010, r - gd), (c + .010, r - gd), (c + .016, r))]
    return lathe(p + g + [(-a, b) for a, b in reversed(p)], mat, n, 'z', angle=42)


def block(d, a, b, mat, k=.80):
    """Tread block: a box that narrows towards the outside, without its hidden bottom."""
    q = lambda x, u: [(x, -a * u / 2, -b * u / 2), (x, a * u / 2, -b * u / 2), (x, a * u / 2, b * u / 2), (x, -a * u / 2, b * u / 2)]; V = q(-d, 1) + q(.012, k); F = [(4, 5, 6), (4, 6, 7)] + [t for i in range(4) for j in [(i + 1) % 4] for t in ((i, j, 4 + j), (i, 4 + j, 4 + i))]; return smooth_part(V, F, mat, 20)


def lugs(r, w, n, mat='tire', size=(.10, .06), depth=.09, skew=.5, rows=2):
    """Tread blocks for off-road tyres, in rows that are offset against each other."""
    out = []
    for j in range(rows):
        z = (j - (rows - 1) / 2) * w / rows
        for i in range(n): a = TAU * (i + (j % 2) * .5) / n; b = block(depth, size[0], w / rows * .94, mat).moved(rot('x', skew * (1 if j % 2 else -1) * .5)); out.append(b.moved(rot('z', a), (r * math.cos(a), r * math.sin(a), z)))
    return out


def spokes(R, n, style, mat, z, t=.05, tris=420, hub=.2):
    """Wheel star. style: 'five' (broad twin-edged spokes), 'split' (pairs), 'mesh' (many thin ones), 'steel' (disc with holes), 'star' (deep off-road)."""
    f = Field((-R, R), (-R, R), (-t * 1.6 - .06, t * 1.6 + .05), .0125); a = np.arctan2(f.Y, f.X); rr = np.sqrt(f.X ** 2 + f.Y ** 2); sec = TAU / n; b = np.abs((a + sec / 2) % sec - sec / 2); across = rr * np.sin(b); q = rr / R
    dish = z * 0 + (.05 * (1 - q) ** 2 - .035 * np.maximum(q - .55, 0)); slab = np.abs(f.Z + dish) - t / 2; ring = np.maximum(np.abs(rr - R * .955) - R * .05, slab - .012); boss = np.maximum(rr - R * hub, slab - .012)
    if style == 'five': sp = across - R * (.105 + .07 * np.abs(q - .45))
    elif style == 'split': b2 = np.abs(b - sec * .155 * (.6 + q)); sp = rr * np.sin(b2) - R * .055
    elif style == 'mesh': sp = np.minimum(rr * np.abs(np.sin(b - q * sec * .5)), rr * np.abs(np.sin(b - (1 - q) * sec * .5))) - R * .038
    elif style == 'steel': sp = -(np.sqrt((rr - R * .66) ** 2 + (rr * b) ** 2) - R * .155)
    else: sp = across - R * (.17 - .07 * q)
    d = np.maximum(smin(np.maximum(np.maximum(sp, slab), rr - R * .95), boss, .03), rr - R); d = smin(d, ring, .02)
    for i in range(5): u = TAU * (i + .5) / 5; d = np.maximum(d, -np.maximum(np.sqrt((f.X - R * hub * .62 * math.cos(u)) ** 2 + (f.Y - R * hub * .62 * math.sin(u)) ** 2) - R * .03, -(f.Z + .02)))
    return solid(f, d, mat, tris, sym=False, longest=0).moved(t=(0, 0, z))


def wheel(r=.5, w=.40, rim=.36, style='five', n=5, mat='rim', tread='road', tris=420, blocks=(18, 2), nut='chrome', deep=.05, brake=True, seg=30):
    """Wheel with its outer face at +Z."""
    out = [tyre(r, w, rim, seg)] if tread == 'road' else [tyre(r - .03, w, rim, 26, 0, .035, .07)] + lugs(r - .028, w * .94, blocks[0], size=(TAU * r / blocks[0] * .60, .06), rows=blocks[1])
    out.append(lathe([(w * .40, rim * 1.0), (w * .47, rim * 1.03), (w * .49, rim * .99), (w * .44, rim * .93), (-w * .3, rim * .86)][::-1], mat, 24).moved(t=(0, 0, 0)))
    if brake: out += [disc(rim * .80, .03, 'disc', 20, 'z', (0, 0, w * .10))]
    out += [disc(rim * .9, .03, 'black', 16, 'z', (0, 0, -w * .30)), spokes(rim * .95, n, style, mat, w * .5 - deep, tris=tris), lathe([(0, rim * .17), (.022, rim * .16), (.034, rim * .10), (.034, 0)], nut, 12, 'z', (0, 0, w * .5 - deep + .0))]; return out


def helmet(c, s=1., stripe='dark', yaw=0.):
    """Open-face racing helmet with visor, peak and a stripe in the player's colour, nose to +X."""
    f = Field((-.34, .36), (-.34, .34), (-.31, .31), .0125); d = f.ball((0, .02, 0), 1, (.295, .285, .262)); d = smin(d, f.box((.10, -.14, 0), (.17, .08, .16), .07), .10); d = np.maximum(d, -(f.Y + .235)); hole = np.maximum(f.look(fillet(rrect(0, .015, .215, .085, .06)), f.Z + 0 * f.X, f.Y), .02 - f.X); shell, vis = inlay(d, hole, .035, .010); band = np.maximum(np.maximum(np.abs(f.Z) - .055, -(f.Y - .10 + .0)), f.X - .235)
    shell, st = two_tone(shell, band); ps = [solid(f, shell, 'white', 420, longest=0), solid(f, vis, 'visor', 110, longest=0), solid(f, st, stripe, 140, longest=0)]
    return [p.moved(rot('y', yaw) * s, c) for p in ps]


def driver(c, s=1., suit='dark', reach=None, lean=-.12, helm=1.):
    """Upper body with helmet, sitting at c (hip); reach: where the hands go (x, y, half distance)."""
    f = Field((-.30, .34), (-.05, .66), (-.40, .40), .0125); d = f.box((0, .26, 0), (.15, .27, .21), .13); d = smin(d, f.ball((0, .42, 0), 1, (.17, .13, .31)), .08); out = [solid(f, d, suit, 320, longest=0)]
    if reach:
        x, y, z = reach
        for g in (-1, 1): out += [tube([(.02, .44, g * .27), (.10 + x * .3, .24, g * .34), (x, y, g * z)], [.078, .078, .072, .068, .064, .058, .055], suit, 8, round_=.12), ball((x + .02, y + .01, g * z), .068, 'black', 8, 6)]
    M = rot('z', lean) * s; out = [p.moved(M, c) for p in out]; h = np.array(c) + M @ np.array([.03, .78, 0]); return out + helmet(h, s * helm)


def steering(c, r=.15, tilt=.45, mat='black'):
    t = np.linspace(0, TAU, 17)[:-1]; ps = [tube(np.c_[np.zeros(16), r * np.cos(t), r * np.sin(t)], .024, mat, 6, closed=True), rbox((0, 0, 0), (.02, .05, r * 1.9), .008, mat), rbox((0, -r * .45, 0), (.02, r * .9, .05), .008, mat), disc(.045, .03, 'alu', 10, 'x')]; return [p.moved(rot('z', tilt), c) for p in ps]


def car_wheels(x1, x2, z, y, r, front='wheel', rear='wheel', z2=None, y2=None, r2=None):
    return [dict(m=front if x > 0 else rear, p=[x, y if x > 0 else (y2 or y), s * (z if x > 0 else (z2 or z))], r=r if x > 0 else (r2 or r), f=x > 0) for x in (x1, x2) for s in (-1, 1)]


# ------------------------------------------------------------------ sports
def sports():
    f = Field((-2.42, 2.42), (.14, 1.46), (-1.26, 1.26)); Z2 = f.Z ** 2; W = [(1.36, .46), (-1.36, .46)]
    low = f.side([(-2.22, .24, .05), (-2.34, .50, .15), (-2.30, .92, .06), (-1.9, .95, .4), (-1.0, .90, .5), (.7, .86, .8), (1.6, .74, .8), (2.2, .52, .25), (2.33, .36, .08), (2.28, .20, .04), (0, .19, .04)], x=f.X + .16 * Z2, y=f.Y + .045 * Z2)
    low = smax(low, f.plan(mirrored([(-2.36, .98, .2), (-1.7, 1.17, .4), (-.2, 1.10, .8), (1.3, 1.17, .5), (2.36, .86, .5)])), .16); low = smax(low, f.front(mf([(.0, .1), (1.0, .1, .1), (1.17, .52, .35), (1.10, 1.02, .2), (0, 1.3)])), .10)
    fr = f.side([(2.24, .42, .1), (2.02, .80, .3), (1.42, 1.09, .5), (.72, .96, .5), (.15, .80, .2), (.2, .3)]); re = f.side([(-.35, .3), (-.40, .84, .2), (-.92, 1.03, .4), (-1.45, 1.13, .5), (-2.0, 1.04, .3), (-2.33, .90, .06), (-2.33, .4, .1)])
    band = lambda a, b: smax(np.abs(f.Z) - b, a - np.abs(f.Z), .1); d = smin(low, smax(fr, band(.44, 1.205), .22), .16); d = smin(d, smax(re, band(.68, 1.225), .22), .16)
    cab = f.side([(.98, .78, .05), (.10, 1.29, .22), (-.35, 1.365, .5), (-.85, 1.32, .5), (-1.92, .93, .1), (-1.9, .7)], x=f.X + .20 * Z2, y=f.Y + .05 * Z2); cab = smax(cab, f.front(mf([(0, .6), (.90, .6), (.84, .92, .2), (.62, 1.42, .1), (0, 1.5)])), .14); d = smin(d, cab, .05)
    d = arches(f, d, W, .515, .60)
    # sills and side scoop ahead of the rear wheel
    d = smax(d, -np.maximum(f.side([(-.18, .44, .03), (-.62, .40, .05), (-.70, .74, .06), (-.55, .76, .04)]), .98 - np.abs(f.Z) + (f.X + .18) * -.18), .05)
    side = np.maximum(np.minimum(f.side([(.58, .955, .03), (.06, 1.245, .06), (-.40, 1.29, .1), (-.42, .955, .03)]), f.side([(-.50, .955, .03), (-.48, 1.285, .03), (-.80, 1.25, .05), (-1.16, 1.09, .04), (-1.08, .985, .03)])), np.maximum(.45 - np.abs(f.Z), np.abs(f.Z) - .82))
    bow = f.X + .20 * Z2; ws = np.maximum(f.plan(mirrored([(.12, 0), (.12, .50, .05), (.90, .665, .07), (.93, 0)]), x=bow), .8 - f.Y); rw = np.maximum(f.plan(mirrored([(-.86, 0), (-.88, .50, .05), (-1.66, .55, .08), (-1.70, 0)])), 1.0 - f.Y)
    d, glass = inlay(d, np.maximum(np.minimum(np.minimum(side, ws), rw), cab - .03), .035, .014)
    lampm = np.maximum(f.front(mf([(.70, .56, .02), (1.02, .66, .05), (1.08, .80, .05), (.80, .74, .05)])[:4]), 1.6 - f.X); lampm = np.maximum(f.look(fillet([(.66, .545, .03), (1.03, .64, .05), (1.06, .79, .05), (.80, .735, .05)]), np.abs(f.Z), f.Y), 1.5 - f.X); d, lens = inlay(d, lampm, .07, .022)
    tailm = np.maximum(f.look(fillet([(.36, .70, .03), (.98, .70, .05), (.98, .82, .05), (.36, .82, .03)]), np.abs(f.Z), f.Y), f.X + 1.9); d, tail = inlay(d, tailm, .05, .012)
    grm = np.maximum(f.front(mf([(0, .28), (.72, .28, .06), (.60, .46, .06), (0, .48)])), 1.9 - f.X); d, gr = inlay(d, grm, .10, .06); rem = np.maximum(f.front(mf([(0, .27), (.86, .27, .05), (.92, .56, .06), (0, .58)])), f.X + 1.9); d, reb = inlay(d, rem, .05, .02)
    door = f.side([(.66, .30, .04), (.70, .84, .06), (.60, .90, .02), (-.40, .90, .02), (-.44, .5, .1), (-.30, .30, .06)]); d = f.seam(d, np.maximum(np.abs(door) - .0, .7 - np.abs(f.Z)), .010, .024)
    hood = f.plan(mirrored([(.98, 0), (.92, .60, .05), (1.9, .50, .12), (1.98, 0)])); d = f.seam(d, np.maximum(np.abs(hood), .55 - f.Y), .010, .022)
    vent = np.maximum(f.look(fillet([(1.22, .20, .03), (1.30, .42, .03), (1.52, .40, .03), (1.44, .20, .03)]), f.X, np.abs(f.Z)), .6 - f.Y); d, vt = inlay(d, vent, .05, .03)
    d, st = two_tone(d, np.maximum(np.maximum(np.abs(np.abs(f.Z) - .11) - .075, .56 - f.Y), .012 - np.minimum(ws, rw)))
    body = [solid(f, d, 'body', 5600), solid(f, glass, 'glass', 700), solid(f, lens, 'glass', 160), solid(f, tail, 'tail', 160), solid(f, gr, 'trim', 160), solid(f, reb, 'black', 240), solid(f, vt, 'trim', 90), solid(f, st, 'white', 520)]
    body += both(*[ball((x, y, z), .058, 'head', 10, 6) for x, y, z in ((2.055, .665, .80), (1.985, .70, .945))])
    for y in (.335, .40): body.append(rbox((2.235, y, 0), (.05, .018, 1.22), .008, 'chrome'))
    body += [rbox((2.16, .185, 0), (.46, .04, 2.0), .018, 'black', taper=lambda v: np.c_[v[:, 0] - .22 * np.clip(np.abs(v[:, 2]), 0, 1) ** 2, v[:, 1:]])] + both(rbox((-.02, .235, 1.09), (1.5, .09, .13), .035, 'black'))
    body += both(rbox((.52, 1.0, .98), (.13, .10, .20), .045, 'body', 2), tube([(.55, .93, .83), (.52, .98, .93)], .02, 'black', 6), rbox((.455, 1.0, .985), (.012, .07, .15), .004, 'chrome'), rbox((-.24, .80, 1.118), (.15, .025, .03), .01, 'chrome'))
    body += both(lathe([(-.10, .058), (-.10, .075), (.12, .075)], 'chrome', 14, 'x', (-2.33, .36, .42)), disc(.056, .02, 'trim', 12, 'x', (-2.36, .36, .42)))
    for z in (-.36, -.12, .12, .36): body.append(rbox((-2.28, .30, z), (.22, .13, .018), .006, 'trim'))
    wing = Field((-2.32, -1.78), (1.16, 1.36), (-1.08, 1.08)); wd = smax(wing.look(fillet([(-2.27, 1.30, .02), (-1.86, 1.225, .03), (-1.84, 1.25, .03), (-2.06, 1.30, .2), (-2.27, 1.335, .01)]), wing.X + .10 * wing.Z ** 2, wing.Y + .05 * wing.Z ** 2), np.abs(wing.Z) - 1.05, .04); body.append(solid(wing, wd, 'dark', 420))
    body += both(rbox((-1.98, 1.13, .62), (.20, .28, .035), .012, 'black', M=rot('z', .15)))
    body += [q for x, y in W for q in liner(x, y, .508, .605, 1.12)]
    return dict(body=body, meshes=dict(wheel=wheel(.46, .40, .34, 'split', 5, 'rim')), wheels=car_wheels(1.36, -1.36, 1.0, .46, .46), decals=[((-.42, 1.4, 0), .30, (0, -1, 0), (1, 0, 0))] + [((.10, .60, s), .185, (0, 0, -s), (0, 1, 0)) for s in (-1, 1)])


# ------------------------------------------------------------------ rally hatchback
def rally():
    f = Field((-2.30, 2.30), (.18, 1.52), (-1.26, 1.26)); Z2 = f.Z ** 2; W = [(1.30, .48), (-1.30, .48)]
    d = f.side([(-2.04, .27, .05), (-2.16, .46, .08), (-2.13, .95, .06), (-1.2, .99, .5), (.9, .97, .3), (1.98, .84, .22), (2.14, .66, .08), (2.18, .34, .05), (2.08, .23, .04)], x=f.X + .08 * Z2 * np.sign(f.X), y=f.Y + .03 * Z2)
    d = smax(d, f.front(mf([(0, .1), (1.02, .1, .1), (1.08, .60, .3), (1.04, .98, .1), (0, 1.3)])), .09); d = smax(d, f.plan(mirrored([(-2.4, .98, .2), (0, 1.09, .8), (2.4, .94, .3)])), .08)
    d = pads(f, d, W, .70, .60, 1.20, .07, 1.10)
    cab = f.side([(1.04, .93, .05), (.46, 1.41, .12), (-.4, 1.46, .8), (-1.62, 1.43, .10), (-2.02, .96, .08), (-1.9, .7)], x=f.X + .10 * Z2, y=f.Y + .035 * Z2); cab = smax(cab, f.front(mf([(0, .6), (.98, .6), (.95, .95, .1), (.76, 1.50, .1), (0, 1.55)])), .10); d = smin(d, cab, .04)
    d = arches(f, d, W, .535, .60); bow = f.X + .10 * Z2
    side = np.maximum(np.minimum(f.side([(.70, .995, .03), (.36, 1.345, .05), (-.36, 1.375, .03), (-.36, .995, .03)]), f.side([(-.45, .995, .03), (-.45, 1.375, .03), (-1.36, 1.355, .06), (-1.62, 1.03, .05), (-1.5, .995, .03)])), .5 - np.abs(f.Z))
    ws = np.maximum(f.front(mf([(0, .985), (.80, .985, .05), (.655, 1.37, .06), (0, 1.385)])), .35 - f.X); rw = np.maximum(f.front(mf([(0, 1.02), (.76, 1.02, .05), (.64, 1.36, .06), (0, 1.375)])), f.X + 1.55)
    d, glass = inlay(d, np.maximum(np.minimum(np.minimum(side, ws), rw), cab - .03), .035, .014)
    d, gr = inlay(d, np.maximum(f.front(mf([(0, .60), (.60, .60, .03), (.62, .755, .03), (0, .76)])), 1.8 - f.X), .06, .03); d, low = inlay(d, np.maximum(f.front(mf([(0, .33), (.78, .33, .05), (.70, .50, .05), (0, .50)])), 1.8 - f.X), .08, .04)
    d, tail = inlay(d, np.maximum(f.look(fillet([(.70, .66, .03), (.98, .66, .03), (.98, .90, .03), (.70, .90, .03)]), np.abs(f.Z), f.Y), f.X + 1.9), .04, .008); d, bump = inlay(d, np.maximum(f.front(mf([(0, .22), (1.3, .22), (1.3, .43, .02), (0, .43)])), f.X + 1.93), .03, .002)
    door = f.side([(.72, .34, .04), (.74, .90, .03), (.42, 1.40, .05), (-.40, 1.42, .03), (-.40, .34, .04)]); d = f.seam(d, np.maximum(np.abs(door), .7 - np.abs(f.Z)), .010, .022); hood = f.plan(mirrored([(1.0, 0), (1.0, .82, .04), (2.02, .74, .06), (2.04, 0)])); d = f.seam(d, np.maximum(np.abs(hood), .75 - f.Y), .010, .020)
    # paint: white sweep along the flanks with a dark line above it, dark bonnet
    fl = .80 - np.abs(f.Z); sweep = np.maximum(f.side([(-2.4, .1), (-2.4, .74, .02), (-.55, .74, .1), (.75, .40, .1), (.9, .1)]), fl); line = np.maximum(f.side([(-2.4, .74), (-2.4, .83, .01), (-.50, .83, .12), (.92, .44, .1), (1.02, .1), (.9, .1), (.75, .40, .1), (-.55, .74, .1)]), fl)
    d, dk = two_tone(d, np.minimum(line, np.maximum(f.plan(mirrored([(1.10, 0), (1.12, .44, .05), (1.80, .44, .05), (1.80, 0)])), .72 - f.Y))); d, wh = two_tone(d, sweep)
    b = [solid(f, d, 'body', 5000), solid(f, glass, 'glass', 620), solid(f, gr, 'trim', 70), solid(f, low, 'trim', 90), solid(f, tail, 'tail', 90), solid(f, bump, 'black', 160), solid(f, dk, 'dark', 900), solid(f, wh, 'white', 700)]
    for y in (.645, .68, .715): b.append(rbox((2.108, y, 0), (.03, .012, 1.16), .005, 'black'))
    b += both(*lamp((2.075, .705, .82), .095)); b += both(*lamp((2.10, .41, .92), .06, 'black', 'amber', .05))
    # lamp pod on the nose, scoop, roof wing, mud flaps, mirrors, sump guard
    b.append(rbox((1.93, .90, 0), (.10, .10, 1.10), .035, 'black')); b += [q for z in (-.42, -.14, .14, .42) for q in lamp((1.99, .955, z), .125, 'chrome', 'head', .10)]
    g = Field((-.25, .35), (1.40, 1.62), (-.32, .32)); sc = smax(g.side([(-.22, 1.42), (-.20, 1.465, .05), (.22, 1.585, .04), (.30, 1.56, .03), (.26, 1.42)]), np.abs(g.Z) - .27, .06); sc, ho = inlay(sc, np.maximum(np.maximum(np.abs(g.Z) - .21, np.abs(g.Y - 1.52) - .032), .1 - g.X), .09, .035); b += [solid(g, sc, 'dark', 220), solid(g, ho, 'trim', 30)]
    w = Field((-2.22, -1.55), (1.34, 1.62), (-.92, .92)); wd = smax(w.side([(-2.16, 1.55, .015), (-1.68, 1.475, .03), (-1.62, 1.50, .03), (-1.80, 1.535, .1), (-2.16, 1.585, .01)], y=w.Y + .04 * w.Z ** 2), np.abs(w.Z) - .86, .05); b.append(solid(w, wd, 'dark', 260)); b += both(rbox((-1.84, 1.47, .70), (.34, .14, .035), .012, 'black'))
    b += both(rbox((-1.86, .33, 1.03), (.03, .42, .34), .012, 'red'), rbox((.62, .33, 1.03), (.03, .34, .30), .012, 'red'), rbox((.72, 1.06, 1.05), (.15, .13, .20), .05, 'dark', 2), rbox((.645, 1.06, 1.055), (.012, .09, .15), .004, 'chrome'), rbox((-.24, .86, 1.082), (.15, .025, .03), .01, 'black'))
    b += [rbox((2.13, .245, 0), (.36, .04, 1.5), .015, 'alu', M=rot('z', .22))] + both(rbox((0, .265, 1.04), (1.62, .10, .12), .03, 'black')) + [lathe([(-.12, .05), (-.12, .066), (.12, .066)], 'chrome', 12, 'x', (-2.15, .33, -.55)), tube([(-1.45, 1.46, .45), (-1.52, 1.85, .45)], [.010, .006], 'black', 5)]
    b += [q for x, y in W for q in liner(x, y, .526, .605, 1.12)]
    return dict(body=b, meshes=dict(wheel=wheel(.48, .40, .345, 'five', 7, 'white', brake=True)), wheels=car_wheels(1.30, -1.30, 1.0, .48, .48), decals=[((-.62, 1.5, 0), .33, (0, -1, 0), (1, 0, 0))] + [((.16, .72, s), .235, (0, 0, -s), (0, 1, 0)) for s in (-1, 1)])


# ------------------------------------------------------------------ drift coupe
def drifter():
    f = Field((-2.46, 2.46), (.14, 1.40), (-1.36, 1.36)); Z2 = f.Z ** 2; W = [(1.36, .47), (-1.36, .47)]
    d = f.side([(-2.24, .24, .05), (-2.34, .44, .10), (-2.32, .90, .05), (-2.08, .95, .05), (-1.2, .91, .5), (.72, .87, .5), (1.75, .74, .5), (2.24, .57, .12), (2.34, .34, .06), (2.26, .19, .04)], x=f.X + .11 * Z2 * np.sign(f.X), y=f.Y + .04 * Z2)
    d = smax(d, f.front(mf([(0, .1), (1.04, .1, .1), (1.13, .50, .3), (1.04, .96, .14), (0, 1.2)])), .10); d = smax(d, f.plan(mirrored([(-2.5, 1.02, .2), (-1.4, 1.12, .6), (0, 1.08, .8), (1.4, 1.12, .5), (2.5, .90, .4)])), .10)
    fend = lambda pts, z0: smax(smax(f.side(pts), np.abs(f.Z) - 1.12, .12), z0 - np.abs(f.Z), .2); d = smin(d, fend([(2.2, .4), (2.04, .82, .2), (1.45, 1.10, .5), (.7, .97, .4), (.5, .4)], .58), .12); d = smin(d, fend([(-.5, .4), (-.62, .94, .3), (-1.36, 1.10, .7), (-2.1, .97, .3), (-2.2, .4)], .62), .12)
    cab = f.side([(.96, .85, .05), (.18, 1.27, .20), (-.40, 1.335, .5), (-.88, 1.29, .4), (-1.72, .93, .1), (-1.7, .7)], x=f.X + .16 * Z2, y=f.Y + .045 * Z2); cab = smax(cab, f.front(mf([(0, .6), (.93, .6), (.88, .92, .1), (.65, 1.38, .1), (0, 1.45)])), .12); d = smin(d, cab, .04)
    kit = 9.      # bolt-on arches, wider than the body
    for x, y in W: kit = np.minimum(kit, np.maximum(smax(f.cyl_z(x, y, .655), np.abs(f.Z) - 1.295, .08), np.maximum(1.0 - np.abs(f.Z), .24 - f.Y)))
    d = arches(f, d, W, .53, .66); kit = arches(f, kit, W, .53, .66); bow = f.X + .16 * Z2
    side = np.maximum(np.minimum(f.side([(.60, .945, .03), (.12, 1.215, .06), (-.42, 1.262, .03), (-.42, .945, .03)]), f.side([(-.51, .945, .03), (-.51, 1.262, .03), (-.88, 1.215, .06), (-1.26, 1.0, .05), (-1.18, .945, .03)])), np.maximum(.5 - np.abs(f.Z), np.abs(f.Z) - .92))
    ws = np.maximum(f.plan(mirrored([(.20, 0), (.20, .54, .05), (.88, .70, .06), (.91, 0)]), x=bow), .85 - f.Y); rw = np.maximum(f.plan(mirrored([(-.90, 0), (-.92, .53, .05), (-1.52, .62, .08), (-1.56, 0)])), .95 - f.Y); d, glass = inlay(d, np.maximum(np.minimum(np.minimum(side, ws), rw), cab - .03), .035, .014)
    d, gr = inlay(d, np.maximum(f.front(mf([(0, .26), (.70, .26, .05), (.80, .44, .05), (0, .46)])), 1.9 - f.X), .10, .06); d, lens = inlay(d, np.maximum(f.look(fillet([(.50, .575, .02), (.95, .575, .04), (.93, .70, .04), (.50, .665, .02)]), np.abs(f.Z), f.Y), 1.6 - f.X), .06, .020); d, bar = inlay(d, np.maximum(f.front(mf([(0, .72), (.94, .72, .03), (.94, .83, .03), (0, .83)])), f.X + 1.9), .04, .010); d, dif = inlay(d, np.maximum(f.front(mf([(0, .2), (.84, .2, .05), (.92, .46, .05), (0, .48)])), f.X + 1.9), .06, .02)
    hood = f.plan(mirrored([(1.0, 0), (.98, .72, .05), (2.02, .60, .10), (2.06, 0)])); d = f.seam(d, np.maximum(np.abs(hood), .55 - f.Y), .010, .022); d = f.seam(d, np.maximum(np.abs(f.side([(.64, .32, .04), (.68, .84, .05), (.58, .90, .03), (-.46, .90, .03), (-.50, .5, .1), (-.38, .32, .06)])), .7 - np.abs(f.Z)), .010, .024)
    d, vt = inlay(d, np.maximum(f.look(fillet([(1.18, .30, .03), (1.26, .60, .03), (1.50, .54, .03), (1.42, .30, .03)]), f.X, np.abs(f.Z)), .6 - f.Y), .06, .04)
    # livery: dark lightning wedge down the flank, white centre stripe
    fl = .85 - np.abs(f.Z); d, dk = two_tone(d, np.maximum(np.minimum(f.side([(-2.4, .52), (-2.4, .70), (-.62, .70, .01), (-.78, .60, .01), (1.0, .56), (.62, .42, .01), (.76, .52, .01)]), f.side([(-.9, .20), (-.40, .42), (.7, .42), (.7, .1), (-.9, .1)])), fl)); d, wh = two_tone(d, np.maximum(np.maximum(np.abs(f.Z + .0) - .20, .56 - f.Y), np.maximum(.012 - np.minimum(ws, rw), -1.96 - f.X)))
    b = [solid(f, d, 'body', 4800), solid(f, kit, 'dark', 900), solid(f, glass, 'glass', 620), solid(f, gr, 'trim', 90), solid(f, lens, 'glass', 120), solid(f, bar, 'tail', 130), solid(f, dif, 'black', 130), solid(f, vt, 'trim', 90), solid(f, dk, 'dark', 380), solid(f, wh, 'white', 360)]
    b += both(*[rbox((2.09 - .11 * (z - .6), .625, z), (.10, .055, .15), .022, 'head') for z in (.61, .81)])
    for x, y in W: b += both(*[disc(.020, .02, 'chrome', 6, 'z', (x + .595 * math.cos(a), y + .595 * math.sin(a), 1.296)) for a in np.linspace(.12, PI - .12, 7)])
    for y in (.32, .39): b.append(rbox((2.215, y, 0), (.05, .016, 1.25), .006, 'black'))
    b += [rbox((2.23, .175, 0), (.56, .04, 2.2), .016, 'black', taper=lambda v: np.c_[v[:, 0] - .24 * v[:, 2] ** 2, v[:, 1:]])] + both(rbox((2.02, .44, 1.0), (.30, .025, .20), .01, 'black', M=rot('z', -.28)), rbox((1.98, .30, 1.03), (.30, .025, .18), .01, 'black', M=rot('z', -.28)), rbox((0, .215, 1.12), (1.62, .07, .22), .025, 'black'))
    # tall wing with end plates and swan necks
    w = Field((-2.42, -1.72), (1.26, 1.62), (-1.22, 1.22)); wd = np.minimum(smax(w.side([(-2.24, 1.47, .015), (-1.84, 1.375, .03), (-1.80, 1.40, .03), (-2.0, 1.455, .15), (-2.24, 1.505, .01)]), np.abs(w.Z) - 1.16, .02), smax(w.side([(-2.36, 1.575, .01), (-2.24, 1.525, .015), (-2.22, 1.545, .015), (-2.36, 1.60, .01)]), np.abs(w.Z) - 1.16, .02)); b.append(solid(w, wd, 'dark', 420))
    b += both(rbox((-2.07, 1.44, 1.175), (.62, .32, .03), .012, 'white'), tube([(-1.72, .86, .55), (-1.72, 1.25, .55), (-1.86, 1.50, .55), (-2.0, 1.47, .55)], .032, 'black', 6, round_=.12), rbox((.56, 1.0, 1.0), (.13, .10, .20), .045, 'dark', 2), rbox((.495, 1.0, 1.005), (.012, .07, .15), .004, 'chrome'), rbox((-.28, .81, 1.075), (.15, .025, .03), .01, 'black'))
    b += [lathe([(-.16, .085), (-.16, .108), (.14, .108)], 'chrome', 16, 'x', (-2.30, .33, .58)), disc(.083, .02, 'trim', 12, 'x', (-2.36, .33, .58))]; t = np.linspace(0, TAU, 11)[:-1]; b += [tube(np.c_[2.34 + .07 * np.cos(t), .33 + .07 * np.sin(t), np.full(10, -.55)], .020, 'red', 6, closed=True)]
    for z in (-.30, 0, .30): b.append(rbox((-2.28, .27, z), (.24, .16, .018), .006, 'trim'))
    b += [q for x, y in W for q in liner(x, y, .523, .665, 1.2)]
    return dict(body=b, meshes=dict(wheel=wheel(.47, .44, .36, 'mesh', 10, 'gold', tris=620, deep=.07)), wheels=car_wheels(1.36, -1.36, 1.07, .47, .47), decals=[((-.42, 1.4, 0), .31, (0, -1, 0), (1, 0, 0))] + [((.12, .66, s), .20, (0, 0, -s), (0, 1, 0)) for s in (-1, 1)])


# ------------------------------------------------------------------ luxury SUV
def suv():
    f = Field((-2.46, 2.46), (.28, 2.12), (-1.28, 1.28)); Z2 = f.Z ** 2; W = [(1.38, .57), (-1.38, .57)]
    d = f.side([(-2.22, .36, .06), (-2.34, .60, .10), (-2.32, 1.30, .08), (-1.0, 1.34, .5), (1.15, 1.31, .3), (2.14, 1.20, .16), (2.32, 1.02, .08), (2.36, .52, .08), (2.22, .36, .05)], x=f.X + .07 * Z2 * np.sign(f.X), y=f.Y + .035 * Z2)
    d = smax(d, f.front(mf([(0, .2), (1.08, .2, .1), (1.16, .80, .4), (1.10, 1.36, .10), (0, 1.6)])), .12); d = smax(d, f.plan(mirrored([(-2.5, 1.08, .2), (0, 1.17, .9), (2.5, 1.0, .3)])), .12); d = pads(f, d, W, .78, .76, 1.215, .08, 1.20)
    cab = f.side([(1.28, 1.28, .05), (.62, 1.90, .16), (-.6, 1.975, .9), (-1.95, 1.93, .14), (-2.24, 1.30, .08), (-2.1, 1.0)], x=f.X + .10 * Z2, y=f.Y + .03 * Z2); cab = smax(cab, f.front(mf([(0, .9), (1.07, .9), (1.04, 1.32, .1), (.84, 2.02, .12), (0, 2.1)])), .12); d = smin(d, cab, .05); d = arches(f, d, W, .635, .66)
    side = np.maximum(np.minimum(np.minimum(f.side([(.94, 1.375, .03), (.52, 1.80, .06), (-.24, 1.86, .03), (-.24, 1.375, .03)]), f.side([(-.33, 1.375, .03), (-.33, 1.86, .03), (-1.16, 1.86, .03), (-1.16, 1.375, .03)])), f.side([(-1.25, 1.375, .03), (-1.25, 1.86, .03), (-1.80, 1.83, .06), (-1.98, 1.44, .05), (-1.9, 1.375, .03)])), .6 - np.abs(f.Z))
    ws = np.maximum(f.front(mf([(0, 1.37), (.88, 1.37, .05), (.73, 1.85, .06), (0, 1.87)])), .5 - f.X); rw = np.maximum(f.front(mf([(0, 1.44), (.86, 1.44, .05), (.74, 1.83, .06), (0, 1.84)])), f.X + 1.85); sun = np.maximum(f.plan(mirrored([(.36, 0), (.36, .58, .05), (-.86, .58, .05), (-.86, 0)])), 1.85 - f.Y); d, glass = inlay(d, np.maximum(np.minimum(np.minimum(np.minimum(side, ws), rw), sun), cab - .03), .035, .012)
    grm = np.maximum(f.front(mf([(0, .62), (.46, .62, .06), (.62, .86, .06), (.52, 1.10, .05), (0, 1.12)])), 1.9 - f.X); fr = grm - .045; d = np.minimum(d, np.maximum(np.maximum(d - .02, fr), -grm)); d, gr = inlay(d, grm, .08, .055)
    d, lens = inlay(d, np.maximum(f.look(fillet([(.68, .96, .02), (1.12, .99, .04), (1.12, 1.10, .04), (.66, 1.09, .02)]), np.abs(f.Z), f.Y), 1.7 - f.X), .06, .015); d, tail = inlay(d, np.maximum(np.minimum(f.look(fillet([(.62, 1.10, .02), (1.2, 1.10, .02), (1.2, 1.23, .02), (.62, 1.23, .02)]), np.abs(f.Z), f.Y), f.front(mf([(0, 1.15), (.7, 1.15), (.7, 1.18), (0, 1.18)]))), f.X + 1.96), .04, .008)
    doors = np.minimum(np.abs(f.side([(1.0, .48, .04), (1.0, 1.24, .04), (-.285, 1.28, .02), (-.285, .48, .04)])), np.abs(f.side([(-.285, .48), (-.285, 1.28), (-1.20, 1.28, .04), (-1.16, 1.0, .1), (-.72, .48, .1)]))); d = f.seam(d, np.maximum(doors, .8 - np.abs(f.Z)), .010, .024); d = f.seam(d, np.maximum(np.abs(f.plan(mirrored([(1.24, 0), (1.22, .92, .04), (2.10, .84, .08), (2.12, 0)]))), 1.05 - f.Y), .010, .022); crease = np.maximum(np.abs(f.Y - 1.12 - .03 * f.X) - .012, 1.0 - np.abs(f.Z)); d = smax(d, -np.maximum(crease, -(d + .012)), .02)
    clad = np.minimum(f.Y - .47, np.maximum(np.minimum(f.cyl_z(1.38, .57, .715), f.cyl_z(-1.38, .57, .715)), 1.03 - np.abs(f.Z))); d, cl = inlay(d, clad, .04, -.010, 0.)
    b = [solid(f, d, 'metallic', 5200), solid(f, glass, 'glass', 760), solid(f, gr, 'trim', 90), solid(f, lens, 'glass', 110), solid(f, tail, 'tail', 160), solid(f, cl, 'black', 900)]
    b += [rbox((2.275, y, 0), (.05, .022, 1.02 - abs(y - .87) * 1.0), .008, 'chrome') for y in (.69, .76, .83, .90, .97, 1.04)] + [rbox((2.30, .87, 0), (.05, .46, .035), .012, 'chrome')]; fz = [(0, .575), (.49, .575), (.665, .86), (.55, 1.145), (0, 1.155)]; b += [tube([(2.315 - .05 * z * z, y, z) for z, y in fz[1:]] + [(2.315, 1.15, 0)] + [(2.315 - .05 * z * z, y, -z) for z, y in reversed(fz[1:])] + [(2.315, .575, 0)], .026, 'chrome', 6, closed=True)]
    b += both(rbox((2.205, 1.035, .88), (.07, .045, .28), .018, 'head', M=rot('y', -.22)), *lamp((2.24, .60, .86), .07, 'chrome', 'head', .05), rbox((-.42, 1.345, 1.092), (2.72, .028, .03), .010, 'chrome'), tube([(.34, 1.86, .78), (.24, 1.99, .78), (-1.72, 1.99, .78), (-1.82, 1.86, .78)], .030, 'chrome', 6, round_=.08), rbox((.92, 1.42, 1.16), (.17, .16, .22), .06, 'metallic', 2), rbox((.835, 1.42, 1.165), (.012, .11, .17), .004, 'chrome'), rbox((0, .40, 1.17), (1.72, .05, .20), .02, 'alu'), rbox((-.12, 1.18, 1.142), (.18, .03, .035), .012, 'chrome'), rbox((-1.02, 1.18, 1.142), (.18, .03, .035), .012, 'chrome'))
    b += [rbox((2.27, .43, 0), (.12, .09, 1.1), .03, 'alu', M=rot('z', .3)), rbox((-2.27, .43, 0), (.12, .09, 1.1), .03, 'alu', M=rot('z', -.3))] + both(rbox((-2.31, .47, .80), (.10, .075, .24), .03, 'chrome')); g = Field((-2.36, -1.86), (1.84, 2.06), (-.86, .86)); b.append(solid(g, smax(g.side([(-2.26, 1.90, .015), (-1.94, 1.90, .02), (-1.90, 1.955, .03), (-2.26, 1.945, .015)]), np.abs(g.Z) - .78, .05), 'metallic', 160)); b.append(rbox((-1.80, 1.985, 0), (.20, .07, .035), .015, 'metallic', taper=lambda v: np.c_[v[:, 0], v[:, 1] * np.clip(.75 - v[:, 0] * 2.5, .3, 1), v[:, 2]]))
    b += [q for x, y in W for q in liner(x, y, .628, .665, 1.14)]
    return dict(body=b, meshes=dict(wheel=wheel(.57, .40, .43, 'split', 6, 'chrome', tris=520)), wheels=car_wheels(1.38, -1.38, 1.02, .57, .57), decals=[((-1.27, 2.05, 0), .32, (0, -1, 0), (1, 0, 0))] + [((.36, .86, s), .23, (0, 0, -s), (0, 1, 0)) for s in (-1, 1)])
