// World: Barbara's Gallery (Gudde Rutsch!, Wantermaart Cup 4 of 4). A miners' diorama of the Minett, the red-ore
// country in the south, on Saint Barbara's Day (4 December, the miners' patron). Toy rally cars race on red gravel
// round the pit: through a timbered gallery lit by miners' lamps, across two rails where ore tubs roll past one after
// another (thread the gap), by the quarry face where a charge goes off every so often (the horn warns, the blast
// shoves), over a slag-heap jump and through red mud. Saint Barbara stands in her niche with candles, the headframe
// turns its wheels, and the blast furnaces of Belval glow at the back.
import { tmTools, blast, mod, cueOK } from './timemachine-kit.js';
import { xmasTools } from './xmas-kit.js';
import { loadProps } from '../props.js';
import { pour, joined } from '../liquids.js';

const TRACK = [
  [-130, 86], [-50, 90], [40, 88], [108, 78], [146, 50], [150, 10], [132, -22], [98, -30], [66, -10], [40, 16], [4, 30],
  [-30, 18], [-44, -12], [-28, -42], [6, -58], [60, -62], [112, -60], [142, -72], [142, -94], [112, -106], [20, -104],
  [-70, -100], [-130, -88], [-158, -50], [-160, 10], [-152, 58],
];
const W = 15, PI = Math.PI, TAU = PI * 2, START = 40;
const TB = { w: 372, d: 256 };
// ore tubs rolling across the road on two rails: x of the rail, z from..to, speed, seconds between tubs
const RAILS = [
  { x: 24, z0: 50, z1: 122, speed: 15, gap: 3.6, phase: 0.5 },
  { x: -24, z0: -66, z1: -124, speed: 15, gap: 3.6, phase: 2.2 },
];
const tubsOf = (R) => Math.ceil(Math.abs(R.z1 - R.z0) / (R.speed * R.gap)) + 1;
// tub k of rail R at time t: z along the rail, or null while it is out of sight (waiting its turn)
function tubZ(R, k, t) {
  const n = tubsOf(R), d = mod(R.speed * (t - R.phase) + k * R.speed * R.gap, n * R.speed * R.gap), len = Math.abs(R.z1 - R.z0);
  return d <= len ? R.z0 + Math.sign(R.z1 - R.z0) * d : null;
}
// the quarry charge beside the west straight
const SHOT = { period: 14, warn: 2.4, phase: 6, r: 12, force: 15 };
const shotU = (t) => mod(t - SHOT.phase, SHOT.period);

let A = null;

