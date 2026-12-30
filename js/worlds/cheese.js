// World: The Big Cheese (Topsy-Turvy Cup, table 4 of 4). A slab of Emmental on a wooden board with a road through it and a
// road on top of it: two real floors (PhysicsWorld.levels). A ramp leads up through a hole, the way down is a drop. More
// holes on the upper road: three above the tunnel throw a car back a good stretch, one is a short cut that lands beside a
// mousetrap. A cat reaches into the tunnel. The upper floor turns to glass while the player is under it.
import { loadProps } from '../props.js';
import { tmTools, mod, ss, clamp } from './timemachine-kit.js';
import { wrapAngle } from '../util.js';

const TRACK = [ // the 4th number: the floor (0, 1, 2 = on the way between the two)
  [-60, 82, null, 0], [0, 83], [60, 81], [106, 68], [120, 38], [104, 8], [88, -16], [82, -46], [54, -72], [10, -78], [-36, -76, null, 0],
  [-84, -75, null, 2], [-96, -73, null, 1], [-118, -58, null, 1], [-116, -34, null, 1], [-88, -24, null, 1], [-56, -42, null, 1],
  [-22, -58, null, 1], [14, -74, null, 1], [52, -69, null, 1], [80, -48, null, 1], [76, -20, null, 1], [46, -12, null, 1], [14, -22, null, 1], [-14, -28, null, 1],
  [-38, -12, null, 1], [-40, 14, null, 1], [-24, 38, null, 1], [2, 44, null, 1], [24, 32, null, 1], [22, 12, null, 1], [6, 4, null, 2],
  [-14, 4, null, 0], [-40, 4], [-74, 6], [-108, 22], [-122, 50], [-104, 76],
];
const W = 13.5, PI = Math.PI, TAU = PI * 2;
const UP = 10, THICK = 3;                                         // height of the upper floor, thickness of the slab
const SLAB = { x0: -133, x1: 133, z0: -93, z1: 58, r: 10 };
const RAMP = { x0: -44, x1: -84, z: -75.5, w: 16 };
const DEN = [[-4, 45, 11.6], [-14, 43, 11], [-22, 35, 8.6], [-31, 27.5, 8], [-39, 19.5, 8], [-47, 11, 8]]; // where the short cut lands, and its passage to the road
const TRAP = { x: -31, z: 27.5, ang: -2.4, period: 3.6, snap: 2.7, len: 9, wid: 8 };    // in the middle of that passage
const CAT = { x: 26, period: 6.4, out: 1.5, warn: 1 };
let A = null;

// a hole: x, z, half length, half width, direction of its length; rounded like a superellipse
const inHole = (h, x, z, m = 0) => { const c = Math.cos(h.ang), s = Math.sin(h.ang), u = ((x - h.x) * c + (z - h.z) * s) / (h.a + m), v = (-(x - h.x) * s + (z - h.z) * c) / (h.b + m); return Math.abs(u) ** h.p + Math.abs(v) ** h.p < 1; };
const inSlab = (x, z) => { const cx = (SLAB.x0 + SLAB.x1) / 2, cz = (SLAB.z0 + SLAB.z1) / 2, dx = Math.abs(x - cx) - ((SLAB.x1 - SLAB.x0) / 2 - SLAB.r), dz = Math.abs(z - cz) - ((SLAB.z1 - SLAB.z0) / 2 - SLAB.r); return dx < SLAB.r && dz < SLAB.r && (dx < 0 || dz < 0 || Math.hypot(dx, dz) < SLAB.r); };
// the trap: 0 = set, 1 = snapped shut
const trapAt = (t) => { const u = mod(t, TRAP.period); return u < TRAP.snap ? 0 : u < TRAP.snap + 0.07 ? (u - TRAP.snap) / 0.07 : u < TRAP.snap + 0.4 ? 1 : 1 - ss(TRAP.snap + 0.4, TRAP.period, u); };
// the cat's paw: k = how far it reaches in (0..1), a = where it is in its sweep (-1..1)
const pawAt = (t) => { const u = mod(t, CAT.period) - (CAT.period - CAT.out - CAT.warn); if (u < 0) return { k: 0, a: -1 }; if (u < CAT.warn) return { k: 0.16 * ss(0, 0.3, u), a: -1 }; const v = (u - CAT.warn) / CAT.out; return { k: 0.16 + 0.84 * ss(0, 0.22, v) * (1 - ss(0.72, 1, v)), a: -1 + 2 * ss(0.25, 0.7, v) }; };

const inDen = (c, m = 0) => c.z > 9 && DEN.some(([x, z, q]) => Math.hypot(c.x - x, c.z - z) < q + m);
// Some computer drivers who are behind take the short cut, decided once a lap: the side of the road to pass its hole on.
function shortCut(e) {
  const m = (A.takes ||= new Map()), k = m.get(e) || {}; if (k.lap !== e.lap) m.set(e, { lap: e.lap, yes: !!A.game?.cars.some((o) => o !== e && !o.out && o.progress > e.progress + 6) && Math.random() < 0.3 });
  return m.get(e).yes ? 4.2 : -3.2;
}

