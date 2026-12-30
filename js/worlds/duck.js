// World: Duck Triathlon (Topsy-Turvy Cup, table 3 of 4). One lap by road, water and air: rubber ducks with wheels race over a
// kitchen worktop, swim across the full sink (paddles: slower, drifting), climb a chopping board to the windowsill, take off from
// a cookbook and glide back over their own swimming lane. Whoever flies badly comes down in the water and swims the
// rest. The tap drips: every drop throws a ring wave. Steam from the kettle lifts, rings of soap bubbles push.
import { loadProps } from '../props.js';
import { tmTools, fired, mod, ss, clamp } from './timemachine-kit.js';

const TRACK = [
  [-60, 82], [0, 84], [60, 82], [110, 74], [136, 46], [124, 14], [92, 4],
  [62, 2], [36, -16], [10, -18], [-10, 2], [-32, 12], [-56, 0],
  [-82, -6], [-112, -6], [-135, -20], [-134, -56], [-104, -80], [-50, -82], [-4, -81],
  [36, -74, 24], [56, -50, 28], [50, -18, 30], [26, 12, 30], [-10, 32, 28], [-54, 38, 22],
  [-100, 34], [-134, 42], [-140, 62], [-118, 80],
];
const W = 15, PI = Math.PI, TAU = PI * 2;
const SINK = { x0: -64, x1: 88, z0: -40, z1: 40, r: 14 };
const SILL = 12;                                  // height of the windowsill
const BOARD = { x0: -72, x1: -111.5, z: -6, w: 21 }; // the chopping board up to it
const JUMP = { x: 9, z: -80, len: 10, h: 2.4 };
const TAP = { x: 12, z: -15, period: 5.4, warn: 1.1, reach: 19, push: 30 };
const WINGS = { speed: 49, ease: 0.9, grip: 4, turn: 2.0, sink: 4.3, bank: 0.55, settle: 3 };
const STEAM = [{ x: 57, z: -46, r: 9, up: 9 }, { x: 22, z: 16, r: 7, up: 6 }];
const RINGS = [[44, -66], [47, -8], [6, 26], [-24, 34]];
// the rainbow: the road in the air, from a runway on the sill to the landing. Height above the worktop at points after the take-off
const BOW = { w: 17, run: 62, y: [[0, 14.5], [22, 15.4], [40, 15.2], [64, 12.8], [88, 9.8], [138, 5.6], [188, 2.2], [214, 0.5]] };
const bowY = (d) => { const Y = BOW.y; for (let i = 1; i < Y.length; i++) if (d <= Y[i][0]) { const [a, p] = Y[i - 1], [b, q] = Y[i], k = Math.max(0, (d - a) / (b - a)); return p + (q - p) * k; } return Y[Y.length - 1][1]; };
let A = null;

// inside the sink (rounded corners), m units in from the rim
const inSink = (x, z, m = 0) => {
  const cx = (SINK.x0 + SINK.x1) / 2, cz = (SINK.z0 + SINK.z1) / 2, hw = (SINK.x1 - SINK.x0) / 2 - m, hd = (SINK.z1 - SINK.z0) / 2 - m;
  const dx = Math.abs(x - cx) - (hw - SINK.r), dz = Math.abs(z - cz) - (hd - SINK.r);
  return dx < SINK.r && dz < SINK.r && (dx < 0 || dz < 0 || Math.hypot(dx, dz) < SINK.r);
};
// a car's three sets of numbers: wheels, paddles, wings
const sets = new WeakMap();
function gear(c) {
  let g = sets.get(c);
  if (!g) {
    const s = c.spec;
    sets.set(c, (g = { road: s, water: { ...s, boat: true, maxSpeed: s.maxSpeed * 0.9, accel: 56, brake: 90, turnRate: 3.2, latGrip: 68, drag: 0.5, rolling: 14, yawFollow: 0.5 }, air: { ...s, glide: WINGS, latGrip: 210, turnRate: 2.3 } }));
  }
  return g;
}