export default {
  id: 'barbara',
  name: "Barbara's Gallery",
  blurb: 'Rally cars in a red-ore mine on Saint Barbara\'s Day: ore tubs crossing, a timbered gallery and a blast.',
  vehicle: 'rally',
  seed: 704,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -TB.w / 2, maxX: TB.w / 2, minZ: -TB.d / 2, maxZ: TB.d / 2 },
  fallOffEdges: true,
  floorY: -76,
  offCourse: 16,
  offroad: { kind: 'slow', margin: 1.5 },
  skidColor: 0x4a1e12,
  dustColor: 0xb0603a,
  wetColors: { water: 0x6a3822, mud: 0x4e1c10 }, // tracks that wheels carry out of the seep and the red mud
  headlights: { intensity: 60, distance: 54, angle: 0.62, color: 0xfff0d8 },
  dust: {
    normal: { color: 0xb86a44, size: 1.0, life: 0.55, up: 2, grav: 5, alpha: 0.45, grow: 2.2, rate: 1.0 },
    slow: { color: 0x8a4428, size: 1.1, life: 0.6, up: 2.6, grav: 7, alpha: 0.6, grow: 2.2, rate: 1.4 },
    sticky: { color: 0x6a2a18, size: 0.7, life: 0.4, up: 2, grav: 20, alpha: 0.85, grow: 1, rate: 1.4 },
    rough: { color: 0xa87a5a, size: 0.7, life: 0.4, up: 3, grav: 16, alpha: 0.6, grow: 1.2, rate: 1.4 },
  },
  lighting: {
    sunDir: [0.3, 1, 0.5], sunColor: 0xffc79a, sunIntensity: 1.15,
    hemiSky: 0x8a7a8a, hemiGround: 0x3a2018, hemiIntensity: 0.55,
    envIntensity: 0.35, exposure: 1.0, background: 0x140c0a, shadowRadius: 2.6,
  },
  noGrid(track) {
    const out = RAILS.map((R) => { const s = track.nearest(R.x, R.z0 < 0 ? -103 : 89).s; return [s - 24, s + 10]; });
    const s = track.nearest(-160, 10).s; out.push([s - 20, s + 14]);
    return out;
  },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, wedge, table, startLine, edges, scatter, sAt } = TM;
    const X = xmasTools(TM);
    A = { haz: [], tubs: [], lamps: [], flames: [], prevU: null, wheels: [], shot: null, tubIm: null, pool: null, fire: null, m4: new T.Matrix4() };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true });
    const plain = K.std({ color: 0xffffff, roughness: 0.9 });
    const iron = K.metal(0xffffff, 0.5, { vertexColors: true });
    // objects from Blender (_dev/props/barbara.py, xmas.py); without them the simple versions below
    const BL = K.simpleProps ? null : await loadProps('barbara xmas', K.group);
    TM.use(BL);
    const ROCK = [0x8c4530, 0x9e5c42, 0x6c3426, 0x80503e], STONES = ['stone1', 'stone2', 'stone3', 'stone4'];

    // ---------------- the ground: red ore earth on a plinth ----------------
    table({ w: TB.w, d: TB.d, wood: [0x4a3020, 0x2a1a10, 0x6a4830], floorA: '#2a2422', floorB: '#1e1a18' });
    if (BL) earth(K, BL);
    else {
      const e = TX.mottledTextures({ size: 512, a: 0x8a3a22, b: 0x6a2616, seed: 41, period: 22, bump: 2.6 });
      for (const t of Object.values(e)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(6, 4.2); }
      K.mesh(new T.PlaneGeometry(TB.w - 4, TB.d - 4), K.std({ map: e.map, normalMap: e.normalMap, normalScale: new T.Vector2(0.9, 0.9), roughness: 0.95 }), 0, 0.02, 0, { rx: -PI / 2, cast: false });
      const gv = TX.mottledTextures({ size: 256, a: 0xc07a52, b: 0xa86040, seed: 43, period: 6, bump: 1.6 });
      for (const t of Object.values(gv)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(1.5, 1); }
      K.ribbon({ mat: K.std({ map: gv.map, normalMap: gv.normalMap, normalScale: new T.Vector2(0.6, 0.6), roughness: 0.95 }), y: 0.07, vScale: 12 });
    }
    {
      const bit = (p) => ({ x: p.x + r.range(-0.5, 0.5), y: 0.25, z: p.z + r.range(-0.5, 0.5), ry: r() * 6, rx: r() * 3, s: r.range(0.6, 1.5), color: r.pick([0x6a2a18, 0x8a4a30, 0x5a3a30, 0x9a6a4a]) });
      if (BL) {
        const rr = K.rng(3), list = []; for (const side of [-1, 1]) track.edgePoints(side, 2.4, 0.7).forEach((p) => { const o = bit(p); if (rr() < 0.72) list.push({ x: o.x, y: 0.1, z: o.z, ry: o.ry, s: o.s * 0.66, color: ROCK[Math.floor(rr() * 4)] }); });
        BL.many(STONES, list, { cell: 130, cast: false });
      } else edges(G.ico(0.7), plain, 2.4, 0.7, bit, { cast: true });
      startLine(START, 0.1, '#1d1d1d', '#f2e6c8');
    }

    // ---------------- the gallery: timber frames over the inner loop, a miner's lamp on every other one ----------------
    {
      const s0 = sAt(98, -30), s1 = sAt(60, -62), posts = [], beams = [], frames = [], glows = [];
      const pool = TX.makeCanvas(128), pg = pool.getContext('2d'), gr = pg.createRadialGradient(64, 64, 0, 64, 64, 64);
      gr.addColorStop(0, 'rgba(255,196,110,0.55)'); gr.addColorStop(0.6, 'rgba(255,170,80,0.16)'); gr.addColorStop(1, 'rgba(255,170,80,0)');
      pg.fillStyle = gr; pg.fillRect(0, 0, 128, 128);
      const poolMat = new T.MeshBasicMaterial({ map: TX.toTexture(pool, { wrap: false }), transparent: true, blending: T.AdditiveBlending, depthWrite: false });
      let k = 0;
      for (let s = s0 + 6; s < s1 - 4; s += 17, k++) {
        const p = track.at(s), half = W / 2 + 1.4;
        for (const sd of [-1, 1]) {
          const x = p.x + p.nx * sd * half, z = p.z + p.nz * sd * half;
          posts.push({ x, y: 4.6, z, ry: r() * 0.3, color: 0x6a4a2a });
          K.circle(x, z, 0.75, 9, { mat: 'wood' });
        }
        beams.push(P(G.cyl(0.6, 0.6, half * 2 + 2.4, 7), 0x7a5632, p.x, 9.4, p.z, { ry: -p.angle + PI / 2, rz: PI / 2, order: 'YXZ' }));
        if (BL) { frames.push({ x: p.x, y: 9.4, z: p.z, ry: -p.angle + PI / 2 }); if (k % 2 === 0) glows.push({ x: p.x, y: 0.16, z: p.z, ry: k }); }
        else if (k % 2 === 0) {
          const lamp = K.mesh(new T.SphereGeometry(0.6, 10, 8), K.std({ color: 0xffd27a, emissive: 0xffb04a, emissiveIntensity: 2.4, roughness: 0.4 }), p.x, 7.6, p.z, { cast: false });
          const gl = K.mesh(new T.PlaneGeometry(30, 30), poolMat, p.x, 0.16, p.z, { rx: -PI / 2, cast: false }); gl.renderOrder = 2;
          toy([P(G.cyl(0.06, 0.06, 1.4, 4), 0x2a2a2a, 0, 8.7, 0), P(G.cyl(0.5, 0.7, 0.5, 8), 0x8a6a2a, 0, 8.1, 0)], iron, p.x, 0, p.z);
          A.lamps.push({ lamp, gl, ph: k });
        }
      }
      if (BL) {
        BL.many('post', posts.map((o) => ({ ...o, y: 0, color: undefined })), { cell: 0, plain: true }); BL.many('beam', frames, { cell: 0, plain: true }); BL.many('pitlamp', glows.map((o) => ({ ...o, y: 0 })), { cell: 0, cast: false });
        A.pool = poolMat; K.instances(new T.PlaneGeometry(30, 30).rotateX(-PI / 2), poolMat, glows, { cast: false, receive: false }).renderOrder = 2;
      } else {
        K.instances(new T.CylinderGeometry(0.6, 0.7, 9.2, 7), plain, posts, { colors: true });
        toy(beams, matte);
      }
      // rock on both sides of the gallery: dark red lumps beyond the posts
      const rocks = [];
      for (let s = s0; s < s1; s += 5) for (const sd of [-1, 1]) {
        const p = track.place(s, sd * (W / 2 + r.range(4.5, 9)));
        if (!K.offRoad(p.x, p.z, 3.4)) continue;
        rocks.push({ x: p.x, y: r.range(0, 1.5), z: p.z, s: r.range(2, 4.4), sy: r.range(0.7, 1.3), ry: r() * 6, rx: r() * 3, color: r.pick([0x4a1e14, 0x5a2a1a, 0x3a1a14, 0x6a3222]) });
      }
      if (BL) BL.many(['crag1', 'crag2', 'crag3'], rocks.filter((o) => !(o.z < -67 && Math.min(Math.abs(o.x - 36), Math.abs(o.x - 64)) < 7)).map((o, i) => ({ x: o.x, y: -0.1, z: o.z, ry: o.ry, s: o.s * 0.95, sy: 0.45 + 0.5 * o.sy, color: ROCK[i % 4] })), { cell: 80 });
      else K.instances(G.ico(1), K.std({ color: 0xffffff, roughness: 1, flatShading: true }), rocks, { colors: true });
      // a seep of water on the gallery floor (slick)
      const q = track.place(sAt(-36, 2), 2.5), sp = K.spill(q.x, q.z, 5.2, K.liquid(0x4a3a36, { roughness: 0.03, transparent: true, opacity: 0.7 }), { lump: 0.45, stretch: 1.7, angle: 1.3, thick: 0.06, y: 0.1 });
      K.surface('slick', { poly: sp.poly, liquid: 'water' });
      if (BL) { sp.mesh.removeFromParent(); pour(K, [{ poly: joined([sp.poly], q.x, q.z, 90, 0), x: q.x, z: q.z, y: 0.1, h: 0.28, near: true }], 'water', { look: 'melt', envMapIntensity: 1.2 }); }
    }

    // ---------------- the two rails and their ore tubs ----------------
    let count = 0;
    RAILS.forEach((R, ri) => {
      const zc = (R.z0 + R.z1) / 2, len = Math.abs(R.z1 - R.z0), dir = Math.sign(R.z1 - R.z0);
      if (BL) { BL.place(`track${len + 8}`, R.x, 0, zc).castShadow = false; BL.place('bunker', R.x, 0, R.z0 - dir * 5.5, { ry: dir > 0 ? 0 : PI }); BL.place('mouth', R.x, 0, R.z1, { ry: dir > 0 ? PI : 0 }); }
      else for (const dx of [-1.5, 1.5]) K.mesh(new T.BoxGeometry(0.45, 0.4, len + 8), K.metal(0x7a7e86, 0.4), R.x + dx, 0.3, zc, { cast: false });
      const sl = [];
      for (let z = Math.min(R.z0, R.z1) - 2; z <= Math.max(R.z0, R.z1) + 2; z += 3.2) sl.push({ x: R.x, y: 0.14, z });
      if (!BL) K.instances(new T.BoxGeometry(5.4, 0.3, 1), K.std({ color: 0x4a3222, roughness: 0.9 }), sl, { cast: false });
      // where they come from: a loading chute; where they go: a tipple at the table's edge
      if (!BL) toy([P(G.box(9, 9, 7), 0x5a3a22, 0, 4.5, 0), P(G.box(10, 0.8, 8), 0x3a3a40, 0, 9.4, 0), P(G.box(6, 5, 1), 0x1a1210, 0, 2.6, dir * 3.6), P(G.box(4, 0.6, 6), 0x7a7e86, 0, 7, dir * 5, { rx: -dir * 0.6 })], matte, R.x, 0, R.z0 - dir * 5.5);
      K.box(R.x, R.z0 - dir * 5.5, 4.5, 3.5, 0, 10, { mat: 'metal' });
      const road = track.at(sAt(R.x, dir > 0 ? 89 : -103));
      // warning lights each side of the crossing
      const lights = [];
      for (const sd of [-1, 1]) {
        const x = R.x + sd * 6.5, z = road.z - dir * (W / 2 + 2.2);
        toy([P(G.cyl(0.3, 0.4, 7, 6), 0xf2ede4, 0, 3.5, 0), P(G.box(3.2, 0.45, 0.45), 0xc8283a, 0, 5, 0, { rz: 0.7 }), P(G.box(3.2, 0.45, 0.45), 0xc8283a, 0, 5, 0, { rz: -0.7 })], paint, x, 0, z, 0, { model: 'crossing' });
        lights.push(K.mesh(new T.SphereGeometry(0.6, 10, 8), K.std({ color: 0x5a1010, emissive: 0xff2a1a, emissiveIntensity: 0, roughness: 0.4 }), x, 7.4, z, { cast: false }));
        K.circle(x, z, 0.6, 8, { mat: 'metal' });
      }
      const n = tubsOf(R), tubs = [];
      for (let k = 0; k < n; k++) {
        const m = BL ? null : toy([
          P(G.box(4.6, 0.5, 6.4), 0x3a3a40, 0, 1.3, 0), P(G.box(4.8, 3, 6), 0x8a3a2a, 0, 3, 0), P(G.box(5.0, 0.4, 6.2), 0x5a2a20, 0, 4.6, 0),
          ...[...Array(7)].map((_, i) => P(G.ico(1.1), [0x7a2e1c, 0x9a4a2a, 0x5a2a20][i % 3], (i % 3 - 1) * 1.3, 5 + (i % 2) * 0.5, (i - 3) * 0.8)),
          ...[-2, 2].flatMap((z) => [P(G.cyl(0.9, 0.9, 5.2, 10), 0x1d1d1d, 0, 0.9, z, { rz: PI / 2 })]),
        ], paint);
        const sh = BL ? null : K.contact(0, 0, 3.4, 4.2, 0.4);
        tubs.push({ m, sh, i: count++ });
        K.mover({ mat: 'metal', type: 'box', hw: 3.2, hd: 2.5, h: 6 }, (t) => { const z = tubZ(R, k, t); return { x: z == null ? 9999 : R.x, z: z == null ? 9999 : z, angle: PI / 2 }; });
      }
      A.tubs.push({ R, tubs, lights, roadZ: road.z });
      const busy = (t) => { for (let k = 0; k < n; k++) { const z = tubZ(R, k, t); if (z != null && Math.abs(z - road.z) < W / 2 + 4.2) return true; } return false; };
      A.haz.push({ s: sAt(R.x, road.z), lo: -W / 2, hi: W / 2, warn: 'Ore tubs crossing', busy });
      A.tubs[ri].busy = busy;
    });
    if (BL) { A.tubIm = ['tub', 'axle'].map((n, i) => BL.many(n, Array(count * (i + 1)).fill({ x: 0, z: 0 }), { cell: 0, plain: true, cast: !i })[0]); for (const im of A.tubIm) im.frustumCulled = false; }

    // ---------------- the quarry face and its charge, on the inside of the west straight ----------------
    {
      const s = sAt(-160, 10), c0 = track.at(s), face = [];
      // the face stands on the inside of the road (towards the middle of the table)
      const side = c0.nx * -c0.x + c0.nz * -c0.z > 0 ? 1 : -1, inx = side * c0.nx, inz = side * c0.nz;
      const c = track.place(s, side * (W / 2 + 4.5));
      for (let i = 0; i < 30; i++) { const a = r.range(-22, 22), d = r.range(1, 11); face.push({ x: c.x + inx * d + c0.tx * a, y: r.range(0, 1.5) + d * 0.35, z: c.z + inz * d + c0.tz * a, s: r.range(2.4, 5), sy: r.range(0.8, 1.5), ry: r() * 6, rx: r() * 3, color: r.pick([0x7a2e1c, 0x8a3a22, 0x5a2216, 0x9a4a2a]) }); }
      if (BL) BL.place('face', c.x, 0, c.z, { ry: (side > 0 ? 0 : PI) - c0.angle });
      else K.instances(G.ico(1), K.std({ color: 0xffffff, roughness: 1, flatShading: true }), face, { colors: true });
      K.capsule(c.x + inx * 6 - c0.tx * 18, c.z + inz * 6 - c0.tz * 18, c.x + inx * 6 + c0.tx * 18, c.z + inz * 6 + c0.tz * 18, 4, 8);
      const hx = c.x, hz = c.z;
      toy([P(G.cyl(0.35, 0.35, 3, 6), 0xc8283a, 0, 1.5, 0), P(G.cyl(0.35, 0.35, 3, 6), 0xc8283a, 0.8, 1.5, 0.3), P(G.cyl(0.35, 0.35, 3, 6), 0xc8283a, -0.6, 1.5, 0.6), P(G.cyl(0.05, 0.05, 2, 4), 0x1d1d1d, 0, 3.6, 0.2, { rz: 0.4 })], paint, hx, 0, hz, 0, { model: 'charge' });
      const lamp = K.mesh(new T.SphereGeometry(0.8, 10, 8), K.std({ color: 0x6a4a10, emissive: 0xffa21a, emissiveIntensity: 0, roughness: 0.4 }), hx, 5.2, hz, { cast: false });
      if (!BL) toy([P(G.cyl(0.25, 0.3, 4.6, 5), 0x8a8e96, 0, 2.3, 0)], iron, hx, 0, hz + 1.8);
      const fl = K.mesh(new T.SphereGeometry(1, 14, 10), new T.MeshBasicMaterial({ color: 0xffe0a0, transparent: true, opacity: 0, depthWrite: false }), hx, 2, hz, { cast: false });
      A.shot = { x: hx, z: hz, s, lamp, fl, cx: track.at(s).x, cz: track.at(s).z };
      // a warning board
      if (BL) BL.place('shotsign', c.x + inx * 3 + c0.tx * 29, 0, c.z + inz * 3 + c0.tz * 29).castShadow = false;
      else TM.flat(c.x + inx * 2 + c0.tx * 27, c.z + inz * 2 + c0.tz * 27, 12, 6, (g, w, h) => { g.fillStyle = '#f2c23a'; g.fillRect(0, 0, w, h); g.strokeStyle = '#1d1d1d'; g.lineWidth = h * 0.08; g.strokeRect(0, 0, w, h); g.fillStyle = '#1d1d1d'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.5)}px "Lilita One", sans-serif`; g.fillText('SCHÉISSEN!', w / 2, h * 0.55, w * 0.9); }, { y: 0.1, px: 256 });
      A.haz.push({ s, lo: -W / 2, hi: W / 2, warn: 'Blasting', busy: (t) => { const u = shotU(t); return u > SHOT.period - 0.5 || u < 0.35; } });
    }

    // ---------------- the slag-heap jump on the north straight; red mud (sticky), loose gravel (rough) ----------------
    {
      const s = sAt(70, -105), len = 9, h = 2.5, p = track.at(s);
      K.ramp(p.x, p.z, p.angle, len, W + 1, h, 0);
      if (BL) BL.place('slagramp', p.x, 0.04, p.z, { ry: -p.angle });
      else K.mesh(wedge(len, h, 0.8, W + 1), K.std({ color: 0x4a4448, roughness: 1 }), p.x, 0.05, p.z).rotation.y = -p.angle;
      const heap = [];
      for (let i = 0; i < 40; i++) { const q = track.place(s + r.range(-5, 5), r.range(-1, 1) * (W / 2 + 4)); if (Math.abs(track.distTo(q.x, q.z).dist) > W / 2 + 0.5) heap.push({ x: q.x, y: r.range(0, 1.4), z: q.z, s: r.range(1, 2.4), ry: r() * 6, rx: r() * 3, color: r.pick([0x3a363a, 0x4a4448, 0x5a5054]) }); }
      if (BL) BL.many('crag1', heap.map((o, i) => ({ x: o.x, y: -0.1, z: o.z, ry: o.ry, s: o.s * 0.8, color: [0x57525a, 0x6a646c, 0x48444c][i % 3] })), { cell: 0 });
      else K.instances(G.ico(1), K.std({ color: 0xffffff, roughness: 1, flatShading: true }), heap, { colors: true });
    }
    const mud = [];
    for (const [x, z, lat, rad, ang, kind, col] of [[76, 84, 3, 5.4, 0.2, 'sticky', 0x5a1e12], [148, 30, -3, 5.6, 1.4, 'sticky', 0x5a1e12], [142, -84, 0, 7.5, 1.5, 'rough', 0xb89a7a], [-100, -95, 2, 5, 0.2, 'sticky', 0x5a1e12]]) {
      const p = track.place(sAt(x, z), lat);
      const sp = K.spill(p.x, p.z, rad, kind === 'rough' ? K.std({ color: col, roughness: 1 }) : K.liquid(col, { roughness: 0.2 }), { lump: 0.5, stretch: 1.5, angle: ang, thick: 0.1, y: 0.1 });
      K.surface(kind, { poly: sp.poly, liquid: kind === 'sticky' ? 'mud' : undefined });
      if (!BL) continue;
      sp.mesh.removeFromParent();
      if (kind === 'sticky') mud.push({ poly: joined([sp.poly], p.x, p.z, 90, 0), x: p.x, z: p.z, y: 0.11, h: 0.42, near: true }); else gravel(K, BL, sp.poly, p, STONES);
    }
    if (BL) pour(K, mud, 'mud', { color: new T.Color(1.7, 0.74, 0.55), envMapIntensity: 1.2 });

    // ---------------- Saint Barbara in her niche, with candles; "Gléck op!" ----------------
    {
      const bx = -60, bz = 62;
      if (BL) BL.place('shrine', bx, 0, bz);
      else {
      toy([P(G.cyl(8, 9, 2, 16), 0x6a6258, 0, 1, 0)], matte, bx, 0, bz);
      // the niche: the back half of a rock shell, open towards the camera
      const rock = K.std({ color: 0x5a2a1a, roughness: 1, side: T.DoubleSide });
      K.mesh(new T.CylinderGeometry(7.4, 7.4, 13, 18, 1, true, PI / 2, PI), rock, bx, 8.5, bz - 0.5);
      K.mesh(new T.SphereGeometry(7.4, 18, 8, PI, PI, 0, PI / 2), rock, bx, 15, bz - 0.5);
      // the saint: red cloak over white, a crown, her tower in one hand and a palm in the other
      toy([P(G.cyl(1.6, 2.6, 8, 12), 0xf2ede2, 0, 6, 0), P(G.cyl(1.9, 3, 7.4, 12, true), 0xb8162b, 0, 6.2, -0.3), P(G.sph(1.3, 10), 0xf1c7a4, 0, 11, 0), P(G.cyl(1.2, 1.35, 0.9, 8), 0xe8b93a, 0, 12.3, 0), P(G.sph(1.4, 10), 0x6a4020, 0, 10.9, -0.5, { sy: 1.2 }),
        P(G.cyl(0.9, 1, 3, 8), 0xcfc4b0, 2.6, 7.4, 1), P(G.cone(1.1, 1.2, 8), 0x3a4458, 2.6, 9.5, 1), P(G.box(0.2, 5, 0.9), 0x2f8a4a, -2.6, 8, 1, { rz: 0.2 })], paint, bx, 2, bz);
      }
      if (BL) {
        const L = [-5, -3.2, 3.2, 5].map((dx) => { const h = 3 + Math.abs(dx) * 0.3, x = bx + dx, z = bz + 4.6; K.circle(x, z, 0.8, h, { mat: 'soft' }); return { x, y: 2, z, s: 0.6 / 1.4, sy: h / 9 / (0.6 / 1.4), color: 0xf2e6c8, top: h + (h / 9) * 0.35 + 2.45 }; });
        BL.many('candle', L, { cell: 0 }); A.fire = { L, im: BL.many('flame', L, { cell: 0, cast: false })[0] };
      } else for (const dx of [-5, -3.2, 3.2, 5]) { const c = X.candle(K, bx + dx, bz + 4.6, 3 + Math.abs(dx) * 0.3, 0.6, 0xf2e6c8); c.body.position.y = 2; c.flame.position.y += 2; A.flames.push(c.flame); }
      K.circle(bx, bz, 9, 18); K.contact(bx, bz, 11, 10, 0.45);
      if (!BL) TM.flat(bx, bz + 14, 26, 6.5, (g, w, h) => { g.fillStyle = '#2a1a14'; g.fillRect(0, 0, w, h); g.strokeStyle = '#e8b93a'; g.lineWidth = h * 0.07; g.strokeRect(h * 0.1, h * 0.1, w - h * 0.2, h * 0.8); g.fillStyle = '#ffd84a'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.56)}px "Lilita One", sans-serif`; g.fillText('GLÉCK OP!  ·  4.12.', w / 2, h * 0.55, w * 0.9); }, { y: 0.1, px: 512 });
      // miners with helmets and lamps gathered before her
      const miner = (col) => [P(G.cyl(0.8, 1.1, 2.6, 8), col, 0, 1.3, 0), P(G.sph(0.75, 8), 0xf1c7a4, 0, 3.2, 0), P(G.sph(0.85, 8), 0xf2c23a, 0, 3.6, 0, { sy: 0.6 }), P(G.sph(0.25, 6), 0xfff2b0, 0, 3.7, 0.8)];
      for (const [dx, dz, a, col] of [[-12, 8, 0.6, 0x2c4a8a], [-8, 12, 0.3, 0x3a3a40], [9, 10, -0.5, 0x2c4a8a], [13, 6, -0.9, 0x5a3a22], [0, 13, 0, 0x3a3a40]]) if (!BL && X.clear(K, bx + dx, bz + dz, 1.6)) toy(miner(col), paint, bx + dx, 0, bz + dz, a + PI);
      if (BL) [[[-13.4, 5.6, 0x3a5a9a], [9.6, 8.8, 0x4a4c56]], [[-9.6, 8.8, 0x4a4c56], [13.4, 5.6, 0x8a5a36], [-15.6, 1.4, 0x3a5a9a]]].forEach((L, k) => BL.many(`miner${k + 1}`, L.map(([dx, dz, color]) => ({ x: bx + dx, z: bz + dz, ry: Math.atan2(-dx, -dz), color })), { cell: 0 }));
    }

    // ---------------- the headframe, the furnaces of Belval, stores ----------------
    {
      const hx = -104, hz = -46;
      if (X.clear(K, hx, hz, 12)) {
        // a riveted steel tower over the shaft: four legs, cross-braced, two back-stays towards the winding house,
        // and on top the two sheave wheels (spoked, turning) in their bearings
        const parts = [], st = 0x7a8694, dk = 0x4a525e;
        for (const [x, z] of [[-6, -5], [6, -5], [-6, 5], [6, 5]]) parts.push(P(G.box(0.9, 30, 0.9), st, x * 0.75, 15, z * 0.75, { rz: -x * 0.012, rx: z * 0.012 }));
        for (const y of [8, 16, 24]) parts.push(P(G.box(10, 0.6, 0.6), st, 0, y, -3.7), P(G.box(10, 0.6, 0.6), st, 0, y, 3.7), P(G.box(0.6, 0.6, 8), st, -4.4, y, 0), P(G.box(0.6, 0.6, 8), st, 4.4, y, 0));
        for (const y of [4, 12, 20]) for (const z of [-3.7, 3.7]) for (const sd of [-1, 1]) parts.push(P(G.box(12, 0.35, 0.35), dk, 0, y, z, { rz: sd * 0.73 }));
        for (const y of [12, 20]) for (const x of [-4.4, 4.4]) for (const sd of [-1, 1]) parts.push(P(G.box(0.35, 0.35, 10.6), dk, x, y, 0, { rx: sd * 0.82 }));
        for (const z of [-3, 3]) parts.push(P(G.box(1, 35, 1), st, 12.6, 14.6, z, { rz: 0.44 }));
        for (const [x, y] of [[9.6, 21], [14.4, 11]]) parts.push(P(G.box(0.5, 0.5, 6.4), dk, x, y, 0));
        parts.push(P(G.box(13, 0.8, 9.4), dk, 0, 30.3, 0), P(G.box(13.6, 0.25, 0.25), st, 0, 32.2, 4.6), P(G.box(13.6, 0.25, 0.25), st, 0, 32.2, -4.6));
        for (const x of [-6.6, 6.6]) for (const z of [-4.6, 4.6]) parts.push(P(G.box(0.25, 2, 0.25), st, x, 31.4, z));
        for (const z of [-3.9, -0.9, 0.9, 3.9]) for (const sd of [-1, 1]) parts.push(P(G.box(0.5, 6.2, 0.5), st, sd * 1.9, 33.2, z, { rz: sd * 0.34 }));
        parts.push(P(G.cyl(0.45, 0.45, 9, 10), dk, 0, 35.9, 0, { rx: PI / 2 }));
        // the ropes: down the shaft from one side of the wheels, away along the back-stays from the other
        for (const z of [-2.4, 2.4]) parts.push(P(G.cyl(0.12, 0.12, 30, 6), 0x1d1d1d, -4.3, 21, z), P(G.cyl(0.12, 0.12, 40, 6), 0x1d1d1d, 12.4, 19.6, z, { rz: 0.46 }));
        parts.push(P(G.box(12, 6, 10), 0x8a3a2a, 0, 3, 0), P(G.box(12.6, 0.5, 10.6), 0x5a2a20, 0, 6.2, 0), P(G.box(3, 4, 0.3), 0x1d1d1d, 0, 2, 5.05));
        if (BL) BL.place('headframe', hx, 0, hz); else toy(parts, K.std({ color: 0xffffff, roughness: 0.55, metalness: 0.35, vertexColors: true }), hx, 0, hz);
        const wheel = [P(G.tor(4.3, 0.42, TAU, 28), 0xb8483a, 0, 0, 0), P(G.tor(3.7, 0.16, TAU, 28), 0x5a2a20, 0, 0, 0), P(G.cyl(0.9, 0.9, 1, 12), 0x3a3e46, 0, 0, 0, { rx: PI / 2 })];
        for (let i = 0; i < 4; i++) wheel.push(P(G.box(8.2, 0.34, 0.3), 0xd8dee6, 0, 0, 0, { rz: (i * PI) / 4 }));
        const wg = TM.geoOf(wheel), wm = K.std({ color: 0xffffff, roughness: 0.5, metalness: 0.3, vertexColors: true });
        if (BL) { const [im] = BL.many('sheave', [{ x: 0, z: -2.4 }, { x: 0, z: 2.4 }], { cell: 0 }); im.position.set(hx, 35.9, hz); A.wheels.push(im); }
        else for (const dz of [-2.4, 2.4]) A.wheels.push(K.mesh(wg, wm, hx, 35.9, hz + dz));
        K.box(hx, hz, 6, 5, 0, 30, { mat: 'metal' }); K.contact(hx, hz, 12, 9, 0.45);
      }
      // Belval: two blast furnaces with their stoves and a gas main
      for (const [fx, fz] of [[36, -83], [64, -83]]) {
        if (!X.clear(K, fx, fz, 8)) continue;
        if (BL) BL.place('furnace', fx, 0, fz);
        else toy([P(G.cyl(4.6, 6.4, 16, 14), 0x6a4a3a, 0, 8, 0), P(G.cyl(3.2, 4.6, 8, 14), 0x7a5a4a, 0, 20, 0), P(G.cyl(1.4, 1.4, 12, 8), 0x4a4e56, 0, 30, 0), P(G.tor(6.6, 0.4, TAU, 20), 0x3a3e46, 0, 12, 0, { rx: PI / 2 }), P(G.tor(5, 0.4, TAU, 20), 0x3a3e46, 0, 22, 0, { rx: PI / 2 }),
          P(G.cyl(1, 1, 22, 8), 0x4a4e56, 7, 16, 0, { rz: 0.5 }), P(G.cyl(2.4, 2.4, 14, 10), 0x5a3a2a, -8.4, 7, 2), P(G.sph(2.4, 10), 0x5a3a2a, -8.4, 14, 2)], matte, fx, 0, fz);
        const glow = K.mesh(BL ? new T.CircleGeometry(1.1, 18) : new T.SphereGeometry(1.6, 10, 8), K.std({ color: 0xff7a2a, emissive: 0xff5a1a, emissiveIntensity: 2.4 }), fx, BL ? 1.4 : 3.4, fz + (BL ? 7.83 : 5.6), { cast: false });
        if (BL && A.pool) { const g = K.mesh(new T.PlaneGeometry(20, 14).rotateX(-PI / 2), A.pool, fx, 0.1, fz + 11, { cast: false }); g.renderOrder = 2; }
        A.lamps.push({ lamp: glow, ph: fx });
        K.circle(fx, fz, 6.6, 34, { mat: 'metal' }); K.contact(fx, fz, 10, 9, 0.45);
      }
      // pit props stacked, a parked tub, sacks; three miners' houses with snow on the roofs
      for (const [x, z, a] of [[-120, 40, 0.3], [70, 44, -0.2], [118, 20, 1.2], [-70, -70, 0.1]]) {
        if (!X.clear(K, x, z, 6)) continue;
        toy([...Array(7)].map((_, i) => P(G.cyl(0.7, 0.7, 11, 7), [0x7a5632, 0x6a4a2a, 0x8a6238][i % 3], 0, 0.7 + Math.floor(i / 4) * 1.3, (i % 4) * 1.5 - 2.2 + Math.floor(i / 4) * 0.7, { rz: PI / 2 })), matte, x, 0, z, a, { model: 'propstack' });
        K.box(x, z, 5.5, 3, a, 3, { mat: 'wood' });
      }
      let homes = 0;
      // with models: no stones on the rails, before the tunnel mouths, on the boards or round the miners
      const taken = (x, z) => RAILS.some((R) => Math.abs(x - R.x) < 6 && z > Math.min(R.z0, R.z1) - 6 && z < Math.max(R.z0, R.z1) + 6) || Math.hypot(x + 60, z - 64) < 20 || Math.hypot(x + 143, z - 38) < 12 || Math.abs(x + 143) < 9 && Math.abs(z - 10) < 27;
      for (const [x, z, a] of [[-10, 62, 0.05], [84, 58, -0.1], [-166, 108, 0.2], [164, -110, -0.2], [100, 112, 0.1]]) {
        if (!X.clear(K, x, z, 9)) continue;
        if (BL) BL.place(`cite${(homes++ % 2) + 1}`, x, 0, z, { ry: -a, plain: true });
        else toy(X.chalet(13, 10, 8, 0x8a3a2a), K.std({ color: 0xffffff, roughness: 0.7, vertexColors: true, emissive: 0xffc070, emissiveIntensity: 0.35 }), x, 0, z, a);
        K.box(x, z, 6.5, 5, a, 12); K.contact(x, z, 9, 7.5, 0.35, a);
      }
      scatter(G.ico(0.8), K.std({ color: 0xffffff, roughness: 1, flatShading: true }), 150, [-180, 180, -122, 122], 3, (x, z) => { const o = { x, y: 0.3, z, s: r.range(0.5, 1.8), ry: r() * 6, rx: r() * 3, color: r.pick([0x6a2a18, 0x8a4a30, 0x4a1e14, 0x9a5a3a]) }; if (BL && taken(x, z)) o.s = 0; return o; }, { cast: false, model: 'stone1 stone3', cell: 0, room: [1, 1.6] });
      X.snowfall(K, [-180, 180, -122, 122], { flakes: 160, heaps: 30, margin: 4, ok: (x, z) => z > 40 || z < -70 || Math.abs(x) > 150 });
    }

    // ---------------- lumps of ore to shove about ----------------
    for (const [x, z] of [[-90, 88], [80, 82], [150, 20], [20, 26], [-40, -30], [100, -62], [0, -104], [-120, -90], [-160, -20], [-156, 44]]) {
      const p = track.place(sAt(x, z), r.range(-5, 5)), rad = r.range(1.3, 1.9);
      const color = r.pick([0x7a2e1c, 0x8a3a22, 0x9a4a2a]), m = K.add(BL ? new T.Group().add(BL.mesh('ore')) : new T.Mesh(new T.IcosahedronGeometry(rad, 0), K.std({ color, roughness: 1, flatShading: true })));
      if (BL) m.children[0].scale.setScalar(rad);
      K.physics.addDynamic({ x: p.x, z: p.z, r: rad, m: 0.5, h: rad * 2, mesh: m, friction: 5, baseY: rad });
    }
    if (BL) { TM.settle(); joinShadows(K); }
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.shot) return;
    const L = game.track.length, racing = game.state === 'race' || game.state === 'attract';
    // the charge: horn while the lamp flashes, then the blast shoves what is near
    const u = shotU(time), pu = A.prevU, S = A.shot;
    A.prevU = u;
    if (pu != null && cueOK(game) && pu < SHOT.period - SHOT.warn && u >= SHOT.period - SHOT.warn) game.sound.cue('toot', { x: S.x, z: S.z, game });
    if (pu != null && pu > u && racing) {
      blast(game, S.x, S.z, SHOT.r, SHOT.force, { shake: 0.5, stun: 0.3 });
      S.hit = time;
      if (cueOK(game)) { game.sound.cue('clank', { x: S.x, z: S.z, game }); game.sound.noiseBurst(0.5, { freq: 160, vol: 0.35 }); }
    }
    for (const h of A.haz) if (h.busy(time)) for (const e of game.cars) { const d = (((h.s - e.trackS) % L) + L) % L; if (d < 28 && d > 0) e.holdT = 0.25; }
  },

  animate(time) {
    if (!A || !A.shot) return;
    for (const { R, tubs, lights, busy } of A.tubs) {
      tubs.forEach((tb, k) => {
        const z = tubZ(R, k, time);
        if (A.tubIm) {
          const [body, axles] = A.tubIm, y = 0.5 + Math.abs(Math.sin((z ?? 0) * 0.9)) * 0.05, { m4 } = A;
          if (z == null) { m4.makeScale(0, 0, 0); body.setMatrixAt(tb.i, m4); axles.setMatrixAt(tb.i * 2, m4); axles.setMatrixAt(tb.i * 2 + 1, m4); return; }
          body.setMatrixAt(tb.i, m4.makeTranslation(R.x, y, z));
          for (const e of [0, 1]) axles.setMatrixAt(tb.i * 2 + e, m4.makeRotationX(z / 0.84).setPosition(R.x, 1.34, z + (e ? 1.9 : -1.9)));
          return;
        }
        tb.m.visible = tb.sh.visible = z != null;
        if (z != null) { tb.m.position.set(R.x, 0.3 + Math.abs(Math.sin(z * 0.9)) * 0.08, z); tb.sh.position.set(R.x, 0.12, z); }
      });
      const warn = busy(time + 1.2) || busy(time);
      lights.forEach((l, i) => { l.material.emissiveIntensity = warn ? ((Math.floor(time * 3) + i) % 2 ? 2.4 : 0.2) : 0; });
    }
    if (A.tubIm) for (const im of A.tubIm) im.instanceMatrix.needsUpdate = true;
    if (A.pool) A.pool.opacity = 0.86 + 0.10 * Math.sin(time * 5.1) * Math.sin(time * 2.3);
    const u = shotU(time), S = A.shot, warn = u > SHOT.period - SHOT.warn;
    S.lamp.material.emissiveIntensity = warn ? (Math.floor(time * 7) % 2 ? 2.6 : 0.3) : 0;
    const since = S.hit != null ? time - S.hit : 9;
    S.fl.material.opacity = since < 0.5 ? 0.8 * (1 - since / 0.5) : 0;
    S.fl.scale.setScalar(since < 0.5 ? 2 + since * 22 : 0.001);
    A.lamps.forEach((l) => { l.lamp.material.emissiveIntensity = 2.1 + 0.5 * Math.sin(time * 5.1 + l.ph) * Math.sin(time * 2.3 + l.ph * 2); if (l.gl) l.gl.material.opacity = 0.9; });
    A.wheels.forEach((w) => { w.rotation.z = time * 1.4; });
    if (A.fire) A.fire.L.forEach((o, i) => { const k = 1 + 0.12 * Math.sin(time * 13 + i * 2) + 0.08 * Math.sin(time * 23 + i); A.fire.im.setMatrixAt(i, A.m4.makeScale(1.15 * k, 1.18 * k, 1.15 * k).setPosition(o.x, o.top, o.z)); A.fire.im.instanceMatrix.needsUpdate = true; });
    for (const f of A.flames) { const k = 1 + 0.12 * Math.sin(time * 13 + f.id) + 0.08 * Math.sin(time * 23); f.scale.set(k, 1.9 * k, k); }
  },
};

