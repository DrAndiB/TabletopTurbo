// World: Findel Freight (Gudde Rutsch!, Chrëschtdag Cup 4 of 4). A toy airport on Christmas night: Findel, where
// the freight comes in, under snow and runway lights. Toy lorries race on the taxiways: down the runway itself in the
// lane next to the one the freighters land on (one comes in over your shoulder every half minute, rolls out, turns
// off and taxis across the road to its hangar: wait for it or get there first), past the control tower, through
// de-icing fluid (slick) and a snow drift, over a loader's ramp, and along the west side behind a freighter that
// is running up its engines (the blast blows you towards the edge). Cones and parcels are there to be shoved.
import { tmTools, mod, cueOK } from './timemachine-kit.js';
import { xmasTools, LUX } from './xmas-kit.js';
import { loadProps } from '../props.js';
import { pour, joined } from '../liquids.js';

const TRACK = [
  [-124, 82], [-60, 82], [40, 82], [120, 82], [152, 64], [158, 28], [142, -4], [104, -14], [62, -8], [26, -24], [4, -56],
  [-22, -86], [-80, -96], [-134, -86], [-162, -54], [-158, -14], [-138, 14], [-152, 44], [-150, 70],
];
const W = 16, PI = Math.PI, TAU = PI * 2, START = 36;
const TB = { w: 372, d: 256 };
// the landing freighter: flies in from the west over the runway's north lane, touches down, rolls out, turns off
// north and taxis across the road into its hangar. A pure function of time.
const LAND = { period: 28, phase: 7, zLane: 58, x0: -110, x1: 64, rad: 30, xTaxi: 94, zEnd: -104, vApp: 70, vTaxi: 18, fly: 3, brakeD: 150 };
const LA = (LAND.vApp ** 2 - LAND.vTaxi ** 2) / (2 * LAND.brakeD), LT = (LAND.vApp - LAND.vTaxi) / LA;
// the freighters' engines on each side: [x, distance out from the centre line, height of the pylon's middle, pylon height]
const ENG = [[1.2, 8, 4.9, 1.2], [-2.4, 15, 5.2, 1.4]];
const SEG = [LAND.x1 - LAND.x0, (PI / 2) * LAND.rad, LAND.zLane - LAND.rad - LAND.zEnd];
const DTOT = SEG[0] + SEG[1] + SEG[2];
function landPose(t) {
  const u = mod(t - LAND.phase, LAND.period);
  if (u < LAND.fly) { const k = LAND.fly - u; return { x: LAND.x0 - LAND.vApp * k, z: LAND.zLane, y: 9 * k * k + 3 * k, a: 0, pitch: 0.1, d: -1, vis: true }; }
  const tg = u - LAND.fly, d = tg < LT ? LAND.vApp * tg - 0.5 * LA * tg * tg : LAND.brakeD + LAND.vTaxi * (tg - LT);
  if (d >= DTOT) return { x: LAND.xTaxi, z: LAND.zEnd, y: 0, a: -PI / 2, pitch: 0, d, vis: false };
  if (d < SEG[0]) return { x: LAND.x0 + d, z: LAND.zLane, y: 0, a: 0, pitch: Math.max(0, 0.08 - tg * 0.1), d, vis: true };
  if (d < SEG[0] + SEG[1]) { const f = (d - SEG[0]) / LAND.rad; return { x: LAND.x1 + Math.sin(f) * LAND.rad, z: LAND.zLane - LAND.rad + Math.cos(f) * LAND.rad, y: 0, a: -f, pitch: 0, d, vis: true }; }
  return { x: LAND.xTaxi, z: LAND.zLane - LAND.rad - (d - SEG[0] - SEG[1]), y: 0, a: -PI / 2, pitch: 0, d, vis: true };
}
// the freighter parked in the west, running up its engines now and then: the blast blows west across the road
const JET = { x: -74, z: -30, period: 13, warn: 2.2, on: 2.6, phase: 4, reach: 112, force: 46 };
const jetU = (t) => mod(t - JET.phase, JET.period);
const jetOn = (t) => jetU(t) < JET.on;

let A = null;