export default {
  id: 'duck',
  name: 'Duck Triathlon',
  blurb: 'One lap by road, water and air: drive the worktop, swim the sink, glide off the windowsill.',
  vehicle: 'duck',
  seed: 331,
  track: { points: TRACK, width: W, startS: 60 },
  bounds: { minX: -158, maxX: 160, minZ: -99, maxZ: 98 },
  fallOffEdges: true,
  floorY: -70,
  offCourse: 13,
  camLift: 0.75,
  lostInAir: 'Lost the rainbow!',
  wake: { color: 0xffffff },
  dustColor: 0xeafaff,
  dust: { normal: { color: 0xe9f3f7, size: 0.5, life: 0.35, up: 2, grav: 8, alpha: 0.35, grow: 1.4, rate: 0.35 } },
  lighting: {
    sunDir: [0.5, 1, -0.7], sunColor: 0xfff2d6, sunIntensity: 2.7,
    hemiSky: 0xcfe6ff, hemiGround: 0xb79a78, hemiIntensity: 0.7,
    envIntensity: 0.5, exposure: 0.98, background: 0x8c7a66,
  },
  unload() { A = null; },
  noGrid() { return A ? [[A.wet0 - 10, A.land + 20]] : []; },

  async build(K) {
    const { THREE: T, TX, r, track, physics } = K;
    const TM = tmTools(K);
    const { G, P, toy, wedge, sAt } = TM;
    const BL = K.simpleProps ? null : await loadProps('duck', K.group);
    TM.use(BL);
    A = { prevT: null, haz: [], uT: { value: 0 }, waves: [], wet0: sAt(88, 4), dry: sAt(-66, -4), jump: sAt(14, -80), land: sAt(-64, 38), L: track.length, bob: [], ringT: [] };
    const paint = K.plastic(0xffffff, 0.35, { vertexColors: true });
    const S = SINK, cx = (S.x0 + S.x1) / 2, cz = (S.z0 + S.z1) / 2;
    const sinkShape = (grow, path = new T.Shape()) => {
      const x0 = S.x0 - grow, x1 = S.x1 + grow, z0 = S.z0 - grow, z1 = S.z1 + grow, q = S.r + grow;
      path.moveTo(x0 + q, z0); path.lineTo(x1 - q, z0); path.absarc(x1 - q, z0 + q, q, -PI / 2, 0); path.lineTo(x1, z1 - q); path.absarc(x1 - q, z1 - q, q, 0, PI / 2);
      path.lineTo(x0 + q, z1); path.absarc(x0 + q, z1 - q, q, PI / 2, PI); path.lineTo(x0, z0 + q); path.absarc(x0 + q, z0 + q, q, PI, PI * 1.5);
      return path;
    };
    const flat = (geo, mat, y, o = {}) => { // a shape laid flat, seen from above
      geo.rotateX(PI / 2);
      if (geo.type === 'ShapeGeometry') { const I = geo.index.array, n = geo.attributes.normal; for (let i = 0; i < I.length; i += 3) { const t = I[i]; I[i] = I[i + 1]; I[i + 1] = t; } for (let i = 0; i < n.count; i++) n.setXYZ(i, 0, 1, 0); }
      return K.mesh(geo, mat, 0, y, 0, { cast: false, ...o });
    };

    // ---------------- worktop with a hole for the sink, cupboards, kitchen floor ----------------
    // terrazzo: chips of stone in a dark ground, polished
    const stone = (() => {
      const N = 1024, c = TX.makeCanvas(N), g = c.getContext('2d'), q = K.rng(9), cols = ['#5d6d66', '#5d6d66', '#6d7d75', '#38443f', '#38443f', '#87958c', '#c9c1ac', '#a98760', '#2a332f'];
      g.fillStyle = '#4a5852'; g.fillRect(0, 0, N, N);
      for (let i = 0; i < 2600; i++) {
        const x = q() * N, y = q() * N, s = i < 420 ? 7 + q() * 11 : 1.5 + q() * 4.5, a0 = q() * 6.3, n = 4 + Math.floor(q() * 3), pts = [];
        for (let k = 0; k < n; k++) { const a = a0 + (k / n) * TAU, l = s * (0.65 + 0.5 * q()); pts.push([Math.cos(a) * l * 1.25, Math.sin(a) * l * 0.85]); }
        g.fillStyle = cols[Math.floor(q() * cols.length)]; g.globalAlpha = i < 420 ? 0.8 : 0.6;
        for (const ox of [-N, 0, N]) for (const oy of [-N, 0, N]) { if (x + ox < -30 || x + ox > N + 30 || y + oy < -30 || y + oy > N + 30) continue; g.beginPath(); for (const [a, b] of pts) g.lineTo(x + ox + a, y + oy + b); g.fill(); }
      }
      const map = TX.toTexture(c, { repeat: [1 / 72, 1 / 72] }); map.anisotropy = 8; return { map };
    })();
    {
      const top = new T.Shape(); top.moveTo(-190, -130); top.lineTo(162, -130); top.lineTo(162, 100); top.lineTo(-190, 100); top.closePath(); top.holes.push(sinkShape(1.2, new T.Path()));
      const g = new T.ShapeGeometry(top, 10); flat(g, K.std({ map: stone.map, roughness: 0.28, metalness: 0 }), -0.02);
      K.mesh(new T.BoxGeometry(352, 6, 3), K.std({ color: 0x55625e, roughness: 0.35 }), -14, -3.02, 99.6); K.mesh(new T.BoxGeometry(3, 6, 230), K.std({ color: 0x55625e, roughness: 0.35 }), 161, -3.02, -15);
      K.mesh(new T.BoxGeometry(346, 60, 4), K.std({ color: 0xe9e2d2, roughness: 0.6 }), -14, -36, 95); K.mesh(new T.BoxGeometry(4, 60, 226), K.std({ color: 0xe9e2d2, roughness: 0.6 }), 157, -36, -15);
      const c = TX.makeCanvas(256), q = c.getContext('2d'); for (let y = 0; y < 4; y++) for (let x = 0; x < 4; x++) { q.fillStyle = (x + y) % 2 ? '#d9cdb8' : '#a8603f'; q.fillRect(x * 64, y * 64, 64, 64); }
      K.mesh(new T.PlaneGeometry(1400, 1400), K.std({ map: TX.toTexture(c, { repeat: [16, 16] }), roughness: 0.7 }), 0, -70, 0, { rx: -PI / 2, cast: false });
    }

    // ---------------- the sink: steel basin, washing-up on the ground, clear water up to the brim ----------------
    const steel = K.metal(0xcfd6da, 0.32);
    {
      const D = -20, ring = sinkShape(3.4); ring.holes.push(sinkShape(0, new T.Path()));
      const g = new T.ExtrudeGeometry(ring, { depth: 0.4, bevelEnabled: true, bevelSize: 0.4, bevelThickness: 0.3, bevelSegments: 3, curveSegments: 12 }); flat(g, steel, 0.12);
      const pts = sinkShape(0).getPoints(12), pos = [], nor = [], idx = [];
      pts.forEach((p, i) => { const b = pts[(i + 1) % pts.length], a = pts[(i + pts.length - 1) % pts.length], l = Math.hypot(b.x - a.x, b.y - a.y) || 1, nx = -(b.y - a.y) / l, nz = (b.x - a.x) / l; for (const y of [0.1, D]) { pos.push(p.x, y, p.y); nor.push(nx, 0, nz); } });
      for (let i = 0; i < pts.length; i++) { const a = i * 2, b = ((i + 1) % pts.length) * 2; idx.push(a, a + 1, b, b, a + 1, b + 1); }
      const w = new T.BufferGeometry(); w.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); w.setAttribute('normal', new T.Float32BufferAttribute(nor, 3)); w.setIndex(idx);
      const wall = K.metal(0xaab4ba, 0.45); wall.side = T.DoubleSide; K.mesh(w, wall, 0, 0, 0, { cast: false });
      const f = new T.ShapeGeometry(sinkShape(0), 10); flat(f, K.metal(0x9aa6ad, 0.5), D);
      const plate = K.ceramic(0xf4f1e8), prof = [[0, 0.4], [6, 0.4], [7, 1], [11, 2.4], [11.6, 2.6], [11, 2], [6.5, 0.2], [0, 0]].map(([a, b]) => new T.Vector2(a, b));
      for (const [x, z, y, s, t] of [[-34, -20, 0, 1.1, 0.05], [-30, -17, 2, 1, 0.12], [52, 24, 0, 1.2, -0.06], [66, -22, 0, 0.9, 0.1], [6, 20, 0, 1, 0.3], [-48, 24, 0, 0.8, 0]]) if (BL) { const m = BL.place('plate', x, D + y + 0.4, z, { scale: s }); m.rotation.x = t; m.rotation.z = t * 0.7; m.castShadow = false; } else K.mesh(new T.LatheGeometry(prof, 32), plate, x, D + y + 0.4, z, { rx: t, rz: t * 0.7, scale: s, cast: false });
      for (const [x, z, a] of [[20, -4, 0.5], [24, -2, 0.7], [-8, -30, -0.4], [40, 6, 1.4]]) if (BL) BL.place(x === 24 || x === 40 ? 'fork' : 'tspoon', x, D + 1.2, z, { ry: -a }).castShadow = false; else toy([P(G.box(17, 0.5, 1), 0xd8dde0, 0, 0, 0), P(G.sph(2, 14), 0xd8dde0, 10, 0, 0, { sy: 0.25, sx: 1.5 })], steel, x, D + 1, z, a, { cast: false });
      // the water: clear blue with ripples, light on the crests
      const nn = TX.mottledTextures({ size: 256, a: 0x8080ff, b: 0x8080ff, seed: 21, period: 9, bump: 3.2 }).normalMap; nn.wrapS = nn.wrapT = T.RepeatWrapping; nn.repeat.set(1 / 70, 1 / 70);
      const wm = new T.MeshPhysicalMaterial({ color: 0x16a6d8, transparent: true, opacity: 0.72, roughness: 0.08, metalness: 0, normalMap: nn, normalScale: new T.Vector2(0.3, 0.3), clearcoat: 1, clearcoatRoughness: 0.03 });
      wm.onBeforeCompile = (sh) => {
        sh.uniforms.uT = A.uT;
        sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vW;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvW = position.xz;');
        sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uT;\nvarying vec2 vW;\nfloat web(vec2 p, float t) { vec2 q = mod(p, 6.2832) - 250.0, i = q; float c = 1.0; for (int n = 0; n < 3; n++) { float k = t * (1.0 - 3.5 / float(n + 1)); i = q + vec2(cos(k - i.x) + sin(k + i.y), sin(k - i.y) + cos(k + i.x)); c += 1.0 / length(vec2(q.x / (sin(i.x + k) / .005), q.y / (cos(i.y + k) / .005))); } return clamp(pow(abs(1.17 - pow(c / 3.0, 1.4)), 8.0), 0.0, 1.0); }')
          .replace('#include <normal_fragment_maps>', 'vec3 wn = texture2D(normalMap, vNormalMapUv + vec2(uT * .02, uT * .013)).xyz + texture2D(normalMap, vNormalMapUv * 1.7 - vec2(uT * .016, -uT * .022)).xyz - 1.0; wn.xy *= normalScale; normal = normalize(tbn * wn);')
          .replace('#include <dithering_fragment>', '#include <dithering_fragment>\nfloat cr = web(vW * .19, uT * .55 + 20.); gl_FragColor.rgb += vec3(.55, .8, .85) * cr * .55; gl_FragColor.a = min(1., gl_FragColor.a + cr * .25);');
      };
      wm.customProgramCacheKey = () => 'duck-water';
      flat(new T.ShapeGeometry(sinkShape(0.1), 10), wm, -0.18).renderOrder = 1;
      // the tap: a swan neck from the north rim, its drop
      const tapM = K.metal(0xe6ebee, 0.12), curve = new T.CatmullRomCurve3([[TAP.x, 0, -46], [TAP.x, 22, -46], [TAP.x, 34, -40], [TAP.x, 36, -28], [TAP.x, 32, -18], [TAP.x, 26, TAP.z]].map((p) => new T.Vector3(...p)));
      K.mesh(new T.TubeGeometry(curve, 40, 2, 14), tapM); K.mesh(G.cyl(2.5, 2.5, 3, 20), tapM, TAP.x, 25.5, TAP.z); K.mesh(G.cyl(5, 5.6, 3, 24), tapM, TAP.x, 1.5, -46);
      for (const sd of [-1, 1]) { K.mesh(G.cyl(2.6, 3, 7, 18), tapM, TAP.x + sd * 13, 3.5, -46); K.mesh(G.cap(1, 8), tapM, TAP.x + sd * 13, 8, -44, { rx: PI / 2 }); K.circle(TAP.x + sd * 13, -46, 3.2, 8, { mat: 'metal' }); }
      K.circle(TAP.x, -46, 5, 30, { mat: 'metal' });
      A.drop = K.mesh(G.sph(1, 16), K.liquid(0xbfeaff, { transparent: true, opacity: 0.85 }), TAP.x, 24, TAP.z); A.drop.visible = false;
      A.ringM = [0, 1].map(() => { const m = K.mesh(new T.RingGeometry(0.86, 1, 48), new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0, depthWrite: false }), TAP.x, 0.05, TAP.z, { rx: -PI / 2, cast: false, receive: false }); m.renderOrder = 2; return m; });
      const s = sAt(TAP.x, TAP.z); A.haz.push({ s, lo: -W / 2, hi: W / 2, ai: false, name: 'drip', busy: (t) => { const u = mod(t, TAP.period); return u > TAP.period - TAP.warn || u < 0.3; } });
    }

    // ---------------- the road: kitchen paper on the worktop, the board and the sill; lane ropes in the water ----------------
    const onSill = (x, z) => z < 8 && x < 20 && !(x > -66 && z > -60);
    {
      const c = TX.makeCanvas(256), g = c.getContext('2d'); g.fillStyle = '#f7f6f1'; g.fillRect(0, 0, 256, 256);
      g.strokeStyle = 'rgba(120,130,150,0.22)'; g.lineWidth = 2; for (let y = 0; y < 8; y++) for (let x = 0; x < 8; x++) { g.beginPath(); g.arc(x * 32 + 16, y * 32 + 16, 9, 0, TAU); g.stroke(); }
      g.fillStyle = '#4f9bd6'; for (const y of [40, 168]) { for (const x of [52, 204]) { g.beginPath(); g.ellipse(x, y, 11, 7, 0, 0, TAU); g.fill(); g.beginPath(); g.arc(x + 9, y - 8, 5, 0, TAU); g.fill(); } } // little ducks
      g.fillStyle = 'rgba(110,120,140,0.45)'; for (let x = 4; x < 256; x += 12) g.fillRect(x, 254, 7, 2); // the tear-off line
      const mat = K.std({ map: TX.toTexture(c, { repeat: [1, 1] }), roughness: 0.95 });
      const M = 3.6, cond = `length(max(abs(p - vec2(${cx.toFixed(1)}, ${cz.toFixed(1)})) - vec2(${((S.x1 - S.x0) / 2 - S.r).toFixed(1)}, ${((S.z1 - S.z0) / 2 - S.r).toFixed(1)}), 0.)) < ${(S.r + M).toFixed(1)} || (p.x > 4. && p.x < 80. && p.y < -36.)`;
      const cut = (m) => TM.cutAway(m, cond, 'duck-paper');
      const lift = (m, up) => { const p = m.geometry.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); if (onSill(x, z)) p.setY(i, p.getY(i) + Math.max(...[0, 1.2, -1.2].map((d) => physics.groundAt(x + d, z).g))); } p.needsUpdate = true; m.geometry.computeVertexNormals(); return m; };
      A.paper = () => {
        lift(cut(K.ribbon({ mat, y: 0.07, vScale: 15, step: 1 })));
        const edge = K.std({ color: 0x4f9bd6, roughness: 0.9 }); for (const sd of [-1, 1]) lift(cut(K.ribbon({ mat: edge, width: 0.8, offset: sd * (W / 2 - 0.4), y: 0.1, step: 1 })));
      };
    }
    // corks on a rope along the swimming lane
    {
      const beads = [];
      for (let s = A.wet0; s < A.dry; s += 2.6) for (const sd of [-1, 1]) { const p = track.place(s, sd * (W / 2 + 0.6)); if (inSink(p.x, p.z, 1.5)) beads.push({ x: p.x, y: 0.1, z: p.z, ry: -p.angle, color: Math.floor((s - A.wet0) / 7.8) % 2 ? 0xffffff : 0xe8402f }); }
      const g = G.cyl(0.62, 0.62, 1.7, 10); g.rotateZ(PI / 2); K.instances(g, K.plastic(0xffffff, 0.5), beads, { colors: true });
    }

    // ---------------- up the chopping board to the windowsill ----------------
    const wood = TX.woodTextures({ size: 512, seed: 7, planks: 5, base: 0xc8955a, dark: 0x8a5a2c, light: 0xe6bd84, ringFreq: 16, gap: 0.003, roughBase: 0.55 });
    const board = K.std({ map: wood.map, normalMap: wood.normalMap, roughness: 0.6 });
    {
      const B = BOARD, len = B.x0 - B.x1, mx = (B.x0 + B.x1) / 2, a = Math.atan2(SILL, len);
      K.ramp(mx, B.z, PI, len, B.w, SILL, 0);
      K.mesh(new K.RoundedBoxGeometry(Math.hypot(len, SILL) + 0.6, 1.6, B.w, 3, 0.7), board, mx + 0.4, SILL / 2 - 0.95, B.z, { rz: -a });
      // two wooden spoons as rails
      for (const sd of [-1, 1]) {
        const z = B.z + sd * (B.w / 2 + 0.5);
        toy([P(G.cap(0.75, len - 8), 0xd9a868, 0, 0, 0, { rz: PI / 2 }), P(G.sph(3, 18), 0xd9a868, -len / 2 + 2, 0.2, 0, { sx: 1.5, sy: 0.4 })], paint, mx, SILL / 2 + 0.9, z, PI, { model: 'spoon' }).rotation.z = a * 1;
        K.capsule(B.x0 - 3, z, B.x1, z, 0.75, SILL + 2.2, { mat: 'wood' });
      }
      // the sill: an L along the window, white boards with a rounded edge
      const sill = K.phys({ color: 0xf5f3ec, roughness: 0.4, clearcoat: 0.5, clearcoatRoughness: 0.3 });
      K.platform(-133.5, -45.5, 22, 51.5, 0, SILL); K.platform(-69.5, -80.5, 86, 16.5, 0, SILL);
      K.mesh(new K.RoundedBoxGeometry(46, 2.4, 104.5, 3, 1.1), sill, -134, SILL - 1.2, -45.2); K.mesh(new K.RoundedBoxGeometry(174, 2.38, 36, 3, 1.1), sill, -70, SILL - 1.21, -81.5);
      const under = K.std({ color: 0xd9cbb2, roughness: 0.8 }); K.mesh(new T.BoxGeometry(40, 10, 100), under, -136, 4.8, -46); K.mesh(new T.BoxGeometry(170, 10, 30), under, -71, 4.8, -83);
      // a low rail where one could drop off
      const rail = K.metal(0xe6ebee, 0.2);
      for (const [x1, z1, x2, z2] of [[-111.6, 5, -154, 5], [-111.8, -17.8, -111.8, -63], [-111.8, -64.4, 2, -64.4]]) {
        const l = Math.hypot(x2 - x1, z2 - z1), a2 = Math.atan2(z2 - z1, x2 - x1); toy([P(G.cyl(0.45, 0.45, l, 8), 0xffffff, 0, 1.6, 0, { rz: PI / 2 }), ...Array.from({ length: Math.round(l / 9) + 1 }, (_, i) => P(G.cyl(0.35, 0.35, 1.6, 6), 0xffffff, -l / 2 + i * l / Math.round(l / 9), 0.8, 0))], rail, (x1 + x2) / 2, SILL, (z1 + z2) / 2, a2);
        K.capsule(x1, z1, x2, z2, 0.5, SILL + 2.2, { mat: 'metal' });
      }
      // take-off: a cookbook lying open, front page up
      K.ramp(JUMP.x, JUMP.z, 0, JUMP.len, 27, JUMP.h, SILL);
      toy([P(wedge(JUMP.len, JUMP.h, 0.02, 27), 0xd8453a, 0, 0, 0), P(wedge(JUMP.len - 0.6, JUMP.h - 0.15, 0.02, 25.6), 0xfff8e8, 0.1, 0.22, 0)], paint, JUMP.x, SILL, JUMP.z, 0, { model: 'cookbook' });
      A.paper();
    }
    // window and walls behind: glass, frames, the garden outside, tiles
    {
      const c = TX.makeCanvas(512, 128), g = c.getContext('2d'), sky = g.createLinearGradient(0, 0, 0, 128); sky.addColorStop(0, '#9fd4ff'); sky.addColorStop(0.6, '#dff2ff'); sky.addColorStop(0.62, '#7cb85a'); sky.addColorStop(1, '#4f8a3a'); g.fillStyle = sky; g.fillRect(0, 0, 512, 128);
      K.mesh(new T.PlaneGeometry(330, 60), new T.MeshBasicMaterial({ map: TX.toTexture(c, { wrap: false }) }), -8, SILL + 30, -118, { cast: false, receive: false });
      const fr = K.plastic(0xffffff, 0.4); K.mesh(new T.BoxGeometry(330, 4, 4), fr, -8, SILL + 2, -100); for (const x of [-154, -98, -42, 14, 70, 126]) K.mesh(new T.BoxGeometry(4, 60, 4), fr, x, SILL + 30, -100);
      const t = TX.makeCanvas(128), q = t.getContext('2d'); q.fillStyle = '#d7e6df'; q.fillRect(0, 0, 128, 128); q.fillStyle = '#eef6f2'; q.fillRect(3, 3, 122, 122);
      const tiles = K.std({ map: TX.toTexture(t, { repeat: [12, 3] }), roughness: 0.25 }); K.mesh(new T.PlaneGeometry(230, 60), tiles, -160, 30, 0, { ry: PI / 2, cast: false }); K.mesh(new T.PlaneGeometry(150, 12), tiles, 90, 6, -100, { cast: false });
      K.box(0, -101, 165, 2, 0, 60, { mat: 'glass' }); K.box(-160, 0, 2, 105, 0, 60, { mat: 'stone' });
    }
    // flower pots along the window
    const leafy = (x, z, c) => { if (BL) { const m = BL.one('pot', c, BL.thin); m.position.set(x, SILL, z); m.rotation.y = x; K.add(m); } else toy([P(G.cyl(4.2, 3.2, 6, 20), 0xc8643c, 0, 3, 0), P(G.cyl(4.6, 4.6, 1.4, 20), 0xd6764c, 0, 6, 0), ...Array.from({ length: 11 }, (_, i) => P(G.sph(2.3, 10), i % 3 ? 0x4f9a3c : 0x6cb84a, Math.cos(i * 2.4) * (1 + i * 0.28), 8 + (i % 4) * 1.3, Math.sin(i * 2.4) * (1 + i * 0.28), { sy: 0.7 })), ...Array.from({ length: 5 }, (_, i) => P(G.sph(1, 8), c, Math.cos(i * 1.3) * 3.4, 12 + (i % 2), Math.sin(i * 1.3) * 3.4))], paint, x, SILL, z); K.circle(x, z, 4.5, SILL + 9, { mat: 'stone' }); };
    leafy(-149, -90, 0xff6a8a); leafy(-76, -94.4, 0xffd23c); leafy(-24, -94.4, 0xff8a3c); leafy(-151, -34, 0xd86aff);

    // ---------------- on the worktop ----------------
    // kettle on its hob: the steam comes out of the spout
    {
      const red = 0xe2473c; if (BL) BL.place('hob', 96, 0, -62); else { K.mesh(G.cyl(17, 17, 0.5, 40), K.std({ color: 0x15181a, roughness: 0.15 }), 96, 0.25, -62, { cast: false }); K.mesh(new T.TorusGeometry(12, 0.5, 6, 40), new T.MeshBasicMaterial({ color: 0xff5a2c }), 96, 0.55, -62, { rx: PI / 2, cast: false }); }
      toy([P(G.cyl(8, 11.5, 13, 28), red, 0, 7, 0), P(G.sph(8, 24), red, 0, 13.5, 0, { sy: 0.45 }), P(G.sph(1.6, 12), 0x222222, 0, 18, 0), P(G.cyl(1.2, 2.6, 11, 14), red, 12, 9, 0, { rz: -0.85 }), P(G.tor(8.5, 1, PI, 24), 0x222222, 0, 14, 0)], paint, 96, 0.5, -62, PI * 0.88, { model: 'kettle' }); K.circle(96, -62, 11.5, 18, { mat: 'metal' });
      // steam: soft wisps, each turned its own way
      const c = TX.makeCanvas(128), g = c.getContext('2d'), q0 = K.rng(5);
      for (let i = 0; i < 26; i++) { const a = q0() * TAU, d = q0() * 30, x = 64 + Math.cos(a) * d, y = 64 + Math.sin(a) * d, s = 12 + q0() * 20, gr = g.createRadialGradient(x, y, 0, x, y, s); gr.addColorStop(0, i % 3 ? 'rgba(255,255,255,0.30)' : 'rgba(196,208,220,0.30)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128); }
      const wisp = TX.toTexture(c, { wrap: false }); A.puffs = [];
      for (const q of STEAM) for (let i = 0; i < 9; i++) { const a = r() * TAU, m = new T.Sprite(new T.SpriteMaterial({ map: wisp, transparent: true, opacity: 0.7, depthWrite: false, rotation: a })); m.position.set(q.x, 0, q.z); m.renderOrder = 4; K.add(m, { cast: false, receive: false }); A.puffs.push({ m, q, u: i / 9, a }); }
      // the second one rises from a cup of tea on a raft (a sponge) in the sink
      toy([P(G.rbox(13, 2.6, 9, 1), 0xf6d13a, 0, 0.6, 0), P(G.rbox(13, 1, 9, 0.4), 0x3c9a5a, 0, 2.2, 0)], paint, STEAM[1].x, 0, STEAM[1].z, 0.5, { model: 'sponge' }); if (BL) BL.place('cup', STEAM[1].x, 2.6, STEAM[1].z, { ry: 0.7 }); else K.mesh(K.lathe([[0, 0], [2.4, 0], [3.6, 3.6], [3.4, 3.6], [2.3, 0.4], [0, 0.4]], 24), K.ceramic(0xf4f1e8), STEAM[1].x, 2.7, STEAM[1].z); K.circle(STEAM[1].x, STEAM[1].z, 5.6, 6, { mat: 'soft' });
    }
    // washing-up bottle, a stack of plates, jars, a knife and carrots; peas and sugar to shove about
    const jar = (x, z, c, h = 9, q = 4.2) => { if (BL) { const m = BL.one('jar', c); m.scale.set(q / 4.2, h / 9, q / 4.2); m.position.set(x, 0, z); m.rotation.y = 0.3 + x; K.add(m); } else toy([P(G.cyl(q, q, h, 24), c, 0, h / 2, 0), P(G.cyl(q * 0.92, q * 0.92, 1.8, 24), 0xf1ead8, 0, h + 0.9, 0)], paint, x, 0, z); K.circle(x, z, q, h + 1, { mat: 'glass' }); };
    jar(118, -30, 0xc8642c); jar(128, -36, 0x7a9a3a, 11); jar(140, -26, 0x9a5a2a, 8); jar(148, 86, 0xd8a83a); jar(96, 52, 0x8a3a5a, 7, 3.6);
    toy([P(G.cyl(5, 5.4, 16, 24), 0x3ac06a, 0, 8, 0, { sz: 0.6 }), P(G.cyl(2, 3.6, 4, 16), 0x3ac06a, 0, 17.6, 0), P(G.cyl(1.4, 1.4, 3, 12), 0xffffff, 0, 20.5, 0), P(G.cyl(5.1, 5.45, 7, 24), 0xffffff, 0, 8, 0, { sz: 0.63 })], paint, 104, 0, -22, 0.4, { model: 'bottle' }); K.circle(104, -22, 5, 20, { mat: 'plastic' });
    if (BL) BL.place('bowl', -92, 0, 60); else K.mesh(K.lathe([[0, 0], [10, 0], [13, 2], [13, 6], [10, 5.4], [0, 5]], 40), K.ceramic(0xdfeaf2), -92, 0, 60); K.circle(-92, 60, 13, 6, { mat: 'stone' });
    toy([P(G.box(22, 0.5, 5), 0xdfe5e8, 8, 0.3, 0), P(G.rbox(13, 1.6, 3.6, 0.7), 0x3a2a20, -10, 0.8, 0)], paint, 24, 0, 63, 0.1, { model: 'knife' }); K.box(20, 63, 17, 2.2, 0.1, 1.4, { mat: 'metal' });
    for (const [x, z, a] of [[50, 58, 0.4], [58, 55, 0.7], [-20, 62, -0.2]]) { const g = G.cone(2.2, 15, 14); toy([P(g, 0xff8a24, 0, 2, 0, { rz: -PI / 2 }), P(G.sph(1.6, 8), 0x4f9a3c, -8.4, 2, 0, { sx: 1.8 })], paint, x, 0, z, a, { model: 'carrot' }); K.capsule(x - Math.cos(a) * 6, z - Math.sin(a) * 6, x + Math.cos(a) * 4, z + Math.sin(a) * 4, 1.8, 3.6, { mat: 'soft' }); }
    const small = (x, z, R, mesh, m = 0.35, friction = 14) => physics.addDynamic({ x, z, r: R, m, h: R * 2, mesh, friction, baseY: 0, slide: true, spin: 0.2, mat: 'soft', keepScale: true });
    for (let i = 0; i < 16; i++) { const s = 90 + i * 17, p = track.place(s, (r() - 0.5) * 11); if (inSink(p.x, p.z, -6)) continue; const g = new T.Group(); if (BL) { const m = BL.mesh('pea'); m.rotation.y = i * 2; g.add(m); } else g.add(new T.Mesh(G.sph(1, 12).translate(0, 1, 0), K.plastic(0x74c043, 0.4))); K.add(g); small(p.x, p.z, 1, g, 0.12, 9); }
    for (const [x, z] of [[-70, 60], [-66, 62], [150, 30], [146, 24], [-150, 90]]) { const g = new T.Group(); g.add(BL ? BL.mesh('sugar') : new T.Mesh(new K.RoundedBoxGeometry(3.4, 3.4, 3.4, 2, 0.3).translate(0, 1.7, 0), K.std({ color: 0xffffff, roughness: 0.8 }))); K.add(g); small(x, z, 1.9, g, 0.6, 26); }
    // corks and little rubber ducklings afloat
    for (const [x, z, k] of [[44, -2, 0], [-20, 14, 0], [20, -10, 1], [70, 16, 1], [-44, -14, 0], [-6, 34, 1]]) {
      const g = new T.Group(); g.add(BL ? BL.mesh(k ? 'duckling' : 'cork') : new T.Mesh(k ? TM.geoOf([P(G.sph(1.5, 14), 0xffd23c, 0, 0.6, 0, { sx: 1.2, sy: 0.8 }), P(G.sph(0.95, 12), 0xffd23c, 0.9, 1.9, 0), P(G.cone(0.4, 0.9, 8), 0xff7a1c, 2, 1.8, 0, { rz: -PI / 2 })]) : TM.geoOf([P(G.cyl(1.3, 1.1, 2.6, 14), 0xc89a62, 0, 0.3, 0, { rx: PI / 2 })]), paint)); K.add(g); A.bob.push(g.children[0]); small(x, z, 1.5, g, 0.3, 7);
    }

    // ---------------- in the air: rings of soap bubbles, a chain of small ones between them ----------------
    {
      const film = new T.MeshPhysicalMaterial({ color: 0xffffff, transparent: true, opacity: 0.6, roughness: 0.02, metalness: 0, iridescence: 1, iridescenceIOR: 1.35, iridescenceThicknessRange: [120, 520], envMapIntensity: 1.6, depthWrite: false });
      A.rings = RINGS.map(([x, z], i) => { const p = track.at(sAt(x, z)), y = 13.5 - i * 2.4, g = new T.Group(), list = []; for (let k = 0; k < 14; k++) { const a = k / 14 * TAU; list.push(P(G.sph(1 + 0.35 * Math.sin(k * 5.1), 14), 0xffffff, 0, Math.sin(a) * 5.6, Math.cos(a) * 5.6)); } g.add(new T.Mesh(TM.geoOf(list), film)); g.position.set(p.x, y, p.z); g.rotation.y = -p.angle; K.add(g, { cast: false, receive: false }); return { g, x: p.x, z: p.z, y, last: new Map() }; });
      // balloons on both sides of the rainbow, each on its string
      const B = [], cols = [0xff4d4d, 0xffc92e, 0x3fc46a, 0x3d8bff, 0xff6fb5];
      for (let d = 8, k = 0; A.jump + d < A.land - 12; d += 13, k++) { const p = track.at(A.jump + d); for (const sd of [-1, 1]) B.push({ x: p.x + p.nx * sd * (BOW.w / 2 + 2.4), y: bowY(d) + 1.6 + Math.sin(k * 2.1 + sd) * 0.5, z: p.z + p.nz * sd * (BOW.w / 2 + 2.4), s: 1.7, color: cols[(k + (sd > 0 ? 2 : 0)) % 5] }); }
      const ball = TM.geoOf([P(G.sph(1, 16), 0xffffff, 0, 0, 0, { sy: 1.18 }), P(G.cone(0.24, 0.3, 8), 0xffffff, 0, -1.28, 0), P(G.cyl(0.05, 0.05, 2.6, 5), 0xffffff, 0, -2.6, 0)]);
      K.instances(ball, K.phys({ color: 0xffffff, roughness: 0.18, clearcoat: 1, clearcoatRoughness: 0.1 }), B, { colors: true });
      // the rainbow itself, arrows running along it the way to fly
      const s0 = A.jump - BOW.run, pos = [], uv = [], idx = []; let n = 0;
      for (let q = s0; q <= A.land + 4; q += 1.5, n++) {
        const p = track.at(q), d = q - A.jump;
        for (const u of [0, 0.25, 0.5, 0.75, 1]) { const o = (u - 0.5) * BOW.w, x = p.x + p.nx * o, z = p.z + p.nz * o; pos.push(x, d < 0 ? physics.groundAt(x, z).g + (d < -JUMP.len - 1 ? 0.16 : 0.5) : bowY(d), z); uv.push(u, q - s0); }
        if (n) for (let k = 0; k < 4; k++) { const a = (n - 1) * 5 + k, b = n * 5 + k; idx.push(a, b, a + 1, a + 1, b, b + 1); }
      }
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); g.setIndex(idx);
      const bow = new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, depthWrite: false, side: T.DoubleSide }), len = (A.land + 4 - s0).toFixed(1);
      bow.onBeforeCompile = (sh) => {
        sh.uniforms.uT = A.uT;
        sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vB;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvB = uv;');
        sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uT;\nvarying vec2 vB;\nvec3 hue(float h) { return clamp(abs(mod(h * 6. + vec3(0., 4., 2.), 6.) - 3.) - 1., 0., 1.); }')
          .replace('#include <opaque_fragment>', `float side = abs(vB.x - .5) * 2.;
            vec3 col = mix(hue(vB.x * .78), vec3(1.), .12); float al = .62;
            float ph = fract((vB.y + side * 5. - uT * 16.) / 15.), w = fwidth((vB.y + side * 5.) / 15.) * 1.2 + .004;
            float arrow = smoothstep(0., w, ph) * (1. - smoothstep(.3, .3 + w, ph)) * (1. - smoothstep(.6, .66, side));
            float edge = smoothstep(.9, .93, side); col = mix(col, vec3(1.), max(arrow, edge)); al = mix(al, .95, max(arrow, edge));
            al *= smoothstep(0., 14., vB.y) * (1. - smoothstep(${len} - 12., ${len}, vB.y));
            outgoingLight = col; diffuseColor.a = al;
            #include <opaque_fragment>`);
      };
      bow.customProgramCacheKey = () => 'duck-rainbow';
      const m = K.mesh(g, bow, 0, 0, 0, { cast: false, receive: false }); m.renderOrder = 3; m.frustumCulled = false;
    }
    TM.startLine(60, 0.12);
    void clamp; void ss; void cx; void cz;
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A) return;
    // wheels, paddles or wings
    for (const e of game.cars) {
      const c = e.car, g = gear(c);
      if (c.state !== 'drive') { c.spec = g.road; c.lift = 0; continue; }
      const wet = !c.airborne && c.y < 1.5 && inSink(c.x, c.z);
      const was = c.spec, now = wet ? g.water : c.airborne && (was === g.air || c.y > 8) ? g.air : g.road;
      if (now !== was) {
        c.spec = now;
        if (now === g.water || was === g.water) {
          const v = Math.hypot(c.vx, c.vz) + (was === g.air ? 14 : 0);
          if (v > 10 && game.state !== 'attract' && game.onScreen(c.x, 0, c.z, 0.1)) { game.particles.emit(c.x, 0.4, c.z, { color: 0xf4fcff, n: 14, size: 0.9, life: 0.6, spread: 13, up: 10, grav: 32, grow: 1.4, alpha: 0.85, vx: c.vx * 0.3, vz: c.vz * 0.3 }); game.sound?.splash?.(Math.min(34, v * 0.7), game.panOf(c.x, c.z)); }
          if (was === g.air) { c.vx *= 0.72; c.vz *= 0.72; } // the water brakes
        }
      }
      // rising steam, rings
      c.lift = 0;
      if (now === g.air) {
        for (const q of STEAM) { const d = Math.hypot(c.x - q.x, c.z - q.z); if (d < q.r && c.y < 17) c.lift += q.up * (1 - (d / q.r) ** 2); }
        for (const q of A.rings) if (Math.hypot(c.x - q.x, c.z - q.z) < 5.5 && time - (q.last.get(c) ?? -9) > 2) { q.last.set(c, time); q.pop = time; c.turbo = Math.max(c.turbo, 0.75); game.handleEvent({ type: 'driftBoost', car: c, level: 1 }); }
      }
    }
    // the first flight: say where it goes. Whoever gets lost in the air starts again with a proper run-up
    for (const e of game.cars) {
      const c = e.car, rel = mod(e.trackS - A.jump + A.L / 2, A.L) - A.L / 2;
      if (e.human && game.state === 'race' && rel > -58 && rel < -20 && !e.wingTip) { e.wingTip = true; if (game.humanCount() === 1 && !e.ai) game.hud?.flash?.('Fly along the rainbow!', '#ffd84a'); }
      if (c.airborne && c.spec === gear(c).air) { const back = mod(e.lastGoodS - A.jump + A.L / 2, A.L) - A.L / 2; if (back > -36 && back < 16) e.lastGoodS = mod(A.jump - 36, A.L); }
    }
    // the tap drips
    if (fired(A.prevT, time, TAP.period, 0)) {
      A.dripT = time;
      if (game.state !== 'attract' && game.onScreen(TAP.x, 0, TAP.z, 0.2)) { game.particles.emit(TAP.x, 0.4, TAP.z, { color: 0xf4fcff, n: 16, size: 0.9, life: 0.6, spread: 9, up: 15, grav: 36, grow: 1.3, alpha: 0.85 }); game.sound?.splash?.(22, game.panOf(TAP.x, TAP.z)); }
      for (const o of [...game.cars.filter((e) => e.car.state === 'drive' && e.car.y < 1.5 && !e.car.airborne).map((e) => e.car), ...game.physics.dynamics.filter((d) => d.state === 'live')]) {
        const dx = o.x - TAP.x, dz = o.z - TAP.z, d = Math.hypot(dx, dz) || 1;
        if (d > TAP.reach || !inSink(o.x, o.z)) continue;
        const k = TAP.push * (1 - d / TAP.reach); o.vx += (dx / d) * k; o.vz += (dz / d) * k; if (o.stun != null) o.stun = Math.max(o.stun, 0.12);
      }
    }
    A.prevT = time;
  },

  animate(time) {
    if (!A) return;
    A.uT.value = time % 1000;
    const u = mod(time, TAP.period), w = TAP.period - TAP.warn;
    A.drop.visible = u > w; // it swells at the spout, then falls
    if (u > w) { const v = (u - w) / TAP.warn, f = Math.max(0, (v - 0.72) / 0.28); A.drop.scale.setScalar(0.4 + 1.5 * Math.min(1, v / 0.72)); A.drop.position.y = 23.4 - 23.4 * f * f; }
    A.ringM.forEach((m, i) => { const v = (time - (A.dripT ?? -99) - i * 0.18) / 0.9; m.visible = v > 0 && v < 1; if (m.visible) { m.scale.setScalar(1 + TAP.reach * v); m.material.opacity = 0.75 * (1 - v); } });
    for (const p of A.puffs) { const v = (p.u + time * 0.16) % 1, k = p.q; p.m.position.set(k.x + Math.sin(p.a + v * 5) * k.r * 0.3, 5 + v * 17, k.z + Math.cos(p.a + v * 4) * k.r * 0.3); p.m.scale.setScalar(k.r * (0.8 + 1.7 * v)); p.m.material.opacity = 0.9 * Math.sin(Math.min(1, v * 1.02) * PI) ** 0.7; p.m.material.rotation = p.a + v * 1.6; }
    A.rings.forEach((q, i) => { const v = q.pop != null ? time - q.pop : 9; q.g.position.y = q.y + Math.sin(time * 1.3 + i) * 0.5; q.g.scale.setScalar(v < 0.35 ? 1 + v * 1.4 : v < 1.6 ? 0.001 : Math.min(1, (v - 1.6) * 2)); });
    A.bob.forEach((m, i) => { m.position.y = Math.sin(time * 2 + i * 1.7) * 0.14; m.rotation.x = Math.sin(time * 1.5 + i) * 0.1; });
  },
};