// ---------------- the table with models: ground, road and gravel coloured point by point, their grain comes from the shader ----------------

const waves = (x, z) => (Math.sin(x * 0.071 + z * 0.043 + 1) + Math.sin(x * -0.052 + z * 0.088 + 2.1) + Math.sin(x * 0.133 - z * 0.107 + 4) + Math.sin(x * 0.031 + z * 0.171 + 5.3)) / 4; // about -1 to 1
const smooth = (a, b, v) => { const t = Math.min(1, Math.max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t); };

// colours for a dressed mesh, one per corner: fn(i) -> THREE.Color
function tintAll(T, mesh, fn) { const a = mesh.geometry.attributes.aCol, c = new T.Color(), v = {}; for (let i = 0; i < a.count; i++) { c.set(0, 0, 0); fn(i, c); c.getRGB(v, T.SRGBColorSpace); a.array[i * 4] = v.r * 255; a.array[i * 4 + 1] = v.g * 255; a.array[i * 4 + 2] = v.b * 255; } }

function flatMesh(T, pos, idx, up = true) {
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
  let y = 0; for (let i = 1; i < g.attributes.normal.array.length; i += 3) y += g.attributes.normal.array[i];
  if ((y < 0) === up) { for (let i = 0; i < idx.length; i += 3) [idx[i + 1], idx[i + 2]] = [idx[i + 2], idx[i + 1]]; g.setIndex(idx); g.computeVertexNormals(); }
  return g;
}

