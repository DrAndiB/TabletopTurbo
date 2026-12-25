// World: Findel Freight (Gudde Rutsch!, Chrëschtdag Cup 4 of 4). A toy airport on Christmas night: Findel, where
// the freight comes in, under snow and runway lights. Toy lorries race on the taxiways: down the runway itself in the
// lane next to the one the freighters land on (one comes in over your shoulder every half minute, rolls out, turns
// off and taxis across the road to its hangar: wait for it or get there first), past the control tower, through
// de-icing fluid (slick) and a snow drift, over a loader's ramp, and along the west side behind a freighter that
// is running up its engines (the blast blows you towards the edge). Cones and parcels are there to be shoved.
import { tmTools, mod, cueOK } from './timemachine-kit.js';
import { xmasTools, LUX } from './xmas-kit.js';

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
    A = { haz: [], land: null, jet: null, prevU: null, prevJ: null, beacons: [], snowJet: null, tower: null };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true });
    const lit = K.std({ color: 0xffffff, roughness: 0.6, vertexColors: true, emissive: 0xffd9a0, emissiveIntensity: 0.4 });
    const lamp = (col, k = 2.2) => K.std({ color: col, emissive: col, emissiveIntensity: k, roughness: 0.4 });

    // ---------------- the ground: snow over the airfield, the runway, the apron, the taxiways ----------------
    table({ w: TB.w, d: TB.d, wood: [0x4a4a52, 0x2a2a30, 0x6a6a72], floorA: '#1a1e2a', floorB: '#141822' });
    {
      const sn = TX.mottledTextures({ size: 512, a: 0xdfe8f6, b: 0xc2d0e6, seed: 5, period: 24, bump: 2.2 });
      for (const t of Object.values(sn)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(7, 5); }
      K.mesh(new T.PlaneGeometry(TB.w - 2, TB.d - 2), K.std({ map: sn.map, normalMap: sn.normalMap, normalScale: new T.Vector2(0.8, 0.8), roughness: 0.95 }), 0, 0.02, 0, { rx: -PI / 2, cast: false });
      // the runway: 46 wide, the road is its southern lane, the freighters use the northern one
      const RW = { x0: -156, x1: 150, z0: 45, z1: 94 }, rw = RW.x1 - RW.x0, rd = RW.z1 - RW.z0, PX = 5;
      const c = TX.makeCanvas(Math.round(rw * PX), Math.round(rd * PX)), g = c.getContext('2d'), rr = K.rng(2);
      g.fillStyle = '#2a2e36'; g.fillRect(0, 0, c.width, c.height);
      for (let i = 0; i < 9000; i++) { g.fillStyle = `rgba(${rr() < 0.5 ? '255,255,255' : '0,0,0'},${0.02 + rr() * 0.05})`; g.fillRect(rr() * c.width, rr() * c.height, 2 + rr() * 5, 2 + rr() * 3); }
      const Xc = (x) => (x - RW.x0) * PX, Zc = (z) => (z - RW.z0) * PX;
      g.fillStyle = '#f2f2ee';
      g.fillRect(0, Zc(RW.z0 + 1), c.width, PX * 0.7); g.fillRect(0, Zc(RW.z1 - 1.2), c.width, PX * 0.7);
      for (let x = RW.x0 + 40; x < RW.x1 - 40; x += 22) g.fillRect(Xc(x), Zc(LAND.zLane) - PX * 0.5, PX * 12, PX);
      for (const xe of [RW.x0 + 5, RW.x1 - 17]) for (let i = 0; i < 6; i++) g.fillRect(Xc(xe), Zc(RW.z0 + 4 + i * 3.6), PX * 12, PX * 2);
      for (const x of [-70, -44]) for (const dz of [-6, 6]) g.fillRect(Xc(x), Zc(LAND.zLane + dz) - PX * 1.4, PX * 14, PX * 2.8);
      g.save(); g.translate(Xc(RW.x0 + 28), Zc(LAND.zLane)); g.rotate(PI / 2); g.font = `${PX * 13}px "Lilita One", sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('06', 0, 0); g.restore();
      g.save(); g.translate(Xc(RW.x1 - 28), Zc(LAND.zLane)); g.rotate(-PI / 2); g.font = `${PX * 13}px "Lilita One", sans-serif`; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('24', 0, 0); g.restore();
      // snow blown over the edges
      for (let i = 0; i < 260; i++) { const e = rr() < 0.5, y = e ? rr() * rr() * 40 : c.height - rr() * rr() * 26; g.fillStyle = `rgba(232,240,250,${0.15 + rr() * 0.3})`; g.beginPath(); g.ellipse(rr() * c.width, y, 10 + rr() * 40, 3 + rr() * 8, 0, 0, TAU); g.fill(); }
      K.mesh(new T.PlaneGeometry(rw, rd), K.std({ map: TX.toTexture(c, { wrap: false }), roughness: 0.85 }), (RW.x0 + RW.x1) / 2, 0.04, (RW.z0 + RW.z1) / 2, { rx: -PI / 2, cast: false });
      // the turn-off and the taxiway to the hangar, the apron in front of it
      const tar = K.std({ color: 0x30343c, roughness: 0.9 });
      K.mesh(new T.PlaneGeometry(26, 150), tar, LAND.xTaxi, 0.035, -30, { rx: -PI / 2, cast: false });
      K.mesh(new T.RingGeometry(LAND.rad - 13, LAND.rad + 13, 32, 1, 0, PI / 2), tar, LAND.x1, 0.035, LAND.zLane - LAND.rad, { rx: -PI / 2, rz: -PI / 2, cast: false });
      K.mesh(new T.PlaneGeometry(120, 56), K.std({ color: 0x4a4e56, roughness: 0.9 }), 112, 0.03, -92, { rx: -PI / 2, cast: false });
      // the taxiways the lorries race on: asphalt with yellow edge lines
      const as = TX.mottledTextures({ size: 256, a: 0x363a44, b: 0x2a2e36, seed: 7, period: 7, bump: 1.4 });
      for (const t of Object.values(as)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(1.5, 1); }
      K.ribbon({ mat: K.std({ map: as.map, normalMap: as.normalMap, normalScale: new T.Vector2(0.4, 0.4), roughness: 0.85 }), y: 0.07, vScale: 12 });
      const yl = K.std({ color: 0xf2c23a, roughness: 0.6 });
      for (const sd of [-1, 1]) K.ribbon({ mat: yl, width: 0.45, y: 0.085, vScale: 8, offset: sd * (W / 2 - 0.9) });
      startLine(START, 0.1, '#14161c', '#f2f2ee');
      // blue taxiway lights along both edges, white ones along the runway
      edges(new T.SphereGeometry(0.42, 8, 6), lamp(0x3a8aff, 2.6), 9, 1.3, (p) => ({ x: p.x, y: 0.5, z: p.z, color: 0xffffff }), { cast: false });
      const rl = [];
      for (let x = RW.x0 + 6; x <= RW.x1 - 6; x += 12) rl.push({ x, y: 0.5, z: RW.z0 - 1.2 }, { x, y: 0.5, z: LAND.zLane + 8 });
      K.instances(new T.SphereGeometry(0.5, 8, 6), lamp(0xfff2c8, 2.8), rl.filter((q) => K.offRoad(q.x, q.z, 1)), { cast: false });
      const ends = [];
      for (let i = 0; i < 6; i++) { ends.push({ x: RW.x0 - 2, y: 0.5, z: RW.z0 + 3 + i * 4, color: 0x38ff6a }); ends.push({ x: RW.x1 + 2, y: 0.5, z: RW.z0 + 3 + i * 4, color: 0xff3a2a }); }
      K.instances(new T.SphereGeometry(0.55, 8, 6), K.std({ color: 0xffffff, emissive: 0xffffff, emissiveIntensity: 1.6, roughness: 0.4 }), ends.filter((q) => K.offRoad(q.x, q.z, 1)), { colors: true, cast: false });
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
      const m = toy(freighter(), paint);
      m.rotation.order = 'YZX';
      const sh = K.contact(0, 0, 24, 14, 0.4);
      const bcn = new T.Mesh(new T.SphereGeometry(0.6, 8, 6), lamp(0xff2a1a, 0)); bcn.position.set(0, 10.2, 0); m.add(bcn);
      for (const sd of [-1, 1]) { const l = new T.Mesh(new T.SphereGeometry(0.55, 8, 6), lamp(0xfff6e0, 3)); l.position.set(2.5, 5.05, sd * 6); m.add(l); }
      A.land = { m, sh, bcn };
      K.mover({ type: 'box', hw: 21, hd: 3.5, h: 9 }, (t) => { const p = landPose(t); return p.vis && p.y < 2 ? { x: p.x, z: p.z, angle: p.a } : { x: 9999, z: 9999, angle: 0 }; });
      // the hangar: open to the south, the freighter rolls in under its roof
      const hx = LAND.xTaxi, hz = -106, hw = 62, hd = 40, hh = 24;
      toy([P(G.box(hw, hh, 1.2), 0x6a7280, 0, hh / 2, -hd / 2), P(G.box(1.2, hh, hd), 0x6a7280, -hw / 2, hh / 2, 0), P(G.box(1.2, hh, hd), 0x6a7280, hw / 2, hh / 2, 0),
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
      for (const sd of [-1, 1]) { const q = track.place(s - 15, sd * (W / 2 + 2)); toy([P(G.cyl(0.3, 0.4, 5, 6), 0xf2c23a, 0, 2.5, 0), P(G.box(1.6, 1.6, 1), 0x1d1d1d, 0, 5.4, 0)], paint, q.x, 0, q.z); A.stop.push(K.mesh(new T.SphereGeometry(0.6, 8, 6), lamp(0xff2a1a, 0), q.x, 5.4, q.z, { cast: false })); K.circle(q.x, q.z, 0.6, 6); }
    }

    // ---------------- the freighter in the west being loaded, engines running up: the blast crosses the road ----------------
    {
      const { x, z } = JET;
      toy(freighter(0x1f8a5b), paint, x, 0, z, 0);
      K.box(x, z, 21, 3.6, 0, 9); K.contact(x, z, 26, 16, 0.45);
      for (const sd of [-1, 1]) K.box(x - 4, z + sd * 13, 4.5, 10, 0, 4.2);
      const glow = [];
      for (const sd of [-1, 1]) for (const [dx, dz] of ENG) glow.push(K.mesh(new T.SphereGeometry(1.05, 10, 8), lamp(0xffa040, 0), x + dx - 2.8, 3.6, z + sd * dz, { cast: false }));
      const s = sAt(-160, z);
      A.jet = { glow, s, x: x - 22, z };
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
      A.snowJet = K.instances(new T.SphereGeometry(0.5, 6, 4), K.std({ color: 0xc4d4f2, roughness: 1, transparent: true, opacity: 0.85 }), fl, { cast: false });
      A.snowSeed = fl.map(() => [r(), r(), r()]);
      // the loader with its platform up at the cargo door, pallets of presents, a tug with a train of carts
      toy([P(G.box(10, 1.2, 6), 0xf2c23a, 0, 1.4, 0), P(G.box(9, 0.6, 5.6), 0x8a8e96, 0, 5.2, 0), P(G.box(0.5, 4, 0.5), 0x1d1d1d, -3, 3.2, 2, { rz: 0.6 }), P(G.box(0.5, 4, 0.5), 0x1d1d1d, 3, 3.2, 2, { rz: -0.6 }), ...X.present(4, 3, 4, 0xc8283a).map((q) => q.translate(0, 5.5, 0))], paint, x + 6, 0, z + 9, PI / 2);
      K.box(x + 6, z + 9, 3.2, 5.2, 0, 7);
      const cols = [0xc8283a, 0x1f8a5b, 0x2f6fe0, 0xf2c23a, 0xf7f2ea];
      let i = 0;
      for (const [dx, dz, w, h] of [[20, 20, 7, 6], [30, 22, 6, 5], [24, 30, 8, 5], [-6, 28, 6, 6], [38, 30, 5, 4], [12, 34, 6, 4]]) {
        if (!X.clear(K, x + dx, z + dz, w * 0.75)) continue;
        toy(X.present(w, h, w, cols[i % 5], i % 2 ? 0xe8b93a : 0xf7f2ea), paint, x + dx, 0, z + dz, r.range(-0.4, 0.4));
        K.box(x + dx, z + dz, w / 2, w / 2, 0, h); K.contact(x + dx, z + dz, w * 0.75, w * 0.75, 0.4); i++;
      }
      const tug = [P(G.rbox(5, 2, 3.4, 0.4), 0xf2c23a, 0, 1.6, 0), P(G.box(2, 1.4, 3), 0x2a3140, -0.8, 3.2, 0)];
      for (let k = 1; k <= 3; k++) tug.push(P(G.box(4.4, 0.5, 3.2), 0x8a8e96, -k * 5.4, 1.1, 0), ...X.present(3, 2.2, 2.6, cols[k], 0xe8b93a).map((q) => q.translate(-k * 5.4, 1.3, 0)));
      if (X.clear(K, x + 4, z + 48, 12)) { toy(tug, paint, x + 12, 0, z + 48, 0.25); K.box(x + 4, z + 47, 11, 2.2, 0.25, 4); }
    }

    // ---------------- the tower with its turning beacon, the name on the snow, a windsock, radar ----------------
    {
      const tx = 30, tz = 22;
      toy([P(G.cyl(3.4, 4.4, 26, 12), 0xdfe4ec, 0, 13, 0), P(G.cyl(7, 5, 3, 12), 0x8a8e96, 0, 27, 0), P(G.cyl(7.4, 6.6, 4.4, 12), 0x8ad0ff, 0, 30.6, 0), P(G.cyl(7.8, 7.8, 0.8, 12), 0xdfe4ec, 0, 33.2, 0), P(G.cyl(0.25, 0.25, 6, 6), 0x1d1d1d, 2, 36.5, 0)], K.std({ color: 0xffffff, roughness: 0.5, vertexColors: true, emissive: 0x7ab8ff, emissiveIntensity: 0.25 }), tx, 0, tz);
      const beam = K.mesh(new T.BoxGeometry(5, 1, 1), lamp(0x8affb0, 3), tx, 34.6, tz, { cast: false });
      A.tower = beam;
      K.circle(tx, tz, 4.8, 36); K.contact(tx, tz, 9, 9, 0.45);
      TM.flat(-30, 26, 78, 15, (g, w, h) => {
        g.clearRect(0, 0, w, h); g.fillStyle = '#1c2a4a'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.9)}px "Lilita One", sans-serif`; g.fillText('FINDEL', w / 2, h * 0.55, w * 0.96);
      }, { y: 0.05, px: 512 }).material.transparent = true;
      const wx = 132, wz = 36;
      if (X.clear(K, wx, wz, 3)) { toy([P(G.cyl(0.25, 0.3, 11, 6), 0xf2f2ee, 0, 5.5, 0), P(G.cone(1.3, 6, 10), 0xff7a2a, 3, 10.4, 0, { rz: PI / 2 }), P(G.cyl(1.32, 1.1, 1.2, 10), 0xf2f2ee, 2, 10.4, 0, { rz: PI / 2 })], paint, wx, 0, wz, 0.4); K.circle(wx, wz, 0.5, 11); }
      const rx = -100, rz = 40;
      if (X.clear(K, rx, rz, 5)) { toy([P(G.cyl(2, 3, 9, 8), 0xc8283a, 0, 4.5, 0), P(G.cyl(2, 3, 3, 8), 0xf2f2ee, 0, 4.5, 0)], paint, rx, 0, rz); A.radar = K.mesh(new T.BoxGeometry(9, 2.6, 0.5), K.metal(0xd8dee6, 0.4), rx, 10.6, rz); K.circle(rx, rz, 3, 10); K.contact(rx, rz, 5, 5, 0.4); }
      // freight containers stacked on the apron, a fuel bowser, lit firs for the season
      const cols = [0x2f6fe0, 0xc8283a, 0x1f8a5b, 0xf2c23a, 0x8a8e96, 0xe86a2a];
      let n = 0;
      for (const [x, z, a, st] of [[150, -70, 0, 2], [164, -90, PI / 2, 1], [140, -112, 0, 2], [50, -112, 0, 1], [44, -84, PI / 2, 2], [160, -40, 0.1, 1], [-170, 112, 0.2, 2], [170, 112, -0.1, 1], [-172, -116, 0, 1]]) {
        if (!X.clear(K, x, z, 9.5)) continue;
        const parts = [];
        for (let k = 0; k < st; k++) parts.push(P(G.box(16, 6.4, 6.4), cols[(n + k) % 6], k ? 1 : 0, 3.3 + k * 6.5, 0), P(G.box(16.1, 0.3, 6.5), 0x1d1d1d, k ? 1 : 0, 0.15 + k * 6.5, 0));
        toy(parts, matte, x, 0, z, a); K.box(x, z, 8, 3.2, a, 6.5 * st); K.contact(x, z, 10, 5, 0.4, a); n++;
      }
      A.firs = [];
      for (const [x, z, h] of [[70, 40, 16], [-20, -4, 14], [-110, 112, 12], [100, 112, 12], [-176, 20, 10], [176, -10, 10]]) if (X.clear(K, x, z, h * 0.36)) { toy(X.fir(h), matte, x, 0, z); A.firs.push(X.firLights(K, x, z, h, 40)); K.circle(x, z, h * 0.08, h); K.contact(x, z, h * 0.4, h * 0.4, 0.35); }
      X.snowfall(K, [-182, 182, -124, 124], { flakes: 80, heaps: 150, margin: 3.5, ok: (x, z) => !(z > 42 && z < 94 && x > -160 && x < 154) && !(x > 50 && z < -60) && Math.abs(x - LAND.xTaxi) > 16 });
    }

    // ---------------- de-icing fluid (slick), a snow drift across half the road, the loader ramp ----------------
    for (const [x, z, lat, rad, ang] of [[150, 50, -2.5, 5.4, 1.2], [-110, -92, 2.5, 5.2, 0.1], [44, -14, 3, 4.6, 0.3]]) {
      const p = track.place(sAt(x, z), lat);
      const sp = K.spill(p.x, p.z, rad, K.liquid(0xff8a3a, { roughness: 0.06, transparent: true, opacity: 0.7 }), { lump: 0.5, stretch: 1.6, angle: ang, thick: 0.08, y: 0.1 });
      K.surface('slick', { poly: sp.poly });
    }
    {
      const p = track.place(sAt(-146, 30), -4);
      const sp = K.spill(p.x, p.z, 5, K.std({ color: 0xf4f8ff, roughness: 0.95 }), { lump: 0.6, stretch: 1.5, angle: 0.8, thick: 0.5, y: 0.5 });
      K.surface('slow', { poly: sp.poly });
      const s = sAt(-50, -93), len = 9, h = 2.4, c = track.at(s);
      K.ramp(c.x, c.z, c.angle, len, W + 1, h, 0);
      const st = TX.makeCanvas(64, 64), sg = st.getContext('2d');
      sg.fillStyle = '#f2c23a'; sg.fillRect(0, 0, 64, 64); sg.fillStyle = '#1d1d1d'; for (let i = -2; i < 4; i++) { sg.beginPath(); sg.moveTo(i * 32, 0); sg.lineTo(i * 32 + 16, 0); sg.lineTo(i * 32 + 80, 64); sg.lineTo(i * 32 + 64, 64); sg.fill(); }
      const m = K.mesh(wedge(len, h, 0.8, W + 1), K.std({ map: TX.toTexture(st, { repeat: [0.2, 0.2] }), roughness: 0.6 }), c.x, 0.06, c.z); m.rotation.y = -c.angle;
    }

    // ---------------- cones and parcels to shove ----------------
    for (const [x, z, kind] of [[-20, 82, 0], [60, 82, 1], [130, 78, 0], [156, 10, 1], [84, -10, 0], [16, -40, 1], [-40, -90, 0], [-150, -70, 1], [-150, 0, 0], [-146, 56, 1], [0, 82, 0]]) {
      const p = track.place(sAt(x, z), r.range(-5.5, 5.5));
      let m, rad;
      if (kind) { rad = 1.7; m = K.add(new T.Mesh(TM.geoOf(X.present(2.6, 2.2, 2.6, r.pick([0xc8283a, 0x1f8a5b, 0x2f6fe0]), 0xe8b93a)), paint)); } else { rad = 1.4; m = K.add(new T.Mesh(TM.geoOf([P(G.cone(1.1, 3.2, 12), 0xff6a1a, 0, 1.7, 0), P(G.cyl(1.02, 1.02, 0.5, 12), 0xf7f2ea, 0, 1.6, 0, { sx: 0.62, sz: 0.62 }), P(G.box(2.6, 0.3, 2.6), 0xff6a1a, 0, 0.15, 0)]), paint)); }
      K.physics.addDynamic({ x: p.x, z: p.z, r: rad, m: 0.3, h: 3, mesh: m, friction: 5, baseY: 0, slide: true });
    }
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
    // the run-up
    const j = jetU(time), spool = j > JET.period - JET.warn ? (j - (JET.period - JET.warn)) / JET.warn : j < JET.on ? 1 : 0, on = j < JET.on;
    for (const g of A.jet.glow) g.material.emissiveIntensity = spool * (2.2 + 0.6 * Math.sin(time * 40));
    const e = A.snowJet.instanceMatrix.array;
    A.snowSeed.forEach(([a, b, c], i) => {
      const f = (time * (0.9 + a * 0.8) + b * 7) % 1, o = i * 16, s = on ? 0.5 + f * 1.6 : 0.001, dx = f * JET.reach;
      e[o] = e[o + 5] = e[o + 10] = s; e[o + 15] = 1;
      e[o + 12] = A.jet.x - dx; e[o + 13] = on ? 1 + f * 5 * b + Math.sin(f * 9 + i) * 0.6 : -5; e[o + 14] = A.jet.z + (c - 0.5) * (22 + dx * 0.2);
      e[o + 1] = e[o + 2] = e[o + 3] = e[o + 4] = e[o + 6] = e[o + 7] = e[o + 8] = e[o + 9] = e[o + 11] = 0;
    });
    A.snowJet.instanceMatrix.needsUpdate = true;
    A.streak.material.opacity = 0.55 + 0.45 * spool;
    if (spool > 0) A.streak.material.map.offset.x = (time * 1.4) % 1;
    if (A.tower) A.tower.rotation.y = time * 1.6;
    if (A.radar) A.radar.rotation.y = time * 0.9;
    for (const l of A.firs) l.twinkle(time);
  },
};
