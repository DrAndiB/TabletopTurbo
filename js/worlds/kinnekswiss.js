// World: Kinnekswiss on Ice (Gudde Rutsch!, Wantermaart Cup 2 of 4). The Wanterpark rink in the municipal park, built
// on a mirror tray: a lane of cleared ice between banks of powder snow, raced by toy hovercraft that never stop
// sliding. Three skater figurines circle across the east bend, an ice resurfacer trundles round the lap on the right
// of the lane, slush puddles drag at the skirts and the giant lit heart of the park spans the west straight. Chalets,
// lit fir trees, the bandstand, skate-rental benches and the children's penguin skating aids (push them!) stand about,
// and so do the park's own landmarks: the fountain (frozen over), Villa Vauban, and the playground's pirate ship.
import { tmTools, mod, cueOK } from './timemachine-kit.js';
import { xmasTools } from './xmas-kit.js';
import { loadProps } from '../props.js';
import { pour, joined } from '../liquids.js';

const TRACK = [
  [-120, 78], [-50, 88], [30, 86], [100, 70], [140, 36], [144, -8], [122, -46], [82, -68], [36, -66], [6, -42], [-2, -6],
  [-26, 22], [-62, 26], [-90, 6], [-100, -28], [-96, -64], [-116, -92], [-146, -84], [-160, -50], [-160, 0], [-150, 46],
];
const W = 16, PI = Math.PI, TAU = PI * 2, START = 40;
const TB = { w: 372, d: 252 };
// the skaters' circle across the east bend
const SK = { x: 126, z: -6, R: 22, n: 3, period: 15 };
const skPos = (k, t) => { const a = (t / SK.period) * TAU + (k * TAU) / SK.n; return [SK.x + Math.cos(a) * SK.R, SK.z + Math.sin(a) * SK.R, a]; };
// the ice resurfacer: round the lap on the right of the lane
const ZAM = { off: 4.6, speed: 9, s0: 420, hw: 4.2, hd: 2.3 };

let A = null;

const smooth = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
// smooth noise 0..1 of the plane, three octaves
function noise(rr) {
  const t = new Float32Array(4096).map(() => rr());
  const one = (u, v) => { const i = Math.floor(u), j = Math.floor(v); let a = u - i, b = v - j; a = a * a * (3 - 2 * a); b = b * b * (3 - 2 * b); const at = (p, q) => t[((q & 63) << 6) | (p & 63)]; return (at(i, j) * (1 - a) + at(i + 1, j) * a) * (1 - b) + (at(i, j + 1) * (1 - a) + at(i + 1, j + 1) * a) * b; };
  return (x, z) => 0.55 * one(x, z) + 0.3 * one(x * 2.3 + 5, z * 2.3 + 11) + 0.15 * one(x * 5.1 + 23, z * 5.1 + 3);
}