// red ore earth, lighter where the road has dusted it, black round the furnaces and the shaft, snow left in the corners; the gravel road with its ruts
function earth(K, BL) {
  const { THREE: T, track } = K, C = (h) => new T.Color(h), w = TB.w - 4, d = TB.d - 4, nx = 100, nz = 68, pos = [], idx = [];
  for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) pos.push(-w / 2 + (w * i) / nx, 0, -d / 2 + (d * j) / nz);
  for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const a = j * (nx + 1) + i; idx.push(a, a + nx + 1, a + 1, a + 1, a + nx + 1, a + nx + 2); }
  const deep = C(0x5a2417), red = C(0x8a3c26), dust = C(0xa8623f), coal = C(0x3a2622), white = C(0xe4ebf4), spots = [[36, -83, 21], [64, -83, 21], [70, -106, 19], [-104, -46, 17], [24, 46, 12], [-24, -60, 12]];
  const soil = BL.matte.clone(); soil.calm = true; // no fine relief at race height: it fills the picture, is not seen from there and cost 10 ms on an Intel chip
  const m = BL.dress(flatMesh(T, pos, idx), { rough: 0.95, code: 29, mat: soil }, 0, 0.02, 0); m.castShadow = false;
  tintAll(T, m, (i, c) => {
    const x = pos[i * 3], z = pos[i * 3 + 2], n = waves(x, z), f = waves(x * 3.1 + 40, z * 3.1), off = track.distTo(x, z).dist - W / 2;
    c.copy(deep).lerp(red, 0.55 + 0.55 * n + 0.25 * f).lerp(dust, 0.75 * smooth(7, 0, off + 2 * f));
    let k = 0; for (const [a, b, r] of spots) k = Math.max(k, smooth(r, r * 0.35, Math.hypot(x - a, z - b) + 4 * f)); c.lerp(coal, 0.72 * k);
    c.lerp(white, 0.85 * smooth(0.72, 0.92, 0.55 * n + 0.35 * f + 0.55 * smooth(95, 185, Math.abs(x)) + 0.30 * smooth(60, 125, Math.abs(z))) * smooth(3, 8, off));
  });
  // the road: gravel, two ruts darker and a crown between them, crumbling edges
  const L = track.length, rows = Math.ceil(L / 2.2), lat = [-1.06, -0.96, -0.70, -0.54, -0.38, -0.16, 0, 0.16, 0.38, 0.54, 0.70, 0.96, 1.06], tone = [-0.6, 0.15, 0.55, -0.45, 0.35, 0.6, 0.45, 0.6, 0.35, -0.45, 0.55, 0.15, -0.6], cols = lat.length, rp = [], ri = [];
  for (let i = 0; i < rows; i++) lat.forEach((q, j) => { const e = j === 0 || j === cols - 1 ? 0.35 * Math.sin(i * 1.9 + j) + 0.25 * Math.sin(i * 0.7) : 0, p = track.place((i / rows) * L, (q * W) / 2 + e * Math.sign(q)); rp.push(p.x, j === 0 || j === cols - 1 ? 0.03 : 0.07, p.z); });
  for (let i = 0; i < rows; i++) for (let j = 0; j < cols - 1; j++) { const a = i * cols + j, b = ((i + 1) % rows) * cols + j; ri.push(a, a + 1, b, a + 1, b + 1, b); }
  const road = BL.dress(flatMesh(T, rp, ri), { rough: 0.95, code: 29, mat: soil }), lo = C(0x98502f), hi = C(0xd08d62); road.castShadow = false;
  tintAll(T, road, (i, c) => { const x = rp[i * 3], z = rp[i * 3 + 2], t = tone[i % cols]; c.copy(lo).lerp(hi, 0.5 + 0.42 * t + 0.28 * waves(x * 2.3, z * 2.3) + 0.12 * waves(x * 7, z * 7)); });
}

