// World: Boxemännchen Bakery (Christmas edition, Kleeschen Cup 3 of 4). The floury bench of a bakery before dawn on
// 5 December. On it lies the shop window's giant Boxemännchen, still raw dough, and the road is a strip of baking
// paper laid round its outline: up and over the head, out along the arms to the hands, down into the armpits, round
// the feet and up between the legs. A rolling pin rolls back and forth across the right arm (and both roads either
// side of it); a bowl of egg wash has tipped over on the right leg (slick), flour from a torn sack drifts across the
// road by the head (slow), the dough itself is sticky, and a bench scraper on a folded tea towel makes a jump on the
// left leg. Trays of baked brioche men, the mixing bowl, a stand mixer, the scales and the recipe card fill the bench.
import { tmTools, mod, ss, cueOK } from './timemachine-kit.js';
import { xmasTools, XCOL } from './xmas-kit.js';
import { loadProps } from '../props.js';
import { pour, joined } from '../liquids.js';

const TRACK = [
  [-136, -36], [-100, -40], [-64, -46], [-52, -62], [-54, -86], [-34, -104], [0, -108], [34, -104], [54, -86],
  [52, -62], [64, -46], [100, -40], [136, -36], [160, -20], [152, 6], [104, 8], [70, 18], [62, 44], [72, 72], [72, 96],
  [54, 108], [34, 100], [28, 76], [14, 56], [0, 52], [-14, 56], [-28, 76], [-34, 100], [-54, 108], [-72, 96],
  [-72, 72], [-62, 44], [-70, 18], [-104, 8], [-152, 6], [-160, -20],
];
const W = 15, PI = Math.PI, START = 40;
const TB = { w: 372, d: 262 };
// the rolling pin: its axis runs east-west at x = PIN.x, it rolls north-south across the right arm, waiting at each end
const PIN = { x: 120, zN: -64, zS: 30, len: 36, r: 3.1, period: 23, phase: 1.5 };
function pinZ(t) {
  const u = mod(t - PIN.phase, PIN.period), d = PIN.zS - PIN.zN;
  if (u < 3) return PIN.zN;
  if (u < 11.5) return PIN.zN + d * ss(0, 1, (u - 3) / 8.5);
  if (u < 14.5) return PIN.zS;
  return PIN.zS - d * ss(0, 1, (u - 14.5) / 8.5);
}

// the egg wash running from the lip of the tipped bowl to the puddle on the road (looks only, off the road): points beside the puddle's middle
const EGGRUN = [[4, -2.6], [9, -2.2], [12.6, -2.8], [14.4, -1], [14.4, 2.6], [12, 4], [8, 3], [4, 3.4]];

let A = null;

