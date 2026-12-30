// World: Fridge Door (Topsy-Turvy Cup, table 2 of 4). The table stands upright: magnets on wheels race over the doors of an old
// fridge-freezer, and everything is pulled down the screen (PhysicsWorld.pull). Climbs are slow, descents wild, and on
// the level the tyres creep downhill. Between the freezer and the fridge door is a gap to jump on the way down and a
// ruler to cross it on the way up. A felt pen swings on its string, children's drawings are paper (little hold for a
// magnet), and now and then somebody opens the door: everything swings to the hinge side, then it slams.
import { loadProps } from '../props.js';
import { tmTools, fired, mod, ss, clamp } from './timemachine-kit.js';

const TRACK = [
  [70, 108], [20, 110], [-40, 108], [-88, 104], [-112, 82], [-108, 44], [-98, 6], [-104, -36], [-112, -80], [-94, -110], [-50, -112], [-14, -106], [4, -86], [2, -58], [-10, -36], [-40, -24], [-62, -6],
  [-58, 16], [-32, 32], [-18, 56], [6, 74], [34, 58], [38, 20], [36, -24], [42, -72], [62, -104], [94, -108], [112, -82], [109, -50], [100, -24], [84, 0], [96, 30], [114, 62], [104, 96],
];
const W = 15, PI = Math.PI;
const GAP = { z: -56, h: 2.9 };                 // the crack between the two doors
const PULL = { z: 24, slip: 3.4, fall: 9 };
const DOOR = { period: 23.5, first: 21, warn: 2.6, swing: 1.9, push: 30, slam: 17 }; // warn before it opens, swings out, slams
const PEN = { x: -32, z: -8, len: 0, period: 3.4, amp: 0.7 }; // it reaches the inner half of the road only
let A = null;

// the door at time t: { k: how far it is open (0..1), warn: 0..1, x: sideways push }
function door(t) {
  const u = mod(t - DOOR.first, DOOR.period), open = DOOR.period - DOOR.swing, w = open - DOOR.warn;
  if (u < w) return { k: 0, warn: 0, x: 0 };
  if (u < open) return { k: 0, warn: (u - w) / DOOR.warn, x: 0 };
  const v = (u - open) / DOOR.swing;
  return { k: Math.sin(v * PI) ** 1.2, warn: 0, x: v < 0.6 ? ss(0, 0.25, v) * DOOR.push : 0 };
}
const penAngle = (t) => PEN.amp * Math.sin((t / PEN.period) * PI * 2);

