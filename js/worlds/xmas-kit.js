// Shared props for the Christmas edition (christmas.html): Kleeschen and the Housecker, Boxemännchen, clementines and
// walnuts, foil chocolates, presents, fairy lights. Built from the Time Machine kit's painted parts (tmTools), so each
// returns a list of parts to merge with toy() or geoOf(); sizes are real-world centimetres (1 unit = 1 cm).
// Once a table has loaded the Blender models (loadProps('<table> xmas') and TM.use), the same lists stand for the models of
// _dev/props/xmas.py: toy() puts those up instead, and the X functions that build whole objects use them too.
import { loadProps } from '../props.js';

const PI = Math.PI, TAU = PI * 2;

// the year the Silvester Cup rings in (it opens on 28 December 2026)
export const NEW_YEAR = '2027';
export const LUX = { red: 0xed2939, white: 0xffffff, blue: 0x00a1de };
export const XCOL = { robe: 0xb8162b, robeDark: 0x8e0f20, gold: 0xe8b93a, skin: 0xf1c7a4, beard: 0xf7f4ee, alb: 0xf3efe6, brioche: 0xc98a3c, briocheTop: 0x9a5b22, raisin: 0x2a1610, pearl: 0xfbf7ee };

// the bang of a rocket bursting at [x, y, z]
export function bang(game, spot, vol = 0.22) {
  game.sound.noiseBurst(0.5, { freq: 240, vol, pan: game.panOf(spot[0], spot[2]) });
  game.sound.noiseBurst(0.9, { freq: 3800, q: 0.7, type: 'highpass', vol: vol * 0.35, pan: game.panOf(spot[0], spot[2]) });
}

