// World: Am Himmelsland (Christmas edition, Kleeschen Cup 4 of 4). Kleeschen's letter office the evening before
// 6 December, where the children's letters to "1, Spillstrooss, L-3290 Am Himmelsland" are sorted. Toy formula cars
// race on a strip of kraft paper with airmail chevrons in Luxembourg's colours, round a sorting table under two desk
// lamps: an express belt carries them along the south straight, a return belt runs against them on the inside of the
// north straight, a giant date stamp slams "6 DEC" onto the middle of the road (squeeze past on the outside or time
// it), an ink pad has leaked (slick) and the glue pot has tipped over (sticky). A parcel chute makes a jump over a mail
// sack. Pigeonholes for every town, stacks of letters, parcels, Kleeschen's golden book and his mitre fill the table.
import { tmTools, blast, mod, ss, clamp, cueOK } from './timemachine-kit.js';
import { xmasTools, LUX } from './xmas-kit.js';
import { loadProps } from '../props.js';
import { pour, joined } from '../liquids.js';

const TRACK = [
  [-96, 92], [-20, 94], [60, 92], [112, 82], [140, 54], [148, 12], [140, -30], [118, -66], [80, -88], [20, -94], [-40, -94],
  [-90, -88], [-124, -70], [-134, -46], [-116, -30], [-70, -26], [-10, -28], [44, -28], [78, -20], [92, 0], [82, 20], [52, 30],
  [-10, 32], [-70, 36], [-116, 46], [-142, 66], [-134, 86],
];
const W = 15, PI = Math.PI, START = 40;
const TB = { w: 340, d: 250 };
// belts: centre, heading (radians, the direction the belt moves), half length, lateral span [v0, v1] across the belt
// (+v = right of its heading), speed
const BELTS = [
  { name: 'express', cx: 20, cz: 93, ang: 0, hl: 44, v0: -9, v1: 9, sp: 13 },
  { name: 'return', cx: 10, cz: -94, ang: 0, hl: 46, v0: 0, v1: 8.5, sp: 10 },
];
// the date stamp: pivots on a post north of the middle leg and slams onto the road
const STAMP = { x: 4, roadZ: -28, period: 6.2, phase: 1.1, lat: -2, wAcross: 11, wAlong: 9 };
const stampU = (t) => mod(t - STAMP.phase, STAMP.period);
// arm angle: 0 = down on the road, 1 = raised; it winds up higher before the slam
function stampLift(u) {
  if (u < 0.15) return 1 - ss(0, 0.15, u) * 1.0; // slam (from u = 0)
  if (u < 1.0) return 0;                          // pressed down
  if (u < 1.8) return ss(1.0, 1.8, u);            // lift
  if (u < 4.9) return 1;                          // up
  return 1 + 0.3 * ss(4.9, 6.0, u);               // winding up
}

let A = null;

