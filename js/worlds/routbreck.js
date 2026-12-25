// World: Rout Bréck Rush (Gudde Rutsch!, Silvester Cup 2 of 4). Kirchberg on New Year's Eve as a model under snow:
// drift cars cross the Rout Bréck (the red bridge) over the Pafendall valley, where the deck has frozen first
// (black ice), run up the avenue, slide round the roundabout with its steel sculpture, and come back past MUDAM
// and the Philharmonie. The tram shuttles between its two stops and crosses the road (lamps flash, it rings);
// the valley is cut into the table (the bridge stands in it on its slanting legs, the glass lift rides up from the
// houses of Pafendall), the court's golden towers stand at the back, rockets go up.
import { tmTools, mod, cueOK } from './timemachine-kit.js';
import { xmasTools, bang, LUX } from './xmas-kit.js';
import { loadProps } from '../props.js';
import { pour, joined } from '../liquids.js';

const TRACK = [
  [-40, 84], [40, 84], [110, 82], [150, 60], [160, 20], [154, -24], [144, -62], [134, -84], [112, -94], [90, -84], [80, -62],
  [70, -30], [40, -14], [0, -20], [-40, -40], [-90, -80], [-136, -92], [-164, -62], [-160, 0], [-164, 50], [-146, 80], [-112, 84],
];
const W = 18, PI = Math.PI, TAU = PI * 2, START = 30;
const TB = { w: 372, d: 256 };
const VAL = { x0: -112, x1: -52, z0: 30 }; // the valley: a notch from the front edge up to z0
const BR = { z: 84, x0: -118, x1: -46 };   // the red bridge carries the road over it
const DEEP = 26;                           // how far the valley floor lies below the table top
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
  wetColors: { water: 0x26282c }, // tracks that wheels carry out of the wet patches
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
    const BL = K.simpleProps ? null : await loadProps('routbreck xmas', K.group); // models made in Blender (_dev/props/routbreck.py); without them the simple version below
    TM.use(BL);
    const put = (name, x, y, z, a = 0) => BL.place(name, x, y, z, { ry: -a, plain: true, mat: BL.thin }); // plain: a simple shape inside the model casts the shadow
    A = { haz: [], tram: null, sig: [], lights: [], prevWarn: false, lift: null, liftY: null, fw: null, riverX: null };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true });
    const lit = (em = 0xffd9a0, k = 0.5) => K.std({ color: 0xffffff, roughness: 0.6, vertexColors: true, emissive: em, emissiveIntensity: k });
    const lamp = (col, k = 2.2) => K.std({ color: col, emissive: col, emissiveIntensity: k, roughness: 0.4 });
    const inValley = (x, z, m = 0) => x > VAL.x0 - m && x < VAL.x1 + m && z > VAL.z0 - m;

    // ---------------- snow over the plateaus, the Pafendall valley cut deep into the table, the road ----------------
    const wood = table({ w: TB.w, d: TB.d, wood: [0x4a4a52, 0x2a2a30, 0x6a6a72], floorA: '#1a1e2a', floorB: '#141822', slab: false });
    const hw = TB.w / 2, hd = TB.d / 2, vw = VAL.x1 - VAL.x0, vd = hd - VAL.z0, vcx = (VAL.x0 + VAL.x1) / 2, vcz = VAL.z0 + vd / 2;
    const sm = (t) => { t = Math.min(1, Math.max(0, t)); return t * t * (3 - 2 * t); };
    // how far the valley lies below the table top at (x, z): a sandstone cliff at the rim, wooded slopes, a flat floor
    const dep = (x, z) => {
      const u = (x - VAL.x0) / vw, v = (z - VAL.z0) / vd, e = Math.min(u, 1 - u);
      const wob = 0.035 * Math.sin(z * 0.13 + (u < 0.5 ? 0 : 2)) + 0.02 * Math.sin(z * 0.31 + x * 0.2);
      return DEEP * (0.24 * sm(e / 0.06) + 0.76 * sm((e - 0.03 + wob * sm(e / 0.1)) / 0.33)) * (0.24 * sm(v / 0.05) + 0.76 * sm((v - 0.02) / 0.26));
    };
    {
      // the table top and its apron in three pieces round the notch
      const under = K.std({ color: 0x2a2a30, roughness: 0.6 });
      for (const [xa, xb, za, zb, ia, ib] of [[-hw, VAL.x0, -hd, hd, 7, 0], [VAL.x1, hw, -hd, hd, 0, 7], [VAL.x0, VAL.x1, -hd, VAL.z0, 0, 0]]) {
        K.mesh(new T.BoxGeometry(xb - xa, 4, zb - za), wood, (xa + xb) / 2, -2.02, (za + zb) / 2, { cast: false });
        const fz = zb === hd ? 7 : 0;
        K.mesh(new T.BoxGeometry(xb - xa - ia - ib, 8, zb - za - 7 - fz), under, (xa + ia + xb - ib) / 2, -8.02, (za + 7 + zb - fz) / 2, { cast: false });
      }
      const sn = TX.mottledTextures(BL ? { size: 512, a: 0xe2eaf7, b: 0xcdd9ec, seed: 5, period: 6, speck: 0.03, bump: 1.6 } : { size: 512, a: 0xdfe8f6, b: 0xc2d0e6, seed: 5, period: 24, bump: 2.2 });
      for (const t of Object.values(sn)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; if (BL) t.repeat.set(3, 2); else t.repeat.set(7, 5); }
      if (BL) sn.normalMap.repeat.set(6, 4);
      const sg = new T.ShapeGeometry(new T.Shape([[-hw + 1, -hd + 1], [hw - 1, -hd + 1], [hw - 1, hd - 1], [VAL.x1, hd - 1], [VAL.x1, VAL.z0], [VAL.x0, VAL.z0], [VAL.x0, hd - 1], [-hw + 1, hd - 1]].map(([x, z]) => new T.Vector2(x, -z))));
      { const uv = sg.attributes.uv, ps = sg.attributes.position; for (let i = 0; i < uv.count; i++) uv.setXY(i, (ps.getX(i) + hw) / TB.w, (ps.getY(i) + hd) / TB.d); }
      sg.rotateX(-PI / 2);
      K.mesh(sg, K.std({ map: sn.map, normalMap: sn.normalMap, normalScale: new T.Vector2(0.8, 0.8), roughness: 0.95 }), 0, 0.02, 0, { cast: false });

      // the valley itself: the ground falls away to the Alzette, DEEP below the plateau
      const vg = new T.PlaneGeometry(vw, vd, 44, 56); vg.rotateX(-PI / 2); vg.translate(vcx, 0, vcz);
      { const ps = vg.attributes.position; for (let i = 0; i < ps.count; i++) ps.setY(i, -dep(ps.getX(i), ps.getZ(i))); vg.computeVertexNormals(); }
      const vc = TX.makeCanvas(384, Math.round((384 * vd) / vw)), g = vc.getContext('2d'), cw = vc.width, ch = vc.height, rr = K.rng(8);
      const gr = g.createLinearGradient(0, 0, cw, 0);
      for (const [o, c] of [[0, '#e4ecf8'], [0.03, '#d2dcea'], [0.05, '#b8965e'], [0.12, '#8a6c48'], [0.17, '#34463c'], [0.3, '#2a3a30'], [0.37, '#a9b9cf'], [0.5, '#c4d1e4']]) { gr.addColorStop(o, c); if (o < 0.5) gr.addColorStop(1 - o, c); }
      g.fillStyle = gr; g.fillRect(0, 0, cw, ch);
      const head = g.createLinearGradient(0, 0, 0, ch * 0.24);
      for (const [o, c] of [[0, '#e4ecf8'], [0.12, '#d2dcea'], [0.2, '#b8965e'], [0.5, '#8a6c48'], [0.7, 'rgba(52,70,60,0.9)'], [1, 'rgba(52,70,60,0)']]) head.addColorStop(o, c);
      g.fillStyle = head; g.fillRect(cw * 0.05, 0, cw * 0.9, ch * 0.24);
      // strata in the cliffs, snow on the ledges, the woods on the slopes
      for (let i = 0; i < 160; i++) { const sd = rr() < 0.5, x = cw * (sd ? 0.05 + rr() * 0.11 : 0.84 + rr() * 0.11), y = rr() * ch; g.fillStyle = rr() < 0.4 ? 'rgba(240,246,255,0.7)' : 'rgba(90,64,40,0.5)'; g.fillRect(x, y, 2 + rr() * 3, 6 + rr() * 16); }
      for (let i = 0; i < 520; i++) { const sd = rr() < 0.5, x = cw * (sd ? 0.16 + rr() * 0.2 : 0.64 + rr() * 0.2), y = ch * (0.1 + rr() * 0.9); g.fillStyle = rr() < 0.3 ? 'rgba(232,240,250,0.75)' : `rgba(${20 + rr() * 26},${46 + rr() * 30},${36 + rr() * 20},0.9)`; g.beginPath(); g.arc(x, y, 2 + rr() * 3.5, 0, TAU); g.fill(); }
      // the Alzette under thin ice, a lane beside it
      const rx = (y) => cw * (0.5 + 0.05 * Math.sin(y * 0.021) + 0.02 * Math.sin(y * 0.05));
      g.lineCap = 'round';
      g.strokeStyle = '#dbe6f4'; g.lineWidth = cw * 0.075; g.beginPath(); for (let y = ch * 0.2; y <= ch; y += 6) g.lineTo(rx(y), y); g.stroke();
      g.strokeStyle = '#1d3a5e'; g.lineWidth = cw * 0.05; g.beginPath(); for (let y = ch * 0.2; y <= ch; y += 6) g.lineTo(rx(y), y); g.stroke();
      g.strokeStyle = 'rgba(160,200,235,0.5)'; g.lineWidth = cw * 0.012; g.beginPath(); for (let y = ch * 0.2; y <= ch; y += 6) g.lineTo(rx(y) - cw * 0.01, y); g.stroke();
      g.strokeStyle = '#8c98ac'; g.lineWidth = cw * 0.012; g.beginPath(); for (let y = ch * 0.24; y <= ch; y += 6) g.lineTo(rx(y) + cw * 0.085, y); g.stroke();
      if (BL) put('valley', 0, 0, 0).castShadow = false; else K.mesh(vg, K.std({ map: TX.toTexture(vc, { wrap: false }), roughness: 0.95 }), 0, 0, 0, { cast: false });
      A.riverX = (z) => VAL.x0 + (rx(((z - VAL.z0) / vd) * ch) / cw) * vw;

      // where the table is cut at the front you see the ground in section; plain walls close the rest underneath
      const earth = K.std({ color: 0x5a4636, roughness: 0.95, side: T.DoubleSide }), fp = [], fi = [], N = 44, low = -DEEP - 6;
      for (let i = 0; i <= N; i++) { const x = VAL.x0 + (vw * i) / N; fp.push(x, -dep(x, hd - 1e-3), hd, x, low, hd); if (i < N) fi.push(i * 2 + 1, i * 2 + 3, i * 2 + 2, i * 2 + 1, i * 2 + 2, i * 2); }
      const fg = new T.BufferGeometry(); fg.setAttribute('position', new T.Float32BufferAttribute(fp, 3)); fg.setIndex(fi); fg.computeVertexNormals();
      if (!BL) K.mesh(fg, earth, 0, 0, 0, { cast: false });
      for (const x of [VAL.x0, VAL.x1]) K.mesh(new T.PlaneGeometry(vd, -low), earth, x, low / 2, vcz, { ry: PI / 2, cast: false });
      K.mesh(new T.PlaneGeometry(vw, -low), earth, vcx, low / 2, VAL.z0, { cast: false });
      K.mesh(new T.PlaneGeometry(vw, vd), earth, vcx, low, vcz, { rx: -PI / 2, cast: false });

      // Pafendall down by the river: little houses with lit windows, firs up the slopes
      const hp = [], wins = [], firs = [], homes = [], hc2 = [0xe8d8b8, 0xd8b8a0, 0xc8d0d8, 0xe0c8a8], rc2 = [0x5a4a52, 0x6a3a32, 0x4a5262];
      for (let i = 0; i < 22; i++) {
        const z = VAL.z0 + vd * (0.3 + 0.68 * rr()), sd = rr() < 0.5 ? -1 : 1, x = A.riverX(z) + sd * (5.5 + rr() * 5), y = -dep(x, z), a = rr() < 0.5 ? 0 : PI / 2;
        if (Math.abs(z - BR.z) < 4 || dep(x, z) < DEEP * 0.93) continue;
        const w = 3 + rr() * 1.6, d = 2.4 + rr() * 0.8, h = 2.2 + rr() * 1.4, ca = Math.cos(a), sa = Math.sin(a);
        if (BL) { // clear of each other, of the lane beside the river and its little bridge
          const off = (x - A.riverX(z)) * sd; if (off < (sd > 0 ? 7.6 : 4.6) || Math.abs(z - 101) < 4.5 || homes.some((o) => Math.hypot(o.x - x, o.z - z) < 5.2)) continue;
          homes.push({ x, y: y - 0.12, z, ry: a, sx: w / 4, sy: h / 3, sz: d / 2.8, color: hc2[i % 4] }); continue;
        }
        hp.push(P(G.box(w, h, d), hc2[i % 4], x, y + h / 2, z, { ry: a }), P(G.cyl(d * 0.72, d * 0.72, w, 3), rc2[i % 3], x, y + h + d * 0.36, z, { ry: a + PI / 2, rz: PI / 2, order: 'ZYX' }));
        for (const k of [-0.25, 0.25]) for (const f of [-1, 1]) wins.push({ x: x + ca * w * k + sa * f * (d / 2 + 0.03), y: y + h * 0.6, z: z - sa * w * k + ca * f * (d / 2 + 0.03), ry: a });
      }
      if (hp.length) toy(hp, matte);
      if (BL) for (const k of [0, 1]) BL.many(`cottage${k + 1}`, homes.filter((_, i) => i % 2 === k), { cell: 0, plain: true });
      else K.instances(new T.BoxGeometry(0.55, 0.7, 0.12), lamp(0xffd27a, 2.4), wins, { cast: false });
      for (let i = 0; i < 150; i++) {
        const z = VAL.z0 + vd * (0.06 + 0.93 * rr()), u = rr() < 0.5 ? 0.13 + rr() * 0.22 : 0.65 + rr() * 0.22, x = VAL.x0 + vw * u, k = 0.8 + rr() * 0.7;
        if (Math.abs(z - BR.z) < W / 2 + 4 && Math.abs(u - 0.5) < 0.34) continue;
        if (BL && (homes.some((o) => Math.hypot(o.x - x, o.z - z) < 4) || (Math.abs(Math.abs(z - BR.z) - 6.5) < 4.5 && Math.abs(Math.abs(u - 0.5) - 0.31) < 0.09) || firs.some((o) => Math.hypot(o.x - x, o.z - z) < 1.7))) continue;
        firs.push({ x, y: -dep(x, z) + 2 * k, z, s: k, color: rr() < 0.3 ? 0xdfeaf4 : rr() < 0.5 ? 0x2c4a3a : 0x24402f });
      }
      if (BL) BL.many('firlow', firs.map((o, i) => ({ x: o.x, y: o.y - 2 * o.s - 0.2, z: o.z, s: o.s * 0.3, ry: i * 2.4 })), { cell: 0, cast: false, mat: BL.thin });
      else K.instances(new T.ConeGeometry(1.3, 4.2, 6), K.std({ color: 0xffffff, roughness: 0.9 }), firs, { colors: true });

      // a parapet round the rim (nobody drives into the valley), and the drop behind it for whatever gets over
      const stone = [], walls = [], zn = BR.z - W / 2 - 2.4, zs = BR.z + W / 2 + 2.4;
      const wall = (xa, za, xb, zb) => {
        const cx = (xa + xb) / 2, cz = (za + zb) / 2, lx = Math.abs(xb - xa) + 1.2, lz = Math.abs(zb - za) + 1.2;
        stone.push(P(G.box(lx, 1.8, lz), 0x9a8a72, cx, 0.9, cz), P(G.box(lx + 0.3, 0.35, lz + 0.3), 0xf2f6fc, cx, 1.95, cz));
        K.box(cx, cz, lx / 2, lz / 2, 0, 3, { mat: 'metal' });
        { const L = Math.max(lx, lz), n = Math.round(L / 6.2), e = lx > lz; for (let i = 0; i < n; i++) { const o = ((i + 0.5) / n - 0.5) * L; walls.push({ x: cx + (e ? o : 0), z: cz + (e ? 0 : o), ry: e ? 0 : PI / 2 + (i % 2) * PI, sx: L / n / 6.2 }); } }
      };
      for (const x of [VAL.x0 - 0.7, VAL.x1 + 0.7]) { wall(x, VAL.z0 - 0.7, x, zn); wall(x, zs, x, hd - 1.6); }
      wall(VAL.x0 - 0.7, VAL.z0 - 0.7, VAL.x1 + 0.7, VAL.z0 - 0.7);
      if (BL) BL.many('parapet', walls, { cell: 0, plain: true }); else toy(stone, matte);
      K.trapdoor(vcx, (VAL.z0 + zn) / 2, vw / 2, (zn - VAL.z0) / 2, 0, true);
      K.trapdoor(vcx, (zs + hd) / 2, vw / 2, (hd - zs) / 2, 0, true);

      const as = TX.mottledTextures({ size: 256, a: 0x363a44, b: 0x2a2e36, seed: 7, period: 7, bump: 1.4 });
      for (const t of Object.values(as)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(1.5, 1); }
      K.ribbon({ mat: K.std({ map: as.map, normalMap: as.normalMap, normalScale: new T.Vector2(0.4, 0.4), roughness: 0.85 }), y: 0.07, vScale: 12 });
      for (const sd of [-1, 1]) K.ribbon({ mat: K.std({ color: 0xf2f2ee, roughness: 0.6 }), width: 0.4, y: 0.085, vScale: 8, offset: sd * (W / 2 - 0.9) });
      startLine(START, 0.1, '#14161c', '#f2f2ee');
      // street lamps along the road
      const lamps = [], sx0 = sAt(TRAM.x, -19), signals = [-1, 1].flatMap((sd) => [-1, 1].map((back) => track.place(sx0 + back * 9, sd * (W / 2 + 2)))); // (no lamp where the lights of the crossing stand)
      edges(new T.SphereGeometry(0.5, 8, 6), lamp(0xffd9a0, 2.6), 16, 1.6, (p) => { if (p.x > BR.x0 - 2 && p.x < BR.x1 + 2 && p.z > 60) return null; if (BL) { if (!signals.some((q) => Math.hypot(q.x - p.x, q.z - p.z) < 5)) lamps.push({ x: p.x, z: p.z }); return null; } return { x: p.x, y: 4.6, z: p.z, color: 0xffffff }; }, { cast: false });
      if (BL) { // lamps with their light on the snow and the road
        BL.many('streetlamp', lamps, { cell: 200, cast: false });
        const hc = TX.makeCanvas(64), hg = hc.getContext('2d'), gr2 = hg.createRadialGradient(32, 32, 0, 32, 32, 32);
        for (const [o, v] of [[0, 1], [0.12, 0.62], [0.3, 0.28], [0.55, 0.09], [0.8, 0.02], [1, 0]]) gr2.addColorStop(o, `rgba(255,255,255,${v})`); hg.fillStyle = gr2; hg.fillRect(0, 0, 64, 64);
        A.puff = TX.toTexture(hc, { wrap: false });
        K.instances(new T.PlaneGeometry(17, 17).rotateX(-PI / 2), new T.MeshBasicMaterial({ map: A.puff, color: 0xffc06a, transparent: true, opacity: 0.42, depthWrite: false, blending: T.AdditiveBlending }), lamps.map((q) => ({ x: q.x, y: 0.12, z: q.z })), { cast: false }).renderOrder = 2;
      } else
      edges(new T.CylinderGeometry(0.14, 0.18, 4.6, 6), K.std({ color: 0x3a3e46, roughness: 0.6 }), 16, 1.6, (p) => (p.x > BR.x0 - 2 && p.x < BR.x1 + 2 && p.z > 60 ? null : { x: p.x, y: 2.3, z: p.z, color: 0xffffff }));
    }

    // ---------------- the Rout Bréck: twin red box girders on four slanting legs that stand in the valley ----------------
    {
      const len = BR.x1 - BR.x0, cx = (BR.x0 + BR.x1) / 2, parts = [], red = 0xc8202a, dark = 0xa81c24, gz = W / 2 - 2.5;
      for (const sd of [-1, 1]) {
        const z = sd * (W / 2 + 1.5);
        parts.push(P(G.box(len, 2.4, 1.6), red, 0, 1.2, z), P(G.box(len, 0.3, 2), dark, 0, 2.5, z));
        for (let x = -len / 2 + 2; x <= len / 2 - 2; x += 7) parts.push(P(G.box(0.4, 1.5, 0.4), 0xd8dee6, x, 3.3, z), P(G.sph(0.42, 6), 0xffe9a8, x, 4.2, z));
        K.box(cx, BR.z + z, len / 2, 0.9, 0, 4, { mat: 'metal' });
        // the girder under the deck, and this side's two legs: feet on the slope, heads under the deck
        parts.push(P(G.box(len, 3, 2.6), red, 0, -1.9, sd * gz));
      }
      parts.push(P(G.box(len, 0.5, W + 4.6), dark, 0, -0.22, 0));
      for (const bank of [-1, 1]) {
        const xf = bank < 0 ? VAL.x0 + vw * 0.19 : VAL.x1 - vw * 0.19, xt = bank < 0 ? VAL.x0 + vw * 0.39 : VAL.x1 - vw * 0.39;
        const yf = -dep(xf, BR.z) - 0.6, yt = -3.2, L = Math.hypot(xt - xf, yt - yf), a = Math.atan2(yt - yf, xt - xf);
        for (const sd of [-1, 1]) parts.push(P(G.box(L, 2, 2), red, (xf + xt) / 2 - cx, (yf + yt) / 2, sd * gz, { rz: a }), P(G.box(4.4, 2.2, 4.4), 0x9a9ea6, xf - cx, yf + 0.3, sd * gz));
        for (const f of [0.3, 0.72]) parts.push(P(G.box(1.1, 1.1, gz * 2), dark, xf + (xt - xf) * f - cx, yf + (yt - yf) * f, 0));
      }
      if (BL) put('bridge', cx, 0, BR.z); else toy(parts, K.std({ color: 0xffffff, roughness: 0.5, vertexColors: true, emissive: 0xc8202a, emissiveIntensity: 0.12 }), cx, 0, BR.z);
      if (!BL) K.mesh(new T.PlaneGeometry(len, W + 4.6), K.std({ color: 0x8a1820, roughness: 0.8 }), cx, 0.05, BR.z, { rx: -PI / 2, cast: false });
      for (const [x, lat, rad, ang] of [[-96, -3, 5.4, 0.2], [-66, 3.5, 5, -0.3], [76, -30, 5, 1.2]]) {
        const p = track.place(sAt(x, x > 0 ? -44 : BR.z), x > 0 ? 2 : lat);
        const sp = K.spill(p.x, p.z, rad, K.phys({ color: 0x9fc4de, roughness: 0.05, metalness: 0.1, clearcoat: 1, clearcoatRoughness: 0.05, transparent: true, opacity: 0.6 }), { lump: 0.5, stretch: 1.7, angle: ang, thick: 0.05, y: 0.1 });
        K.surface('slick', { poly: sp.poly, liquid: 'water' });
        if (BL) { sp.mesh.removeFromParent(); pour(K, [{ poly: joined([sp.poly], p.x, p.z, 90, 0), x: p.x, z: p.z, y: 0.09, h: 0.16, near: true }], 'water', { look: 'splash', color: 0xcfe6ff, envMapIntensity: 1.2 }); }
      }
      TM.flat(-12, 110, 46, 9, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#5a6a8a'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.86)}px "Lilita One", sans-serif`;
        if (BL) { // trodden into the snow: a bright rim thrown up round the letters, shadow inside along one edge
          const say = (dx = 0, dy = 0) => g.fillText('ROUT BRÉCK', w / 2 + dx, h * 0.55 + dy, w * 0.94), u = h / 100;
          g.lineJoin = 'round'; g.strokeStyle = 'rgba(250,252,255,0.95)'; g.lineWidth = 7 * u; g.strokeText('ROUT BRÉCK', w / 2, h * 0.55, w * 0.94);
          g.fillStyle = '#4a1420'; say(); g.globalCompositeOperation = 'source-atop'; g.save(); g.fillStyle = '#a81c2c'; g.filter = `blur(${1.2 * u}px)`; say(2.6 * u, 3.2 * u); g.restore(); g.globalCompositeOperation = 'source-over';
        } else g.fillText('ROUT BRÉCK', w / 2, h * 0.55, w * 0.96); }, { y: 0.05, px: BL ? 1024 : 384 }).material.transparent = true;
    }

    // ---------------- the tram: rails, two stops, the crossing ----------------
    {
      const len = TRAM.zS - TRAM.zN + 34, cz = (TRAM.zS + TRAM.zN) / 2;
      const rc = TX.makeCanvas(64, 64), rg = rc.getContext('2d');
      rg.fillStyle = '#4a4e56'; rg.fillRect(0, 0, 64, 64); rg.fillStyle = '#c8ccd4'; rg.fillRect(12, 0, 5, 64); rg.fillRect(47, 0, 5, 64); rg.fillStyle = '#2a2e36'; for (let i = 0; i < 4; i++) rg.fillRect(4, i * 16 + 5, 56, 4);
      if (BL) BL.many('rails', Array.from({ length: 11 }, (_, i) => ({ x: TRAM.x, y: 0.05, z: cz + (i - 5) * 18 })), { cell: 0, cast: false });
      else K.mesh(new T.PlaneGeometry(4.4, len), K.std({ map: TX.toTexture(rc, { repeat: [1, len / 6] }), roughness: 0.7 }), TRAM.x, 0.09, cz, { rx: -PI / 2, cast: false });
      const car = (z, nose) => [P(G.rbox(4, 4.4, 9.4, 0.8), 0xe8ecf2, 0, 2.9, z), P(G.box(4.06, 1.5, 8.6), 0x1c2a4a, 0, 3.8, z), P(G.box(4.08, 0.4, 9.2), LUX.red, 0, 1.5, z), P(G.box(4.08, 0.3, 9.2), LUX.blue, 0, 1.05, z), P(G.sph(0.4, 6), 0xfff6e0, -1.1, 1.8, z + nose * 4.8), P(G.sph(0.4, 6), 0xfff6e0, 1.1, 1.8, z + nose * 4.8)];
      const g = new T.Group(); K.add(g);
      if (BL) g.add(put('tram', 0, 0, 0, PI / 2)); else g.add(new T.Mesh(TM.geoOf([...car(-10, -1), ...car(0, 0), ...car(10, 1), P(G.box(0.3, 2.2, 0.3), 0x1d1d1d, 0, 6.2, 0), P(G.box(0.2, 0.2, 5), 0x1d1d1d, 0, 7.3, 0)]), K.std({ color: 0xffffff, roughness: 0.4, vertexColors: true, emissive: 0xfff0d0, emissiveIntensity: 0.22 })));
      g.children[0].castShadow = true;
      A.tram = { g, sh: K.contact(TRAM.x, TRAM.zS, 4, 17, 0.42) };
      K.mover({ mat: 'metal', type: 'box', hw: TRAM.hw, hd: TRAM.hd, h: 8 }, (t) => ({ x: TRAM.x, z: tramZ(t), angle: PI / 2 }));
      for (const [z, sd] of [[TRAM.zS, 1], [TRAM.zN, -1]]) {
        if (BL) put('tramstop', TRAM.x + 6.4, 0, z + sd * 2);
        else toy([P(G.box(7, 0.6, 22), 0x8a8e96, 0, 0.3, 0), P(G.box(0.4, 6, 0.4), 0x3a3e46, 2.4, 3.3, -8), P(G.box(0.4, 6, 0.4), 0x3a3e46, 2.4, 3.3, 8), P(G.box(4.4, 0.4, 20), 0x8ad0ff, 1.2, 6.4, 0), P(G.box(0.3, 2.4, 3), LUX.red, 2.4, 3.6, 0)], lit(0x8ad0ff, 0.2), TRAM.x + 6.4, 0, z + sd * 2);
        K.box(TRAM.x + 6.4, z + sd * 2, 3.5, 11, 0, 7, { mat: 'glass' });
      }
      const zc = -19, s = sAt(TRAM.x, zc), rp = track.at(s);
      const busy = (t) => Math.abs(tramZ(t) - rp.z) < TRAM.hw + W / 2 + 4;
      A.haz.push({ s, lo: -W / 2, hi: W / 2, warn: 'Tram crossing', busy });
      A.cross = { s, busy, x: rp.x, z: rp.z };
      const posts = [];
      for (const sd of [-1, 1]) for (const back of [-1, 1]) {
        const q = track.place(s + back * 9, sd * (W / 2 + 2));
        if (BL) { posts.push({ x: q.x, z: q.z }); K.circle(q.x, q.z, 0.6, 7, { mat: 'metal' }); continue; }
        toy([P(G.cyl(0.3, 0.4, 6, 6), 0xf2f2ee, 0, 3, 0), P(G.box(2.2, 2.2, 0.8), 0x1d1d1d, 0, 6.4, 0)], paint, q.x, 0, q.z);
        A.sig.push(K.mesh(new T.SphereGeometry(0.7, 8, 6), lamp(0xff2a1a, 0), q.x, 6.4, q.z + 0.5, { cast: false })); K.circle(q.x, q.z, 0.6, 7, { mat: 'metal' });
      }
      if (BL) { // two lamps in each, flashing in turn, and their red light on the ground
        BL.many('crosslight', posts, { cell: 0 });
        for (const e of [-1, 1]) A.sig.push(K.mesh(TM.geoOf(posts.map((q) => new T.SphereGeometry(0.44, 12, 8).scale(1, 1, 0.5).translate(q.x + e * 0.62, 5.2, q.z + 0.3))), lamp(0xff2a1a, 0), 0, 0, 0, { cast: false }));
        A.alarm = K.mesh(TM.geoOf(posts.map((q) => new T.PlaneGeometry(14, 14).rotateX(-PI / 2).translate(q.x, 0.13, q.z + 2.5))), new T.MeshBasicMaterial({ map: A.puff, color: 0xff2a14, transparent: true, opacity: 0, depthWrite: false }), 0, 0, 0, { cast: false });
        A.alarm.renderOrder = 2; A.alarm.visible = false;
      }
    }

    // ---------------- Kirchberg: the roundabout and its sculpture, the Philharmonie, MUDAM, the towers, the dome ----------------
    {
      const rx = 112, rz = -62;
      if (BL) { put('island', rx, 0.02, rz).castShadow = false; put('sculpture', rx, 0.15, rz); }
      if (!BL) K.mesh(new T.CircleGeometry(19, 40), K.std({ color: 0xe6eef8, roughness: 0.95 }), rx, 0.05, rz, { rx: -PI / 2, cast: false });
      if (!BL) K.mesh(new T.RingGeometry(18.4, 19.6, 48), K.std({ color: 0x8a8e96, roughness: 0.7 }), rx, 0.06, rz, { rx: -PI / 2, cast: false });
      if (!BL) toy([P(G.box(1, 26, 7), 0x8a4a2a, -3, 13, 0, { rz: 0.07, ry: 0.4 }), P(G.box(1, 28, 7), 0x7a4024, 3, 14, 1, { rz: -0.06, ry: -0.5 }), P(G.box(1, 24, 7), 0x9a542e, 0, 12, -3, { rx: 0.06, ry: 1.5 })], matte, rx, 0, rz);
      K.circle(rx, rz, 6, 28, { mat: 'metal' }); K.contact(rx, rz, 10, 10, 0.5);
      // the Philharmonie: a ring of slim white columns round a lit hall
      const px = -44, pz = -96, cols = [];
      for (let i = 0; i < 46; i++) { const a = (i / 46) * TAU; cols.push({ x: px + Math.cos(a) * 21, y: 6.5, z: pz + Math.sin(a) * 12.5 }); }
      if (BL) put('philharmonie', px, 0, pz);
      else K.instances(new T.CylinderGeometry(0.32, 0.32, 13, 6), K.std({ color: 0xf6f8fc, roughness: 0.4, emissive: 0xffffff, emissiveIntensity: 0.15 }), cols);
      if (!BL) toy([P(G.cyl(1, 1, 11, 28), 0xffe2b0, 0, 5.5, 0, { sx: 17, sz: 9.5 }), P(G.cyl(1, 1, 0.8, 32), 0xf6f8fc, 0, 13.4, 0, { sx: 22.5, sz: 14 }), P(G.cyl(1, 1, 0.5, 32), 0xdfe4ec, 0, 0.25, 0, { sx: 23, sz: 14.5 })], lit(0xffc890, 0.55), px, 0, pz);
      K.box(px, pz, 21, 12.5, 0, 14); K.contact(px, pz, 25, 16, 0.45);
      // MUDAM: honey limestone on the plan of the old fort (a hall, two wings opening like an arrow head), glass
      // lanterns on the roofs; in front of it the Dräi Eechelen, the fort's three round towers with their golden acorns
      {
        const mx = 49, mz = -100, st = 0xdcc390, st2 = 0xc9ae7a, gl = 0xa9defa, fr = 0x3a4250, wall = [], glass = [];
        wall.push(P(G.box(18, 9, 13), st, 0, 4.5, -2), P(G.box(18.6, 0.5, 13.6), st2, 0, 9.25, -2), P(G.box(9, 5.5, 5), st, 0, 2.75, -10.5), P(G.box(5, 4.4, 0.4), fr, 0, 2.2, 4.55));
        for (const sd of [-1, 1]) {
          const a = -sd * 0.45, ca = Math.cos(a), sa = Math.sin(a), ex = sd * 13 + ca * sd * 6.2, ez = 5 - sa * sd * 6.2;
          wall.push(P(G.box(19, 7, 8), st, sd * 13, 3.5, 5, { ry: a }), P(G.box(19.6, 0.5, 8.6), st2, sd * 13, 7.25, 5, { ry: a }));
          for (const k of [-0.3, 0, 0.3]) wall.push(P(G.box(1.5, 3.2, 0.3), fr, sd * 13 + ca * 19 * k + sa * 4.05, 3.2, 5 - sa * 19 * k + ca * 4.05, { ry: a }));
          glass.push(P(G.box(5, 1.6, 5), gl, ex, 8.3, ez, { ry: a }), P(G.cone(3.6, 4.4, 4), gl, ex, 11.3, ez, { ry: a + PI / 4 }));
        }
        // the great lantern over the hall: a glass tower with a pointed glass roof
        glass.push(P(G.box(7, 9, 7), gl, 0, 14, -2), P(G.cone(5.1, 8.5, 4), gl, 0, 22.75, -2, { ry: PI / 4 }));
        for (const [x, z] of [[-3.5, -3.5], [3.5, -3.5], [-3.5, 3.5], [3.5, 3.5]]) wall.push(P(G.box(0.35, 9, 0.35), fr, x, 14, z - 2));
        for (const y of [12.5, 15.5, 18.5]) wall.push(P(G.box(7.3, 0.25, 7.3), fr, 0, y, -2));
        // the three acorns
        const dz = 20;
        wall.push(P(G.box(22, 3.4, 1.8), 0xc2a878, 0, 1.7, dz), P(G.box(22.4, 0.3, 2.2), 0xf2f6fc, 0, 3.55, dz));
        for (const x of [-9, 0, 9]) {
          wall.push(P(G.cyl(3, 3.4, 7, 16), 0xc8ae7e, x, 3.5, dz + (x ? 0 : 2.2)), P(G.cone(3.5, 3.6, 16), 0x4a5262, x, 8.8, dz + (x ? 0 : 2.2)), P(G.cone(3.6, 0.5, 16), 0xf2f6fc, x, 7.3, dz + (x ? 0 : 2.2)));
          wall.push(P(G.sph(0.8, 10), 0xe9bd3a, x, 11.2, dz + (x ? 0 : 2.2), { sy: 1.35 }), P(G.cyl(0.9, 0.75, 0.5, 10), 0xb8902a, x, 10.5, dz + (x ? 0 : 2.2)));
          for (const a of [-0.5, 0.5]) wall.push(P(G.box(0.7, 1.4, 0.2), 0xffd27a, x + Math.sin(a) * 3.2, 4.4, dz + (x ? 0 : 2.2) + Math.cos(a) * 3.2, { ry: a }));
        }
        if (BL) put('mudam', mx, 0, mz); else toy(wall, matte, mx, 0, mz);
        if (!BL) toy(glass, K.std({ color: 0xffffff, roughness: 0.15, metalness: 0.2, vertexColors: true, emissive: 0x9ad8ff, emissiveIntensity: 0.55 }), mx, 0, mz);
        K.box(mx, mz + 1.5, 23.5, 10.5, 0, 14); K.box(mx, mz + dz + 1, 12.6, 4.2, 0, 10); K.contact(mx, mz + 6, 28, 20, 0.45);
      }
      // the court's three golden towers, at the back: slabs behind a golden mesh, a few floors still lit
      {
        const fc = TX.makeCanvas(128, 512), g = fc.getContext('2d'), ec = TX.makeCanvas(128, 512), e = ec.getContext('2d'), rr = K.rng(31);
        const gr = g.createLinearGradient(0, 0, 128, 0); gr.addColorStop(0, '#b8902e'); gr.addColorStop(0.5, '#e2bd58'); gr.addColorStop(1, '#b8902e');
        g.fillStyle = gr; g.fillRect(0, 0, 128, 512); e.fillStyle = '#000'; e.fillRect(0, 0, 128, 512);
        for (let y = 6; y < 500; y += 15) for (let x = 6; x < 122; x += 10) {
          const on = rr() < 0.16;
          g.fillStyle = on ? '#fff0c0' : `rgba(70,50,14,${0.5 + rr() * 0.25})`; g.fillRect(x, y, 7, 10);
          if (on) { e.fillStyle = '#ffdc90'; e.fillRect(x, y, 7, 10); }
        }
        g.fillStyle = 'rgba(255,236,170,0.55)'; for (let x = 4; x < 128; x += 10) g.fillRect(x, 0, 1.4, 512);
        g.fillStyle = 'rgba(90,64,16,0.6)'; for (let y = 2; y < 512; y += 15) g.fillRect(0, y, 128, 2);
        if (BL) put('court', 166, 0, -109);
        for (const [x, z, h] of [[168, -112, 46], [154, -118, 38], [176, -98, 32]]) {
          K.box(x, z, 5.6, 4.6, 0.2, h, { mat: 'glass' }); if (BL) continue;
          const rep = { repeat: [1, h / 46] };
          K.mesh(new T.BoxGeometry(10, h, 8), K.std({ map: TX.toTexture(fc, rep), emissive: 0xffffff, emissiveMap: TX.toTexture(ec, rep), emissiveIntensity: 0.9, roughness: 0.35, metalness: 0.45 }), x, h / 2 + 1.2, z, { ry: -0.2 });
          toy([P(G.box(11.2, 1.2, 9.2), 0x4a3a1e, 0, 0.6, 0), P(G.box(10.5, 0.7, 8.5), 0x8a6a2a, 0, h + 1.55, 0), P(G.box(6, 1.6, 4.4), 0x6a5220, 0, h + 2.6, 0)], matte, x, 0, z, 0.2);
        }
      }
      // d'Coque: the sports hall under its shell roofs, three of them overlapping, glazed and lit at the front
      {
        const roof = [], front = [], cols = [0xb4c6c0, 0x98aea8];
        const shell = (sx, sz, R, a) => {
          const n = 9, p0 = PI - 0.22, dp = (PI + 0.44) / n, ca = Math.cos(a), sa = Math.sin(a), at = (x, z) => [sx + x * ca + z * sa, sz - x * sa + z * ca];
          for (let i = 0; i < n; i++) roof.push(P(new T.SphereGeometry(R * (i % 2 ? 0.965 : 1), 3, 8, p0 + i * dp, dp, 0, PI / 2), cols[i % 2], sx, 0.6, sz, { ry: a, sy: 0.52 }));
          front.push(P(new T.CircleGeometry(R * 0.95, 28, 0, PI), 0xffe2b0, sx, 0.6, sz, { ry: a, sy: 0.52 }));
          for (let k = -3; k <= 3; k++) { const x = (k * R) / 4, h = 0.52 * 0.95 * Math.sqrt(R * R - x * x) - 0.2, [wx, wz] = at(x, 0.12); roof.push(P(G.box(0.28, h, 0.28), 0x4a5660, wx, 0.6 + h / 2, wz, { ry: a })); }
          { const [wx, wz] = at(0, 0.12); roof.push(P(G.box(R * 1.7, 0.28, 0.28), 0x4a5660, wx, 0.6 + R * 0.2, wz, { ry: a }), P(G.cyl(R + 1.2, R + 1.2, 0.6, 32), 0xdfe4ec, ...((q) => [q[0], 0.3, q[1]])(at(0, -R * 0.36)), { ry: a, sz: 0.66 })); }
          { const [bx, bz] = at(0, -R * 0.38); K.box(bx, bz, R + 0.4, R * 0.66, -a, R * 0.5 + 2); K.contact(bx, bz, R + 4, R * 0.8 + 3, 0.45, -a); }
        };
        shell(104, 28, 11, -0.35); shell(69, 29, 10, 0.4); shell(86, 37, 17, 0);
        if (BL) put('coque', 86, 0, 32);
        else toy(roof, K.std({ color: 0xffffff, roughness: 0.5, metalness: 0.25, vertexColors: true, side: T.DoubleSide }));
        if (!BL) toy(front, K.std({ color: 0xffffff, roughness: 0.4, vertexColors: true, emissive: 0xffc890, emissiveIntensity: 0.75 }));
      }
      for (const [x, z, h] of [[52, 46, 14], [-20, 34, 12], [128, 18, 12], [-136, -30, 12], [-20, -70, 10]]) if (X.clear(K, x, z, h * 0.36) && !inValley(x, z, 6)) { toy(X.fir(h), matte, x, 0, z); A.lights.push(X.firLights(K, x, z, h, 40)); K.circle(x, z, h * 0.08, h, { mat: 'wood' }); K.contact(x, z, h * 0.4, h * 0.4, 0.35); }
      // the old town side: gabled houses with lit windows
      const house = (w, d, h, col, roof) => [P(G.box(w, h, d), col, 0, h / 2, 0), P(G.cyl(d * 0.72, d * 0.72, w, 3), roof, 0, h + d * 0.36, 0, { ry: PI / 2, rz: PI / 2, order: 'ZYX' }), P(G.box(1.2, 1.6, 0.2), 0xffd27a, -w * 0.22, h * 0.6, d / 2 + 0.05), P(G.box(1.2, 1.6, 0.2), 0xffd27a, w * 0.22, h * 0.6, d / 2 + 0.05)];
      const hc = [0xe8d8b8, 0xd8b8a0, 0xc8d0d8, 0xe0c8a8, 0xd0c0b0];
      let n = 0; const town = [];
      for (const [x, z] of [[-134, 24], [-136, 46], [-132, -8], [-176, 100], [-160, 112], [-134, 112], [-130, -46], [-176, -112], [-150, -116], [-60, 6], [-38, 14]]) {
        if (!X.clear(K, x, z, 8) || inValley(x, z, 8)) continue;
        const w = r.range(9, 13), d = r.range(7, 9), h = r.range(6, 10), a = r.pick([0, 0, PI / 2]);
        const tile = r.pick([0x5a4a52, 0x6a3a32, 0x4a5262]);
        if (BL) town.push({ x, z, ry: -a, sx: w / 11, sy: h / 8, sz: d / 8, color: hc[n % 5] }); else toy(house(w, d, h, hc[n % 5], tile), lit(0xffc070, 0.12), x, 0, z, a);
        K.box(x, z, w / 2, d / 2, a, h + 4); K.contact(x, z, w * 0.7, d * 0.8, 0.4, a); n++;
      }
      if (BL) for (const k of [0, 1, 2]) BL.many(`house${k + 1}`, town.filter((_, i) => i % 3 === k), { cell: 200, plain: true });
    }

    // ---------------- the Pafendall lift: a glass tower that stands in the valley, a footbridge out to it from the rim ----------------
    {
      const lx = -82, lz = VAL.z0 + 15, foot = -dep(lx, lz), top = 6.5, h = top - foot, frame = [], fr = 0x4a5260;
      for (const [x, z] of [[-3, -3], [3, -3], [-3, 3], [3, 3]]) frame.push(P(G.box(0.5, h, 0.5), fr, x, foot + h / 2, z));
      for (let y = foot + 4; y < top - 1; y += 5) frame.push(P(G.box(6.5, 0.3, 0.3), fr, 0, y, -3), P(G.box(6.5, 0.3, 0.3), fr, 0, y, 3), P(G.box(0.3, 0.3, 6.5), fr, -3, y, 0), P(G.box(0.3, 0.3, 6.5), fr, 3, y, 0));
      frame.push(P(G.box(7.4, 1, 7.4), 0x3a3e46, 0, top + 0.5, 0), P(G.box(7, 1.4, 7), 0x8a8e96, 0, foot + 0.4, 0));
      // the footbridge from the parapet to the tower: deck, glass sides, a strut underneath
      const bl = lz - 3 - VAL.z0 + 1.4, bz = -3 - bl / 2;
      frame.push(P(G.box(3.6, 0.5, bl), 0x8a8e96, 0, 0.5, bz), P(G.box(0.4, 0.4, bl * 0.8), fr, 0, -2.2, bz - bl * 0.08, { rx: 0.32 }));
      for (const sd of [-1, 1]) frame.push(P(G.box(0.2, 0.25, bl), fr, sd * 1.8, 2.3, bz));
      if (BL) put('lift', lx, 0, lz); else toy(frame, matte, lx, 0, lz);
      const glass = [P(G.box(5.7, h - 1, 5.7), 0xa9defa, 0, foot + h / 2, 0)];
      for (const sd of [-1, 1]) glass.push(P(G.box(0.12, 1.5, bl), 0xa9defa, sd * 1.8, 1.5, bz));
      toy(glass, K.std({ color: 0xffffff, roughness: 0.15, vertexColors: true, transparent: true, opacity: 0.38, emissive: 0x9ad8ff, emissiveIntensity: 0.3, depthWrite: false }), lx, 0, lz, 0, { cast: false });
      A.lift = BL ? put('liftcab', lx, 0, lz) : K.mesh(new T.BoxGeometry(4.2, 4.6, 4.2), lamp(0xffe2b0, 1.4), lx, 0, lz, { cast: false });
      if (BL) A.lift.castShadow = false;
      A.liftY = [foot + 3.2, 3.1];
    }

    // ---------------- snow heaps, the new year in gold, rockets ----------------
    const lie = []; // (the models draw the lying snow themselves, all in one go, clear of the letters)
    X.snowfall(K, [-182, 182, -124, 124], { flakes: 80, heaps: 130, margin: 3.5, swept: (x, z) => lie.push([x, z]) > 0, ok: (x, z) => !inValley(x, z, 4) && Math.abs(x - TRAM.x) > 6 && Math.hypot(x - 112, z + 62) > 22 });
    if (BL) { const heaps = lie.slice(-130).filter(([x, z]) => !(x > -38 && x < 14 && z > 102)).map(([x, z], i) => { const s = 0.7 + (i * 0.618) % 1 * 1.3; return { x, y: 0.02, z, s, sy: (0.25 + (i * 0.381) % 1 * 0.2) / s, ry: i * 2.4 }; }); for (const k of [0, 1]) BL.many(`heap${k + 1}`, heaps.filter((_, i) => i % 2 === k), { cast: false, cell: 0 }); }
    { const sp = X.freeSpot(K, [[40, 40], [-10, 56], [120, 40], [-140, -60]], 13); if (sp && !inValley(sp[0], sp[1], 14)) X.yearSign(K, sp[0], sp[1]); }
    A.fw = X.fireworks(K, [[-82, 40, 70], [60, 44, -60], [130, 38, 10], [-30, 42, -100], [-140, 36, -20], [20, 40, 30], [150, 46, -100]], { every: 1.4, spread: 22, size: 0.9 });

    // ---------------- cones and snowballs to shove ----------------
    for (const [x, z, kind] of [[10, 84], [90, 82, 1], [156, 40], [150, -44, 1], [74, -44], [20, -16, 1], [-66, -60], [-150, -80, 1], [-162, 30]]) {
      const p = track.place(sAt(x, z), r.range(-6, 6));
      const rad = kind ? r.range(1.5, 2.1) : 1.4;
      const m = BL ? K.add(new T.Group().add(BL.mesh(kind ? 'snowball' : 'cone'))) : K.add(new T.Mesh(kind ? new T.IcosahedronGeometry(rad, 1) : TM.geoOf([P(G.cone(1.1, 3.2, 12), 0xff6a1a, 0, 1.7, 0), P(G.cyl(1.02, 1.02, 0.5, 12), 0xf7f2ea, 0, 1.6, 0, { sx: 0.62, sz: 0.62 }), P(G.box(2.6, 0.3, 2.6), 0xff6a1a, 0, 0.15, 0)]), kind ? K.std({ color: 0xf6f9ff, roughness: 0.95 }) : paint));
      if (BL && kind) m.children[0].scale.setScalar(rad);
      K.physics.addDynamic({ x: p.x, z: p.z, r: rad, m: 0.3, h: 3, mesh: m, friction: kind ? 2.4 : 5, baseY: kind ? rad : 0, slide: !kind, mat: kind ? 'soft' : 'plastic' });
    }
    TM.settle();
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
    if (A.alarm) A.alarm.visible = warn, A.alarm.material.opacity = 0.5 + 0.3 * Math.sin(time * 19);
    A.lift.position.y = (A.liftY[0] + A.liftY[1]) / 2 + ((A.liftY[1] - A.liftY[0]) / 2) * Math.sin(time * 0.5);
    for (const l of A.lights) l.twinkle(time);
    A.fw.animate(time);
  },
};
