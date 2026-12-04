// World: Rout Bréck Rush (Gudde Rutsch!, Silvester Cup 2 of 4). Kirchberg on New Year's Eve as a model under snow:
// drift cars cross the Rout Bréck (the red bridge) over the Pafendall valley, where the deck has frozen first
// (black ice), run up the avenue, slide round the roundabout with its steel sculpture, and come back past MUDAM
// and the Philharmonie. The tram shuttles between its two stops and crosses the road (lamps flash, it rings);
// the glass lift rides up and down the valley side, the court's golden towers stand at the back, rockets go up.
import { tmTools, mod, cueOK } from './timemachine-kit.js';
import { xmasTools, bang, LUX } from './xmas-kit.js';

const TRACK = [
  [-40, 84], [40, 84], [110, 82], [150, 60], [160, 20], [154, -24], [144, -62], [134, -84], [112, -94], [90, -84], [80, -62],
  [70, -30], [40, -14], [0, -20], [-40, -40], [-90, -80], [-136, -92], [-164, -62], [-160, 0], [-164, 50], [-146, 80], [-112, 84],
];
const W = 18, PI = Math.PI, TAU = PI * 2, START = 30;
const TB = { w: 372, d: 256 };
const VAL = { x0: -112, x1: -52, z0: 30 }; // the valley: a notch from the front edge up to z0
const BR = { z: 84, x0: -118, x1: -46 };   // the red bridge carries the road over it
// the tram: a shuttle along x = TRAM.x between its two stops; it crosses the road at zc
const TRAM = { x: 10, zS: 58, zN: -106, period: 17, hw: 15, hd: 2.2 }; // not a multiple of a lap (about 22 s): it meets you somewhere new each time
function tramZ(t) {
  const u = mod(t, TRAM.period), run = (f) => TRAM.zS + (TRAM.zN - TRAM.zS) * (f * f * (3 - 2 * f));
  if (u < 2) return TRAM.zS; if (u < 6.5) return run((u - 2) / 4.5); if (u < 10.5) return TRAM.zN; if (u < 15) return run(1 - (u - 10.5) / 4.5); return TRAM.zS;
}

let A = null;

