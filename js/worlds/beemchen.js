// World: Beemchen Circuit (the little Christmas tree, "Chrëschtbeemchen") (Gudde Rutsch!, Chrëschtdag Cup 2 of 4). The living-room floor on Christmas
// morning. Toy buggies race on a road of unrolled wrapping paper round the rug: along the wall under the window, past
// piles of presents, and in under the boughs of the little Christmas tree, where the needles have dropped (rough).
// A wooden toy train runs its loop round the tree and crosses the paper road twice (red lamps flash, it toots);
// a lid makes a jump, a sheet of glossy gift wrap is slick, a tangle of tinsel is sticky, and baubles that have
// fallen off the tree roll about. The crib with its star stands at the front.
import { Track } from '../track.js';
import { tmTools, mod, cueOK } from './timemachine-kit.js';
import { xmasTools } from './xmas-kit.js';
import { loadProps } from '../props.js';

const TRACK = [
  [130, -92], [60, -94], [-20, -92], [-90, -94], [-134, -84], [-158, -58], [-156, -28], [-140, 4], [-156, 36], [-158, 62],
  [-138, 86], [-104, 90], [-80, 82], [-66, 62], [-64, 40], [-50, 20], [-24, 12], [0, 12], [24, 12], [50, 20], [64, 40],
  [66, 62], [80, 82], [104, 90], [136, 86], [158, 62], [160, 24], [150, -12], [158, -48], [152, -76],
];
const W = 16, PI = Math.PI, TAU = PI * 2, START = 40;
const TREE = { x: 0, z: -30, h: 74 };
// the toy railway: a loop round the tree that crosses the two legs of the paper road at z = 52
const RAIL = [[-64, 52], [0, 52], [64, 52], [88, 42], [96, 16], [96, -40], [88, -64], [64, -74], [0, -74], [-64, -74], [-88, -64], [-96, -40], [-96, 16], [-88, 42]];
const TRAIN = { speed: 30, phase: 3, cars: [0, 10.5, 20, 29.5], hw: [4.6, 4, 4, 4] }; // it runs against the order of RAIL: westwards along the front

let A = null;
const headS = (t) => mod(-TRAIN.speed * (t - TRAIN.phase), A.rail.length);

