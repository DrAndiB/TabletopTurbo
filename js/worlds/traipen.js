// World: Midnight Träipen (Gudde Rutsch!, Chrëschtdag Cup 3 of 4). The kitchen worktop after midnight mass on
// Christmas Eve, when Luxembourg eats Träipen (black pudding) with mashed potatoes and apple sauce. Toy SUVs race on
// a tea towel laid out as a road: round the hot pan on the hob, where the Träipen sizzle and the fat spits every so
// often (the ring under the pan glows brighter first, then it pops and shoves what is near), past the plate that is
// already served, through a spoonful of mash (sticky) and spilt apple sauce (slick), round the potato pot and over
// a slice of the Bûche de Noël for a jump. The Advent wreath burns with all four candles, the clock says twelve,
// and potatoes and onions roll about.
import { tmTools, blast, mod, cueOK } from './timemachine-kit.js';
import { xmasTools } from './xmas-kit.js';
import { loadProps } from '../props.js';
import { pour, joined } from '../liquids.js';

const TRACK = [
  [-136, 84], [-70, 90], [0, 86], [60, 90], [118, 84], [148, 60], [154, 20], [152, -40], [146, -76], [112, -90], [80, -76],
  [74, -36], [52, -4], [10, 12], [-36, 2], [-60, -30], [-58, -66], [-84, -92], [-126, -90], [-156, -62], [-160, -10], [-156, 50],
];
const W = 15, PI = Math.PI, TAU = PI * 2, START = 40;
const TB = { w: 372, d: 256 };
const PAN = { x: 112, z: -52, r: 21 };
const SPIT = { period: 11, warn: 2.2, phase: 5, r: 50, force: 12, drops: 7 };
const spitU = (t) => mod(t - SPIT.phase, SPIT.period);

let A = null;

// polished granite: dark ground, crisp grains of light and dark feldspar, a few glints of mica
function granite(K) {
  const { TX } = K, n = 1024, c = TX.makeCanvas(n), g = c.getContext('2d'), r = K.rng(81);
  g.fillStyle = '#474b53'; g.fillRect(0, 0, n, n);
  const grain = (x, y, s, col) => {
    g.fillStyle = col; const m = 5 + Math.floor(r() * 3), a0 = r() * 6;
    for (const ox of [0, x < 24 ? n : x > n - 24 ? -n : 0]) for (const oy of [0, y < 24 ? n : y > n - 24 ? -n : 0]) { g.beginPath(); for (let i = 0; i < m; i++) { const a = a0 + (i / m) * TAU, q = s * (0.6 + 0.4 * ((i * 7 + m) % 5) / 4); g.lineTo(x + ox + Math.cos(a) * q, y + oy + Math.sin(a) * q * 0.75); } g.fill(); }
  };
  for (const [count, s0, s1, cols] of [[2600, 5, 14, ['#3b3f47', '#525761', '#41454e', '#5b606a']], [4200, 2, 6, ['#6d727c', '#2b2e35', '#7f848d', '#343840', '#5f5a58']], [2000, 1, 3, ['#8f939a', '#1d1f25', '#83807c', '#9a9da2']], [260, 1, 2, ['#c4c7ca']]]) for (let i = 0; i < count; i++) grain(r() * n, r() * n, s0 + r() * (s1 - s0), cols[Math.floor(r() * cols.length)]);
  return TX.toTexture(c, { repeat: [5, 3.45] });
}