export default {
  id: 'fridge',
  name: 'Fridge Door',
  blurb: 'Magnet cars on an upright door: slow climbs, wild descents, and hold on when somebody slams it.',
  vehicle: 'magnet',
  seed: 223,
  track: { points: TRACK, width: W, startS: 34 },
  bounds: { minX: -130, maxX: 130, minZ: -130, maxZ: 130 },
  fallOffEdges: true,
  floorY: -60,
  offCourse: 12,
  camLook: 0.74, // the straights run up and down the screen: with the full look ahead the car would touch its edge
  skidColor: 0x20242a,
  dust: { normal: { color: 0xc8d4e0, size: 0.6, life: 0.3, up: 1, grav: 0, alpha: 0.1, grow: 2, rate: 0.3 }, slick: { color: 0xbfe6ff, size: 0.7, life: 0.5, up: 4, grav: 22, alpha: 0.7, grow: 1.1, rate: 2 } },
  lighting: {
    sunDir: [-0.35, 1, -0.85], sunColor: 0xfff0d8, sunIntensity: 2.9,
    hemiSky: 0xe6f0ff, hemiGround: 0x8a7a68, hemiIntensity: 0.85,
    envIntensity: 0.55, exposure: 1.0, background: 0x5a4a3e,
  },
  unload() { A = null; },
  noGrid(track) { return track && A ? A.jumps.map((s) => [s - 30, s + 14]) : []; },

  async build(K) {
    const { THREE: T, TX, r, track, physics } = K;
    const TM = tmTools(K);
    const { G, P, toy, wedge, cutRibbon, sAt } = TM;
    const BL = K.simpleProps ? null : await loadProps('fridge', K.group);
    TM.use(BL);
    A = { prevT: null, L: track.length, t: 0, jumps: [], haz: [], papers: [], letters: [], doorK: 0 };
    physics.pull = { x: 0, z: PULL.z, slip: PULL.slip, fall: PULL.fall };
    const paint = K.plastic(0xffffff, 0.35, { vertexColors: true });

    // ---------------- the kitchen far behind, the fridge's body, its two doors ----------------
    {
      const c = TX.makeCanvas(256), g = c.getContext('2d');
      g.fillStyle = '#c9b089'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#bfa47a'; for (let i = 0; i < 8; i++) g.fillRect(i * 32, 0, 16, 256);
      K.mesh(new T.PlaneGeometry(1600, 1600), K.std({ map: TX.toTexture(c, { repeat: [16, 16] }), roughness: 0.95 }), 0, -62, 0, { rx: -PI / 2, cast: false });
      // the skirting board and the floor at the foot of the picture, a cupboard on each side
      K.mesh(new T.BoxGeometry(1600, 6, 16), K.std({ color: 0xf3eee4, roughness: 0.5 }), 0, -58, 214);
      K.mesh(new T.PlaneGeometry(1600, 500), K.std({ color: 0x9a5f3a, roughness: 0.5 }), 0, -54, 470, { rx: -PI / 2, cast: false });
      const wood = K.std({ color: 0x6f8f86, roughness: 0.6 });
      for (const sd of [-1, 1]) { K.mesh(new K.RoundedBoxGeometry(150, 40, 330, 3, 2), wood, sd * 222, -34, 20); K.mesh(G.cyl(1.6, 1.6, 26, 12), K.metal(0xc9a24a, 0.3), sd * 156, -10, 30, { rx: PI / 2 }); }
    }
    const enamel = K.phys({ color: 0xf1f4f2, roughness: 0.22, metalness: 0, clearcoat: 1, clearcoatRoughness: 0.08 });
    const z0 = -131, z1 = 131, zg = GAP.z;
    K.mesh(new K.RoundedBoxGeometry(258, 40, 262, 3, 3), K.std({ color: 0xc9d0cf, roughness: 0.4 }), 0, -28, 0); // the body behind the doors
    A.doors = [[z0, zg - GAP.h], [zg + GAP.h, z1]].map(([a, b]) => K.mesh(new K.RoundedBoxGeometry(262, 8, b - a, 4, 2.4), enamel, 0, -4, (a + b) / 2));
    K.mesh(new T.PlaneGeometry(256, GAP.h * 2 + 1), K.std({ color: 0x1c2224, roughness: 0.9 }), 0, -7.6, zg, { rx: -PI / 2 });
    // handles: chrome bars on the opening side
    const chrome = K.metal(0xe8ecf0, 0.12);
    for (const [za, zb] of [[-118, -72], [-38, 24]]) {
      if (BL) BL.place(zb - za < 50 ? 'handle1' : 'handle2', 124, 0, (za + zb) / 2);
      else K.mesh(G.cyl(2.2, 2.2, zb - za, 18), chrome, 124, 6, (za + zb) / 2, { rx: PI / 2 });
      if (!BL) for (const q of [za + 4, zb - 4]) K.mesh(G.cyl(1.6, 2, 7, 14), chrome, 124, 3, q);
      K.capsule(124, za, 124, zb, 2.4, 9, { mat: 'metal' });
    }
    // the crack: open except where a ruler bridges it
    const holes = [];
    const crossing = (s, up) => {
      const p = track.at(s);
      if (up) holes.push([p.x - W / 2 - 1.2, p.x + W / 2 + 1.2]);
      return p;
    };

    // ---------------- the road: magnetic tape, dashed ----------------
    const tape = TX.mottledTextures({ size: 256, a: 0x2b2f36, b: 0x353a42, seed: 5, period: 12, bump: 1 });
    for (const x of Object.values(tape)) if (x && x.isTexture) { x.wrapS = x.wrapT = T.RepeatWrapping; x.repeat.set(1.5, 1); }
    const roadMat = K.std({ map: tape.map, roughness: 0.62, normalMap: tape.normalMap, normalScale: new T.Vector2(0.3, 0.3) });
    // the tape stops at the crack: cut off sharply in the shader
    const cutAtGap = (m) => TM.cutAway(m, `abs(p.y - ${zg.toFixed(1)}) < ${(GAP.h + 0.1).toFixed(1)}`, 'fridge-gap');
    cutAtGap(K.ribbon({ mat: roadMat, y: 0.12, vScale: 12 }));
    for (const sd of [-1, 1]) cutAtGap(K.ribbon({ mat: K.std({ color: 0xf2c230, roughness: 0.5 }), width: 0.7, offset: sd * (W / 2 - 0.5), y: 0.15 }));
    {
      const c = TX.makeCanvas(32, 128), g = c.getContext('2d'); g.fillStyle = 'rgba(255,255,255,0.85)'; g.fillRect(10, 8, 12, 58);
      cutAtGap(K.ribbon({ mat: new T.MeshStandardMaterial({ map: TX.toTexture(c, { repeat: [1, 1] }), transparent: true, roughness: 0.6, depthWrite: false }), width: 1.1, y: 0.16, vScale: 9 }));
    }
    // the four crossings of the crack: climbs over a ruler, descents by a jump
    const at = [];
    for (let i = 0; i < track.N; i++) { const j = (i + 1) % track.N; if ((track.z[i] - zg) * (track.z[j] - zg) <= 0 && track.z[i] !== track.z[j]) at.push([i * track.ds, track.z[j] > track.z[i]]); }
    for (const [s, down] of at) {
      const p = crossing(s, !down);
      if (down) {
        // a wedge magnet: over the crack in one go
        const len = 9, h = 2.2, w = W + 7, q = track.at(s - GAP.h / Math.abs(p.tz) - len / 2 - 1.2);
        K.ramp(q.x, q.z, q.angle, len, w, h, 0);
        toy([P(wedge(len, h, 0.02, w), 0xe23b2e, 0, 0.05, 0), ...[-1, 1].map((sd) => P(G.box(len, 0.25, 0.5), 0xffffff, 0, h / 2 + 0.15, sd * (w / 2 - 0.4), { rz: Math.atan2(h, len) }))], paint, q.x, 0, q.z, q.angle, { model: 'wedge' });
        A.jumps.push(s);
      } else {
        const len = 24, m = TM.flat(p.x, p.z, W + 2.4, len, (g, w, hh) => {
          g.fillStyle = '#e9c069'; g.fillRect(0, 0, w, hh); g.strokeStyle = 'rgba(90,50,10,0.35)'; for (let i = 0; i < 14; i++) { g.beginPath(); g.moveTo((i + 0.3) * w / 14, 0); g.lineTo((i + 0.7) * w / 14, hh); g.stroke(); }
          g.strokeStyle = g.fillStyle = '#4a2c10'; g.lineWidth = 2; g.font = `${Math.round(w * 0.07)}px Rubik`; for (let i = 0; i <= 24; i++) { const y = (i + 0.5) * hh / 25; g.beginPath(); g.moveTo(0, y); g.lineTo(w * (i % 5 ? 0.05 : 0.1), y); g.stroke(); if (i % 5 === 0) g.fillText(String(i), w * 0.115, y + 4); }
        }, { thick: 0.3, ang: p.angle + PI / 2, edge: 0xc9973f, y: 0.05 });
        void m;
        const q = track.at(s); K.platform(q.x, q.z, 12, W / 2 + 1.2, q.angle, 0.34);
      }
    }
    holes.sort((a, b) => a[0] - b[0]);
    let x0 = -131; for (const [a, b] of [...holes, [131, 131]]) { if (a > x0) K.trapdoor((x0 + a) / 2, zg, (a - x0) / 2, GAP.h - 0.2, 0, true); x0 = b; }

    // ---------------- papers held by magnets; two of them lie on the road ----------------
    const crayon = (g, w, h, rr) => {
      g.fillStyle = '#fffdf4'; g.fillRect(0, 0, w, h); g.lineCap = 'round'; g.lineWidth = w * 0.02;
      g.fillStyle = '#8fd0ff'; g.globalAlpha = 0.5; g.fillRect(0, 0, w, h * 0.3); g.globalAlpha = 1;
      const scribble = (c, x, y, ww, hh, n) => { g.strokeStyle = c; g.beginPath(); for (let i = 0; i < n; i++) g.lineTo(x + (i % 2 ? ww : 0) + (rr() - 0.5) * ww * 0.2, y + hh * i / n); g.stroke(); };
      scribble('#59b13a', w * 0.02, h * 0.78, w * 0.95, h * 0.2, 26); scribble('#ffcf2e', w * 0.75, h * 0.05, w * 0.16, h * 0.14, 12);
      scribble('#d8453a', w * 0.2, h * 0.46, w * 0.34, h * 0.32, 22); g.strokeStyle = '#7a3a1a'; g.beginPath(); g.moveTo(w * 0.17, h * 0.46); g.lineTo(w * 0.37, h * 0.28); g.lineTo(w * 0.57, h * 0.46); g.stroke();
      for (const x of [0.68, 0.82]) { g.strokeStyle = '#2a4fae'; g.beginPath(); g.arc(w * x, h * 0.55, w * 0.045, 0, 7); g.moveTo(w * x, h * 0.6); g.lineTo(w * x, h * 0.74); g.moveTo(w * (x - 0.05), h * 0.66); g.lineTo(w * (x + 0.05), h * 0.66); g.moveTo(w * x, h * 0.74); g.lineTo(w * (x - 0.04), h * 0.82); g.moveTo(w * x, h * 0.74); g.lineTo(w * (x + 0.04), h * 0.82); g.stroke(); }
    };
    const note = (bg, lines, fg = '#2a2a2a', font = '"Rubik"') => (g, w, h) => { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.fillStyle = fg; g.font = `${Math.round(h / (lines.length + 1.4))}px ${font}, sans-serif`; lines.forEach((t, i) => { let k = h / (lines.length + 1.4); while (g.measureText(t).width > w * 0.88) { k *= 0.94; g.font = `${k}px ${font}, sans-serif`; } g.fillText(t, w * 0.07, h * (i + 1.1) / (lines.length + 0.6)); }); };
    const button = (c, x, y, z) => { if (BL) { const m = BL.one('pin', c); m.position.set(x, y, z); K.add(m); } else toy([P(G.cyl(1.7, 2, 1.1, 18), c, 0, 0.6, 0), P(G.sph(1.3, 14), c, 0, 1.1, 0, { sy: 0.5 })], paint, x, y, z); };
    const sheet = (x, z, w, d, draw, ang = 0, y = 0.06, pin = 0xe23b2e, opts = {}) => {
      const c = TX.makeCanvas(256, Math.round(256 * d / w)), g = c.getContext('2d'); draw(g, c.width, c.height, K.rng(Math.round(x * 7 + z * 13)));
      const geo = new T.PlaneGeometry(w, d, 1, 10), m = K.mesh(geo, new T.MeshStandardMaterial({ map: TX.toTexture(c, { wrap: false }), roughness: 0.85, side: T.DoubleSide }), x, y, z, { rx: -PI / 2, rz: -ang });
      if (!opts.flat) A.papers.push({ m, d, ph: r() * 6, lift: opts.lift ?? 1 });
      if (pin) { const q = [x + Math.sin(ang) * (d / 2 - 2.5), z - Math.cos(ang) * (d / 2 - 2.5)]; button(pin, q[0], y, q[1]); if (K.offRoad(q[0], q[1], 1)) K.circle(q[0], q[1], 2, 2.4, { mat: 'plastic' }); }
      return m;
    };
    // on the road: less hold (physics.pull.at)
    A.weak = [];
    for (const [x, z, w, d, ang] of [[-100, 30, 26, 34, 0.06], [-46, -8, 0, 0, 0], [100, 40, 26, 32, -0.12]]) {
      if (!w) continue;
      sheet(x, z, w, d, crayon, ang, 0.2, 0, { flat: true }); A.weak.push({ x, z, w: w / 2, d: d / 2, c: Math.cos(ang), s: Math.sin(ang) });
      cutRibbon(K.ribbon({ mat: new T.MeshStandardMaterial({ color: 0x6a7f9a, transparent: true, opacity: 0.75, roughness: 0.95 }), width: 0.8, offset: -(W / 2 - 0.6), y: 0.24, step: 1 }), (a, b) => !A.weak.some((q) => Math.abs((a - q.x) * q.c + (b - q.z) * q.s) < q.w && Math.abs(-(a - q.x) * q.s + (b - q.z) * q.c) < q.d));
    }
    physics.pull.at = (x, z) => (A && A.weak.some((q) => Math.abs((x - q.x) * q.c + (z - q.z) * q.s) < q.w && Math.abs(-(x - q.x) * q.s + (z - q.z) * q.c) < q.d) ? 2.3 : 1);
    sheet(-74, 66, 34, 44, note('#fff7b8', ['Shopping:', 'milk', 'cheese (big!)', 'rubber duck', 'batteries', 'NO more cars'], '#33405a', '"Segoe Print", "Comic Sans MS"'), 0.05);
    sheet(-20, -10, 0.1, 0.1, note('#fff', ['']), 0, 0.02, 0, { flat: true });
    sheet(72, 60, 24, 34, note('#ffffff', ['PIZZA NAPOLI', '26 21 47', 'open till late', 'Nr. 7: extra cheese'], '#b3231c', '"Lilita One"'), -0.08, 0.06, 0x27a352);
    sheet(8, -30, 30, 38, crayon, -0.05, 0.06, 0xf0bb1c);
    sheet(-62, -82, 40, 26, note('#e6f4ff', ['Dentist Tue 14:30', 'Car wash', 'Defrost!!!'], '#1c3a6a', '"Segoe Print", "Comic Sans MS"'), 0.04, 0.06, 0x2a66d8);
    sheet(78, -70, 26, 32, note('#ffe3ea', ['Happy', 'Birthday', 'Grandpa'], '#b0305a', '"Lilita One"'), 0.06, 0.06, 0xd8322a);
    sheet(-2, 40, 22, 14, note('#d9ffd0', ['Call back!', 'Who?'], '#205020', '"Segoe Print", "Comic Sans MS"'), 0.1, 0.06, 0xff7a1c);

    // ---------------- letters to shove about: they slide down when the door slams ----------------
    const COL = [0xe23b2e, 0x2f6fe0, 0xf2c230, 0x2fae5a, 0xff7a1c, 0x9a4fd8];
    const letter = (ch, x, z, i) => {
      const c = TX.makeCanvas(96), g = c.getContext('2d'); g.fillStyle = '#fff'; g.font = '92px "Lilita One"'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText(ch, 48, 54);
      const t = TX.toTexture(c, { wrap: false }), grp = new T.Group();
      for (let k = 0; k < 5; k++) { const m = new T.Mesh(new T.PlaneGeometry(6.4, 6.4), new T.MeshStandardMaterial({ map: t, alphaTest: 0.5, color: COL[i % 6], roughness: 0.35, side: T.DoubleSide })); m.rotation.x = -PI / 2; m.position.y = 0.2 + k * 0.28; if (k < 4) m.material.color.multiplyScalar(0.72); grp.add(m); }
      if (BL) { grp.clear(); grp.add(BL.one(`l_${ch}`, COL[i % 6])); }
      K.add(grp, { cast: false }); grp.children[BL ? 0 : 4].castShadow = true;
      const d = physics.addDynamic({ x, z, r: 2.5, m: 0.7, h: 1.5, mesh: grp, friction: 16, baseY: 0.12, slide: true, spin: 0.05, mat: 'plastic', keepScale: true });
      A.letters.push(d);
    };
    'TURBO'.split('').forEach((c, i) => letter(c, -38 + i * 7.4, 94, i)); 'MILK'.split('').forEach((c, i) => letter(c, 54 + i * 7, 20, i + 2)); 'ABC'.split('').forEach((c, i) => letter(c, -90 + i * 7, -96, i + 1));

    // ---------------- a felt pen on a string swings across the road ----------------
    {
      let L = Infinity; // its tip comes just short of the middle of the road
      for (let i = 0; i < track.N; i++) if (Math.abs(Math.atan2(track.x[i] - PEN.x, track.z[i] - PEN.z)) < PEN.amp) L = Math.min(L, Math.hypot(track.x[i] - PEN.x, track.z[i] - PEN.z) - 1.2);
      const pen = new T.Group();
      if (BL) { // the pen's tip is its origin; a string to its ring
        const m = BL.mesh('pen'), string = BL.dress(new T.CylinderGeometry(0.16, 0.16, L - 14, 6).rotateX(PI / 2), { color: 0xe9dfc6, rough: 0.9 });
        m.position.z = L; string.position.z = (L - 14) / 2; pen.add(m, string);
      } else pen.add(new T.Mesh(TM.geoOf([P(G.cyl(1.25, 1.25, 11, 14), 0x2a66d8, 0, 0, L - 5.5, { rx: PI / 2 }), P(G.cyl(1.32, 1.32, 4, 14), 0x153a86, 0, 0, L - 12, { rx: PI / 2 }), P(G.cone(0.8, 2, 12), 0x15171c, 0, 0, L + 0.8, { rx: PI / 2 }), P(G.cyl(0.14, 0.14, L - 13, 5), 0xe9dfc6, 0, 0, (L - 13) / 2, { rx: PI / 2 })]), paint));
      pen.position.set(PEN.x, 1.6, PEN.z); K.add(pen); A.pen = pen;
      if (BL) { const m = BL.one('pin', 0x2fae5a); m.scale.setScalar(1.3); m.position.set(PEN.x, 0, PEN.z); K.add(m); } else toy([P(G.cyl(2.2, 2.6, 1.6, 20), 0x2fae5a, 0, 0.8, 0)], paint, PEN.x, 0, PEN.z);
      K.circle(PEN.x, PEN.z, 2.6, 2);
      const tip = (t, l) => { const a = penAngle(t); return [PEN.x + Math.sin(a) * l, PEN.z + Math.cos(a) * l]; };
      K.mover({ type: 'capsule', r: 1.25, h: 3, mat: 'plastic' }, (t) => { const a = tip(t, L - 12), b = tip(t, L); return { x1: a[0], z1: a[1], x2: b[0], z2: b[1] }; });
      // computer drivers time it (Game.aiTiming): would the pen touch a car there?
      let s0 = Infinity, s1 = -Infinity;
      for (let i = 0; i < track.N; i++) { const a = Math.atan2(track.x[i] - PEN.x, track.z[i] - PEN.z), d = Math.hypot(track.x[i] - PEN.x, track.z[i] - PEN.z); if (Math.abs(a) < PEN.amp + 0.1 && d < L + W / 2) { s0 = Math.min(s0, i * track.ds); s1 = Math.max(s1, i * track.ds); } }
      A.haz.push({ name: 'pen', s: s0 - 3, lo: -W / 2, hi: 0, busy: (t) => Math.abs(penAngle(t)) < 0.45, run: s1 - s0 + 6, lanes: [0, 2.5, 4.5], step: 4, pace: 0.7, hit: (t, u, lat) => {
        const p = track.place(s0 - 3 + u, lat), dx = p.x - PEN.x, dz = p.z - PEN.z, d = Math.hypot(dx, dz);
        if (d > L + 3.4) return false;
        let a = Math.atan2(dx, dz) - penAngle(t); a = Math.abs(Math.atan2(Math.sin(a), Math.cos(a)));
        return a * d < 4;
      } });
    }

    // fruit magnets and a bottle opener as obstacles beside the road
    const fruit = [];
    for (const [x, z, kind] of [[-84, 22, 0], [62, 84, 1], [14, 10, 2], [-30, -80, 1], [66, -30, 0], [-86, -58, 2], [126, 96, 0]]) {
      if (!K.offRoad(x, z, 3.5)) continue;
      const cc = [0xd8322a, 0xf2c230, 0xff8a1c][kind];
      toy(kind === 1 ? [P(G.tor(4.4, 1.5, 2.2, 18), cc, 0, 1.5, 0, { rx: -PI / 2 }), P(G.cyl(0.4, 0.6, 1.4, 8), 0x6a4a1a, 4.2, 1.5, -0.4, { rz: PI / 2 })] : [P(G.sph(3.4, 20), cc, 0, 0.6, 0, { sy: 0.7 }), P(G.cyl(0.2, 0.3, 1.8, 6), 0x5a3a16, 0, 2.9, -1, { rx: -0.8 }), P(G.sph(1.1, 10), 0x3f9a3a, 1.2, 2.8, -1.4, { sy: 0.3, sz: 0.6 })], paint, x, 0, z, 0.4, { model: ['apple', 'banana', 'orange'][kind] });
      K.circle(x, z, kind === 1 ? 4 : 3.6, 4, { mat: 'plastic' }); fruit.push([x, z]);
    }

    // more magnets where there is room for them, out of the cars' reach
    if (BL) {
      for (const [n, x, z, ry] of [['badge', 24, -119, 0], ['timer', -36, 80, 0.3], ['souvenir', -77, -33, 0.12], ['thermo', 60, -9, 0], ['opener', 113, -4, 1.45], ['ladybird', 84, -41, 0.9], ['banana', -116, 113, -0.5], ['apple', 12, 92, 0.2]]) BL.place(n, x, 0, z, { ry });
      for (const [n, x, z, ry, c] of [['star', 21, 31, 0.2, 0xffd23c], ['cloud', 40, 85, -0.1, 0x8fd0ff], ['heart', -52, -40, 0.25, 0xff7fa8], ['star', -116, -117, -0.3, 0x7ddc8a], ['heart', 112, 116, -0.2, 0xff8a4a]]) { const m = BL.one(n, c); m.position.set(x, 0, z); m.rotation.y = ry; K.add(m); }
    }

    // cold water runs down from the freezer: a wet streak across the climb
    {
      const s = sAt(38, 6), p = track.place(s, -1), mat = K.liquid(0xa8d8f0, { transparent: true, opacity: 0.55 });
      const sp = K.spill(p.x - 2, p.z, 4.2, mat, { stretch: 2.2, angle: PI / 2, y: 0.2, thick: 0.1 }); K.surface('slick', { poly: sp.poly, liquid: 'water' });
    }
    TM.startLine(34, 0.18);
    // the pull of the open door shows: the light inside falls through the crack
    A.glow = new T.MeshBasicMaterial({ color: 0xfff2b0, transparent: true, opacity: 0, depthWrite: false, blending: T.AdditiveBlending });
    K.mesh(new T.PlaneGeometry(256, GAP.h * 2 + 16), A.glow, 0, 0.4, zg, { rx: -PI / 2, cast: false, receive: false });
    void mod; void clamp;
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A) return;
    // the door keeps the race clock: the first time comes well into the first lap
    time = A.t = game.raceTime;
    const P = game.physics, D = door(time), open = DOOR.period - DOOR.swing;
    P.pull.x = D.x;
    const slam = fired(A.prevT, time, DOOR.period, DOOR.first + open + DOOR.swing * 0.6 - DOOR.period);
    if (fired(A.prevT, time, DOOR.period, DOOR.first + open - DOOR.warn - DOOR.period) && game.state !== 'attract') { game.hud?.flash?.('Somebody opens the door!', '#ffd84a'); game.sound?.cue?.('creak', { x: game.camX, z: game.camZ, game }); }
    if (slam) {
      for (const e of game.cars) { const c = e.car; if (e.out || c.state !== 'drive' || c.airborne) continue; c.vx -= DOOR.slam; c.vz += 5; c.w += (c.index % 2 ? 1 : -1) * 0.7; c.stun = Math.max(c.stun, 0.18); }
      if (game.state !== 'attract') { game.sound?.cue?.('slam', { game, x: game.camX, z: game.camZ }); game.addShake?.(1.1); }
    }
    for (const d of A.letters) if (d.state === 'live') {
      if (slam) { d.vz += 26 + (d.x * 7.3 % 9); d.vx -= 8; }
      else if (D.x) d.vx += D.x * 0.5 * dt;
      if (d.z > 127) { d.vz = Math.min(0, d.vz); d.z = 127; }
    }
    // fallen into the crack: back up for a run at the jump
    for (const e of game.cars) if (e.car.state === 'falling') for (const s of A.jumps) { const rel = mod(e.lastGoodS - s + 60, A.L) - 60; if (rel > -34 && rel < 20) e.lastGoodS = mod(s - 34, A.L); }
    A.prevT = time;
  },

  animate(time, dt, game) {
    if (!A) return;
    const D = door(A.t);
    game.R.roll = game.reduceMotion ? 0 : -0.045 * D.k + (D.warn ? 0.0025 * Math.sin(time * 40) * D.warn : 0); // the whole door swings
    A.pen.rotation.y = penAngle(time);
    A.glow.opacity = D.k * 0.75 + (D.warn ? 0.12 * (0.5 + 0.5 * Math.sin(time * 22)) : 0);
    // the papers flutter at their lower edge, more when the door moves
    for (const p of A.papers) {
      const a = p.m.geometry.attributes.position, k = (0.25 + 2.6 * D.k + 0.5 * D.warn) * p.lift;
      for (let i = 0; i < a.count; i++) { const v = 0.5 - a.getY(i) / p.d; a.setZ(i, k * v * v * (0.7 + 0.5 * Math.sin(time * 3.1 + p.ph + a.getX(i) * 0.08))); }
      a.needsUpdate = true;
    }
  },
};