export default {
  id: 'findel',
  name: 'Findel Freight',
  blurb: 'Christmas night at the airport: race down the runway beside landing freighters, mind the jet blast.',
  vehicle: 'truck',
  seed: 1225,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -TB.w / 2, maxX: TB.w / 2, minZ: -TB.d / 2, maxZ: TB.d / 2 },
  fallOffEdges: true,
  floorY: -76,
  offCourse: 16,
  offroad: { kind: 'slow', margin: 1.5 },
  snow: true,
  skidColor: 0x101216,
  dustColor: 0xe8f0fa,
  wetColors: { oil: 0x6e4630 }, // tracks that wheels carry out of the de-icing fluid
  headlights: { intensity: 64, distance: 58, angle: 0.62, color: 0xfff4e0 },
  dust: {
    normal: { color: 0xe8f0fa, size: 0.7, life: 0.4, up: 1.6, grav: 6, alpha: 0.2, grow: 1.6, rate: 0.4 },
    slow: { color: 0xf4f8ff, size: 1.0, life: 0.55, up: 3, grav: 9, alpha: 0.7, grow: 2, rate: 1.6 },
    slick: { color: 0xffa860, size: 0.6, life: 0.45, up: 3, grav: 26, alpha: 0.7, grow: 1, rate: 1.6 },
  },
  lighting: {
    sunDir: [-0.4, 1, 0.5], sunColor: 0xb4c6ff, sunIntensity: 1.5,
    hemiSky: 0x56669a, hemiGround: 0x2a3040, hemiIntensity: 0.75,
    envIntensity: 0.35, exposure: 1.05, background: 0x070a14, shadowRadius: 2.6,
  },
  noGrid(track) { const a = track.nearest(LAND.xTaxi, -13).s, b = track.nearest(-160, JET.z).s; return [[a - 26, a + 12], [b - 30, b + 24]]; },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, wedge, table, startLine, edges, sAt } = TM;
    const X = xmasTools(TM);
    // objects from Blender (_dev/props/findel.py, xmas.py); without them the simple versions below
    const BL = K.simpleProps ? null : await loadProps('findel xmas', K.group);
    TM.use(BL);
    const put = (name, x, y, z, a = 0, scale = 1) => BL.place(name, x, y, z, { ry: -a, scale });
    const lights = [], gifts = []; // airfield lights { x, z, color }; presents, all drawn together
    A = { haz: [], land: null, jet: null, prevU: null, prevJ: null, beacons: [], snowJet: null, tower: null, sock: null };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true });
    const lit = K.std({ color: 0xffffff, roughness: 0.6, vertexColors: true, emissive: 0xffd9a0, emissiveIntensity: 0.4 });
    const lamp = (col, k = 2.2) => K.std({ color: col, emissive: col, emissiveIntensity: k, roughness: 0.4 });

    // ---------------- the ground: snow over the airfield, the runway, the apron, the taxiways ----------------
    table({ w: TB.w, d: TB.d, wood: [0x4a4a52, 0x2a2a30, 0x6a6a72], floorA: '#1a1e2a', floorB: '#141822' });
    {
      const sn = TX.mottledTextures(BL ? { size: 512, a: 0xe2eaf7, b: 0xcdd9ec, seed: 5, period: 6, speck: 0.03, bump: 1.6 } : { size: 512, a: 0xdfe8f6, b: 0xc2d0e6, seed: 5, period: 24, bump: 2.2 });
      for (const t of Object.values(sn)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; if (BL) t.repeat.set(3, 2); else t.repeat.set(7, 5); }
      if (BL) sn.normalMap.repeat.set(6, 4);
      K.mesh(new T.PlaneGeometry(TB.w - 2, TB.d - 2), K.std({ map: sn.map, normalMap: sn.normalMap, normalScale: new T.Vector2(0.8, 0.8), roughness: 0.95 }), 0, 0.02, 0, { rx: -PI / 2, cast: false });
      // the runway: 46 wide, the road is its southern lane, the freighters use the northern one
      const RW = { x0: -156, x1: 150, z0: 45, z1: 94 }, rw = RW.x1 - RW.x0, rd = RW.z1 - RW.z0, PX = BL ? 8 : 5;
      const c = TX.makeCanvas(Math.round(rw * PX), Math.round(rd * PX)), g = c.getContext('2d'), rr = K.rng(2);
      g.fillStyle = '#2a2e36'; g.fillRect(0, 0, c.width, c.height);
      for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(${rr() < 0.5 ? '255,255,255' : '0,0,0'},${0.02 + rr() * 0.05})`; g.fillRect(rr() * c.width, rr() * c.height, 2 + rr() * 5, 2 + rr() * 3); }
      const Xc = (x) => (x - RW.x0) * PX, Zc = (z) => (z - RW.z0) * PX;
      const joints = (h, w, d, s) => { h.strokeStyle = 'rgba(0,0,0,0.28)'; h.lineWidth = 1.5; for (let u = s; u < w; u += s) { h.beginPath(); h.moveTo(u, 0); h.lineTo(u, d); h.stroke(); } for (let v = s; v < d; v += s) { h.beginPath(); h.moveTo(0, v); h.lineTo(w, v); h.stroke(); } };
      const wear = (h, w, d, n) => { for (let i = 0; i < n; i++) { const R = 10 + rr() * 60, x = rr() * w, y = rr() * d, gr = h.createRadialGradient(x, y, 0, x, y, R); gr.addColorStop(0, `rgba(${rr() < 0.5 ? '140,150,165' : '0,0,0'},${0.05 + rr() * 0.07})`); gr.addColorStop(1, 'rgba(0,0,0,0)'); h.fillStyle = gr; h.fillRect(x - R, y - R, 2 * R, 2 * R); } };
      if (BL) { wear(g, c.width, c.height, 160); joints(g, c.width, c.height, PX * 12.25); }
      g.fillStyle = '#f2f2ee';
      g.fillRect(0, Zc(RW.z0 + 1), c.width, PX * 0.7); g.fillRect(0, Zc(RW.z1 - 1.2), c.width, PX * 0.7);
      for (let x = RW.x0 + 40; x < RW.x1 - 40; x += 22) g.fillRect(Xc(x), Zc(LAND.zLane) - PX * 0.5, PX * 12, PX);
      for (const xe of [RW.x0 + 5, RW.x1 - 17]) for (let i = 0; i < 6; i++) g.fillRect(Xc(xe), Zc(RW.z0 + 4 + i * 3.6), PX * 12, PX * 2);
      for (const x of [-70, -44]) for (const dz of [-6, 6]) g.fillRect(Xc(x), Zc(LAND.zLane + dz) - PX * 1.4, PX * 14, PX * 2.8);
      g.save(); g.translate(Xc(RW.x0 + 28), Zc(LAND.zLane)); g.rotate(PI / 2); g.font = `${PX * 13}px "Lilita One", sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('06', 0, 0); g.restore();
      g.save(); g.translate(Xc(RW.x1 - 28), Zc(LAND.zLane)); g.rotate(-PI / 2); g.font = `${PX * 13}px "Lilita One", sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('24', 0, 0); g.restore();
      if (BL) for (let i = 0; i < 90; i++) { const x = Xc(-104 + rr() * rr() * 120), y = Zc(LAND.zLane + (rr() < 0.5 ? -1 : 1) * 3.4 + (rr() - 0.5) * 1.6); g.fillStyle = `rgba(8,9,12,${0.10 + rr() * 0.16})`; g.beginPath(); g.ellipse(x, y, PX * (3 + rr() * 9), PX * (0.18 + rr() * 0.2), (rr() - 0.5) * 0.02, 0, TAU); g.fill(); } // rubber where they touch down
      // snow blown over the edges
      for (let i = 0; i < (BL ? 0 : 260); i++) { const e = rr() < 0.5, y = e ? rr() * rr() * 40 : c.height - rr() * rr() * 26; g.fillStyle = `rgba(232,240,250,${0.15 + rr() * 0.3})`; g.beginPath(); g.ellipse(rr() * c.width, y, 10 + rr() * 40, 3 + rr() * 8, 0, 0, TAU); g.fill(); }
      K.mesh(new T.PlaneGeometry(rw, rd), K.std({ map: TX.toTexture(c, { wrap: false }), roughness: 0.85 }), (RW.x0 + RW.x1) / 2, 0.04, (RW.z0 + RW.z1) / 2, { rx: -PI / 2, cast: false });
      // the turn-off and the taxiway to the hangar, the apron in front of it
      const tar = K.std({ color: 0x30343c, roughness: 0.9 });
      let way = tar, turn = tar, apron = null;
      if (BL) {
        // the taxiway with its yellow centre line and the lines to hold at before the road; the slabs of the apron
        const q = 6, a = TX.makeCanvas(26 * q, 150 * q), h = a.getContext('2d'), at = (z) => (z + 105) * q;
        h.fillStyle = '#30343c'; h.fillRect(0, 0, a.width, a.height); wear(h, a.width, a.height, 60); joints(h, a.width, a.height, 13 * q);
        h.fillStyle = '#e8b730'; h.fillRect(13 * q - 1.5, 0, 3, a.height); for (const x of [0.7, 1.4, 24.4, 25.1]) h.fillRect(x * q - 1, 0, 2, a.height);
        for (const [z, d] of [[3, 1], [-28, -1]]) for (let k = 0; k < 4; k++) for (let x = 2; x < 24; x += k < 2 ? 22 : 1.4) h.fillRect(x * q, at(z + d * k * 0.8), (k < 2 ? 22 : 0.8) * q, 2.2);
        way = K.std({ map: TX.toTexture(a, { wrap: false }), roughness: 0.9 });
        const b = TX.makeCanvas(120 * q, 56 * q), e = b.getContext('2d');
        e.fillStyle = '#50545c'; e.fillRect(0, 0, b.width, b.height); wear(e, b.width, b.height, 90); joints(e, b.width, b.height, 8 * q);
        e.fillStyle = '#e8b730'; e.fillRect(42 * q - 1.5, 0, 3, b.height); e.strokeStyle = 'rgba(214,40,50,0.85)'; e.lineWidth = 3; e.strokeRect(9 * q, 6 * q, 66 * q, 47 * q);
        apron = K.std({ map: TX.toTexture(b, { wrap: false }), roughness: 0.9 });
        // the turn-off: a quarter of a circle, so only that quarter of the ring is painted
        const R = LAND.rad + 13, o = TX.makeCanvas(R * q), u = o.getContext('2d'), arc = (d, w) => { u.lineWidth = w; u.beginPath(); u.arc(0, o.height, d * q, -PI / 2, 0); u.stroke(); };
        u.fillStyle = '#30343c'; u.fillRect(0, 0, o.width, o.height); wear(u, o.width, o.height, 24); u.strokeStyle = '#e8b730'; arc(LAND.rad, 3); for (const d of [0.7, 1.4]) { arc(R - d, 2); arc(R - 26 + d, 2); }
        const ot = TX.toTexture(o, { wrap: false }); ot.repeat.set(2, 2); ot.offset.set(-1, -1);
        turn = K.std({ map: ot, roughness: 0.9 });
      }
      K.mesh(new T.PlaneGeometry(26, 150), way, LAND.xTaxi, 0.035, -30, { rx: -PI / 2, cast: false });
      K.mesh(new T.RingGeometry(LAND.rad - 13, LAND.rad + 13, 32, 1, 0, PI / 2), turn, LAND.x1, 0.035, LAND.zLane - LAND.rad, { rx: -PI / 2, rz: -PI / 2, cast: false });
      K.mesh(new T.PlaneGeometry(120, 56), apron || K.std({ color: 0x4a4e56, roughness: 0.9 }), 112, 0.03, -92, { rx: -PI / 2, cast: false });
      if (BL) { // snow blown over the edges of all the tarmac
        const box = (x, z, [x0, x1, z0, z1]) => Math.min(x - x0, x1 - x, z - z0, z1 - z), ss1 = (d) => { const t = Math.min(1, Math.max(0, d / 9)); return 1 - t * t * (3 - 2 * t); };
        X.dusting(K, [RW.x0, 174, -121, RW.z1], { y: 0.062, amount: 0.95, scale: 0.09, px: 4, cover: (x, z) => {
          const tr = track.distTo(x, z); if (tr.dist < track.w[tr.i] / 2 + 0.8) return 0;
          const cx = x - LAND.x1, cz = z - LAND.zLane + LAND.rad, q = Math.hypot(cx, cz);
          const d = Math.max(box(x, z, [RW.x0, RW.x1, RW.z0, RW.z1]), box(x, z, [81, 107, -105, 45]), box(x, z, [52, 172, -120, -64]), cx > 0 && cz > 0 ? Math.min(q - LAND.rad + 13, LAND.rad + 13 - q) : -1);
          return d < 0 ? 0 : 0.10 + 0.90 * ss1(d);
        } });
        // and the banks the snowplough has pushed up along them
        const bank = [], rb = K.rng(63), row = (x0, z0, x1, z1) => { const L = Math.hypot(x1 - x0, z1 - z0); for (let d = 0; d < L; d += 3.2 + rb() * 3) { const f = d / L, s = 1.6 + rb() * 1.6, o = { x: x0 + (x1 - x0) * f + rb() - 0.5, y: 0, z: z0 + (z1 - z0) * f + rb() - 0.5, ry: z0 === z1 ? (rb() - 0.5) * 0.4 : PI / 2 + (rb() - 0.5) * 0.4, s, sx: 1.7, sy: 0.24 + rb() * 0.1 }; if (K.offRoad(o.x, o.z, 2.6)) bank.push(o); } };
        row(RW.x0, RW.z1 + 0.9, RW.x1, RW.z1 + 0.9); row(RW.x0, RW.z0 - 3.2, 58, RW.z0 - 3.2); row(112, RW.z0 - 3.2, RW.x1, RW.z0 - 3.2); row(RW.x0 - 3.4, RW.z0, RW.x0 - 3.4, RW.z1); row(RW.x1 + 0.6, RW.z0, RW.x1 + 0.6, RW.z1);
        for (const x of [80, 108.2]) { row(x, -62, x, -27); row(x, 1, x, 26); }
        A.bank = bank;
      }
      // the taxiways the lorries race on: asphalt with yellow edge lines
      const as = TX.mottledTextures({ size: 256, a: 0x363a44, b: 0x2a2e36, seed: 7, period: 7, bump: 1.4 });
      for (const t of Object.values(as)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(1.5, 1); }
      K.ribbon({ mat: K.std({ map: as.map, normalMap: as.normalMap, normalScale: new T.Vector2(0.4, 0.4), roughness: 0.85 }), y: 0.07, vScale: 12 });
      const yl = K.std({ color: 0xf2c23a, roughness: 0.6 });
      for (const sd of [-1, 1]) K.ribbon({ mat: yl, width: 0.45, y: 0.085, vScale: 8, offset: sd * (W / 2 - 0.9) });
      startLine(START, 0.1, '#14161c', '#f2f2ee');
      // blue taxiway lights along both edges, white ones along the runway
      edges(new T.SphereGeometry(0.42, 8, 6), lamp(0x3a8aff, 2.6), 9, 1.3, (p) => { if (BL) { lights.push({ x: p.x, z: p.z, color: 0x3a8aff }); return null; } return { x: p.x, y: 0.5, z: p.z, color: 0xffffff }; }, { cast: false });
      const rl = [];
      for (let x = RW.x0 + 6; x <= RW.x1 - 6; x += 12) rl.push({ x, y: 0.5, z: RW.z0 - 1.2 }, { x, y: 0.5, z: LAND.zLane + 8 });
      if (BL) lights.push(...rl.filter((q) => K.offRoad(q.x, q.z, 1)).map((q) => ({ ...q, color: 0xfff0c0 })));
      else K.instances(new T.SphereGeometry(0.5, 8, 6), lamp(0xfff2c8, 2.8), rl.filter((q) => K.offRoad(q.x, q.z, 1)), { cast: false });
      const ends = [];
      for (let i = 0; i < 6; i++) { ends.push({ x: RW.x0 - 2, y: 0.5, z: RW.z0 + 3 + i * 4, color: 0x38ff6a }); ends.push({ x: RW.x1 + 2, y: 0.5, z: RW.z0 + 3 + i * 4, color: 0xff3a2a }); }
      if (BL) {
        lights.push(...ends.filter((q) => K.offRoad(q.x, q.z, 1)));
        BL.many('fieldlight', lights.map((q) => ({ ...q, y: 0 })), { cast: false, cell: 0 });
        // the light they throw on the snow and the tarmac
        const hc = TX.makeCanvas(64), hg = hc.getContext('2d'), gr = hg.createRadialGradient(32, 32, 0, 32, 32, 32);
        for (const [o, v] of [[0, 1], [0.12, 0.62], [0.3, 0.28], [0.55, 0.09], [0.8, 0.02], [1, 0]]) gr.addColorStop(o, `rgba(255,255,255,${v})`); hg.fillStyle = gr; hg.fillRect(0, 0, 64, 64);
        A.puff = TX.toTexture(hc, { wrap: false });
        const halo = K.instances(new T.PlaneGeometry(9, 9).rotateX(-PI / 2), new T.MeshBasicMaterial({ map: A.puff, transparent: true, opacity: 0.55, depthWrite: false, blending: T.AdditiveBlending }), lights.map((q) => ({ x: q.x, y: 0.11, z: q.z, color: q.color })), { colors: true, cast: false });
        halo.renderOrder = 2;
      } else K.instances(new T.SphereGeometry(0.55, 8, 6), K.std({ color: 0xffffff, emissive: 0xffffff, emissiveIntensity: 1.6, roughness: 0.4 }), ends.filter((q) => K.offRoad(q.x, q.z, 1)), { colors: true, cast: false });
    }

    // a toy jumbo freighter: white with the red, white and blue of the flag along its side, the hump over the nose,
    // swept wings that taper to the tips, four engines on pylons ahead of them. Nose towards +x.
    // a flat plate cut to an outline [[a, b], ...], `t` thick (centred), its edges eased
    const plate = (pts, t) => {
      const sh = new T.Shape(pts.map(([a, b]) => new T.Vector2(a, b)));
      const g = new T.ExtrudeGeometry(sh, { depth: t - 0.2, bevelEnabled: true, bevelThickness: 0.1, bevelSize: 0.1, bevelSegments: 1 });
      return g.translate(0, 0, -(t - 0.2) / 2);
    };
    // a wing: outline as [x, distance out from the centre line], lying flat, for the side sd
    const wing = (pts, t, sd) => plate(pts.map(([x, o]) => [x, sd * o]), t).rotateX(PI / 2);
    const WING = [[4.5, 2.6], [-8.5, 23], [-11.5, 23], [-6.5, 9.5], [-6.5, 2.6]], STAB = [[-12.5, 1.5], [-18.6, 9.5], [-20.6, 9.5], [-19, 1.5]];
    const FIN = [[-10.5, 8.2], [-18.5, 18.8], [-21.5, 18.8], [-19.6, 8.2]];
    const freighter = (tail = LUX.red) => {
      const parts = [P(G.cap(3.5, 34, 14), 0xf4f6fa, 0, 6.2, 0, { rz: PI / 2 }),
        P(G.cap(2.7, 9, 14), 0xf4f6fa, 9, 8.3, 0, { rz: PI / 2, sz: 0.88 }), P(new T.SphereGeometry(2.76, 14, 3, PI - 1.15, 2.3, 0.95, 0.42), 0x2a3140, 13.5, 8.3, 0, { sz: 0.88 }),
        P(G.box(30, 0.5, 0.2), LUX.red, 0, 6.9, 3.42), P(G.box(30, 0.5, 0.2), LUX.blue, 0, 5.9, 3.42), P(G.box(30, 0.5, 0.2), LUX.red, 0, 6.9, -3.42), P(G.box(30, 0.5, 0.2), LUX.blue, 0, 5.9, -3.42),
        P(plate(FIN, 0.7), tail),
        P(G.box(1.2, 1.6, 1.2), 0x1d1d1d, 12, 2, 0), P(G.cyl(0.9, 0.9, 1, 10), 0x1d1d1d, 12, 0.9, 0, { rx: PI / 2 })];
      for (const sd of [-1, 1]) {
        parts.push(P(wing(WING, 0.7, sd), 0xe4e8ee, 0, 4.7, 0, { rx: -sd * 0.07 }), P(wing(STAB, 0.5, sd), 0xe4e8ee, 0, 7.4, 0, { rx: -sd * 0.1 }));
        for (const [dx, dz, py, ph] of ENG) parts.push(P(G.cyl(1.15, 1.4, 5, 12), 0xc8ccd4, dx, 3.6, sd * dz, { rz: PI / 2 }), P(G.cyl(1.1, 1.1, 0.3, 12), 0x1d1d1d, dx + 2.5, 3.6, sd * dz, { rz: PI / 2 }),
          P(G.cyl(0.55, 0.85, 1.2, 10), 0x8a8f99, dx - 3, 3.6, sd * dz, { rz: PI / 2 }), P(G.box(3.4, ph, 0.5), 0xc8ccd4, dx - 1.3, py, sd * dz));
        parts.push(P(G.box(1.4, 2.2, 1.2), 0x1d1d1d, -3, 2.2, sd * 3.4), P(G.cyl(1, 1, 1.6, 10), 0x1d1d1d, -3, 1, sd * 3.6, { rx: PI / 2 }));
      }
      return parts;
    };

    // ---------------- the freighter that lands, and its hangar ----------------
    {
      const jumbo = (tail) => X.as([], (B) => B.one('freighter', tail)), m = toy(BL ? jumbo(LUX.red) : freighter(), paint);
      m.rotation.order = 'YZX';
      const sh = K.contact(0, 0, 24, 14, 0.4);
      const bcn = new T.Mesh(new T.SphereGeometry(0.6, 8, 6), lamp(0xff2a1a, 0)); bcn.position.set(0, 10.2, 0); m.add(bcn);
      if (!BL) for (const sd of [-1, 1]) { const l = new T.Mesh(new T.SphereGeometry(0.55, 8, 6), lamp(0xfff6e0, 3)); l.position.set(2.5, 5.05, sd * 6); m.add(l); }
      if (BL) { bcn.position.y = 10.05; bcn.scale.setScalar(0.6); }
      A.land = { m, sh, bcn };
      K.mover({ type: 'box', hw: 21, hd: 3.5, h: 9 }, (t) => { const p = landPose(t); return p.vis && p.y < 2 ? { x: p.x, z: p.z, angle: p.a } : { x: 9999, z: 9999, angle: 0 }; });
      // the hangar: open to the south, the freighter rolls in under its roof
      const hx = LAND.xTaxi, hz = -106, hw = 62, hd = 40, hh = 24;
      if (BL) {
        put('hangar', hx, 0, hz);
        const glow = K.mesh(new T.PlaneGeometry(76, 60), new T.MeshBasicMaterial({ map: A.puff, color: 0xffc070, transparent: true, opacity: 0.34, depthWrite: false, blending: T.AdditiveBlending }), hx, 0.12, hz + 16, { rx: -PI / 2, cast: false }); // lamplight falling out onto the apron
        glow.renderOrder = 2;
      } else toy([P(G.box(hw, hh, 1.2), 0x6a7280, 0, hh / 2, -hd / 2), P(G.box(1.2, hh, hd), 0x6a7280, -hw / 2, hh / 2, 0), P(G.box(1.2, hh, hd), 0x6a7280, hw / 2, hh / 2, 0),
        P(G.box(hw + 3, 1, hd + 3), 0xdfe8f6, 0, hh + 0.5, 0), P(G.box(hw + 1.2, 4, 1.4), LUX.red, 0, hh - 2, hd / 2), P(G.box(hw * 0.5, 2.6, 0.4), 0xfff2c8, 0, hh - 2, hd / 2 + 0.75)], lit, hx, 0, hz);
      K.box(hx, hz - hd / 2, hw / 2, 1, 0, hh); K.box(hx - hw / 2, hz, 1, hd / 2, 0, hh); K.box(hx + hw / 2, hz, 1, hd / 2, 0, hh);
      const cross = { d: SEG[0] + SEG[1] + (LAND.zLane - LAND.rad + 13), half: 22 + W / 2 + 5 };
      const dAt = (t) => landPose(t).d;
      const busy = (t) => Math.abs(dAt(t) - cross.d) < cross.half;
      const s = sAt(LAND.xTaxi, -13);
      A.haz.push({ s, lo: -W / 2, hi: W / 2, warn: 'Aircraft crossing', busy });
      A.cross = { s, busy };
      // stop lights at the crossing
      A.stop = [];
      const posts = [];
      for (const sd of [-1, 1]) { const q = track.place(s - 15, sd * (W / 2 + 2)), a = track.at(s - 15).angle + PI; if (BL) posts.push({ x: q.x, z: q.z, ry: -a }); else toy([P(G.cyl(0.3, 0.4, 5, 6), 0xf2c23a, 0, 2.5, 0), P(G.box(1.6, 1.6, 1), 0x1d1d1d, 0, 5.4, 0)], paint, q.x, 0, q.z); A.stop.push(K.mesh(BL ? TM.geoOf([-0.66, 0.66].flatMap((z) => [new T.SphereGeometry(0.42, 12, 8).translate(0.34, 0.92, z), new T.SphereGeometry(0.34, 12, 6).translate(-0.1, 1.5, z)])) : new T.SphereGeometry(0.6, 8, 6), lamp(0xff2a1a, 0), q.x, BL ? 0 : 5.4, q.z, { cast: false })); if (BL) A.stop.at(-1).rotation.y = -a; K.circle(q.x, q.z, 0.6, 6); }
      if (BL) {
        BL.many('stoplight', posts, { cell: 0, cast: false });
        A.alarm = K.mesh(TM.geoOf(posts.map((q) => new T.PlaneGeometry(13, 13).rotateX(-PI / 2).translate(q.x + 1.6 * Math.cos(q.ry), 0.125, q.z - 1.6 * Math.sin(q.ry)))), new T.MeshBasicMaterial({ map: A.puff, color: 0xff2a14, transparent: true, opacity: 0, depthWrite: false }), 0, 0, 0, { cast: false }); // their red light on the ground
        A.alarm.renderOrder = 2; A.alarm.visible = false;
      }
    }

    // ---------------- the freighter in the west being loaded, engines running up: the blast crosses the road ----------------
    {
      const { x, z } = JET;
      toy(BL ? X.as([], (B) => B.one('freighter', 0x1f8a5b)) : freighter(0x1f8a5b), paint, x, 0, z, 0);
      K.box(x, z, 21, 3.6, 0, 9); K.contact(x, z, 26, 16, 0.45);
      for (const sd of [-1, 1]) K.box(x - 4, z + sd * 13, 4.5, 10, 0, 4.2);
      const glow = [];
      let flame = null;
      if (BL) { // hot gas behind the four engines
        const parts = [], hot = new T.Color(1.0, 0.42, 0.10), blue = new T.Color(0.25, 0.35, 1.0), cc = new T.Color();
        for (const sd of [-1, 1]) for (const [dx, dz] of ENG) {
          const q = new T.LatheGeometry([[0.95, 0], [1.05, 0.8], [0.85, 2.6], [0.45, 5.0], [0.05, 7.5]].map(([a, b]) => new T.Vector2(a, b)), 14).rotateZ(PI / 2).translate(x + dx - 2.4, 3.6, z + sd * dz), n = q.attributes.position.count, col = new Float32Array(n * 3);
          for (let i = 0; i < n; i++) { const f = Math.min(1, (x + dx - 2.4 - q.attributes.position.getX(i)) / 7.5); cc.copy(blue).lerp(hot, Math.min(1, f * 4)).multiplyScalar((1 - f) ** 1.4); cc.toArray(col, i * 3); }
          q.setAttribute('color', new T.BufferAttribute(col, 3)); parts.push(q);
        }
        flame = K.mesh(TM.geoOf(parts), new T.MeshBasicMaterial({ vertexColors: true, transparent: true, opacity: 0, depthWrite: false, blending: T.AdditiveBlending, side: T.DoubleSide }), 0, 0, 0, { cast: false });
        flame.renderOrder = 3;
      } else for (const sd of [-1, 1]) for (const [dx, dz] of ENG) glow.push(K.mesh(new T.SphereGeometry(1.05, 10, 8), lamp(0xffa040, 0), x + dx - 2.8, 3.6, z + sd * dz, { cast: false }));
      const s = sAt(-160, z);
      A.jet = { glow, flame, s, x: x - 22, z };
      A.haz.push({ s, lo: -W / 2, hi: W / 2, warn: 'Jet blast', busy: (t) => jetOn(t), warnBusy: (t) => jetOn(t) || jetU(t) > JET.period - 1.4 });
      // where the blast goes: the snow is scoured off in streaks all the way to the road and beyond
      const streak = TM.flat(x - 22 - JET.reach / 2, z, JET.reach, 44, (g, w, h) => {
        g.clearRect(0, 0, w, h);
        const rr = K.rng(21), band = g.createLinearGradient(0, 0, 0, h);
        band.addColorStop(0, 'rgba(70,86,120,0)'); band.addColorStop(0.5, 'rgba(70,86,120,0.3)'); band.addColorStop(1, 'rgba(70,86,120,0)');
        g.fillStyle = band; g.fillRect(0, 0, w, h);
        for (let i = 0; i < 110; i++) { const y = h / 2 + (rr() - 0.5) * (rr() - 0.5) * h * 1.7, x0 = rr() * w, len = w * (0.15 + rr() * 0.3), th = 2 + rr() * 5; g.fillStyle = `rgba(${rr() < 0.4 ? '250,252,255' : '56,70,104'},${0.25 + rr() * 0.4})`; for (const o of [0, -w]) { g.beginPath(); g.ellipse(x0 + o + len / 2, y, len / 2, th / 2, 0, 0, TAU); g.fill(); } }
      }, { y: 0.045, px: 512 });
      streak.material.transparent = true; streak.material.depthWrite = false; streak.material.map.wrapS = T.RepeatWrapping;
      A.streak = streak;
      // snow the blast picks up
      const fl = [];
      for (let i = 0; i < 70; i++) fl.push({ x: 0, y: -5, z: 0, s: r.range(0.5, 1.2) });
      A.snowJet = K.instances(BL ? new T.PlaneGeometry(4.2, 3).rotateX(-PI / 2) : new T.SphereGeometry(0.5, 6, 4), BL ? new T.MeshBasicMaterial({ map: A.puff, color: 0xdfe9fb, transparent: true, opacity: 0.5, depthWrite: false }) : K.std({ color: 0xc4d4f2, roughness: 1, transparent: true, opacity: 0.85 }), fl, { cast: false });
      if (BL) A.snowJet.renderOrder = 4;
      A.snowSeed = fl.map(() => [r(), r(), r()]);
      // the loader with its platform up at the cargo door, pallets of presents, a tug with a train of carts
      if (BL) { put('loader', x + 6.4, 0, z + 9, PI / 2).castShadow = false; /* (it stands in the shadow of the freighter) */ gifts.push({ x: x + 6.4, y: 5.48, z: z + 8.2, ry: 0.06, w: 3.6, h: 3, d: 4, color: 0xc8283a }); }
      else toy([P(G.box(10, 1.2, 6), 0xf2c23a, 0, 1.4, 0), P(G.box(9, 0.6, 5.6), 0x8a8e96, 0, 5.2, 0), P(G.box(0.5, 4, 0.5), 0x1d1d1d, -3, 3.2, 2, { rz: 0.6 }), P(G.box(0.5, 4, 0.5), 0x1d1d1d, 3, 3.2, 2, { rz: -0.6 }), ...X.present(4, 3, 4, 0xc8283a).map((q) => q.translate(0, 5.5, 0))], paint, x + 6, 0, z + 9, PI / 2);
      K.box(x + 6, z + 9, 3.2, 5.2, 0, 7);
      const cols = [0xc8283a, 0x1f8a5b, 0x2f6fe0, 0xf2c23a, 0xf7f2ea];
      let i = 0;
      for (const [dx, dz, w, h] of [[20, 20, 7, 6], [30, 22, 6, 5], [24, 30, 8, 5], [-6, 28, 6, 6], [38, 30, 5, 4], [12, 34, 6, 4]]) {
        if (!X.clear(K, x + dx, z + dz, w * 0.75)) continue;
        const a = r.range(-0.4, 0.4), rib = i % 2 ? 0xe8b93a : 0xf7f2ea;
        if (BL) gifts.push({ x: x + dx, y: 0, z: z + dz, ry: -a, w, h, d: w, color: cols[i % 5], ribbon: i % 5 === 4 ? 0xc8283a : rib });
        else toy(X.present(w, h, w, cols[i % 5], rib), paint, x + dx, 0, z + dz, a);
        K.box(x + dx, z + dz, w / 2, w / 2, 0, h, { mat: 'wood' }); K.contact(x + dx, z + dz, w * 0.75, w * 0.75, 0.4); i++;
      }
      const tug = [P(G.rbox(5, 2, 3.4, 0.4), 0xf2c23a, 0, 1.6, 0), P(G.box(2, 1.4, 3), 0x2a3140, -0.8, 3.2, 0)];
      for (let k = 1; k <= 3; k++) tug.push(P(G.box(4.4, 0.5, 3.2), 0x8a8e96, -k * 5.4, 1.1, 0), ...X.present(3, 2.2, 2.6, cols[k], 0xe8b93a).map((q) => q.translate(-k * 5.4, 1.3, 0)));
      if (X.clear(K, x + 4, z + 48, 12)) {
        if (BL) {
          const at = (d) => [x + 12 + Math.cos(0.25) * d, z + 48 + Math.sin(0.25) * d], carts = [1, 2, 3].map((k) => { const [cx, cz] = at(-k * 5.4); return { x: cx, z: cz, ry: -0.25, k }; });
          put('tug', x + 12, 0, z + 48, 0.25); BL.many('dolly', carts, { cell: 0, cast: false }); // (the presents on them cast the shadow)
          for (const { x: cx, z: cz, ry, k } of carts) gifts.push({ x: cx, y: 1.27, z: cz, ry: ry + [0.05, -0.08, 0.1][k - 1], w: [3, 2.6, 3.2][k - 1], h: [2.2, 2.7, 1.9][k - 1], d: 2.5, color: cols[k], ribbon: 0xe8b93a });
        } else toy(tug, paint, x + 12, 0, z + 48, 0.25);
        K.box(x + 4, z + 47, 11, 2.2, 0.25, 4);
      }
    }

    // ---------------- the tower with its turning beacon, the name on the snow, a windsock, radar ----------------
    {
      const tx = 30, tz = 22;
      if (BL) {
        put('tower', tx, 0, tz, 0.35);
        K.mesh(new T.LatheGeometry([[6.62, 28.2], [7.38, 32.75]].map(([a, b]) => new T.Vector2(a, b)), 12), K.glass(0xbfe2f4, 0.16), tx, 0, tz, { cast: false }).rotation.y = -0.35;
      } else toy([P(G.cyl(3.4, 4.4, 26, 12), 0xdfe4ec, 0, 13, 0), P(G.cyl(7, 5, 3, 12), 0x8a8e96, 0, 27, 0), P(G.cyl(7.4, 6.6, 4.4, 12), 0x8ad0ff, 0, 30.6, 0), P(G.cyl(7.8, 7.8, 0.8, 12), 0xdfe4ec, 0, 33.2, 0), P(G.cyl(0.25, 0.25, 6, 6), 0x1d1d1d, 2, 36.5, 0)], K.std({ color: 0xffffff, roughness: 0.5, vertexColors: true, emissive: 0x7ab8ff, emissiveIntensity: 0.25 }), tx, 0, tz);
      if (BL) { // the turning light: white one way, green the other, each with its beam in the frosty air
        const g = new T.Group(), parts = [];
        for (const [sd, c0] of [[1, new T.Color(1.0, 0.92, 0.70)], [-1, new T.Color(0.25, 1.0, 0.45)]]) {
          const q = new T.ConeGeometry(5, 44, 24, 8, true).rotateZ(sd * PI / 2).translate(sd * 23.4, 0, 0), n = q.attributes.position.count, col = new Float32Array(n * 3);
          for (let i = 0; i < n; i++) c0.clone().multiplyScalar(Math.max(0, 1 - (Math.abs(q.attributes.position.getX(i)) - 1.4) / 44) ** 2.2).toArray(col, i * 3);
          q.setAttribute('color', new T.BufferAttribute(col, 3)); parts.push(q);
        }
        const rays = new T.Mesh(TM.geoOf(parts), new T.MeshBasicMaterial({ vertexColors: true, transparent: true, opacity: 0.12, depthWrite: false, blending: T.AdditiveBlending, side: T.DoubleSide }));
        rays.renderOrder = 4; rays.castShadow = false;
        g.add(BL.mesh('beacon'), rays); g.children[0].castShadow = false; g.position.set(tx, 34.85, tz); K.group.add(g); A.tower = g;
      } else A.tower = K.mesh(new T.BoxGeometry(5, 1, 1), lamp(0x8affb0, 3), tx, 34.6, tz, { cast: false });
      K.circle(tx, tz, 4.8, 36, { mat: 'stone' }); K.contact(tx, tz, 9, 9, 0.45);
      TM.flat(-30, 26, 78, 15, (g, w, h) => {
        g.clearRect(0, 0, w, h); g.fillStyle = '#1c2a4a'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.9)}px "Lilita One", sans-serif`;
        if (BL) { // dug out of the snow: a bright rim thrown up round the letters, shadow inside along the edge the moon comes from
          const say = (dx = 0, dy = 0) => g.fillText('FINDEL', w / 2 + dx, h * 0.55 + dy, w * 0.94), u = h / 100;
          g.lineJoin = 'round'; g.strokeStyle = 'rgba(250,252,255,0.95)'; g.lineWidth = 7 * u; g.strokeText('FINDEL', w / 2, h * 0.55, w * 0.94);
          g.fillStyle = '#16233f'; say(); g.globalCompositeOperation = 'source-atop'; g.save(); g.beginPath(); g.fillStyle = '#2b4272'; g.filter = `blur(${1.2 * u}px)`; say(2.6 * u, 3.2 * u); g.restore(); g.globalCompositeOperation = 'source-over';
        } else g.fillText('FINDEL', w / 2, h * 0.55, w * 0.96);
      }, { y: 0.05, px: BL ? 1024 : 512 }).material.transparent = true;
      const wx = 132, wz = 36;
      if (X.clear(K, wx, wz, 3)) { if (BL) { put('windpole', wx, 0, wz).castShadow = false; A.sock = put('sock', wx, 10.4, wz, 0.4); A.sock.material = BL.thin; BL.thin.wear(A.sock.geometry); } else toy([P(G.cyl(0.25, 0.3, 11, 6), 0xf2f2ee, 0, 5.5, 0), P(G.cone(1.3, 6, 10), 0xff7a2a, 3, 10.4, 0, { rz: PI / 2 }), P(G.cyl(1.32, 1.1, 1.2, 10), 0xf2f2ee, 2, 10.4, 0, { rz: PI / 2 })], paint, wx, 0, wz, 0.4); K.circle(wx, wz, 0.5, 11); }
      const rx = -100, rz = 40;
      if (X.clear(K, rx, rz, 5)) { toy([P(G.cyl(2, 3, 9, 8), 0xc8283a, 0, 4.5, 0), P(G.cyl(2, 3, 3, 8), 0xf2f2ee, 0, 4.5, 0)], paint, rx, 0, rz - (BL ? 1 : 0), 0, { model: 'radarbase' }); A.radar = BL ? BL.place('radardish', rx, 4.0, rz - 1, { scale: 0.49, mat: BL.thin }) : K.mesh(new T.BoxGeometry(9, 2.6, 0.5), K.metal(0xd8dee6, 0.4), rx, 10.6, rz); if (BL) A.radar.castShadow = false; K.circle(rx, rz, 3, 10); K.contact(rx, rz, 5, 5, 0.4); }
      // freight containers stacked on the apron, a fuel bowser, lit firs for the season
      const cols = [0x2f6fe0, 0xc8283a, 0x1f8a5b, 0xf2c23a, 0x8a8e96, 0xe86a2a];
      let n = 0;
      const boxes = [], caps = [];
      for (const [x, z, a, st] of [[150, -70, 0, 2], [164, -90, PI / 2, 1], [140, -112, 0, 2], [50, -112, 0, 1], [44, -84, PI / 2, 2], [160, -40, 0.1, 1], [-170, 112, 0.2, 2], [170, 112, -0.1, 1], [-172, -116, 0, 1]]) {
        if (!X.clear(K, x, z, 9.5)) continue;
        const parts = [];
        if (BL) { for (let k = 0; k < st; k++) boxes.push({ x: x + k * Math.cos(a), y: 0.02 + k * 6.42, z: z + k * Math.sin(a), ry: -a + (n % 2) * PI, color: cols[(n + k) % 6] }); caps.push({ ...boxes.at(-1), color: undefined }); }
        else for (let k = 0; k < st; k++) parts.push(P(G.box(16, 6.4, 6.4), cols[(n + k) % 6], k ? 1 : 0, 3.3 + k * 6.5, 0), P(G.box(16.1, 0.3, 6.5), 0x1d1d1d, k ? 1 : 0, 0.15 + k * 6.5, 0));
        if (!BL) toy(parts, matte, x, 0, z, a);
        K.box(x, z, 8, 3.2, a, 6.5 * st); K.contact(x, z, 10, 5, 0.4, a); n++;
      }
      if (BL) { BL.many('container', boxes, { cell: 200, plain: true }); BL.many('boxsnow', caps, { cell: 200, cast: false });         const boxed = (o, k = 1) => ({ x: o.x, y: o.y, z: o.z, ry: o.ry, sx: o.w / 5, sy: o.h / 4, sz: o.d / 5, color: k ? o.color : o.ribbon ?? 0xe8b93a }); // (like X.presents, but all in one part of the table)
        BL.many('gift', gifts.map((o) => boxed(o)), { cell: 0 }); BL.many('ribbon', gifts.map((o) => boxed(o, 0)), { cell: 0, cast: false });
        BL.many('bow', gifts.map((o) => ({ x: o.x, y: o.y + o.h, z: o.z, ry: o.ry + 0.3, s: Math.min(o.w, o.d) / 5, color: o.ribbon ?? 0xe8b93a })), { cell: 0, cast: false, mat: BL.thin });
      }
      A.firs = []; const trees = [];
      for (const [x, z, h] of [[70, 40, 16], [-20, -4, 14], [-110, 112, 12], [100, 112, 12], [-176, 20, 10], [176, -10, 10]]) if (X.clear(K, x, z, h * 0.36)) {
        if (BL && x === 70) put('taxisign', x, 0, z).castShadow = false; // (a wing sweeps over this spot when the freighter turns off, so no tree)
        else {
          if (BL) trees.push({ x, z, s: h / 18, ry: x }); else toy(X.fir(h), matte, x, 0, z);
          A.firs.push(X.firLights(K, x, z, h, 40)); if (BL) A.firs.at(-1).star.removeFromParent();
        }
        K.circle(x, z, h * 0.08, h, { mat: 'wood' }); K.contact(x, z, BL && x === 70 ? 2.6 : h * 0.4, BL && x === 70 ? 1.4 : h * 0.4, 0.35);
      }
      if (BL) { BL.many('fir', trees, { cell: 120, mat: BL.thin }); BL.many('star', trees.map((o) => ({ ...o, y: o.s * 19.26 })), { cell: 120, cast: false }); }
      A.lie = []; // the models draw this snow themselves, in one go with the banks and the drift (see below)
      X.snowfall(K, [-182, 182, -124, 124], { flakes: 80, heaps: 150, margin: 3.5, swept: (x, z) => A.lie.push([x, z]) > 0, ok: (x, z) => !(z > 42 && z < 94 && x > -160 && x < 154) && !(x > 50 && z < -60) && Math.abs(x - LAND.xTaxi) > 16 });
    }

    // ---------------- de-icing fluid (slick), a snow drift across half the road, the loader ramp ----------------
    for (const [x, z, lat, rad, ang] of [[150, 50, -2.5, 5.4, 1.2], [-110, -92, 2.5, 5.2, 0.1], [44, -14, 3, 4.6, 0.3]]) {
      const p = track.place(sAt(x, z), lat);
      const sp = K.spill(p.x, p.z, rad, K.liquid(0xff8a3a, { roughness: 0.06, transparent: true, opacity: 0.7 }), { lump: 0.5, stretch: 1.6, angle: ang, thick: 0.08, y: 0.1 });
      K.surface('slick', { poly: sp.poly, liquid: 'oil' });
      if (BL) { sp.mesh.removeFromParent(); pour(K, [{ poly: joined([sp.poly], p.x, p.z, 90, 0), x: p.x, z: p.z, y: 0.09, h: 0.3, near: true }], 'oil', { look: 'egg', color: 0xffa878, envMapIntensity: 0.7 }); }
    }
    {
      const p = track.place(sAt(-146, 30), -4);
      const sp = K.spill(p.x, p.z, 5, K.std({ color: 0xf4f8ff, roughness: 0.95 }), { lump: 0.6, stretch: 1.5, angle: 0.8, thick: 0.5, y: 0.5 });
      K.surface('slow', { poly: sp.poly });
      if (BL) { // the drift: soft snow with lumps along its edge
        const at = K.group.children.length - 1; sp.mesh.removeFromParent();
        pour(K, [{ poly: joined([sp.poly], p.x, p.z, 90, 0), x: p.x, z: p.z, y: 0.08, h: 0.7, near: true }], 'glue', { color: 0xffffff, roughness: 0.95, clearcoat: 0.01, clearcoatRoughness: 1, envMapIntensity: 1.1 });
        K.group.children[at].removeFromParent(); // (snow leaves no wet edge)
        const n = sp.poly.length, lumps = [];
        for (let i = 0; i < 15; i++) { const [ex, ez] = sp.poly[Math.floor((i / 15) * n)], f = [1.0, 0.52, 1.16][i % 3]; lumps.push({ x: p.x + (ex - p.x) * f, y: f > 1 ? 0.05 : 0.3, z: p.z + (ez - p.z) * f, s: [1.7, 3.4, 0.6][i % 3], sy: [0.36, 0.17, 0.5][i % 3], ry: i * 1.9 }); }
        lumps.push(...A.bank.filter((o) => X.clear(K, o.x, o.z, 1.6)));
        lumps.push(...A.lie.map(([x, z], i) => { const s = 0.7 + (i * 0.618) % 1 * 1.3; return { x, y: 0.02, z, s, sy: (0.25 + (i * 0.381) % 1 * 0.2) / s, ry: i * 2.4 }; }));
        for (const k of [0, 1]) BL.many(`heap${k + 1}`, lumps.filter((_, i) => i % 2 === k), { cast: false, cell: 0 });
      }
      const s = sAt(-50, -93), len = 9, h = 2.4, c = track.at(s);
      K.ramp(c.x, c.z, c.angle, len, W + 1, h, 0);
      if (BL) put('loadramp', c.x, 0.06, c.z, c.angle).castShadow = false;
      else {
      const st = TX.makeCanvas(64, 64), sg = st.getContext('2d');
      sg.fillStyle = '#f2c23a'; sg.fillRect(0, 0, 64, 64); sg.fillStyle = '#1d1d1d'; for (let i = -2; i < 4; i++) { sg.beginPath(); sg.moveTo(i * 32, 0); sg.lineTo(i * 32 + 16, 0); sg.lineTo(i * 32 + 80, 64); sg.lineTo(i * 32 + 64, 64); sg.fill(); }
      const m = K.mesh(wedge(len, h, 0.8, W + 1), K.std({ map: TX.toTexture(st, { repeat: [0.2, 0.2] }), roughness: 0.6 }), c.x, 0.06, c.z); m.rotation.y = -c.angle;
      }
    }

    // ---------------- cones and parcels to shove ----------------
    for (const [x, z, kind] of [[-20, 82, 0], [60, 82, 1], [130, 78, 0], [156, 10, 1], [84, -10, 0], [16, -40, 1], [-40, -90, 0], [-150, -70, 1], [-150, 0, 0], [-146, 56, 1], [0, 82, 0]]) {
      const p = track.place(sAt(x, z), r.range(-5.5, 5.5));
      let m, rad;
      const own = (o, s, sy = s) => { o.scale.set(s, sy, s); return K.add(new T.Group().add(o)); };
      if (kind) { rad = 1.7; const col = r.pick([0xc8283a, 0x1f8a5b, 0x2f6fe0]); m = BL ? own(BL.one('parcel', col), 0.52, 0.55) : K.add(new T.Mesh(TM.geoOf(X.present(2.6, 2.2, 2.6, col, 0xe8b93a)), paint)); } else { rad = 1.4; m = BL ? own(BL.mesh('cone'), 1) : K.add(new T.Mesh(TM.geoOf([P(G.cone(1.1, 3.2, 12), 0xff6a1a, 0, 1.7, 0), P(G.cyl(1.02, 1.02, 0.5, 12), 0xf7f2ea, 0, 1.6, 0, { sx: 0.62, sz: 0.62 }), P(G.box(2.6, 0.3, 2.6), 0xff6a1a, 0, 0.15, 0)]), paint)); }
      K.physics.addDynamic({ x: p.x, z: p.z, r: rad, m: 0.3, h: 3, mesh: m, friction: 5, baseY: 0, slide: true, mat: 'plastic' });
    }
    TM.settle();
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.land) return;
    const L = game.track.length, racing = game.state === 'race' || game.state === 'attract';
    // the landing: a rush of air as it comes over, a rumble as it touches down
    const u = mod(time - LAND.phase, LAND.period), pu = A.prevU;
    A.prevU = u;
    if (pu != null && pu > u && cueOK(game)) game.sound.noiseBurst(4.5, { freq: 700, q: 0.5, type: 'bandpass', vol: 0.16, buf: 'white' });
    if (pu != null && pu < LAND.fly && u >= LAND.fly && cueOK(game)) game.sound.noiseBurst(0.5, { freq: 160, vol: 0.3 });
    if (A.cross.busy(time)) for (const e of game.cars) { const d = (((A.cross.s - e.trackS) % L) + L) % L; if (d < 30 && d > 0) e.holdT = 0.25; }
    // the engine run-up: a whine, then the blast pushes whatever is behind the freighter towards the west edge
    const j = jetU(time), pj = A.prevJ;
    A.prevJ = j;
    if (pj != null && cueOK(game) && pj < JET.period - JET.warn && j >= JET.period - JET.warn) { game.sound.tone(300, JET.warn + JET.on, { type: 'sawtooth', vol: 0.035, slideTo: 1500 }); game.sound.noiseBurst(JET.warn + JET.on, { freq: 2600, q: 0.5, type: 'bandpass', vol: 0.12 }); }
    if (jetOn(time) && racing) {
      for (const e of game.cars) {
        const c = e.car;
        if (e.out || c.state !== 'drive') continue;
        const dx = A.jet.x - c.x, dz = Math.abs(c.z - A.jet.z);
        if (dx < 0 || dx > JET.reach || dz > 12 + dx * 0.1) continue;
        c.vx -= JET.force * (1 - dx / JET.reach) * (1 - dz / (12 + dx * 0.1) * 0.5) * dt;
      }
    }
  },

  animate(time) {
    if (!A || !A.land) return;
    const p = landPose(time), Ld = A.land;
    Ld.m.visible = Ld.sh.visible = p.vis;
    if (p.vis) {
      Ld.m.position.set(p.x, p.y, p.z); Ld.m.rotation.set(0, -p.a, p.pitch);
      Ld.sh.position.set(p.x, 0.13, p.z); Ld.sh.rotation.z = -p.a; Ld.sh.material.opacity = 0.42 / (1 + p.y * 0.12);
      Ld.bcn.material.emissiveIntensity = Math.floor(time * 2.4) % 2 ? 3 : 0;
    }
    const warn = A.cross.busy(time + 2.2) || A.cross.busy(time);
    A.stop.forEach((l, i) => { l.material.emissiveIntensity = warn ? ((Math.floor(time * 3) + i) % 2 ? 2.6 : 0.3) : 0; });
    if (A.alarm) A.alarm.visible = !!warn, A.alarm.material.opacity = warn ? 0.55 + 0.35 * Math.sin(time * 19) : 0;
    // the run-up
    const j = jetU(time), spool = j > JET.period - JET.warn ? (j - (JET.period - JET.warn)) / JET.warn : j < JET.on ? 1 : 0, on = j < JET.on;
    for (const g of A.jet.glow) g.material.emissiveIntensity = spool * (2.2 + 0.6 * Math.sin(time * 40));
    if (A.jet.flame) { A.jet.flame.visible = spool > 0; A.jet.flame.material.opacity = spool * (0.85 + 0.15 * Math.sin(time * 40)); }
    const e = A.snowJet.instanceMatrix.array;
    A.snowSeed.forEach(([a, b, c], i) => {
      const f = (time * (0.9 + a * 0.8) + b * 7) % 1, o = i * 16, s = on ? 0.5 + f * 1.6 : 0.001, dx = f * JET.reach;
      e[o] = e[o + 5] = e[o + 10] = s; e[o + 15] = 1;
      e[o + 12] = A.jet.x - dx; e[o + 13] = on ? 1 + f * 5 * b + Math.sin(f * 9 + i) * 0.6 : -5; e[o + 14] = A.jet.z + (c - 0.5) * (22 + dx * 0.2);
      e[o + 1] = e[o + 2] = e[o + 3] = e[o + 4] = e[o + 6] = e[o + 7] = e[o + 8] = e[o + 9] = e[o + 11] = 0;
    });
    A.snowJet.instanceMatrix.needsUpdate = true; if (A.alarm) A.snowJet.visible = on;
    A.streak.material.opacity = 0.55 + 0.45 * spool;
    if (spool > 0) A.streak.material.map.offset.x = (time * 1.4) % 1;
    if (A.tower) A.tower.rotation.y = time * 1.6;
    if (A.sock) A.sock.rotation.set(0, -0.4 + 0.16 * Math.sin(time * 0.9) + 0.05 * Math.sin(time * 3.1), 0.05 * Math.sin(time * 2.3));
    if (A.radar) A.radar.rotation.y = time * 0.9;
    for (const l of A.firs) l.twinkle(time);
  },
};