export default {
  id: 'traipen',
  name: 'Midnight Träipen',
  blurb: 'The kitchen after midnight mass: round a spitting pan of Träipen, through mash and apple sauce.',
  vehicle: 'suv',
  seed: 1224,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -TB.w / 2, maxX: TB.w / 2, minZ: -TB.d / 2, maxZ: TB.d / 2 },
  fallOffEdges: true,
  floorY: -76,
  offCourse: 16,
  offroad: { kind: 'slow', margin: 1.5 },
  skidColor: 0x5a4a3a,
  dustColor: 0xb8b4ae,
  wetColors: { glue: 0xe6d8a6, honey: 0xd2a04a }, // tracks that wheels carry out of the mash and the apple sauce
  headlights: { intensity: 46, distance: 50, angle: 0.62, color: 0xfff0d8 },
  dust: {
    normal: null,
    slow: { color: 0x9a9aa2, size: 0.7, life: 0.4, up: 2, grav: 10, alpha: 0.3, grow: 1.4, rate: 0.8 },
    sticky: { color: 0xf2e6b8, size: 0.7, life: 0.45, up: 2.4, grav: 22, alpha: 0.9, grow: 1, rate: 1.8 },
    slick: { color: 0xe8b84a, size: 0.6, life: 0.45, up: 3, grav: 26, alpha: 0.7, grow: 1, rate: 1.6 },
  },
  lighting: {
    sunDir: [-0.35, 1, 0.45], sunColor: 0xffd2a0, sunIntensity: 1.9,
    hemiSky: 0x6a7696, hemiGround: 0x4a3626, hemiIntensity: 0.62,
    envIntensity: 0.4, exposure: 1.0, background: 0x0c0c14, shadowRadius: 2.8,
  },
  noGrid(track) { const s = track.nearest(PAN.x, PAN.z - 38).s; return [[s - 60, s + 50]]; },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, wedge, table, startLine, sAt } = TM;
    const X = xmasTools(TM);
    // objects from Blender (_dev/props/traipen.py, xmas.py); without them the simple versions below
    const BL = K.simpleProps ? null : await loadProps('traipen xmas', K.group);
    TM.use(BL);
    const put = (name, x, y, z, a = 0, scale = 1) => BL.place(name, x, y, z, { ry: -a, scale, mat: BL.thin });
    A = { haz: [], flames: [], prevU: null, drops: [], ring: null, bubbles: null, steam: [], hands: null, pops: 0 };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true });
    const china = K.ceramic(0xffffff, { vertexColors: true });
    const steel = K.metal(0xffffff, 0.28, { vertexColors: true });

    // ---------------- the worktop: speckled stone on the table, the black glass hob in the north-east ----------------
    table({ w: TB.w, d: TB.d, wood: [0x8a6a4a, 0x5a4028, 0xa88660], floorA: '#3a3632', floorB: '#2c2826' });
    {
      if (BL) K.mesh(new T.PlaneGeometry(TB.w - 2, TB.d - 2), K.std({ map: granite(K), roughness: 0.42 }), 0, 0.02, 0, { rx: -PI / 2, cast: false });
      else {
        const st = TX.mottledTextures({ size: 512, a: 0x5c606a, b: 0x474b55, seed: 12, period: 9, bump: 1.2 });
        for (const t of Object.values(st)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(7, 5); }
        K.mesh(new T.PlaneGeometry(TB.w - 2, TB.d - 2), K.std({ map: st.map, normalMap: st.normalMap, normalScale: new T.Vector2(0.3, 0.3), roughness: 0.55 }), 0, 0.02, 0, { rx: -PI / 2, cast: false });
      }
      // the hob
      const hx = 109, hz = -60, hw = 126, hd = 118;
      K.mesh(new T.PlaneGeometry(hw, hd), K.phys({ color: 0x101014, roughness: 0.12, metalness: 0.2, clearcoat: 1, clearcoatRoughness: 0.05 }), hx, 0.04, hz, { rx: -PI / 2, cast: false });
      const frame = K.metal(0x9a9ea6, 0.3);
      for (const [dx, dz, w, d] of [[0, -hd / 2, hw + 1.6, 1.6], [0, hd / 2, hw + 1.6, 1.6], [-hw / 2, 0, 1.6, hd], [hw / 2, 0, 1.6, hd]]) K.mesh(new T.BoxGeometry(w, 0.12, d), frame, hx + dx, 0.06, hz + dz, { cast: false });
      const zone = (x, z, rad, glow) => {
        for (const k of [1, 0.72, 0.44]) K.mesh(new T.RingGeometry(rad * k - 0.25, rad * k + 0.25, 48), new T.MeshBasicMaterial({ color: 0x6a6e76, transparent: true, opacity: 0.6 }), x, 0.05, z, { rx: -PI / 2, cast: false });
        if (!glow) return null;
        const c = TX.makeCanvas(256), g = c.getContext('2d'), gr = g.createRadialGradient(128, 128, 20, 128, 128, 128);
        gr.addColorStop(0, 'rgba(255,90,30,0.9)'); gr.addColorStop(0.7, 'rgba(255,60,20,0.7)'); gr.addColorStop(1, 'rgba(255,40,10,0)');
        g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
        g.strokeStyle = 'rgba(60,10,0,0.5)'; g.lineWidth = 5; for (let i = 1; i < 7; i++) { g.beginPath(); g.arc(128, 128, i * 17, 0, TAU); g.stroke(); }
        const m = K.mesh(new T.PlaneGeometry(rad * 2.5, rad * 2.5), new T.MeshBasicMaterial({ map: TX.toTexture(c, { wrap: false }), transparent: true, depthWrite: false, blending: T.AdditiveBlending }), x, 0.06, z, { rx: -PI / 2, cast: false });
        m.renderOrder = 2;
        return m;
      };
      A.ring = zone(PAN.x, PAN.z, PAN.r + 3, true);
      zone(72, -100, 11); zone(156, -98, 13); zone(156, -18, 10);
      // touch controls along the front edge of the glass
      const cc = TX.makeCanvas(256, 32), cg = cc.getContext('2d');
      cg.fillStyle = '#ff5a3a'; cg.font = '22px sans-serif'; cg.textAlign = 'center'; cg.textBaseline = 'middle';
      ['0', '9', '0', '0'].forEach((d, i) => { cg.fillText(d, 40 + i * 58, 17); cg.strokeStyle = 'rgba(200,200,210,0.6)'; cg.strokeRect(22 + i * 58, 4, 36, 24); });
      K.mesh(new T.PlaneGeometry(40, 5), new T.MeshBasicMaterial({ map: TX.toTexture(cc, { wrap: false }), transparent: true }), hx - 30, 0.06, hz + hd / 2 - 6, { rx: -PI / 2, cast: false });
    }

    // ---------------- the road: a linen tea towel, cream with red stripes woven in ----------------
    {
      const c = TX.makeCanvas(256, 256), g = c.getContext('2d'), rr = K.rng(3);
      g.fillStyle = '#efe6d2'; g.fillRect(0, 0, 256, 256);
      for (let i = 0; i < 256; i += 2) { g.fillStyle = `rgba(120,100,70,${0.04 + rr() * 0.05})`; g.fillRect(0, i, 256, 1); g.fillStyle = `rgba(255,255,255,${0.05 + rr() * 0.05})`; g.fillRect(i, 0, 1, 256); }
      for (const [x, w, col] of [[14, 12, '#c8283a'], [32, 4, '#c8283a'], [210, 4, '#c8283a'], [230, 12, '#c8283a'], [44, 2, '#2f6fe0'], [208 - 4, 2, '#2f6fe0']]) { g.fillStyle = col; g.globalAlpha = 0.85; g.fillRect(x, 0, w, 256); }
      g.globalAlpha = 1;
      const tx = TX.toTexture(c);
      K.ribbon({ mat: K.std({ map: tx, roughness: 0.95 }), y: 0.08, vScale: 14 });
      startLine(START, 0.11, '#1d1d1d', '#f7f2ea');
    }

    // ---------------- the pan of Träipen on the hot ring: it sizzles, and now and then the fat spits ----------------
    {
      const { x, z, r: pr } = PAN;
      if (BL) put('pan', x, 0, z);
      else K.mesh(K.lathe([[0, 0.6], [pr - 3, 0.6], [pr, 5], [pr + 0.5, 5.2], [pr + 0.2, 5.4], [pr - 3.6, 1.1], [0, 1.1]], 48), K.std({ color: 0x1a1a1c, roughness: 0.45, metalness: 0.6 }), x, 0, z);
      // the handle lies towards the front of the worktop, inside the loop
      if (!BL) toy([P(G.rbox(24, 1.6, 3.4, 0.7), 0x1a1a1c, 0, 4.6, 0), P(G.cyl(0.7, 0.7, 0.4, 10), 0x8a8e96, 9, 5.5, 0)], K.std({ color: 0xffffff, roughness: 0.5, metalness: 0.5, vertexColors: true }), x, 0, z + pr + 11, PI / 2);
      K.capsule(x, z + pr, x, z + pr + 22, 1.9, 6, { mat: 'metal' });
      // fat in the pan, four Träipen browning in it
      if (BL) pour(K, [{ poly: Array.from({ length: 72 }, (_, i) => [x + 17.7 * Math.cos((i / 72) * TAU), z + 17.7 * Math.sin((i / 72) * TAU)]), x, z, y: 1.1, h: 0.35, near: true }], 'oil', { look: 'butter', envMapIntensity: 1.1 });
      else K.mesh(new T.CircleGeometry(pr - 3.4, 40), K.phys({ color: 0xb8842a, roughness: 0.08, transparent: true, opacity: 0.7, clearcoat: 1 }), x, 1.25, z, { rx: -PI / 2, cast: false });
      const sausage = (len) => [P(G.cap(2.1, len, 10), 0x2a1612, 0, 2.6, 0, { rz: PI / 2 }), P(G.cap(2.14, len * 0.5, 10), 0x3a1e16, 0, 2.75, 0, { rz: PI / 2, sy: 1, sz: 0.8 }), P(G.sph(0.5, 6), 0xd8c8a8, len / 2 + 2.1, 2.6, 0), P(G.sph(0.5, 6), 0xd8c8a8, -len / 2 - 2.1, 2.6, 0)];
      if (BL) for (const [n, dx, dz, a] of [[1, -4, -9, 0.15], [2, 4, -2.5, -0.2], [2, -6, 4.5, 3.04], [3, 3, 10.5, -0.1]]) put(`traip${n}`, x + dx, 0.95, z + dz, a);
      else for (const [dx, dz, a, len] of [[-6, -7, 0.3, 13], [5, -2, -0.2, 14], [-4, 6, 0.1, 15], [8, 10, 0.5, 9]]) toy(sausage(len), K.phys({ color: 0xffffff, roughness: 0.3, clearcoat: 0.8, vertexColors: true }), x + dx, 0, z + dz, a);
      const bub = [];
      for (let i = 0; i < 46; i++) { const a = r() * TAU, d = Math.sqrt(r()) * (pr - 4.5); bub.push({ x: x + Math.cos(a) * d, y: 1.3, z: z + Math.sin(a) * d, s: r.range(0.3, 0.8) }); }
      A.bubbles = K.instances(new T.SphereGeometry(0.5, 8, 6), K.phys({ color: 0xf2d27a, roughness: 0.1, transparent: true, opacity: 0.8 }), bub, { cast: false });
      A.bubList = bub;
      K.circle(x, z, pr + 0.6, 6, { mat: 'metal' }); K.contact(x, z, pr + 5, pr + 5, 0.5);
      // drops of fat that fly out when it spits, and the marks they leave
      const dropMat = K.std({ color: 0xf2c24a, emissive: 0xffa53a, emissiveIntensity: 0.8, roughness: 0.2 });
      for (let i = 0; i < SPIT.drops; i++) {
        const m = K.mesh(new T.SphereGeometry(0.75, 8, 6), dropMat, x, -5, z, { cast: false });
        const mark = K.mesh(new T.CircleGeometry(1.7, 12), new T.MeshBasicMaterial({ color: 0xd8a02a, transparent: true, opacity: 0, depthWrite: false }), x, 0.12, z, { rx: -PI / 2, cast: false });
        mark.renderOrder = 2;
        A.drops.push({ m, mark, tx: x, tz: z });
      }
      for (let i = 0; i < 5; i++) { const m = K.mesh(new T.SphereGeometry(3, 10, 8), new T.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.1, depthWrite: false }), x, 8, z, { cast: false }); A.steam.push(m); }
      if (BL) { // soft puffs in place of the round ones
        const c = TX.makeCanvas(64), g = c.getContext('2d'), gr = g.createRadialGradient(32, 32, 0, 32, 32, 32);
        gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.45, 'rgba(255,255,255,0.45)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, 64, 64);
        const tx = TX.toTexture(c, { wrap: false }), pl = new T.PlaneGeometry(11, 11).rotateX(-PI / 2);
        for (const m of A.steam) { m.geometry = pl; m.material.map = tx; m.renderOrder = 5; }
      }
      const s = sAt(x, z - 38);
      A.haz.push({ s, lo: -W / 2, hi: W / 2, warn: 'Hot fat', busy: (t) => { const u = spitU(t); return u > SPIT.period - 0.5 || u < 0.3; }, warnBusy: (t) => { const u = spitU(t); return u > SPIT.period - SPIT.warn - 0.4 || u < 0.3; } });
      A.spitS = s;
    }

    // ---------------- the plate that is already served: Träipen, mash and apple sauce ----------------
    {
      const px = 2, pz = -52;
      if (BL) { put('meal', px, 0, pz); put('knife', px + 34, 0, pz + 1); put('fork', px - 34, 0, pz - 1); }
      else {
      K.mesh(K.lathe([[0, 0.3], [20, 0.3], [27, 2.2], [28, 2.5], [27.4, 2.8], [19, 1.1], [0, 0.9]], 56), K.ceramic(0xf7f4ee), px, 0, pz);
      toy([P(G.sph(8, 16), 0xf2e2a8, -8, 1, -4, { sy: 0.55 }), P(G.sph(5, 12), 0xf6e8b4, -4, 2.4, -7, { sy: 0.6 }), P(G.sph(1.6, 8), 0xf2c23a, -8, 5, -4, { sy: 0.4 }),
        P(G.cyl(8.5, 9, 0.6, 24), 0xd8a42a, 8, 1.1, -6, { sx: 1.1, sz: 0.8 }), P(G.cap(2.2, 12, 10), 0x2a1612, 0, 3, 7, { rz: PI / 2, ry: 0.2 }), P(G.cap(2.2, 9, 10), 0x2a1612, 6, 3, 11, { rz: PI / 2, ry: -0.5 }),
        P(G.sph(1.2, 6), 0x2f8a3a, -12, 4.6, -1, { sy: 0.4 }), P(G.sph(1, 6), 0x2f8a3a, -10.4, 4.8, -0.2, { sy: 0.4 })], K.phys({ color: 0xffffff, roughness: 0.4, clearcoat: 0.5, vertexColors: true }), px, 0, pz);
      // knife and fork beside it
      toy([P(G.box(0.3, 0.2, 14), 0xd8dee6, 34, 0.3, -4), P(G.rbox(1.6, 0.8, 9, 0.3), 0x2a1a12, 34, 0.5, 8), P(G.box(1.8, 0.2, 5), 0xd8dee6, -34, 0.3, -8), P(G.box(0.5, 0.25, 16), 0xd8dee6, -34, 0.3, 2)], steel, px, 0, pz);
      }
      K.circle(px, pz, 28.4, 3); K.contact(px, pz, 31, 31, 0.4);
      K.box(px + 34, pz + 2, 1, 12, 0, 1.2, { mat: 'metal' }); K.box(px - 34, pz - 1, 1, 11, 0, 1.2, { mat: 'metal' });
    }

    // ---------------- the potato pot inside the western loop, a masher, peelings ----------------
    {
      const px = -108, pz = -44;
      if (BL) put('pot', px, 0, pz);
      else {
      K.mesh(K.lathe([[0, 0.4], [20, 0.4], [21, 1.2], [21, 22], [22, 22.6], [20.2, 22.6], [20.2, 3], [0, 3]], 48), K.metal(0xc8ccd4, 0.3), px, 0, pz);
      K.mesh(new T.CircleGeometry(20, 40), K.std({ color: 0xf2e6b8, roughness: 0.9 }), px, 17, pz, { rx: -PI / 2, cast: false });
      toy([P(G.sph(6, 14), 0xf3e3a4, -6, 17, 3, { sy: 0.55, sz: 0.85 }), P(G.sph(5, 14), 0xecd890, 7, 17, -5, { sy: 0.55, sx: 1.15 }), P(G.sph(4.4, 14), 0xf0dc98, -3, 17, -9, { sy: 0.5, sx: 1.2 }), P(G.sph(3.8, 12), 0xeedd9c, 11, 17, 6, { sy: 0.5 })], matte, px, 0, pz);
      toy([P(G.cyl(0.7, 0.7, 26, 8), 0xd8dee6, 4, 28, 4, { rz: 0.35 }), P(G.rbox(3, 8, 3, 1), 0x8a5a32, 8.6, 42, 4, { rz: 0.35 }), P(G.cyl(5, 5, 0.6, 12), 0xd8dee6, -0.4, 17.4, 4)], steel, px, 0, pz);
      for (const sd of [-1, 1]) toy([P(G.tor(3, 0.7, PI, 10), 0x1d1d1d, 0, 19, 0, { rx: PI / 2 })], matte, px + sd * 23, 0, pz, sd > 0 ? 0 : PI);
      }
      K.circle(px, pz, 22.5, 24, { mat: 'metal' }); K.contact(px, pz, 27, 27, 0.5);
      const peel = [];
      for (let i = 0; i < 30; i++) { const a = r() * TAU, d = r.range(26, 38); const x = px + Math.cos(a) * d, z = pz + Math.sin(a) * d; if (K.offRoad(x, z, 2)) peel.push({ x, y: 0.15, z, ry: r() * 6, s: r.range(0.7, 1.5), color: r.pick([0x8a6a3a, 0xa8824a, 0xd8c08a]) }); }
      TM.instances(new T.BoxGeometry(3.2, 0.12, 1), K.std({ color: 0xffffff, roughness: 0.9 }), BL ? peel.map(({ color, ...o }) => ({ ...o, y: 0.03 })) : peel, { colors: true, cast: false, model: 'peel1 peel2 peel3', thin: true, cell: 0 });
    }

    // ---------------- mash on the towel (sticky), apple sauce from a tipped jar (slick), the Bûche de Noël jump ----------------
    {
      const p = track.place(sAt(-160, -24), 2.6);
      const sp = K.spill(p.x, p.z, 5.2, K.std({ color: 0xf2e6b8, roughness: 0.8 }), { lump: 0.5, stretch: 1.5, angle: 1.4, thick: 0.5, y: 0.5 });
      K.surface('sticky', { poly: sp.poly, liquid: 'glue' }); // (mash: the nearest recorded sound)
      if (BL) {
        sp.mesh.removeFromParent(); pour(K, [{ poly: joined([sp.poly], p.x, p.z, 90, 0), x: p.x, z: p.z, y: 0.09, h: 0.75, near: true }], 'glue', { look: 'wax', color: 0xffe8a8, roughness: 0.55, clearcoat: 0.25, clearcoatRoughness: 0.4, envMapIntensity: 0.5 });
        put('spoon', p.x - 13, 0, p.z + 5, 0.5);
        const n = sp.poly.length, bits = [];
        for (let i = 0; i < 9; i++) { const [ex, ez] = sp.poly[Math.floor((i / 9) * n)], f = [0.92, 1.12, 0.8][i % 3], x = p.x + (ex - p.x) * f, z = p.z + (ez - p.z) * f; bits.push({ x, y: f > 1 ? 0.08 : 0.35, z, s: [1.5, 0.7, 1.1][i % 3], ry: i * 1.7 }); }
        for (const k of [0, 1]) BL.many(`dollop${k + 1}`, bits.filter((_, i) => i % 2 === k), { cast: false, cell: 0 });
      } else toy([P(G.sph(3.4, 12), 0xd8dee6, 0, 0.5, 0, { sy: 0.3, sx: 1.4 }), P(G.box(15, 0.4, 1.3), 0xd8dee6, 11, 0.9, 0, { rz: 0.07 })], steel, p.x - 13, 0, p.z + 5, 0.5);
      const q = track.place(sAt(-36, 2), -2.4);
      const sa = K.spill(q.x, q.z, 5.6, K.liquid(0xe0a83a, { roughness: 0.08, transparent: true, opacity: 0.85 }), { lump: 0.5, stretch: 1.8, angle: 0.5, thick: 0.1, y: 0.12 });
      K.surface('slick', { poly: sa.poly, liquid: 'honey' });
      const jx = q.x + 3, jz = q.z + 17, jar = X.clear(K, jx, jz, 6);
      if (BL) { // the sauce has run out of the jar's mouth onto the towel
        const run = Array.from({ length: 14 }, (_, i) => [jx + 2.3 * Math.cos((i / 14) * TAU), jz - 8.4 + 1.8 * Math.sin((i / 14) * TAU)]);
        sa.mesh.removeFromParent(); pour(K, [{ poly: joined(jar ? [sa.poly, run] : [sa.poly], q.x, q.z, 120, 2.6), x: q.x, z: q.z, y: 0.1, h: 0.45, near: true }], 'honey', { look: 'applesauce', envMapIntensity: 1.0 });
      }
      if (jar && BL) {
        put('jarfill', jx, 0, jz); put('jarlabel', jx, 0, jz); put('lid', jx + 11.5, 0, jz - 1.5);
        const g = new T.LatheGeometry([[0, 5.6], [3.6, 5.6], [4.35, 5.2], [4.45, 4.4], [4.45, -2.4], [4.2, -3.2], [3.45, -4.0], [3.4, -5.0], [3.6, -5.2], [3.6, -5.5], [3.4, -5.7], [3.4, -6.9], [3.55, -7.2], [3.3, -7.3]].map(([a, b]) => new T.Vector2(a, b)), 36).rotateX(PI / 2);
        K.mesh(g, K.glass ? K.glass(0xeaf4f0) : K.phys({ color: 0xeaf4f0, transparent: true, opacity: 0.3, roughness: 0.05, side: T.DoubleSide }), jx, 4.5, jz, { cast: false });
        K.box(jx, jz, 4.6, 6, 0, 9, { mat: 'glass' }); K.contact(jx, jz, 6.5, 8, 0.4);
      } else if (jar) {
        K.mesh(new T.CylinderGeometry(4.4, 4.4, 10, 20, 1, true), K.glass ? K.glass(0xdfeee8) : K.phys({ color: 0xdfeee8, transparent: true, opacity: 0.35, roughness: 0.05 }), jx, 4.5, jz, { rx: PI / 2 });
        toy([P(G.cyl(3.9, 3.9, 6, 16), 0xe0a83a, 0, 4.5, 2, { rx: PI / 2 }), P(G.cyl(4.7, 4.7, 1.4, 20), 0xc8283a, 0, 4.5, 6, { rx: PI / 2 })], paint, jx, 0, jz);
        K.box(jx, jz, 4.6, 6, 0, 9, { mat: 'glass' }); K.contact(jx, jz, 6.5, 8, 0.4);
      }
      // the Bûche: a slice laid down as a ramp on the front straight, the rest of the log beside the road
      const s = sAt(18, 87), len = 9, h = 2.5, c = track.at(s);
      K.ramp(c.x, c.z, c.angle, len, W + 1, h, 0).mat = 'soft';
      if (BL) put('bucheramp', c.x, 0.06, c.z, c.angle);
      else {
        const m = K.mesh(wedge(len, h, 0.8, W + 1), K.std({ color: 0x4a2a1a, roughness: 0.7 }), c.x, 0.06, c.z); m.rotation.y = -c.angle;
        const cream = K.mesh(wedge(len, h + 0.06, 0.8, 1.2), K.std({ color: 0xf7f0e0, roughness: 0.6 }), c.x, 0.07, c.z, { cast: false }); cream.rotation.y = -c.angle;
      }
      const lx = 20, lz = 112;
      if (BL) put('buche', lx, 0, lz);
      else toy([P(G.cyl(7, 7, 40, 24), 0x4a2a1a, 0, 7, 0, { rz: PI / 2 }), P(G.cyl(7.02, 7.02, 0.4, 24), 0xf7f0e0, 20, 7, 0, { rz: PI / 2 }), P(G.tor(3.4, 0.9, PI * 1.6, 16), 0x4a2a1a, 20.3, 7, 0, { ry: PI / 2 }),
        P(G.cyl(4, 4.4, 7, 16), 0x4a2a1a, -8, 12, -3, { rx: -0.5 }), P(G.cyl(4, 4, 0.4, 16), 0xf7f0e0, -8, 15, -4.6, { rx: -0.5 }),
        P(G.sph(1, 8), 0xc8283a, 4, 14.4, 0), P(G.sph(1, 8), 0xc8283a, 5.6, 14.2, 1), P(G.sph(2.2, 6), 0x1f6a3a, 2, 14.2, 1, { sy: 0.2, sz: 0.5 }), P(G.sph(2.2, 6), 0x1f6a3a, 7, 14, -0.6, { sy: 0.2, sz: 0.5, ry: 1 }),
        P(G.cyl(0.8, 1, 2.4, 8), 0xf7f0e0, -16, 15, 1), P(G.sph(1.8, 10), 0xe8dcc8, -16, 16.6, 1, { sy: 0.6 })], matte, lx, 0, lz);
      K.box(lx, lz, 21, 7.5, 0, 14, { mat: 'soft' }); K.contact(lx, lz, 25, 10, 0.45);
      const dust = [];
      for (let i = 0; i < 60; i++) dust.push({ x: lx + r.range(-26, 26), y: 0.1, z: lz + r.range(-12, 10), s: r.range(0.4, 1.1), ry: r() * 6 });
      if (BL) for (const k of [0, 1, 2]) BL.many(`heap${k + 1}`, dust.filter((d, i) => i % 3 === k && K.offRoad(d.x, d.z, 1.5) && (Math.abs(d.x - lx) > 21.6 || Math.abs(d.z - lz) > 8.2)).map((d) => ({ ...d, y: 0.02, sy: 0.16 })), { cast: false, cell: 0 });
      else K.instances(new T.CircleGeometry(0.8, 6).rotateX(-PI / 2), K.std({ color: 0xfdfcf8, roughness: 1 }), dust.filter((d) => K.offRoad(d.x, d.z, 1.5)), { cast: false });
    }

    // ---------------- the Advent wreath with all four candles lit; the kitchen clock at twelve ----------------
    {
      const wx = 14, wz = 50, wr = 17;
      const fir = [];
      for (let i = 0; i < 90; i++) { const a = (i / 90) * TAU, d = wr + r.range(-2.4, 2.4); fir.push({ x: wx + Math.cos(a) * d, y: r.range(1.2, 3.2), z: wz + Math.sin(a) * d, s: r.range(1.6, 2.6), ry: r() * 6, rx: r() * 3, color: r.pick([0x1f5a32, 0x2a6a3a, 0x18482a]) }); }
      if (BL) put('wreath', wx, 0, wz);
      else K.instances(G.ico(1), K.std({ color: 0xffffff, roughness: 1, flatShading: true }), fir, { colors: true });
      const deco = [];
      for (let i = 0; i < 12; i++) { const a = (i / 12) * TAU + 0.2; deco.push(P(G.sph(1.3, 10), i % 2 ? 0xc8283a : 0xe8b93a, Math.cos(a) * (wr + (i % 3 - 1) * 1.6), 3.6, Math.sin(a) * (wr + (i % 3 - 1) * 1.6))); }
      if (!BL) toy(deco, K.phys({ color: 0xffffff, roughness: 0.15, metalness: 0.7, clearcoat: 1, vertexColors: true }), wx, 0, wz);
      const pool = TX.makeCanvas(128), pg = pool.getContext('2d'), gr = pg.createRadialGradient(64, 64, 0, 64, 64, 64);
      gr.addColorStop(0, 'rgba(255,190,100,0.5)'); gr.addColorStop(0.6, 'rgba(255,160,70,0.14)'); gr.addColorStop(1, 'rgba(255,160,70,0)');
      pg.fillStyle = gr; pg.fillRect(0, 0, 128, 128);
      const glow = K.mesh(new T.PlaneGeometry(110, 110), new T.MeshBasicMaterial({ map: TX.toTexture(pool, { wrap: false }), transparent: true, blending: T.AdditiveBlending, depthWrite: false }), wx, 0.14, wz, { rx: -PI / 2, cast: false });
      glow.renderOrder = 2; A.glow = glow;
      for (let i = 0; i < 4; i++) { const a = i * PI / 2 + PI / 4, c = X.candle(K, wx + Math.cos(a) * wr, wz + Math.sin(a) * wr, 9 + i * 1.6, 1.5, 0xc8283a); c.body.position.y = 2; c.flame.position.y += 2; A.flames.push(c.flame); }
      K.circle(wx, wz, wr + 3, 5, { mat: 'soft' }); K.contact(wx, wz, wr + 7, wr + 7, 0.45);
      // the clock: a round kitchen clock propped up, both hands on twelve
      const cx = -78, cz = 40;
      if (BL) put('clock', cx, 0, cz + 0.5);
      else {
      const c = TX.makeCanvas(256), g = c.getContext('2d');
      g.fillStyle = '#fbf6ec'; g.beginPath(); g.arc(128, 128, 126, 0, TAU); g.fill();
      g.fillStyle = '#1d1d1d'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '30px "Lilita One", sans-serif';
      for (let i = 1; i <= 12; i++) { const a = (i / 12) * TAU - PI / 2; g.fillText(String(i), 128 + Math.cos(a) * 98, 130 + Math.sin(a) * 98); }
      g.strokeStyle = '#1d1d1d'; g.lineCap = 'round'; g.lineWidth = 9; g.beginPath(); g.moveTo(128, 128); g.lineTo(128, 66); g.stroke(); g.lineWidth = 5; g.beginPath(); g.moveTo(128, 128); g.lineTo(130, 36); g.stroke();
      g.fillStyle = '#c8283a'; g.beginPath(); g.arc(128, 128, 8, 0, TAU); g.fill();
      const face = K.std({ map: TX.toTexture(c, { wrap: false }), roughness: 0.5 }), rimM = K.std({ color: 0xc8283a, roughness: 0.4 });
      const clock = K.mesh(new T.CylinderGeometry(13, 13, 3, 40), [rimM, face, rimM], cx, 12.6, cz);
      clock.rotation.set(PI / 2 - 0.42, 0, 0);
      toy([P(G.cyl(0.6, 0.6, 14, 6), 0x8a8e96, 0, 6, -6, { rx: -0.5 })], steel, cx, 0, cz);
      }
      K.box(cx, cz - 2, 13, 5, 0, 24, { mat: 'plastic' }); K.contact(cx, cz - 1, 15, 8, 0.45);
    }

    // ---------------- salt and pepper, a sprig of holly, bay leaves; potatoes and onions to shove ----------------
    for (const [x, z, col] of [[-150, 110, 0xf7f2ea], [-140, 112, 0x2a2a2e], [150, 108, 0x8a5a32]]) if (X.clear(K, x, z, 4)) { toy([P(G.cyl(3, 3.4, 9, 16), col, 0, 4.5, 0), P(G.sph(3, 12), 0xc8ccd4, 0, 9, 0, { sy: 0.6 })], china, x, 0, z, 0, { model: col === 0xf7f2ea ? 'salt' : col === 0x2a2a2e ? 'pepper' : 'mill' }); K.circle(x, z, 3.5, 11, { mat: 'wood' }); K.contact(x, z, 4.6, 4.6, 0.4); }
    {
      const leaves = [];
      for (let i = 0; i < 40; i++) { const x = r.range(-178, 178), z = r.range(-120, 120); if (X.clear(K, x, z, 3) && !(x > 44 && z < 0)) leaves.push({ x, y: 0.14, z, ry: r() * 6, s: r.range(0.8, 1.4), color: r.pick([0x1f6a3a, 0x2a7a3a, 0x4a6a2a]) }); }
      TM.instances(new T.SphereGeometry(1.6, 6, 4).scale(1, 0.08, 0.5), K.std({ color: 0xffffff, roughness: 0.6 }), BL ? leaves.map((o) => ({ ...o, y: 0.04 })) : leaves, { colors: true, cast: false, model: 'bay1 bay2', thin: true, cell: 0, room: [2, 2.4] });
    }
    for (const [x, z, kind] of [[-100, 88, 0], [-30, 88, 1], [90, 86], [152, 40, 1], [148, -80], [76, -56, 1], [30, 8], [-48, -12, 1], [-70, -84], [-140, -80, 1], [-158, 20]]) {
      const p = track.place(sAt(x, z), r.range(-5, 5)), rad = kind ? r.range(1.7, 2.2) : r.range(1.9, 2.6);
      const tone = kind ? 0 : r.pick([0xc8a86a, 0xb89858, 0xd8b878]);
      let m;
      if (BL) { const g = BL.mesh(kind ? 'onion' : 'potato'); g.scale.setScalar(rad); if (kind) g.rotation.set(0, x, 1.25); else g.rotation.y = z; m = K.add(new T.Group().add(g)); }
      else {
        m = K.add(new T.Mesh(kind ? new T.SphereGeometry(rad, 14, 10) : new T.IcosahedronGeometry(rad, 1), kind ? K.phys({ color: 0xc88a3a, roughness: 0.35, clearcoat: 0.6 }) : K.std({ color: tone, roughness: 0.95 })));
        if (!kind) m.scale.set(1.25, 0.85, 1);
      }
      K.physics.addDynamic({ x: p.x, z: p.z, r: rad, m: 0.45, h: rad * 2, mesh: m, friction: 4, baseY: rad * (kind ? 1 : 0.85), mat: 'soft' });
    }
    TM.settle();
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.ring) return;
    const u = spitU(time), pu = A.prevU, racing = game.state === 'race' || game.state === 'attract';
    A.prevU = u;
    if (pu != null && cueOK(game) && pu < SPIT.period - SPIT.warn && u >= SPIT.period - SPIT.warn) game.sound.noiseBurst(SPIT.warn, { freq: 5200, q: 0.6, type: 'highpass', vol: 0.12, buf: 'white' });
    if (pu != null && pu > u) {
      A.popT = time; A.pops++;
      // where the drops will land: on the towel round the pan
      const L = game.track.length;
      A.drops.forEach((d, i) => { const p = game.track.place((A.spitS + (i - (SPIT.drops - 1) / 2) * 24 + ((A.pops * 7) % 11) + L) % L, ((i * 5 + A.pops * 3) % 9) - 4); d.tx = p.x; d.tz = p.z; });
      if (racing) blast(game, PAN.x, PAN.z, SPIT.r, SPIT.force, { shake: 0.35, stun: 0.25, clack: 0 });
      if (cueOK(game)) { game.sound.noiseBurst(0.3, { freq: 3200, q: 0.8, type: 'bandpass', vol: 0.4 }); game.sound.tone(520, 0.08, { type: 'triangle', vol: 0.12, slideTo: 180 }); }
    }
  },

  animate(time) {
    if (!A || !A.ring) return;
    const u = spitU(time), warn = u > SPIT.period - SPIT.warn, k = warn ? (u - (SPIT.period - SPIT.warn)) / SPIT.warn : 0;
    A.ring.material.opacity = 0.55 + 0.1 * Math.sin(time * 3) + (warn ? 0.35 * (0.5 + 0.5 * Math.sin(time * (10 + 14 * k))) : 0);
    A.ring.scale.setScalar(1 + (warn ? 0.1 * k : 0));
    // bubbles in the fat, livelier before it spits
    const m4 = A.bubbles, B = A.bubList;
    for (let i = 0; i < B.length; i++) {
      const b = B[i], ph = (time * (1.6 + (i % 5) * 0.4) * (1 + 2 * k) + i * 0.37) % 1, s = b.s * (0.3 + 1.2 * ph) * (ph > 0.9 ? (1 - ph) * 10 : 1);
      const e = m4.instanceMatrix.array, o = i * 16;
      e[o] = s; e[o + 5] = s; e[o + 10] = s; e[o + 12] = b.x; e[o + 13] = b.y; e[o + 14] = b.z; e[o + 15] = 1;
      e[o + 1] = e[o + 2] = e[o + 3] = e[o + 4] = e[o + 6] = e[o + 7] = e[o + 8] = e[o + 9] = e[o + 11] = 0;
    }
    m4.instanceMatrix.needsUpdate = true;
    // drops in flight, then a mark that fades
    const since = A.popT != null ? time - A.popT : 99;
    A.drops.forEach((d, i) => {
      const f = Math.min(1, since / (0.45 + i * 0.03));
      if (since < 0.7 && f < 1) { d.m.visible = true; d.m.position.set(PAN.x + (d.tx - PAN.x) * f, 2 + 26 * f * (1 - f) + 0.5, PAN.z + (d.tz - PAN.z) * f); } else d.m.visible = false;
      d.mark.position.set(d.tx, 0.13, d.tz);
      d.mark.material.opacity = f >= 1 && since < 6 ? 0.55 * (1 - since / 6) : 0;
    });
    A.steam.forEach((m, i) => { const ph = (time * 0.35 + i / A.steam.length) % 1; m.position.set(PAN.x + Math.sin(i * 2.1 + time * 0.4) * 5, 7 + ph * 26, PAN.z + Math.cos(i * 1.7) * 5); m.scale.setScalar(1 + ph * 2.2); m.material.opacity = 0.13 * (1 - ph) * Math.min(1, ph * 5); });
    for (const f of A.flames) { const q = 1 + 0.12 * Math.sin(time * 13 + f.id) + 0.08 * Math.sin(time * 23); f.scale.set(q, 1.9 * q, q); }
    if (A.glow) A.glow.material.opacity = 0.85 + 0.15 * Math.sin(time * 9) * Math.sin(time * 3.3);
  },
};