export default {
  id: 'routbreck',
  name: 'Rout Bréck Rush',
  blurb: 'Kirchberg at midnight: drift over the frozen red bridge, round the roundabout, and mind the tram.',
  vehicle: 'drifter',
  seed: 3112,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -TB.w / 2, maxX: TB.w / 2, minZ: -TB.d / 2, maxZ: TB.d / 2 },
  fallOffEdges: true,
  floorY: -76,
  offCourse: 18,
  offroad: { kind: 'slow', margin: 1.5 },
  snow: true,
  skidColor: 0x101216,
  dustColor: 0xe8f0fa,
  headlights: { intensity: 60, distance: 56, angle: 0.62, color: 0xfff4e0 },
  dust: {
    normal: { color: 0xe8f0fa, size: 0.7, life: 0.4, up: 1.6, grav: 6, alpha: 0.2, grow: 1.6, rate: 0.4 },
    slow: { color: 0xf4f8ff, size: 1.0, life: 0.55, up: 3, grav: 9, alpha: 0.7, grow: 2, rate: 1.6 },
    slick: { color: 0xdaf0ff, size: 0.6, life: 0.45, up: 3, grav: 26, alpha: 0.6, grow: 1, rate: 1.6 },
  },
  lighting: {
    sunDir: [-0.4, 1, 0.5], sunColor: 0xb4c6ff, sunIntensity: 1.5,
    hemiSky: 0x56669a, hemiGround: 0x2a3040, hemiIntensity: 0.78,
    envIntensity: 0.35, exposure: 1.05, background: 0x070a14, shadowRadius: 2.6,
  },
  noGrid(track) { const s = track.nearest(TRAM.x, -19).s; return [[s - 26, s + 12]]; },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, table, startLine, edges, sAt } = TM;
    const X = xmasTools(TM);
    A = { haz: [], tram: null, sig: [], lights: [], prevWarn: false, lift: null, fw: null };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true });
    const lit = (em = 0xffd9a0, k = 0.5) => K.std({ color: 0xffffff, roughness: 0.6, vertexColors: true, emissive: em, emissiveIntensity: k });
    const lamp = (col, k = 2.2) => K.std({ color: col, emissive: col, emissiveIntensity: k, roughness: 0.4 });
    const inValley = (x, z, m = 0) => x > VAL.x0 - m && x < VAL.x1 + m && z > VAL.z0 - m;

    // ---------------- snow over the plateaus, the valley printed deep and dark, the road ----------------
    table({ w: TB.w, d: TB.d, wood: [0x4a4a52, 0x2a2a30, 0x6a6a72], floorA: '#1a1e2a', floorB: '#141822' });
    {
      const sn = TX.mottledTextures({ size: 512, a: 0xdfe8f6, b: 0xc2d0e6, seed: 5, period: 24, bump: 2.2 });
      for (const t of Object.values(sn)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(7, 5); }
      K.mesh(new T.PlaneGeometry(TB.w - 2, TB.d - 2), K.std({ map: sn.map, normalMap: sn.normalMap, normalScale: new T.Vector2(0.8, 0.8), roughness: 0.95 }), 0, 0.02, 0, { rx: -PI / 2, cast: false });
      // the valley: wooded slopes falling to the Alzette, the roofs of Pafendall, the bridge's red legs
      const vw = VAL.x1 - VAL.x0, vd = TB.d / 2 - 1 - VAL.z0;
      TM.flat((VAL.x0 + VAL.x1) / 2, VAL.z0 + vd / 2, vw, vd, (g, w, h) => {
        const rr = K.rng(8), gr = g.createLinearGradient(0, 0, w, 0);
        gr.addColorStop(0, '#93a0b8'); gr.addColorStop(0.16, '#3d4a52'); gr.addColorStop(0.42, '#1c2a30'); gr.addColorStop(0.5, '#122030'); gr.addColorStop(0.58, '#1c2a30'); gr.addColorStop(0.84, '#3d4a52'); gr.addColorStop(1, '#93a0b8');
        g.fillStyle = gr; g.fillRect(0, 0, w, h);
        const head = g.createLinearGradient(0, 0, 0, h * 0.2); head.addColorStop(0, '#93a0b8'); head.addColorStop(1, 'rgba(147,160,184,0)'); g.fillStyle = head; g.fillRect(0, 0, w, h * 0.2);
        for (let i = 0; i < 260; i++) { const x = rr() * w, y = rr() * h, e = Math.abs(x / w - 0.5) * 2; g.fillStyle = e > 0.75 ? 'rgba(230,238,250,0.5)' : `rgba(${20 + rr() * 30},${50 + rr() * 30},${40 + rr() * 20},0.8)`; g.beginPath(); g.arc(x, y, 2 + rr() * 4, 0, TAU); g.fill(); }
        g.strokeStyle = '#2a4a6a'; g.lineWidth = w * 0.06; g.beginPath(); for (let y = 0; y <= h; y += 8) g.lineTo(w * (0.5 + 0.06 * Math.sin(y * 0.03)), y); g.stroke();
        for (let i = 0; i < 26; i++) { const x = w * (0.34 + rr() * 0.32), y = h * (0.12 + rr() * 0.85); g.fillStyle = rr() < 0.5 ? '#5a4a44' : '#6a5a50'; g.fillRect(x, y, 9, 6); g.fillStyle = '#ffd27a'; g.fillRect(x + 2, y + 2, 2, 2); g.fillRect(x + 6, y + 2, 2, 2); }
        // the legs of the bridge, seen from above: two red struts each side running down into the valley
        const by = ((BR.z - VAL.z0) / vd) * h;
        g.strokeStyle = '#a81c24'; g.lineWidth = 7; for (const sx of [0.3, 0.7]) for (const dy of [-10, 10]) { g.beginPath(); g.moveTo(w * (sx < 0.5 ? 0.02 : 0.98), by + dy); g.lineTo(w * sx, by + dy); g.stroke(); }
      }, { y: 0.03, px: 384 });
      const as = TX.mottledTextures({ size: 256, a: 0x363a44, b: 0x2a2e36, seed: 7, period: 7, bump: 1.4 });
      for (const t of Object.values(as)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(1.5, 1); }
      K.ribbon({ mat: K.std({ map: as.map, normalMap: as.normalMap, normalScale: new T.Vector2(0.4, 0.4), roughness: 0.85 }), y: 0.07, vScale: 12 });
      for (const sd of [-1, 1]) K.ribbon({ mat: K.std({ color: 0xf2f2ee, roughness: 0.6 }), width: 0.4, y: 0.085, vScale: 8, offset: sd * (W / 2 - 0.9) });
      startLine(START, 0.1, '#14161c', '#f2f2ee');
      // street lamps along the road
      edges(new T.SphereGeometry(0.5, 8, 6), lamp(0xffd9a0, 2.6), 16, 1.6, (p) => (p.x > BR.x0 - 2 && p.x < BR.x1 + 2 && p.z > 60 ? null : { x: p.x, y: 4.6, z: p.z, color: 0xffffff }), { cast: false });
      edges(new T.CylinderGeometry(0.14, 0.18, 4.6, 6), K.std({ color: 0x3a3e46, roughness: 0.6 }), 16, 1.6, (p) => (p.x > BR.x0 - 2 && p.x < BR.x1 + 2 && p.z > 60 ? null : { x: p.x, y: 2.3, z: p.z, color: 0xffffff }));
    }

    // ---------------- the Rout Bréck: red box girders either side of the deck, frozen in places ----------------
    {
      const len = BR.x1 - BR.x0, cx = (BR.x0 + BR.x1) / 2, parts = [];
      for (const sd of [-1, 1]) {
        const z = sd * (W / 2 + 1.5);
        parts.push(P(G.box(len, 2.4, 1.6), 0xc8202a, 0, 1.2, z), P(G.box(len, 0.3, 2), 0xa81c24, 0, 2.5, z));
        for (let x = -len / 2 + 2; x <= len / 2 - 2; x += 7) parts.push(P(G.box(0.4, 1.5, 0.4), 0xd8dee6, x, 3.3, z), P(G.sph(0.42, 6), 0xffe9a8, x, 4.2, z));
        K.box(cx, BR.z + z, len / 2, 0.9, 0, 4);
      }
      toy(parts, K.std({ color: 0xffffff, roughness: 0.5, vertexColors: true, emissive: 0xc8202a, emissiveIntensity: 0.12 }), cx, 0, BR.z);
      K.mesh(new T.PlaneGeometry(len, W + 4.6), K.std({ color: 0x8a1820, roughness: 0.8 }), cx, 0.05, BR.z, { rx: -PI / 2, cast: false });
      for (const [x, lat, rad, ang] of [[-96, -3, 5.4, 0.2], [-66, 3.5, 5, -0.3], [76, -30, 5, 1.2]]) {
        const p = track.place(sAt(x, x > 0 ? -44 : BR.z), x > 0 ? 2 : lat);
        const sp = K.spill(p.x, p.z, rad, K.phys({ color: 0x9fc4de, roughness: 0.05, metalness: 0.1, clearcoat: 1, clearcoatRoughness: 0.05, transparent: true, opacity: 0.6 }), { lump: 0.5, stretch: 1.7, angle: ang, thick: 0.05, y: 0.1 });
        K.surface('slick', { poly: sp.poly });
      }
      TM.flat(-82, 108, 46, 9, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#e8eef8'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.86)}px "Lilita One", sans-serif`; g.fillText('ROUT BRÉCK', w / 2, h * 0.55, w * 0.96); }, { y: 0.05, px: 384 }).material.transparent = true;
    }

    // ---------------- the tram: rails, two stops, the crossing ----------------
    {
      const len = TRAM.zS - TRAM.zN + 34, cz = (TRAM.zS + TRAM.zN) / 2;
      const rc = TX.makeCanvas(64, 64), rg = rc.getContext('2d');
      rg.fillStyle = '#4a4e56'; rg.fillRect(0, 0, 64, 64); rg.fillStyle = '#c8ccd4'; rg.fillRect(12, 0, 5, 64); rg.fillRect(47, 0, 5, 64); rg.fillStyle = '#2a2e36'; for (let i = 0; i < 4; i++) rg.fillRect(4, i * 16 + 5, 56, 4);
      K.mesh(new T.PlaneGeometry(4.4, len), K.std({ map: TX.toTexture(rc, { repeat: [1, len / 6] }), roughness: 0.7 }), TRAM.x, 0.09, cz, { rx: -PI / 2, cast: false });
      const car = (z, nose) => [P(G.rbox(4, 4.4, 9.4, 0.8), 0xe8ecf2, 0, 2.9, z), P(G.box(4.06, 1.5, 8.6), 0x1c2a4a, 0, 3.8, z), P(G.box(4.08, 0.4, 9.2), LUX.red, 0, 1.5, z), P(G.box(4.08, 0.3, 9.2), LUX.blue, 0, 1.05, z), P(G.sph(0.4, 6), 0xfff6e0, -1.1, 1.8, z + nose * 4.8), P(G.sph(0.4, 6), 0xfff6e0, 1.1, 1.8, z + nose * 4.8)];
      const g = new T.Group(); K.add(g);
      g.add(new T.Mesh(TM.geoOf([...car(-10, -1), ...car(0, 0), ...car(10, 1), P(G.box(0.3, 2.2, 0.3), 0x1d1d1d, 0, 6.2, 0), P(G.box(0.2, 0.2, 5), 0x1d1d1d, 0, 7.3, 0)]), K.std({ color: 0xffffff, roughness: 0.4, vertexColors: true, emissive: 0xfff0d0, emissiveIntensity: 0.22 })));
      g.children[0].castShadow = true;
      A.tram = { g, sh: K.contact(TRAM.x, TRAM.zS, 4, 17, 0.42) };
      K.mover({ type: 'box', hw: TRAM.hw, hd: TRAM.hd, h: 8 }, (t) => ({ x: TRAM.x, z: tramZ(t), angle: PI / 2 }));
      for (const [z, sd] of [[TRAM.zS, 1], [TRAM.zN, -1]]) {
        toy([P(G.box(7, 0.6, 22), 0x8a8e96, 0, 0.3, 0), P(G.box(0.4, 6, 0.4), 0x3a3e46, 2.4, 3.3, -8), P(G.box(0.4, 6, 0.4), 0x3a3e46, 2.4, 3.3, 8), P(G.box(4.4, 0.4, 20), 0x8ad0ff, 1.2, 6.4, 0), P(G.box(0.3, 2.4, 3), LUX.red, 2.4, 3.6, 0)], lit(0x8ad0ff, 0.2), TRAM.x + 6.4, 0, z + sd * 2);
        K.box(TRAM.x + 6.4, z + sd * 2, 3.5, 11, 0, 7);
      }
      const zc = -19, s = sAt(TRAM.x, zc), rp = track.at(s);
      const busy = (t) => Math.abs(tramZ(t) - rp.z) < TRAM.hw + W / 2 + 4;
      A.haz.push({ s, lo: -W / 2, hi: W / 2, warn: 'Tram crossing', busy });
      A.cross = { s, busy, x: rp.x, z: rp.z };
      for (const sd of [-1, 1]) for (const back of [-1, 1]) {
        const q = track.place(s + back * 9, sd * (W / 2 + 2));
        toy([P(G.cyl(0.3, 0.4, 6, 6), 0xf2f2ee, 0, 3, 0), P(G.box(2.2, 2.2, 0.8), 0x1d1d1d, 0, 6.4, 0)], paint, q.x, 0, q.z);
        A.sig.push(K.mesh(new T.SphereGeometry(0.7, 8, 6), lamp(0xff2a1a, 0), q.x, 6.4, q.z + 0.5, { cast: false })); K.circle(q.x, q.z, 0.6, 7);
      }
    }

    // ---------------- Kirchberg: the roundabout and its sculpture, the Philharmonie, MUDAM, the towers, the dome ----------------
    {
      const rx = 112, rz = -62;
      K.mesh(new T.CircleGeometry(19, 40), K.std({ color: 0xe6eef8, roughness: 0.95 }), rx, 0.05, rz, { rx: -PI / 2, cast: false });
      K.mesh(new T.RingGeometry(18.4, 19.6, 48), K.std({ color: 0x8a8e96, roughness: 0.7 }), rx, 0.06, rz, { rx: -PI / 2, cast: false });
      toy([P(G.box(1, 26, 7), 0x8a4a2a, -3, 13, 0, { rz: 0.07, ry: 0.4 }), P(G.box(1, 28, 7), 0x7a4024, 3, 14, 1, { rz: -0.06, ry: -0.5 }), P(G.box(1, 24, 7), 0x9a542e, 0, 12, -3, { rx: 0.06, ry: 1.5 })], matte, rx, 0, rz);
      K.circle(rx, rz, 6, 28); K.contact(rx, rz, 10, 10, 0.5);
      // the Philharmonie: a ring of slim white columns round a lit hall
      const px = -44, pz = -96, cols = [];
      for (let i = 0; i < 46; i++) { const a = (i / 46) * TAU; cols.push({ x: px + Math.cos(a) * 21, y: 6.5, z: pz + Math.sin(a) * 12.5 }); }
      K.instances(new T.CylinderGeometry(0.32, 0.32, 13, 6), K.std({ color: 0xf6f8fc, roughness: 0.4, emissive: 0xffffff, emissiveIntensity: 0.15 }), cols);
      toy([P(G.cyl(1, 1, 11, 28), 0xffe2b0, 0, 5.5, 0, { sx: 17, sz: 9.5 }), P(G.cyl(1, 1, 0.8, 32), 0xf6f8fc, 0, 13.4, 0, { sx: 22.5, sz: 14 }), P(G.cyl(1, 1, 0.5, 32), 0xdfe4ec, 0, 0.25, 0, { sx: 23, sz: 14.5 })], lit(0xffc890, 0.55), px, 0, pz);
      K.box(px, pz, 21, 12.5, 0, 14); K.contact(px, pz, 25, 16, 0.45);
      // MUDAM: pale stone, glass roofs, the lantern
      const mx = 50, mz = -98;
      toy([P(G.box(22, 8, 14), 0xd8c8a8, 0, 4, 0), P(G.box(10, 6, 10), 0xd8c8a8, -13, 3, 4, { ry: 0.5 }), P(G.cone(7.5, 7, 4), 0x9ad8ff, 0, 11.5, 0, { ry: PI / 4 }), P(G.cone(4, 5, 4), 0x9ad8ff, -13, 8.5, 4, { ry: 0.5 + PI / 4 }), P(G.cone(2.2, 12, 4), 0x9ad8ff, 8, 14, -3, { ry: PI / 4 })], lit(0x9ad8ff, 0.3), mx, 0, mz);
      K.box(mx - 3, mz, 17, 8.5, 0, 12); K.contact(mx - 3, mz, 21, 11, 0.45);
      // the court's golden towers, at the back
      for (const [x, z, h] of [[168, -112, 46], [154, -118, 38], [176, -98, 32]]) { toy([P(G.box(9, h, 9), 0xc9a24a, 0, h / 2, 0), P(G.box(9.4, 0.6, 9.4), 0x8a6a2a, 0, h + 0.3, 0)], K.std({ color: 0xffffff, roughness: 0.3, metalness: 0.6, vertexColors: true, emissive: 0xc9a24a, emissiveIntensity: 0.25 }), x, 0, z, 0.2); K.box(x, z, 4.7, 4.7, 0.2, h); }
      // d'Coque's dome, and a lit fir beside it
      const dx = 86, dz = 34;
      toy([P(G.sph(17, 24), 0x6a8a82, 0, 0, 0, { sy: 0.42 }), P(G.cyl(17.6, 17.6, 2, 32), 0xdfe4ec, 0, 1, 0)], K.std({ color: 0xffffff, roughness: 0.4, metalness: 0.5, vertexColors: true }), dx, 0, dz);
      K.circle(dx, dz, 17.6, 8); K.contact(dx, dz, 21, 21, 0.45);
      for (const [x, z, h] of [[52, 46, 14], [-20, 34, 12], [128, 18, 12], [-136, -30, 12], [-20, -70, 10]]) if (X.clear(K, x, z, h * 0.36) && !inValley(x, z, 6)) { toy(X.fir(h), matte, x, 0, z); A.lights.push(X.firLights(K, x, z, h, 40)); K.circle(x, z, h * 0.08, h); K.contact(x, z, h * 0.4, h * 0.4, 0.35); }
      // the old town side: gabled houses with lit windows
      const house = (w, d, h, col, roof) => [P(G.box(w, h, d), col, 0, h / 2, 0), P(G.cyl(d * 0.72, d * 0.72, w, 3), roof, 0, h + d * 0.36, 0, { ry: PI / 2, rz: PI / 2, order: 'ZYX' }), P(G.box(1.2, 1.6, 0.2), 0xffd27a, -w * 0.22, h * 0.6, d / 2 + 0.05), P(G.box(1.2, 1.6, 0.2), 0xffd27a, w * 0.22, h * 0.6, d / 2 + 0.05)];
      const hc = [0xe8d8b8, 0xd8b8a0, 0xc8d0d8, 0xe0c8a8, 0xd0c0b0];
      let n = 0;
      for (const [x, z] of [[-134, 24], [-136, 46], [-132, -8], [-176, 100], [-160, 112], [-134, 112], [-130, -46], [-176, -112], [-150, -116], [-60, 6], [-38, 14]]) {
        if (!X.clear(K, x, z, 8) || inValley(x, z, 8)) continue;
        const w = r.range(9, 13), d = r.range(7, 9), h = r.range(6, 10), a = r.pick([0, 0, PI / 2]);
        toy(house(w, d, h, hc[n % 5], r.pick([0x5a4a52, 0x6a3a32, 0x4a5262])), lit(0xffc070, 0.12), x, 0, z, a);
        K.box(x, z, w / 2, d / 2, a, h + 4); K.contact(x, z, w * 0.7, d * 0.8, 0.4, a); n++;
      }
    }

    // ---------------- the Pafendall lift: a glass shaft at the head of the valley, the cabin riding up and down ----------------
    {
      const lx = -82, lz = 22;
      toy([P(G.box(6, 30, 6), 0x9ad8ff, 0, 15, 0), P(G.box(6.6, 1, 6.6), 0x3a3e46, 0, 30.5, 0), P(G.box(6.6, 1, 6.6), 0x3a3e46, 0, 0.5, 0), P(G.box(4, 3, 24), 0x8a8e96, 0, 29, -15)], K.std({ color: 0xffffff, roughness: 0.2, vertexColors: true, transparent: true, opacity: 0.55, emissive: 0x9ad8ff, emissiveIntensity: 0.25 }), lx, 0, lz + 14);
      A.lift = K.mesh(new T.BoxGeometry(4.4, 5, 4.4), lamp(0xffe2b0, 1.4), lx, 10, lz + 14, { cast: false });
      K.box(lx, lz + 2, 3.4, 15, 0, 31);
    }

    // ---------------- snow heaps, the new year in gold, rockets ----------------
    X.snowfall(K, [-182, 182, -124, 124], { flakes: 80, heaps: 130, margin: 3.5, ok: (x, z) => !inValley(x, z, 4) && Math.abs(x - TRAM.x) > 6 && Math.hypot(x - 112, z + 62) > 22 });
    { const sp = X.freeSpot(K, [[40, 40], [-10, 56], [120, 40], [-140, -60]], 13); if (sp && !inValley(sp[0], sp[1], 14)) X.yearSign(K, sp[0], sp[1]); }
    A.fw = X.fireworks(K, [[-82, 40, 70], [60, 44, -60], [130, 38, 10], [-30, 42, -100], [-140, 36, -20], [20, 40, 30], [150, 46, -100]], { every: 1.4, spread: 22, size: 0.9 });

    // ---------------- cones and snowballs to shove ----------------
    for (const [x, z, kind] of [[10, 84], [90, 82, 1], [156, 40], [150, -44, 1], [74, -44], [20, -16, 1], [-66, -60], [-150, -80, 1], [-162, 30]]) {
      const p = track.place(sAt(x, z), r.range(-6, 6));
      const rad = kind ? r.range(1.5, 2.1) : 1.4;
      const m = K.add(new T.Mesh(kind ? new T.IcosahedronGeometry(rad, 1) : TM.geoOf([P(G.cone(1.1, 3.2, 12), 0xff6a1a, 0, 1.7, 0), P(G.cyl(1.02, 1.02, 0.5, 12), 0xf7f2ea, 0, 1.6, 0, { sx: 0.62, sz: 0.62 }), P(G.box(2.6, 0.3, 2.6), 0xff6a1a, 0, 0.15, 0)]), kind ? K.std({ color: 0xf6f9ff, roughness: 0.95 }) : paint));
      K.physics.addDynamic({ x: p.x, z: p.z, r: rad, m: 0.3, h: 3, mesh: m, friction: kind ? 2.4 : 5, baseY: kind ? rad : 0, slide: !kind });
    }
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.tram) return;
    const L = game.track.length, c = A.cross, warn = c.busy(time + 1.8);
    if (warn && !A.prevWarn && cueOK(game)) game.sound.cue('bell', { x: c.x, z: c.z, game });
    A.prevWarn = warn;
    if (c.busy(time)) for (const e of game.cars) { const d = (((c.s - e.trackS) % L) + L) % L; if (d < 30 && d > 0) e.holdT = 0.25; }
    const s = A.fw.due(time);
    if (s && cueOK(game)) bang(game, s, 0.13);
  },

  animate(time) {
    if (!A || !A.tram) return;
    const z = tramZ(time);
    A.tram.g.position.set(TRAM.x, 0.15, z); A.tram.sh.position.set(TRAM.x, 0.12, z);
    const warn = A.cross.busy(time + 1.8) || A.cross.busy(time);
    A.sig.forEach((l, i) => { l.material.emissiveIntensity = warn ? ((Math.floor(time * 3) + i) % 2 ? 2.6 : 0.3) : 0; });
    A.lift.position.y = 15 + 10 * Math.sin(time * 0.5);
    for (const l of A.lights) l.twinkle(time);
    A.fw.animate(time);
  },
};
