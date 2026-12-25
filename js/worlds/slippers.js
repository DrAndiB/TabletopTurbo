// World: Slipper Sprint (Christmas edition, Kleeschen Cup 1 of 4). The hall floor by the front door on the morning of
// 6 December: Kleeschen came in the night. Toy monster trucks race on a paper road taped to the parquet with red and
// white tape, past the children's slippers stuffed with clementines, chocolate and Boxemännchen, his big jute sack
// of presents, a plate of brioche men and a letter to him on the floor. A wind-up tin tram (with a little Kleeschen
// on its back platform) shuttles across the south straight on a wooden rail, ringing its bell before it sets off;
// the road jumps a picture book, crosses the coir doormat (rough), runs past snowy boots dripping onto the parquet
// (slick) and through a spilled paper bag of sweets (sticky). Clementines, walnuts and gold chocolate coins roll about.
import { tmTools, fired, mod, ss, cueOK } from './timemachine-kit.js';
import { xmasTools, XCOL, LUX } from './xmas-kit.js';
import { loadProps } from '../props.js';
import { pour, joined } from '../liquids.js';

const TRACK = [
  [-110, 86], [-40, 90], [30, 88], [86, 80], [128, 60], [152, 28], [154, -8], [140, -42], [112, -70], [72, -88], [34, -90],
  [6, -74], [-12, -50], [-34, -36], [-60, -44], [-80, -66], [-110, -80], [-142, -66], [-160, -36], [-160, 4], [-150, 42], [-136, 70],
];
const W = 16, PI = Math.PI, START = 40;
const WALL_Z = -118;
// the tin tram shuttles north-south across the south straight on its wooden rail: waits, rings, crosses, waits...
const TRAM = { x: -14, zN: 66, zS: 109, period: 24, phase: 2.5, len: 13, wid: 5.4 };
function tramZ(t) {
  const u = mod(t - TRAM.phase, TRAM.period), d = TRAM.zS - TRAM.zN;
  if (u < 5) return TRAM.zN;
  if (u < 8.2) return TRAM.zN + d * ss(0, 1, (u - 5) / 3.2);
  if (u < 17) return TRAM.zS;
  if (u < 20.2) return TRAM.zS - d * ss(0, 1, (u - 17) / 3.2);
  return TRAM.zN;
}
const MAT = { x: 52, z: -93, w: 66, d: 38 }; // the doormat

let A = null;