export default {
  id: 'cheese',
  name: 'The Big Cheese',
  blurb: 'Two floors in one Emmental: through the tunnel, up the ramp, and mind the holes on the way back.',
  vehicle: 'mouse',
  seed: 419,
  track: { points: TRACK, width: W, startS: 60 },
  bounds: { minX: -146, maxX: 146, minZ: -106, maxZ: 98 },
  fallOffEdges: true,
  floorY: -8,
  offCourse: 12,
  camLift: 1,
  dustColor: 0xffe9a8,
  dust: { normal: { color: 0xffe08a, size: 0.6, life: 0.45, up: 2, grav: 6, alpha: 0.4, grow: 1.4, rate: 0.5 }, sticky: { color: 0xe8a020, size: 0.7, life: 0.4, up: 3, grav: 18, alpha: 0.8, grow: 1, rate: 1 } },
  lighting: {
    sunDir: [-0.45, 1, 0.5], sunColor: 0xfff0d0, sunIntensity: 2.6,
    hemiSky: 0xfff4e0, hemiGround: 0xc99a58, hemiIntensity: 1.0,
    envIntensity: 0.5, exposure: 1.0, background: 0x6a4a34,
  },
  unload() { A = null; },
  noGrid() { return []; },

  async build(K) {
    const { THREE: T, TX, r, track, physics } = K;
    const TM = tmTools(K);
    const { G, P, toy, geoOf } = TM;
    const BL = K.simpleProps ? null : await loadProps('cheese', K.group);
    TM.use(BL);
    const paint = K.plastic(0xffffff, 0.4, { vertexColors: true });
    const N = track.N, lv = track.lv, W2 = W / 2;
    // the point of the track nearest (x, z) on this floor
    const sOn = (x, z, l) => { let b = 0, bd = Infinity; for (let i = 0; i < N; i++) { if (lv[i] !== l) continue; const d = (track.x[i] - x) ** 2 + (track.z[i] - z) ** 2; if (d < bd) { bd = d; b = i; } } return b * track.ds; };

    // ---------------- the holes in the upper floor ----------------
    const holes = [{ kind: 'main', x: 2, z: 3.4, a: 12, b: 9.4, ang: 0.14, p: 3.4 }];
    { const p = track.place(sOn(-15, 41, 1), 4); holes.push({ kind: 'short', x: p.x, z: p.z, a: 8, b: 2.9, ang: p.angle, p: 2.6, side: shortCut }); }
    for (const [x, lat] of [[4, -3.3], [30, 3.3], [56, -3.3]]) { const s = sOn(x, -70, 1), p = track.place(s, lat); holes.push({ kind: 'back', x: p.x, z: p.z, a: 6.2, b: 2.7, ang: p.angle, p: 2.4, side: -Math.sign(lat) * 3.6 }); }
    const open = { kind: 'ramp', x: (RAMP.x0 + RAMP.x1) / 2 + 3, z: RAMP.z, a: (RAMP.x0 - RAMP.x1) / 2 + 3.6, b: RAMP.w / 2 + 0.4, ang: 0, p: 14 };
    const all = [...holes, open], solid = (x, z) => inSlab(x, z) && !(x > RAMP.x1 && inHole(open, x, z)) && !holes.some((h) => inHole(h, x, z));
    physics.levels = [{}, { y: UP, thick: THICK, solid }];
    A = { denS: sOn(-50, 5, 0), holes, solid, haz: [], fade: 0, uMats: [], uObjs: [], track, prevT: null, turning: new Map() };

    // computer drivers keep clear of them; the player is told about the three in a row before the first comes into view
    for (const h of holes) if (h.side) A.haz.push({ s: mod(sOn(h.x, h.z, 1) - h.a - 1, track.length), side: h.side, run: h.a * 2 + 3, lo: -W2, hi: W2, busy: () => false, mark: h.kind === 'back' });
    Object.assign(A.haz.find((h) => h.mark), { warn: 'Holes! Right, left, right', warnBusy: () => true, early: 3 });

    // ---------------- board and table cloth ----------------
    {
      const c = TX.makeCanvas(128), g = c.getContext('2d'); g.fillStyle = '#fbfbf6'; g.fillRect(0, 0, 128, 128); g.fillStyle = 'rgba(70,120,90,0.42)'; g.fillRect(0, 0, 64, 128); g.fillRect(0, 0, 128, 64);
      K.mesh(new T.PlaneGeometry(1400, 1400), K.std({ map: TX.toTexture(c, { repeat: [52, 52] }), roughness: 0.95 }), 0, -8, 0, { rx: -PI / 2, cast: false });
      const oak = TX.woodTextures({ size: 512, seed: 14, planks: 6, base: 0xb98550, dark: 0x7c5028, light: 0xdcb27c, ringFreq: 15, gap: 0.004, roughBase: 0.55 });
      const m = K.std({ map: oak.map, normalMap: oak.normalMap, roughness: 0.6 });
      const b = K.mesh(new K.RoundedBoxGeometry(296, 8, 208, 4, 3.4), m, 0, -4.02, -4, { cast: true }); const uv = b.geometry.attributes.uv, po = b.geometry.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, po.getX(i) / 90, po.getZ(i) / 90);
    }

    // ---------------- cheese: what is hollow on the lower floor (> 0), and the walls along its edge ----------------
    const low = []; for (let i = 0; i < N; i += 2) if (lv[i] !== 1) low.push([track.x[i], track.z[i], W2 + 2.2]);
    low.push([1, 4, 14], ...DEN); // the cavern under the drop, the den of the short cut
    const cxS = (SLAB.x0 + SLAB.x1) / 2, czS = (SLAB.z0 + SLAB.z1) / 2;
    // per square of 6 cm the circles that can be the deepest one somewhere in it (asked half a million times: all of them took seconds)
    const squares = new Map(), around = (x, z) => {
      const i = Math.floor(x / 6), j = Math.floor(z / 6), k = i * 4096 + j; let l = squares.get(k);
      if (!l) { const e = low.map(([a, b, q]) => q - Math.hypot(i * 6 + 3 - a, j * 6 + 3 - b)), least = e.reduce((m, v) => Math.max(m, v), -Infinity) - 6 * Math.SQRT2 - 0.001; squares.set(k, (l = low.filter((_, n) => e[n] >= least))); }
      return l;
    };
    const hollow = (x, z) => {
      const dx = Math.abs(x - cxS) - ((SLAB.x1 - SLAB.x0) / 2 - 1 - SLAB.r), dz = Math.abs(z - czS) - ((SLAB.z1 - SLAB.z0) / 2 - 1 - SLAB.r);
      let f = Math.hypot(Math.max(dx, 0), Math.max(dz, 0)) + Math.min(Math.max(dx, dz), 0) - SLAB.r; // outside the slab
      if (x < RAMP.x1 + 0.4 && z < -58) return f; // the slab goes on behind the ramp's top
      for (const [a, b, q] of around(x, z)) { const e = q - Math.hypot(x - a, z - b); if (e > f) f = e; }
      return f;
    };
    const paths = contour(hollow, SLAB.x0 - 6, SLAB.x1 + 6, SLAB.z0 - 6, SLAB.z1 + 6, 2);
    // cheese: a soft, blotchy ground with eyes, lit from the upper left (as the sun stands here) so that they look sunk in
    const holesTex = (w, h, n, base, deep, seed) => {
      const c = TX.makeCanvas(w, h), g = c.getContext('2d'), q = K.rng(seed), eyes = [];
      const round = (x, y, m, fn) => { for (const ox of [-w, 0, w]) for (const oy of [-h, 0, h]) if (x + ox > -m && x + ox < w + m && y + oy > -m && y + oy < h + m) { g.save(); g.translate(x + ox, y + oy); fn(); g.restore(); } };
      g.fillStyle = base; g.fillRect(0, 0, w, h);
      for (let i = 0; i < 90; i++) { const x = q() * w, y = q() * h, s = w * (0.03 + 0.09 * q()), light = q() < 0.5; round(x, y, s, () => { const gr = g.createRadialGradient(0, 0, 0, 0, 0, s); gr.addColorStop(0, light ? 'rgba(255,236,160,0.20)' : 'rgba(214,146,40,0.16)'); gr.addColorStop(1, light ? 'rgba(255,236,160,0)' : 'rgba(214,146,40,0)'); g.fillStyle = gr; g.fillRect(-s, -s, 2 * s, 2 * s); }); }
      for (let i = 0; i < 900 && eyes.length < n; i++) {
        const s = w * (0.004 + 0.030 * q() * q()), x = q() * w, y = q() * h; if (eyes.some(([a, b, t]) => Math.hypot(Math.min(Math.abs(a - x), w - Math.abs(a - x)), Math.min(Math.abs(b - y), h - Math.abs(b - y))) < s + t + w * 0.012)) continue;
        eyes.push([x, y, s]); const a = q() * PI, k = 0.78 + 0.2 * q();
        round(x, y, s * 1.4, () => {
          g.beginPath(); g.ellipse(s * 0.09, s * 0.09, s * 1.07, s * 1.07 * k, a, 0, TAU); g.fillStyle = 'rgba(255,244,190,0.65)'; g.fill();
          g.beginPath(); g.ellipse(0, 0, s, s * k, a, 0, TAU); g.fillStyle = deep; g.fill(); g.clip();
          const gr = g.createRadialGradient(s * 0.55, s * 0.55, s * 0.1, s * 0.25, s * 0.25, s * 1.45); gr.addColorStop(0, 'rgba(255,222,120,0.95)'); gr.addColorStop(0.5, 'rgba(226,160,50,0.25)'); gr.addColorStop(1, 'rgba(120,66,8,0.60)'); g.fillStyle = gr; g.fillRect(-s * 1.2, -s * 1.2, s * 2.4, s * 2.4);
        });
      }
      const t = TX.toTexture(c, { repeat: [1, 1] }); t.anisotropy = 8; return t;
    };
    const wallMat = K.std({ map: holesTex(1024, 256, 40, '#f7cf6c', '#d99a34', 5), roughness: 0.55, side: T.DoubleSide });
    {
      const pos = [], uv = [], idx = []; const H = UP - THICK + 0.05;
      for (const p of paths) {
        let len = 0; const b0 = pos.length / 3;
        for (let i = 0; i < p.length; i++) { if (i) len += Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1]); for (const y of [-0.05, H]) { pos.push(p[i][0], y, p[i][1]); uv.push(len / 44, y / 11); } if (i) { const a = b0 + i * 2; idx.push(a - 2, a - 1, a, a, a - 1, a + 1); } }
        for (let i = 0; i + 3 < p.length; i += 3) if (!(p[i][0] < RAMP.x1 + 3 && p[i][0] > RAMP.x1 - 3 && Math.abs(p[i][1] - RAMP.z) < 8)) K.onFloor(0, // (not across the top of the ramp)
          () => K.capsule(p[i][0], p[i][1], p[Math.min(p.length - 1, i + 3)][0], p[Math.min(p.length - 1, i + 3)][1], 0.6, 13, { mat: 'soft' }));
      }
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
      K.mesh(g, wallMat, 0, 0, 0, { cast: false });
      // the cut through the cheese under the slab, seen while the upper floor is faded
      const sc = 4, w = (SLAB.x1 - SLAB.x0) * sc, h = (SLAB.z1 - SLAB.z0) * sc, c = TX.makeCanvas(w, h), q = c.getContext('2d'), im = q.createImageData(w / 2, h / 2);
      for (let y = 0; y < h / 2; y++) for (let x = 0; x < w / 2; x++) { const f = hollow(SLAB.x0 + (x + 0.5) * 2 / sc, SLAB.z0 + (y + 0.5) * 2 / sc), o = (y * (w / 2) + x) * 4, rim = clamp(-f / 2.4, 0, 1); im.data[o] = 236 + 12 * rim; im.data[o + 1] = 176 + 34 * rim; im.data[o + 2] = 70 + 40 * rim; im.data[o + 3] = clamp(128 - f * 200, 0, 255); }
      const s = TX.makeCanvas(w / 2, h / 2); s.getContext('2d').putImageData(im, 0, 0); q.drawImage(s, 0, 0, w, h);
      A.cap = K.mesh(new T.PlaneGeometry(SLAB.x1 - SLAB.x0, SLAB.z1 - SLAB.z0), K.std({ map: TX.toTexture(c, { wrap: false }), alphaTest: 0.5, roughness: 0.7 }), cxS, H, czS, { rx: -PI / 2, cast: false });
    }

    // ---------------- roads: blue paper below, red paper on top ----------------
    const deli = (col) => { const c = TX.makeCanvas(256, 128), g = c.getContext('2d'); g.fillStyle = '#fdfaf2'; g.fillRect(0, 0, 256, 128); g.fillStyle = col; for (const x0 of [0, 208]) for (let y = 0; y < 8; y++) for (let x = 0; x < 3; x++) { g.globalAlpha = (x + y) % 2 ? 0.35 : 0.95; g.fillRect(x0 + x * 16, y * 16, 16, 16); } g.globalAlpha = 0.16; for (let i = 0; i < 4; i++) { g.beginPath(); g.ellipse(128, i * 32 + 16, 13, 8, 0, 0, TAU); g.fill(); } g.globalAlpha = 1; return TX.toTexture(c, { repeat: [1, 1] }); };
    const strip = (keep, o0, o1, yAt, mat, vs = 12) => {
      const pos = [], uv = [], idx = []; let run = false;
      for (let k = 0; k <= N; k++) { const i = k % N; if (!keep(i)) { run = false; continue; } const nx = -track.tz[i], nz = track.tx[i], y = yAt(i), n = pos.length / 3; for (const [o, u] of [[o0, 0], [o1, 1]]) { const x = track.x[i] + nx * o, z = track.z[i] + nz * o; pos.push(x, y, z); uv.push(u, k * track.ds / vs); } if (run) idx.push(n - 2, n - 1, n, n - 1, n + 1, n); run = true; }
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals();
      return K.mesh(g, mat, 0, 0, 0, { cast: false });
    };
    K.onFloor(0, () => K.ramp((RAMP.x0 + RAMP.x1) / 2, RAMP.z, PI, RAMP.x0 - RAMP.x1, RAMP.w, UP, 0));
    const rampY = (x) => clamp((RAMP.x0 - x) / (RAMP.x0 - RAMP.x1), 0, 1) * UP;
    strip((i) => lv[i] === 0 || (lv[i] === 2 && track.x[i] < 0), -W2, W2, (i) => (track.x[i] < -40 && track.z[i] < -60 ? rampY(track.x[i]) : 0) + 0.07, K.std({ map: deli('#2f6fc4'), roughness: 0.9 }));
    toy([P(TM.wedge(RAMP.x0 - RAMP.x1, UP, 0.02, RAMP.w), 0xf2c04a, 0, 0, 0)], K.std({ vertexColors: true, roughness: 0.6 }), (RAMP.x0 + RAMP.x1) / 2, 0, RAMP.z, PI, { cast: false });

    // ---------------- the upper floor ----------------
    // its materials can fade (animate); what stands on it belongs to group U
    const see = (m) => { m.transparent = true; A.uMats.push(m); return m; };
    const U = new T.Group(); K.add(U); A.U = U;
    {
      const sh = new T.Shape(), S = SLAB, q = S.r; sh.moveTo(S.x0 + q, S.z0); sh.lineTo(S.x1 - q, S.z0); sh.absarc(S.x1 - q, S.z0 + q, q, -PI / 2, 0); sh.lineTo(S.x1, S.z1 - q); sh.absarc(S.x1 - q, S.z1 - q, q, 0, PI / 2); sh.lineTo(S.x0 + q, S.z1); sh.absarc(S.x0 + q, S.z1 - q, q, PI / 2, PI); sh.lineTo(S.x0, S.z0 + q); sh.absarc(S.x0 + q, S.z0 + q, q, PI, PI * 1.5);
      const ring = (h, k = 0, n = 44) => Array.from({ length: n }, (_, i) => { const a = (i / n) * TAU, c = Math.cos(a), s = Math.sin(a), u = (h.a + k) * Math.sign(c) * Math.abs(c) ** (2 / h.p), v = (h.b + k) * Math.sign(s) * Math.abs(s) ** (2 / h.p); return [h.x + u * Math.cos(h.ang) - v * Math.sin(h.ang), h.z + u * Math.sin(h.ang) + v * Math.cos(h.ang)]; });
      for (const h of all) { const p = new T.Path(); ring(h, 0.35).forEach(([x, z], i) => (i ? p.lineTo(x, z) : p.moveTo(x, z))); p.closePath(); sh.holes.push(p); }
      const g = new T.ExtrudeGeometry(sh, { depth: THICK - 0.7, bevelEnabled: true, bevelSize: 0.35, bevelThickness: 0.35, bevelSegments: 2, curveSegments: 10 }); g.rotateX(PI / 2);
      const uv = g.attributes.uv, po = g.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, po.getX(i) / 70, (po.getZ(i) + po.getY(i)) / 70);
      A.slab = K.mesh(g, see(K.phys({ map: holesTex(1024, 1024, 62, '#f3c556', '#d49430', 11), roughness: 0.42, clearcoat: 0.35, clearcoatRoughness: 0.4 })), 0, UP - 0.35, 0, { cast: true });
      // the road, left open over the holes
      const f = (n) => n.toFixed(3), cond = holes.map((h) => `(pow(abs(dot(p - vec2(${f(h.x)}, ${f(h.z)}), vec2(${f(Math.cos(h.ang))}, ${f(Math.sin(h.ang))}))) / ${f(h.a + 0.3)}, ${f(h.p)}) + pow(abs(dot(p - vec2(${f(h.x)}, ${f(h.z)}), vec2(${f(-Math.sin(h.ang))}, ${f(Math.cos(h.ang))}))) / ${f(h.b + 0.3)}, ${f(h.p)}) < 1.0)`).join(' || ');
      TM.cutAway(strip((i) => lv[i] === 1 || (lv[i] === 2 && track.x[i] > 0) || (track.x[i] < RAMP.x1 + 0.5 && track.z[i] < -60), -W2, W2, () => UP + 0.06, see(K.std({ map: deli('#d8402f'), roughness: 0.9 }))), cond, 'cheese-road');
      // a toasted rim round the big drop, a green one round the short cut
      const pos = [], idx = [], cl = [], col = new T.Color();
      for (const h of holes) if (h.kind !== 'back') { const a = ring(h, 0.25), b = ring(h, 1.7), n0 = pos.length / 3, c = h.kind === 'short' ? 0x2f9a4a : 0xc8641c; a.forEach((q1, i) => { pos.push(q1[0], UP + 0.09, q1[1], b[i][0], UP + 0.09, b[i][1]); for (let k = 0; k < 2; k++) { col.set(c); cl.push(col.r, col.g, col.b, k ? 0 : 0.95); } const j = n0 + i * 2, k = n0 + ((i + 1) % a.length) * 2; idx.push(j, k, j + 1, j + 1, k, k + 1); }); }
      const rg = new T.BufferGeometry(); rg.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); rg.setAttribute('color', new T.Float32BufferAttribute(cl, 4)); rg.setIndex(idx); rg.computeVertexNormals();
      const rm = K.mesh(rg, see(new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.8, side: T.DoubleSide, depthWrite: false })), 0, 0, 0, { cast: false }); rm.renderOrder = 1;
      // the three that throw a car back: pitch dark inside (the white road of the tunnel below looked like the road up here) and
      // a black and yellow edge
      {
        const pos = [], cl = [], tri = (l, c) => { col.set(c); for (const [x, y, z] of l) { pos.push(x, y, z); cl.push(col.r, col.g, col.b); } }, y = UP + 0.1, d = UP - THICK + 0.05;
        for (const h of holes) if (h.kind === 'back') {
          const a = ring(h, 0.3, 48), b = ring(h, 1.6, 48), n = a.length;
          for (let i = 0; i < n; i++) { const j = (i + 1) % n, c = i % 4 < 2 ? 0xffc414 : 0x17120e; tri([[a[i][0], y, a[i][1]], [a[j][0], y, a[j][1]], [b[i][0], y, b[i][1]], [b[i][0], y, b[i][1]], [a[j][0], y, a[j][1]], [b[j][0], y, b[j][1]]], c); tri([[h.x, d, h.z], [a[j][0], d, a[j][1]], [a[i][0], d, a[i][1]]], 0x1a0d04); }
        }
        const g3 = new T.BufferGeometry(); g3.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g3.setAttribute('color', new T.Float32BufferAttribute(cl, 3)); g3.setAttribute('normal', new T.Float32BufferAttribute(pos.map((_, i) => (i % 3 === 1 ? 1 : 0)), 3));
        K.mesh(g3, see(new T.MeshStandardMaterial({ vertexColors: true, roughness: 0.9, side: T.DoubleSide })), 0, 0, 0, { cast: false }).renderOrder = 1;
      }
    }
    const upMat = see(K.plastic(0xffffff, 0.45, { vertexColors: true }));
    const upProp = BL && see(BL.mat.clone()); // the models up there fade with the floor, so they have a material of their own
    const onTop = (parts, x, z, a = 0, model = null, color = null) => {
      if (!BL) return toy(parts, upMat, x, UP, z, a, { parent: U });
      const m = color == null ? BL.mesh(model, upProp) : BL.one(model, color, upProp);
      m.position.set(x, UP, z); m.rotation.y = -a; U.add(m); return m;
    };
    K.onFloor(1, () => {
      // the rind: a rim all round, and beside the ramp's opening
      const Z = SLAB, m = 1.6, pts = [[Z.x0 + m, Z.z0 + 9], [Z.x0 + 9, Z.z0 + m], [Z.x1 - 9, Z.z0 + m], [Z.x1 - m, Z.z0 + 9], [Z.x1 - m, Z.z1 - 9], [Z.x1 - 9, Z.z1 - m], [Z.x0 + 9, Z.z1 - m], [Z.x0 + m, Z.z1 - 9]], parts = [];
      const bar = (a, b, q, c) => { const l = Math.hypot(b[0] - a[0], b[1] - a[1]); parts.push(P(G.cap(q, l, 8), c, (a[0] + b[0]) / 2, 0.5, (a[1] + b[1]) / 2, { rz: PI / 2, ry: -Math.atan2(b[1] - a[1], b[0] - a[0]), order: 'YXZ' })); K.capsule(a[0], a[1], b[0], b[1], q, UP + 4, { mat: 'soft' }); };
      pts.forEach((p, i) => bar(p, pts[(i + 1) % pts.length], 1.5, 0xe2a838));
      const e = RAMP.x1 + 1, f = RAMP.x0 + 8.5, zb = RAMP.w / 2 + 2; bar([e, RAMP.z - zb], [f, RAMP.z - zb], 0.9, 0xe2a838); bar([f, RAMP.z - zb], [f, RAMP.z + zb], 0.9, 0xe2a838); bar([f, RAMP.z + zb], [e, RAMP.z + zb], 0.9, 0xe2a838);
      onTop(parts, 0, 0, 0, 'rind');
      // things on top: party sticks with flags, olives, grapes, a cracker as a chicane, honey on the road
      const flag = (x, z, c) => { if (!K.offRoad(x, z, 2) || !solid(x, z)) return; onTop([P(G.cyl(0.35, 0.35, 15, 8), 0xe8d6a8, 0, 7, 0), P(G.box(6, 4, 0.2), c, 3, 12, 0), P(G.sph(0.8, 10), c, 0, 14.6, 0)], x, z, 0.3, 'flag', c); K.circle(x, z, 1, UP + 12, { mat: 'wood' }); };
      for (const [x, z, c] of [[-70, -58, 0xd8402f], [30, -44, 0x2f8a4a], [-90, 10, 0x2f6fc4], [100, -30, 0xf0a020], [48, 16, 0xd8402f], [-6, 20, 0x2f8a4a], [100, 30, 0x2f6fc4], [-60, 40, 0xf0a020]]) flag(x, z, c);
      const olive = (x, z, s = 1) => { if (!K.offRoad(x, z, 3) || !solid(x, z)) return; onTop([P(G.sph(3 * s, 18), 0x7f9a3a, 0, 1.6 * s, 0, { sx: 1.25 }), P(G.cyl(0.9 * s, 0.9 * s, 1, 12), 0xd8322a, 3.5 * s, 1.7 * s, 0, { rz: PI / 2 })], x, z, x, 'olive'); K.circle(x, z, 3.3 * s, UP + 4, { mat: 'soft' }); };
      for (const [x, z] of [[-96, -46], [-104, -8], [26, -56], [62, 2], [-6, -8], [60, 40], [110, -70], [-120, 40], [8, 22], [104, 6]]) olive(x, z);
      for (const [gx, gz] of [[-100, 34], [112, -52], [60, 30]]) { const l = []; for (let i = 0; i < 9; i++) l.push(P(G.sph(2.3, 14), i % 2 ? 0x6a3a7a : 0x7d4a8f, (i % 3) * 3.6 - 3.6 + r(), 2 + (i % 4 === 0 ? 2.6 : 0), Math.floor(i / 3) * 3.4 - 3.4 + r())); l.push(P(G.cyl(0.3, 0.4, 7, 6), 0x6a7a3a, 0, 6, 0, { rz: 0.8 })); onTop(l, gx, gz, 0, 'grapes'); K.circle(gx, gz, 6, UP + 5, { mat: 'soft' }); }
      const hs = sOn(-90, -24, 1), hp = track.place(hs, 2.6), sp = K.spill(hp.x, hp.z, 4, see(K.liquid(0xf0a020, { opacity: 0.92 })), { stretch: 1.7, angle: hp.angle, y: UP + 0.1, thick: 0.25 }); K.surface('sticky', { poly: sp.poly, liquid: 'honey' });
      A.haz.push({ s: hs, side: -3.4, run: 8, lo: 0, hi: W2, busy: () => false });
    });

    // ---------------- the mousetrap: on the lower road, where the short cut comes down ----------------
    {
      const p = TRAP.at = { x: TRAP.x, z: TRAP.z, angle: TRAP.ang };
      const base = toy([P(G.rbox(TRAP.len + 3, 0.5, TRAP.wid, 0.2), 0xd8a868, 0, 0.15, 0), P(G.box(2.4, 0.3, 3), 0xd8322a, 2.6, 0.5, 0), P(G.cyl(0.5, 0.5, TRAP.wid - 1, 10), 0xb8c0c6, 0, 0.7, 0, { rx: PI / 2 }), P(G.rbox(1.8, 1.1, 1.8, 0.3), 0xffd24a, 2.6, 1.1, 0)], paint, p.x, 0.06, p.z, p.angle, { model: 'trap' });
      const bar = BL ? BL.mesh('trapbar') : new T.Mesh(geoOf([P(G.cyl(0.28, 0.28, TRAP.wid - 1.2, 8), 0xdfe6ea, 5, 0, 0, { rx: PI / 2 }), ...[-1, 1].map((q) => P(G.cyl(0.28, 0.28, 5, 8), 0xdfe6ea, 2.5, 0, q * (TRAP.wid - 1.4) / 2, { rz: PI / 2 }))]), K.metal(0xdfe6ea, 0.25)); bar.castShadow = true; bar.position.y = 0.8; base.add(bar); A.bar = bar;
      // melted cheese where the short cut lands: it costs some of what it gains
      { const sp = K.spill(-8, 44, 7.6, K.liquid(0xffc63a), { stretch: 1.25, angle: 0.25, y: 0.1, thick: 0.25 }); K.onFloor(0, () => K.surface('sticky', { poly: sp.poly, liquid: 'honey' })); }
      // green paper shows the way out of the den
      const gm = K.std({ map: deli('#3a9a4a'), roughness: 0.9 }), pts = [...DEN.map(([x, z]) => [x, z]), [-53, 5]], cv = new T.CatmullRomCurve3(pts.map(([x, z]) => new T.Vector3(x, 0.05, z))), pos = [], uv = [], idx = [];
      for (let i = 0; i <= 40; i++) { const q = cv.getPointAt(i / 40), t = cv.getTangentAt(i / 40); for (const sd of [-1, 1]) { pos.push(q.x - t.z * sd * 5, 0.05, q.z + t.x * sd * 5); uv.push(sd < 0 ? 0 : 1, i * 0.14); } if (i) { const n = i * 2; idx.push(n - 2, n - 1, n, n - 1, n + 1, n); } }
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); g.setIndex(idx); g.computeVertexNormals(); K.mesh(g, gm, 0, 0, 0, { cast: false });
    }

    // ---------------- a cat reaches through a hole in the back wall into the tunnel ----------------
    {
      const s = sOn(CAT.x, -76, 0), p = track.at(s); CAT.z = p.z; CAT.zIn = p.z - W2 - 2.4;
      const paw = new T.Group(), fur = 0xe08a3a, dark = 0xb8601e, pale = 0xfff2dc;
      paw.add(BL ? BL.mesh('paw') : new T.Mesh(geoOf([P(G.cyl(2.3, 3, 26, 18), fur, 0, 0, -14.5, { rx: PI / 2 }), ...[0, 1, 2, 3].map((i) => P(G.cyl(2.46 + i * 0.13, 2.52 + i * 0.13, 1.1, 18), dark, 0, 0, -6 - i * 4.4, { rx: PI / 2 })), P(G.sph(2.9, 18), pale, 0, -0.1, 0, { sy: 0.85 }), ...[-1.5, -0.5, 0.5, 1.5].map((i) => P(G.sph(1.15, 12), pale, i * 1.25, -0.2, 2.3 - Math.abs(i) * 0.4)), ...[-1.5, -0.5, 0.5, 1.5].map((i) => P(G.cone(0.22, 1, 6), 0xffffff, i * 1.25, -0.5, 3.7 - Math.abs(i) * 0.4, { rx: PI / 2 }))]), paint)); paw.children[0].castShadow = true; K.add(paw); A.paw = paw;
      const tip = (t) => { const q = pawAt(t); return [CAT.x + q.a * 5, CAT.zIn - 4 + q.k * 13]; }; A.pawTip = tip;
      K.onFloor(0, () => K.mover({ type: 'capsule', r: 2.4, h: 5, mat: 'soft' }, (t) => { const q = tip(t); return { x1: q[0], z1: q[1], x2: q[0], z2: q[1] - 24 }; }));
      A.haz.push({ name: 'cat', s, lo: -1, hi: W2, busy: (t) => pawAt(t).k > 0.1 }); // (westbound: the back wall is on the right)
      K.mesh(G.cyl(5.4, 5.4, 1, 24), K.std({ color: 0x5a3a14, roughness: 1 }), CAT.x, 2.6, SLAB.z0 + 0.6, { rx: PI / 2, cast: false });
    }

    // ---------------- round the board ----------------
    {
      // crackers, a knife, a glass, walnuts and grapes on the board in front
      const cracker = (x, z, a) => { const l = [P(G.rbox(13, 1.2, 13, 0.5), 0xe0b066, 0, 0.6, 0)]; for (let i = 0; i < 9; i++) l.push(P(G.cyl(0.35, 0.35, 0.1, 8), 0x9a6a2a, (i % 3) * 3.6 - 3.6, 1.22, Math.floor(i / 3) * 3.6 - 3.6)); toy(l, paint, x, 0, z, a, { model: 'cracker' }); K.box(x, z, 6.5, 6.5, a, 1.4, { mat: 'wood' }); };
      cracker(-20, 66, 0.2); cracker(-6, 67, -0.3); cracker(50, 67, 0.1);
      toy([P(G.box(46, 0.5, 6), 0xe3e8ea, 10, 0.4, 0), P(G.rbox(20, 2.2, 4, 1), 0x3a2418, -22, 1.1, 0)], paint, 0, 0, 93.6, 0.02, { model: 'knife' });
      const small = (x, z, R, geo, c, m = 0.4) => { const g = new T.Group(); g.add(BL ? BL.mesh('grape') : new T.Mesh(geo, K.plastic(c, 0.4))); g.rotation.y = x; K.add(g); physics.addDynamic({ x, z, r: R, m, h: R * 2, mesh: g, friction: 16, baseY: 0, slide: true, spin: 0.2, mat: 'soft', keepScale: true }); };
      for (const [x, z] of [[-40, 79], [22, 86], [70, 75], [96, 74], [-90, 86]]) small(x, z, 1.7, G.sph(1.7, 14).translate(0, 1.7, 0), 0x7d4a8f);
      for (const [x, z] of [[126, 70], [-134, 80], [134, 84]]) { toy([P(G.sph(3.6, 14), 0xa8743c, 0, 3, 0, { sy: 0.9 }), P(G.tor(3.5, 0.3, TAU, 20), 0x7a4e22, 0, 3, 0)], paint, x, 0, z, x, { model: 'walnut' }); K.circle(x, z, 3.6, 6, { mat: 'wood' }); }
      K.mesh(K.lathe([[0, 0], [12, 0], [12.4, 0.8], [2, 2], [1.4, 4], [1.4, 26], [6, 30], [13, 38], [14, 48], [12, 58]], 40), K.glass(0xffffff, 0.25), 176, -8, 40); K.mesh(K.lathe([[0, 30], [6, 31], [12.6, 38], [13.4, 46], [0, 46]], 40), K.liquid(0x7a1430, { transparent: true, opacity: 0.85 }), 176, -8, 40);
    }
    // the rest of the supper, on the board's edge and on the cloth beside it
    if (BL) {
      for (const [n, x, y, z, ry] of [['camembert', -182, -8, 24, 0.5], ['pear', -176, -8, -58, 0.8], ['baguette', -62, -8, 118, 0.12], ['salami', 62, -8, 117, 0.2], ['pear', 116, -8, 116, 2.2], ['salami', 176, -8, -46, 1.2],
        ['cube', 142, 0, -22, 0.4], ['cube', 143, 0, -62, 1.1], ['cube', -142, 0, -24, 0.7], ['cube', -141, 0, 30, 0.2], ['cube', 142, 0, 14, 0.9]]) BL.place(n, x, y, z, { ry });
    }
    TM.startLine(60, 0.12);
    void N;
  },

  aiHazards() { return A ? A.haz : null; },
  // through a gap in the upper floor and on from further round the lap: only by the short cut's hole, or by the big drop from the
  // road that leads there (straight across to it from the start of the spiral would skip a sixth of the lap)
  mayDrop(e, s) {
    if (!A) return true;
    const L = A.track.length, on = mod(s - e.trackS, L), h = A.holes.find((q) => q.kind === 'short');
    return on > L / 2 || on < 60 || inHole(h, e.car.x, e.car.z, 4);
  },
  offRoadS(c) { return A && c.level === 0 && inDen(c, c.airborne ? 5 : 1) ? A.denS : null; },
  // the way out of the den, past the trap while it is set
  aiAim(e) {
    const c = e.car; if (!A || c.level !== 0 || c.z < 11 || c.z > 58) return undefined;
    let i = -1, bd = Infinity; DEN.forEach(([x, z, q], k) => { const d = Math.hypot(c.x - x, c.z - z); if (d < q && d < bd) { bd = d; i = k; } });
    if (i < 0) return undefined;
    const [x, z] = DEN[Math.min(DEN.length - 1, i + 1)], near = Math.hypot(c.x - TRAP.x, c.z - TRAP.z), u = mod(A.prevT ?? 0, TRAP.period);
    return i >= DEN.length - 1 ? { x: -62, z: 5, v: 40 } : { x, z, v: near < 16 && near > 6 && c.z > TRAP.z && u > TRAP.snap - 0.35 && u < TRAP.snap + 0.1 ? 4 : 40 };
  },

  tick(dt, time, game) {
    if (!A) return;
    const P = game.physics, live = game.state !== 'attract'; A.game = game;
    // a car that has dropped turns to face the road before it lands
    for (const e of game.cars) {
      const c = e.car;
      if (c.state !== 'drive' || c.level !== 0) { A.turning.delete(c); if (c.level === 1) (A.was ||= new WeakSet()).add(c); else A.was?.delete(c); continue; }
      if (A.was?.has(c)) { A.was.delete(c); A.turning.set(c, 0); }
      if (!A.turning.has(c)) continue;
      // (in the den: towards its passage, with most of its speed gone)
      const den = Math.hypot(c.x - DEN[0][0], c.z - DEN[0][1]) < DEN[0][2] + 6, to = den ? Math.atan2(TRAP.z - c.z, TRAP.x - c.x) : game.track.at(c.trackS + 4).angle;
      const p = { angle: to }, d = wrapAngle(p.angle - c.angle), k = 1 - Math.exp(-9 * dt), v = Math.hypot(c.vx, c.vz), h = Math.atan2(c.vz, c.vx);
      c.angle = wrapAngle(c.angle + d * k); c.w *= Math.exp(-6 * dt);
      if (c.y < 3 || !c.airborne) { const h2 = h + wrapAngle(p.angle - h) * k * 1.3, v2 = v * Math.exp(-(den ? 7 : 0.5) * dt); c.vx = Math.cos(h2) * v2; c.vz = Math.sin(h2) * v2; }
      if (!c.airborne) { const t = A.turning.get(c) + dt; if (t > 0.35) A.turning.delete(c); else A.turning.set(c, t); }
    }
    // the trap snaps
    const u = mod(time, TRAP.period), pu = A.prevT == null ? u : mod(A.prevT, TRAP.period), T0 = TRAP.at;
    if (pu < TRAP.snap + 0.05 && u >= TRAP.snap + 0.05) {
      if (live) game.sound?.cue?.('trap', { x: T0.x, z: T0.z, game });
      for (const e of game.cars) {
        const c = e.car; if (c.state !== 'drive' || c.level || c.y > 2) continue;
        const dx = c.x - T0.x, dz = c.z - T0.z, a = Math.cos(T0.angle), b = Math.sin(T0.angle);
        if (Math.abs(dx * a + dz * b) > TRAP.len / 2 + 1 || Math.abs(-dx * b + dz * a) > TRAP.wid / 2 + 0.6) continue;
        c.vy = 21; c.airborne = true; c.y += 0.5; c.vx *= 0.35; c.vz *= 0.35; c.w += (c.index % 2 ? 1 : -1) * 6; c.stun = Math.max(c.stun, 0.5);
        if (live) { game.addShake?.(e.human ? 0.9 : 0.3); if (e.human) game.rumble?.(e, 0.8, 220); }
      }
    }
    { const v = mod(time, CAT.period), w = CAT.period - CAT.out - CAT.warn; if (live && A.prevT != null && mod(A.prevT, CAT.period) < w && v >= w && game.onScreen(CAT.x, 0, CAT.zIn, 0.4)) game.sound?.cue?.('meow', { x: CAT.x, z: CAT.zIn, game }); }
    A.prevT = time;
  },

  animate(time, dt, game) {
    if (!A) return;
    A.bar.rotation.z = PI * (1 - trapAt(time)) - (mod(time, TRAP.period) > TRAP.snap - 0.5 && trapAt(time) === 0 ? 0.12 * Math.abs(Math.sin(time * 40)) : 0);
    const q = A.pawTip(time), k = pawAt(time); A.paw.position.set(q[0], 2.5, q[1]); A.paw.rotation.y = -k.a * 0.12; A.paw.visible = k.k > 0.01;
    // the upper floor turns to glass while the car in view is under it
    let best = null, bd = Infinity;
    for (const e of game.cars) { if (e.out || (game.state !== 'attract' && !e.human && game.cars.some((o) => o.human && !o.finished && !o.out))) continue; const d = Math.hypot(e.car.x - game.camX, e.car.z - game.camZ); if (d < bd) { bd = d; best = e.car; } }
    const under = best && best.level === 0 && best.y < UP - 3 && (inSlab(best.x, best.z + 3) || inSlab(best.x + best.vx * 0.4, best.z + best.vz * 0.4 + 3)) ? 1 : 0; // (clear before the car drives in)
    A.fade += (under - A.fade) * (1 - Math.exp(-7 * Math.min(0.1, dt || 0.016)));
    const op = 1 - 0.86 * A.fade; for (const m of A.uMats) { m.opacity = m === A.slab.material ? 1 - 0.99 * A.fade : 1 - 0.972 * A.fade; m.depthWrite = op > 0.9; }
    A.U.visible = op > 0.3;
  },
};

