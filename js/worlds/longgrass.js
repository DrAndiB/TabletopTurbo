// World: Long Grass (Topsy-Turvy Cup, table 1 of 4). A toy football pitch nobody has mown for weeks, and a race of ride-on
// mowers on it. Long grass holds a mower back, mown grass is quick: the first lap cuts the lines, the last one flies
// along them, and whoever leads clears the way for the others. The mowing map (MOW) is both the driving (paceAt) and
// the picture (blade height, stripes light or dark by the direction they were cut in). Moles push up their hills on
// the course (the earth trembles first), and the match ball can be shoved about.
import { loadProps } from '../props.js';
import { tmTools, fired, mod, ss, clamp } from './timemachine-kit.js';

const TRACK = [
  [-80, 80], [-30, 81], [20, 77], [50, 56], [60, 24], [82, 3], [112, 0], [136, -14], [139, -46], [114, -76], [64, -80], [24, -70], [4, -40], [-22, -27],
  [-46, -44], [-70, -73], [-108, -76], [-137, -50], [-137, -18], [-112, -4], [-80, -4], [-52, 4], [-46, 26], [-66, 42], [-110, 43], [-137, 50], [-137, 71], [-114, 80],
];
const W = 19, PI = Math.PI;
const PITCH = { x0: -160, z0: -100, w: 320, d: 200 }; // one texel of the mowing map per unit
const DECK = 1.75;        // half the cutting width
const LONG = 0.77;        // share of top speed in uncut grass
const MOLE = { period: 9.5, up: 3.4, warn: 1.1 };
let A = null;

// how far a molehill is up at time t (0 flat, 1 up); below 0: the earth trembles
function hill(m, t) {
  const u = mod(t - m.phase, MOLE.period);
  if (u < MOLE.up) return ss(0, 0.25, u) * (1 - ss(MOLE.up - 0.5, MOLE.up, u));
  return u > MOLE.period - MOLE.warn ? -1 : 0;
}

const cell = (x, z) => {
  const i = Math.floor(x - PITCH.x0), k = Math.floor(z - PITCH.z0);
  return i < 0 || k < 0 || i >= PITCH.w || k >= PITCH.d ? -1 : (k * PITCH.w + i) * 4;
};
// 0 long .. 1 mown at (x, z), smooth between the cells
function mown(x, z) {
  if (!A) return 0;
  const D = A.mow, fx = x - PITCH.x0 - 0.5, fz = z - PITCH.z0 - 0.5, i = Math.floor(fx), k = Math.floor(fz), a = fx - i, b = fz - k;
  if (i < 0 || k < 0 || i >= PITCH.w - 1 || k >= PITCH.d - 1) return 0;
  const o = (k * PITCH.w + i) * 4, n = PITCH.w * 4;
  return ((D[o] * (1 - a) + D[o + 4] * a) * (1 - b) + (D[o + n] * (1 - a) + D[o + n + 4] * a) * b) / 255;
}
const pace = (m) => LONG + (1 - LONG) * m;