// twelve letters in one picture (4 x 3 of 384 x 246): 0-5 and 6, 7, 9, 10 as children address them, 8 and 11 from behind
function letterAtlas(TX, rng) {
  const w = 384, h = 246, c = TX.makeCanvas(w * 4, h * 3), g = c.getContext('2d'), PIC = ['star', 'tree', 'heart', 'house', 'mitre', 'snowman', 'sun'];
  const path = (pts, close = true) => { g.beginPath(); pts.forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); if (close) g.closePath(); };
  const star = (x, y, q, k = 0.42) => path(Array.from({ length: 10 }, (_, i) => [x + Math.sin((i * PI) / 5) * q * (i % 2 ? k : 1), y - Math.cos((i * PI) / 5) * q * (i % 2 ? k : 1)]));
  const heart = (x, y, q) => { g.beginPath(); g.moveTo(x, y + q); g.bezierCurveTo(x - q * 1.7, y - q * 0.2, x - q * 0.8, y - q * 1.3, x, y - q * 0.4); g.bezierCurveTo(x + q * 0.8, y - q * 1.3, x + q * 1.7, y - q * 0.2, x, y + q); };
  // a child's drawing in wax crayon, about 80 high
  const draw = (what, x, y) => {
    g.lineWidth = 5; g.lineJoin = g.lineCap = 'round';
    const both = (fill, line) => { g.fillStyle = fill; g.fill(); g.strokeStyle = line; g.stroke(); };
    if (what === 'star') { star(x, y, 38); both('#f6cf4a', '#d9962a'); }
    if (what === 'heart') { heart(x, y, 30); both('#ee6a7a', '#c8283a'); }
    if (what === 'sun') { g.strokeStyle = '#eea82a'; for (let i = 0; i < 10; i++) { const a = i * 0.628; path([[x + Math.cos(a) * 28, y + Math.sin(a) * 28], [x + Math.cos(a) * 42, y + Math.sin(a) * 42]], false); g.stroke(); } g.beginPath(); g.arc(x, y, 20, 0, 7); both('#f8d84a', '#eea82a'); }
    if (what === 'tree') { path([[x - 6, y + 40], [x + 6, y + 40], [x + 6, y + 26], [x - 6, y + 26]]); both('#8a5a32', '#6a4020'); for (const [k, q] of [[14, 34], [-8, 26], [-26, 18]]) { path([[x - q, y + k + 14], [x + q, y + k + 14], [x, y + k - 20]]); both('#3f9a52', '#1f6a3a'); } }
    if (what === 'house') { path([[x - 28, y + 38], [x + 28, y + 38], [x + 28, y - 4], [x - 28, y - 4]]); both('#f2d9a8', '#8a5a32'); path([[x - 38, y - 4], [x + 38, y - 4], [x, y - 40]]); both('#d8483a', '#9a2a22'); path([[x - 8, y + 38], [x + 8, y + 38], [x + 8, y + 12], [x - 8, y + 12]]); both('#4a7ac8', '#2c4a8a'); }
    if (what === 'mitre') { path([[x - 26, y + 34], [x + 26, y + 34], [x + 30, y - 4], [x, y - 42], [x - 30, y - 4]]); both('#d8283a', '#9a1420'); g.strokeStyle = '#f0c040'; g.lineWidth = 8; path([[x, y + 30], [x, y - 28]], false); g.stroke(); path([[x - 14, y - 4], [x + 14, y - 4]], false); g.stroke(); path([[x - 25, y + 30], [x + 25, y + 30]], false); g.stroke(); }
    if (what === 'snowman') { for (const [dy, q] of [[22, 22], [-10, 16], [-34, 11]]) { g.beginPath(); g.arc(x, y + dy, q, 0, 7); both('#ffffff', '#5a86c0'); } g.fillStyle = '#f08a2a'; path([[x, y - 36], [x + 16, y - 32], [x, y - 30]]); g.fill(); g.fillStyle = '#22222a'; for (const [a, b] of [[-4, -38], [4, -38], [0, -12], [0, 4], [0, 18]]) { g.beginPath(); g.arc(x + a, y + b, 2.6, 0, 7); g.fill(); } }
  };
  // letters one by one, none quite straight
  const write = (t, x, y, size, colour, q, wild = 1) => { g.fillStyle = colour; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; for (const ch of t) { const s = size * (1 + (q() - 0.5) * 0.22 * wild); g.font = `600 ${s}px "Rubik", sans-serif`; const cw = g.measureText(ch).width; g.save(); g.translate(x + cw / 2, y + (q() - 0.5) * size * 0.20 * wild); g.rotate((q() - 0.5) * 0.28 * wild); g.fillText(ch, 0, 0); g.restore(); x += cw * 1.04; } };
  for (let i = 0; i < 12; i++) {
    const q = rng(i * 7 + 5), paper = ['#f8f3e6', '#f4e6cc', '#f6e2e2', '#e2eaf6', '#e6f0e0', '#fbf7ef'][i % 6], ink = ['#2c4a9a', '#c8283a', '#2a7a42', '#7a3a9a', '#b8561a', '#22222e'][(i * 5 + 1) % 6];
    g.save(); g.beginPath(); g.rect((i % 4) * w, Math.floor(i / 4) * h, w, h); g.clip(); g.translate((i % 4) * w, Math.floor(i / 4) * h);
    g.fillStyle = paper; g.fillRect(0, 0, w, h);
    for (let k = 0; k < 500; k++) { g.fillStyle = `rgba(120,90,50,${q() * 0.05})`; g.fillRect(q() * w, q() * h, 1 + q() * 14, 1); }
    if (i === 8 || i === 11) { // from behind: the flaps, closed with a sticker or with sealing wax
      g.strokeStyle = 'rgba(90,70,50,0.35)'; g.lineWidth = 3; path([[4, h - 4], [w / 2, h * 0.52], [w - 4, h - 4]], false); g.stroke(); path([[4, 4], [w * 0.42, h * 0.55]], false); g.stroke(); path([[w - 4, 4], [w * 0.58, h * 0.55]], false); g.stroke();
      const sh = g.createLinearGradient(0, 0, 0, h * 0.66); sh.addColorStop(0, 'rgba(255,255,255,0.35)'); sh.addColorStop(1, 'rgba(120,90,50,0.22)');
      g.shadowColor = 'rgba(70,45,20,0.5)'; g.shadowBlur = 10; g.shadowOffsetY = 4; path([[0, -2], [w, -2], [w * 0.54, h * 0.60], [w * 0.46, h * 0.60]]); g.fillStyle = paper; g.fill(); g.shadowColor = 'transparent'; g.fillStyle = sh; g.fill();
      if (i === 8) { heart(w / 2, h * 0.52, 30); g.fillStyle = '#d8283a'; g.fill(); g.strokeStyle = '#ffffff'; g.lineWidth = 4; g.stroke(); }
      else { g.beginPath(); for (let k = 0; k <= 40; k++) { const a = (k / 40) * 2 * PI, s = 31 + 2.5 * Math.sin(a * 7) + 2 * Math.sin(a * 3 + 1); g.lineTo(w / 2 + Math.cos(a) * s, h * 0.53 + Math.sin(a) * s); } g.closePath(); g.fillStyle = '#9a1420'; g.fill(); g.beginPath(); g.arc(w / 2, h * 0.53, 21, 0, 7); g.fillStyle = '#b8202e'; g.fill(); star(w / 2, h * 0.53, 15); g.fillStyle = '#e0606a'; g.fill(); }
      write(i === 8 ? 'vum Mia' : 'vum Tom', 24, h - 18, 22, ink, q); g.restore(); continue;
    }
    if (i % 5 === 3) { const cols = ['#ed2939', paper, '#00a1de', paper]; for (let k = -2; k < 60; k++) { g.fillStyle = cols[((k % 4) + 4) % 4]; const s = 16; for (const y of [0, h - 13]) { path([[k * s, y], [k * s + s, y], [k * s + s - 8, y + 13], [k * s - 8, y + 13]]); g.fill(); } for (const x of [0, w - 13]) { path([[x, k * s], [x + 13, k * s - 8], [x + 13, k * s + s - 8], [x, k * s + s]]); g.fill(); } } }
    // stamp with its perforation, cancelled
    const sx = w - 92, sy = 22; g.fillStyle = '#fffdf6'; g.shadowColor = 'rgba(70,45,20,0.45)'; g.shadowBlur = 5; g.fillRect(sx, sy, 66, 76); g.shadowColor = 'transparent'; g.fillStyle = paper;
    for (let k = 0; k < 9; k++) for (const [a, b] of [[sx + k * 8.25, sy], [sx + k * 8.25, sy + 76], [sx, sy + k * 9.5], [sx + 66, sy + k * 9.5]]) { g.beginPath(); g.arc(a, b, 2.9, 0, 7); g.fill(); }
    if (i % 3 === 0) { ['#ed2939', '#ffffff', '#00a1de'].forEach((f, k) => { g.fillStyle = f; g.fillRect(sx + 8, sy + 9 + k * 14, 50, 14); }); } else { g.fillStyle = i % 3 === 1 ? '#2a6ab8' : '#b8202e'; g.fillRect(sx + 8, sy + 9, 50, 42); star(sx + 33, sy + 31, 17); g.fillStyle = '#f6d873'; g.fill(); }
    g.fillStyle = '#3a2a22'; g.font = '600 13px "Rubik", sans-serif'; g.textAlign = 'center'; g.fillText('POST 1 €', sx + 33, sy + 67, 52);
    g.strokeStyle = 'rgba(30,28,40,0.72)'; g.lineWidth = 3; g.beginPath(); g.arc(sx - 22, sy + 40, 30, 0, 7); g.stroke(); g.beginPath(); g.arc(sx - 22, sy + 40, 20, 0, 7); g.stroke(); g.fillStyle = 'rgba(30,28,40,0.8)'; g.font = '700 14px "Rubik", sans-serif'; g.fillText(`${1 + (i % 5)}·12`, sx - 22, sy + 45);
    for (let k = 0; k < 4; k++) { g.beginPath(); for (let u = 0; u <= 66; u += 4) g.lineTo(sx + 8 + u, sy + 22 + k * 11 + 3 * Math.sin(u * 0.22)); g.stroke(); }
    draw(PIC[i % 7], 62, 66);
    const young = i % 3 !== 2; ['Kleeschen', '1, Spillstrooss', 'L-3290 Am Himmelsland'].forEach((l, k) => write(l, 34 + q() * 10, 146 + k * 38, [40, 30, 25][k], young && k === 0 ? ['#c8283a', '#2a7a42', '#2c4a9a'][i % 3] : ink, q, young ? 1 : 0.35));
    g.restore();
  }
  return c;
}

