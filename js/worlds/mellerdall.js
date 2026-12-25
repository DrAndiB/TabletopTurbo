// World: Mëllerdall Icefall (Gudde Rutsch!, Silvester Cup 3 of 4). Luxembourg's Little Switzerland in deep winter,
// built as a bobsleigh run: an ice channel between banks of snow winds through the sandstone rocks of the
// Mëllerdall, past the Schiessentümpel with its three falls frozen under the stone bridge. Bobsleighs drift it
// (tap the brake while steering). Blocks of ice drop from the overhangs onto one half of the run (their shadow
// grows first), there is a snow kicker, and darker patches where the ice is bare and slick.
import { tmTools, blast, mod, ss, cueOK } from './timemachine-kit.js';
import { xmasTools } from './xmas-kit.js';
import { loadProps } from '../props.js';

const TRACK = [
  [-118, 90], [-60, 92], [-6, 76], [44, 92], [104, 86], [148, 60], [158, 10], [156, -50], [136, -90], [98, -96], [70, -66],
  [40, -34], [2, -52], [-20, -88], [-60, -100], [-112, -92], [-152, -64], [-160, -12], [-148, 24], [-158, 54], [-146, 78],
];
const W = 15, PI = Math.PI, TAU = PI * 2, START = 30;
const TB = { w: 372, d: 256 };
// ice that falls from the overhangs: every `period` seconds a block comes down, lies there a moment and breaks up
const ICE = { period: 9, warn: 1.5, lie: 2.0, r: 3.3 };
const iceU = (t, ph) => mod(t - ph, ICE.period);

let A = null;