export default {
  id: 'bakery',
  name: 'Boxemännchen Bakery',
  blurb: 'Race round a giant brioche man on the bakery bench. Mind the rolling pin and the egg wash.',
  vehicle: 'sports',
  seed: 311,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -TB.w / 2, maxX: TB.w / 2, minZ: -TB.d / 2, maxZ: TB.d / 2 },
  fallOffEdges: true,
  floorY: -76,
  offCourse: 16,
  aiDriftWidth: 14.5, // soft dough on the inside, not an edge: Pro drivers may slide here
  offroad: { kind: 'slow', margin: 1.5 },
  skidColor: 0x6a4a2a,
  dustColor: 0xf4efe4,
  wetColors: { butter: 0xeec04a }, // tracks that wheels carry out of the egg wash
  dust: {
    normal: { color: 0xf6f2ea, size: 0.9, life: 0.5, up: 1.4, grav: 3, alpha: 0.25, grow: 2.2, rate: 0.5 },
    slow: { color: 0xfbf9f4, size: 1.1, life: 0.6, up: 2.4, grav: 4, alpha: 0.6, grow: 2.6, rate: 1.4 },
    sticky: { color: 0xead2a0, size: 0.7, life: 0.4, up: 1.5, grav: 14, alpha: 0.8, grow: 1, rate: 1.2 },
    slick: { color: 0xf2c23a, size: 0.6, life: 0.45, up: 2.4, grav: 24, alpha: 0.85, grow: 1, rate: 1.6 },
  },
  lighting: {
    sunDir: [-0.35, 1.2, 0.25], sunColor: 0xffe2b8, sunIntensity: 2.7,
    hemiSky: 0xf2e4cc, hemiGround: 0x7a5a3a, hemiIntensity: 0.62,
    envIntensity: 0.45, exposure: 1.0, background: 0x231b16, shadowRadius: 2.4,
  },
  noGrid(track) { const a = track.nearest(PIN.x, -40).s, b = track.nearest(PIN.x, 7).s; return [[a - 50, a + 34], [b - 50, b + 34]]; },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, geoOf, wedge, table, startLine, edges, scatter, sAt } = TM;
    const X = xmasTools(TM);
    A = { pin: null, prevU: null, haz: [] };
    // objects from Blender (_dev/props/bakery.py, xmas.py); without them the simple versions below
    const BL = K.simpleProps ? null : await loadProps('bakery xmas', K.group);
    TM.use(BL);
    const own = (name, color) => X.as([], (B) => (color == null ? B.mesh(name, B.thin) : B.one(name, color, B.thin))); // one model, seen from both sides
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.85, vertexColors: true });
    const plain = K.std({ color: 0xffffff, roughness: 0.85 });
    const glazed = K.phys({ color: 0xffffff, roughness: 0.32, clearcoat: 0.8, clearcoatRoughness: 0.25, vertexColors: true });

    // ---------------- the bench: pale beech, dusted with flour ----------------
    table({ w: TB.w, d: TB.d, wood: [0xb98552, 0x7a4e2c, 0xd9a670], floorA: '#cfc4b4', floorB: '#a89a88' });
    {
      const c = TX.makeCanvas(1024, 724), g = c.getContext('2d'), rr = K.rng(5);
      g.clearRect(0, 0, 1024, 724);
      for (let i = 0; i < 70; i++) {
        const x = rr() * 1024, y = rr() * 724, rad = 20 + rr() * 90, gr = g.createRadialGradient(x, y, 0, x, y, rad);
        gr.addColorStop(0, `rgba(255,252,246,${0.12 + rr() * 0.22})`); gr.addColorStop(1, 'rgba(255,252,246,0)');
        g.fillStyle = gr; g.fillRect(x - rad, y - rad, rad * 2, rad * 2);
      }
      for (let i = 0; i < 5000; i++) { g.fillStyle = `rgba(255,253,248,${0.2 + rr() * 0.4})`; g.fillRect(rr() * 1024, rr() * 724, 1 + rr() * 2, 1 + rr() * 2); }
      K.mesh(new T.PlaneGeometry(TB.w - 2, TB.d - 2), K.std({ map: TX.toTexture(c, { wrap: false }), transparent: true, roughness: 1, depthWrite: false }), 0, 0.03, 0, { rx: -PI / 2, cast: false });
    }

    // ---------------- the giant raw-dough Boxemännchen inside the road (sticky) ----------------
    {
      // its outline: points beside the road on the inside, dropping those that would loop at the tight turns
      const L = track.length, pts = [];
      let side = 1;
      { const s0 = track.nearest(110, -38).s, a = track.place(s0, 12), b = track.place(s0, -12); side = Math.hypot(a.x, a.z + 20) < Math.hypot(b.x, b.z + 20) ? 1 : -1; }
      for (let s = 0; s < L; s += 2.5) { const q = track.place(s, side * (W / 2 + 2.2)); if (track.distTo(q.x, q.z).dist >= W / 2 + 1.9) pts.push([q.x, q.z]); }
      A.dough = pts;
      if (BL) BL.place('dough', 0, 0, 0, { mat: BL.thin });
      const doughTx = BL ? {} : TX.mottledTextures({ size: 512, a: 0xf0cf86, b: 0xe2b96a, seed: 31, period: 18, bump: 1.4 });
      for (const t of Object.values(doughTx)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(0.3, 0.3); }
      if (!BL) K.flatShape(pts, K.phys({ map: doughTx.map, normalMap: doughTx.normalMap, normalScale: new T.Vector2(0.7, 0.7), roughness: 0.62, clearcoat: 0.15, sheen: 0.4, sheenColor: 0xfff2d8 }), -1.0, { extrude: 1.2, bevel: 0.6, receive: true, cast: true });
      K.surface('sticky', { poly: pts });
      // its face and buttons: raisin eyes, a smile cut into the dough, chocolate buttons, pearl sugar
      if (BL) BL.many('bigraisin', [{ x: -14, y: 2.1, z: -82, ry: 0.4 }, { x: 14, y: 2.1, z: -82, ry: 2.5 }], { cell: 0 });
      else toy([P(G.sph(4.2, 12), XCOL.raisin, -14, 1.1, -82, { sy: 0.5 }), P(G.sph(4.2, 12), XCOL.raisin, 14, 1.1, -82, { sy: 0.5 })], glazed);
      const smile = [];
      for (let i = 0; i <= 12; i++) { const a = PI * 0.2 + (i / 12) * PI * 0.6; smile.push({ x: Math.cos(a) * 20, y: 0.75, z: -88 + Math.sin(a) * 14, ry: -a, s: 1 }); }
      if (!BL) K.instances(new T.BoxGeometry(3.4, 0.4, 1.2), K.std({ color: 0xc9a46a, roughness: 0.8 }), smile, { cast: false });
      if (BL) BL.many('button', [-20, 4, 28].map((z, i) => ({ x: 0, y: 0.72, z, ry: i * 0.5 })), { cell: 0 });
      else for (const z of [-20, 4, 28]) toy([P(G.cyl(5, 5.6, 2.4, 18), 0x4a2a18, 0, 1.6, 0), P(G.sph(2.4, 10), 0x5a341e, 0, 2.8, 0, { sy: 0.5 })], glazed, 0, 0, z);
      // the nose pinch and a flour handprint
      if (!BL) toy([P(G.sph(2.6, 10), 0xeed6a6, 0, 0.9, 0, { sy: 0.5 })], matte, 0, 0, -73);
      const sug = [];
      for (let i = 0; i < 160; i++) { const x = r.range(-150, 150), z = r.range(-100, 100); if (K.offRoad(x, z, 3) && pointIn(pts, x, z)) sug.push({ x, y: 0.7, z, ry: r() * 6, rx: r() * 3, s: r.range(0.6, 1.2), color: 0xfbf7ee }); }
      if (BL) TM.instances(null, null, sug.map((o) => ({ ...o, y: 1.02 })), { model: 'nib2', cast: false, cell: 160 });
      else K.instances(G.ico(0.55), plain, sug, { colors: true, cast: false });
    }

    // ---------------- the road: a strip of baking paper with pearl sugar along its edges ----------------
    {
      const pa = TX.mottledTextures({ size: 256, a: 0xfbf8f2, b: 0xf0eadf, seed: 9, period: 10, bump: 0.8 });
      for (const t of Object.values(pa)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(1.4, 1); }
      K.ribbon({ mat: K.std({ map: pa.map, normalMap: pa.normalMap, normalScale: new T.Vector2(0.35, 0.35), roughness: 0.55 }), y: 0.06, vScale: 12 });
      // the paper's folded edges
      for (const sd of [-1, 1]) K.ribbon({ mat: K.std({ color: 0xc9b48a, roughness: 0.6 }), width: 0.6, y: 0.075, vScale: 8, offset: sd * (W / 2 - 0.3) });
      // no sugar where the egg bowl lies (the numbers are drawn all the same)
      const eggAt = track.place(sAt(70, 62), W / 2 - 3.5), underBowl = (q) => BL && Math.abs(q.x - eggAt.x - 17) < 8 && Math.abs(q.z - eggAt.z - 2) < 9.5;
      edges(G.ico(0.62), plain, 1.5, 0.65, (p) => ({ x: p.x + r.range(-0.3, 0.3), y: underBowl(p) ? -3 : 0.35, z: p.z + r.range(-0.3, 0.3), ry: r() * 6, rx: r() * 3, s: r.range(0.75, 1.25), color: r() < 0.9 ? 0xfbf8f0 : 0xf2e6c8 }), { cast: false, model: 'nib1', cell: 130 });
      startLine(START, 0.09, '#5a341e', '#f6ead2');
    }

    // ---------------- the rolling pin across the right arm ----------------
    {
      const grp = new T.Group();
      const wood = K.std({ color: 0xd9b07a, roughness: 0.55 });
      const roll = BL ? BL.mesh('pin') : new T.Mesh(new T.CylinderGeometry(PIN.r, PIN.r, PIN.len, 24).rotateZ(PI / 2), wood);
      roll.castShadow = true; grp.add(roll);
      if (BL) for (const sx of [-1, 1]) { const hnd = BL.mesh('pinhandle'); hnd.position.x = sx * (PIN.len / 2); hnd.rotation.y = sx < 0 ? PI : 0; grp.add(hnd); }
      else for (const sx of [-1, 1]) {
        const hnd = new T.Mesh(geoOf([P(G.cyl(1.0, 1.0, 2.2, 10), 0xc89a62, 0, 0, 0, { rz: PI / 2 }), P(G.cyl(1.3, 1.1, 9, 12), 0xb88a52, sx * 5.4, 0, 0, { rz: PI / 2 }), P(G.sph(1.3, 10), 0xb88a52, sx * 9.9, 0, 0)]), K.std({ vertexColors: true, roughness: 0.5 }));
        hnd.position.x = sx * (PIN.len / 2 + 1.1); hnd.castShadow = true; grp.add(hnd);
      }
      // a dusting of flour stuck to the pin
      const fl = new T.Mesh(new T.CylinderGeometry(PIN.r + 0.04, PIN.r + 0.04, PIN.len * 0.9, 24, 1, true).rotateZ(PI / 2), K.std({ color: 0xffffff, transparent: true, opacity: 0.35, roughness: 1, depthWrite: false }));
      if (!BL) grp.add(fl);
      K.add(grp);
      const sh = K.contact(PIN.x, PIN.zN, PIN.len / 2 + 10, PIN.r * 1.4, 0.38);
      A.pin = { grp, roll, fl, sh };
      K.mover({ type: 'capsule', r: PIN.r, h: PIN.r * 2.2 }, (t) => { const z = pinZ(t); return { x1: PIN.x - PIN.len / 2 - 10, z1: z, x2: PIN.x + PIN.len / 2 + 10, z2: z }; });
      // the pin sweeps a whole stretch of each arm road at once. busy: it will be on the road in the next 3.4 s (the
      // warning). Computer drivers time their run past it from the start of the stretch (east-bound above the arm,
      // west-bound below it): hit, see Game.aiTiming
      const x0 = PIN.x - PIN.len / 2 - 14, x1 = PIN.x + PIN.len / 2 + 14;
      for (const [ex, zr] of [[x0, -40], [x1, 7]]) {
        const s = sAt(ex, zr), rz = track.at(sAt(PIN.x, zr)).z;
        const on = (t) => Math.abs(pinZ(t) - rz) < W / 2 + PIN.r + 2;
        const run = x1 - x0 + 2, zs = []; // the road's middle every 4 units along the stretch
        for (let u = 0; u <= run + 4; u += 4) { const q = track.at(s + u); zs.push(Math.abs(q.x - PIN.x) < PIN.len / 2 + 16 ? q.z : 1e9); }
        A.haz.push({ run, stop: 8, lanes: [-5.4, 0, 5.4], hit: (t, u, lat) => Math.abs(pinZ(t) - zs[Math.round(u / 4)] - (zr < 0 ? lat : -lat)) < PIN.r + 2.2, s, lo: -W / 2, hi: W / 2, warn: 'Rolling pin', busy: (t) => { for (let k = 0; k <= 3.4; k += 0.4) if (on(t + k)) return true; return false; } });
      }
    }

    // ---------------- egg wash tipped over on the right leg (slick), the pastry brush beside it ----------------
    {
      const s = sAt(70, 62), p = track.place(s, W / 2 - 3.5);
      const sp = K.spill(p.x + 1, p.z, 5.6, K.liquid(0xf2b52a, { roughness: 0.04, transparent: true, opacity: 0.9 }), { lump: 0.4, stretch: 1.7, angle: PI / 2 - 0.2, thick: 0.1 });
      K.surface('slick', { poly: sp.poly, liquid: 'butter' });
      if (BL) { sp.mesh.removeFromParent(); pour(K, [{ poly: joined([sp.poly, EGGRUN.map(([u, v]) => [p.x + u, p.z + v])], p.x + 1, p.z, 90, 2.2), x: p.x + 1, z: p.z, y: 0.09, h: 0.4, near: true }], 'butter', { look: 'egg', envMapIntensity: 1.2 }); }
      const bx = p.x + 18, bz = p.z + 2;
      const bowl = BL ? BL.place('eggbowl', bx, 4.4, bz, { mat: BL.thin }) : K.mesh(K.lathe([[0, 0.2], [6, 0.2], [8.2, 3.2], [8.6, 4.6], [8.2, 4.7], [7.6, 3.6], [5.6, 1], [0, 1]], 36), K.ceramic(0x3a6fb8), bx, 4.4, bz);
      bowl.rotation.z = 1.25; bowl.rotation.y = 0.2;
      K.circle(bx, bz, 6, 9, { mat: 'ceramic' }); K.contact(bx, bz, 8, 6, 0.4);
      if (BL) { BL.place('brush', p.x + 17, 0, p.z - 13, { ry: -0.35, mat: BL.thin }); BL.place('eggshell1', p.x + 21, 0, p.z + 15.5, { mat: BL.thin }); BL.place('eggshell2', p.x + 27, 0, p.z + 13, { ry: 2, mat: BL.thin }); }
      else toy([P(G.cyl(0.6, 0.7, 14, 8), 0xc89a62, 0, 0, 0, { rz: PI / 2 }), P(G.box(3.6, 1.2, 3.2), 0xd9b07a, 8, 0, 0), P(G.box(3.2, 0.8, 3.0), 0xf2d27a, 11, 0, 0)], matte, p.x + 12, 1, p.z - 9, 0.6);
    }

    // computer drivers keep to the short way through the flour and to the dry side of the egg
    for (const [x, z, run, side] of [[34, -104, 38, 5], [66, 52, 22, -5.2]]) A.haz.push({ s: sAt(x, z), run, side, lo: 0, hi: 0, busy: () => false });

    // ---------------- the flour sack by the head, its flour drifting across the road (slow) ----------------
    {
      const fx = 92, fz = -100;
      if (BL) BL.place('floursack', fx, 0, fz, { ry: 0.35, mat: BL.thin });
      const jute = BL ? {} : TX.mottledTextures({ size: 256, a: 0xe8dcc4, b: 0xcbb994, seed: 14, period: 30, bump: 2 });
      const lab = TX.makeCanvas(256, 128), lg = lab.getContext('2d');
      lg.fillStyle = 'rgba(0,0,0,0)'; lg.clearRect(0, 0, 256, 128); lg.fillStyle = '#7a2a1a'; lg.textAlign = 'center'; lg.font = '40px "Lilita One", sans-serif'; lg.fillText('MIEL', 128, 54); lg.font = '22px "Rubik", sans-serif'; lg.fillText('Type 550 · 25 kg', 128, 92);
      const sack = BL ? null : K.mesh(new T.CapsuleGeometry(13, 22, 6, 20).rotateZ(PI / 2), K.std({ map: jute.map, normalMap: jute.normalMap, roughness: 1 }), fx, 9, fz, { ry: 0.35 });
      if (sack) sack.scale.set(1, 0.7, 1);
      if (!BL) K.mesh(new T.PlaneGeometry(22, 11), K.std({ map: TX.toTexture(lab, { wrap: false }), transparent: true, roughness: 1, depthWrite: false }), fx - 2, 17.6, fz + 2, { rx: -1.2, ry: 0.35, cast: false });
      K.capsule(fx - 22 * Math.cos(0.35), fz + 22 * Math.sin(0.35), fx + 22 * Math.cos(0.35), fz - 22 * Math.sin(0.35), 12, 18, { mat: 'soft' }); K.contact(fx, fz, 26, 14, 0.4, -0.35);
      // the drift: soft white heaps from the torn corner to the road and across it
      const s = sAt(48, -92), p = track.place(s, 0);
      const drift = K.spill(p.x + 4, p.z - 2, 10, K.std({ color: 0xfdfbf6, roughness: 1 }), { lump: 0.5, stretch: 1.4, angle: -0.6, thick: 0.35, y: 0.3 });
      K.surface('slow', { poly: drift.poly });
      if (BL) {
        // loose flour, without a soaked edge
        drift.mesh.removeFromParent();
        const n = K.group.children.length;
        pour(K, [{ poly: drift.poly, x: p.x + 4, z: p.z - 2, y: 0.1, h: 0.42, near: true }], 'wax', { look: 'milk', color: 0xfff3de, roughness: 1, clearcoat: 0.01, clearcoatRoughness: 1, envMapIntensity: 0.4 });
        K.group.children[n].removeFromParent();
      }
      const heaps = [];
      for (let i = 0; i < 30; i++) { const a = r() * 6.28, d = Math.sqrt(r()) * 9; heaps.push({ x: p.x + 8 + Math.cos(a) * d * 1.4, y: 0.1, z: p.z - 4 + Math.sin(a) * d, s: r.range(1, 2.4), sy: r.range(0.2, 0.45) }); }
      TM.instances(new T.SphereGeometry(1, 10, 6, 0, PI * 2, 0, PI / 2), K.std({ color: 0xfefcf8, roughness: 1 }), BL ? heaps.map((o) => ({ ...o, sy: o.sy * 1.8 })) : heaps, { cast: false, model: 'flour2 flour3', cell: 0 });
      // a scoop lying in it
      if (BL) BL.place('scoop', fx - 14, 0, fz + 24, { ry: 2.7, mat: BL.thin });
      else toy([P(G.cyl(3, 2.6, 6, 16), 0xb8bcc4, 0, 0, 0, { rz: PI / 2 }), P(G.cyl(0.8, 0.8, 7, 8), 0x2c2c30, -6.4, 0, 0, { rz: PI / 2 })], K.metal(0xffffff, 0.3, { vertexColors: true }), fx - 22, 3, fz + 14, 0.8);
    }

    // ---------------- the jump on the left leg: a bench scraper on a folded tea towel ----------------
    {
      const s = sAt(-72, 86), len = 8, h = 2.1, p = track.at(s);
      K.ramp(p.x, p.z, p.angle, len, W + 1.5, h, 0).mat = 'metal';
      if (BL) BL.place('scraper', p.x, 0.02, p.z, { ry: -p.angle });
      const tc = TX.makeCanvas(256, 256), g = tc.getContext('2d');
      g.fillStyle = '#f6f2ea'; g.fillRect(0, 0, 256, 256); g.fillStyle = 'rgba(200,40,58,0.85)';
      for (let i = 0; i < 256; i += 32) { g.fillRect(i, 0, 12, 256); g.fillRect(0, i, 256, 12); }
      const towel = BL ? null : K.mesh(wedge(len, h - 0.3, 3, W + 6), K.std({ map: TX.toTexture(tc, { repeat: [0.12, 0.12] }), roughness: 1 }), p.x, 0.02, p.z);
      if (towel) towel.rotation.y = -p.angle;
      const ls = Math.hypot(len, h), sg = new T.PlaneGeometry(ls, W + 1.5).rotateX(-PI / 2).rotateZ(Math.atan2(h, len));
      if (!BL) K.mesh(sg, K.metal(0xd4d8de, 0.25), p.x, h / 2 + 0.06, p.z).rotation.y = -p.angle;
      const hq = track.place(s - len / 2 - 1.2, 0);
      if (!BL) toy([P(G.rbox(2.4, 1.6, W + 1.5, 0.7), 0x2c2c30, 0, 0.8, 0)], paint, hq.x, 0, hq.z, p.angle);
    }

    // ---------------- trays of baked Boxemännchen (south-east and south-west corners) ----------------
    const men = [];
    const tray = (cx, cz, a, n) => {
      const w = 46, d = 32, ca = Math.cos(a), sa = Math.sin(a);
      if (BL) BL.place('tray', cx, 0, cz, { ry: -a, mat: BL.thin });
      else toy([P(G.box(w, 0.4, d), 0x5a5a60, 0, 0.2, 0), P(G.box(w, 1.4, 0.6), 0x6a6a70, 0, 0.7, d / 2), P(G.box(w, 1.4, 0.6), 0x6a6a70, 0, 0.7, -d / 2), P(G.box(0.6, 1.4, d), 0x6a6a70, w / 2, 0.7, 0), P(G.box(0.6, 1.4, d), 0x6a6a70, -w / 2, 0.7, 0)], K.metal(0xffffff, 0.45, { vertexColors: true }), cx, 0, cz, a);
      if (!BL) K.mesh(new T.PlaneGeometry(w - 2, d - 2), K.std({ color: 0xe9dcbe, roughness: 0.8 }), cx, 0.45, cz, { rx: -PI / 2, rz: -a, cast: false });
      for (let i = 0; i < n; i++) {
        const lx = -w / 2 + 8 + (i % 3) * 15, lz = i < 3 ? -7 : 8, x = cx + lx * ca - lz * sa, z = cz + lx * sa + lz * ca;
        const turn = a - PI / 2 + r.range(-0.15, 0.15);
        if (BL) men.push({ x, y: 0.42, z, ry: -turn, s: 13 / 15 });
        else toy(X.boxemann(13), glazed, x, 0.4, z, turn);
      }
      K.box(cx, cz, w / 2, d / 2, a, 4, { mat: 'metal' }); K.contact(cx, cz, w / 2 + 2, d / 2 + 2, 0.35, a);
    };
    tray(140, 86, 0.08, 6); tray(130, 46, -0.05, 5);
    tray(-138, 84, -0.1, 6);
    if (BL) BL.many('boxemann', men, { cell: 190 });

    // ---------------- the mixing bowl and the stand mixer (north-west), the scales and the recipe card ----------------
    {
      const mx = -100, mz = -90;
      if (BL) { BL.place('mixbowl', mx, 0, mz, { mat: BL.thin }); BL.place('mixer', -150, 0, -104, { mat: BL.thin }); BL.place('scales', 150, 0, -80, { mat: BL.thin }); }
      if (!BL) K.mesh(K.lathe([[0, 0], [11, 0], [16, 5], [19, 12], [19.6, 15], [18.8, 15.2], [18.2, 12], [15, 5.6], [10, 1], [0, 1]], 40), K.metal(0xd8dce2, 0.2), mx, 0, mz);
      if (!BL) K.mesh(new T.SphereGeometry(15, 24, 12, 0, PI * 2, 0, PI / 2.6), K.phys({ color: 0xf2dfb4, roughness: 0.6, sheen: 0.4 }), mx, 4.5, mz, { scale: 1 }).scale.y = 0.55;
      K.circle(mx, mz, 19, 15, { mat: 'metal' }); K.contact(mx, mz, 21, 21, 0.4);
      if (!BL) toy([P(G.cyl(0.8, 0.8, 30, 8), 0xc89a62, 0, 0, 0, { rz: PI / 2 }), P(G.sph(2.6, 10), 0xc89a62, 16, 0, 0, { sy: 0.4 })], matte, mx + 10, 17, mz + 2, 0.5).rotation.z = 0.5;
      // stand mixer at the north edge
      const sx = -150, sz = -104;
      if (!BL) toy([P(G.rbox(22, 6, 30, 3), 0xc8283a, 0, 3, 0), P(G.rbox(10, 34, 10, 4), 0xc8283a, 0, 20, -10), P(G.rbox(14, 10, 32, 5), 0xc8283a, 0, 40, 2), P(G.cyl(9, 7, 14, 24), 0xd8dce2, 0, 13, 5), P(G.cyl(0.8, 0.8, 6, 8), 0xd8dce2, 0, 31, 6), P(G.box(1.4, 1.4, 4), 0xf2f2f2, 6, 44, -8)], K.plastic(0xffffff, 0.25, { vertexColors: true }), sx, 0, sz);
      K.box(sx, sz, 11, 15, 0, 46, { mat: 'metal' }); K.contact(sx, sz, 14, 17, 0.4);
      // kitchen scales with a lump of dough on the pan
      const kx = 150, kz = -80;
      if (!BL) toy([P(G.rbox(22, 4, 18, 2), 0xf2efe8, 0, 2, 0), P(G.cyl(9, 8, 1.2, 28), 0xd8dce2, 0, 4.6, 0), P(G.box(9, 0.3, 4), 0x2c3a2c, 0, 4.1, 8.6)], K.plastic(0xffffff, 0.3, { vertexColors: true }), kx, 0, kz);
      if (!BL) K.mesh(new T.SphereGeometry(7, 20, 12), K.phys({ color: 0xf2dfb4, roughness: 0.6, sheen: 0.4 }), kx, 6.2, kz, { scale: 1 }).scale.y = 0.55;
      K.box(kx, kz, 11, 9, 0, 9, { mat: 'plastic' }); K.contact(kx, kz, 13, 11, 0.35);
      const dg = TX.makeCanvas(128, 48), dgg = dg.getContext('2d'); dgg.fillStyle = '#2c3a2c'; dgg.fillRect(0, 0, 128, 48); dgg.fillStyle = '#9cf09c'; dgg.font = '34px monospace'; dgg.textAlign = 'center'; dgg.fillText('0550 g', 64, 36, 120);
      if (!BL) K.mesh(new T.PlaneGeometry(8.6, 3.4), K.std({ map: TX.toTexture(dg, { wrap: false }), emissive: 0x9cf09c, emissiveIntensity: 0.4, emissiveMap: TX.toTexture(dg, { wrap: false }) }), kx, 4.28, kz + 8.7, { rx: -PI / 2, cast: false });
      // the recipe card
      TM.flat(-120, 40, 28, 20, (g, w, h) => {
        g.fillStyle = '#fbf6e6'; g.fillRect(0, 0, w, h); g.fillStyle = '#c8283a'; g.fillRect(0, 0, w, h * 0.06);
        g.fillStyle = '#6a2a1a'; g.font = `${Math.round(h * 0.12)}px "Lilita One", sans-serif`; g.fillText('Boxemännercher', w * 0.06, h * 0.22, w * 0.88);
        g.fillStyle = '#3a3a3a'; g.font = `${Math.round(h * 0.075)}px "Rubik", sans-serif`;
        ['500 g Miel', '250 ml Mëllech', '80 g Botter, 60 g Zocker', '1 Ee, 20 g Hief, e Kniff Salz', 'Rosinnen fir d\'Aen'].forEach((l, i) => g.fillText(l, w * 0.08, h * (0.38 + i * 0.12), w * 0.86));
      }, { y: 0.05, ang: 0.18, px: 512 });
      // cookie cutters, a whisk, raisins in a little bowl
      if (BL) { BL.place('cutstar', -168, 0, 46, { mat: BL.thin }); BL.place('cutman', -102, 0, 64, { ry: 0.7, mat: BL.thin }); BL.place('raisinbowl', 170, 0, -62, { mat: BL.thin }); BL.place('bags', 0, 0, 116, { mat: BL.thin }); }
      if (!BL) toy([P(G.tor(5, 0.35, PI * 2, 5), 0xc8cdd4, 0, 0.4, 0, { rx: PI / 2 })], K.metal(0xffffff, 0.3, { vertexColors: true }), -168, 0, 46);
      if (!BL) toy([P(G.tor(4, 0.35, PI * 2, 24), 0xc8cdd4, 0, 0.4, 0, { rx: PI / 2 })], K.metal(0xffffff, 0.3, { vertexColors: true }), -102, 0, 64);
      if (!BL) K.mesh(K.lathe([[0, 0], [4, 0], [5.6, 3], [5.8, 3.2], [5.4, 3.2], [3.8, 0.6], [0, 0.6]], 24), K.ceramic(0xf6f2ea), 170, 0, -62);
      if (!BL) toy([...Array(14)].map((_, i) => P(G.sph(0.7, 6), XCOL.raisin, Math.cos(i * 2.4) * (i % 4) * 0.9, 1.6 + (i % 3) * 0.3, Math.sin(i * 2.4) * (i % 4) * 0.9, { sy: 0.6 })), matte, 170, 0, -62);
      K.circle(170, -62, 5.8, 3.2, { mat: 'ceramic' });
      // a stack of paper bags for the shop
      const bag = TX.makeCanvas(256, 128), bg = bag.getContext('2d'); bg.fillStyle = '#e8d8b8'; bg.fillRect(0, 0, 256, 128); bg.fillStyle = '#c8283a'; bg.textAlign = 'center'; bg.font = '34px "Lilita One", sans-serif'; bg.fillText('Bäckerei', 128, 56); bg.font = '22px "Rubik", sans-serif'; bg.fillText('frësch all Moien', 128, 96);
      if (!BL) K.mesh(new T.BoxGeometry(30, 2.4, 16), [K.std({ color: 0xe0cfa8 }), K.std({ color: 0xe0cfa8 }), K.std({ map: TX.toTexture(bag, { wrap: false }), roughness: 0.9 }), K.std({ color: 0xe0cfa8 }), K.std({ color: 0xe0cfa8 }), K.std({ color: 0xe0cfa8 })], 0, 1.2, 116);
      K.box(0, 116, 15, 8, 0, 2.6, { mat: 'paper' });
    }

    // ---------------- pushable raisins and hazelnuts, a chocolate Kleeschen ----------------
    {
      const sph = (r0, parts) => { const gg = geoOf(parts); gg.translate(0, -r0, 0); return new T.Mesh(gg, glazed); };
      for (const [x, z] of [[150, -26], [160, 0], [108, 14], [60, 100], [-56, 112], [-150, -2], [-120, -42], [-60, -60], [30, -110], [-12, -108]]) {
        const m = BL ? K.add(new T.Group().add(BL.mesh('raisin'))) : K.add(sph(1.1, [P(G.sph(1.1, 8), XCOL.raisin, 0, 1.1, 0, { sx: 1.3, sy: 0.8 })]));
        K.physics.addDynamic({ x, z, r: 1.1, m: 0.25, h: 1.8, mesh: m, friction: 9, baseY: 1.1, mat: 'soft' });
      }
      for (const [x, z] of [[84, 30], [86, 112], [-88, 30], [-96, -18], [-20, 84], [20, 84]]) {
        const m = BL ? K.add(new T.Group().add(BL.mesh('hazel'))) : K.add(sph(1.6, [P(G.sph(1.6, 10), 0x9a6a3a, 0, 1.6, 0), P(G.sph(0.9, 6), 0xd8c09a, 0, 2.6, 0, { sy: 0.4 })]));
        K.physics.addDynamic({ x, z, r: 1.6, m: 0.4, h: 3.2, mesh: m, friction: 6, baseY: 1.6 });
      }
      toy(X.chocKleeschen(14), K.std({ color: 0xffffff, roughness: 0.22, metalness: 0.85, vertexColors: true }), 170, 0, 30, 0.3);
      K.circle(170, 30, 3, 14, { mat: 'sugar' });
    }
    // flour dust on everything: fine white specks scattered over the bench
    scatter(G.sph(0.3, 5), K.std({ color: 0xffffff, roughness: 1 }), 90, [-182, 182, -128, 128], 0.6, (x, z) => ({ x, y: 0.03, z, s: r.range(0.5, 1.1), sy: 0.2 }), { cast: false, model: 'flour1', cell: 190 });
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.pin) return;
    // a wooden clunk as the pin starts to roll (cue), and cars queuing for it don't count as stuck
    const u = mod(time - PIN.phase, PIN.period), pu = A.prevU;
    A.prevU = u;
    if (pu != null && cueOK(game) && ((pu < 2.6 && u >= 2.6) || (pu < 14.1 && u >= 14.1))) game.sound.cue('clank', { x: PIN.x, z: pinZ(time), game });
    for (const h of A.haz) if (h.busy(time)) for (const e of game.cars) { const d = (((h.s - e.trackS) % game.track.length) + game.track.length) % game.track.length; if (d < 30 && d > 0) e.holdT = 0.25; }
  },

  animate(time) {
    if (!A || !A.pin) return;
    const z = pinZ(time);
    A.pin.grp.position.set(PIN.x, PIN.r + 0.45, z);
    A.pin.roll.rotation.x = z / PIN.r;
    A.pin.fl.rotation.x = z / PIN.r;
    A.pin.sh.position.set(PIN.x, 0.86, z);
  },
};

// point-in-polygon (even-odd) for decoration placement
function pointIn(poly, x, z) {
  let c = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const [xi, zi] = poly[i], [xj, zj] = poly[j];
    if ((zi > z) !== (zj > z) && x < ((xj - xi) * (z - zi)) / (zj - zi) + xi) c = !c;
  }
  return c;
}