// The snow of the park: blown into drifts, with what has gone over it since: visitors' paths, a sledge, trampled places.
// One texture for the whole tray (colour and relief), painted once.
const PATHS = [ // walked by how many people, along which points
  [5, [-168, -101], [-150, -104], [-110, -105], [-60, -101], [-20, -104], [20, -103], [62, -104], [120, -104], [168, -100]],
  [3, [-66, 68], [-52, 71], [-30, 68], [-12, 72], [8, 66], [30, 50], [48, 36]], [2, [-10, 72], [7, 66], [9, 50], [-2, 39], [-20, 41], [-28, 55], [-20, 70], [-10, 72]],
  [3, [62, 37], [48, 32], [47, 14], [58, 9], [75, 12], [79, 28], [70, 37], [62, 37]], [3, [49, -3], [47, 8], [54, 11]], [2, [49, -3], [30, 0], [22, 14], [18, 34], [16, 48]],
  [2, [-40, 53], [-28, 46], [-22, 40]], [2, [-60, -22], [-48, -12], [-36, 4]], [3, [-136, -16], [-138, 8], [-136, 30], [-124, 34]], [4, [-30, 101], [-6, 101.5], [18, 101]], [2, [18, 101], [60, 100], [110, 100], [150, 104]], [2, [-128, 94], [-100, 102], [-60, 104], [-30, 101]], [2, [100, 2], [104, 14], [92, 28]],
];
const SLEDGE = [[[-170, 60], [-172, 90], [-150, 108], [-110, 112], [-60, 113]], [[172, 40], [168, 66], [148, 92], [118, 110], [70, 114]], [[-40, -96], [-50, -80], [-66, -62], [-72, -48]], [[86, 8], [100, 26], [108, 36], [96, 48], [70, 56]]];
const TRODDEN = [[-150, -103, 9], [-96, -103, 9], [-20, -103, 9], [60, -103, 9], [120, -103, 9], [-61, -20, 7], [-138, -14, 7], [62, 38, 8], [49, -5, 6], [-66, 70, 7], [-40, 54, 6], [16, 56, 6], [-126, 94, 6]];
function snowGround(K, w, d, px = 4) {
  const { THREE: T, TX, track } = K, cw = w * px, ch = d * px, rr = K.rng(4711), f = noise(rr);
  // depth of the tracks, as a picture
  const c = TX.makeCanvas(cw, ch), g = c.getContext('2d'), X = (x) => (x + w / 2) * px, Z = (z) => (z + d / 2) * px;
  g.fillStyle = '#000'; g.fillRect(0, 0, cw, ch);
  for (const [x, z, rad] of TRODDEN) { const gr = g.createRadialGradient(X(x), Z(z), 0, X(x), Z(z), rad * px); gr.addColorStop(0, 'rgba(255,255,255,0.34)'); gr.addColorStop(0.6, 'rgba(255,255,255,0.26)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(X(x - rad), Z(z - rad), 2 * rad * px, 2 * rad * px); }
  const line = (pts, off = 0) => { // points every 0.4 along a smooth line, moved sideways
    const cv = new T.CatmullRomCurve3(pts.map(([x, z]) => new T.Vector3(x, 0, z))), n = Math.ceil(cv.getLength() / 0.4), out = [];
    for (let i = 0; i <= n; i++) { const q = cv.getPointAt(i / n), t = cv.getTangentAt(i / n); out.push([q.x - t.z * off, q.z + t.x * off, Math.atan2(t.z, t.x)]); }
    return out;
  };
  const foot = (x, z, a, k = 1) => { g.save(); g.translate(X(x), Z(z)); g.rotate(a); g.fillStyle = `rgba(255,255,255,${0.75 * k})`; g.beginPath(); g.ellipse(0.12 * px, 0, 0.42 * px, 0.24 * px, 0, 0, TAU); g.ellipse(-0.42 * px, 0, 0.2 * px, 0.2 * px, 0, 0, TAU); g.fill(); g.restore(); };
  for (const [n, ...pts] of PATHS) for (let k = 0; k < n; k++) { const L = line(pts, (k - (n - 1) / 2) * 1.5), at = rr() * 9; for (let i = 0, s = 1; i < L.length; i += 4, s = -s) { const [x, z, a] = L[i], q = 0.9 * Math.sin(i * 0.05 + at), v = s * 0.38; foot(x - Math.sin(a) * (v + q), z + Math.cos(a) * (v + q), a + s * 0.12 + (rr() - 0.5) * 0.3); } }
  for (const [x, z, rad] of TRODDEN) for (let i = 0; i < rad * 9; i++) { const a = rr() * TAU, q = rad * 0.85 * Math.sqrt(rr()); foot(x + Math.cos(a) * q, z + Math.sin(a) * q * 0.7, rr() * TAU, 0.8); }
  g.lineCap = 'round';
  for (const pts of SLEDGE) { for (const off of [-0.95, 0.95]) { g.strokeStyle = 'rgba(255,255,255,0.8)'; g.lineWidth = 0.42 * px; g.beginPath(); line(pts, off).forEach(([x, z], i) => (i ? g.lineTo(X(x), Z(z)) : g.moveTo(X(x), Z(z)))); g.stroke(); } const L = line(pts); for (let i = 0, s = 1; i < L.length; i += 4, s = -s) foot(L[i][0] - Math.sin(L[i][2]) * s * 0.35, L[i][1] + Math.cos(L[i][2]) * s * 0.35, L[i][2], 0.9); }
  const dent = g.getImageData(0, 0, cw, ch).data, fw = w / 2 + 1, far = new Float32Array(fw * (d / 2 + 1)); // (how far from the lane, every 2 units)
  for (let j = 0; j <= d / 2; j++) for (let i = 0; i < fw; i++) { const q = track.distTo(i * 2 - w / 2, j * 2 - d / 2); far[j * fw + i] = smooth(1, 14, q.dist - track.w[q.i] / 2); }
  const away = (x, z) => { const i = Math.min(fw - 2, Math.floor(x / 2)), j = Math.min(d / 2 - 1, Math.floor(z / 2)), a = x / 2 - i, b = z / 2 - j, k = j * fw + i; return (far[k] * (1 - a) + far[k + 1] * a) * (1 - b) + (far[k + fw] * (1 - a) + far[k + fw + 1] * a) * b; };
  const h = new Float32Array(cw * ch), img = g.createImageData(cw, ch);
  for (let j = 0; j < ch; j++) for (let i = 0; i < cw; i++) {
    const k = j * cw + i, x = i / px, z = j / px, a = away(x, z), big = f(x * 0.032 + 3, z * 0.045 + 7), mid = f(x * 0.17 + 31, z * 0.21 + 2), grain = rr(), dep = dent[k * 4] / 255;
    h[k] = (2.6 * big + 0.42 * mid) * (0.35 + 0.65 * a) + 0.05 * grain - 0.34 * dep;
    const s = 0.90 + 0.10 * smooth(0.25, 0.65, big) + 0.03 * (mid - 0.5) + 0.05 * (grain - 0.5) - 0.13 * dep, glint = grain > 0.9985 ? 14 : 0;
    img.data[k * 4] = 238 * s - 6 * dep + glint; img.data[k * 4 + 1] = 243 * s + glint; img.data[k * 4 + 2] = Math.min(255, 252 * (s * 0.8 + 0.2) + glint); img.data[k * 4 + 3] = 255;
  }
  g.putImageData(img, 0, 0);
  return { map: TX.toTexture(c, { wrap: false }), normalMap: TX.toTexture(TX.normalFromHeight(h, cw, ch, 2.6), { wrap: false, srgb: false }) };
}

export default {
  id: 'kinnekswiss',
  name: 'Kinnekswiss on Ice',
  blurb: 'Hovercraft on the park ice rink: skaters crossing, an ice machine on its rounds, and no grip at all.',
  vehicle: 'hover',
  seed: 521,
  snow: true,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -TB.w / 2, maxX: TB.w / 2, minZ: -TB.d / 2, maxZ: TB.d / 2 },
  fallOffEdges: false,
  floorY: 0,
  offCourse: 18,
  offroad: { kind: 'slow', margin: 1.5 },
  skidColor: 0x9ab8cc,
  dustColor: 0xf4f9ff,
  headlights: { intensity: 30, distance: 42, angle: 0.6, color: 0xfff0d8 },
  dust: {
    normal: { color: 0xe6f2fb, size: 0.8, life: 0.45, up: 1.4, grav: 5, alpha: 0.3, grow: 1.8, rate: 0.5 },
    slow: { color: 0xffffff, size: 1.1, life: 0.6, up: 3, grav: 7, alpha: 0.75, grow: 2.2, rate: 1.6 },
    sticky: { color: 0xa9bccb, size: 0.7, life: 0.4, up: 2.2, grav: 20, alpha: 0.8, grow: 1, rate: 1.4 },
  },
  lighting: {
    sunDir: [-0.75, 0.55, 0.35], sunColor: 0xffd9b0, sunIntensity: 2.3,
    hemiSky: 0x8fa6e0, hemiGround: 0x5a5a7a, hemiIntensity: 0.55,
    envIntensity: 0.45, exposure: 0.9, background: 0x1a2440, shadowRadius: 2.6,
  },
  noGrid(track) {
    const L = track.length, out = [], zs = A ? A.zamS : ZAM.s0;
    for (const z of [8, -20]) { const s = track.nearest(143, z).s; out.push([s - 22, s + 10]); }
    out.push([(zs - 16 + L) % L, (zs + 46) % L]);
    return out;
  },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, geoOf, startLine, edges, sAt } = TM;
    const X = xmasTools(TM);
    // the models made in Blender (_dev/props/kinnekswiss.py); without them the simple versions below
    const BL = K.simpleProps ? null : await loadProps('kinnekswiss xmas', K.group);
    TM.use(BL);
    A = { haz: [], skaters: [], zam: null, zamS: ZAM.s0, lights: [], prevLap: 0 };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.85, vertexColors: true });
    const plain = K.std({ color: 0xffffff, roughness: 0.9 });
    const lit = K.std({ color: 0xffffff, roughness: 0.6, vertexColors: true, emissive: 0xffc070, emissiveIntensity: 0.35 });

    // ---------------- the tray: powder snow to its mirrored rim ----------------
    if (BL) {
      const sn = snowGround(K, TB.w, TB.d);
      K.mesh(new T.PlaneGeometry(TB.w, TB.d), K.std({ map: sn.map, normalMap: sn.normalMap, roughness: 0.92 }), 0, 0, 0, { rx: -PI / 2, cast: false });
      BL.place('rim', 0, 0, 0).castShadow = false;
    } else {
      const sn = TX.mottledTextures({ size: 512, a: 0xe9f0fa, b: 0xcfdcee, seed: 3, period: 26, bump: 2.2 });
      for (const t of Object.values(sn)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(7, 5); }
      K.mesh(new T.PlaneGeometry(TB.w, TB.d), K.std({ map: sn.map, normalMap: sn.normalMap, normalScale: new T.Vector2(0.8, 0.8), roughness: 0.95 }), 0, 0, 0, { rx: -PI / 2, cast: false });
      const rim = K.metal(0xd8dee6, 0.18);
      for (const [x, z, w, d] of [[0, -TB.d / 2 - 2, TB.w + 8, 4], [0, TB.d / 2 + 2, TB.w + 8, 4], [-TB.w / 2 - 2, 0, 4, TB.d], [TB.w / 2 + 2, 0, 4, TB.d]]) {
        K.mesh(new T.BoxGeometry(w, 5, d), rim, x, 2.5, z);
      }
    }
    for (const [x, z, w, d] of [[0, -TB.d / 2 - 2, TB.w + 8, 4], [0, TB.d / 2 + 2, TB.w + 8, 4], [-TB.w / 2 - 2, 0, 4, TB.d], [TB.w / 2 + 2, 0, 4, TB.d]]) K.box(x, z, w / 2, d / 2, 0, 5);
    { // the table the tray stands on shows beyond the rim
      let mat = null;
      if (BL) {
        const oak = TX.woodTextures({ size: 512, seed: 4, planks: 4, base: 0x6a462c, dark: 0x3c2618, light: 0x865c3a, ringFreq: 18, gap: 0.004, roughBase: 0.5 });
        for (const t of Object.values(oak)) t.repeat.set((TB.w + 160) / 90, (TB.d + 160) / 90);
        mat = K.std({ map: oak.map, normalMap: oak.normalMap, roughnessMap: oak.roughnessMap, normalScale: new T.Vector2(0.6, 0.6) });
      }
      K.mesh(new T.PlaneGeometry(TB.w + 160, TB.d + 160), mat || K.std({ color: 0x4a3222, roughness: 0.7 }), 0, -0.3, 0, { rx: -PI / 2, cast: false });
    }

    // ---------------- the lane: cleared ice, skate-scratched, with hockey lines ----------------
    {
      const c = TX.makeCanvas(256, 512), g = c.getContext('2d'), rr = K.rng(8);
      const gr = g.createLinearGradient(0, 0, 256, 0); gr.addColorStop(0, '#8fc4e6'); gr.addColorStop(0.5, '#b4dcf4'); gr.addColorStop(1, '#8fc4e6');
      g.fillStyle = gr; g.fillRect(0, 0, 256, 512);
      g.strokeStyle = 'rgba(255,255,255,0.55)'; g.lineWidth = 1;
      for (let i = 0; i < 70; i++) { g.beginPath(); const x = rr() * 256, y = rr() * 512; g.moveTo(x, y); g.bezierCurveTo(x + rr() * 80 - 40, y + rr() * 90, x + rr() * 80 - 40, y + rr() * 120, x + rr() * 60 - 30, y + 140 + rr() * 60); g.stroke(); }
      const ice = K.phys({ map: TX.toTexture(c), roughness: 0.12, metalness: 0.1, clearcoat: 1, clearcoatRoughness: 0.08 });
      K.ribbon({ mat: ice, y: 0.06, vScale: 26 });
      const ln = TX.makeCanvas(16, 64), lg = ln.getContext('2d'); lg.fillStyle = '#d8283a'; lg.fillRect(0, 0, 16, 64);
      for (const sd of [-1, 1]) K.ribbon({ mat: K.std({ map: TX.toTexture(ln), roughness: 0.4 }), width: 0.7, y: 0.08, vScale: 8, offset: sd * (W / 2 - 1.4) });
      // banks of shovelled snow along both edges
      const lumps = [];
      edges(new T.SphereGeometry(1, 10, 6, 0, TAU, 0, PI / 2), plain, 2.6, 0.9, (p, side, i) => {
        const o = { x: p.x + r.range(-0.4, 0.4), y: 0, z: p.z + r.range(-0.4, 0.4), ry: r() * 6, s: r.range(1.1, 1.9), sy: r.range(0.5, 0.9), color: 0xffffff };
        if (!BL) return o;
        if (i % 4 === 1 && Math.abs(Math.hypot(o.x - SK.x, o.z - SK.z) - SK.R) > 4) { const q = side * (0.2 + 1.6 * Math.abs(Math.sin(i * 2.1))); lumps.push({ x: o.x - Math.sin(p.angle) * q, y: 0.15, z: o.z + Math.cos(p.angle) * q, ry: o.ry, s: 0.55 * o.s, sy: 1.1 }); } // (clods on the bank)
        return null;
      }, { cast: false, model: 'heap1' });
      if (BL) {
        BL.many(['heap1', 'heap2', 'heap3'], lumps, { cell: 95, cast: false });
        // the bank itself: one long wall of shovelled snow on each side, steeper towards the lane, low where the skaters come through
        const f = noise(K.rng(77)), OFF = [-0.55, -0.1, 0.5, 1.25, 2.1, 3.0, 3.9], H = [-0.05, 0.62, 1.02, 1.1, 0.74, 0.3, -0.06], n = Math.round(track.length / 1.5), m = OFF.length, pos = [], idx = [];
        for (const sd of [-1, 1]) {
          const base = pos.length / 3;
          for (let i = 0; i < n; i++) {
            const s = (i / n) * track.length, e = track.place(s, sd * (W / 2 + 1)), open = 0.12 + 0.88 * smooth(1.5, 3.6, Math.abs(Math.hypot(e.x - SK.x, e.z - SK.z) - SK.R)), tall = (0.45 + 1.15 * f(e.x * 0.13, e.z * 0.13)) * open, wide = 0.75 + 0.6 * f(e.x * 0.21 + 9, e.z * 0.21 + 4);
            for (let j = 0; j < m; j++) { const q = track.place(s, sd * (W / 2 + (j ? OFF[j] * wide : OFF[0] + 0.7 * (f(e.x * 0.5 + 40, e.z * 0.5) - 0.5)))); pos.push(q.x, H[j] * tall + (H[j] > 0 ? 0.62 * open * (f(q.x * 0.55 + 17, q.z * 0.55 + 6) - 0.5) : 0), q.z); }
          }
          for (let i = 0; i < n; i++) for (let j = 0; j < m - 1; j++) { const a = base + i * m + j, b = base + ((i + 1) % n) * m + j; if (sd > 0) idx.push(a, a + 1, b, b, a + 1, b + 1); else idx.push(a, b, a + 1, b, b + 1, a + 1); }
        }
        const g2 = new T.BufferGeometry(); g2.setAttribute('position', new T.BufferAttribute(new Float32Array(pos), 3)); g2.setIndex(idx); g2.computeVertexNormals();
        if (g2.attributes.normal.getY(3) < 0) { for (let i = 0; i < idx.length; i += 3) [idx[i], idx[i + 1]] = [idx[i + 1], idx[i]]; g2.setIndex(idx); g2.computeVertexNormals(); }
        BL.dress(g2, { color: 0xf1f6ff, rough: 0.72, code: 31 }).castShadow = false;
      }
      startLine(START, 0.09, '#1d2a4a', '#ffffff');
      // blue face-off circles painted under the ice at two spots
      for (const [x, z] of [[-12, 86], [60, -70]]) { const s = sAt(x, z), p = track.at(s); K.mesh(new T.RingGeometry(4.4, 5, 40), K.std({ color: 0x2a6ab8, roughness: 0.3, transparent: true, opacity: 0.7, depthWrite: false }), p.x, 0.085, p.z, { rx: -PI / 2, cast: false }); }
    }

    // ---------------- slush puddles (sticky) ----------------
    for (const [x, z, lat, rad, ang] of [[-56, 26, -3.5, 5, 0.3], [84, -68, 3.5, 5.4, 0.1], [-158, -24, -3, 4.6, 1.5]]) {
      const p = track.place(sAt(x, z), lat);
      const sp = K.spill(p.x, p.z, rad, K.liquid(0x9fb4c6, { roughness: 0.25, transparent: true, opacity: 0.85 }), { lump: 0.5, stretch: 1.6, angle: ang, thick: 0.1, y: 0.09 });
      K.surface('sticky', { poly: sp.poly, liquid: BL ? 'water' : undefined });
      if (BL) { sp.mesh.removeFromParent(); pour(K, [{ poly: joined([sp.poly], p.x, p.z, 90, 0), x: p.x, z: p.z, y: 0.09, h: 0.42, near: true }], 'water', { look: 'slush', envMapIntensity: 1.1 }); }
    }

    // ---------------- the skaters crossing the east bend ----------------
    {
      const skater = (coat, hat) => [
        P(G.cap(0.5, 1.8, 6), 0x2c3550, -0.45, 1.5, 0), P(G.cap(0.5, 1.8, 6), 0x2c3550, 0.45, 1.5, 0),
        P(G.box(0.3, 0.25, 1.9), 0xd8dee6, -0.45, 0.15, 0.2), P(G.box(0.3, 0.25, 1.9), 0xd8dee6, 0.45, 0.15, 0.2),
        P(G.cyl(0.9, 1.25, 2.6, 10), coat, 0, 4, 0), P(G.sph(0.82, 10), 0xf1c7a4, 0, 5.9, 0), P(G.sph(0.88, 10), hat, 0, 6.3, 0, { sy: 0.6 }), P(G.sph(0.3, 6), 0xffffff, 0, 7, 0),
        P(G.cap(0.32, 1.9, 6), coat, -1.5, 4.5, 0, { rz: 1.1 }), P(G.cap(0.32, 1.9, 6), coat, 1.5, 4.5, 0, { rz: -1.1 }),
        P(G.box(0.3, 0.5, 2.4), 0xc8283a, 0, 5.1, -0.6),
      ];
      const cols = [[0xc8283a, 0xf2d24a], [0x2f6fe0, 0xc8283a], [0x1f8a5b, 0xf6f2ea]];
      for (let k = 0; k < SK.n; k++) {
        const m = toy(skater(...cols[k]), paint, 0, 0, 0, 0, { scale: BL ? 1 : 0.85, model: `skater${k + 1}` });
        const sh = K.contact(0, 0, 1.8, 1.8, 0.4, 0, 0.1);
        A.skaters.push({ m, sh });
        K.mover({ mat: 'plastic', type: 'circle', r: 1.5, h: 6 }, (t) => { const [x, z] = skPos(k, t); return { x, z }; });
      }
      // the groove they have skated into the snow, and the hazard for the computer drivers
      let rink = null;
      if (BL) { // scratched all the way round by their blades
        const n = 512, c = TX.makeCanvas(n, n), g = c.getContext('2d'), rr = K.rng(12), k = n / (2 * (SK.R + 1.3)); g.fillStyle = '#c4e0f2'; g.fillRect(0, 0, n, n);
        for (let i = 0; i < 70; i++) { const a = rr() * TAU; g.strokeStyle = `rgba(255,255,255,${0.25 + 0.5 * rr()})`; g.lineWidth = 0.8 + rr(); g.beginPath(); g.arc(n / 2 + (rr() - 0.5) * 7, n / 2 + (rr() - 0.5) * 7, (SK.R - 1.3 + 2.6 * rr()) * k, a, a + 0.3 + 1.3 * rr()); g.stroke(); }
        rink = TX.toTexture(c, { wrap: false });
      }
      K.mesh(new T.RingGeometry(SK.R - 1.3, SK.R + 1.3, 64), K.phys({ color: rink ? 0xffffff : 0xc4e0f2, map: rink, roughness: 0.15, clearcoat: 1 }), SK.x, 0.04, SK.z, { rx: -PI / 2, cast: false });
      for (const z of [8, -20]) {
        const s = sAt(143, z), p = track.at(s);
        A.haz.push({ ai: false, s, lo: -W / 2, hi: W / 2, warn: 'Skaters crossing', busy: (t) => { for (let k = 0; k < SK.n; k++) { const [x, zz] = skPos(k, t); if (Math.hypot(x - p.x, zz - p.z) < W / 2 + 3) return true; } return false; } });
      }
      // computer drivers find their way between them (Game.aiTiming): would a car u units past z = 22, lat across, touch one?
      const s0 = sAt(142, 22), run = 62;
      A.haz.push({
        s: s0, run, lo: 0, hi: 0, busy: () => false, step: 2.5, pace: 0.8, lanes: [-5.5, -2.75, 0, 2.75, 5.5],
        hit: (t, u, lat) => { const q = track.place(s0 + u, lat); for (let k = 0; k < SK.n; k++) { const [x, z] = skPos(k, t); if (Math.hypot(x - q.x, z - q.z) < 4) return true; } return false; },
      });
    }

    // ---------------- the ice resurfacer on its rounds ----------------
    {
      const z = toy([
        P(G.rbox(8.4, 3.4, 4.6, 0.8), 0x2f6fe0, 0, 2.3, 0), P(G.rbox(4.6, 2.6, 4.4, 0.8), 0xf6f2ea, -1.2, 4.9, 0), P(G.box(1.6, 1.4, 3.4), 0x9ccbe8, 0.9, 5.2, 0),
        P(G.box(1.2, 0.8, 5.2), 0x3a3a40, -4.6, 0.6, 0), P(G.cyl(0.5, 0.5, 2.2, 8), 0xe8b93a, 3.2, 4.6, 0),
        ...[-2.6, 2.6].flatMap((x) => [-2, 2].map((zz) => P(G.cyl(1, 1, 0.9, 12), 0x1d1d1d, x, 1, zz, { rx: PI / 2 }))),
        P(G.sph(0.5, 8), 0xffe9a8, 4.2, 2.6, 1.4), P(G.sph(0.5, 8), 0xffe9a8, 4.2, 2.6, -1.4),
      ], paint, 0, 0, 0, 0, { model: 'resurfacer' });
      const lamp = K.mesh(new T.SphereGeometry(0.55, 10, 8), K.std({ color: 0x6a4a10, emissive: 0xffa21a, emissiveIntensity: 2, roughness: 0.4 }), 0, 0, 0, { cast: false });
      const sh = K.contact(0, 0, 5.4, 3.2, 0.4, 0, 0.1);
      A.zam = { m: z, lamp, sh };
      const L = track.length;
      A.zamAt = (t) => { const s = (ZAM.s0 + ZAM.speed * t) % L, p = track.place(s, ZAM.off); return { s, x: p.x, z: p.z, angle: p.angle }; };
      K.mover({ mat: 'metal', type: 'box', hw: ZAM.hw, hd: ZAM.hd, h: 6 }, (t) => { const p = A.zamAt(t); return { x: p.x, z: p.z, angle: p.angle }; });
      A.zamHaz = { s: ZAM.s0, lo: ZAM.off - ZAM.hd - 0.6, hi: W / 2, warn: 'Ice machine ahead', busy: () => true };
      A.haz.push(A.zamHaz);
    }

    // ---------------- the park's giant heart over the west straight (it faces the camera there) ----------------
    {
      const s = sAt(-160, 6), p = track.at(s), nx = -Math.sin(p.angle), nz = Math.cos(p.angle), half = W / 2 + 2.5, bulbs = [];
      for (const sd of [-1, 1]) { const x = p.x + nx * sd * half, z = p.z + nz * sd * half; if (!BL) toy([P(G.cyl(0.5, 0.7, 9, 8), 0x8a1a22, 0, 4.5, 0)], paint, x, 0, z); K.circle(x, z, 0.9, 9, { mat: 'metal' }); }
      if (BL) { // the whole heart, its bulbs along the side that the camera sees
        const a0 = Math.atan2(nz, -nx), fx = Math.sin(a0) * 1.0, fz = Math.cos(a0) * 1.0; BL.place('heart', p.x, 0, p.z, { ry: a0 });
        for (let i = 0; i < 72; i++) { const a = (i / 72) * TAU, u = Math.sin(a) ** 3 * half * 1.02; bulbs.push([p.x - nx * u + fx, 15.85 + 0.62 * (13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a)), p.z - nz * u + fz]); }
      } else for (let i = 0; i < 46; i++) {
        const a = (i / 46) * TAU, hx = 16 * Math.sin(a) ** 3, hy = 13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a);
        const u = (hx / 16) * half * 1.02, y = 15.5 + hy * 0.62;
        if (y < 8.6) continue;
        bulbs.push([p.x + nx * u, y, p.z + nz * u]);
      }
      A.lights.push(X.fairyLights(K, [...bulbs, bulbs[0]], BL ? 1.15 : 1.5, [0xff4a6a, 0xff8aa0, 0xffd0d8]));
    }

    // ---------------- the Wanterpark around the rink ----------------
    {
      const spots = [[-150, -112, 0.1, 0xc8283a], [-96, -112, -0.05, 0x1f8a5b], [-20, -112, 0.05, 0xe8b93a], [60, -112, -0.08, 0xc8283a], [120, -112, 0.06, 0x2f6fe0], [-60, -30, 0.3, 0x1f8a5b], [-128, -14, 1.5, 0xe8b93a]];
      for (const [x, z, a, col] of spots) {
        if (!X.clear(K, x, z, 9)) continue;
        toy(X.chalet(17, 11, 8, col), lit, x, 0, z, a);
        K.box(x, z, 8.5, 5.5, a, 12); K.contact(x, z, 11, 8, 0.35, a);
      }
      // lit fir trees
      for (const [x, z, h] of [[40, 16, 22], [-126, 44, 18], [90, 20, 18], [160, 84, 16], [-168, -108, 16], [100, -18, 14], [20, -96, 15]]) {
        if (!X.clear(K, x, z, 7)) continue;
        toy(X.fir(h), matte, x, 0, z);
        A.lights.push(X.firLights(K, x, z, h));
        K.circle(x, z, 1.6 * (h / 18), h); K.contact(x, z, 7 * (h / 18), 7 * (h / 18), 0.3);
      }
      // the bandstand in the middle of the east loop, with a brass band of three
      const bx = 62, bz = 24;
      if (X.clear(K, bx, bz, 11)) {
        if (BL) BL.place('bandstand', bx, 0, bz, { mat: BL.thin });
        else toy([P(G.cyl(10, 10.6, 2, 8), 0xe8e0d0, 0, 1, 0), ...[...Array(8)].map((_, i) => P(G.cyl(0.4, 0.4, 9, 6), 0xf6f2ea, Math.cos(i * PI / 4 + PI / 8) * 9, 6.5, Math.sin(i * PI / 4 + PI / 8) * 9)), P(G.cone(11.5, 5, 8), 0x1f6a5a, 0, 13.5, 0), P(G.cone(8.6, 3.2, 8), 0xf4f9ff, 0, 15, 0), P(G.sph(0.8, 8), 0xe8b93a, 0, 16.8, 0)], matte, bx, 0, bz);
        K.circle(bx, bz, 10.6, 12, { mat: 'metal' }); K.contact(bx, bz, 12.5, 12.5, 0.4);
      }
      // ---- the park's landmarks: the fountain basin, Villa Vauban, the pirate ship of the playground ----
      const warm = K.std({ color: 0xffe2a0, emissive: 0xffc860, emissiveIntensity: 1.7, roughness: 0.5 });
      const iceM = K.phys({ color: 0xbfe2f6, roughness: 0.08, metalness: 0.05, clearcoat: 1, clearcoatRoughness: 0.08, transparent: true, opacity: 0.9 });
      // the fountain, frozen over: a round stone basin, two bowls on a column, icicles from their rims, the jet turned to ice
      {
        const fx = -10, fz = 56, st = 0xcfc6b4, parts = [], ic = [];
        parts.push(P(K.lathe([[11.4, 0], [13.2, 0], [13.4, 2.1], [13, 2.5], [11.6, 2.5], [11.4, 2.1]], 40), st), P(G.tor(12.3, 0.75, TAU, 40), 0xffffff, 0, 2.6, 0, { rx: PI / 2, sz: 0.5 }));
        parts.push(P(G.cyl(1.5, 2.3, 5.4, 12), st, 0, 2.7, 0), P(K.lathe([[0, 5.2], [1.6, 5.2], [5.2, 6.6], [5.6, 7.1], [5.2, 7.1], [1.4, 6.2], [0, 6.2]], 28), st), P(G.cyl(0.9, 1.2, 3.4, 10), st, 0, 7.8, 0),
          P(K.lathe([[0, 9.3], [0.9, 9.3], [2.9, 10.3], [3.2, 10.7], [2.9, 10.7], [0.8, 10], [0, 10]], 24), st), P(G.sph(0.9, 10), st, 0, 11, 0, { sy: 1.2 }));
        for (let i = 0; i < 14; i++) { const a = (i / 14) * TAU + 0.2, l = 2.2 + (i % 3) * 0.9; ic.push(P(G.cone(0.42, l, 6), 0, Math.cos(a) * 5.3, 7 - l / 2, Math.sin(a) * 5.3, { rx: PI })); }
        for (let i = 0; i < 9; i++) { const a = (i / 9) * TAU, l = 1.6 + (i % 2) * 0.8; ic.push(P(G.cone(0.32, l, 6), 0, Math.cos(a) * 3, 10.6 - l / 2, Math.sin(a) * 3, { rx: PI })); }
        ic.push(P(G.cone(0.8, 4.6, 7), 0, 0, 13.6, 0), P(G.cone(0.5, 2.6, 6), 0, 0.7, 12.4, 0.3, { rz: -0.35 }), P(G.cone(0.5, 2.4, 6), 0, -0.6, 12.3, -0.4, { rz: 0.4 }), P(G.sph(3.4, 12), 0, 0, 1.6, 0, { sy: 0.45 }));
        if (BL) { BL.place('fountain', fx, 0, fz); K.mesh(BL.mesh('fountainice').geometry, iceM, fx, 0, fz, { cast: false }); }
        else { toy(parts, matte, fx, 0, fz); toy(ic, iceM, fx, 0, fz); }
        K.mesh(new T.CircleGeometry(11.6, 40), K.phys({ color: 0xa8d4ee, roughness: 0.12, clearcoat: 1, clearcoatRoughness: 0.1 }), fx, 1.5, fz, { rx: -PI / 2, cast: false });
        const lamps = []; for (let i = 0; i < 6; i++) { const a = (i / 6) * TAU + 0.5; lamps.push({ x: fx + Math.cos(a) * 12.3, y: 3.1, z: fz + Math.sin(a) * 12.3 }); }
        if (!BL) K.instances(new T.SphereGeometry(0.5, 8, 6), warm, lamps, { cast: false });
        K.circle(fx, fz, 13.5, 8, { mat: 'stone' }); K.contact(fx, fz, 16.5, 16.5, 0.4);
      }
      // Villa Vauban: the cream villa with its slate mansard roof and lit windows, the copper-clad museum wing beside it
      {
        const vx = -66, vz = 56, cream = 0xf0e6d0, white = 0xfbf8f0, slate = 0x4a5262, parts = [], win = [];
        const frustum = (w0, d0, w1, d1, h) => { const g = new T.BoxGeometry(1, 1, 1), ps = g.attributes.position; for (let i = 0; i < ps.count; i++) { const up = ps.getY(i) > 0; ps.setXYZ(i, ps.getX(i) * (up ? w1 : w0), up ? h : 0, ps.getZ(i) * (up ? d1 : d0)); } g.computeVertexNormals(); return g; };
        parts.push(P(G.box(31.4, 1, 13.4), 0xb8b0a0, 0, 0.5, 0), P(G.box(30, 10, 12), cream, 0, 6, 0), P(G.box(9, 11.6, 2), cream, 0, 6.8, 6.6), P(frustum(9.8, 2.2, 0.3, 2.2, 2.7), cream, 0, 12.6, 6.6),
          P(G.box(30.8, 0.5, 12.8), white, 0, 11.2, 0), P(G.box(30.3, 0.3, 12.3), white, 0, 6.1, 0), P(G.box(9.6, 0.5, 2.5), white, 0, 12.5, 6.6),
          P(frustum(30.4, 12.4, 24.6, 7.2, 4), slate, 0, 11.45, 0), P(G.box(24.6, 0.45, 7.2), 0xf4f9ff, 0, 15.6, 0),
          P(G.box(8, 0.5, 3.4), 0xb8b0a0, 0, 0.25, 9.2), P(G.box(6.4, 0.4, 2.2), white, 0, 6.3, 8.6), P(G.box(2.2, 3.8, 0.2), 0x4a3222, 0, 2.9, 7.66));
        for (const sd of [-1, 1]) {
          parts.push(P(G.cyl(0.36, 0.42, 5.2, 10), white, sd * 2.6, 3.6, 9.2), P(G.box(1.5, 3.2, 1.5), 0x9a4a3a, sd * 9, 16.6, -1.5), P(G.box(1.8, 0.35, 1.8), 0xf4f9ff, sd * 9, 18.35, -1.5));
          for (const x of [5.6, 11]) parts.push(P(G.box(1.9, 2, 1.4), cream, sd * x, 13.4, 5.3), P(G.box(2.2, 0.35, 1.7), 0xf4f9ff, sd * x, 14.55, 5.3));
          for (const x of [7.6, 11, 13.6]) for (const y of [3.7, 8.6]) win.push({ x: vx + sd * x, y, z: vz + 6.06 });
          for (const x of [5.6, 11]) win.push({ x: vx + sd * x, y: 13.4, z: vz + 6.02, sx: 0.8, sy: 0.5 });
          for (const z of [-3, 3]) for (const y of [3.7, 8.6]) win.push({ x: vx + sd * 15.06, y, z: vz + z, ry: PI / 2 });
          win.push({ x: vx + sd * 2.9, y: 8.8, z: vz + 7.66 });
        }
        win.push({ x: vx, y: 9.1, z: vz + 7.66, sx: 1.3, sy: 1.15 });
        // the museum wing: a plain copper box behind a glass link, as tall as the eaves
        parts.push(P(G.box(14, 9, 10), 0xb5733c, -24.5, 4.5, -2), P(G.box(14.4, 0.4, 10.4), 0xf4f9ff, -24.5, 9.2, -2), P(G.box(3, 6, 4.6), 0x9ccbe8, -16.2, 3.5, -2));
        for (let i = 0; i < 5; i++) parts.push(P(G.box(0.25, 8, 0.2), 0x8a5226, -30 + i * 2.75, 4.5, 3.08));
        if (BL) { BL.place('villa', vx, 0, vz, { mat: BL.thin }); BL.place('villaname', vx - 2, 0, vz + 15.5).castShadow = false; }
        else { toy(parts, matte, vx, 0, vz); K.instances(new T.BoxGeometry(1.3, 2.7, 0.16), warm, win, { cast: false }); }
        K.box(vx, vz, 15.7, 6.7, 0, 16, { mat: 'stone' }); K.box(vx, vz + 8, 4.8, 2.6, 0, 12, { mat: 'stone' }); K.box(vx - 24.5, vz - 2, 7.2, 5.2, 0, 10, { mat: 'stone' }); K.contact(vx - 4, vz + 1, 30, 12, 0.4);
        if (!BL) TM.flat(vx - 2, vz + 15.5, 30, 5, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#5a6a8a'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.86)}px "Lilita One", sans-serif`; g.fillText('VILLA VAUBAN', w / 2, h * 0.55, w * 0.96); }, { y: 0.05, px: 384 }).material.transparent = true;
      }
      // the playground's pirate ship: a wooden hull to climb on, two masts with furled sails, a crow's nest, a slide off the stern
      {
        const px = 62, pz = -28, wood = 0x9a6a3a, dark = 0x6a4426, deck = 0xc49a62, snow = 0xf4f9ff, parts = [];
        const plan = [[-17, -3.6], [-10, -4.4], [0, -4.7], [8, -4.3], [14, -2.8], [19, 0], [14, 2.8], [8, 4.3], [0, 4.7], [-10, 4.4], [-17, 3.6]];
        const slab = (k, h) => new T.ExtrudeGeometry(new T.Shape(plan.map(([x, z]) => new T.Vector2(x * k, z * k))), { depth: h, bevelEnabled: false }).rotateX(-PI / 2);
        parts.push(P(slab(1, 4.6), wood), P(slab(0.94, 0.25), deck, 0, 4.6, 0), P(slab(1.02, 0.5), dark, 0, 3.2, 0), P(G.box(36, 1, 1), dark, 0.5, 0.5, 0));
        // the rail round the deck
        for (let i = 0; i < plan.length; i++) {
          const [xa, za] = plan[i], [xb, zb] = plan[(i + 1) % plan.length], len = Math.hypot(xb - xa, zb - za);
          parts.push(P(G.box(len + 0.3, 0.35, 0.35), dark, (xa + xb) / 2, 6.3, (za + zb) / 2, { ry: -Math.atan2(zb - za, xb - xa) }), P(G.box(0.4, 1.7, 0.4), wood, xa, 5.5, za));
        }
        // stern castle and forecastle, snow on the decks
        parts.push(P(G.box(8.4, 3, 7.6), wood, -12.8, 6.1, 0), P(G.box(8.8, 0.3, 8), deck, -12.8, 7.75, 0), P(G.box(7.6, 0.25, 6.8), snow, -12.8, 8, 0), P(G.box(5, 1.4, 5.4), wood, 12, 5.3, 0), P(G.box(4.4, 0.25, 4.6), snow, 12, 6.1, 0), P(G.box(14, 0.2, 6), snow, 1.5, 4.9, 0));
        for (const z of [-3.9, 3.9]) parts.push(P(G.box(8.8, 0.3, 0.3), dark, -12.8, 9.4, z)); parts.push(P(G.box(0.3, 0.3, 8), dark, -17.1, 9.4, 0));
        for (const [x, z] of [[-17, -3.9], [-17, 3.9], [-8.6, -3.9], [-8.6, 3.9], [-12.8, -3.9], [-12.8, 3.9]]) parts.push(P(G.box(0.35, 1.7, 0.35), wood, x, 8.6, z));
        parts.push(P(G.tor(1, 0.14, TAU, 14), dark, -10.6, 9.2, 0, { ry: PI / 2 }), P(G.box(0.3, 1.4, 0.3), dark, -10.6, 8.5, 0));
        // masts, yards, furled sails, the crow's nest, the flag
        for (const [x, h, yw] of [[-1.5, 23, 13], [8.2, 17.5, 10]]) {
          parts.push(P(G.cyl(0.42, 0.6, h, 10), dark, x, 4.6 + h / 2, 0), P(G.cyl(0.26, 0.26, yw, 8), dark, x, h - 1.4, 0, { rx: PI / 2 }), P(G.cyl(0.85, 0.85, yw - 2, 10), 0xf2ead8, x, h - 2.3, 0, { rx: PI / 2 }));
          for (const k of [-0.3, 0, 0.3]) parts.push(P(G.tor(0.9, 0.12, TAU, 10), dark, x, h - 2.3, k * yw, {}));
          for (const sd of [-1, 1]) {
            const top = h + 1.5, a = Math.atan2(4.4, top - 6.3), L = Math.hypot(4.4, top - 6.3);
            for (const dx of [-1, 1]) parts.push(P(G.box(0.14, L, 0.14), 0x3a2a1a, x + dx, (top + 6.3) / 2, sd * 2.2, { rx: sd * a }));
            for (let j = 1; j < 6; j++) { const f = j / 6; parts.push(P(G.box(2, 0.12, 0.12), 0x3a2a1a, x, 6.3 + (top - 6.3) * f, sd * 4.4 * (1 - f))); }
          }
        }
        parts.push(P(G.cyl(1.8, 1.4, 1.6, 12), wood, -1.5, 25.4, 0), P(G.cyl(1.9, 1.9, 0.25, 12), dark, -1.5, 26.3, 0), P(G.cyl(0.2, 0.2, 5, 6), dark, -1.5, 29, 0),
          P(G.box(3.6, 2.3, 0.12), 0x1d1d1d, 0.4, 30.2, 0), P(G.sph(0.55, 8), 0xf6f2ea, 0.4, 30.4, 0, { sz: 0.35 }), P(G.box(1.6, 0.22, 0.2), 0xf6f2ea, 0.4, 29.6, 0, { rz: 0.5 }), P(G.box(1.6, 0.22, 0.2), 0xf6f2ea, 0.4, 29.6, 0, { rz: -0.5 }),
          P(G.cyl(0.2, 0.2, 2.6, 6), dark, 8.2, 23.4, 0), P(G.box(2.4, 1.1, 0.1), 0xc8283a, 9.5, 24.1, 0));
        parts.push(P(G.cyl(0.3, 0.42, 9, 8), dark, 21.5, 6.6, 0, { rz: -1.25 }));
        // the slide off the stern castle, a climbing ramp on the other side, portholes
        parts.push(P(G.box(2.2, 0.3, 11.6), 0xf2c23a, -12.8, 4, 9, { rx: 0.72 }), P(G.box(0.3, 0.9, 11.6), 0xe8a82a, -13.9, 4.4, 9, { rx: 0.72 }), P(G.box(0.3, 0.9, 11.6), 0xe8a82a, -11.7, 4.4, 9, { rx: 0.72 }));
        parts.push(P(G.box(3, 0.3, 8), deck, 3, 2.4, -7.6, { rx: -0.62 }));
        for (let j = 0; j < 5; j++) parts.push(P(G.box(3, 0.3, 0.3), dark, 3, 0.9 + j * 0.95, -9.9 + j * 1.3));
        for (const x of [-7, -1, 5, 10.5]) for (const sd of [-1, 1]) { const zb = 4.7 - Math.max(0, x - 2) * 0.16 - (x < -4 ? 0.2 : 0); parts.push(P(G.cyl(0.6, 0.6, 0.2, 12), 0x2a2018, x, 2.3, sd * (zb + 0.02), { rx: PI / 2 })); }
        if (BL) BL.place('ship', px, 0, pz);
        else toy(parts, matte, px, 0, pz);
        if (!BL) K.instances(new T.BoxGeometry(1.1, 1.3, 0.16), warm, [-2, 0, 2].map((z) => ({ x: px - 17.02, y: 6.2, z: pz + z, ry: PI / 2 })), { cast: false });
        K.box(px + 0.5, pz, 18.6, 5, 0, 12); K.box(px - 12.8, pz + 9.5, 1.6, 4.6, 0, 6); K.box(px + 3, pz - 8, 1.8, 3.6, 0, 4); K.contact(px + 1, pz, 24, 11, 0.42);
      }
      // benches with rental skates, and a sign
      for (const [x, z, a] of [[-40, 50, 0.2], [16, 52, -0.1], [-128, 90, 0.5]]) {
        if (!X.clear(K, x, z, 5)) continue;
        toy([P(G.box(9, 0.5, 2.6), 0x8a5a32, 0, 2, 0), P(G.box(0.6, 2, 2.4), 0x3a3a40, -3.6, 1, 0), P(G.box(0.6, 2, 2.4), 0x3a3a40, 3.6, 1, 0), P(G.rbox(1.2, 1.4, 2, 0.3), 0xf6f2ea, -1.6, 3, 0), P(G.rbox(1.2, 1.4, 2, 0.3), 0xf6f2ea, 0.2, 3, 0.2), P(G.rbox(1.2, 1.4, 2, 0.3), 0xc8283a, 2, 3, -0.1)], matte, x, 0, z, a, { model: 'skatebench' });
        K.box(x, z, 4.6, 1.4, a, 3);
      }
      if (BL) BL.place('parksign', -6, 0, 108);
      else TM.flat(-6, 108, 44, 9, (g, w, h) => {
        g.fillStyle = '#14233a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#ffd84a'; g.lineWidth = h * 0.06; g.strokeRect(h * 0.08, h * 0.08, w - h * 0.16, h * 0.84);
        g.fillStyle = '#fff'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.58)}px "Lilita One", sans-serif`; g.fillText('WANTERPARK · KINNEKSWISS', w / 2, h * 0.54, w * 0.92);
      }, { y: 0.05, px: 1024 });
      X.snowfall(K, [-180, 180, -122, 122], { flakes: 0, heaps: 150, margin: 3, swept: (x, z) => (Math.abs(x + 6) < 25 && Math.abs(z - 108) < 7.5) || (Math.abs(x + 68) < 18 && Math.abs(z - 71.5) < 5) || Math.abs(Math.hypot(x - SK.x, z - SK.z) - SK.R) < 3.6 || K.physics.colliders.some((c) => !c.moverFn && K.physics.circleVsCollider(x, z, 2.3, c)) });
    }

    // ---------------- the children's penguin skating aids: push them about ----------------
    {
      const peng = () => { if (BL) return BL.mesh('penguin'); const g = geoOf([P(G.sph(1.5, 12), 0x1d2430, 0, 2.2, 0, { sy: 1.5 }), P(G.sph(1.15, 10), 0xf6f2ea, 0, 2, 0.75, { sy: 1.35, sz: 0.7 }), P(G.cone(0.4, 0.9, 6), 0xf2a23a, 0, 3.4, 1.5, { rx: PI / 2 }), P(G.sph(0.18, 5), 0xffffff, -0.5, 3.8, 1.2), P(G.sph(0.18, 5), 0xffffff, 0.5, 3.8, 1.2), P(G.box(2.6, 0.3, 0.5), 0xc8283a, 0, 3.0, -1.5), P(G.sph(0.7, 6), 0xf2a23a, -0.7, 0.2, 0.6, { sy: 0.3 }), P(G.sph(0.7, 6), 0xf2a23a, 0.7, 0.2, 0.6, { sy: 0.3 })]); return new T.Mesh(g, paint); };
      for (const [x, z] of [[-90, 84], [0, 90], [112, 58], [130, -40], [20, -58], [-14, 14], [-98, -50], [-156, 20]]) {
        const p = track.place(sAt(x, z), r.range(-5, 5)), m = K.add(peng());
        K.physics.addDynamic({ x: p.x, z: p.z, r: 1.6, m: 0.6, h: 4.5, mesh: m, slide: true, friction: 2.2, baseY: 0, mat: 'plastic' });
      }
    }
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.zamAt) return;
    const z = A.zamAt(time);
    A.zamS = z.s; A.zamHaz.s = z.s;
    // a beep from the machine now and then
    const b = Math.floor(time / 6);
    if (b !== A.prevLap) { A.prevLap = b; if (cueOK(game)) game.sound.cue('toot', { x: z.x, z: z.z, game, vol: 0.6 }); }
    for (const h of A.haz) if (h !== A.zamHaz && h.busy(time)) for (const e of game.cars) { const d = (((h.s - e.trackS) % game.track.length) + game.track.length) % game.track.length; if (d < 28 && d > 0) e.holdT = 0.25; }
    void mod;
  },

  animate(time) {
    if (!A || !A.zam) return;
    A.skaters.forEach((sk, k) => {
      const [x, z, a] = skPos(k, time);
      sk.m.position.set(x, 0.05, z); sk.m.rotation.y = -a - PI / 2 + PI / 2; sk.m.rotation.z = Math.sin(time * 3 + k) * 0.12;
      sk.sh.position.set(x, 0.1, z);
    });
    const z = A.zamAt(time);
    A.zam.m.position.set(z.x, 0.05, z.z); A.zam.m.rotation.y = -z.angle;
    A.zam.sh.position.set(z.x, 0.1, z.z);
    A.zam.lamp.position.set(z.x, 6.9, z.z); A.zam.lamp.material.emissiveIntensity = Math.floor(time * 3) % 2 ? 2.4 : 0.4;
    for (const l of A.lights) l.twinkle(time);
  },
};