export default {
  id: 'slippers',
  name: 'Slipper Sprint',
  blurb: 'Kleeschen came in the night: race round the slippers, his sack and a tin tram in the hall.',
  vehicle: 'monster',
  seed: 206,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -176, maxX: 176, minZ: -112, maxZ: 116 },
  fallOffEdges: false,
  floorY: 0,
  offCourse: 18,
  offroad: { kind: 'slow', margin: 2 },
  skidColor: 0x4a3626,
  dustColor: 0xd9c7a8,
  wetColors: { water: 0x6b4a30, syrup: 0x9a2046 }, // tracks that wheels carry out of the meltwater and the syrup
  dust: {
    normal: { color: 0xe8dcc4, size: 0.8, life: 0.4, up: 1.2, grav: 4, alpha: 0.18, grow: 1.6, rate: 0.35 },
    slow: { color: 0xb08a5a, size: 0.7, life: 0.4, up: 2.4, grav: 12, alpha: 0.4, grow: 1.4, rate: 0.9 },
    rough: { color: 0x8a6a3a, size: 0.6, life: 0.35, up: 2.6, grav: 16, alpha: 0.55, grow: 1.2, rate: 1.3 },
    sticky: { color: 0xd8326a, size: 0.6, life: 0.4, up: 2, grav: 22, alpha: 0.85, grow: 1, rate: 1.6 },
    slick: { color: 0xdaf0ff, size: 0.6, life: 0.45, up: 3, grav: 26, alpha: 0.6, grow: 1, rate: 1.6 },
  },
  lighting: {
    sunDir: [0.45, 1.15, -0.75], sunColor: 0xfff1dc, sunIntensity: 2.6,
    hemiSky: 0xdbe7f6, hemiGround: 0x8f6b48, hemiIntensity: 0.72,
    envIntensity: 0.5, exposure: 1.02, background: 0x2b2420, shadowRadius: 2.2,
  },
  noGrid(track) { const s = track.nearest(TRAM.x, 88).s; return [[s - 26, s + 14]]; },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, geoOf, wedge, startLine, edges, scatter, sAt } = TM;
    const X = xmasTools(TM);
    A = { prevT: null, prevU: null, tram: null, lights: null, sig: [] };
    // objects from Blender (_dev/props/slippers.py, xmas.py); without them the simple versions below
    const BL = K.simpleProps ? null : await loadProps('slippers xmas', K.group);
    TM.use(BL);
    const m1 = (name, color) => (B) => (color == null ? B.mesh(name, B.thin) : B.one(name, color, B.thin)); // one model, seen from both sides
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.85, vertexColors: true });
    const foil = K.std({ color: 0xffffff, roughness: 0.22, metalness: 0.85, vertexColors: true });
    const plain = K.std({ color: 0xffffff, roughness: 0.85 });
    const glazed = K.phys({ color: 0xffffff, roughness: 0.35, clearcoat: 0.7, clearcoatRoughness: 0.3, vertexColors: true });

    // ---------------- floor: oak parquet laid in long planks, the walls by the front door ----------------
    const oak = TX.woodTextures({ size: 1024, seed: 61, planks: 8, base: 0xb4834f, dark: 0x7a4c2a, light: 0xd4a46c, ringFreq: 48, figure: 0.25, grainContrast: 1.3, gap: 0.006, roughBase: 0.42, lacquer: 0.3 });
    for (const t of Object.values(oak)) { t.repeat.set(4.2, 3.4); t.rotation = PI / 2; t.center.set(0.5, 0.5); }
    K.mesh(new T.PlaneGeometry(520, 380), K.std({ map: oak.map, normalMap: oak.normalMap, roughnessMap: oak.roughnessMap, normalScale: new T.Vector2(0.45, 0.45) }), 0, 0, 0, { rx: -PI / 2, cast: false });
    // north wall with the front door, a skirting board, a radiator; the side walls
    const plaster = K.std({ color: 0xece3d4, roughness: 0.92 });
    K.mesh(new T.BoxGeometry(420, 70, 4), plaster, 0, 35, WALL_Z - 2, { cast: false });
    for (const sx of [-1, 1]) K.mesh(new T.BoxGeometry(4, 70, 260), plaster, sx * 182, 35, -6, { cast: false });
    const skirt = K.std({ color: 0xf7f2ea, roughness: 0.5 });
    K.mesh(new T.BoxGeometry(420, 6, 1.4), skirt, 0, 3, WALL_Z + 0.3, { cast: false });
    for (const sx of [-1, 1]) K.mesh(new T.BoxGeometry(1.4, 6, 240), skirt, sx * 179.4, 3, -6, { cast: false });
    // the front door (oak, two panels, a brass letter slot) with a draught of snow blown in under it
    {
      const dx = 50, dw = 92;
      if (BL) BL.place('door', dx, 0, WALL_Z, { mat: BL.thin });
      const door = K.std({ color: 0x7a4a26, roughness: 0.55 }), frame = K.std({ color: 0xf2ece2, roughness: 0.6 });
      if (!BL) {
        K.mesh(new T.BoxGeometry(dw, 70, 3), door, dx, 35, WALL_Z + 0.6);
        for (const [px, pz] of [[dx - 22, 40], [dx + 22, 40]]) K.mesh(new T.BoxGeometry(36, 40, 1), K.std({ color: 0x6a3e1e, roughness: 0.6 }), px, pz, WALL_Z + 2.4);
        K.mesh(new T.BoxGeometry(34, 2.2, 1.2), K.metal(0xd8b25a, 0.3), dx, 64, WALL_Z + 2.6);
        for (const sx of [-1, 1]) K.mesh(new T.BoxGeometry(5, 70, 4.4), frame, dx + sx * (dw / 2 + 2.5), 35, WALL_Z + 1);
        K.mesh(new T.BoxGeometry(dw + 10, 1.2, 6), K.metal(0xb8a272, 0.4), dx, 0.6, WALL_Z + 2.2);
      }
      // a little snow blown under the door, melting at the edges
      const sn = K.std({ color: 0xf6fbff, roughness: 0.75 });
      const blown = [];
      for (let i = 0; i < 26; i++) blown.push({ s: r.range(0.6, 1.6), x: dx + r.range(-40, 40), y: 0, z: WALL_Z + 6 + r.range(0, 4), sy: 0.4, ry: i });
      if (BL) for (const k of [0, 1, 2]) BL.many(`heap${k + 1}`, blown.filter((_, i) => i % 3 === k).map((o) => ({ ...o, s: o.s * 1.5 })), { cast: false });
      else for (const o of blown) K.mesh(new T.SphereGeometry(o.s, 8, 6), sn, o.x, 0.15, o.z, { cast: false, scale: 1 }).scale.y = 0.35;
      K.box(dx, WALL_Z + 1, dw / 2 + 6, 3, 0, 70);
    }
    // radiator on the north wall, west of the door
    if (BL) BL.place('radiator', -68.5, 0, WALL_Z + 5);
    else toy([...Array(16)].map((_, i) => P(G.rbox(3.2, 44, 7, 1.2), 0xf4f1ea, -100 + i * 4.2, 30, WALL_Z + 5)).concat([P(G.cyl(0.8, 0.8, 70, 8), 0xe8e4dc, -100 + 31.5, 7, WALL_Z + 5, { rz: PI / 2 })]), K.std({ vertexColors: true, roughness: 0.35, metalness: 0.2 }));
    K.box(-68, WALL_Z + 5, 36, 4.5, 0, 50, { mat: 'metal' });

    // ---------------- the road: drawing paper taped down with red and white tape ----------------
    const paper = TX.mottledTextures({ size: 256, a: 0xf6f1e6, b: 0xebe3d2, seed: 8, period: 14, bump: 0.6 });
    for (const t of Object.values(paper)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(1.5, 1); }
    K.ribbon({ mat: K.std({ map: paper.map, normalMap: paper.normalMap, normalScale: new T.Vector2(0.25, 0.25), roughness: 0.9 }), y: 0.05, vScale: 12 });
    {
      const c = TX.makeCanvas(32, 128), g = c.getContext('2d');
      g.fillStyle = '#f7f4ee'; g.fillRect(0, 0, 32, 128);
      g.fillStyle = '#d8232f';
      for (let i = -2; i < 8; i++) { g.beginPath(); g.moveTo(0, i * 32); g.lineTo(32, i * 32 + 16); g.lineTo(32, i * 32 + 32); g.lineTo(0, i * 32 + 16); g.closePath(); g.fill(); }
      const tape = K.std({ map: TX.toTexture(c, { repeat: [1, 1] }), roughness: 0.55 });
      for (const side of [-1, 1]) K.ribbon({ mat: tape, width: 1.7, y: 0.09, vScale: 6, offset: side * (W / 2 - 0.4) });
      // a dashed felt-pen centre line
      const d = TX.makeCanvas(16, 64), dg = d.getContext('2d');
      dg.clearRect(0, 0, 16, 64); dg.fillStyle = '#2c4a8a'; dg.fillRect(4, 4, 8, 34);
      K.ribbon({ mat: K.std({ map: TX.toTexture(d), transparent: true, roughness: 0.8, depthWrite: false }), width: 0.7, y: 0.08, vScale: 8 });
    }
    startLine(START, 0.1, '#1d2a4a', '#f7f4ee');

    // ---------------- the doormat: coir, "MOIEN" woven in (rough) ----------------
    {
      const c = TX.makeCanvas(512, 296), g = c.getContext('2d'), rr = K.rng(77);
      g.fillStyle = '#b48a52'; g.fillRect(0, 0, 512, 296);
      for (let i = 0; i < 9000; i++) { g.fillStyle = rr() < 0.5 ? 'rgba(120,84,40,0.35)' : 'rgba(214,176,112,0.35)'; g.fillRect(rr() * 512, rr() * 296, 1 + rr() * 2, 2 + rr() * 5); }
      g.strokeStyle = '#5a3a1c'; g.lineWidth = 14; g.strokeRect(14, 14, 484, 268);
      g.fillStyle = '#4a2e16'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '120px "Lilita One", sans-serif';
      g.fillText('MOIEN', 256, 156, 440);
      const tx = TX.toTexture(c, { wrap: false });
      K.mesh(new T.BoxGeometry(MAT.w, 0.9, MAT.d), [K.std({ color: 0x8a6a3a, roughness: 1 }), K.std({ color: 0x8a6a3a, roughness: 1 }), K.std({ map: tx, roughness: 1 }), K.std({ color: 0x8a6a3a }), K.std({ color: 0x8a6a3a }), K.std({ color: 0x8a6a3a })], MAT.x, 0.45, MAT.z, { cast: false });
      K.surface('rough', { poly: [[MAT.x - MAT.w / 2, MAT.z - MAT.d / 2], [MAT.x + MAT.w / 2, MAT.z - MAT.d / 2], [MAT.x + MAT.w / 2, MAT.z + MAT.d / 2], [MAT.x - MAT.w / 2, MAT.z + MAT.d / 2]] });
      K.contact(MAT.x, MAT.z, MAT.w / 2 + 2, MAT.d / 2 + 2, 0.18);
    }

    // ---------------- winter boots on a tray by the door, dripping melted snow onto the parquet (slick) ----------------
    {
      const bx = 116, bz = -100;
      if (BL) BL.place('tray', bx, 0, bz);
      else K.mesh(new T.BoxGeometry(44, 1.4, 22), K.std({ color: 0x2c2c30, roughness: 0.6 }), bx, 0.7, bz);
      K.box(bx, bz, 22, 11, 0, 1.6, { mat: 'rubber' });
      const boot = (col, cuff) => [P(G.rbox(8.5, 3, 24, 1.4), 0x232326, 0, 1.5, 4), P(G.rbox(8.6, 26, 10, 3), col, 0, 15, -2), P(G.rbox(8, 6, 14, 3), col, 0, 5, 5), P(G.cyl(5.2, 5.2, 5, 14), cuff, 0, 27, -2, { sz: 0.9 }), P(G.sph(2.6, 8), 0xf7f7f7, 0, 23, -1, { sy: 0.3 })];
      for (const [x, z, a, c1, c2] of [[bx - 15, bz + 1, 0.1, 0x2f5f8f, 0xe9e2d4], [bx - 4, bz - 1, -0.06, 0x2f5f8f, 0xe9e2d4], [bx + 8, bz + 2, 0.2, 0xb8323a, 0xf2ede4], [bx + 18, bz, 0.05, 0xb8323a, 0xf2ede4]]) {
        if (BL) toy(X.as([], m1('boot', c1)), null, x, 0.5, z, a);
        else toy(boot(c1, c2), matte, x, 1.4, z, PI / 2 + a, { scale: 0.62 });
      }
      // the meltwater: a glossy puddle reaching into the outside lane of the road
      const w = K.spill(102, -80, 9.5, K.liquid(0xcfe6f6, { transparent: true, opacity: 0.55, roughness: 0.02 }), { lump: 0.4, stretch: 1.5, angle: -0.5, thick: 0.08 });
      K.surface('slick', { poly: w.poly, liquid: 'water' });
      if (BL) { w.mesh.removeFromParent(); pour(K, [{ poly: joined([w.poly], 102, -80, 90, 0), x: 102, z: -80, y: 0.09, h: 0.28, near: true }], 'water', { look: 'melt', envMapIntensity: 1.2 }); }
      const slush = [];
      for (let i = 0; i < 10; i++) slush.push({ s: r.range(0.5, 1.1), x: 96 + r.range(-8, 14), y: 0, z: -82 + r.range(-6, 5), sy: 0.5, ry: i });
      if (BL) BL.many('heap2', slush.map((o) => ({ ...o, s: o.s * 1.4 })), { cast: false });
      else for (const o of slush) K.mesh(new T.SphereGeometry(o.s, 8, 6), K.std({ color: 0xf2f8ff, roughness: 0.6 }), o.x, 0.2, o.z, { cast: false }).scale.y = 0.4;
    }

    // ---------------- the children's slippers, filled by Kleeschen ----------------
    // a child's slipper, toe towards +z: felt sole, a low rounded toe cap, the opening at the heel with a fluffy cuff
    const slipper = (col, cuff, pom) => [
      P(G.rbox(9.4, 1.2, 22, 0.6), 0xe9dcc6, 0, 0.6, 0),
      P(G.sph(1, 18), col, 0, 1.2, 4.2, { sx: 4.5, sy: 3.0, sz: 7.2 }),
      P(G.cyl(4.5, 4.7, 3.2, 18), col, 0, 2.6, -5.6, { sz: 1.25 }),
      P(G.tor(4.0, 1.15, PI * 2, 20), cuff, 0, 4.25, -5.4, { rx: PI / 2 - 0.1, sz: 1.25 }),
      P(G.cyl(3.4, 3.4, 0.3, 16), 0x3a2a22, 0, 4.05, -5.4, { sz: 1.25 }),
      ...(pom ? [P(G.sph(1.6, 10), pom, 0, 4.0, 7.4)] : [P(G.sph(0.5, 6), 0x1a1a1a, 1.4, 3.6, 8.4), P(G.sph(0.5, 6), 0x1a1a1a, -1.4, 3.6, 8.4), P(G.sph(1.2, 8), col, 1.6, 4.0, 6.8), P(G.sph(1.2, 8), col, -1.6, 4.0, 6.8)]),
    ];
    const fill = (x, z, a, kind) => {
      // what Kleeschen left in the slipper's opening (local -z end)
      const ca = Math.cos(a), sa = Math.sin(a), at = (lx, lz) => [x + lx * ca - lz * sa, z + lx * sa + lz * ca];
      const [ox, oz] = at(0, -5);
      if (kind === 'mann') toy(X.boxemann(13), glazed, ox, 4.2, oz, a + 1.1, { scale: 1 }).rotation.z = 0.9;
      else if (kind === 'clem') { toy(X.clementine(2.6), glazed, ox + 0.6, 3.2, oz); toy(X.chocKleeschen(9), foil, ox - 1.8, 2.8, oz + 0.8, 0.2); }
      else { toy(X.present(5.5, 4.5, 5.5, 0x2a7a4a, 0xf2d24a), paint, ox, 3.0, oz, a + 0.3); toy(X.walnut(1.5), matte, ox + 2.6, 4.2, oz - 1); }
    };
    for (const [x, z, a, c1, c2, pom, kind] of [
      [-42, -70, 0.25, 0xc8283a, 0xf6f2ea, 0xf6f2ea, 'mann'], [-24, -73, -0.1, 0xc8283a, 0xf6f2ea, 0xf6f2ea, 'clem'],
      [86, -22, 1.3, 0x3a6fb8, 0xf2d24a, null, 'present'], [92, -6, 1.6, 0x3a6fb8, 0xf2d24a, null, 'clem'],
    ]) {
      // the pair lies toe to heel: a little smaller and pulled apart, so that no toe stands in the next slipper
      const out = kind === 'mann' || kind === 'present' ? -1.9 : 1.9, vx = x + Math.cos(a) * out, vz = z + Math.sin(a) * out;
      toy(BL ? X.as([], m1(pom ? 'slipper1' : 'slipper2')) : slipper(c1, c2, pom), matte, vx, 0, vz, a + PI / 2, { scale: 0.92 });
      fill(vx, vz, a + PI / 2, kind);
      K.capsule(x - Math.cos(a) * 7, z - Math.sin(a) * 7, x + Math.cos(a) * 7, z + Math.sin(a) * 7, 5, 6, { mat: 'soft' });
      K.contact(vx, vz, 12, 6, 0.38, a);
    }

    // ---------------- Kleeschen's jute sack, spilling presents (infield, east of the middle) ----------------
    {
      const sx = 28, sz = 22;
      const jute = TX.mottledTextures({ size: 256, a: 0xb8955e, b: 0x8f6e3e, seed: 12, period: 40, bump: 3 });
      if (BL) BL.place('sack', sx, 0, sz, { mat: BL.thin });
      const sack = BL ? null : K.mesh(K.lathe([[0, 0], [15, 0], [17, 6], [16.5, 14], [12, 20], [7, 23], [7.6, 25], [9.5, 27], [8, 28.5], [0, 28]], 28), K.std({ map: jute.map, normalMap: jute.normalMap, roughness: 1 }), sx, 0, sz);
      if (sack) { sack.scale.set(1, 0.9, 0.86); sack.rotation.z = 0.12; }
      if (!BL) toy([P(G.tor(7.4, 0.6, PI * 2, 18), 0xc8283a, 0, 23.2, 0, { rx: PI / 2 })], paint, sx + 2.5, 0, sz);
      K.circle(sx, sz, 15, 24, { mat: 'soft' }); K.contact(sx, sz, 19, 17, 0.45);
      // presents tumbled out of it
      const pres = [[sx - 22, sz + 8, 0.3, 9, 7, 8, 0x2a7a4a, 0xf2d24a], [sx - 14, sz + 18, -0.4, 7, 5, 7, 0x3a6fb8, 0xf6f2ea], [sx + 20, sz + 12, 0.6, 8, 9, 8, 0xc8283a, 0xe8b93a], [sx - 6, sz - 19, 0.1, 10, 6, 7, 0xf2d24a, 0xc8283a], [sx + 18, sz - 14, -0.2, 6, 6, 6, 0x7a4ab8, 0xf6f2ea]];
      X.presents(pres.map(([x, z, a, w, h, d, color, ribbon]) => ({ x, z, ry: -a, w, h, d, color, ribbon })));
      for (const [x, z, a, w, h, d, c1, c2] of pres) { if (!BL) toy(X.present(w, h, d, c1, c2), paint, x, 0, z, a); K.box(x, z, w / 2, d / 2, a, h, { mat: 'paper' }); K.contact(x, z, w * 0.62, d * 0.62, 0.35, a); }
      // a toy drum and a teddy
      toy([P(G.cyl(4, 4, 5, 18), 0xd8323a, 0, 2.5, 0), P(G.cyl(4.1, 4.1, 0.5, 18), 0xf2e6c8, 0, 5.1, 0), P(G.cyl(4.1, 4.1, 0.5, 18), 0xe8b93a, 0, 0.25, 0), ...[0, 1, 2, 3, 4, 5].map((i) => P(G.cyl(0.12, 0.12, 5.6, 4), 0xf2e6c8, Math.cos(i * 1.05) * 4, 2.5, Math.sin(i * 1.05) * 4, { rz: i % 2 ? 0.7 : -0.7, ry: i * 1.05 }))], paint, sx + 30, 0, sz - 2, 0, { model: 'drum' });
      K.circle(sx + 30, sz - 2, 4.3, 5.5); K.contact(sx + 30, sz - 2, 5, 5, 0.35);
      const bear = 0xb07a45;
      toy(BL ? X.as([], m1('teddy')) : [P(G.sph(5, 12), bear, 0, 5, 0, { sy: 1.1 }), P(G.sph(3.6, 12), bear, 0, 11.5, 0), P(G.sph(1.4, 8), bear, -2.4, 14.4, 0), P(G.sph(1.4, 8), bear, 2.4, 14.4, 0), P(G.sph(1.5, 8), 0xe0b88a, 0, 11, 3.1), P(G.sph(0.35, 6), 0x1a1a1a, -1.2, 12.4, 3.1), P(G.sph(0.35, 6), 0x1a1a1a, 1.2, 12.4, 3.1), P(G.cap(1.6, 3, 8), bear, -5.2, 6.4, 1.5, { rz: 0.9 }), P(G.cap(1.6, 3, 8), bear, 5.2, 6.4, 1.5, { rz: -0.9 }), P(G.cap(1.8, 2.6, 8), bear, -2.6, 1.8, 3.4, { rx: 1.3 }), P(G.cap(1.8, 2.6, 8), bear, 2.6, 1.8, 3.4, { rx: 1.3 }), P(G.tor(3.3, 0.5, PI * 2, 14), 0xc8283a, 0, 9.2, 0, { rx: PI / 2 })], matte, sx - 30, 0, sz - 8, 0.4);
      K.circle(sx - 30, sz - 8, 5.6, 14, { mat: 'soft' }); K.contact(sx - 30, sz - 8, 7, 6, 0.4);
    }

    // ---------------- a plate of Boxemännchen (west infield) and the letter to Kleeschen (east infield) ----------------
    {
      const px = -88, pz = 36;
      if (BL) BL.place('plate', px, 0.1, pz);
      else K.mesh(K.lathe([[0, 0.2], [13, 0.2], [15, 1.4], [15.4, 1.6], [14.8, 1.7], [12.8, 0.7], [0, 0.6]], 40), K.ceramic(0xf7f4ee), px, 0, pz);
      if (!BL) toy([P(G.tor(14, 0.25, PI * 2, 40), 0xc8283a, 0, 1.6, 0, { rx: PI / 2 })], paint, px, 0, pz);
      toy(X.boxemann(15), glazed, px - 2, 0.7, pz - 3.5, 0.3);
      toy(X.boxemann(15), glazed, px + 3, 0.7, pz + 4.5, -0.15);
      K.circle(px, pz, 15.4, 1.8, { mat: 'ceramic' }); K.contact(px, pz, 17, 17, 0.35);
      // clementine peel beside it
      const peel = [];
      for (let i = 0; i < 6; i++) peel.push({ x: px + 20 + r.range(-3, 3), y: 0.15, z: pz - 10 + r.range(-3, 3), rx: r.range(-0.4, 0.4) + PI, ry: r() * 6 });
      if (BL) { BL.many('peel1', peel.slice(0, 1), { mat: BL.thin }); BL.many('peel2', peel.slice(2), { mat: BL.thin }); } // (the whole peel in one piece, and four bits)
      else for (const o of peel) K.mesh(new T.SphereGeometry(1.4, 8, 6, 0, PI * 2, 0, PI / 3), K.std({ color: 0xf08a1c, roughness: 0.7, side: T.DoubleSide }), o.x, 0.3, o.z, { rx: o.rx, ry: o.ry });
    }
    TM.flat(60, 36, 30, 21, (g, w, h) => {
      g.fillStyle = '#fbf8ef'; g.fillRect(0, 0, w, h);
      g.strokeStyle = 'rgba(80,120,190,0.35)'; g.lineWidth = 1; for (let y = h * 0.18; y < h; y += h * 0.075) { g.beginPath(); g.moveTo(0, y); g.lineTo(w, y); g.stroke(); }
      g.fillStyle = '#c8283a'; g.font = `${Math.round(h * 0.11)}px "Lilita One", sans-serif`; g.fillText('Léiwe Kleeschen,', w * 0.06, h * 0.15, w * 0.9);
      g.fillStyle = '#2c4a8a'; g.font = `${Math.round(h * 0.07)}px "Rubik", sans-serif`;
      ['ech war dëst Joer ganz brav!', 'Ech wënsche mir e', 'Monstertruck, rout,', 'an e Boxemännchen.'].forEach((l, i) => g.fillText(l, w * 0.06, h * (0.3 + i * 0.1), w * 0.9));
      // a crayon drawing of Kleeschen with his mitre
      g.lineWidth = w * 0.01; g.strokeStyle = '#c8283a'; g.fillStyle = '#e94b4b';
      g.beginPath(); g.moveTo(w * 0.72, h * 0.95); g.lineTo(w * 0.8, h * 0.62); g.lineTo(w * 0.88, h * 0.95); g.closePath(); g.fill();
      g.fillStyle = '#f2c9a0'; g.beginPath(); g.arc(w * 0.8, h * 0.58, w * 0.035, 0, 7); g.fill();
      g.fillStyle = '#c8283a'; g.beginPath(); g.moveTo(w * 0.765, h * 0.53); g.lineTo(w * 0.8, h * 0.42); g.lineTo(w * 0.835, h * 0.53); g.fill();
      g.strokeStyle = '#e8b93a'; g.beginPath(); g.moveTo(w * 0.9, h * 0.95); g.lineTo(w * 0.9, h * 0.5); g.arc(w * 0.92, h * 0.5, w * 0.02, PI, 0); g.stroke();
    }, { y: 0.06, ang: -0.12, px: 512 });
    // crayons lying about
    {
      const cr = [];
      for (const [x, z, a, c] of [[82, 50, 0.6, 0xc8283a], [78, 56, -0.4, 0x2c4a8a], [40, 52, 1.2, 0xe8b93a], [-60, 62, 0.2, 0x2f8a4a], [-120, -20, 1.4, 0x7a4ab8], [120, 30, -0.8, 0xf08a1c]]) {
        if (!K.offRoad(x, z, 3)) continue;
        cr.push({ x, y: 0.55, z, ry: -a, rz: PI / 2, color: c }); K.capsule(x - Math.cos(a) * 4.5, z - Math.sin(a) * 4.5, x + Math.cos(a) * 4.5, z + Math.sin(a) * 4.5, 0.55, 1.1);
      }
      TM.instances(G.cyl(0.55, 0.55, 9, 8), K.plastic(0xffffff, 0.5), cr, { colors: true, model: 'crayon', cell: 0 });
    }

    // ---------------- the Tiitchen: a paper bag of sweets tipped over on the east bend (sticky) ----------------
    {
      const s = sAt(150, 22), p = track.place(s, -(W / 2 - 1.5)), bx = p.x - 15, bz = p.z + 4;
      const c = TX.makeCanvas(256, 256), g = c.getContext('2d');
      g.fillStyle = '#fbf6ec'; g.fillRect(0, 0, 256, 256); g.fillStyle = '#c8283a';
      for (let i = 0; i < 8; i++) g.fillRect(i * 32, 0, 16, 256);
      g.fillStyle = '#fbf6ec'; g.fillRect(40, 80, 176, 96); g.fillStyle = '#c8283a'; g.textAlign = 'center'; g.font = '44px "Lilita One", sans-serif'; g.fillText('TIITCHEN', 128, 142, 160);
      if (BL) BL.place('bag', bx, 0, bz, { ry: 0.5, mat: BL.thin });
      const bag = BL ? null : K.mesh(new T.CylinderGeometry(6, 7, 16, 4, 1, true), K.std({ map: TX.toTexture(c, { wrap: false }), roughness: 0.85, side: T.DoubleSide }), bx, 5.2, bz, { rz: PI / 2 - 0.15, ry: 0.5 });
      void bag; K.capsule(bx - 7, bz - 4, bx + 7, bz + 4, 5.5, 10, { mat: 'paper' }); K.contact(bx, bz, 10, 7, 0.35, 0.5);
      const sp = K.spill(p.x - 1.5, p.z, 4.6, K.liquid(0xd8326a, { roughness: 0.15 }), { lump: 0.45, stretch: 1.7, angle: PI / 2 - 0.1, thick: 0.1 });
      K.surface('sticky', { poly: sp.poly, liquid: 'syrup' });
      if (BL) { sp.mesh.removeFromParent(); pour(K, [{ poly: joined([sp.poly], p.x - 1.5, p.z, 90, 0), x: p.x - 1.5, z: p.z, y: 0.09, h: 0.4, near: true }], 'syrup', { envMapIntensity: 1.2 }); }
      const sweets = [];
      for (let i = 0; i < 46; i++) { const a = r() * 6.28, d = Math.sqrt(r()) * 13; sweets.push({ x: p.x - 6 + Math.cos(a) * d, y: 0.5, z: p.z + Math.sin(a) * d * 0.7, ry: r() * 6, s: r.range(0.8, 1.3), color: r.pick([0xe8443a, 0xf2d24a, 0x4ab84a, 0x3a8fe0, 0xf28ac8, 0xffffff]) }); }
      TM.instances(new T.CapsuleGeometry(0.55, 0.9, 3, 6).rotateZ(PI / 2), K.plastic(0xffffff, 0.15), sweets, { colors: true, cast: false, model: 'candy1 candy2', cell: 0 });
      // two lollipops
      for (const [dx, dz, a, col] of [[3, -4, 0.4, 0xe8443a], [-4, 6, 1.9, 0x3a8fe0]]) toy(BL ? X.as([], m1('lolly', col)) : [P(G.cyl(2, 2, 0.8, 16), col, 0, 0.4, 0), P(G.cyl(0.25, 0.25, 9, 5), 0xf6f2ea, 5.5, 0.4, 0, { rz: PI / 2 })], K.plastic(0xffffff, 0.1, { vertexColors: true }), p.x + dx, 0, p.z + dz, a);
    }

    // ---------------- the picture-book jump on the south straight ----------------
    {
      const s = sAt(62, 88), len = 9, h = 2.4, p = track.at(s);
      K.ramp(p.x, p.z, p.angle, len, W + 2, h, 0).mat = 'paper';
      if (BL) BL.place('book', p.x, 0, p.z, { ry: -p.angle });
      else {
      const cov = TX.makeCanvas(512, 256), g = cov.getContext('2d');
      g.fillStyle = '#2c4a8a'; g.fillRect(0, 0, 512, 256);
      g.fillStyle = '#f2d24a'; for (let i = 0; i < 40; i++) { g.beginPath(); g.arc((i * 97) % 512, (i * 53) % 256, 2 + (i % 3), 0, 7); g.fill(); }
      g.fillStyle = '#fbf6ec'; g.textAlign = 'center'; g.font = '64px "Lilita One", sans-serif'; g.fillText('De Kleeschen', 256, 100, 460); g.fillText('kënnt!', 256, 176, 460);
      const tx = TX.toTexture(cov, { wrap: false });
      const m = K.mesh(wedge(len, h, 0.01, W + 2), K.std({ color: 0x24407a, roughness: 0.7 }), p.x, 0.02, p.z);
      m.rotation.y = -p.angle;
      const ls = Math.hypot(len, h), cg = new T.PlaneGeometry(ls, W + 2).rotateX(-PI / 2).rotateZ(Math.atan2(h, len));
      const cm = K.mesh(cg, K.std({ map: tx, roughness: 0.6 }), p.x, h / 2 + 0.08, p.z, { cast: false });
      cm.rotation.y = -p.angle;
      // the book's pages show at the high end
      const q = track.place(s + len / 2 + 0.3, 0);
      K.mesh(new T.BoxGeometry(0.6, h, W + 1.4), K.std({ color: 0xf2ead8, roughness: 0.9 }), q.x, h / 2, q.z, { ry: -p.angle });
      }
    }

    // ---------------- the tin tram and its wooden rail across the south straight ----------------
    {
      const beech = K.std({ color: 0xdcb57e, roughness: 0.7 });
      if (BL) BL.place('rail', TRAM.x, 0, (TRAM.zN + TRAM.zS) / 2, { ry: PI / 2 });
      else K.mesh(new T.BoxGeometry(8, 0.5, TRAM.zS - TRAM.zN + 24), beech, TRAM.x, 0.25, (TRAM.zN + TRAM.zS) / 2, { cast: false });
      if (!BL) for (const dx of [-1.7, 1.7]) K.mesh(new T.BoxGeometry(1, 0.2, TRAM.zS - TRAM.zN + 24), K.std({ color: 0xa8814e, roughness: 0.8 }), TRAM.x + dx, 0.52, (TRAM.zN + TRAM.zS) / 2, { cast: false });
      // buffers at both ends
      for (const z of [TRAM.zN - 11, TRAM.zS + 11]) toy([P(G.rbox(8, 3, 2, 0.6), 0xc8283a, 0, 1.5, 0)], paint, TRAM.x, 0, z, 0, { model: 'buffer' });
      // signals: a post with a red lamp each side of the road (they blink while the tram is about to cross)
      for (const [dx, z] of [[-9, 74], [9, 104]]) {
        toy([P(G.cyl(0.35, 0.45, 9, 6), 0xf2ede4, 0, 4.5, 0), P(G.rbox(2.4, 3.6, 1.4, 0.4), 0x1d1d1d, 0, 9.4, 0), P(G.box(3.4, 0.5, 0.5), 0xf2ede4, 0, 6.2, 0, { rz: 0.6 }), P(G.box(3.4, 0.5, 0.5), 0xf2ede4, 0, 6.2, 0, { rz: -0.6 })], paint, TRAM.x + dx, 0, z, 0, { model: 'signal' });
        const lamp = K.mesh(new T.SphereGeometry(0.75, 10, 8), K.std({ color: 0x5a1010, emissive: 0xff2a1a, emissiveIntensity: 0, roughness: 0.4 }), TRAM.x + dx, 10.1, z + 0.6, { cast: false });
        A.sig.push(lamp); K.circle(TRAM.x + dx, z, 0.8, 10, { mat: 'metal' });
      }
      // the tram: red and cream tin body, a pantograph, Kleeschen waving from the back platform
      const tram = new T.Group();
      if (BL) {
        const k = BL.mesh('key'), who = X.kleeschen(4.4).build(BL);
        k.position.set(2.62, 2.6, 1.6); k.scale.setScalar(0.75); who.position.set(0, 1.5, 4.2); who.rotation.y = -PI / 2;
        tram.add(BL.mesh('tram'), k, who); A.key = k;
      } else tram.add(new T.Mesh(geoOf([
        P(G.rbox(5.4, 4.6, 12.4, 0.9), 0xc8283a, 0, 3.4, 0), P(G.rbox(5.5, 1.6, 12.5, 0.6), 0xf2e6c8, 0, 4.6, 0),
        P(G.rbox(5.0, 0.7, 12.0, 0.3), 0x2c2c30, 0, 1.0, 0), P(G.rbox(5.2, 0.6, 12.2, 0.3), 0xf2e6c8, 0, 6.0, 0),
        P(G.box(1.2, 0.3, 4.4), 0x3a3a3a, 0, 6.5, 0), P(G.box(0.2, 2.6, 0.2), 0x3a3a3a, 0, 7.8, -1.2, { rx: 0.6 }), P(G.box(0.2, 2.6, 0.2), 0x3a3a3a, 0, 7.8, 1.2, { rx: -0.6 }), P(G.box(3.2, 0.25, 0.4), 0x3a3a3a, 0, 9, 0),
        ...[-4.2, -1.4, 1.4, 4.2].flatMap((z) => [P(G.box(5.6, 1.2, 1.8), 0x9ccbe8, 0, 4.6, z)]),
        ...[-4, 4].flatMap((z) => [P(G.cyl(0.9, 0.9, 5.8, 10), 0x2c2c30, 0, 0.9, z, { rz: PI / 2 })]),
        P(G.sph(0.45, 6), 0xfff2b0, 0, 3.4, -6.25), P(G.sph(0.45, 6), 0xfff2b0, 0, 3.4, 6.25),
        P(G.box(3.4, 1.2, 0.3), 0x1d1d1d, 0, 5.3, -6.26),
      ]), paint));
      if (!BL) { const k = new T.Mesh(geoOf(X.kleeschen(4.6)), paint); k.position.set(0, 6.3, 4.4); k.rotation.y = -PI / 2; tram.add(k); }
      K.add(tram);
      const sh = K.contact(TRAM.x, TRAM.zN, 4, 8, 0.4);
      A.tram = { g: tram, sh };
      K.mover({ mat: 'metal', type: 'box', hw: TRAM.len / 2, hd: TRAM.wid / 2, h: 7 }, (t) => ({ x: TRAM.x, z: tramZ(t), angle: PI / 2 }));
      const sC = sAt(TRAM.x, 88);
      A.cross = sC;
      A.haz = [{ s: sC, lo: -W / 2, hi: W / 2, warn: 'Tram crossing', busy: (t) => { const z = tramZ(t); return z > 88 - W / 2 - TRAM.len / 2 - 2 && z < 88 + W / 2 + TRAM.len / 2 + 2; } }];
    }

    // ---------------- things to push: clementines, walnuts, gold chocolate coins ----------------
    {
      const sph = (r0, parts, extra = {}) => {
        if (BL) { const g = new T.Group(), m = parts.build(BL); m.position.y = -r0 * 0.9; return g.add(m); } // (turns about its middle)
        const gg = geoOf(parts); gg.translate(0, -r0, 0); return new T.Mesh(gg, extra.mat || glazed);
      };
      for (const [x, z] of [[-128, -52], [-146, -20], [-120, -86], [-98, -60], [130, -54], [44, 68]]) {
        const m = K.add(sph(2.8, X.clementine(2.8)));
        K.physics.addDynamic({ x, z, r: 2.8, m: 0.9, h: 5.6, mesh: m, friction: 4, baseY: 2.8, mat: 'soft' });
      }
      for (const [x, z] of [[-60, 80], [-30, 96], [10, -66], [-4, -84], [-70, -52], [118, -48], [146, 4], [136, 36]]) {
        const m = K.add(sph(1.6, X.walnut(1.6), { mat: matte }));
        K.physics.addDynamic({ x, z, r: 1.6, m: 0.35, h: 3.2, mesh: m, friction: 6, baseY: 1.6 });
      }
      const coinTex = TX.makeCanvas(128), cg = coinTex.getContext('2d');
      cg.fillStyle = '#e8b93a'; cg.fillRect(0, 0, 128, 128); cg.strokeStyle = '#b8862a'; cg.lineWidth = 8; cg.beginPath(); cg.arc(64, 64, 52, 0, 7); cg.stroke();
      cg.fillStyle = '#b8862a'; cg.textAlign = 'center'; cg.textBaseline = 'middle'; cg.font = '64px "Lilita One", sans-serif'; cg.fillText('€', 64, 68);
      const coinMat = [K.metal(0xe8b93a, 0.25), K.metal(0xe8b93a, 0.25, { map: TX.toTexture(coinTex, { wrap: false }) }), K.metal(0xe8b93a, 0.25)];
      for (const [x, z] of [[-96, 78], [-84, 96], [104, 70], [120, 76], [158, -20], [24, -98], [-6, -60], [-150, 16], [-140, 52]]) {
        const m = K.add(BL ? new T.Group().add(X.model('coin', 0.88)(BL)) : new T.Mesh(new T.CylinderGeometry(1.5, 1.5, 0.35, 18), coinMat));
        if (BL) m.children[0].position.y = -0.18;
        K.physics.addDynamic({ x, z, r: 1.5, m: 0.25, h: 0.6, mesh: m, slide: true, friction: 18, baseY: 0.2, mat: 'metal' });
      }
    }

    // ---------------- scatter: sweet wrappers, nut shells, pine needles from the wreath, a toy car ----------------
    scatter(new T.PlaneGeometry(1.6, 1.1), K.std({ color: 0xffffff, roughness: 0.3, metalness: 0.6, side: T.DoubleSide }), 70, [-170, 170, -108, 112], 2, (x, z) => ({ x, y: 0.06, z, rx: -PI / 2, rz: r() * 6, color: r.pick([0xe8443a, 0xe8b93a, 0x3a8fe0, 0x4ab84a, 0xd8d8d8]) }), { cast: false, model: 'foilbit', thin: true, cell: 0, room: [0.8, 1.6] });
    scatter(G.sph(0.7, 6), plain, 40, [-170, 170, -108, 112], 1.5, (x, z) => ({ x, y: 0.2, z, s: r.range(0.6, 1.2), sy: 0.35, ry: r() * 6, color: r.pick([0x7a5a32, 0xa8814e, 0x5a4026]) }), { cast: false, model: () => 'shell', cell: 0, room: [1.2, 2] });
    // an Advent wreath on a low stool in the north-west corner, its first candle lit
    {
      const wx = -150, wz = -98;
      if (BL) { BL.place('stool', wx, 0, wz); BL.place('wreath', wx, 16.75, wz, { ry: 0.4, mat: BL.thin }); }
      else toy([P(G.cyl(16, 16, 1.6, 24), 0x8a5a32, 0, 16, 0), ...[0, 1, 2].map((i) => P(G.cyl(1.2, 1.2, 16, 8), 0x7a4a26, Math.cos(i * 2.1) * 11, 8, Math.sin(i * 2.1) * 11))], matte, wx, 0, wz);
      K.circle(wx, wz, 16, 18); K.contact(wx, wz, 18, 18, 0.35);
      const ring = [];
      for (let i = 0; i < 60; i++) { const a = (i / 60) * PI * 2; ring.push({ x: wx + Math.cos(a) * 10, y: 18.6 + r.range(-0.4, 0.6), z: wz + Math.sin(a) * 10, ry: r() * 6, rx: r.range(-0.6, 0.6), s: r.range(0.8, 1.2) }); }
      if (!BL) K.instances(new T.ConeGeometry(1.4, 4, 5).rotateZ(PI / 2), K.std({ color: 0x2e6a34, roughness: 0.8 }), ring);
      A.flames = [];
      [0, 1, 2, 3].forEach((i) => {
        const a = i * PI / 2 + 0.4, cx = wx + Math.cos(a) * 10, cz = wz + Math.sin(a) * 10;
        if (BL) {
          // the candles stand on the wreath already, 11 to 7.1 high; the first one burns
          if (i === 0) { const f = new T.Group().add(BL.mesh('flame')); f.children[0].castShadow = false; f.children[0].scale.set(1.3, 0.75, 1.3); f.position.set(wx + Math.cos(0.4) * 10.5, 16.75 + 13.2 + 0.75, wz - Math.sin(0.4) * 10.5); K.group.add(f); A.flames.push(f); }
          return;
        }
        toy([P(G.cyl(1.3, 1.3, 7, 12), 0xc8283a, 0, 3.5, 0), P(G.cyl(0.05, 0.05, 0.5, 4), 0x222222, 0, 7.2, 0)], K.std({ vertexColors: true, roughness: 0.6 }), cx, 18, cz);
        if (i === 0) { const f = K.mesh(new T.SphereGeometry(0.42, 10, 8), K.std({ color: 0xffc46a, emissive: 0xffa53a, emissiveIntensity: 2.4 }), cx, 26, cz, { cast: false }); f.scale.set(1, 1.9, 1); A.flames.push(f); }
      });
    }
    // fairy lights along the skirting board and round the door frame
    A.lights = X.fairyLights(K, [[-175, 4, WALL_Z + 2], [-2, 4, WALL_Z + 2], [-2, 70, WALL_Z + 3], [102, 70, WALL_Z + 3], [102, 4, WALL_Z + 2], [175, 4, WALL_Z + 2]], 3.2);
    // a Luxembourg flag stuck in the sack
    toy(X.flag(14), paint, 34, 20, 18);
    TM.settle();
    void LUX; void XCOL; void edges;
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.tram) return;
    // the bell rings once a second before each crossing
    const u = mod(time - TRAM.phase, TRAM.period), pu = A.prevU;
    A.prevU = u;
    if (pu != null && cueOK(game) && ((pu < 4.0 && u >= 4.0) || (pu < 16.0 && u >= 16.0))) game.sound.cue('bell', { x: TRAM.x, z: 88, game });
    // humans waiting in front of the tram don't count as stuck
    if (A.haz[0].busy(time)) for (const e of game.cars) { const d = (((A.cross - e.trackS) % game.track.length) + game.track.length) % game.track.length; if (d < 32 && d > 0) e.holdT = 0.25; }
    void fired;
  },

  animate(time) {
    if (!A || !A.tram) return;
    const z = tramZ(time), u = mod(time - TRAM.phase, TRAM.period);
    A.tram.g.position.set(TRAM.x, 0.55 + Math.abs(Math.sin(time * 9)) * (z !== TRAM.zN && z !== TRAM.zS ? 0.12 : 0), z);
    A.tram.g.rotation.y = 0;
    A.tram.sh.position.set(TRAM.x, 0.035, z);
    if (A.key) A.key.rotation.x = z * 0.55; // the wind-up key turns while the tram runs
    const warn = (u > 3.6 && u < 8.4) || (u > 15.6 && u < 20.4);
    const on = warn && Math.floor(time * 3) % 2 === 0;
    A.sig.forEach((m, i) => { m.material.emissiveIntensity = warn ? ((on ? i : i + 1) % 2 ? 2.2 : 0.2) : 0; });
    if (A.lights) A.lights.twinkle(time);
    for (const f of A.flames || []) { const k = 1 + 0.12 * Math.sin(time * 13) + 0.08 * Math.sin(time * 23); f.scale.set(k, 1.9 * k, k); }
  },
};