export default {
  id: 'himmelsland',
  name: 'Am Himmelsland',
  blurb: "Kleeschen's letter office: conveyor belts, a slamming date stamp and leaking ink.",
  vehicle: 'formula',
  seed: 412,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -TB.w / 2, maxX: TB.w / 2, minZ: -TB.d / 2, maxZ: TB.d / 2 },
  fallOffEdges: true,
  floorY: -76,
  offCourse: 16,
  offroad: { kind: 'slow', margin: 1.5 },
  skidColor: 0x3a2a1e,
  dustColor: 0xc8a87a,
  wetColors: { ink: 0x16296e, glue: 0xe8e3d6 }, // tracks that wheels carry out of the ink and the glue
  headlights: { intensity: 34, distance: 44, angle: 0.6, color: 0xfff0d8 },
  dust: {
    normal: { color: 0xd8bf96, size: 0.8, life: 0.4, up: 1.2, grav: 4, alpha: 0.2, grow: 1.8, rate: 0.35 },
    slick: { color: 0x1d2a5a, size: 0.6, life: 0.45, up: 2.4, grav: 24, alpha: 0.9, grow: 1, rate: 1.6 },
    sticky: { color: 0xf2eedc, size: 0.6, life: 0.4, up: 1.6, grav: 16, alpha: 0.85, grow: 1, rate: 1.4 },
    slow: { color: 0xb09070, size: 0.7, life: 0.4, up: 1.6, grav: 10, alpha: 0.4, grow: 1.4, rate: 0.8 },
  },
  lighting: {
    sunDir: [0.3, 1.25, 0.15], sunColor: 0xffd9a8, sunIntensity: 2.5,
    hemiSky: 0xb8c4e0, hemiGround: 0x5a4232, hemiIntensity: 0.5,
    envIntensity: 0.4, exposure: 0.96, background: 0x141420, shadowRadius: 2.6,
  },
  noGrid(track) {
    const s = track.nearest(STAMP.x, STAMP.roadZ).s;
    return [[s - 26, s + 10]];
  },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, geoOf, wedge, table, startLine, scatter, sAt } = TM;
    const X = xmasTools(TM);
    A = { prevU: null, belts: [], carry: [], haz: [], stamp: null, imprint: null, lamps: [] };
    // objects from Blender (_dev/props/himmelsland.py, xmas.py); without them the simple versions below
    const BL = K.simpleProps ? null : await loadProps('himmelsland xmas', K.group);
    TM.use(BL);
    // things that stand together, as one mesh: [name, x, y, z, ry, scale]
    const joint = (...list) => {
      const at = new T.Matrix4(), g = K.BufferGeometryUtils.mergeGeometries(list.map(([name, x, y, z, ry, s = 1]) => BL.mesh(name, BL.thin).geometry.clone().applyMatrix4(at.compose(new T.Vector3(x, y, z), new T.Quaternion().setFromAxisAngle(new T.Vector3(0, 1, 0), ry), new T.Vector3(s, s, s)))));
      return K.add(new T.Mesh(BL.thin.wear(g), BL.thin));
    };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.85, vertexColors: true });
    const plain = K.std({ color: 0xffffff, roughness: 0.85 });

    // ---------------- the sorting table: dark oak with a green leather top ----------------
    table({ w: TB.w, d: TB.d, wood: [0x6e4428, 0x3e2414, 0x8e5e38], floorA: '#3a3440', floorB: '#2a2630' });
    {
      const felt = TX.feltTextures({ size: 512, color: 0x2f5a3e, seed: 23 });
      for (const t of Object.values(felt)) t.repeat.set(6, 4.5);
      K.mesh(new T.BoxGeometry(TB.w - 22, 0.3, TB.d - 22), K.std({ map: felt.map, normalMap: felt.normalMap, roughness: 0.95 }), 0, 0.0, 0, { cast: false });
      // tooled gold border on the leather
      const b = TB.w / 2 - 14, d = TB.d / 2 - 14, gm = K.std({ color: 0xc9a24a, roughness: 0.4, metalness: 0.6 });
      if (BL) BL.place('tooling', 0, 0.15, 0).castShadow = false;
      else for (const [x, z, w, dd] of [[0, -d, 2 * b, 0.8], [0, d, 2 * b, 0.8], [-b, 0, 0.8, 2 * d], [b, 0, 0.8, 2 * d]]) K.mesh(new T.BoxGeometry(w, 0.1, dd), gm, x, 0.18, z, { cast: false });
    }

    // ---------------- the road: kraft paper with airmail chevrons in red, white and light blue ----------------
    {
      const kr = TX.mottledTextures({ size: 256, a: 0xc7a27a, b: 0xb48e66, seed: 19, period: 12, bump: 1 });
      for (const t of Object.values(kr)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(1.5, 1); }
      K.ribbon({ mat: K.std({ map: kr.map, normalMap: kr.normalMap, normalScale: new T.Vector2(0.4, 0.4), roughness: 0.92 }), y: 0.22, vScale: 12 });
      const c = TX.makeCanvas(32, 192), g = c.getContext('2d');
      g.fillStyle = '#ffffff'; g.fillRect(0, 0, 32, 192);
      ['#ed2939', '#ffffff', '#00a1de', '#ffffff'].forEach((col, k) => {
        g.fillStyle = col;
        for (let i = -1; i < 3; i++) { const y = i * 192 + k * 48; g.beginPath(); g.moveTo(0, y); g.lineTo(32, y + 16); g.lineTo(32, y + 40); g.lineTo(0, y + 24); g.closePath(); g.fill(); }
      });
      const mat = K.std({ map: TX.toTexture(c), roughness: 0.7 });
      for (const sd of [-1, 1]) K.ribbon({ mat, width: 1.5, y: 0.26, vScale: 8, offset: sd * (W / 2 - 0.4) });
      startLine(START, 0.27, '#1d2a4a', '#f2e6c8');
      // a postmark-style ring beside the start
      const q = track.at(START - 14), pm = TX.makeCanvas(256), pg = pm.getContext('2d');
      pg.strokeStyle = 'rgba(200,40,58,0.8)'; pg.lineWidth = 9; pg.beginPath(); pg.arc(128, 128, 108, 0, 7); pg.stroke(); pg.beginPath(); pg.arc(128, 128, 78, 0, 7); pg.stroke();
      pg.fillStyle = 'rgba(200,40,58,0.85)'; pg.textAlign = 'center'; pg.textBaseline = 'middle'; pg.font = '64px "Lilita One", sans-serif'; pg.fillText('6·12', 128, 132, 130);
      if (BL) K.mesh(new T.PlaneGeometry(11, 11), K.std({ map: TX.toTexture(pm, { wrap: false }), transparent: true, opacity: 0.8, roughness: 0.9, depthWrite: false }), q.x - 6, 0.24, q.z, { rx: -PI / 2, rz: 0.25, cast: false }); // (cancelling the road itself: beside it there is no room for it)
      else K.mesh(new T.PlaneGeometry(18, 18), K.std({ map: TX.toTexture(pm, { wrap: false }), transparent: true, roughness: 0.8, depthWrite: false }), q.x, 0.2, q.z + 15, { rx: -PI / 2, cast: false });
    }

    // ---------------- the belts: black rubber on rollers, sliding along (carry happens in tick) ----------------
    for (const b of BELTS) {
      const ca = Math.cos(b.ang), sa = Math.sin(b.ang), len = 2 * b.hl, wid = b.v1 - b.v0, vc = (b.v0 + b.v1) / 2;
      const cx = b.cx - sa * vc, cz = b.cz + ca * vc;
      const bc = TX.makeCanvas(64, 256), bg = bc.getContext('2d');
      bg.fillStyle = '#26262a'; bg.fillRect(0, 0, 64, 256);
      bg.fillStyle = '#34343a'; for (let i = 0; i < 256; i += 16) bg.fillRect(0, i, 64, 6);
      bg.fillStyle = 'rgba(242,210,74,0.9)'; for (let i = 0; i < 256; i += 64) { bg.beginPath(); bg.moveTo(16, i + 40); bg.lineTo(32, i + 16); bg.lineTo(48, i + 40); bg.lineTo(40, i + 40); bg.lineTo(32, i + 28); bg.lineTo(24, i + 40); bg.closePath(); bg.fill(); }
      const tx = TX.toTexture(bc, { repeat: [1, len / 24] });
      const rubber = K.std({ map: tx, roughness: 0.75 });
      if (BL) { // ribs across the rubber, moving with it
        const rc = TX.makeCanvas(8, 256), rg = rc.getContext('2d');
        for (let i = 0; i < 256; i++) { const u = (i % 16) / 16, h = Math.max(0, Math.min(1, 4 * Math.min(u, 0.55 - u) + 0.1)) * 150; rg.fillStyle = `rgb(${h},${h},${h})`; rg.fillRect(0, i, 8, 1); }
        const nm = TX.toTexture(TX.normalFromHeight(TX.heightFromCanvasLuma(rc), 8, 256, 2.2), { repeat: [1, len / 24], srgb: false });
        nm.offset = tx.offset; rubber.normalMap = nm; rubber.roughness = 0.6;
      }
      const top = new T.Mesh(new T.PlaneGeometry(BL ? wid - 1.5 : wid, len).rotateX(-PI / 2).rotateY(-b.ang - PI / 2), rubber);
      // the arrows should point the way the belt moves
      if (b.sp < 0) tx.rotation = PI;
      top.position.set(cx, 0.32, cz); top.receiveShadow = true; K.group.add(top);
      // side rails and end rollers
      const rail = K.metal(0xa8acb4, 0.35);
      if (BL) BL.place(b.name === 'express' ? 'belt1' : 'belt2', cx, 0.1, cz, { ry: -b.ang });
      if (!BL) for (const sd of [-1, 1]) K.mesh(new T.BoxGeometry(len + 2, 1.0, 0.8), rail, cx - sa * sd * (wid / 2 + 0.4), 0.5, cz + ca * sd * (wid / 2 + 0.4), { ry: -b.ang, cast: false });
      if (!BL) for (const e of [-1, 1]) K.mesh(new T.CylinderGeometry(0.7, 0.7, wid, 14).rotateX(PI / 2), K.metal(0x8a8e96, 0.3), cx + ca * e * b.hl, 0.4, cz + sa * e * b.hl, { ry: -b.ang, cast: false });
      A.belts.push({ ...b, tx, ca, sa, rep: len / 24 });
    }
    // the computer drivers keep off the return belt (it runs against them on the inside of the north straight)
    {
      const b = BELTS[1];
      for (let u = -b.hl + 6; u <= b.hl - 6; u += 16) {
        const s = sAt(b.cx + u, b.cz);
        A.haz.push({ s, lo: -W / 2, hi: -0.5, busy: () => true });
      }
    }

    // ---------------- the date stamp on its post ----------------
    {
      const sS0 = sAt(STAMP.x, STAMP.roadZ), head = track.place(sS0, STAMP.lat);
      const D = 26, H = 20, px = head.x, pz = head.z - D; // the post stands north of the road; the arm pivots at its top
      if (BL) BL.place('stamppost', px, 0.15, pz);
      else toy([P(G.cyl(5, 6, 2, 20), 0x2c2c30, 0, 1, 0), P(G.cyl(1.6, 1.8, H, 12), 0x3a3a40, 0, H / 2, 0), P(G.box(5, 5, 5), 0x2c2c30, 0, H, 0)], K.metal(0xffffff, 0.35, { vertexColors: true }), px, 0, pz);
      K.circle(px, pz, 6, H + 4, { mat: 'metal' }); K.contact(px, pz, 8, 8, 0.45);
      // built in its down pose: the arm slopes from the pivot to the stamp, which sits flat on the road
      const arm = new T.Group(); arm.position.set(px, H, pz);
      const drop = H - 5.6, aLen = Math.hypot(drop, D);
      arm.add(BL ? BL.mesh('stamparm') : new T.Mesh(geoOf([
        P(G.box(1.8, 1.8, aLen), 0x8a1a22, 0, -drop / 2, D / 2, { rx: Math.atan2(drop, D) }),
        P(G.box(STAMP.wAcross, 1.2, STAMP.wAlong), 0x1a1a1a, 0, -H + 0.9, D),
        P(G.rbox(STAMP.wAcross + 1, 3.2, STAMP.wAlong + 1, 0.6), 0x5a3a22, 0, -H + 3.1, D),
        P(G.cyl(1.4, 1.7, 3.6, 12), 0x8a1a22, 0, -H + 6.4, D),
        P(G.sph(2.0, 12), 0xc8283a, 0, -H + 8.6, D),
      ]), K.plastic(0xffffff, 0.35, { vertexColors: true })));
      arm.traverse((o) => { if (o.isMesh) o.castShadow = true; });
      K.group.add(arm);
      const reach = D;
      // a warning lamp on the post blinks while it winds up
      const lamp = K.mesh(new T.SphereGeometry(1.2, 12, 8), K.std({ color: 0x5a1010, emissive: 0xff3a1a, emissiveIntensity: 0, roughness: 0.4 }), px, H + 3.6, pz, { cast: false });
      const imc = TX.makeCanvas(256, 256), ig = imc.getContext('2d');
      ig.clearRect(0, 0, 256, 256); ig.strokeStyle = '#b8202e'; ig.fillStyle = '#b8202e'; ig.lineWidth = 12;
      ig.strokeRect(16, 16, 224, 224); ig.textAlign = 'center'; ig.font = '76px "Lilita One", sans-serif'; ig.fillText('6 DEC', 128, 118, 210); ig.font = '28px "Rubik", sans-serif'; ig.fillText('AM HIMMELSLAND', 128, 176, 210);
      const imp = K.mesh(new T.PlaneGeometry(STAMP.wAlong, STAMP.wAcross), K.std({ map: TX.toTexture(imc, { wrap: false }), transparent: true, opacity: 0, roughness: 0.6, depthWrite: false }), head.x, 0.3, head.z, { cast: false });
      imp.rotation.order = 'YXZ'; imp.rotation.y = -head.angle; imp.rotation.x = -PI / 2;
      A.stamp = { arm, lamp, imp, x: head.x, z: head.z, reach, col: K.box(head.x, head.z, STAMP.wAlong / 2, STAMP.wAcross / 2, head.angle, 0, { mat: 'metal' }) };
      const sS = sAt(head.x, head.z);
      A.haz.push({ s: sS, lo: STAMP.lat - STAMP.wAcross / 2, hi: STAMP.lat + STAMP.wAcross / 2, warn: 'Date stamp', busy: (t) => { const u = stampU(t); return u < 1.25 || u > 5.6; } });
      A.stampS = sS;
    }

    const wet = []; // outlines of the puddles
    // ---------------- the leaking ink pad (slick) on the lower leg, the glue pot (sticky) on the west bend ----------------
    {
      const s = sAt(18, 31), p = track.place(s, -(W / 2 - 3.5));
      // with the models the puddles have a body, and run back to what they came from (looks only, off the road)
      const spilt = (sp, x, z, run, kind) => { sp.mesh.removeFromParent(); wet.push(joined([sp.poly, run], x, z, 90, 1.7)); pour(K, [{ poly: wet.at(-1), x, z, y: 0.24, h: 0.36, near: true }], kind, { envMapIntensity: 1.2 }); };
      const sp = K.spill(p.x, p.z, 5.2, K.liquid(0x1b2550, { roughness: 0.05 }), { lump: 0.4, stretch: 1.8, angle: 0.1, thick: 0.08, y: 0.3 });
      K.surface('slick', { poly: sp.poly, liquid: 'ink' });
      const ix = p.x + 4, iz = p.z + 15;
      if (BL) { spilt(sp, p.x, p.z, [[ix - 7.5, iz - 7], [ix - 4.6, iz - 8.2], [ix - 5.2, iz - 5.2], [ix - 7.6, iz - 4.2]], 'ink'); joint(['inkpad', ix, 0.15, iz, -0.3], ['inkwell', 12, 0.15, 54, 2.6]); }
      else toy([P(G.rbox(14, 1.6, 9, 0.6), 0x2c2c30, 0, 0.8, 0), P(G.box(12.4, 0.3, 7.4), 0x1b2550, 0, 1.6, 0), P(G.rbox(14, 0.8, 9, 0.4), 0x8a1a22, 0, 3.8, -5.6, { rx: -1.1 })], paint, ix, 0, iz, 0.3);
      K.box(ix, iz, 7, 4.5, 0.3, 2, { mat: 'metal' }); K.contact(ix, iz, 9, 6, 0.35, 0.3);
      const g = sAt(-138, -56), q = track.place(g, W / 2 - 3);
      const gl = K.spill(q.x, q.z, 4.8, K.liquid(0xf2eedc, { roughness: 0.2 }), { lump: 0.5, stretch: 1.5, angle: 1.2, thick: 0.12, y: 0.3 });
      K.surface('sticky', { poly: gl.poly, liquid: 'glue' });
      if (BL) { spilt(gl, q.x, q.z, [[q.x - 3.4, q.z + 0.2], [q.x - 3.4, q.z + 4.4], [q.x - 1.6, q.z + 4.6], [q.x - 1.6, q.z]], 'glue'); BL.place('gluepot', q.x - 9, 0.15, q.z + 1, { ry: -0.25, mat: BL.thin }); }
      if (!BL) toy([P(G.cyl(3.2, 3.6, 7, 16), 0xd8d2c0, 0, 0, 0, { rz: PI / 2 }), P(G.cyl(2.2, 2.2, 1, 14), 0x8a5a2a, 4, 0, 0, { rz: PI / 2 }), P(G.cyl(0.4, 0.4, 9, 6), 0x8a5a2a, 6, 1, 2, { rz: 1.2 })], paint, q.x - 9, 3.4, q.z + 1, 0.4);
      K.circle(q.x - 9, q.z + 1, 4, 7, { mat: 'glass' });
    }

    // ---------------- the parcel chute: a jump over a mail sack on the lower leg ----------------
    {
      const s = sAt(-56, 35), len = 9, h = 2.6, p = track.at(s);
      K.ramp(p.x, p.z, p.angle, len, W + 1.5, h, 0).mat = 'paper';
      if (BL) BL.place('chute', p.x, 0.2, p.z, { ry: -p.angle });
      else { const m = K.mesh(wedge(len, h, 1.2, W + 1.5), K.std({ color: 0xb08a5a, roughness: 0.9 }), p.x, 0.22, p.z); m.rotation.y = -p.angle; }
      const ls = Math.hypot(len, h), cg = new T.PlaneGeometry(ls, W + 1.5).rotateX(-PI / 2).rotateZ(Math.atan2(h, len));
      const lab = TX.makeCanvas(256, 128), lg = lab.getContext('2d');
      lg.fillStyle = '#c8a070'; lg.fillRect(0, 0, 256, 128); lg.fillStyle = '#e8d8b0'; lg.fillRect(0, 52, 256, 24); lg.fillStyle = '#7a1a22'; for (const y of [20, 100]) for (let x = 30; x < 256; x += 60) { lg.beginPath(); lg.moveTo(x, y - 12); lg.lineTo(x + 24, y); lg.lineTo(x, y + 12); lg.closePath(); lg.fill(); }
      if (!BL) K.mesh(cg, K.std({ map: TX.toTexture(lab, { wrap: false }), roughness: 0.9 }), p.x, h / 2 + 0.3, p.z, { cast: false }).rotation.y = -p.angle;
      // the mail sack lies just past the lip, on the far edge of the road, half off it
      const q = track.place(s - len / 2 - 9, -(W / 2 + 2));
      if (BL) BL.place('mailsack', q.x, 0.15, q.z, { ry: PI - p.angle, mat: BL.thin });
      else toy([P(G.sph(1, 14), 0x8a7a5a, 0, 3.2, 0, { sx: 7, sy: 3.2, sz: 5 }), P(G.cyl(1.6, 2.4, 2.4, 10), 0x8a7a5a, 6.4, 4.4, 0, { rz: -0.6 }), P(G.tor(1.8, 0.35, PI * 2, 10), 0xc8283a, 5.4, 4.6, 0, { ry: PI / 2, rz: -0.6 })], matte, q.x, 0, q.z, p.angle);
      K.circle(q.x, q.z, 5, 5, { mat: 'soft' }); K.contact(q.x, q.z, 8, 6, 0.4, p.angle);
    }

    // ---------------- the pigeonholes along the north edge, a town on every slot ----------------
    {
      const towns = ['Stad', 'Esch-Uelzecht', 'Diddeleng', 'Déifferdeng', 'Réimech', 'Gréiwemaacher', 'Iechternach', 'Diekrech', 'Ettelbréck', 'Wolz', 'Klierf', 'Veianen'];
      const cols = 6, rows = 2, cw = 34, ch = 16, x0 = -cw * cols / 2, z = -TB.d / 2 + 4, y0 = 2;
      const wood = K.std({ color: 0x7a4e2c, roughness: 0.7 });
      if (BL) { BL.place('cabinet', 0, 0, z); BL.place('garland', 0, 0, z, { mat: BL.thin }).castShadow = false; }
      else K.mesh(new T.BoxGeometry(cw * cols + 4, ch * rows + 6, 14), wood, 0, y0 + (ch * rows + 6) / 2 - 1, z - 3);
      K.box(0, z - 3, (cw * cols + 4) / 2, 7, 0, 40);
      const lc = TX.makeCanvas(1024, 288), lg = lc.getContext('2d'), parts = [], labels = [];
      lg.fillStyle = '#f2e6c8'; lg.fillRect(0, 0, 1024, 288); lg.fillStyle = '#2a1a10'; lg.textAlign = 'center'; lg.textBaseline = 'middle'; lg.font = '30px "Rubik", sans-serif';
      towns.forEach((t, i) => lg.fillText(t, (i % 2) * 512 + 256, Math.floor(i / 2) * 48 + 25, 480));
      for (let i = 0; i < cols * rows; i++) {
        const cx = x0 + (i % cols) * cw + cw / 2, cy = y0 + 2 + (rows - 1 - Math.floor(i / cols)) * ch + ch / 2;
        parts.push(P(G.box(cw - 3, ch - 3, 1), 0x2a1a10, cx, cy, z + 3.6));
        const n = 2 + (i * 7) % 4;
        for (let k = 0; k < n; k++) parts.push(P(G.box(16 + (k % 2) * 3, 0.3, 9), r.pick([0xf6f1e4, 0xe8d8b8, 0xf2e4e4, 0xe4ecf6]), cx + r.range(-4, 4), cy - ch / 2 + 2 + k * 1.2, z + 5 + r.range(0, 2), { ry: r.range(-0.15, 0.15) }));
        const g = new T.PlaneGeometry(cw - 8, 4.2).translate(cx, cy + ch / 2 - 0.4, z + 4.2), uv = g.attributes.uv, ux = i % 2, uy = Math.floor(i / 2);
        for (let j = 0; j < uv.count; j++) uv.setXY(j, (ux + uv.getX(j)) / 2, 1 - (uy + 1) / 6 + uv.getY(j) / 6);
        labels.push(g);
      }
      if (!BL) toy(parts, K.std({ vertexColors: true, roughness: 0.9 }));
      if (!BL) K.add(new T.Mesh(K.BufferGeometryUtils.mergeGeometries(labels), K.std({ map: TX.toTexture(lc, { wrap: false }), roughness: 0.8 })), { cast: false });
    }

    // ---------------- the desk lamps: warm pools of light on the leather ----------------
    for (const [lx, lz, a] of [[-150, -104, 0.7], [152, 104, -2.4]]) {
      // a banker's lamp: a heavy brass foot, a stem with a yoke, the long green glass shade lit from inside, a pull chain
      const brass = 0xc9a24a, half = (rad, len) => new T.CylinderGeometry(rad, rad, len, 20, 1, true, PI / 2, PI);
      const sx0 = 7, sy0 = 24, sl = 26;
      if (BL) BL.place('lamp', lx, 0.15, lz, { ry: -a, mat: BL.thin });
      else toy([P(G.cyl(6.4, 7.6, 1.4, 28), brass, 0, 0.7, 0), P(G.cyl(4.2, 6, 1.2, 28), brass, 0, 2, 0), P(G.sph(2.2, 12), brass, 0, 3.4, 0, { sy: 0.8 }),
        P(G.cyl(0.9, 0.9, 16.5, 12), brass, 0, 11.6, 0), P(G.sph(1.4, 10), brass, 0, 20, 0), P(G.cyl(0.7, 0.7, 8.4, 10), brass, 3.4, 22.2, 0, { rz: -1.0 }),
        P(G.cyl(0.55, 0.55, sl + 1.6, 10), brass, sx0, sy0 + 0.4, 0, { rx: PI / 2 }),
        P(G.cyl(0.12, 0.12, 5.5, 6), brass, sx0 + 3, sy0 - 4.2, sl * 0.3), P(G.sph(0.5, 8), brass, sx0 + 3, sy0 - 7.2, sl * 0.3)],
      K.metal(0xffffff, 0.3, { vertexColors: true }), lx, 0, lz, a);
      const caps = [-1, 1].map((sd) => P(new T.CircleGeometry(7, 20, 0, PI), 0x1f8a52, sx0, sy0 - 3.4, sd * (sl / 2), { ry: sd > 0 ? 0 : PI }));
      if (!BL) toy([P(half(7, sl), 0x1f8a52, sx0, sy0 - 3.4, 0, { rx: PI / 2 }), ...caps], K.phys({ color: 0xffffff, vertexColors: true, roughness: 0.12, clearcoat: 1, clearcoatRoughness: 0.08, emissive: 0x1a8a4a, emissiveIntensity: 0.55, side: T.DoubleSide }), lx, 0, lz, a);
      if (!BL) toy([P(half(6.6, sl - 0.6), 0xfff2cc, sx0, sy0 - 3.4, 0, { rx: PI / 2 }), P(G.cyl(1.3, 1.3, sl * 0.7, 10), 0xfff6dc, sx0, sy0 - 1.2, 0, { rx: PI / 2 })], K.std({ color: 0xffffff, vertexColors: true, emissive: 0xffe2a8, emissiveIntensity: 1.5, roughness: 0.5, side: T.BackSide }), lx, 0, lz, a, { cast: false });
      K.circle(lx, lz, 8, 30, { mat: 'metal' }); K.contact(lx, lz, 10, 10, 0.4);
      const c = TX.makeCanvas(256), g = c.getContext('2d'), gr = g.createRadialGradient(128, 128, 0, 128, 128, 128);
      gr.addColorStop(0, 'rgba(255,214,150,0.5)'); gr.addColorStop(0.6, 'rgba(255,196,120,0.18)'); gr.addColorStop(1, 'rgba(255,196,120,0)');
      g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
      const fx = lx + Math.cos(a) * 30, fz = lz + Math.sin(a) * 30;
      const pool = K.mesh(new T.PlaneGeometry(120, 120), new T.MeshBasicMaterial({ map: TX.toTexture(c, { wrap: false }), transparent: true, blending: T.AdditiveBlending, depthWrite: false }), fx, 0.35, fz, { rx: -PI / 2, cast: false });
      pool.renderOrder = 2; A.lamps.push(pool);
    }

    // ---------------- letters, parcels and Kleeschen's things in the infields ----------------
    // six envelope designs in one atlas (3 x 2 cells of 256 x 160); stacks and loose letters are merged meshes
    const atlas = BL ? letterAtlas(TX, K.rng) : TX.makeCanvas(768, 320), ag = atlas.getContext('2d');
    if (!BL) for (let i = 0; i < 6; i++) {
      const ox = (i % 3) * 256, oy = Math.floor(i / 3) * 160, rr = K.rng(i + 3), child = i % 2 === 0;
      ag.save(); ag.translate(ox, oy);
      ag.fillStyle = ['#f6f1e4', '#f2e4e4', '#e8eef6', '#f6ecd8', '#f4f0e8', '#eef4e8'][i]; ag.fillRect(0, 0, 256, 160);
      ag.fillStyle = '#d8283a'; ag.fillRect(196, 14, 44, 52); ag.fillStyle = '#f6f1e4'; ag.fillRect(200, 18, 36, 44);
      ag.fillStyle = '#ed2939'; ag.fillRect(204, 22, 28, 12); ag.fillStyle = '#ffffff'; ag.fillRect(204, 34, 28, 12); ag.fillStyle = '#00a1de'; ag.fillRect(204, 46, 28, 12);
      ag.fillStyle = child ? '#2c4a8a' : '#3a2a22'; ag.font = `${child ? 20 : 18}px "Rubik", sans-serif`;
      ['Kleeschen', '1, Spillstrooss', 'L-3290 Am Himmelsland'].forEach((l, j) => ag.fillText(l, 40 + rr() * 8, 92 + j * 22, 180));
      if (child) { ag.fillStyle = '#e8b93a'; for (let k = 0; k < 5; k++) { ag.beginPath(); ag.arc(30 + k * 18, 30, 5, 0, 7); ag.fill(); } }
      ag.restore();
    }
    const envMat = K.std({ map: TX.toTexture(atlas, { wrap: false }), roughness: 0.85 });
    const sheets = [], bodies = [], paper = [0xf8f3e6, 0xf4e6cc, 0xf6e4e4, 0xe4ebf6, 0xe8f0e2, 0xfaf6ee], envs = [], loose = [], tied = [], own = K.rng(77);
    // the written side of a letter; bent: the curl of a loose one, the same as in himmelsland.py
    const face = (x, y, z, w, d, rot, cell, bent) => {
      const g = new T.PlaneGeometry(w, d, bent ? 12 : 1, bent ? 12 : 1).rotateX(-PI / 2), uv = g.attributes.uv, at = g.attributes.position, cx = cell % 4, cy = Math.floor(cell / 4);
      if (bent) for (let i = 0; i < at.count; i++) { const u = (at.getX(i) / w) * 2, v = (at.getZ(i) / d) * 2; at.setY(i, 0.24 + 0.05 * Math.cos(u * 2.4) + 0.9 * Math.max(0, u * 0.8 + v - 1.35) ** 1.5 + 0.5 * Math.max(0, -u - v * 0.7 - 1.3) ** 1.5); }
      if (bent) g.computeVertexNormals();
      for (let i = 0; i < uv.count; i++) uv.setXY(i, (cx + uv.getX(i)) / 4, 1 - (cy + 1) / 3 + uv.getY(i) / 3);
      sheets.push(g.rotateY(-rot).translate(x, y, z));
    };
    const sheet = (x, y, z, w, d, rot, cell) => {
      if (BL) { loose.push({ x, z, rot, cell }); return; }
      const g = new T.PlaneGeometry(w, d).rotateX(-PI / 2).rotateY(-rot).translate(x, y, z), uv = g.attributes.uv;
      const cx = cell % 3, cy = Math.floor(cell / 3);
      for (let i = 0; i < uv.count; i++) uv.setXY(i, (cx + uv.getX(i)) / 3, 1 - (cy + 1) / 2 + uv.getY(i) / 2);
      sheets.push(g);
    };
    let stackNo = 0;
    const stack = (x, z, n, a) => {
      if (BL) { // whole envelopes one on top of the other; every other stack is tied up
        const tie = stackNo++ % 2 === 0, w = tie ? 0.25 : 1;
        for (let k = 0; k < n; k++) { const top = k >= n - 3, dx = top ? r.range(-0.8, 0.8) : own.range(-0.8, 0.8), dz = top ? r.range(-0.8, 0.8) : own.range(-0.8, 0.8), da = top ? r.range(-0.2, 0.2) : own.range(-0.2, 0.2), cell = top ? Math.floor(r() * 6) : 0, turn = a + da * w * 0.6; envs.push({ x: x + dx * w, y: 0.15 + k * 0.5, z: z + dz * w, ry: -turn, color: paper[(k * 5 + n) % 6] }); if (k === n - 1) face(x + dx * w, 0.63 + k * 0.5, z + dz * w, 15.7, 9.7, turn, cell); }
        if (tie) tied.push({ x, y: 0.15, z, ry: -a, sy: n * 0.5 + 0.1 });
      }
      if (!BL) bodies.push(P(G.box(16, n * 0.5, 10), 0xf2ead8, x, n * 0.25, z, { ry: -a }));
      if (!BL) for (let k = Math.max(0, n - 3); k < n; k++) sheet(x + r.range(-0.8, 0.8), 0.27 + k * 0.5, z + r.range(-0.8, 0.8), 16, 10, a + r.range(-0.2, 0.2), Math.floor(r() * 6));
      K.box(x, z, 8.5, 5.5, a, 0.5 * n + 0.3, { mat: 'paper' }); K.contact(x, z, 10, 7, 0.35, a);
    };
    for (const [x, z, n, a] of [[-60, 62, 9, 0.2], [-30, 66, 5, -0.3], [98, 60, 12, 0.1], [-110, 12, 6, 0.4], [-84, -60, 8, -0.2], [100, -62, 7, 0.5], [128, -6, 4, 0.2], [-160, 104, 6, 0]]) {
      if (K.offRoad(x, z, 8)) stack(x, z, n, a);
    }
    for (let i = 0; i < 26; i++) { const x = r.range(-160, 160), z = r.range(-112, 112); if (K.offRoad(x, z, 7)) sheet(x, 0.2 + r() * 0.05, z, 14, 9, r() * 6, Math.floor(r() * 6)); }
    if (!BL) K.add(new T.Mesh(K.BufferGeometryUtils.mergeGeometries(sheets), envMat), { cast: false });
    if (bodies.length) toy(bodies, matte);
    // parcels tied with string
    let parcelNo = 0;
    for (const [x, z, w, h, d, a, col] of [[40, 62, 18, 10, 14, 0.15, 0xc8a070], [62, 56, 12, 8, 10, -0.2, 0xb8905e], [-6, 2, 14, 9, 12, 0.3, 0xc8a070], [30, -62, 16, 8, 12, -0.1, 0xb8905e], [-150, -6, 12, 10, 12, 0.4, 0xc8a070]]) {
      if (!K.offRoad(x, z, 9)) continue;
      if (BL) joint([`parcel${++parcelNo}`, x, 0.2, z, -a], ...(parcelNo === 1 ? [['mitre', 41.5, 10.05, 60.5, -0.35, 0.92]] : [])); // (his mitre lies on the first)
      else toy([P(G.rbox(w, h, d, 0.4), col, 0, h / 2, 0), P(G.box(w + 0.1, h + 0.1, 0.4), 0xf2e6c8, 0, h / 2, 0), P(G.box(0.4, h + 0.1, d + 0.1), 0xf2e6c8, 0, h / 2, 0), P(G.tor(1.2, 0.25, PI * 2, 8), 0xf2e6c8, 0, h + 0.3, 0, { rx: PI / 2 })], matte, x, 0.2, z, a);
      K.box(x, z, w / 2, d / 2, a, h, { mat: 'paper' }); K.contact(x, z, w / 2 + 1.5, d / 2 + 1.5, 0.35, a);
    }
    // Kleeschen's golden book on its stand (between the middle legs) and his mitre on a parcel
    {
      const bx = -40, bz = 2;
      const pg = TX.makeCanvas(512, 256), g = pg.getContext('2d');
      g.fillStyle = '#f6eed6'; g.fillRect(0, 0, 512, 256); g.fillStyle = '#c9a24a'; g.fillRect(252, 0, 8, 256);
      g.fillStyle = '#8a1a22'; g.font = '30px "Lilita One", sans-serif'; g.fillText('Brav', 30, 44); g.fillText('Brav', 290, 44);
      g.fillStyle = '#3a2a22'; g.font = '19px "Rubik", sans-serif';
      for (let i = 0; i < 8; i++) { g.fillText('★ ' + ['Lena', 'Noah', 'Mia', 'Ben', 'Emma', 'Luca', 'Sofia', 'Max'][i], 30, 80 + i * 22); g.fillText('★ ' + ['Léa', 'Tom', 'Zoé', 'Paul', 'Lisa', 'Finn', 'Ana', 'Jo'][i], 290, 80 + i * 22); }
      if (BL) BL.place('book', bx, 0.15, bz, { mat: BL.thin });
      else toy([P(G.box(30, 1.2, 16), 0xc9a24a, 0, 3.6, 0, { rx: -0.35 }), P(G.box(4, 4, 8), 0x5a3a22, 0, 1.6, 2)], K.metal(0xffffff, 0.4, { vertexColors: true }), bx, 0, bz);
      if (!BL) K.mesh(new T.PlaneGeometry(29, 15), K.std({ map: TX.toTexture(pg, { wrap: false }), roughness: 0.8 }), bx, 4.35, bz, { rx: -PI / 2 + 0.35, cast: false });
      K.box(bx, bz, 15, 8, 0, 5, { mat: 'paper' }); K.contact(bx, bz, 17, 10, 0.4);
      const ink = K.std({ color: 0x1b2550, roughness: 0.2 });
      if (!BL) K.mesh(new T.CylinderGeometry(2.4, 2.6, 4, 16), ink, 12, 2, 54);
      K.circle(12, 54, 2.8, 4, { mat: 'glass' });
      if (!BL) toy([P(G.cyl(0.25, 0.1, 16, 6), 0xf6f2ea, 0, 0, 0, { rz: PI / 2 }), P(G.sph(1.6, 8), 0xf6f2ea, 6, 0.4, 0, { sx: 3, sy: 0.3 })], matte, 18, 3, 56, 0.4).rotation.z = 0.3;
    }
    // a little Kleeschen and the Housecker sorting on the east side, a Luxembourg flag on the pigeonholes
    toy(X.kleeschen(12), paint, 66, BL ? 0.15 : 0, 0, PI / 2 + 0.4);
    K.circle(66, 0, 2.2, 12);
    toy(X.housecker(11), paint, 48, BL ? 0.15 : 0, -8, PI / 2 - 0.5);
    K.circle(48, -8, 2, 11);
    toy(X.flag(16), paint, 96, BL ? 39.5 : 39, -TB.d / 2 + 2);
    void LUX;
    // stamps scattered about
    scatter(new T.PlaneGeometry(2.4, 2.8), K.std({ color: 0xffffff, roughness: 0.8, side: T.DoubleSide }), 40, [-165, 165, -115, 115], 2, (x, z) => ({ x, y: 0.22, z, rx: -PI / 2, rz: r() * 6, color: r.pick([0xd8283a, 0x2a6ab8, 0x2a8a4a, 0xe8b93a, 0x7a4ab8]) }), { cast: false, model: 'pstamp1 pstamp2', cell: 0, room: [1.9, 1.7] });
    if (BL) { // now that everything stands: the loose letters where there is room for them, one lying on the other where they cross
      const put = [], free = (x, z, rot) => [[0, 0], [5, 2.6], [5, -2.6], [-5, 2.6], [-5, -2.6], [0, 2.6], [0, -2.6]].every(([u, v]) => { const px = x + u * Math.cos(rot) - v * Math.sin(rot), pz = z + u * Math.sin(rot) + v * Math.cos(rot); return !K.physics.colliders.some((c) => !c.moverFn && K.physics.circleVsCollider(px, pz, 2.6, c)) && !wet.some((q) => q.some(([a, b]) => Math.hypot(a - px, b - pz) < 2.4)); });
      for (const o of loose) if (free(o.x, o.z, o.rot)) { o.y = 0.15 + 0.42 * put.filter((q) => Math.hypot(q.x - o.x, q.z - o.z) < 13).length; put.push(o); }
      BL.many('letter', put.map((o, i) => ({ x: o.x, y: o.y, z: o.z, ry: -o.rot, color: paper[i % 6] })), { cell: 0, cast: false });
      put.forEach((o, i) => face(o.x, o.y + 0.005, o.z, 14, 9, o.rot, o.cell + (i % 2) * 6, true));
      BL.many('envelope', envs, { cell: 0 }); BL.many('twine', tied, { cell: 0, cast: false }); BL.many('knot', tied.map((o) => ({ ...o, y: o.y + o.sy, sy: 1 })), { cell: 0, cast: false, mat: BL.thin });
      K.add(new T.Mesh(K.BufferGeometryUtils.mergeGeometries(sheets), envMat), { cast: false });
      TM.settle(wet);
    }
    // fairy lights along the top of the pigeonholes
    A.lights = X.fairyLights(K, [[-104, 40, -TB.d / 2 + 6], [104, 40, -TB.d / 2 + 6]], 3);
    void plain; void clamp;
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.stamp) return;
    const st = game.state, moving = st === 'race' || st === 'roundEnd' || st === 'attract';
    // ---- belts carry what is on them (the car's own velocity is relative to the rubber)
    for (const e of game.cars) {
      const c = e.car;
      let cs = A.carry[c.index];
      if (!cs) cs = A.carry[c.index] = { f: 0, bx: 0, bz: 0 };
      let f = 0, bx = 0, bz = 0;
      if (!e.out && c.state === 'drive' && !c.airborne && moving) {
        for (const b of A.belts) {
          const dx = c.x - b.cx, dz = c.z - b.cz, u = dx * b.ca + dz * b.sa, v = -dx * b.sa + dz * b.ca;
          const k = clamp((b.hl - Math.abs(u)) / 1.5, 0, 1) * clamp((v - b.v0) / 1.2 + 0.5, 0, 1) * clamp((b.v1 - v) / 1.2 + 0.5, 0, 1);
          if (k > f) { f = k; bx = b.ca * b.sp; bz = b.sa * b.sp; }
        }
      }
      // entering or leaving the belt keeps the ground speed continuous
      c.vx -= f * bx - cs.f * cs.bx; c.vz -= f * bz - cs.f * cs.bz;
      c.x += f * bx * dt; c.z += f * bz * dt;
      cs.f = f; cs.bx = bx; cs.bz = bz;
    }
    // ---- the stamp: collider only while it is down, a blast and a thump as it lands
    const u = stampU(time), pu = A.prevU, S = A.stamp;
    A.prevU = u;
    S.col.h = u < 1.0 ? 6 : 0;
    if (pu != null && pu > u) {
      blast(game, S.x, S.z, 6.5, 16, { shake: 0.35, stun: 0.45 });
      S.hit = time;
      if (cueOK(game)) game.sound.cue('snap', { x: S.x, z: S.z, game });
    }
    if (pu != null && cueOK(game) && pu < 4.9 && u >= 4.9) game.sound.cue('clank', { x: S.x, z: S.z, game });
    for (const h of A.haz) if (h.s === A.stampS && h.busy(time)) for (const e of game.cars) { const d = (((h.s - e.trackS) % game.track.length) + game.track.length) % game.track.length; if (d < 28 && d > 0) e.holdT = 0.25; }
  },

  animate(time) {
    if (!A || !A.stamp) return;
    const S = A.stamp, u = stampU(time), lift = stampLift(u);
    S.arm.rotation.x = -lift * 0.72; // lift > 0 swings the stamp up off the road
    S.lamp.material.emissiveIntensity = u > 4.9 ? (Math.floor(time * 6) % 2 ? 2.4 : 0.3) : 0;
    const since = S.hit != null ? time - S.hit : 9;
    S.imp.material.opacity = since < 0 ? 0 : Math.max(0, 1 - since / 2.6) * 0.9;
    for (const b of A.belts) b.tx.offset.y = -(time * b.sp) / (2 * b.hl) * b.rep;
    if (A.lights) A.lights.twinkle(time);
  },
};