export function xmasTools(TM) {
  const { G, P, T } = TM;
  // parts of the simple version, together with how to make the model: build(BL) -> object standing at the origin
  const as = (parts, build) => Object.assign(parts, { build });
  const model = (name, s = 1, sy = s, sz = s) => (BL) => { const m = BL.mesh(name); m.scale.set(s, sy, sz); return m; };
  const tinted = (name, color, s = 1, sy = s, sz = s) => (BL) => { const m = BL.one(name, color, BL.thin); m.scale.set(s, sy, sz); return m; };
  const has = (name) => { const BL = TM.models(); return BL && BL.has(name) ? BL : null; };

  // Kleeschen (Saint Nicholas): red cope over a white alb, white beard, a red mitre with gold bands and a gold
  // crosier in his left hand. Stands at the origin facing +x, about h tall.
  function kleeschen(h = 6, { staff = true } = {}) {
    const k = h / 6, c = XCOL, parts = [];
    parts.push(P(G.cyl(0.95 * k, 1.35 * k, 3.4 * k, 14), c.alb, 0, 1.7 * k, 0));                       // alb
    parts.push(P(G.cyl(1.0 * k, 1.55 * k, 3.1 * k, 14, true), c.robe, -0.12 * k, 1.85 * k, 0));        // cope
    parts.push(P(G.box(0.12 * k, 3.0 * k, 0.5 * k), c.gold, 1.02 * k, 1.85 * k, 0, { rz: -0.1 }));      // orphrey down the front
    parts.push(P(G.cyl(1.04 * k, 1.04 * k, 0.32 * k, 14), c.gold, -0.06 * k, 3.25 * k, 0));             // collar
    parts.push(P(G.sph(0.72 * k, 12), c.skin, 0.1 * k, 4.0 * k, 0));                                   // face
    parts.push(P(G.cone(0.78 * k, 1.5 * k, 10), c.beard, 0.42 * k, 3.35 * k, 0, { rz: PI }));            // beard
    parts.push(P(G.sph(0.5 * k, 8), c.beard, 0.55 * k, 3.75 * k, 0, { sy: 0.55, sx: 0.7 }));             // moustache
    parts.push(P(G.sph(0.12 * k, 5), 0x2a1a12, 0.68 * k, 4.18 * k, 0.24 * k), P(G.sph(0.12 * k, 5), 0x2a1a12, 0.68 * k, 4.18 * k, -0.24 * k));
    // mitre: two tall points, front and back, with a gold band round and up the middle
    parts.push(P(G.cone(0.74 * k, 1.9 * k, 4), c.robe, 0.1 * k, 5.3 * k, 0, { ry: PI / 4, sz: 0.62 }));
    parts.push(P(G.cyl(0.74 * k, 0.76 * k, 0.26 * k, 12), c.gold, 0.1 * k, 4.5 * k, 0));
    parts.push(P(G.box(0.1 * k, 1.5 * k, 0.16 * k), c.gold, 0.56 * k, 5.15 * k, 0, { rz: 0.28 }));
    parts.push(P(G.box(0.1 * k, 0.16 * k, 0.6 * k), c.gold, 0.44 * k, 5.45 * k, 0, { rz: 0.28 }));
    // hands
    parts.push(P(G.sph(0.3 * k, 6), c.skin, 0.6 * k, 2.5 * k, -1.05 * k), P(G.sph(0.3 * k, 6), c.skin, 0.9 * k, 2.6 * k, 0.75 * k));
    if (staff) {
      parts.push(P(G.cyl(0.11 * k, 0.11 * k, 6.2 * k, 6), c.gold, 0.6 * k, 3.0 * k, -1.08 * k));
      parts.push(P(G.tor(0.55 * k, 0.12 * k, PI * 1.5, 12), c.gold, 0.6 * k, 6.4 * k, -1.08 * k + 0.55 * k, { ry: PI / 2 }));
    }
    return as(parts, model('kleeschen', k));
  }
  // the Housecker: Kleeschen's dark companion, a brown hooded robe and a bundle of twigs (for naughty children)
  function housecker(h = 6) {
    const k = h / 6, parts = [];
    parts.push(P(G.cyl(0.9 * k, 1.45 * k, 4.0 * k, 12), 0x3b2a1e, 0, 2.0 * k, 0));
    parts.push(P(G.sph(0.95 * k, 10), 0x2e2017, 0, 4.25 * k, 0, { sy: 1.15 }));
    parts.push(P(G.sph(0.6 * k, 8), 0x5a3a28, 0.45 * k, 4.15 * k, 0, { sx: 0.6 }));
    parts.push(P(G.sph(0.14 * k, 5), 0xf2e8d8, 0.8 * k, 4.3 * k, 0.22 * k), P(G.sph(0.14 * k, 5), 0xf2e8d8, 0.8 * k, 4.3 * k, -0.22 * k));
    parts.push(P(G.cyl(0.95 * k, 0.95 * k, 0.25 * k, 12), 0x1d140e, 0, 2.6 * k, 0));
    for (let i = 0; i < 7; i++) parts.push(P(G.cyl(0.05 * k, 0.08 * k, 4.6 * k, 4), 0x5b4026, 0.9 * k, 3.0 * k, (0.75 + (i - 3) * 0.08) * k, { rz: -0.35 + (i % 3) * 0.12, rx: (i - 3) * 0.05 }));
    parts.push(P(G.cyl(0.24 * k, 0.24 * k, 0.3 * k, 8), 0x8a6a3a, 0.62 * k, 2.3 * k, 0.75 * k, { rz: -0.35 }));
    return as(parts, model('housecker', k));
  }
  // a Boxemännchen: the glazed brioche man of Saint Nicholas' Day, lying on its back, head towards +x, ~len long
  function boxemann(len = 15, { raisins = true, sugar = true, glaze = XCOL.brioche } = {}) {
    const k = len / 15, top = XCOL.briocheTop, parts = [];
    parts.push(P(G.sph(2.6 * k, 12), glaze, 5.0 * k, 1.1 * k, 0, { sy: 0.52 }));                     // head
    parts.push(P(G.cap(2.4 * k, 3.4 * k, 10), glaze, 0.4 * k, 1.25 * k, 0, { rz: PI / 2, sy: 0.55 * 1, sx: 1 }));
    parts.push(P(G.sph(2.5 * k, 12), top, 0.4 * k, 1.75 * k, 0, { sx: 1.55, sy: 0.3, sz: 0.98 }));    // browned back
    for (const s of [-1, 1]) {
      parts.push(P(G.cap(0.95 * k, 3.6 * k, 8), glaze, 1.8 * k, 1.0 * k, s * 3.2 * k, { rx: PI / 2 - s * 0.55, sy: 0.6 }));  // arms
      parts.push(P(G.cap(1.15 * k, 4.4 * k, 8), glaze, -4.0 * k, 1.0 * k, s * 1.55 * k, { rz: PI / 2, ry: s * 0.18, sy: 0.62 })); // legs
    }
    if (raisins) {
      parts.push(P(G.sph(0.32 * k, 6), XCOL.raisin, 5.6 * k, 2.25 * k, 0.75 * k), P(G.sph(0.32 * k, 6), XCOL.raisin, 5.6 * k, 2.25 * k, -0.75 * k));
      for (const x of [2.2, 0.6, -1.0]) parts.push(P(G.sph(0.34 * k, 6), XCOL.raisin, x * k, 2.45 * k, 0));
    }
    if (sugar) for (let i = 0; i < 9; i++) parts.push(P(G.ico(0.22 * k), XCOL.pearl, (-2 + Math.cos(i * 2.3) * 3.2) * k, 2.35 * k, Math.sin(i * 1.7) * 1.6 * k));
    return as(parts, model('boxemann', k));
  }
  // a clementine with a stalk and a leaf (r ~ 2.8)
  function clementine(r = 2.8) {
    return as([P(G.sph(r, 14), 0xf28a1c, 0, r * 0.94, 0, { sy: 0.88 }), P(G.cyl(0.18, 0.22, 0.5, 5), 0x4a5a22, 0, r * 1.8, 0), P(G.sph(0.9, 6), 0x2f7a32, 0.7, r * 1.8, 0, { sy: 0.18, sz: 0.5, ry: 0.4 })], model('clementine', r / 2.8));
  }
  // a walnut (r ~ 1.6): two lumpy halves and a seam
  function walnut(r = 1.6) {
    return as([P(G.ico(r), 0xa8814e, 0, r * 0.9, 0, { sx: 1.1, sy: 0.92 }), P(G.tor(r * 0.95, r * 0.12, TAU, 14), 0x7a5a32, 0, r * 0.9, 0, { rx: PI / 2 })], model('walnut', r / 1.6));
  }
  // a chocolate Kleeschen wrapped in red and gold foil (h tall, standing)
  function chocKleeschen(h = 8) {
    const k = h / 8;
    return as([
      P(G.cyl(1.4 * k, 1.9 * k, 4.6 * k, 12), 0xc0182c, 0, 2.3 * k, 0), P(G.cyl(1.92 * k, 1.92 * k, 0.4 * k, 12), 0xe8b93a, 0, 0.2 * k, 0),
      P(G.sph(1.25 * k, 12), 0xf2d6b8, 0, 5.3 * k, 0), P(G.cone(1.2 * k, 2.0 * k, 10), 0xf7f2ea, 0.4 * k, 4.6 * k, 0, { rz: PI, sx: 0.8 }),
      P(G.cone(1.15 * k, 2.6 * k, 4), 0xc0182c, 0, 7.0 * k, 0, { ry: PI / 4, sz: 0.65 }), P(G.cyl(1.17 * k, 1.17 * k, 0.32 * k, 12), 0xe8b93a, 0, 6.05 * k, 0),
      P(G.box(0.14 * k, 2.2 * k, 0.2 * k), 0xe8b93a, 1.05 * k, 2.6 * k, 0),
    ], model('chocsanta', k));
  }
  // a wrapped present: box w x h x d, ribbon cross and bow on top
  function present(w, h, d, color, ribbon = 0xe8b93a) {
    const rw = Math.min(w, d) * 0.12;
    return as([
      P(G.rbox(w, h, d, Math.min(0.5, h * 0.08)), color, 0, h / 2, 0),
      P(G.box(w + 0.08, h + 0.08, rw), ribbon, 0, h / 2, 0), P(G.box(rw, h + 0.08, d + 0.08), ribbon, 0, h / 2, 0),
      P(G.tor(rw * 1.6, rw * 0.45, TAU, 10), ribbon, -rw * 1.4, h + rw * 0.9, 0, { ry: 0.3, rx: 0.4 }), P(G.tor(rw * 1.6, rw * 0.45, TAU, 10), ribbon, rw * 1.4, h + rw * 0.9, 0, { ry: -0.3, rx: -0.4 }),
    ], (BL) => {
      const g = new T.Group(), b = tinted('bow', ribbon, Math.min(w, d) / 5)(BL);
      b.position.y = h;
      return g.add(tinted('gift', color, w / 5, h / 4, d / 5)(BL), tinted('ribbon', ribbon, w / 5, h / 4, d / 5)(BL), b);
    });
  }
  // many presents that stay where they are, as instances: list of { x, y, z, ry, w, h, d, color, ribbon }. Only the models: check has('gift') first
  function presents(list) {
    const BL = has('gift'), box = (p) => ({ x: p.x, y: p.y, z: p.z, ry: p.ry, sx: p.w / 5, sy: p.h / 4, sz: p.d / 5 });
    if (!BL || !list.length) return;
    BL.many('gift', list.map((p) => ({ ...box(p), color: p.color })));
    BL.many('ribbon', list.map((p) => ({ ...box(p), color: p.ribbon ?? 0xe8b93a })), { cast: false });
    BL.many('bow', list.map((p) => ({ x: p.x, y: (p.y || 0) + p.h, z: p.z, ry: (p.ry || 0) + 0.3, s: Math.min(p.w, p.d) / 5, color: p.ribbon ?? 0xe8b93a })), { cast: false, mat: BL.thin });
  }
  // a little Luxembourg flag on a stick (red, white, light blue), ~h tall, facing the camera
  function flag(h = 7) {
    const k = h / 7;
    return as([P(G.cyl(0.1 * k, 0.1 * k, h, 5), 0xd9c9a8, 0, h / 2, 0), P(G.box(2.8 * k, 0.6 * k, 0.06), LUX.red, 1.45 * k, h - 0.3 * k, 0), P(G.box(2.8 * k, 0.6 * k, 0.06), LUX.white, 1.45 * k, h - 0.9 * k, 0), P(G.box(2.8 * k, 0.6 * k, 0.06), LUX.blue, 1.45 * k, h - 1.5 * k, 0)], model('flag', k));
  }
  // fairy lights: a thin dark wire through world points [[x, y, z], ...] with a bulb every `spacing`; returns
  // { wire, bulbs } where bulbs is an InstancedMesh with emissive colours (twinkle it with twinkle(time))
  function fairyLights(K, pts, spacing = 2.4, colors = [0xffd27a, 0xff6a4a, 0x7ad0ff, 0x9dff7a, 0xffa8e0], size = 0.42) {
    const list = [], segs = [];
    let carry = 0;
    for (let i = 0; i < pts.length - 1; i++) {
      const [x0, y0, z0] = pts[i], [x1, y1, z1] = pts[i + 1], L = Math.hypot(x1 - x0, y1 - y0, z1 - z0);
      segs.push(P(G.cyl(0.06, 0.06, L, 4), 0x1f2a1f, (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2, { ry: -Math.atan2(z1 - z0, x1 - x0), rz: Math.atan2(y1 - y0, Math.hypot(x1 - x0, z1 - z0)) - PI / 2, order: 'YZX' }));
      for (let d = spacing - carry; d < L; d += spacing) { const f = d / L; list.push({ x: x0 + (x1 - x0) * f, y: y0 + (y1 - y0) * f - 0.35, z: z0 + (z1 - z0) * f, color: colors[list.length % colors.length] }); }
      carry = (carry + L) % spacing;
    }
    const wire = segs.length ? TM.toy(segs, K.std({ vertexColors: true, roughness: 0.8 }), 0, 0, 0, 0, { cast: false }) : null;
    const neat = !!has('star'), mat = neat ? new T.MeshBasicMaterial({ color: new T.Color(1.9, 1.9, 1.9) }) : K.std({ color: 0xffffff, emissive: 0xffffff, emissiveIntensity: 1.6, roughness: 0.3, vertexColors: false }); // (with the models: bulbs that shine in their own colour)
    const bulbs = K.instances(new T.SphereGeometry(size, 8, 6), mat, list, { colors: true, cast: false });
    const base = list.map((b) => new T.Color(b.color));
    const tmp = new T.Color();
    return {
      wire, bulbs, n: list.length,
      twinkle(time) {
        for (let i = 0; i < list.length; i++) {
          const k = 0.55 + 0.45 * Math.max(0, Math.sin(time * 2.1 + i * 1.7)) ** 2;
          bulbs.setColorAt(i, tmp.copy(base[i]).multiplyScalar(k));
        }
        bulbs.instanceColor.needsUpdate = true;
      },
    };
  }
  // a candle: wax column, wick, flame (the flame mesh is returned separately so it can flicker)
  function candle(K, x, z, h = 9, r = 1.4, wax = 0xf2e6c8) {
    const body = TM.toy(as([P(G.cyl(r, r, h, 14), wax, 0, h / 2, 0), P(G.cyl(0.06, 0.06, 0.6, 4), 0x222222, 0, h + 0.3, 0)], tinted('candle', wax, r / 1.4, h / 9)), K.std({ vertexColors: true, roughness: 0.6 }), x, 0, z);
    const BL = has('flame'), flame = BL ? new T.Group().add(BL.mesh('flame')) : K.mesh(new T.SphereGeometry(0.42, 10, 8), K.std({ color: 0xffc46a, emissive: 0xffa53a, emissiveIntensity: 2.4, roughness: 1 }), x, h + 0.95, z, { cast: false });
    if (BL) { const m = flame.children[0]; m.castShadow = false; m.scale.set(1.15, 0.62, 1.15); flame.position.set(x, h + (h / 9) * 0.35 + 0.45, z); K.group.add(flame); } // (the tables stretch it 1.9 times and make it flicker)
    flame.scale.set(1, 1.9, 1);
    K.circle(x, z, r + 0.2, h, { mat: 'soft' });
    K.contact(x, z, r * 1.8, r * 1.8, 0.35);
    return { body, flame };
  }
  // a Christmas-market chalet: timber hut w x d with a snowy gable roof, a counter and a warm lit window (front = +z)
  let stalls = 0;
  function chalet(w = 16, d = 11, h = 8, sign = 0xc8283a) {
    const rl = d * 0.62, parts = [
      P(G.box(w, h, d), 0x8a5a32, 0, h / 2, 0), P(G.box(w + 0.3, 0.5, d + 0.3), 0x6a4020, 0, h * 0.45, 0),
      P(G.box(w * 0.7, h * 0.36, 0.4), 0xffd27a, 0, h * 0.62, d / 2 + 0.05), P(G.box(w * 0.8, 0.6, 2.2), 0x6a4020, 0, h * 0.42, d / 2 + 1),
      P(G.box(w * 0.5, 1.6, 0.3), sign, 0, h + 0.2, d / 2 + 0.4),
    ];
    for (const sd of [-1, 1]) {
      parts.push(P(G.box(w + 2, 0.7, rl), 0x5a3a22, 0, h + rl * 0.26, sd * rl * 0.42, { rx: sd * 0.56 }));
      parts.push(P(G.box(w + 2.2, 0.8, rl * 0.92), 0xf6fbff, 0, h + rl * 0.26 + 0.55, sd * rl * 0.42, { rx: sd * 0.56 }));
    }
    parts.push(P(G.box(w + 2.3, 1.2, 1.6), 0xf6fbff, 0, h + rl * 0.52 + 0.4, 0));
    return as(parts, tinted(`chalet${(stalls++ % 3) + 1}`, sign, w / 15, h / 8, d / 10)); // three kinds, taking turns: mulled wine, gingerbread, toys
  }
  // a fir tree with snow on its tiers (h tall); bulbs: list of local bulb positions for fairy lights (see firLights)
  function fir(h = 18, snow = true) {
    const k = h / 18, parts = [P(G.cyl(0.9 * k, 1.2 * k, 3 * k, 8), 0x5a3a22, 0, 1.5 * k, 0)];
    [[7, 7.5, 5.5], [5.6, 6.5, 9.5], [4.1, 5.5, 13], [2.6, 4.5, 16]].forEach(([r0, hh, y]) => {
      parts.push(P(G.cone(r0 * k, hh * k, 12), 0x1f6a3a, 0, y * k, 0));
      if (snow) parts.push(P(G.cone(r0 * k * 0.72, hh * k * 0.5, 12), 0xf4f9ff, 0, (y + hh * 0.3) * k, 0));
    });
    return as(parts, (BL) => { const m = BL.mesh(snow ? 'fir' : 'firgreen', BL.thin); m.scale.setScalar(k); return m; });
  }
  // bulbs spiralling round a fir at (x, z): an InstancedMesh with twinkle(time), like fairyLights
  function firLights(K, x, z, h = 18, n = 46, colors = [0xffd27a, 0xff6a4a, 0x7ad0ff, 0xffe9a8]) {
    const pts = [];
    for (let i = 0; i <= n; i++) { const t = i / n, y = (3.5 + 13.5 * t) * (h / 18), rr = (7.2 - 5.6 * t) * (h / 18), a = t * 15; pts.push([x + Math.cos(a) * rr, y, z + Math.sin(a) * rr]); }
    const L = has('star') ? fairyLights(K, pts, 1.7 * (h / 18), colors, 0.36 * Math.sqrt(h / 18)) : fairyLights(K, pts, 0.9 * (h / 18), colors);
    if (L.wire) L.wire.visible = false;
    const BL = has('star'), star = BL ? BL.place('star', x, h * 1.07, z, { scale: h / 18 }) : K.mesh(new T.OctahedronGeometry(1.5 * (h / 18)), K.std({ color: 0xffe07a, emissive: 0xffc23a, emissiveIntensity: 2.2, roughness: 0.3 }), x, h * 1.06, z, { cast: false });
    if (BL) star.castShadow = false;
    return { ...L, star };
  }
  // the Gëlle Fra: the golden lady with her wreath on a tall stone obelisk (about h tall)
  function gelleFra(h = 30) {
    const k = h / 30, st = 0xcfc4b0, gold = 0xe8b93a;
    return as([
      P(G.box(9 * k, 1.2 * k, 9 * k), 0xb8ad9a, 0, 0.6 * k, 0), P(G.box(7 * k, 1.2 * k, 7 * k), st, 0, 1.8 * k, 0), P(G.box(5 * k, 4 * k, 5 * k), st, 0, 4.4 * k, 0),
      P(G.cyl(1.3 * k, 2.2 * k, 18 * k, 4), st, 0, 15.4 * k, 0, { ry: PI / 4 }), P(G.box(3 * k, 0.8 * k, 3 * k), st, 0, 24.6 * k, 0),
      P(G.cyl(0.5 * k, 1.1 * k, 3.4 * k, 10), gold, 0, 26.7 * k, 0), P(G.sph(0.62 * k, 8), gold, 0, 28.9 * k, 0),
      P(G.cap(0.24 * k, 2 * k, 6), gold, 0.9 * k, 28.4 * k, 0, { rz: -0.9 }), P(G.cap(0.24 * k, 2 * k, 6), gold, -0.9 * k, 28.4 * k, 0, { rz: 0.9 }),
      P(G.tor(1.25 * k, 0.2 * k, TAU, 14), gold, 0, 29.9 * k, 0, { rx: PI / 2 }),
    ], model('gellefra', k));
  }
  // thin patches of blown snow or sugar with ragged, grainy edges, all in one draw call; list: { x, y, z, ry, s }
  function dustPatches(K, list, size = 2.1) {
    const n = 128, c = K.TX.makeCanvas(n, n), g = c.getContext('2d'), img = g.createImageData(n, n), rr = K.rng(91), f = fbm(rr);
    for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) {
      const u = (i + 0.5) / n * 2 - 1, v = (j + 0.5) / n * 2 - 1, d = Math.hypot(u, v) + 0.9 * (f(u * 3 + 9, v * 3 + 9) - 0.5), k = (j * n + i) * 4;
      const a = Math.min(1, Math.max(0, (0.72 - d) / 0.42)), grain = rr();
      img.data[k] = 246; img.data[k + 1] = 249; img.data[k + 2] = 255; img.data[k + 3] = 255 * Math.min(1, a * a * (0.55 + 0.6 * grain) + (a > 0.02 && grain > 0.93 ? 0.35 : 0));
    }
    g.putImageData(img, 0, 0);
    const m = K.instances(new T.PlaneGeometry(size * 2, size * 2).rotateX(-PI / 2), K.std({ map: K.TX.toTexture(c, { wrap: false }), transparent: true, depthWrite: false, roughness: 0.95, polygonOffset: true, polygonOffsetFactor: -1, polygonOffsetUnits: -1 }), list, { cast: false });
    m.renderOrder = 1;
    return m;
  }
  // smooth noise 0..1 of the plane, three octaves
  function fbm(rr) {
    const t = new Float32Array(4096).map(() => rr());
    const one = (u, v) => { const i = Math.floor(u), j = Math.floor(v); let a = u - i, b = v - j; a = a * a * (3 - 2 * a); b = b * b * (3 - 2 * b); const at = (p, q) => t[((q & 63) << 6) | (p & 63)]; return (at(i, j) * (1 - a) + at(i + 1, j) * a) * (1 - b) + (at(i, j + 1) * (1 - a) + at(i + 1, j + 1) * a) * b; };
    return (x, z) => 0.55 * one(x, z) + 0.3 * one(x * 2.3 + 5, z * 2.3 + 11) + 0.15 * one(x * 5.1 + 23, z * 5.1 + 3);
  }
  // a dusting of snow or sugar over a whole flat table, blown into drifts, thinning out towards the road: box = [x0, x1, z0, z1];
  // edge: distances from the road's edge between which it sets in; road: how much lies on the road itself; cover(x, z): 0..1, where it may lie at all
  function dusting(K, [x0, x1, z0, z1], { y = 0.05, amount = 0.85, edge = [0.3, 3.5], road = 0.06, cover = null, scale = 0.05, px = 4, seed = 77 } = {}) {
    const w = x1 - x0, d = z1 - z0, nx = Math.ceil(w / 1.5) + 1, nz = Math.ceil(d / 1.5) + 1, far = new Float32Array(nx * nz), may = new Float32Array(nx * nz).fill(1), tr = K.track;
    for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const x = x0 + i * 1.5, z = z0 + j * 1.5, q = tr.distTo(x, z); far[j * nx + i] = q.dist - tr.w[q.i] / 2; if (cover) may[j * nx + i] = cover(x, z); }
    const bil = (g, x, z) => { const u = (x - x0) / 1.5, v = (z - z0) / 1.5, i = Math.min(nx - 2, Math.floor(u)), j = Math.min(nz - 2, Math.floor(v)), a = u - i, b = v - j, k = j * nx + i; return (g[k] * (1 - a) + g[k + 1] * a) * (1 - b) + (g[k + nx] * (1 - a) + g[k + nx + 1] * a) * b; };
    const cw = Math.round(w * px), ch = Math.round(d * px), c = K.TX.makeCanvas(cw, ch), g = c.getContext('2d'), img = g.createImageData(cw, ch), rr = K.rng(seed), f = fbm(rr), step = (a, b, q) => { const t = Math.min(1, Math.max(0, (q - a) / (b - a))); return t * t * (3 - 2 * t); };
    for (let j = 0; j < ch; j++) for (let i = 0; i < cw; i++) {
      const x = x0 + (i + 0.5) / px, z = z0 + (j + 0.5) / px, m = bil(may, x, z), k = (j * cw + i) * 4, grain = rr();
      let a = 0;
      if (m > 0) { const n = f(x * scale + 20, z * scale + 20); a = (road + (1 - road) * step(edge[0], edge[1], bil(far, x, z) + 5 * (n - 0.5))) * m * amount * (0.22 + 0.78 * step(0.36, 0.60, n)) * (0.72 + 0.45 * grain); if (grain > 0.985) a = Math.max(a, 0.7 * m * amount * step(0.15, 0.4, n)); }
      img.data[k] = 244; img.data[k + 1] = 248; img.data[k + 2] = 255; img.data[k + 3] = 255 * Math.min(1, a);
    }
    g.putImageData(img, 0, 0);
    const mesh = K.mesh(new T.PlaneGeometry(w, d), K.std({ map: K.TX.toTexture(c, { wrap: false }), transparent: true, alphaTest: 0.04, depthWrite: false, roughness: 0.95, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }), (x0 + x1) / 2, y, (z0 + z1) / 2, { rx: -PI / 2, cast: false });
    mesh.renderOrder = 1;
    return mesh;
  }
  // snow lying about a table: flat flakes and soft heaps as two instanced meshes, off the road and where `ok(x, z)` allows
  function snowfall(K, box, { flakes = 500, heaps = 110, ok = null, y = 0.05, color = 0xfbfdff, margin = 2.4, swept = null } = {}) { // swept(x, z): no snow drawn there (the models only)
    const r = K.r, fl = [], hp = [], mat = K.std({ color, roughness: 0.95 });
    for (let i = 0; i < flakes * 3 && fl.length < flakes; i++) { const x = r.range(box[0], box[1]), z = r.range(box[2], box[3]); if (K.offRoad(x, z, margin) && (!ok || ok(x, z))) fl.push({ x, y, z, ry: r() * 6, s: r.range(0.5, 1.4) }); }
    for (let i = 0; i < heaps * 4 && hp.length < heaps; i++) { const x = r.range(box[0], box[1]), z = r.range(box[2], box[3]); if (K.offRoad(x, z, margin + 1) && (!ok || ok(x, z))) hp.push({ x, y: y - 0.03, z, s: r.range(0.7, 2.0), sy: r.range(0.25, 0.45), ry: r() * 6 }); }
    const BL = color === 0xfbfdff && has('heap1');
    if (BL && swept) for (const l of [fl, hp]) l.splice(0, l.length, ...l.filter((o) => !swept(o.x, o.z)));
    if (BL) dustPatches(K, fl); else K.instances(new T.CircleGeometry(0.9, 7).rotateX(-PI / 2), mat, fl, { cast: false });
    if (BL) for (let k = 0; k < 3; k++) { const part = hp.filter((_, i) => i % 3 === k); if (part.length) BL.many(`heap${k + 1}`, part.map((o) => ({ ...o, sy: o.sy / o.s })), { cast: false, cell: 0 }); }
    else K.instances(new T.SphereGeometry(1, 14, 6, 0, PI * 2, 0, PI / 2), mat, hp, { cast: false });
  }
  // is a disc of radius rad at (x, z) clear of the road and of everything solid? first clear spot of a list, or null
  function clear(K, x, z, rad = 6) {
    if (!K.offRoad(x, z, rad)) return false;
    const ph = K.physics;
    if (!ph.insideBounds(x, z)) return false;
    for (const c of ph.colliders) if (ph.circleVsCollider(x, z, rad, c)) return false;
    return true;
  }
  // Fireworks over a table: rockets burst one after another at the given spots [x, y, z]. Returns { animate(time),
  // due(time) }: due() is true once for each new burst, for the bang (call it from the world's tick()).
  const fireworks = (K, spots, { every = 1.7, life = 2.2, sparks = 46, size = 0.9, spread = 22 } = {}) => {
    const T = K.THREE, r = K.rng(404), n = spots.length * sparks, list = [], dir = [];
    const cols = [0xffd27a, 0xff5a4a, 0x7ad0ff, 0x9dff7a, 0xff9ae0, 0xffffff, 0xffb84a];
    for (let i = 0; i < n; i++) {
      list.push({ x: 0, y: -50, z: 0, s: 1, color: 0xffffff });
      const u = r() * 2 - 1, a = r() * Math.PI * 2, q = Math.sqrt(1 - u * u), v = 0.55 + 0.45 * r();
      dir.push([q * Math.cos(a) * v, u * v, q * Math.sin(a) * v]);
    }
    const mesh = K.instances(new T.SphereGeometry(0.5, 6, 4), new T.MeshBasicMaterial({ color: 0xffffff, toneMapped: false }), list, { colors: true, cast: false });
    mesh.frustumCulled = false;
    const c = new T.Color();
    let last = -1;
    const burstOf = (k) => ({ spot: spots[((k * 7) % spots.length + spots.length) % spots.length], col: cols[((k * 5) % cols.length + cols.length) % cols.length], col2: cols[((k * 3 + 2) % cols.length + cols.length) % cols.length] });
    return {
      mesh,
      due(time) { const k = Math.floor(time / every); if (k !== last) { last = k; return burstOf(k).spot; } return null; },
      animate(time) {
        const e = mesh.instanceMatrix.array, now = Math.floor(time / every);
        for (let sl = 0; sl < spots.length; sl++) {
          // slot sl shows the newest burst k with k % spots.length === sl that is still alive
          let k = now - (((now - sl) % spots.length) + spots.length) % spots.length;
          const age = time - k * every, B = burstOf(k), alive = age >= 0 && age < life, f = age / life;
          const rad = spread * (1 - Math.exp(-age * 3.2)), drop = 5 * age * age, sc = alive ? size * (1 - f * f) * (1 + 0.6 * Math.sin(time * 40 + sl)) : 0.0001;
          for (let j = 0; j < sparks; j++) {
            const i = sl * sparks + j, o = i * 16, d = dir[i];
            e[o] = e[o + 5] = e[o + 10] = Math.max(0.0001, sc); e[o + 15] = 1;
            e[o + 12] = B.spot[0] + d[0] * rad; e[o + 13] = alive ? B.spot[1] + d[1] * rad - drop : -80; e[o + 14] = B.spot[2] + d[2] * rad;
            e[o + 1] = e[o + 2] = e[o + 3] = e[o + 4] = e[o + 6] = e[o + 7] = e[o + 8] = e[o + 9] = e[o + 11] = 0;
            mesh.setColorAt(i, c.set(j % 3 ? B.col : B.col2));
          }
        }
        mesh.instanceMatrix.needsUpdate = true; mesh.instanceColor.needsUpdate = true;
      },
    };
  };
  // the new year in gold foil on two sticks, facing the front of the table (26 wide, solid)
  const yearSign = (K, x, z, text = NEW_YEAR) => {
    const BL = text === '2027' && has('yearsign'); // foil balloons
    if (BL) { BL.place('yearsign', x, 0, z); K.box(x, z + 0.4, 11, 2.4, 0, 14, { mat: 'metal' }); K.contact(x, z, 13, 4, 0.4); return; }
    const T = K.THREE, c = K.TX.makeCanvas(512, 200), g = c.getContext('2d');
    g.font = '190px "Lilita One", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round';
    g.strokeStyle = '#7a5a12'; g.lineWidth = 16; g.strokeText(text, 256, 108);
    const gr = g.createLinearGradient(0, 20, 0, 190); gr.addColorStop(0, '#fff2b0'); gr.addColorStop(0.5, '#e8b93a'); gr.addColorStop(1, '#b8861a');
    g.fillStyle = gr; g.fillText(text, 256, 108);
    K.mesh(new T.PlaneGeometry(24, 9.4), new T.MeshBasicMaterial({ map: K.TX.toTexture(c, { wrap: false }), transparent: true, alphaTest: 0.4, side: T.DoubleSide, toneMapped: false }), x, 10, z, { rx: -0.2, cast: false });
    TM.toy([P(G.cyl(0.2, 0.2, 9, 6), 0xd8dee6, -8, 4, 0.4), P(G.cyl(0.2, 0.2, 9, 6), 0xd8dee6, 8, 4, 0.4), P(G.cyl(2.2, 2.6, 0.8, 12), 0x2a2a30, -8, 0.4, 0.4), P(G.cyl(2.2, 2.6, 0.8, 12), 0x2a2a30, 8, 0.4, 0.4)], K.plastic(0xffffff, 0.4, { vertexColors: true }), x, 0, z);
    K.box(x, z + 0.4, 11, 2.4, 0, 14, { mat: 'metal' }); K.contact(x, z, 13, 4, 0.4);
  };
  // snow lying on the Blender models of the table underneath (winter versions): amount 0..1 on whatever faces up.
  // Moving parts hang in groups of their own and stay clear; but: names of models of the base table that stay clear too
  const snowOn = async (K, amount, base, but = []) => {
    const worn = new Map(), B = await loadProps(base, K.group), clear = new Set(but.filter((n) => B && B.has(n)).map((n) => B.mesh(n).geometry));
    K.group.traverse((m) => {
      if (!m.isMesh || !m.material.codes || m.parent !== K.group || clear.has(m.geometry)) return;
      if (!worn.has(m.material)) { const c = m.material.clone(); c.glow = m.material.glow; c.snow = amount; worn.set(m.material, c); }
      m.material = worn.get(m.material);
    });
  };
  // take out the plants of the base table (models `names`) that stand where a winter version puts something: spots = [[x, z, radius], ...]
  const weed = async (K, spots, base, names) => {
    const B = await loadProps(base, K.group), geos = new Set(names.filter((n) => B && B.has(n)).map((n) => B.mesh(n).geometry)), none = new T.Matrix4().makeScale(0, 0, 0);
    K.group.traverse((m) => {
      if (!m.isInstancedMesh || !geos.has(m.geometry)) return;
      const a = m.instanceMatrix.array;
      for (let i = 0; i < m.count; i++) if (spots.some(([x, z, rad]) => Math.hypot(a[i * 16 + 12] - x, a[i * 16 + 14] - z) < rad)) m.setMatrixAt(i, none);
    });
  };
  const freeSpot = (K, list, rad = 6) => list.find(([x, z]) => clear(K, x, z, rad)) || null;
  return { as, model, tinted, has, presents, kleeschen, housecker, boxemann, clementine, walnut, chocKleeschen, present, flag, fairyLights, candle, chalet, fir, firLights, gelleFra, snowfall, snowOn, weed, dusting, dustPatches, clear, freeSpot, fireworks, yearSign };
}