// loose light gravel spilt over the bend
function gravel(K, BL, poly, mid, stones) {
  const { THREE: T } = K, rr = K.rng(12), n = poly.length, pos = [], idx = [], rings = [[1.02, 0.075], [0.9, 0.16], [0.6, 0.24], [0, 0.28]], C = (h) => new T.Color(h), a0 = C(0xb0663f), a1 = C(0xc9ab88), a2 = C(0xd8c3a4);
  for (const [k, y] of rings) for (const [x, z] of poly) pos.push(mid.x + (x - mid.x) * k, y, mid.z + (z - mid.z) * k);
  for (let j = 0; j < rings.length - 1; j++) for (let i = 0; i < n; i++) { const a = j * n + i, b = j * n + ((i + 1) % n); idx.push(a, b, a + n, b, b + n, a + n); }
  const m = BL.dress(flatMesh(T, pos, idx), { rough: 0.95, code: 29 }); m.castShadow = false; tintAll(T, m, (i, c) => { const j = Math.floor(i / n); c.copy(j ? a1 : a0).lerp(a2, j ? 0.5 * rr() : 0); });
  const list = []; for (let i = 0; i < 110; i++) { const [x, z] = poly[Math.floor(rr() * n)], k = Math.sqrt(rr()) * 1.06; list.push({ x: mid.x + (x - mid.x) * k, y: 0.2 - 0.1 * k, z: mid.z + (z - mid.z) * k, ry: rr() * 6, s: 0.18 + 0.32 * rr() * rr(), color: [0xd8c3a4, 0xb89a7a, 0xa88468, 0xe6d8c2][i % 4] }); }
  BL.many(stones[1], list, { cell: 0, cast: false });
}

// the soft shadow spots under everything that stands still: one mesh for each strength instead of one for each spot
function joinShadows(K) {
  const { THREE: T } = K, by = new Map();
  for (const m of [...K.group.children]) if (m.isMesh && m.geometry === K._blobGeo) { const k = Math.round(m.material.opacity * 10); if (!by.has(k)) by.set(k, []); by.get(k).push(m); }
  for (const L of by.values()) {
    const im = new T.InstancedMesh(K._blobGeo, L[0].material, L.length); im.renderOrder = 1;
    L.forEach((m, i) => { m.updateMatrix(); im.setMatrixAt(i, m.matrix); m.removeFromParent(); }); im.computeBoundingSphere(); K.group.add(im);
  }
}