// Lines along which f(x, z) = 0 (marching squares, joined up), as lists of [x, z] about `step` apart.
function contour(f, x0, x1, z0, z1, step) {
  const nx = Math.round((x1 - x0) / step), nz = Math.round((z1 - z0) / step), v = new Float32Array((nx + 1) * (nz + 1)), next = new Map(), key = (p) => `${Math.round(p[0] * 50)},${Math.round(p[1] * 50)}`;
  for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) v[j * (nx + 1) + i] = f(x0 + i * step, z0 + j * step) || 1e-6;
  const cut = (i, j, a, b, i2, j2) => { const t = a / (a - b); return [x0 + (i + (i2 - i) * t) * step, z0 + (j + (j2 - j) * t) * step]; };
  for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) {
    const a = v[j * (nx + 1) + i], b = v[j * (nx + 1) + i + 1], c = v[(j + 1) * (nx + 1) + i + 1], d = v[(j + 1) * (nx + 1) + i];
    const E = []; // crossings in order round the cell, with the sign after each
    if (a > 0 !== b > 0) E.push([cut(i, j, a, b, i + 1, j), b > 0]);
    if (b > 0 !== c > 0) E.push([cut(i + 1, j, b, c, i + 1, j + 1), c > 0]);
    if (c > 0 !== d > 0) E.push([cut(i + 1, j + 1, c, d, i, j + 1), d > 0]);
    if (d > 0 !== a > 0) E.push([cut(i, j + 1, d, a, i, j), a > 0]);
    for (let k = 0; k < E.length; k++) if (E[k][1]) { const p = E[k][0], q = E[(k + 1) % E.length][0]; next.set(key(p), [p, q]); } // from where it gets hollow to where that ends
  }
  const out = [];
  while (next.size) { const [k0, [p0]] = next.entries().next().value, line = [p0]; let k = k0; while (next.has(k)) { const q = next.get(k)[1]; next.delete(k); line.push(q); k = key(q); } if (line.length > 3) out.push(line); }
  return out;
}