export default {
  id: 'longgrass',
  name: 'Long Grass',
  blurb: 'Ride-on mowers on an overgrown toy pitch: mown grass is faster, so the best line is the one you cut.',
  vehicle: 'mower',
  seed: 211,
  track: { points: TRACK, width: W, startS: 40 },
  bounds: { minX: -166, maxX: 166, minZ: -106, maxZ: 106 },
  fallOffEdges: true,
  floorY: -76,
  offCourse: 12,
  skidColor: 0x3a2a14,
  dust: { normal: null },
  smoke: false,
  lighting: {
    sunDir: [-0.55, 1, 0.42], sunColor: 0xffefcf, sunIntensity: 3.1,
    hemiSky: 0xcfe6ff, hemiGround: 0x4c6a2c, hemiIntensity: 0.75,
    envIntensity: 0.45, exposure: 1.02, background: 0x8fb4cf,
  },
  unload() { A = null; },
  noGrid() { return A ? A.moles.map((m) => [m.s - 5, m.s + 5]) : []; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, table, sAt, geoOf } = TM;
    const BL = K.simpleProps ? null : await loadProps('longgrass', K.group);
    TM.use(BL);
    A = { prevT: null, moles: [], haz: [], mow: new Uint8Array(PITCH.w * PITCH.d * 4), dirty: true, fresh: false, puff: 0, cut: 0 };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });

    // ---------------- the table, the pitch's tray ----------------
    table({ w: 400, d: 280, wood: [0xa9713f, 0x67401f, 0xcf9c61], floorA: '#d8c9ae', floorB: '#b98f63' });
    const tray = K.std({ color: 0x7a4a25, roughness: 0.6 });
    for (const [x, z, w, d] of [[0, -103.5, 334, 5], [0, 103.5, 334, 5], [-164.5, 0, 5, 212], [164.5, 0, 5, 212]]) K.mesh(new K.RoundedBoxGeometry(w, 1.6, d, 2, 0.5), tray, x, 0.5, z);

    // ---------------- the mowing map, the turf and the grass ----------------
    const tex = new T.DataTexture(A.mow, PITCH.w, PITCH.d, T.RGBAFormat);
    tex.magFilter = tex.minFilter = T.LinearFilter; tex.needsUpdate = true; A.tex = tex;
    // white lines: the pitch's own, faded, and the course in fresh chalk
    const lines = TM.groundCanvas(PITCH, (g, C) => {
      g.fillStyle = '#000'; g.fillRect(0, 0, g.canvas.width, g.canvas.height);
      const u = C.ppu, L = (w, a, fn) => { g.save(); g.strokeStyle = '#fff'; g.globalAlpha = a; g.lineWidth = w * u; g.beginPath(); fn(); g.stroke(); g.restore(); };
      const R = (x, z, w, d) => g.rect(C.X(x), C.Z(z), w * u, d * u);
      L(1.1, 0.34, () => { R(-112, -92, 224, 184); g.moveTo(C.X(0), C.Z(-92)); g.lineTo(C.X(0), C.Z(92)); g.moveTo(C.X(28), C.Z(0)); g.arc(C.X(0), C.Z(0), 28 * u, 0, 7); R(-112, -44, 42, 88); R(70, -44, 42, 88); R(-112, -20, 16, 40); R(96, -20, 16, 40); });
      for (const sd of [-1, 1]) { g.save(); g.strokeStyle = '#fff'; g.lineWidth = 0.95 * u; g.lineJoin = 'round'; C.trackPath(sd * (W / 2 + 0.6)); g.stroke(); g.restore(); }
    }, 5).texture({ srgb: false });
    lines.anisotropy = 4;
    const uni = { uMow: { value: tex }, uTime: { value: 0 }, uLines: { value: lines } };
    A.uni = uni;
    const HEAD = `uniform sampler2D uMow; uniform float uTime;
      vec4 mowAt(vec2 p) { return texture2D(uMow, (p - vec2(${PITCH.x0}.0, ${PITCH.z0}.0)) / vec2(${PITCH.w}.0, ${PITCH.d}.0)); }`;
    const turf = TX.mottledTextures({ size: 256, a: 0x4c7a2a, b: 0x33591c, seed: 8, period: 8, bump: 3 });
    for (const q of [turf.map, turf.normalMap]) q.repeat.set(26, 16);
    const ground = K.std({ map: turf.map, normalMap: turf.normalMap, roughness: 0.95 });
    ground.onBeforeCompile = (s) => {
      Object.assign(s.uniforms, uni);
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vP;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvP = (modelMatrix * vec4(position, 1.0)).xz;');
      s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec2 vP; uniform sampler2D uLines;\n${HEAD}`).replace('#include <map_fragment>', `#include <map_fragment>
        vec4 mw = mowAt(vP); vec2 dir = mw.gb * 2.0 - 1.0; float cut = smoothstep(0.35, 0.65, mw.r);
        float stripe = 0.5 + 0.5 * dot(dir, vec2(0.45, 0.89));
        vec3 lawn = mix(vec3(0.070, 0.205, 0.028), vec3(0.165, 0.345, 0.055), stripe) * (0.8 + 0.45 * diffuseColor.g / 0.2);
        diffuseColor.rgb = mix(diffuseColor.rgb * 0.62, lawn, cut);
        float chalk = texture2D(uLines, vec2((vP.x - ${PITCH.x0}.0) / ${PITCH.w}.0, 1.0 - (vP.y - ${PITCH.z0}.0) / ${PITCH.d}.0)).g;
        diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.93, 0.94, 0.9), chalk * 0.92);`);
    };
    K.mesh(new T.PlaneGeometry(PITCH.w, PITCH.d), ground, 0, 0.02, 0, { rx: -PI / 2, cast: false });

    // a tuft: blades of two triangles, bent outwards; drawn in squares so that what is out of sight costs nothing
    const blades = (n, h, spread, w) => {
      const pos = [], nor = [], idx = [];
      for (let i = 0; i < n; i++) {
        const a = (i / n) * PI * 2 + r() * 0.9, q = Math.sqrt(r()) * spread, x = Math.cos(a * 2.3) * q, z = Math.sin(a * 2.3) * q, l = h * r.range(0.72, 1.1), bend = l * r.range(0.16, 0.42), dx = Math.cos(a), dz = Math.sin(a), o = pos.length / 3;
        for (const [sd, y, b, ww] of [[-1, 0, 0, w], [1, 0, 0, w], [-1, l * 0.55, bend * 0.35, w * 0.8], [1, l * 0.55, bend * 0.35, w * 0.8], [0, l, bend, 0]]) { pos.push(x + dx * b - dz * ww * sd, y, z + dz * b + dx * ww * sd); nor.push(dx * 0.45, 0.85, dz * 0.45); }
        idx.push(o, o + 1, o + 2, o + 1, o + 3, o + 2, o + 2, o + 3, o + 4);
      }
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(nor, 3)); g.setIndex(idx);
      return g;
    };
    const grass = new T.MeshLambertMaterial({ color: 0xffffff, side: T.DoubleSide });
    grass.onBeforeCompile = (s) => {
      Object.assign(s.uniforms, uni);
      s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>\n${HEAD}\nvarying vec3 vTint;`).replace('#include <begin_vertex>', `
        vec3 transformed = position; vec3 ip = (modelMatrix * instanceMatrix * vec4(0.0, 0.0, 0.0, 1.0)).xyz;
        vec4 mw = mowAt(ip.xz); vec2 dir = mw.gb * 2.0 - 1.0; float cut = smoothstep(0.3, 0.7, mw.r);
        float up = clamp(position.y / 1.7, 0.0, 1.0), rnd = fract(sin(dot(ip.xz, vec2(12.9898, 78.233))) * 43758.5453);
        transformed.y *= mix(1.0, 0.2, cut);
        transformed.xz *= mix(1.0, 0.8, cut);
        float wind = sin(uTime * 1.5 + ip.x * 0.07 + ip.z * 0.11) * 0.16 + sin(uTime * 3.7 + ip.x * 0.31) * 0.05;
        transformed.x += wind * up * up * (1.0 - cut);
        vec3 tall = mix(vec3(0.050, 0.125, 0.018), mix(vec3(0.23, 0.42, 0.075), vec3(0.40, 0.47, 0.13), rnd * rnd), up);
        float stripe = 0.5 + 0.5 * dot(dir, vec2(0.45, 0.89));
        vec3 lawn = mix(vec3(0.090, 0.245, 0.034), vec3(0.205, 0.405, 0.072), stripe) * (0.85 + 0.3 * rnd);
        vTint = mix(tall, lawn, cut);`);
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vTint;').replace('#include <color_fragment>', 'diffuseColor.rgb = vTint;').replace('#include <normal_fragment_begin>', 'vec3 normal = normalize(vNormal); vec3 nonPerturbedNormal = normal;');
    };
    A.grass = [];
    const low = K.quality && K.quality.tilt === false, CELL = 48, near = blades(low ? 4 : 6, 1.45, 0.75, 0.13), far = blades(low ? 4 : 6, 2.1, 1.1, 0.17);
    const list = {};
    const put = (kind, x, z, s) => { const k = `${kind}|${Math.floor(x / CELL)}|${Math.floor(z / CELL)}`; (list[k] ||= []).push({ x, z, y: 0, ry: r() * 6.3, s }); };
    const stepN = low ? 1.45 : 1.12, stepF = low ? 3 : 2.3;
    for (let z = PITCH.z0 + 1; z < PITCH.z0 + PITCH.d - 0.5; z += stepN) for (let x = PITCH.x0 + 1; x < PITCH.x0 + PITCH.w - 0.5; x += stepN) {
      const px = x + (r() - 0.5) * stepN, pz = z + (r() - 0.5) * stepN, n = track.distTo(px, pz), d = n.dist - W / 2;
      if (d < 0) put('n', px, pz, r.range(0.75, 1.15));
      else if (d > 1.3 && r() < (stepN / stepF) ** 2) put('f', px, pz, r.range(0.75, 1.35));
    }
    for (const [k, part] of Object.entries(list)) { const m = K.instances(k[0] === 'n' ? near : far, grass, part, { cast: false }); m.boundingSphere.radius += 3; A.grass.push(m); }

    // ---------------- goals to drive through, corner flags, the ball ----------------
    const net = (() => {
      const c = TX.makeCanvas(64), g = c.getContext('2d'); g.clearRect(0, 0, 64, 64); g.strokeStyle = 'rgba(255,255,255,0.95)'; g.lineWidth = 5; g.strokeRect(0, 0, 64, 64);
      return (w, h) => new T.MeshBasicMaterial({ map: TX.toTexture(c, { repeat: [w, h] }), transparent: true, opacity: 0.55, side: T.DoubleSide, depthWrite: false });
    })();
    for (const [s, face] of [[sAt(112, 0), 1], [sAt(-112, -4), 1]]) {
      const p = track.at(s), half = W / 2 + 2, h = 9, back = 7;
      const parts = [];
      for (const sd of [-1, 1]) { const q = track.place(s, sd * half); K.circle(q.x, q.z, 0.75, h); parts.push(P(G.cyl(0.6, 0.6, h, 12), 0xf8f8f4, 0, h / 2, sd * half), P(G.cyl(0.25, 0.25, back + 1, 8), 0xd8d8d4, -back / 2, h - 0.6, sd * half, { rz: PI / 2 - 0.0 })); }
      parts.push(P(G.cyl(0.6, 0.6, half * 2 + 1.2, 12), 0xf8f8f4, 0, h, 0, { rx: PI / 2 }));
      toy(parts, paint, p.x, 0, p.z, p.angle, { model: 'goal' });
      if (!BL) { // (the model has its own net)
        const roof = K.mesh(new T.PlaneGeometry(back, half * 2), net(4, 13), p.x - Math.cos(p.angle) * back / 2, h - 0.5, p.z - Math.sin(p.angle) * back / 2, { cast: false, receive: false });
        roof.rotation.order = 'YXZ'; roof.rotation.y = -p.angle; roof.rotation.x = -PI / 2;
      }
      void face;
    }
    const flags = [];
    A.flags = [];
    for (const [x, z] of [[-112, -92], [112, -92], [-112, 92], [112, 92], [0, -92], [0, 92]]) {
      if (!K.offRoad(x, z, 1.2)) continue;
      if (BL) BL.place('flagpole', x, 0, z); else flags.push(P(G.cyl(0.22, 0.28, 9, 8), 0xf6f0de, x, 4.5, z));
      K.circle(x, z, 0.5, 9);
      const f = new T.Mesh(new T.PlaneGeometry(3.6, 2.4, 6, 1), K.std({ color: 0xff7a1c, side: T.DoubleSide, roughness: 0.7 })); f.geometry.translate(1.8, 0, 0); f.position.set(x, 7.8, z); K.add(f); A.flags.push(f);
    }
    if (!BL) toy(flags, paint);
    const ballTex = (() => {
      const c = TX.makeCanvas(256, 128), g = c.getContext('2d'); g.fillStyle = '#fbfbf6'; g.fillRect(0, 0, 256, 128); g.fillStyle = '#16181c';
      for (let k = 0; k < 4; k++) for (let i = 0; i < 6; i++) { const x = i * 43 + (k % 2) * 21, y = 16 + k * 32; g.beginPath(); for (let a = 0; a < 5; a++) g.lineTo(x + Math.cos(a * 1.257) * 11, y + Math.sin(a * 1.257) * 9); g.fill(); }
      return TX.toTexture(c, { wrap: true });
    })();
    for (const [x, z, R] of [[0, 0, 3.6], [-6, 60, 2.2], [92, -40, 2.2], [-100, 20, 2.2]]) {
      const m = K.add(BL ? new T.Group() : new T.Mesh(new T.SphereGeometry(R, 24, 16), K.plastic(0xffffff, 0.4, { map: ballTex })));
      if (BL) { const b = BL.mesh('football'); b.scale.setScalar(R / 3.6); m.add(b); }
      K.physics.addDynamic({ x, z, r: R, m: R * 0.35, mesh: m, friction: 7, mat: 'soft' });
    }

    // ---------------- moles ----------------
    const soil = K.std({ color: 0x5a3b20, roughness: 1 });
    for (const [x, z, lat, phase] of [[20, 77, 3.2, 0.5], [100, -79, -3.4, 3.6], [-137, -34, 3.2, 6.4], [-90, 43, -2.6, 2.2]]) {
      const s = sAt(x, z), q = track.place(s, lat), g = new T.Group(); g.position.set(q.x, 0, q.z);
      const heap = new T.Mesh(K.lathe([[0, 1.7], [0.7, 1.6], [1.5, 1.05], [2.3, 0.35], [2.9, 0]].reverse(), 14), soil); g.add(BL ? BL.mesh('heap') : heap);
      for (let i = 0; i < 9; i++) { const c = new T.Mesh(G.ico(r.range(0.25, 0.5)), soil), a = r() * 6.3, d = r.range(1.6, 3.2); c.position.set(Math.cos(a) * d, 0.2, Math.sin(a) * d); if (!BL) g.add(c); }
      const mole = new T.Group();
      if (BL) mole.add(BL.mesh('mole'));
      else mole.add(new T.Mesh(geoOf([P(G.sph(0.95, 14), 0x2c2a30, 0, 0, 0, { sy: 1.15 }), P(G.cone(0.42, 0.9, 10), 0x2c2a30, 0, 0.15, 0.95, { rx: PI / 2 }), P(G.sph(0.24, 8), 0xf28aa0, 0, 0.15, 1.42), P(G.box(1.1, 0.34, 0.1), 0x101014, 0, 0.55, 0.86), P(G.box(0.5, 0.2, 0.9), 0xf28aa0, 1, -0.1, 0.35, { ry: 0.5 }), P(G.box(0.5, 0.2, 0.9), 0xf28aa0, -1, -0.1, 0.35, { ry: -0.5 })]), paint));
      g.add(mole); K.add(g);
      const col = K.circle(q.x, q.z, 2.0, 0, { bounce: 0.5, mat: 'soft' });
      const m = { s, phase, x: q.x, z: q.z, g, mole, col };
      A.moles.push(m);
      A.haz.push({ s, lo: lat - 2.2, hi: lat + 2.2, busy: (t) => hill(m, t) > 0.05, warn: 'Mole! Drive round it' });
    }

    // ---------------- advertising boards round the pitch, the stands ----------------
    const ads = [['TURBO COLA', '#d8322a', '#fff'], ['LAWN & ORDER', '#135e2c', '#ffe9a8'], ['GRASSHOPPER FC', '#1c4fa8', '#fff'], ['MOW MONEY BANK', '#f0bb1c', '#1a1a1a'], ['HAY FEVER? ACHOO!', '#fff', '#c0262d'], ['CUT PRICE CUTS', '#ff7a1c', '#fff']];
    // all in one mesh, their pictures in one atlas; the frames are instances
    {
      const R = 128, c = TX.makeCanvas(768, R * ads.length), g = c.getContext('2d'), spots = [];
      ads.forEach(([t, bg, fg], i) => {
        g.fillStyle = bg; g.fillRect(0, i * R, 768, R); g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle';
        let px = 88; g.font = `${px}px "Lilita One", sans-serif`; while (g.measureText(t).width > 710) g.font = `${--px}px "Lilita One", sans-serif`;
        g.fillText(t, 384, i * R + 70);
      });
      for (let i = -6; i <= 6; i++) spots.push([i * 25, -99.6, 0]);
      for (let i = -3; i <= 3; i++) spots.push([-160.5, i * 26, PI / 2], [160.5, i * 26, -PI / 2]);
      const pos = [], nor = [], uv = [], idx = [];
      spots.forEach(([x, z, a], n) => {
        const cs = Math.cos(a), sn = Math.sin(a), v0 = 1 - ((n % ads.length) + 0.97) / ads.length, v1 = 1 - ((n % ads.length) + 0.03) / ads.length;
        for (const f of [1, -1]) { // front and back
          const o = pos.length / 3;
          for (const [u, y] of [[0, 0.2], [1, 0.2], [1, 4], [0, 4]]) { const w = (u - 0.5) * 24 * f; pos.push(x + cs * w + sn * 0.25 * f, y, z - sn * w + cs * 0.25 * f); nor.push(sn * f, 0, cs * f); uv.push(u, y > 1 ? v1 : v0); }
          idx.push(o, o + 1, o + 2, o, o + 2, o + 3);
        }
      });
      const q = new T.BufferGeometry(); q.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); q.setAttribute('normal', new T.Float32BufferAttribute(nor, 3)); q.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); q.setIndex(idx);
      const tx = TX.toTexture(c, { wrap: false }); tx.anisotropy = 8;
      K.mesh(q, new T.MeshStandardMaterial({ map: tx, roughness: 0.5 }), 0, 0, 0);
      const list = spots.map(([x, z, ry]) => ({ x, y: 0, z, ry }));
      if (BL) BL.many('hoarding', list, { cell: 160 });
      else K.instances(G.box(24.4, 0.3, 0.6), K.std({ color: 0x8a8f94, roughness: 0.5 }), list.map((o) => ({ ...o, y: 4.1 })));
    }
    if (BL) {
      // toy stands full of peg people, floodlights at the corners, and what lies about on the table beside the pitch
      BL.many('stand', [[-100, -113.5, 0], [-34, -114, 0], [34, -113.5, 0], [100, -114, 0], [-70, 114, PI], [70, 114, PI]].map(([x, z, ry]) => ({ x, y: 0, z, ry })), { cell: 0 });
      BL.many('flood', [[-177, -117, 0.7], [177, -117, -0.7], [-177, 117, 2.4], [177, 117, -2.4]].map(([x, z, ry]) => ({ x, y: 0, z, ry })), { cell: 0 });
      BL.place('boot', 183, 0, -52, { ry: 1.25 }); BL.place('boot', 184, 0, -22, { ry: 1.75 });
      BL.place('whistle', -182, 0, 40, { ry: -1.2 }); BL.place('trophy', 0, 0, 122, { ry: 0.4 }); BL.place('drink', -181, 0, -40); BL.place('seedbox', 182, 0, 46, { ry: -1.1 });
      // flowers in the grass beside the course (with random numbers of their own: the race stays as it is)
      const q = K.rng(77), kinds = { lawndaisy: [], dandelion: [], clover: [] };
      for (let i = 0; i < 420; i++) {
        const x = PITCH.x0 + 4 + q() * (PITCH.w - 8), z = PITCH.z0 + 4 + q() * (PITCH.d - 8), k = q(), s = 0.85 + q() * 0.5, ry = q() * 6.3;
        if (Math.sin(x * 0.055 + 1) * Math.sin(z * 0.08) < -0.15 || track.distTo(x, z).dist < W / 2 + 3.2) continue; // (in patches)
        kinds[k < 0.5 ? 'lawndaisy' : k < 0.82 ? 'dandelion' : 'clover'].push({ x, y: 0.95, z, ry, s });
      }
      for (const [n, l] of Object.entries(kinds)) if (l.length) BL.many(n, l, { cell: 160, cast: false, mat: BL.thin });
    }
    TM.startLine(40, 0.05);
  },

  // ground pace for the cars and for the computer drivers' choice of lane
  paceLine: (x, z) => pace(mown(x, z)),
  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A) return;
    const P = game.physics;
    if (!P.paceAt) P.paceAt = (c) => {
      if (c.airborne) return 1;
      const cs = Math.cos(c.angle), sn = Math.sin(c.angle), x = c.x + cs * 2.9, z = c.z + sn * 2.9;
      return pace((mown(x - sn, z + cs) + mown(x + sn, z - cs)) / 2);
    };
    // a new race starts in long grass
    if (game.state === 'countdown' && game.raceTime === 0) { if (!A.fresh) { A.mow.fill(0); A.dirty = A.fresh = true; } } else A.fresh = false;
    for (const e of game.cars) {
      const c = e.car;
      if (e.out || c.state !== 'drive' || c.airborne) continue;
      const cs = Math.cos(c.angle), sn = Math.sin(c.angle), gb = [Math.round((cs * 0.5 + 0.5) * 255), Math.round((sn * 0.5 + 0.5) * 255)];
      let fresh = 0;
      for (let a = -1.2; a <= 1.3; a += 0.6) for (let b = -DECK; b <= DECK + 0.01; b += 0.5) {
        const o = cell(c.x + cs * a - sn * b, c.z + sn * a + cs * b);
        if (o < 0) continue;
        if (A.mow[o] < 255) { if (!A.mow[o]) fresh++; A.mow[o] = Math.min(255, A.mow[o] + (Math.abs(b) > DECK - 0.3 ? 40 : 130)); A.mow[o + 3] = 255; }
        if (Math.abs(A.mow[o + 1] - gb[0]) + Math.abs(A.mow[o + 2] - gb[1]) > 6) { A.mow[o + 1] = gb[0]; A.mow[o + 2] = gb[1]; A.dirty = true; }
      }
      if (fresh) {
        A.dirty = true; c.cutting = Math.min(1, (c.cutting || 0) + fresh * 0.1);
        // clippings fly out of the chute on the right
        if (game.particles && Math.random() < 0.5) game.particles.emit(c.x - sn * 2, 0.7, c.z + cs * 2, { color: Math.random() < 0.5 ? 0x7fb63a : 0x4f8a26, n: 2, size: 0.55, life: 0.55, spread: 5, up: 6, grav: 30, grow: 1, alpha: 0.95, vx: -sn * 12 + c.vx * 0.4, vz: cs * 12 + c.vz * 0.4 });
      } else c.cutting = Math.max(0, (c.cutting || 0) - dt * 2);
    }
    for (const m of A.moles) {
      const v = hill(m, time);
      m.col.h = v > 0.3 ? 1.7 : 0;
      if (v < 0 && game.particles && Math.random() < dt * 40) game.particles.emit(m.x + (Math.random() - 0.5) * 3, 0.3, m.z + (Math.random() - 0.5) * 3, { color: 0x6b4526, size: 0.7, life: 0.4, spread: 3, up: 7, grav: 40, grow: 1, alpha: 1 });
      if (fired(A.prevT, time, MOLE.period, m.phase) && game.state !== 'attract') P.events.push({ type: 'clack', strength: 12, x: m.x, z: m.z, mat: 'soft' });
    }
    A.prevT = time;
  },

  animate(time) {
    if (!A) return;
    A.uni.uTime.value = time;
    if (A.dirty && time - (A.sent ?? -1) > 0.03 || time < (A.sent ?? 0)) { A.tex.needsUpdate = true; A.dirty = false; A.sent = time; }
    for (const m of A.moles) {
      const v = hill(m, time), up = Math.max(0, v);
      m.g.visible = v !== 0; m.g.scale.set(0.5 + 0.5 * up, Math.max(0.12, up), 0.5 + 0.5 * up);
      m.g.position.x = m.x + (v < 0 ? Math.sin(time * 60) * 0.08 : 0);
      m.mole.position.y = 0.4 + 1.5 * ss(0.6, 1, up); m.mole.rotation.y = Math.sin(time * 2.4 + m.phase) * 0.7;
    }
    A.flags.forEach((f, i) => { const p = f.geometry.attributes.position; for (let k = 0; k < p.count; k++) { const x = p.getX(k); p.setZ(k, Math.sin(time * 6 - x * 1.4 + i) * 0.12 * x); } p.needsUpdate = true; });
    void clamp;
  },
};