export default {
  id: 'beemchen',
  name: 'Beemchen Circuit',
  blurb: 'Christmas morning under the tree: a wrapping-paper road, a toy train to dodge and baubles to shove.',
  vehicle: 'buggy',
  seed: 811,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -178, maxX: 178, minZ: -112, maxZ: 114 },
  fallOffEdges: false,
  floorY: 0,
  offCourse: 18,
  offroad: { kind: 'slow', margin: 2 },
  skidColor: 0x6a4a2a,
  dustColor: 0xd9c7a8,
  dust: {
    normal: { color: 0xe8dcc4, size: 0.8, life: 0.4, up: 1.2, grav: 4, alpha: 0.16, grow: 1.6, rate: 0.3 },
    slow: { color: 0x9a3a3a, size: 0.7, life: 0.4, up: 2.2, grav: 12, alpha: 0.35, grow: 1.4, rate: 0.9 },
    rough: { color: 0x3a6a3a, size: 0.55, life: 0.4, up: 3, grav: 16, alpha: 0.7, grow: 1.1, rate: 1.5 },
    sticky: { color: 0xd8dee6, size: 0.6, life: 0.4, up: 2, grav: 22, alpha: 0.85, grow: 1, rate: 1.6 },
    slick: { color: 0xffe9a8, size: 0.6, life: 0.45, up: 3, grav: 26, alpha: 0.5, grow: 1, rate: 1.4 },
  },
  lighting: {
    sunDir: [0.5, 1.1, 0.7], sunColor: 0xfff0d8, sunIntensity: 2.5,
    hemiSky: 0xe6e2f0, hemiGround: 0x8a5a42, hemiIntensity: 0.72,
    envIntensity: 0.5, exposure: 1.02, background: 0x2a2220, shadowRadius: 2.4,
  },
  noGrid(track) { return [-65, 65].map((x) => { const s = track.nearest(x, 52).s; return [s - 24, s + 12]; }); },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, wedge, startLine, sAt } = TM;
    const X = xmasTools(TM);
    A = { haz: [], train: [], sig: [], lights: [], rail: null, cross: [], prevWarn: [false, false], fire: null, flakes: null, glass: null, live: null };
    const BL = K.simpleProps ? null : await loadProps('beemchen xmas', K.group);
    TM.use(BL);
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.85, vertexColors: true });
    const shiny = K.phys({ color: 0xffffff, roughness: 0.18, metalness: 0.7, clearcoat: 1, clearcoatRoughness: 0.1, vertexColors: true });
    const wood = K.std({ color: 0xffffff, roughness: 0.6, vertexColors: true });

    // ---------------- the room: parquet, a deep red rug, the wall with a window onto the snow ----------------
    if (BL) room(K, BL);
    else {
      const oak = TX.woodTextures({ size: 1024, seed: 23, planks: 8, base: 0xa8763f, dark: 0x6e4424, light: 0xc89a62, ringFreq: 48, figure: 0.25, grainContrast: 1.3, gap: 0.006, roughBase: 0.42, lacquer: 0.3 });
      for (const t of Object.values(oak)) { t.repeat.set(4.2, 3.4); t.rotation = PI / 2; t.center.set(0.5, 0.5); }
      K.mesh(new T.PlaneGeometry(540, 400), K.std({ map: oak.map, normalMap: oak.normalMap, roughnessMap: oak.roughnessMap, normalScale: new T.Vector2(0.45, 0.45) }), 0, 0, 0, { rx: -PI / 2, cast: false });
      // the rug: a round one, red with a cream border and a ring of green holly dots
      const c = TX.makeCanvas(1024), g = c.getContext('2d'), rr = K.rng(5);
      g.fillStyle = '#8e1f2c'; g.beginPath(); g.arc(512, 512, 510, 0, TAU); g.fill();
      for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(${rr() < 0.5 ? '255,220,200' : '40,0,10'},${0.03 + rr() * 0.05})`; g.fillRect(rr() * 1024, rr() * 1024, 2 + rr() * 3, 2 + rr() * 3); }
      g.strokeStyle = '#f2e6cf'; g.lineWidth = 18; g.beginPath(); g.arc(512, 512, 480, 0, TAU); g.stroke();
      g.lineWidth = 5; g.beginPath(); g.arc(512, 512, 452, 0, TAU); g.stroke();
      for (let i = 0; i < 48; i++) { const a = (i / 48) * TAU; g.fillStyle = i % 3 ? '#1f6a3a' : '#e8b93a'; g.beginPath(); g.arc(512 + Math.cos(a) * 466, 512 + Math.sin(a) * 466, 6, 0, TAU); g.fill(); }
      const rug = K.mesh(new T.CircleGeometry(124, 64), K.std({ map: TX.toTexture(c, { wrap: false }), roughness: 1, transparent: true }), 0, 0.03, -14, { rx: -PI / 2, cast: false });
      rug.renderOrder = 0;
      const plaster = K.std({ color: 0xe9e2d6, roughness: 0.92 }), skirt = K.std({ color: 0xf7f2ea, roughness: 0.5 });
      K.mesh(new T.BoxGeometry(440, 80, 4), plaster, 0, 40, -120, { cast: false });
      for (const sx of [-1, 1]) K.mesh(new T.BoxGeometry(4, 80, 270), plaster, sx * 184, 40, 0, { cast: false });
      K.mesh(new T.BoxGeometry(440, 7, 1.4), skirt, 0, 3.5, -117.4, { cast: false });
      for (const sx of [-1, 1]) K.mesh(new T.BoxGeometry(1.4, 7, 250), skirt, sx * 181.4, 3.5, 0, { cast: false });
      // the window: night-blue morning sky, snow on the sill, falling flakes painted on
      const wc = TX.makeCanvas(512, 256), wg = wc.getContext('2d'), gr = wg.createLinearGradient(0, 0, 0, 256);
      gr.addColorStop(0, '#2a3a6a'); gr.addColorStop(1, '#8aa2c8'); wg.fillStyle = gr; wg.fillRect(0, 0, 512, 256);
      wg.fillStyle = '#f4f8ff'; for (let i = 0; i < 160; i++) { wg.beginPath(); wg.arc(rr() * 512, rr() * 256, 1 + rr() * 2.6, 0, TAU); wg.fill(); }
      wg.fillStyle = '#1f3a2a'; for (let i = 0; i < 7; i++) { const x = 30 + i * 74 + rr() * 20, h = 60 + rr() * 60; wg.beginPath(); wg.moveTo(x, 256); wg.lineTo(x + 26, 256); wg.lineTo(x + 13, 256 - h); wg.fill(); }
      wg.fillStyle = '#f4f8ff'; wg.fillRect(0, 236, 512, 20);
      const wx = -70;
      K.mesh(new T.PlaneGeometry(110, 50), new T.MeshBasicMaterial({ map: TX.toTexture(wc, { wrap: false }) }), wx, 50, -117.8, { cast: false });
      for (const [dx, w, h, dy] of [[0, 116, 3, 25], [0, 116, 3, -25], [-56.5, 3, 53, 0], [56.5, 3, 53, 0], [0, 2, 50, 0]]) K.mesh(new T.BoxGeometry(w, h, 2), skirt, wx + dx, 50 + dy, -117.2, { cast: false });
      K.mesh(new T.BoxGeometry(124, 2, 9), skirt, wx, 23.6, -114, { cast: false });
      // a radiator under it
      const rad = [];
      for (let i = 0; i < 16; i++) rad.push(P(G.rbox(4.2, 17, 3, 1.2), 0xf2efe8, -36 + i * 4.8, 11, 0));
      toy(rad, K.std({ color: 0xffffff, roughness: 0.4, vertexColors: true }), wx, 0, -114.5);
    }
    K.box(0, -116, 190, 4, 0, 80, { mat: 'stone' });
    for (const sx of [-1, 1]) K.box(sx * 182, 0, 3, 130, 0, 80, { mat: 'stone' });
    K.box(0, 118, 190, 3, 0, 0.5);

    // ---------------- the road: kraft wrapping paper printed with stars, baker's twine along the edges ----------------
    if (BL) road(K, BL);
    else {
      const c = TX.makeCanvas(256, 512), g = c.getContext('2d'), rr = K.rng(9);
      g.fillStyle = '#c9a56e'; g.fillRect(0, 0, 256, 512);
      for (let i = 0; i < 5000; i++) { g.fillStyle = `rgba(${rr() < 0.5 ? '255,240,210' : '70,40,10'},${0.03 + rr() * 0.05})`; g.fillRect(rr() * 256, rr() * 512, 1 + rr() * 6, 1); }
      const star = (x, y, rad, col) => { g.fillStyle = col; g.beginPath(); for (let i = 0; i < 10; i++) { const a = (i / 10) * TAU - PI / 2, q = i % 2 ? rad * 0.45 : rad; g.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } g.fill(); };
      for (let j = 0; j < 8; j++) for (let i = 0; i < 4; i++) star(32 + i * 64 + (j % 2) * 32 - 16, 32 + j * 64, 9 + (i + j) % 2 * 4, (i + j) % 3 ? 'rgba(255,255,255,0.75)' : 'rgba(200,40,58,0.8)');
      K.ribbon({ mat: K.std({ map: TX.toTexture(c), roughness: 0.75 }), y: 0.07, vScale: 20 });
      const tw = TX.makeCanvas(16, 64), tg = tw.getContext('2d');
      tg.fillStyle = '#f7f2ea'; tg.fillRect(0, 0, 16, 64); tg.fillStyle = '#c8283a'; for (let i = -1; i < 5; i++) { tg.beginPath(); tg.moveTo(0, i * 16); tg.lineTo(16, i * 16 + 10); tg.lineTo(16, i * 16 + 18); tg.lineTo(0, i * 16 + 8); tg.fill(); }
      for (const sd of [-1, 1]) K.ribbon({ mat: K.std({ map: TX.toTexture(tw), roughness: 0.8 }), width: 0.8, y: 0.09, vScale: 3, offset: sd * (W / 2 - 0.4) });
    }
    startLine(START, 0.1, '#1f6a3a', '#fbf6ec');

    // ---------------- the tree: trunk in its stand on a red skirt, snow-free boughs, baubles, lights and a star ----------------
    {
      const { x, z, h } = TREE, k = h / 18;
      if (!BL) toy([P(G.cyl(20, 21, 0.5, 40), 0xb8162b, 0, 0.25, 0), P(G.tor(20.4, 0.7, TAU, 40), 0xf7f2ea, 0, 0.5, 0, { rx: PI / 2 }), P(G.cyl(6, 7, 5, 20), 0x2f5a3a, 0, 2.5, 0), P(G.cyl(6.4, 6.4, 1, 20), 0xe8b93a, 0, 4.4, 0)], matte, x, 0, z);
      if (BL) A.lights.push(tree(K, BL, X, TREE));
      else {
        toy(X.fir(h, false), K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true, flatShading: true }), x, 2, z);
        A.lights.push(X.firLights(K, x, z, h, 150, [0xffd27a, 0xff6a4a, 0x7ad0ff, 0xffe9a8, 0xffa8e0]));
        A.lights[0].bulbs.position.y = 2; A.lights[0].star.position.y += 2;
      }
      // baubles hung on the tiers
      const hung = [];
      [[7, 7.5, 5.5], [5.6, 6.5, 9.5], [4.1, 5.5, 13], [2.6, 4.5, 16]].forEach(([r0, hh, y], ti) => {
        const n = 13 - ti * 3;
        for (let i = 0; i < n; i++) { const a = (i / n) * TAU + ti, f = r.range(0.15, 0.7), rr = r0 * (1 - f) * k * 1.02; hung.push({ x: x + Math.cos(a) * rr, y: 2 + (y - hh / 2 + hh * f) * k - 1.5, z: z + Math.sin(a) * rr, s: r.range(1.4, 2.1), color: r.pick([0xc8283a, 0xe8b93a, 0x2f6fe0, 0xd8dee6, 0xb8162b]) }); }
      });
      if (BL) { // at the tips of the boughs
        const tip = (o) => { const a = Math.atan2(o.z - z, o.x - x), q = outline(o.y - 2) + 1.1, s = o.s * 1.12; return { x: x + Math.cos(a) * q, y: o.y - s, z: z + Math.sin(a) * q, ry: a, s, color: o.color }; };
        BL.many('bauble1', hung.filter((_, i) => i % 3 !== 1).map(tip), { cell: 0, cast: false });
        A.glass = { hung: hung.filter((_, i) => i % 3 === 1).map(tip), balls: [] };
      } else K.instances(new T.SphereGeometry(1, 14, 10), K.phys({ color: 0xffffff, roughness: 0.15, metalness: 0.75, clearcoat: 1 }), hung, { colors: true });
      K.circle(x, z, 7, h); K.contact(x, z, 30, 30, 0.5);
      // dropped needles on the paper road under the boughs (rough)
      const p = track.place(sAt(4, 12), -3);
      const sp = K.spill(p.x, p.z, 4.6, K.std({ color: 0x2f5a34, roughness: 1 }), { lump: 0.6, stretch: 2.4, angle: 0, thick: 0.08, y: 0.1 });
      K.surface('rough', { poly: sp.poly });
      const nd = [];
      for (let i = 0; i < 160; i++) { const a = r() * TAU, d = Math.sqrt(r()) * 34; nd.push({ x: x + Math.cos(a) * d * 1.3, y: 0.13, z: z + 18 + Math.sin(a) * d * 0.8, ry: r() * 6, s: r.range(0.7, 1.4), color: r.pick([0x2f5a34, 0x3a6a3a, 0x24482a]) }); }
      if (BL) { sp.mesh.removeFromParent(); litter(K, BL, sp.poly, nd); }
      else K.instances(new T.BoxGeometry(1.6, 0.06, 0.16), K.std({ color: 0xffffff, roughness: 1 }), nd, { colors: true, cast: false });
    }

    // ---------------- the wooden toy railway and its train ----------------
    {
      const rail = new Track(RAIL, { width: 5, spacing: 0.5 });
      A.rail = rail;
      const c = TX.makeCanvas(64, 64), g = c.getContext('2d');
      g.fillStyle = '#e2c28c'; g.fillRect(0, 0, 64, 64); g.fillStyle = 'rgba(120,80,30,0.25)'; for (let i = 0; i < 8; i++) g.fillRect(0, i * 8 + 2, 64, 1);
      g.fillStyle = '#8a6434'; g.fillRect(12, 0, 7, 64); g.fillRect(45, 0, 7, 64); g.fillStyle = 'rgba(0,0,0,0.25)'; g.fillRect(12, 0, 2, 64); g.fillRect(45, 0, 2, 64);
      const tx = TX.toTexture(c);
      if (BL) rails(K, BL, rail);
      else K.mesh(rail.ribbonGeometry({ width: 5.2, y: 0.11, vScale: 6 }), K.std({ map: tx, roughness: 0.6 }), 0, 0, 0, { cast: false });
      // the train: a red engine, three wagons with presents
      const wheels = (len) => [-1, 1].flatMap((e) => [-1, 1].map((sd) => P(G.cyl(1.1, 1.1, 0.7, 12), 0x1d1d1d, e * len * 0.3, 1.1, sd * 2.1, { rx: PI / 2 })));
      const engine = [P(G.rbox(9, 1, 4.2, 0.3), 0x1d1d1d, 0, 1.7, 0), P(G.cyl(1.9, 1.9, 5.4, 16), 0xc8283a, 1.4, 4, 0, { rz: PI / 2 }), P(G.rbox(3.2, 4.4, 4.2, 0.5), 0xc8283a, -2.8, 4.4, 0), P(G.rbox(3.8, 0.5, 4.8, 0.2), 0xe8b93a, -2.8, 6.8, 0),
        P(G.cyl(0.6, 0.9, 2.2, 10), 0x1d1d1d, 2.8, 6.6, 0), P(G.cyl(0.9, 0.9, 0.5, 10), 0xe8b93a, 2.8, 7.8, 0), P(G.sph(0.8, 8), 0xe8b93a, 0.6, 6.1, 0), P(G.cyl(1.92, 1.92, 0.4, 16), 0xe8b93a, 4.2, 4, 0, { rz: PI / 2 }), ...wheels(9)];
      const wagon = (col, load) => [P(G.rbox(8, 1, 4.2, 0.3), 0x1d1d1d, 0, 1.7, 0), P(G.rbox(7.6, 2.4, 4.4, 0.4), col, 0, 3.3, 0), ...load, ...wheels(8)];
      const loads = [
        [...X.present(3, 2.6, 3, 0x2f6fe0).map((q) => q.translate(-1.6, 4.4, 0)), ...X.present(2.6, 2, 2.6, 0xf2c23a, 0xc8283a).map((q) => q.translate(1.9, 4.4, 0.3))],
        [P(G.sph(1.5, 12), 0xe8b93a, -1.8, 5.8, 0), P(G.sph(1.3, 12), 0xc8283a, 1, 5.6, 0.6), P(G.sph(1.1, 12), 0xd8dee6, 2.4, 5.4, -0.8)],
        [...X.present(5.6, 2.2, 3.2, 0xb8162b, 0xf7f2ea).map((q) => q.translate(0, 4.4, 0)), ...X.present(2.4, 1.8, 2.4, 0x1f8a5b).map((q) => q.translate(0.4, 6.6, 0))],
      ];
      const cars = [engine, wagon(0x1f8a5b, loads[0]), wagon(0x2f6fe0, loads[1]), wagon(0xf2c23a, loads[2])];
      cars.forEach((parts, i) => {
        const m = BL ? BL.place(i ? `wagon${i}` : 'engine', 0, 0, 0, { mat: BL.thin }) : toy(parts, paint), sh = K.contact(0, 0, 5.6, 3.4, 0.4); sh.userData.live = true;
        A.train.push({ m, sh, off: TRAIN.cars[i] });
        K.mover({ type: 'box', hw: TRAIN.hw[i], hd: 2.3, h: 7 }, (t) => { const q = rail.at(mod(headS(t) + TRAIN.cars[i], rail.length)); return { x: q.x, z: q.z, angle: q.angle }; });
      });
      // the two crossings: lamps on posts, hazards for the computer drivers and warnings for you
      const posts = [];
      for (const cx of [-65, 65]) {
        const cs = rail.nearest(cx, 52).s, rs = sAt(cx, 52), rp = track.at(rs);
        const busy = (t) => { const h = headS(t); for (const o of TRAIN.cars) { const d = mod(h + o - cs + rail.length / 2, rail.length) - rail.length / 2; if (Math.abs(d) < W / 2 + 6.5) return true; } return false; };
        A.haz.push({ s: rs, lo: -W / 2, hi: W / 2, warn: 'Toy train crossing', busy });
        const lamps = [];
        for (const sd of [-1, 1]) {
          const q = track.place(rs - 5.5, sd * (W / 2 + 2.2));
          posts.push({ x: q.x, z: q.z });
          if (!BL) toy([P(G.cyl(1.3, 1.5, 0.8, 12), 0xf7f2ea, 0, 0.4, 0), P(G.cyl(0.4, 0.4, 8, 8), 0xf7f2ea, 0, 4.4, 0), P(G.box(3.4, 0.5, 0.5), 0xc8283a, 0, 6.2, 0, { rz: 0.7 }), P(G.box(3.4, 0.5, 0.5), 0xc8283a, 0, 6.2, 0, { rz: -0.7 })], paint, q.x, 0, q.z);
          lamps.push(K.mesh(new T.SphereGeometry(0.75, 10, 8), K.std({ color: 0x5a1010, emissive: 0xff2a1a, emissiveIntensity: 0, roughness: 0.4 }), q.x, 9, q.z, { cast: false }));
          K.circle(q.x, q.z, 0.8, 9);
        }
        A.cross.push({ busy, lamps, x: rp.x, z: rp.z, s: rs });
      }
      if (BL) BL.many('xpost', posts, { cell: 0 });
      // a little station and a tunnel on the far side of the loop
      if (BL) BL.place('station', 0, 0, -62, { mat: BL.thin }).castShadow = false; // (it stands in the shadow of the tree)
      else toy([P(G.rbox(16, 1, 7, 0.3), 0xe2c28c, 0, 0.5, 0), P(G.rbox(9, 5, 4.6, 0.4), 0xf2e6cf, -2, 3.5, -0.8), P(G.box(11, 0.6, 6.4), 0xc8283a, -2, 6.6, -0.8, { rx: 0.25 }), P(G.cyl(0.25, 0.25, 5, 6), 0x1d1d1d, 5.6, 3.5, 1.6), P(G.box(3.2, 1.4, 0.3), 0x2f6fe0, 5.6, 5.6, 1.6)], wood, 0, 0, -84.5 + 22.5);
      K.box(0, -62, 8, 3.5, 0, 6);
    }

    // ---------------- presents under and around the tree, and in piles by the walls ----------------
    {
      const cols = [0xc8283a, 0x1f8a5b, 0x2f6fe0, 0xf2c23a, 0xb8162b, 0xf7f2ea, 0x7a4ab8], rib = [0xe8b93a, 0xf7f2ea, 0xc8283a];
      const spots = [[-30, -8, 16, 9, 12], [26, -2, 12, 7, 12], [-44, -40, 20, 12, 14], [40, -38, 14, 16, 14], [-12, -52, 12, 6, 18], [54, -14, 10, 6, 10], [-58, -18, 9, 9, 9], [16, -56, 22, 8, 12], [-70, 4, 10, 5, 14], [70, -52, 12, 10, 10],
        [118, 20, 18, 12, 16], [122, -30, 12, 8, 12], [-118, -50, 16, 10, 14], [-112, 48, 12, 9, 10], [164, 100, 18, 14, 14], [-166, 102, 14, 10, 14], [-168, -100, 20, 16, 16], [166, -100, 16, 12, 18], [118, 58, 10, 7, 10], [30, 34, 9, 5, 9], [-28, 32, 8, 6, 8]];
      const gifts = [];
      let i = 0;
      for (const [x, z, w, h, d] of spots) {
        const a = r.range(-0.5, 0.5), rad = Math.hypot(w, d) / 2 + 0.6;
        if (!X.clear(K, x, z, rad) || Math.abs(A.rail.distTo(x, z).dist) < rad + 4) continue;
        const color = cols[i % cols.length], ribbon = rib[i % 3 === 0 && color === 0xf7f2ea ? 2 : i % 2];
        if (BL) gifts.push({ x, z, ry: -a, w, h, d, color, ribbon }); else toy(X.present(w, h, d, color, ribbon), paint, x, 0, z, a);
        K.box(x, z, w / 2, d / 2, a, h, { mat: 'paper' }); K.contact(x, z, w * 0.7, d * 0.7, 0.4, a); i++;
      }
      if (BL) X.presents(gifts);
    }

    // ---------------- a lid for a jump, glossy gift wrap (slick), a tangle of tinsel (sticky) ----------------
    {
      const s = sAt(-34, -92), len = 10, h = 2.6, p = track.at(s);
      K.ramp(p.x, p.z, p.angle, len, W + 1, h, 0).mat = 'paper';
      if (BL) BL.place('lid', p.x, 0.05, p.z, { ry: -p.angle }).castShadow = false;
      else {
        const m = K.mesh(wedge(len, h, 0.8, W + 1), K.std({ color: 0x1f8a5b, roughness: 0.5 }), p.x, 0.05, p.z); m.rotation.y = -p.angle;
        const st = K.mesh(wedge(len, h + 0.05, 0.8, 2), K.std({ color: 0xe8b93a, roughness: 0.4, metalness: 0.4 }), p.x, 0.06, p.z, { cast: false }); st.rotation.y = -p.angle;
      }
      // the sheet of gift wrap
      const q = track.place(sAt(-118, -90), 1.5);
      if (BL) BL.place('wrap', q.x, 0.1, q.z, { ry: -(q.angle + 0.25), mat: BL.thin }).castShadow = false;
      else {
        const gc = TX.makeCanvas(128), gg = gc.getContext('2d');
        gg.fillStyle = '#b8162b'; gg.fillRect(0, 0, 128, 128); gg.fillStyle = '#e8b93a'; for (let j = 0; j < 4; j++) for (let i2 = 0; i2 < 4; i2++) { gg.beginPath(); gg.arc(16 + i2 * 32, 16 + j * 32, 5, 0, TAU); gg.fill(); }
        K.mesh(new T.PlaneGeometry(17, 12), K.phys({ map: TX.toTexture(gc, { repeat: [3, 2] }), roughness: 0.12, metalness: 0.3, clearcoat: 1 }), q.x, 0.11, q.z, { rx: -PI / 2, rz: -(q.angle + 0.25), cast: false });
      }
      const ca = Math.cos(q.angle + 0.25), sa = Math.sin(q.angle + 0.25);
      K.surface('slick', { poly: [[-8.5, -6], [8.5, -6], [8.5, 6], [-8.5, 6]].map(([u, v]) => [q.x + u * ca - v * sa, q.z + u * sa + v * ca]) });
      // tinsel
      const t = track.place(sAt(158, -20), -2.5), tp = K.spill(t.x, t.z, 5.4, K.std({ color: 0xd8dee6, roughness: 0.25, metalness: 0.9 }), { lump: 0.7, stretch: 1.8, angle: 1.3, thick: 0.12, y: 0.1 });
      K.surface('sticky', { poly: tp.poly });
      const strands = [];
      for (let i = 0; i < 70; i++) strands.push({ x: t.x + r.range(-5, 5), y: 0.3, z: t.z + r.range(-9, 9), ry: r() * 6, rz: r.range(-0.3, 0.3), s: r.range(0.6, 1.6), color: r.pick([0xe8eef6, 0xc8d0da, 0xf6f2d8]) });
      if (BL) { tp.mesh.removeFromParent(); tinsel(K, BL, tp.poly); }
      else K.instances(new T.BoxGeometry(3.4, 0.08, 0.22), K.std({ color: 0xffffff, roughness: 0.2, metalness: 0.9 }), strands, { colors: true, cast: false });
    }

    // ---------------- the crib at the front: stable, the family, ox and donkey, the star; candy canes ----------------
    {
      const cx = 0, cz = 88;
      if (X.clear(K, cx, cz, 14)) {
        const fig = (col, hd = 0xf1c7a4, k = 1) => [P(G.cyl(0.9 * k, 1.5 * k, 4 * k, 10), col, 0, 2 * k, 0), P(G.sph(0.95 * k, 10), hd, 0, 4.7 * k, 0), P(G.sph(1.05 * k, 10), col, 0, 4.95 * k, -0.25 * k, { sy: 0.8 })];
        if (BL) shadowShare(BL.place('crib', cx, 0, cz, { mat: BL.thin }), 0.4);
        else toy([P(G.box(26, 0.8, 14), 0x8a6a3a, 0, 0.4, 0), P(G.box(0.9, 12, 0.9), 0x6a4a2a, -11, 6, -5), P(G.box(0.9, 12, 0.9), 0x6a4a2a, 11, 6, -5), P(G.box(0.9, 9, 0.9), 0x6a4a2a, -11, 4.5, 5), P(G.box(0.9, 9, 0.9), 0x6a4a2a, 11, 4.5, 5),
          P(G.box(26, 0.7, 13.5), 0x7a5632, 0, 11, 0, { rx: 0.22 }), P(G.box(22, 9, 0.5), 0x9a7a4a, 0, 5.2, -5.4),
          P(G.box(4, 1.6, 2.4), 0x8a5a32, 0, 1.6, 1), P(G.box(4.4, 0.5, 2.8), 0xe8c86a, 0, 2.5, 1), P(G.sph(0.8, 8), 0xf1c7a4, -0.8, 3.1, 1), P(G.cap(0.7, 1.6, 6), 0xf7f2ea, 0.6, 3, 1, { rz: PI / 2 }),
          ...fig(0x2f6fe0).map((q) => q.translate(-4.6, 0.8, 0.4)), ...fig(0x7a4a2a, 0xe0b48e).map((q) => q.translate(4.6, 0.8, 0.2)),
          P(G.cap(1.5, 3.4, 8), 0x8a6a4a, -8, 2.6, -2.6, { rz: PI / 2 }), P(G.sph(1.2, 8), 0x8a6a4a, -5.6, 3.6, -2.4), P(G.cap(1.4, 3, 8), 0x8a8a8e, 8, 2.5, -2.6, { rz: PI / 2 }), P(G.sph(1.1, 8), 0x8a8a8e, 5.8, 3.6, -2.4), P(G.cone(0.3, 1.6, 5), 0x8a8a8e, 5.4, 5, -2.2), P(G.cone(0.3, 1.6, 5), 0x8a8a8e, 6.2, 5, -2.2)], matte, cx, 0, cz);
        const star = BL ? BL.place('star', cx, 14.6, cz - 2, { scale: 1.3 }) : K.mesh(new T.OctahedronGeometry(1.8), K.std({ color: 0xffe07a, emissive: 0xffc23a, emissiveIntensity: 2.4, roughness: 0.3 }), cx, 14.6, cz - 2, { cast: false });
        A.star = star;
        K.box(cx, cz, 13, 7, 0, 12); K.contact(cx, cz, 16, 9.5, 0.45);
      }
      const cane = [], canes = [];
      for (let i = 0; i < 9; i++) cane.push(P(G.cyl(0.55, 0.55, 1.2, 8), i % 2 ? 0xc8283a : 0xf7f2ea, -5 + i * 1.2, 0.55, 0, { rz: PI / 2 }));
      cane.push(P(G.tor(1.6, 0.55, PI, 12), 0xc8283a, 6.2, 0.55, 1.6, { rx: PI / 2, ry: 0, rz: -PI / 2 }));
      for (const [x, z, a] of [[-104, 68, 0.4], [112, 70, -0.5], [-124, -30, 1.2], [128, -60, 1.9], [0, 34, 0.1], [-150, 104, 0.2], [150, -106, 0.1]]) if (X.clear(K, x, z, 7) && Math.abs(A.rail.distTo(x, z).dist) > 9) { if (BL) { canes.push({ x, z, ry: -a }); K.contact(x, z, 7.5, 2, 0.4, a); } else toy(cane, shiny, x, 0, z, a); K.capsule(x - Math.cos(a) * 5, z - Math.sin(a) * 5, x + Math.cos(a) * 5, z + Math.sin(a) * 5, 0.7, 1.2, { mat: 'sugar' }); }
      if (BL) BL.many('ccane', canes, { cell: 0, cast: false });
    }

    // ---------------- baubles fallen off the tree, to shove about ----------------
    for (const [x, z] of [[90, -93], [-60, -93], [-150, -40], [-148, 20], [-90, 86], [-20, 12], [30, 12], [92, 86], [158, 40], [154, -62], [-4, -93]]) {
      const p = track.place(sAt(x, z), r.range(-5, 5)), rad = r.range(1.9, 2.6);
      const color = r.pick([0xc8283a, 0xe8b93a, 0x2f6fe0, 0xd8dee6, 0x1f8a5b]);
      const m = K.add(BL ? new T.Object3D() : new T.Mesh(new T.SphereGeometry(rad, 18, 12), K.phys({ color, roughness: 0.12, metalness: 0.8, clearcoat: 1 })));
      if (BL) A.glass.balls.push({ m, s: rad, color });
      else { const cap = new T.Mesh(new T.CylinderGeometry(0.5, 0.5, 0.6, 8), K.metal(0xe8b93a, 0.3)); cap.position.y = rad; m.add(cap); }
      K.physics.addDynamic({ x: p.x, z: p.z, r: rad, m: 0.35, h: rad * 2, mesh: m, friction: 2.2, baseY: rad, mat: 'glass' });
    }
    if (BL) { // those with snow crystals: the ones on the floor and a third of the ones on the tree in one mesh
      const { hung, balls } = A.glass; [A.glass.im] = BL.many('bauble2', [...balls.map(({ m, s, color }) => ({ x: m.position.x, y: m.position.y, z: m.position.z, s, color })), ...hung], { cell: 0 }); { const { im } = A.glass, all = im.count; im.frustumCulled = false; im.onBeforeShadow = () => { im.count = balls.length; }; im.onAfterShadow = () => { im.count = all; }; } A.glass.m4 = new T.Matrix4(); A.glass.size = new T.Vector3();
      scraps(K, BL, X); TM.settle(); joinShadows(K);
    }
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.rail) return;
    const L = game.track.length;
    A.cross.forEach((c, i) => {
      const warn = c.busy(time + 1.6);
      if (warn && !A.prevWarn[i] && cueOK(game)) game.sound.cue('toot', { x: c.x, z: c.z, game });
      A.prevWarn[i] = warn;
      if (c.busy(time)) for (const e of game.cars) { const d = (((c.s - e.trackS) % L) + L) % L; if (d < 28 && d > 0) e.holdT = 0.25; }
    });
  },

  animate(time) {
    if (!A || !A.rail) return;
    const h = headS(time), L = A.rail.length;
    for (const c of A.train) {
      const q = A.rail.at(mod(h + c.off, L));
      c.m.position.set(q.x, 0.2 + Math.abs(Math.sin((h + c.off) * 0.8)) * 0.06, q.z); c.m.rotation.y = -q.angle + Math.PI;
      c.sh.position.set(q.x, 0.13, q.z); c.sh.rotation.z = -q.angle;
    }
    for (const c of A.cross) { const warn = c.busy(time + 1.6) || c.busy(time); c.lamps.forEach((l, i) => { l.material.emissiveIntensity = warn ? ((Math.floor(time * 3) + i) % 2 ? 2.4 : 0.2) : 0; }); }
    for (const l of A.lights) l.twinkle(time);
    if (A.star) A.star.rotation.y = time * 0.8;
    if (A.fire) { const f = Math.sin(time * 9.1) * Math.sin(time * 5.3 + 1); A.fire.flames.scale.set(1 + 0.05 * Math.sin(time * 7.7), 1 + 0.13 * f, 1); A.fire.glow.opacity = 0.62 + 0.16 * f; }
    if (A.flakes) snowing(A.flakes, time);
    if (A.live) { const { im, list } = A.live; list.forEach((m, i) => { m.updateMatrix(); im.setMatrixAt(i, m.matrix); }); im.instanceMatrix.needsUpdate = true; im.computeBoundingSphere(); }
    if (A.glass) { const { im, m4, size, balls } = A.glass; balls.forEach(({ m, s }, i) => im.setMatrixAt(i, m4.compose(m.position, m.quaternion, size.setScalar(s)))); im.instanceMatrix.needsUpdate = true; }
  },
};

// ---------------- the table with models: what is built here out of flat pieces, their grain comes from the shader ----------------

const WALL_Z = -118, WINDOW_X = -70, HEARTH_X = 72.8;

// colours of a dressed mesh, one THREE.Color per corner
function paintUp(T, mesh, cols) { const q = mesh.geometry.attributes.aCol.array, v = {}; cols.forEach((o, i) => { o.getRGB(v, T.SRGBColorSpace); q[i * 4] = v.r * 255; q[i * 4 + 1] = v.g * 255; q[i * 4 + 2] = v.b * 255; }); mesh.castShadow = false; return mesh; }

// geometry whose triangles all face the way their normals point
function outward(T, pos, nor, idx) {
  for (let i = 0; i < idx.length; i += 3) {
    const [a, b, d] = [idx[i] * 3, idx[i + 1] * 3, idx[i + 2] * 3], ux = pos[b] - pos[a], uy = pos[b + 1] - pos[a + 1], uz = pos[b + 2] - pos[a + 2], vx = pos[d] - pos[a], vy = pos[d + 1] - pos[a + 1], vz = pos[d + 2] - pos[a + 2];
    if ((uy * vz - uz * vy) * nor[a] + (uz * vx - ux * vz) * nor[a + 1] + (ux * vy - uy * vx) * nor[a + 2] < 0) [idx[i + 1], idx[i + 2]] = [idx[i + 2], idx[i + 1]];
  }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(nor, 3)); g.setIndex(idx); return g;
}

// a dressed mesh out of flat polygons: list of [[[x, y, z], ...], THREE.Color], normal(polygon) -> [x, y, z]
function pieces(T, BL, list, normal, look) {
  const pos = [], idx = [], nor = [], cols = [];
  for (const [P, c] of list) { const n = pos.length / 3, v = normal(P); for (const p of P) { pos.push(...p); nor.push(...v); cols.push(c); } for (let i = 1; i < P.length - 1; i++) idx.push(n, n + i, n + i + 1); }
  return paintUp(T, BL.dress(outward(T, pos, nor, idx), look), cols);
}
const UP = () => [0, 1, 0];

// oak parquet in a herringbone pattern, the rug, the panelled and papered walls, window, radiator, fireplace, rolls of gift wrap
function room(K, BL) {
  const { THREE: T } = K, C = (h) => new T.Color(h), rr = K.rng(5), B = 7.4, n = 5, q = Math.SQRT1_2, box = [-270, 270, -122, 200];
  const clip = (P) => { // cuts a block [[x, z], ...] at the edges of the floor
    for (const [k, lim, sg] of [[0, box[0], 1], [0, box[1], -1], [1, box[2], 1], [1, box[3], -1]]) {
      const out = [];
      P.forEach((a, i) => { const b = P[(i + 1) % P.length], da = (a[k] - lim) * sg, db = (b[k] - lim) * sg; if (da >= 0) out.push(a); if (da * db < 0) { const t = da / (da - db); out.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]); } });
      P = out; if (P.length < 3) return null;
    }
    return P;
  };
  const oak = [C(0x7d5230), C(0x8f6239), C(0x9a6d42), C(0xa6794b)], sets = [[], []], gap = 0.07;
  for (let i = -60; i < 60; i++) for (let j = -60; j < 60; j++) {
    const t = mod(i - j, 2 * n), up = t === 2 * n - 1; if (t && !up) continue;
    const u0 = i * B + gap, v0 = j * B + gap, u1 = (i + (up ? 1 : n)) * B - gap, v1 = (j + (up ? n : 1)) * B - gap, tone = oak[Math.floor(rr() * 4)].clone().multiplyScalar(0.92 + 0.16 * rr());
    const P = clip([[u0, v0], [u1, v0], [u1, v1], [u0, v1]].map(([u, v]) => [(u - v) * q, (u + v) * q]));
    if (P) sets[up ? 1 : 0].push([P.map(([x, z]) => { const u = (x + z) * q, v = (z - x) * q; return up ? [v, 0, -u] : [u, 0, v]; }), tone]); // (in the mesh itself the blocks run along x, like the grain)
  }
  sets[0].push([[[-270, -122], [270, -122], [270, 200], [-270, 200]].map(([x, z]) => [(x + z) * q, -0.08, (z - x) * q]), C(0x2c1a0e)]); // what shows in the joints
  sets.forEach((L, k) => { const m = pieces(T, BL, L, UP, { rough: 0.42, coat: 0.3, code: 35 }); m.position.y = -0.05; m.rotation.y = k ? -0.75 * PI : -0.25 * PI; });
  BL.place('rug', 0, 0, -10).castShadow = false;
  // wallpaper in two soft stripes above the panelling; the walls from behind and from above are plain
  const paper = [C(0xcfc7ae), C(0xc2b998)], line = C(0xb39a5c), bare = C(0xd8d2c4), L = [];
  const face = (P) => { const a = new T.Vector3(...P[0]), b = new T.Vector3(...P[1]).sub(a), c = new T.Vector3(...P[2]).sub(a); return b.cross(c).normalize().toArray(); };
  const stripe = (at, len) => { const m = Math.round(len / 5.2); for (let i = 0; i < m; i++) { const a = (i / m) * len, b = ((i + 1) / m) * len; for (const [p, e, c] of [[a, b - 0.3, paper[i % 2]], [b - 0.3, b, line]]) L.push([[at(p, 20), at(e, 20), at(e, 80), at(p, 80)], c]); } };
  stripe((s, y) => [-182 + s, y, WALL_Z], 364); stripe((s, y) => [-182, y, 135 - s], 253); stripe((s, y) => [182, y, WALL_Z + s], 253);
  L.push([[[-186, 80, -122], [-186, 80, WALL_Z], [186, 80, WALL_Z], [186, 80, -122]], bare], [[[186, 0, -122], [-186, 0, -122], [-186, 80, -122], [186, 80, -122]], bare]);
  L.push([[[-186, 80, WALL_Z], [-186, 80, 135], [-182, 80, 135], [-182, 80, WALL_Z]], bare], [[[-186, 0, -122], [-186, 0, 135], [-186, 80, 135], [-186, 80, -122]], bare], [[[-186, 0, 135], [-182, 0, 135], [-182, 80, 135], [-186, 80, 135]], bare]);
  L.push([[[182, 80, WALL_Z], [182, 80, 135], [186, 80, 135], [186, 80, WALL_Z]], bare], [[[186, 0, 135], [186, 0, -122], [186, 80, -122], [186, 80, 135]], bare], [[[182, 0, 135], [186, 0, 135], [186, 80, 135], [182, 80, 135]], bare]);
  pieces(T, BL, L, face, { rough: 0.9 });
  const panels = [];
  for (const [x0, x1, m] of [[-182, HEARTH_X - 31, 6], [HEARTH_X + 31, 182, 2]]) for (let i = 0; i < m; i++) { const w = (x1 - x0) / m; panels.push({ x: x0 + w * (i + 0.5), z: WALL_Z, sx: w / 36.5 }); } // (up to the chimney piece on both sides)
  for (let i = 0; i < 7; i++) for (const s of [-1, 1]) panels.push({ x: s * 182, z: WALL_Z + 36.14 * (i + 0.5), ry: (-s * PI) / 2, sx: 36.14 / 36.5 });
  BL.many('panel', panels, { cell: 0, cast: false });
  BL.place('northwall', WINDOW_X, 0, WALL_Z, { mat: BL.thin }).castShadow = false; // window with the radiator and the rolls of gift wrap under it, fireplace
  const flames = BL.place('fire', HEARTH_X, 1.4, WALL_Z + 3.4), c = K.TX.makeCanvas(128), g = c.getContext('2d'), gr = g.createRadialGradient(64, 64, 0, 64, 64, 64); flames.castShadow = false;
  gr.addColorStop(0, 'rgba(255,150,60,0.75)'); gr.addColorStop(0.5, 'rgba(255,120,40,0.24)'); gr.addColorStop(1, 'rgba(255,110,30,0)'); g.fillStyle = gr; g.fillRect(0, 0, 128, 128);
  const glow = new T.MeshBasicMaterial({ map: K.TX.toTexture(c, { wrap: false }), transparent: true, blending: T.AdditiveBlending, depthWrite: false });
  K.mesh(new T.PlaneGeometry(74, 34), glow, HEARTH_X, 0.6, WALL_Z + 9, { rx: -PI / 2, cast: false, receive: false }).renderOrder = 2;
  A.fire = { flames, glow };
  // snow falling behind the panes
  const fl = [...Array(90)].map(() => ({ x: WINDOW_X + (rr() - 0.5) * 109, y: 26 + rr() * 48, z: WALL_Z + 0.86, s: 0.7 + 0.7 * rr() }));
  A.flakes = { list: fl, im: K.instances(new T.CircleGeometry(0.34, 6), new T.MeshBasicMaterial({ color: 0xf4f7ff }), fl, { cast: false, receive: false }) };
}
function snowing({ list, im }, time) { const a = im.instanceMatrix.array; list.forEach((o, i) => { a[i * 16 + 12] = o.x + 0.9 * Math.sin(time * 0.9 + i * 1.7); a[i * 16 + 13] = 26.4 + mod(o.y - 26 - time * (2.6 + 2.2 * o.s), 47); }); im.instanceMatrix.needsUpdate = true; }

// the road: brown wrapping paper printed with stars, firs and snow crystals, creased where it was folded; twisted red and white twine along its edges
function road(K, BL) {
  const { THREE: T, TX, track } = K, c = TX.makeCanvas(768, 960), g = c.getContext('2d'), rr = K.rng(9); // 48 pixels to the unit, 16 x 20 units
  g.fillStyle = '#c39c64'; g.fillRect(0, 0, 768, 960);
  for (let i = 0; i < 16000; i++) { g.fillStyle = `rgba(${rr() < 0.5 ? '255,236,200' : '80,46,14'},${0.025 + rr() * 0.05})`; g.fillRect(rr() * 768, rr() * 960, 2 + rr() * 16, 1 + rr() * 1.5); }
  const turn = (x, y, a, fn) => { g.save(); g.translate(x, y); g.rotate(a); fn(); g.restore(); }, white = 'rgba(255,252,244,0.88)', red = 'rgba(178,28,44,0.88)', green = 'rgba(34,92,56,0.88)';
  const star = (s, col) => { g.fillStyle = col; g.beginPath(); for (let i = 0; i < 10; i++) { const a = (i / 10) * TAU - PI / 2, q = i % 2 ? s * 0.42 : s; g.lineTo(Math.cos(a) * q, Math.sin(a) * q); } g.fill(); };
  const fir = (s, col) => { g.fillStyle = col; for (const [y, w, h] of [[0.75, 0.72, 0.8], [0.3, 0.58, 0.75], [-0.15, 0.42, 0.8]]) { g.beginPath(); g.moveTo(-w * s, y * s); g.lineTo(w * s, y * s); g.lineTo(0, (y - h) * s); g.fill(); } g.fillRect(-0.1 * s, 0.7 * s, 0.2 * s, 0.32 * s); };
  const flake = (s, col) => {
    g.strokeStyle = col; g.lineWidth = s * 0.14; g.lineCap = 'round'; g.beginPath();
    for (let i = 0; i < 6; i++) { const a = (i / 6) * TAU, x = Math.cos(a), y = Math.sin(a), p = (u, v) => [(x * u - y * v) * s, (y * u + x * v) * s]; g.moveTo(0, 0); g.lineTo(...p(1, 0)); for (const e of [-1, 1]) { g.moveTo(...p(0.55, 0)); g.lineTo(...p(0.84, 0.28 * e)); } }
    g.stroke();
  };
  for (let j = 0; j < 8; j++) for (let i = 0; i < 4; i++) {
    const x = (i + 0.5 + (j % 2 ? 0.25 : -0.25)) * 192, y = (j + 0.5) * 120, kind = (i * 3 + j * 5) % 8;
    turn(x, y, (rr() - 0.5) * 0.5, () => { if (kind === 0 || kind === 5) star(25, red); else if (kind === 2) fir(27, green); else if (kind === 3 || kind === 6) flake(25, white); else star(kind === 7 ? 15 : 20, white); });
    turn(x + 96, y + 6, rr(), () => { g.fillStyle = kind % 2 ? white : red; g.beginPath(); g.arc(0, 0, 4.5, 0, TAU); g.fill(); });
  }
  for (const y of [240, 720]) { g.fillStyle = 'rgba(70,40,12,0.20)'; g.fillRect(0, y, 768, 2.5); g.fillStyle = 'rgba(255,240,210,0.30)'; g.fillRect(0, y + 2.5, 768, 3); }
  const tx = TX.toTexture(c); tx.anisotropy = 8;
  K.ribbon({ mat: K.std({ map: tx, roughness: 0.78 }), y: 0.07, vScale: 20 });
  // the twine: bands of one stripe each, sheared, so that the edges of the triangles follow the stripes
  const LEN = track.length, m = Math.round(LEN / 1.5) * 2, pitch = LEN / m, sides = 5, col = [new T.Color(0xc02334), new T.Color(0xf4efe4)], parts = 8;
  for (let part = 0; part < parts; part++) {
    const pos = [], nor = [], idx = [], cols = [];
    for (const sd of [-1, 1]) for (let i = Math.floor((m * part) / parts); i < Math.floor((m * (part + 1)) / parts); i++) {
      const o = pos.length / 3;
      for (const e of [0, 1]) for (let j = 0; j <= sides; j++) {
        const a = (j / sides) * PI, s = mod((i + e + (j / sides) * 1.2) * pitch, LEN), mid = sd * (W / 2 - 0.35), p = track.place(s, mid + 0.42 * Math.cos(a)), p0 = track.place(s, mid), up = Math.sin(a), l = Math.hypot(p.x - p0.x, up * 0.42, p.z - p0.z) || 1;
        pos.push(p.x, 0.05 + 0.36 * up, p.z); nor.push((p.x - p0.x) / l, (up * 0.42) / l, (p.z - p0.z) / l); cols.push(col[i % 2]);
      }
      for (let j = 0; j < sides; j++) { const a = o + j, b = o + sides + 1 + j; idx.push(a, b, a + 1, a + 1, b, b + 1); }
    }
    paintUp(T, BL.dress(outward(T, pos, nor, idx), { rough: 0.85 }), cols);
  }
}

// radius of the tree at height y, as in _dev/props/beemchen.py
const TREE_LINE = [[2.4, 6.6], [3.5, 6.9], [17, 1.35], [18.4, 0.15]];
function outline(y) { const v = y / 4.111; for (let i = 1; i < 4; i++) if (v < TREE_LINE[i][0]) { const [a, b] = [TREE_LINE[i - 1], TREE_LINE[i]], t = Math.max(0, (v - a[0]) / (b[0] - a[0])); return 4.111 * (a[1] + (b[1] - a[1]) * t); } return 0.6; }

// the Christmas tree: whorls of boughs round a dark core (it throws the shadow), the skirt, straw stars and hearts, a long string of lights, the star on top
function tree(K, BL, X, { x, z, h }) {
  const { THREE: T } = K, rr = K.rng(24), sets = [[], [], []], size = [24, 15, 8.5], tones = [0xffffff, 0xe6f2dc, 0xd2e6e2, 0xf2f0d2];
  BL.place('tree', x, 2, z, { mat: BL.thin, plain: true });
  for (let w = 0, y = 13; y < 70; w++, y += 4.3 - y * 0.024) {
    let L = 20; for (let i = 0; i < 4; i++) L = Math.max(2.6, outline(y - 0.18 * L) - 0.6);
    const n = Math.max(5, Math.round((TAU * L) / (L > 18.5 ? 10.4 : 8.4))), k = L > 18.5 ? 0 : L > 10.5 ? 1 : 2;
    for (let i = 0; i < n; i++) sets[k].push({ x, y: 2 + y + (rr() - 0.5) * 1.6, z, ry: ((i + 0.5 * (w % 2) + 0.3 * (rr() - 0.5)) / n) * TAU + w * 0.37, s: (L / size[k]) * (0.93 + 0.14 * rr()), sy: 0.9 + 0.3 * rr(), sz: 0.95 + 0.2 * rr(), color: tones[Math.floor(rr() * 4)] });
  }
  sets.forEach((L, k) => { if (L.length) BL.many(`bough${k + 1}`, L, { cell: 0, cast: false, mat: BL.thin }); });
  const pts = []; for (let i = 0; i <= 260; i++) { const t = i / 260, y = 10 + 58 * t, a = t * TAU * 6.5, q = outline(y) + 1; pts.push([x + Math.cos(a) * q, y + 2.2, z + Math.sin(a) * q]); }
  const lights = X.fairyLights(K, pts, 4.6, [0xffd27a, 0xff6a4a, 0xffe9a8, 0x7ad0ff, 0xffd27a, 0xffa8e0], 0.62); if (lights.wire) lights.wire.removeFromParent(); lights.bulbs.geometry.dispose(); lights.bulbs.geometry = new T.SphereGeometry(0.62, 6, 5);
  BL.place('star', x, h * 1.07 + 2, z, { scale: h / 18 }).castShadow = false;
  return lights;
}

const inside = (poly, x, z) => { let c = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const [ax, az] = poly[i], [bx, bz] = poly[j]; if ((az > z) !== (bz > z) && x < ((bx - ax) * (z - az)) / (bz - az) + ax) c = !c; } return c; };
const boxOf = (poly) => [Math.min(...poly.map((p) => p[0])), Math.max(...poly.map((p) => p[0])), Math.min(...poly.map((p) => p[1])), Math.max(...poly.map((p) => p[1]))];
const free = (K, x, z, rad) => Math.abs(A.rail ? A.rail.distTo(x, z).dist : 99) > rad + 3 && !K.physics.colliders.some((c) => K.physics.circleVsCollider(x, z, rad, c));
// the ground under a patch, a little smaller than the patch itself
function under(T, BL, poly, color, look) { const [x0, x1, z0, z1] = boxOf(poly), mx = (x0 + x1) / 2, mz = (z0 + z1) / 2, ring = poly.map(([x, z]) => [mx + (x - mx) * 0.96, 0.088, mz + (z - mz) * 0.96]), c = new T.Color(color); return pieces(T, BL, ring.map((p, i) => [[[mx, 0.088, mz], p, ring[(i + 1) % ring.length]], c]), UP, look); }

// fallen needles: a thick patch on the road where it is rough, single ones all round, and a few broken-off tips
function litter(K, BL, poly, loose) {
  const rr = K.rng(51), [x0, x1, z0, z1] = boxOf(poly), list = [], cols = [0x3f7040, 0x55803f, 0x2f5a34, 0x7a7a3c, 0x4a7a48, 0x86703a];
  for (let i = 0; i < 6000 && list.length < 1700; i++) { const x = x0 - 0.8 + rr() * (x1 - x0 + 1.6), z = z0 - 0.8 + rr() * (z1 - z0 + 1.6); if (inside(poly, x, z) || (rr() < 0.25 && inside(poly, x + (rr() - 0.5) * 2, z + (rr() - 0.5) * 2))) list.push({ x, y: 0.1 + rr() * 0.22, z, ry: rr() * TAU, s: 0.75 + 0.6 * rr(), color: cols[Math.floor(rr() * 6)] }); }
  for (const o of loose) list.push({ ...o, y: 0.1, s: o.s * 0.9 });
  BL.many('needle', list, { cell: 0, cast: false });
  under(K.THREE, BL, poly, 0x2e4226, { rough: 1, code: 33 });
  const tips = [];
  for (let i = 0; i < 400 && tips.length < 15; i++) {
    const near = tips.length < 5, x = near ? x0 + rr() * (x1 - x0) : TREE.x + (rr() - 0.5) * 100, z = near ? z0 + rr() * (z1 - z0) : TREE.z + (rr() - 0.5) * 80;
    if (near ? inside(poly, x, z) : Math.hypot(x - TREE.x, z - TREE.z) > 25 && K.offRoad(x, z, 5) && free(K, x, z, 5)) tips.push({ x, y: near ? 0.2 : 0.06, z, ry: rr() * TAU, s: 0.75 + 0.4 * rr(), sy: near ? 0.5 : 0.8 });
  }
  BL.many('sprig', tips, { cell: 0, cast: false, mat: BL.thin });
}

// a tangle of tinsel over the sticky patch
function tinsel(K, BL, poly) {
  const rr = K.rng(77), [x0, x1, z0, z1] = boxOf(poly), sets = [[], [], []], at = [];
  for (let i = 0; i < 3000 && at.length < 46; i++) {
    const x = x0 + rr() * (x1 - x0), z = z0 + rr() * (z1 - z0), a = rr() * TAU, ca = Math.cos(a) * 3.2, sa = Math.sin(a) * 3.2;
    if (!inside(poly, x + ca, z + sa) || !inside(poly, x - ca, z - sa) || at.some(([u, v]) => Math.hypot(u - x, v - z) < 1.25)) continue;
    sets[at.length % 3].push({ x, y: 0.05 + 0.25 * rr(), z, ry: -a, s: 0.8 + 0.25 * rr(), sy: 0.8 }); at.push([x, z]);
  }
  sets.forEach((L, k) => { if (L.length) BL.many(`tinsel${k + 1}`, L, { cell: 0, cast: false, mat: BL.thin }); });
  under(K.THREE, BL, poly, 0x8d929b, { rough: 0.5, metal: 0.4 });
}

// the beech track of the toy railway: straight and bent pieces, two grooves, each joined to the next by a round peg
function rails(K, BL, rail) {
  const { THREE: T } = K, L = rail.length, n = Math.round(L / 18), C = (h) => new T.Color(h), beech = [C(0xc9a068), C(0xd2ab74), C(0xbf955c)], dark = C(0x7c5a34), cut = C(0x4a3018), list = [];
  const S = [[-2.6, 0], [-2.6, 0.24], [-2.48, 0.32], [-2.15, 0.32], [-2.15, 0.16], [-1.35, 0.16], [-1.35, 0.32], [1.35, 0.32], [1.35, 0.16], [2.15, 0.16], [2.15, 0.32], [2.48, 0.32], [2.6, 0.24], [2.6, 0]]; // cross-section
  const at = (s, q, y) => { const p = rail.place(mod(s, L), q); return [p.x, y, p.z]; };
  for (let i = 0; i < n; i++) {
    const s0 = (i / n) * L + 0.07, s1 = ((i + 1) / n) * L - 0.07, m = 12, tone = beech[i % 3];
    for (let j = 0; j < m; j++) {
      const a = s0 + ((s1 - s0) * j) / m, b = s0 + ((s1 - s0) * (j + 1)) / m;
      for (let k = 0; k < S.length - 1; k++) { const [q0, y0] = S[k], [q1, y1] = S[k + 1], groove = Math.abs(q0) < 2.3 && Math.abs(q1) < 2.3 && (y0 === 0.16 || y1 === 0.16); list.push([[at(a, q0, y0), at(b, q0, y0), at(b, q1, y1), at(a, q1, y1)], groove ? dark : tone]); }
    }
    // the peg reaches into the next piece: a thin dark line round a neck and a head
    const e = s1 + 0.07, ring = [[0, -0.42]]; for (let k = 0; k <= 14; k++) { const t = -0.8 * PI + (k / 14) * 1.6 * PI; ring.push([1.55 + 0.72 * Math.cos(t), 0.72 * Math.sin(t)]); } ring.push([0, 0.42]);
    for (let k = 0; k < ring.length - 1; k++) { const [u0, v0] = ring[k], [u1, v1] = ring[k + 1], d = Math.hypot(u1 - u0, v1 - v0), a = ((v1 - v0) / d) * 0.07, b = (-(u1 - u0) / d) * 0.07; list.push([[at(e + u0 - a, v0 - b, 0.33), at(e + u0 + a, v0 + b, 0.33), at(e + u1 + a, v1 + b, 0.33), at(e + u1 - a, v1 - b, 0.33)], cut]); }
    list.push([[at(e - 0.1, -2.5, 0.05), at(e + 0.1, -2.5, 0.05), at(e + 0.1, 2.5, 0.05), at(e - 0.1, 2.5, 0.05)], cut]);
  }
  const mid = (P, k) => P.reduce((q, p) => q + p[k], 0) / P.length;
  pieces(T, BL, list, (P) => { // up, or away from the middle of the track
    const a = new T.Vector3(...P[0]), v = new T.Vector3(...P[1]).sub(a).cross(new T.Vector3(...P[2]).sub(a)).normalize();
    if (v.y < -0.01) v.negate(); else if (v.y < 0.01) { const x = mid(P, 0), z = mid(P, 2), q = rail.distTo(x, z).dist, further = rail.distTo(x + v.x * 0.2, z + v.z * 0.2).dist; if ((Math.abs(further) > Math.abs(q)) !== (Math.abs(q) > 2.4 || (Math.abs(q) > 1 && Math.abs(q) < 1.7))) v.negate(); }
    return v.toArray();
  }, { rough: 0.5, coat: 0.2, code: 36 });
}

// torn gift wrap and curls of ribbon left lying about, off the road
function scraps(K, BL, X) {
  const rr = K.rng(38), at = [], cols = [0xc8283a, 0x1f8a5b, 0x2f6fe0, 0xe8b93a, 0xf0ebe0, 0x7a4ab8], list = [];
  for (let i = 0; i < 900 && at.length < 36; i++) {
    const x = (rr() - 0.5) * 344, z = -108 + rr() * 214;
    if (!X.clear(K, x, z, 7) || !free(K, x, z, 5) || Math.hypot(x - TREE.x, z - TREE.z) < 25 || at.some(([u, v]) => Math.hypot(u - x, v - z) < 15)) continue;
    at.push([x, z]); list.push({ x, y: 0.05, z, ry: rr() * TAU, s: 0.75 + 0.5 * rr(), sx: 0.9 + 0.3 * rr(), color: cols[Math.floor(rr() * 6)] });
  }
  BL.many('scrap', list, { cell: 0, cast: false, mat: BL.thin });
}

// all soft shadow spots as one mesh for each strength, those under the train as one that moves (A.live)
function joinShadows(K) {
  const { THREE: T } = K, by = new Map();
  for (const m of [...K.group.children]) if (m.isMesh && m.geometry === K._blobGeo) { const k = m.userData.live ? 'live' : Math.round(m.material.opacity * 10); if (!by.has(k)) by.set(k, []); by.get(k).push(m); }
  for (const [k, L] of by) {
    const im = new T.InstancedMesh(K._blobGeo, L[0].material, L.length); im.renderOrder = 1;
    L.forEach((m, i) => { m.updateMatrix(); im.setMatrixAt(i, m.matrix); m.removeFromParent(); }); im.computeBoundingSphere(); K.group.add(im);
    if (k === 'live') { A.live = { im, list: L }; }
  }
}

// only the first share of a model's triangles throws a shadow: its large parts (big_first in the Blender script)
function shadowShare(m, share) { const g = m.geometry, n = Math.floor((g.index.count * share) / 3) * 3; m.onBeforeShadow = () => g.setDrawRange(0, n); m.onAfterShadow = () => g.setDrawRange(0, Infinity); return m; }