export default {
  id: 'mellerdall',
  name: 'Mëllerdall Icefall',
  blurb: 'A bobsleigh run through the sandstone gorges of the Mëllerdall: drift the ice, dodge what falls.',
  vehicle: 'bob',
  seed: 3012,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -TB.w / 2, maxX: TB.w / 2, minZ: -TB.d / 2, maxZ: TB.d / 2 },
  fallOffEdges: true,
  floorY: -76,
  offCourse: 16,
  offroad: { kind: 'slow', margin: 1.5 },
  snow: true,
  skidColor: 0x8ab0d0,
  dustColor: 0xf4f8ff,
  dust: {
    normal: { color: 0xf4f8ff, size: 0.7, life: 0.45, up: 2.2, grav: 8, alpha: 0.45, grow: 1.6, rate: 0.9 },
    slow: { color: 0xf4f8ff, size: 1.0, life: 0.55, up: 3, grav: 9, alpha: 0.7, grow: 2, rate: 1.6 },
    slick: { color: 0xc8e6ff, size: 0.6, life: 0.45, up: 3, grav: 26, alpha: 0.6, grow: 1, rate: 1.6 },
  },
  lighting: {
    sunDir: [-0.62, 0.72, 0.4], sunColor: 0xffe6c4, sunIntensity: 2.9,
    hemiSky: 0xbcd2f6, hemiGround: 0x8a8e9e, hemiIntensity: 0.72,
    envIntensity: 0.5, exposure: 1.0, background: 0x1c2230, shadowRadius: 2.4,
  },
  noGrid(track) { return A && A.falls ? A.falls.map((f) => [f.s - 22, f.s + 10]) : [-6, 44].map((x) => { const s = track.nearest(x, x < 0 ? 76 : 92).s; return [s - 22, s + 10]; }); },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, wedge, table, startLine, edges, sAt } = TM;
    const X = xmasTools(TM);
    const BL = K.simpleProps ? null : await loadProps('mellerdall xmas', K.group); TM.use(BL);
    A = { haz: [], falls: [], prev: [] };
    const matte = K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true });
    const rock = K.std({ color: 0xffffff, roughness: 0.95, vertexColors: true, flatShading: true });
    const ice = K.phys({ color: 0xbfe2f6, roughness: 0.08, metalness: 0.05, clearcoat: 1, clearcoatRoughness: 0.08, transparent: true, opacity: 0.88 });

    // ---------------- snow, the ice channel, its banks ----------------
    table({ w: TB.w, d: TB.d, wood: [0x6a5a4a, 0x3a3028, 0x8a7a66], floorA: '#3a4050', floorB: '#2a303c' });
    const stand = []; // what the snow drifts against: [x, z, radius]
    // drifted snow: flat along the run and round the pool, up to 1.6 high elsewhere
    const drift = (x, z) => 0.5 + 0.3 * Math.sin(x * 0.045 + 1.4 * Math.sin(z * 0.034 + 2)) * Math.sin(z * 0.052 + 1.2 * Math.sin(x * 0.031)) + 0.13 * Math.sin(x * 0.13 + 1.1 * Math.sin(z * 0.09)) + 0.07 * Math.sin(z * 0.21 + x * 0.08);
    const snowY = (x, z) => {
      const e = track.distTo(x, z).dist - W / 2 - 2.6, rim = Math.min(TB.w / 2 - Math.abs(x), TB.d / 2 - Math.abs(z)), pool = Math.hypot((x - 18) / 31, (z - 42) / 20);
      return 0.02 + ss(0, 9, e) * ss(-1, 6, rim) * ss(0.95, 1.35, pool) * (0.25 + 1.35 * Math.max(0, drift(x, z)));
    };
    if (BL) {
      // the run: polished ice with the grooves of the runners, scratches and frosted edges
      const cw = 512, ch = 1024, c = TX.makeCanvas(cw, ch), g = c.getContext('2d'), rr = K.rng(4), px = cw / W;
      const gr = g.createLinearGradient(0, 0, cw, 0); [[0, '#f2f8fc'], [0.05, '#c2dff0'], [0.16, '#8fc0de'], [0.5, '#a9d3ea'], [0.84, '#8fc0de'], [0.95, '#c2dff0'], [1, '#f2f8fc']].forEach(([o, q]) => gr.addColorStop(o, q));
      g.fillStyle = gr; g.fillRect(0, 0, cw, ch);
      const wrap = (fn) => { for (const o of [-ch, 0, ch]) { g.save(); g.translate(0, o); fn(); g.restore(); } };
      for (let i = 0; i < 46; i++) { const x = rr() * cw, y = rr() * ch, q = 30 + rr() * 90, col = i % 3 ? '255,255,255' : '70,130,175', al = 0.05 + rr() * 0.09, st = 1.6 + rr() * 2; wrap(() => { g.translate(x, y); g.scale(1, st); const b = g.createRadialGradient(0, 0, 0, 0, 0, q); b.addColorStop(0, `rgba(${col},${al})`); b.addColorStop(1, `rgba(${col},0)`); g.fillStyle = b; g.fillRect(-q, -q, 2 * q, 2 * q); }); }
      const curve = (x0, a1, a2, p1, p2) => (y) => x0 + a1 * Math.sin((y / ch) * TAU + p1) + a2 * Math.sin((y / ch) * TAU * 2 + p2);
      for (let k = 0; k < 7; k++) { // pairs of grooves, 1.24 apart like the runners of the sleighs
        const f = curve(cw * (0.2 + 0.6 * rr()), 14 + rr() * 30, 5 + rr() * 12, rr() * 6, rr() * 6), strong = 0.25 + rr() * 0.4;
        for (const o of [-0.62, 0.62]) for (const [d, q, lw] of [[0, `rgba(58,112,156,${strong})`, 2.4], [1.9, `rgba(255,255,255,${strong})`, 1.4]]) { g.strokeStyle = q; g.lineWidth = lw; g.beginPath(); for (let y = -8; y <= ch + 8; y += 8) { const x = f(y) + o * px + d; if (y < 0) g.moveTo(x, y); else g.lineTo(x, y); } g.stroke(); }
      }
      g.lineWidth = 1; for (let i = 0; i < 150; i++) { const x = rr() * cw, y = rr() * ch, dx = (rr() - 0.5) * 26, dy = 24 + rr() * 90; wrap(() => { g.strokeStyle = 'rgba(255,255,255,0.42)'; g.beginPath(); g.moveTo(x, y); g.lineTo(x + dx, y + dy); g.stroke(); }); }
      for (let i = 0; i < 9; i++) { let x = cw * (0.12 + rr() * 0.76), y = rr() * ch, a = rr() * TAU; const L = [[x, y]]; for (let k = 0; k < 6; k++) { a += (rr() - 0.5) * 1.1; x += Math.cos(a) * 17; y += Math.sin(a) * 17; L.push([x, y]); } wrap(() => { g.strokeStyle = 'rgba(240,250,255,0.75)'; g.lineWidth = 1.6; g.beginPath(); L.forEach(([u, v], k) => (k ? g.lineTo(u, v) : g.moveTo(u, v))); g.stroke(); }); }
      K.ribbon({ mat: K.phys({ map: TX.toTexture(c), roughness: 0.2, clearcoat: 0.9, clearcoatRoughness: 0.12 }), y: 0.07, vScale: 32 });
      startLine(START, 0.1, '#1c2a4a', '#f7fbff');
      const pts = [-1, 1].map((side) => track.edgePoints(side, 9, 1.5)); // the walls that keep the sleighs in
      for (const L of pts) for (let i = 0; i < L.length; i++) { const a = L[i], b = L[(i + 1) % L.length]; if (Math.hypot(a.x - b.x, a.z - b.z) < 20) K.capsule(a.x, a.z, b.x, b.z, 1.2, 3, { mat: 'soft' }); }
    } else {
      const sn = TX.mottledTextures({ size: 512, a: 0xf4f8ff, b: 0xdde8f6, seed: 5, period: 24, bump: 2.2 });
      for (const t of Object.values(sn)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(7, 5); }
      K.mesh(new T.PlaneGeometry(TB.w - 2, TB.d - 2), K.std({ map: sn.map, normalMap: sn.normalMap, normalScale: new T.Vector2(0.8, 0.8), roughness: 0.95 }), 0, 0.02, 0, { rx: -PI / 2, cast: false });
      const c = TX.makeCanvas(128, 256), g = c.getContext('2d'), rr = K.rng(4);
      const gr = g.createLinearGradient(0, 0, 128, 0); gr.addColorStop(0, '#9cc6e2'); gr.addColorStop(0.5, '#cfe8f6'); gr.addColorStop(1, '#9cc6e2');
      g.fillStyle = gr; g.fillRect(0, 0, 128, 256);
      g.strokeStyle = 'rgba(255,255,255,0.5)'; g.lineWidth = 1; for (let i = 0; i < 40; i++) { const x = rr() * 128, y = rr() * 256; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (rr() - 0.5) * 8, y + 20 + rr() * 50); g.stroke(); }
      K.ribbon({ mat: K.phys({ map: TX.toTexture(c), roughness: 0.22, clearcoat: 0.8, clearcoatRoughness: 0.2 }), y: 0.07, vScale: 16 });
      startLine(START, 0.1, '#1c2a4a', '#f7fbff');
      // the banks: lumps of packed snow shoulder to shoulder, and a wall behind them that keeps the sleighs in
      edges(new T.IcosahedronGeometry(1, 1), K.std({ color: 0xf6f9ff, roughness: 0.95, flatShading: true }), 2.6, 1.5, (p, side, i) => ({ x: p.x, y: 0.5, z: p.z, s: 1.5 + ((i * 7) % 5) * 0.12, sy: 0.75, ry: i, color: i % 9 === 0 ? 0xdde8f6 : 0xffffff }), { cast: false });
      for (const side of [-1, 1]) { const pts = track.edgePoints(side, 9, 1.5); for (let i = 0; i < pts.length; i++) { const a = pts[i], b = pts[(i + 1) % pts.length]; if (Math.hypot(a.x - b.x, a.z - b.z) < 20) K.capsule(a.x, a.z, b.x, b.z, 1.2, 3, { mat: 'soft' }); } }
    }

    // ---------------- sandstone: towers and blocks with snow on top, firs between them ----------------
    {
      const tones = [0xc9a36a, 0xb8905a, 0xa88252, 0xd2b07a, 0x9a7a52];
      const tower = (h, w) => { const parts = [], n = Math.max(2, Math.round(h / 6)); for (let i = 0; i < n; i++) { const f = i / n, k = w * (1 - f * 0.35) * r.range(0.8, 1.1); parts.push(P(G.ico(1, 1), tones[(i + (h | 0)) % 5], r.range(-1, 1) * w * 0.12, (i + 0.5) * (h / n), r.range(-1, 1) * w * 0.12, { sx: k, sy: (h / n) * 0.75, sz: k * r.range(0.8, 1.1), ry: r() * 6 })); } parts.push(P(G.sph(1, 10), 0xf6f9ff, 0, h * 0.99, 0, { sx: w * 0.62, sy: w * 0.2, sz: w * 0.58 })); return parts; };
      const spots = [];
      for (let i = 0; i < 140 && spots.length < 34; i++) {
        const x = r.range(-176, 176), z = r.range(-120, 118), back = z < -40, h = back ? r.range(14, 30) : r.range(5, 12), w = back ? r.range(6, 10) : r.range(4, 7);
        if (!X.clear(K, x, z, w + 2.5) || Math.hypot(x - 18, z - 30) < 46 || (Math.abs(x - 48) < 46 && Math.abs(z - 62) < 16) || spots.some((q) => Math.hypot(q[0] - x, q[1] - z) < q[2] + w + 2)) continue;
        spots.push([x, z, w]);
        const parts = tower(h, w);
        if (BL) stand.push([x, z, w * 1.05, h]); else { toy(parts, rock, x, 0, z); K.contact(x, z, w * 1.3, w * 1.3, 0.45); }
        K.circle(x, z, w * 0.9, h);
      }
      if (BL) for (const big of [true, false]) for (let k = 0; k < 3; k++) { // three kinds of each, stretched to size and turned
        const L = stand.filter((o, i) => (o[3] >= 13) === big && i % 3 === k).map(([x, z, q, h], i) => ({ x, z, y: -0.1, ry: i * 2.4 + k, sx: (q / 1.05) * (big ? 0.108 : 0.158), sz: (q / 1.05) * (big ? 0.108 : 0.158), sy: h / (big ? 22 : 8.5) }));
        if (L.length) BL.many(`${big ? 'tower' : 'rock'}${k + 1}`, L);
      }
      let n = 0;
      const firs = [];
      for (let i = 0; i < 120 && n < 26; i++) {
        const x = r.range(-178, 178), z = r.range(-122, 120), h = r.range(9, 15);
        if (!X.clear(K, x, z, h * 0.36) || Math.hypot(x - 18, z - 30) < 40 || (Math.abs(x - 48) < 42 && Math.abs(z - 62) < 14)) continue;
        if (BL) firs.push({ x, z, s: h / 18, ry: i, q: h * 0.42 }); else { toy(X.fir(h), matte, x, 0, z); K.contact(x, z, h * 0.4, h * 0.4, 0.35); }
        K.circle(x, z, h * 0.08, h, { mat: 'wood' }); n++;
      }
      if (BL) {
        // nobody gets there with a sleigh: firs that would grow into a rock or into each other step aside
        firs.forEach((f, i) => {
          const taken = [...stand.slice(0, spots.length), ...firs.slice(0, i).map((o) => [o.x, o.z, o.q])], free = (a, b) => Math.abs(a) < 180 && Math.abs(b) < 122 && K.offRoad(a, b, f.q) && taken.every(([x, z, q]) => Math.hypot(a - x, b - z) > f.q + q * 1.06 + 0.3);
          for (let k = 0; k < 900; k++) { const r = 0.9 * Math.sqrt(k), a = f.x + Math.cos(k * 2.4) * r, b = f.z + Math.sin(k * 2.4) * r; if (free(a, b)) { f.x = a; f.z = b; break; } }
        });
        BL.many('fir', firs, { mat: BL.thin }); for (const f of firs) stand.push([f.x, f.z, f.q, 0]);
      }
    }

    // ---------------- the Schiessentümpel: a stone bridge over three frozen falls and their pool ----------------
    {
      const sx = 18, sz = 26;
      K.box(sx, sz - 6, 27, 10, 0, 18);
      if (BL) {
        // the bridge with its frozen falls, the rocks and the brook behind it, the pool in front, a board with the name
        BL.place('bridge', sx, 0, sz); BL.place('cliff', sx, 0, sz); BL.place('pond', sx, 0, sz + 16); BL.place('namesign', sx + 30, snowY(sx + 30, sz + 38) - 0.2, sz + 38);
        stand.push([sx - 16, sz - 8, 15, 18], [sx + 2, sz - 8, 14, 18], [sx + 18, sz - 8, 15, 18]);
      } else {
      K.mesh(new T.CircleGeometry(1, 40), K.phys({ color: 0x8fc0de, roughness: 0.1, clearcoat: 1 }), sx, 0.05, sz + 16, { rx: -PI / 2, cast: false }).scale.set(24, 13, 1);
      // the bridge: one wall of sandstone with three round arches cut through it, rings of lighter stone round
      // each arch, a parapet, snow on top
      const AR = [-15.5, 0, 15.5], ar = 5.5, sp = 6, top = 15.5, arcPts = (cx, rad, n = 12) => Array.from({ length: n + 1 }, (_, i) => [cx - Math.cos((i / n) * PI) * rad, sp + Math.sin((i / n) * PI) * rad]);
      const out = [[-25, 0]];
      for (const cx of AR) out.push([cx - ar, 0], ...arcPts(cx, ar), [cx + ar, 0]);
      out.push([25, 0], [25, top], [-25, top]);
      const ext = (pts, d) => new T.ExtrudeGeometry(new T.Shape(pts.map(([x, y]) => new T.Vector2(x, y))), { depth: d, bevelEnabled: false }).translate(0, 0, -d / 2);
      const parts = [P(ext(out, 7), 0xb8a078), P(G.box(50.8, 0.7, 7.5), 0x9a8462, 0, 13.4, 0), P(G.box(50, 0.4, 5.4), 0xf6f9ff, 0, top + 0.2, 0)];
      for (const z of [-3.4, 3.4]) parts.push(P(G.box(50.6, 1.6, 0.9), 0x9a8462, 0, top + 0.8, z), P(G.box(50.9, 0.35, 1.2), 0xf6f9ff, 0, top + 1.75, z));
      for (const cx of AR) {
        parts.push(P(ext([...arcPts(cx, ar + 1), ...arcPts(cx, ar).reverse()], 7.6), 0xd2bd92), P(G.box(1.5, 2, 7.9), 0xdcc8a0, cx, sp + ar + 0.7, 0));
        for (const sd of [-1, 1]) parts.push(P(G.box(1.3, 0.7, 7.7), 0xd2bd92, cx + sd * (ar + 0.45), sp, 0));
      }
      for (const px of [-7.75, 7.75]) parts.push(P(G.cyl(1.6, 2.4, 9, 3), 0xa89068, px, 4.5, 3.6, { ry: PI / 2 }));
      toy(parts, rock, sx, 0, sz);
      // the three falls, frozen: columns of ice coming out under each arch, icicles from the crowns, a mound at the foot
      const rr = K.rng(12), fall = [];
      for (const px of AR) {
        for (let i = 0; i < 6; i++) { const h = 9.6 + rr() * 1.8, x = px + (i - 2.5) * 1.5 + (rr() - 0.5) * 0.5; fall.push(P(G.cyl(0.55 + rr() * 0.35, 0.95 + rr() * 0.5, h, 7), 0xcfe8f6, x, h / 2 - 0.3, 3.4 + (i % 2) * 0.5, { rx: -0.3 })); }
        for (const [dx, len] of [[-3.6, 2.6], [-1.4, 3.6], [0.9, 2.2], [3.1, 3.2]]) fall.push(P(G.cone(0.45, len, 6), 0xdff2fb, px + dx, sp + Math.sqrt(ar * ar - dx * dx) - len / 2, 3.2, { rx: PI }));
        fall.push(P(G.sph(4.8, 12), 0xeaf6fd, px, 0.5, 6.6, { sy: 0.32 }), P(G.sph(2.4, 10), 0xeaf6fd, px - 2.5, 0.6, 8.6, { sy: 0.4 }), P(G.sph(2, 10), 0xeaf6fd, px + 3, 0.5, 8.9, { sy: 0.4 }));
      }
      toy(fall, ice, sx, 0, sz);
      // the rock shelf it falls from, behind the bridge
      toy([P(G.ico(1, 1), 0xb8905a, 0, 7, -12, { sx: 30, sy: 8, sz: 9 }), P(G.sph(1, 10), 0xf6f9ff, 0, 14.4, -12, { sx: 27, sy: 2, sz: 7 })], rock, sx, 0, sz);
      K.contact(sx, sz - 4, 32, 14, 0.5);
      TM.flat(sx + 30, sz + 38, 62, 8, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#3a5a7a'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.86)}px "Lilita One", sans-serif`; g.fillText('SCHIESSENTÜMPEL', w / 2, h * 0.55, w * 0.96); }, { y: 0.05, px: 512 }).material.transparent = true;
      }
    }

    // ---------------- falling ice: two places, one half of the run each ----------------
    [[-6, 76, -1, 0], [44, 92, 1, 4.5], [156, -30, -1, 2.2]].forEach(([x, z, side, ph], k) => {
      const s = sAt(x, z), p = track.place(s, side * (W / 4 + 0.4));
      const block = BL ? K.add(new T.Group().add(BL.mesh('iceblock'))) : K.mesh(new T.IcosahedronGeometry(ICE.r, 1), ice, p.x, -20, p.z);
      block.position.set(p.x, -20, p.z);
      const shadow = K.contact(p.x, p.z, 1, 1, 0.5);
      const bits = [];
      for (let i = 0; i < 9; i++) bits.push({ x: p.x, y: -5, z: p.z, s: r.range(0.5, 1.1) });
      const shards = BL ? BL.many('shard', bits, { cell: 0, cast: false })[0] : K.instances(new T.IcosahedronGeometry(1, 0), ice, bits, { cast: false });
      if (BL) shards.frustumCulled = false; // they fly out of the sphere they start in
      const lying = (t) => { const u = iceU(t, ph); return u >= ICE.warn && u < ICE.warn + ICE.lie; };
      K.mover({ mat: 'glass', type: 'circle', r: ICE.r, h: 6 }, (t) => (lying(t) ? { x: p.x, z: p.z, angle: 0 } : { x: 9999, z: 9999, angle: 0 }));
      A.haz.push({ s, lo: side < 0 ? -W / 2 : -0.5, hi: side < 0 ? 0.5 : W / 2, warn: 'Falling ice', busy: (t) => { const u = iceU(t, ph); return u > ICE.warn - 0.25 && u < ICE.warn + ICE.lie; }, warnBusy: (t) => { const u = iceU(t, ph); return u > ICE.warn - 1.2 && u < ICE.warn + ICE.lie; } });
      A.falls.push({ s, p, ph, block, shadow, shards, seeds: bits.map(() => [r() * TAU, r.range(4, 11)]) });
      A.prev[k] = null;
      // the overhang it breaks off: a rock leaning over the bank
      const q = track.place(s, side * (W / 2 + 7));
      if (BL) { r(); BL.place('overhang', q.x, 0, q.z, { ry: -Math.atan2(p.z - q.z, p.x - q.x) }); stand.push([q.x, q.z, 5.5, 16]); } // leaning over the run
      else toy([P(G.ico(1, 1), 0xb8905a, 0, 6, 0, { sx: 6, sy: 7, sz: 5 }), P(G.ico(1, 1), 0xc9a36a, 0, 13, 0, { sx: 7.5, sy: 3.4, sz: 6 }), P(G.sph(1, 8), 0xf6f9ff, 0, 16, 0, { sx: 6.6, sy: 1.3, sz: 5.2 }), P(G.cone(0.7, 4, 6), 0xdff2fb, -2, 9.6, 3, { rx: PI }), P(G.cone(0.6, 3.4, 6), 0xdff2fb, 1.5, 9.8, 3.6, { rx: PI })], rock, q.x, 0, q.z, r() * 6);
      K.circle(q.x, q.z, 5, 16, { mat: 'glass' });
    });

    // bare ice: dark and clear, cracks in it, white frost round the edge
    const bareIce = (poly) => {
      const xs = poly.map((q) => q[0]), zs = poly.map((q) => q[1]), x0 = Math.min(...xs) - 1, z0 = Math.min(...zs) - 1, w = Math.max(...xs) + 1 - x0, d = Math.max(...zs) + 1 - z0, k = 26, c = TX.makeCanvas(Math.round(w * k), Math.round(d * k)), g = c.getContext('2d'), rr = K.rng(Math.round(x0 * 7 + z0));
      const path = () => { g.beginPath(); poly.forEach(([x, z], i) => (i ? g.lineTo((x - x0) * k, (z - z0) * k) : g.moveTo((x - x0) * k, (z - z0) * k))); g.closePath(); };
      path(); g.save(); g.clip(); g.fillStyle = 'rgba(36,86,130,0.86)'; g.fillRect(0, 0, c.width, c.height);
      for (let i = 0; i < 26; i++) { const x = rr() * c.width, y = rr() * c.height, q = 20 + rr() * 70, b = g.createRadialGradient(x, y, 0, x, y, q); b.addColorStop(0, i % 2 ? 'rgba(12,44,78,0.45)' : 'rgba(120,180,215,0.35)'); b.addColorStop(1, 'rgba(60,110,150,0)'); g.fillStyle = b; g.fillRect(x - q, y - q, 2 * q, 2 * q); }
      for (let i = 0; i < 13; i++) { let x = rr() * c.width, y = rr() * c.height, a = rr() * TAU; g.strokeStyle = `rgba(214,238,250,${0.35 + rr() * 0.45})`; g.lineWidth = 1 + rr() * 2; g.beginPath(); g.moveTo(x, y); for (let j = 0; j < 7; j++) { a += (rr() - 0.5) * 1.2; x += Math.cos(a) * 20; y += Math.sin(a) * 20; g.lineTo(x, y); } g.stroke(); }
      for (let i = 0; i < 60; i++) { g.fillStyle = 'rgba(225,244,252,0.5)'; g.beginPath(); g.arc(rr() * c.width, rr() * c.height, 0.8 + rr() * 2.4, 0, 7); g.fill(); } // air bubbles
      for (const [lw, al] of [[46, 0.16], [30, 0.22], [16, 0.35], [6, 0.7]]) { path(); g.strokeStyle = `rgba(242,250,255,${al})`; g.lineWidth = lw; g.stroke(); }
      g.restore();
      const m = K.mesh(new T.PlaneGeometry(w, d), K.phys({ map: TX.toTexture(c, { wrap: false }), transparent: true, depthWrite: false, roughness: 0.05, clearcoat: 1, clearcoatRoughness: 0.03 }), x0 + w / 2, 0.1, z0 + d / 2, { rx: -PI / 2, cast: false }); m.renderOrder = 1;
    };

    // ---------------- a snow kicker, bare slick ice, a sign, snowballs and cones to shove ----------------
    {
      const s = sAt(-160, -20), len = 9, h = 2.4, c = track.at(s);
      K.ramp(c.x, c.z, c.angle, len, W + 0.6, h, 0).mat = 'soft';
      if (BL) BL.place('kicker', c.x, 0.06, c.z, { ry: -c.angle });
      else K.mesh(wedge(len, h, 0.8, W + 0.6), K.std({ color: 0xf6f9ff, roughness: 0.95 }), c.x, 0.06, c.z).rotation.y = -c.angle;
      for (const [x, z, lat, rad, ang] of [[104, 86, 2, 4.6, 0.2], [70, -66, -2, 4.4, 1.0], [-60, -100, 2.5, 4.6, 0.1], [-148, 24, -2, 4.2, 1.4]]) {
        const p = track.place(sAt(x, z), lat);
        const sp = K.spill(p.x, p.z, rad, K.phys({ color: 0x3a6a9a, roughness: 0.04, metalness: 0.15, clearcoat: 1, clearcoatRoughness: 0.04, transparent: true, opacity: 0.6 }), { lump: 0.5, stretch: 1.8, angle: ang, thick: 0.05, y: 0.1 });
        K.surface('slick', { poly: sp.poly });
        if (BL) { sp.mesh.removeFromParent(); bareIce(sp.poly); }
      }
      const sp = X.freeSpot(K, [[-90, 40], [-60, 20], [80, 30], [100, 0]], 10);
      if (sp && BL) { BL.place('trailsign', sp[0], snowY(...sp) - 0.2, sp[1]); K.box(sp[0], sp[1] - 1, 10.4, 0.8, 0, 9, { mat: 'wood' }); K.circle(sp[0], sp[1], 1.2, 10, { mat: 'wood' }); }
      else if (sp) { TM.signBoard(sp[0], sp[1], 'MËLLERDALL', { w: 26, h: 5.4, y: 7, bg: '#f2c23a', fg: '#1d1d1d', edge: '#1d1d1d' }); K.circle(sp[0], sp[1], 1.2, 10, { mat: 'wood' }); }
    }
    if (BL) {
      // the ground: one sheet of drifted snow, shaded where rocks and firs stand, and the walls of the run pressed up out of it
      const col = new T.Color(), lo = new T.Color(0xa9c2e6), hi = new T.Color(0xffffff), under = new T.Color(0x7f9ac4), blue = new T.Color(0xa6d2ec);
      const nm = TX.toTexture(TX.normalFromHeight(TX.noiseField(512, { seed: 5, period: 9, oct: 6, gain: 0.55 }), 512, 512, 3.2), { srgb: false });
      const mat = K.std({ vertexColors: true, roughness: 0.88, normalMap: nm, normalScale: new T.Vector2(1.1, 1.1), envMapIntensity: 0.9 });
      const w = TB.w - 1, d = TB.d - 1, geo = new T.PlaneGeometry(w, d, 124, 86).rotateX(-PI / 2), P0 = geo.attributes.position, C0 = new Float32Array(P0.count * 3), tile = 0.031;
      for (let i = 0; i < P0.count; i++) {
        const x = P0.getX(i), z = P0.getZ(i), y = snowY(x, z); let a = 0;
        for (const [sx, sz, q] of stand) { const e = Math.hypot(x - sx, z - sz) / q; if (e < 1.9) a = Math.max(a, 1 - ss(0.8, 1.9, e)); }
        P0.setY(i, y); geo.attributes.uv.setXY(i, x * tile, z * tile); col.copy(lo).lerp(hi, ss(0.12, 0.72, drift(x, z))).lerp(under, a * 0.75).toArray(C0, i * 3);
      }
      geo.setAttribute('color', new T.BufferAttribute(C0, 3)); geo.computeVertexNormals(); K.mesh(geo, mat, 0, 0, 0, { cast: false });
      // walls: [out from the edge of the road, height, how white], ice inside, packed snow on top
      const prof = [[-0.35, 0.06, 0], [0.05, 0.45, 0.1], [0.4, 1.1, 0.4], [0.95, 1.6, 1], [1.8, 1.78, 1], [2.8, 1.45, 0.95], [3.9, 0.8, 0.8], [5.4, -0.1, 0.6]], n = Math.round(track.length / 1.5), pos = [], cl = [], uv = [], idx = [];
      const lump = (s, side) => 0.55 * Math.sin(s * 0.83 + side) * Math.sin(s * 0.31 + 2 * side) + 0.3 * Math.sin(s * 1.7 + 4 * side) + 0.15 * Math.sin(s * 2.9 + side);
      for (const side of [-1, 1]) for (let i = 0; i <= n; i++) {
        const s = ((i % n) / n) * track.length, q = lump(s, side);
        prof.forEach(([o, y, white], k) => {
          const p = track.place(s, side * (W / 2 + o + (k > 1 ? 0.22 * q * (k - 1) * 0.5 : 0))), free = k < 5 || track.distTo(p.x, p.z).dist > W / 2 + o - 0.8;
          pos.push(p.x, free ? y * (1 + 0.2 * q * (k > 1)) : -0.3, p.z); col.copy(blue).lerp(hi, white * (0.93 + 0.07 * q)).toArray(cl, cl.length); uv.push(p.x * tile, p.z * tile + y * 0.05);
        });
        if (i < n) { const a = pos.length / 3 - prof.length; for (let k = 0; k < prof.length - 1; k++) { const [u, v] = [a + k, a + k + prof.length]; if (side > 0) idx.push(u, u + 1, v, v, u + 1, v + 1); else idx.push(u, v, u + 1, v, v + 1, u + 1); } }
      }
      const wall = new T.BufferGeometry(); wall.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); wall.setAttribute('color', new T.Float32BufferAttribute(cl, 3)); wall.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); wall.setIndex(idx); wall.computeVertexNormals();
      K.mesh(wall, mat, 0, 0, 0);
      // loose heaps (as X.snowfall lays them, on top of the drifts)
      const box = [-182, 182, -124, 124], heaps = [];
      for (let i = 0, fl = 0; i < 240 && fl < 80; i++) { const x = r.range(box[0], box[1]), z = r.range(box[2], box[3]); if (K.offRoad(x, z, 4)) { fl++; r(); r.range(0.5, 1.4); } }
      for (let i = 0; i < 360 && heaps.length < 90; i++) { const x = r.range(box[0], box[1]), z = r.range(box[2], box[3]); if (K.offRoad(x, z, 5)) heaps.push({ x, z, s: r.range(0.7, 2.0), sy: r.range(0.25, 0.45), ry: r() * 6 }); }
      for (let k = 0; k < 3; k++) BL.many(`heap${k + 1}`, heaps.filter((o, i) => i % 3 === k && Math.hypot((o.x - 18) / 34, (o.z - 30) / 34) > 1 && !stand.some(([x, z, q]) => Math.hypot(o.x - x, o.z - z) < q * 1.15 + o.s * 1.2)).map((o) => ({ ...o, y: snowY(o.x, o.z) - 0.1, sy: 0.32 })), { cast: false, cell: 0 });
    } else X.snowfall(K, [-182, 182, -124, 124], { flakes: 80, heaps: 90, margin: 4 });
    for (const [x, z, kind] of [[-90, 92], [20, 84, 1], [130, 74], [158, -10, 1], [120, -94], [56, -50, 1], [-10, -70], [-86, -96, 1], [-158, -40], [-152, 40, 1]]) {
      const p = track.place(sAt(x, z), r.range(-4.5, 4.5)), rad = kind ? r.range(1.3, 1.7) : r.range(1.6, 2.1);
      const one = BL && BL.mesh(kind ? 'pinecone' : 'snowball', kind ? BL.thin : BL.mat); // (the game sets the scale of what it shoves: size and tilt on the model inside)
      if (one) { one.scale.setScalar(rad * (kind ? 0.95 : 1)); if (kind) { one.rotation.set(0, x, 1.45); one.position.y = -rad * 0.12; } }
      const m = BL ? K.add(new T.Group().add(one)) : K.add(new T.Mesh(kind ? new T.IcosahedronGeometry(rad, 0) : new T.IcosahedronGeometry(rad, 1), kind ? K.std({ color: 0x6a4a2a, roughness: 0.9, flatShading: true }) : K.std({ color: 0xf6f9ff, roughness: 0.95 })));
      if (kind && !BL) m.scale.set(0.8, 1.2, 0.8);
      K.physics.addDynamic({ x: p.x, z: p.z, r: rad, m: 0.3, h: rad * 2, mesh: m, friction: 2.2, baseY: rad, mat: 'soft' });
    }
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.falls.length) return;
    const racing = game.state === 'race' || game.state === 'attract';
    A.falls.forEach((f, k) => {
      const u = iceU(time, f.ph), pu = A.prev[k];
      A.prev[k] = u;
      if (pu != null && pu < ICE.warn && u >= ICE.warn) {
        if (racing) blast(game, f.p.x, f.p.z, ICE.r + 4, 9, { shake: 0.3, stun: 0.2, clack: 0 });
        if (cueOK(game)) { game.sound.noiseBurst(0.3, { freq: 2600, q: 0.8, type: 'bandpass', vol: 0.3, pan: game.panOf(f.p.x, f.p.z) }); game.sound.tone(140, 0.18, { type: 'sine', vol: 0.2, slideTo: 60 }); }
      }
    });
  },

  animate(time) {
    if (!A || !A.falls.length) return;
    for (const f of A.falls) {
      const u = iceU(time, f.ph), k = Math.min(1, u / ICE.warn), lying = u >= ICE.warn && u < ICE.warn + ICE.lie, after = u - ICE.warn - ICE.lie;
      // the shadow grows while the block comes down
      f.shadow.visible = u < ICE.warn + ICE.lie;
      f.shadow.scale.set(1 + k * (ICE.r + 0.6), 1 + k * (ICE.r + 0.6), 1);
      f.shadow.material.opacity = 0.15 + 0.4 * k;
      f.block.visible = u < ICE.warn + ICE.lie;
      f.block.position.y = lying ? ICE.r * 0.8 : ICE.r * 0.8 + 60 * (1 - k) * (1 - k * 0.3);
      f.block.rotation.set(u * 2, u * 1.3, 0);
      const e = f.shards.instanceMatrix.array, show = after >= 0 && after < 0.9;
      f.seeds.forEach(([a, sp], i) => {
        const o = i * 16, s = show ? 0.9 * (1 - after / 0.9) : 0.0001;
        e[o] = e[o + 5] = e[o + 10] = s; e[o + 15] = 1;
        e[o + 12] = f.p.x + Math.cos(a) * sp * after; e[o + 13] = show ? 1 + 8 * after - 16 * after * after : -9; e[o + 14] = f.p.z + Math.sin(a) * sp * after;
        e[o + 1] = e[o + 2] = e[o + 3] = e[o + 4] = e[o + 6] = e[o + 7] = e[o + 8] = e[o + 9] = e[o + 11] = 0;
      });
      f.shards.instanceMatrix.needsUpdate = true;
    }
  },
};
