// World: Stroke of Midnight (Gudde Rutsch!, Silvester Cup 4 of 4, the last table of the game). The party table on
// New Year's Eve, a minute before twelve. Bobsleighs drift a paper runner laid across the midnight-blue cloth; at
// the far end it swings round the face of the big clock that was taken off the wall, where the red second hand
// sweeps the inside of the bend against the traffic (keep to the outside, or time it). A table bomb pops every so
// often and showers the road with confetti (its fuse sparkles first), crémant has been spilt from a tipped bottle
// (slick), paper streamers lie across the runner (sticky), and corks roll about between the glasses.
import { tmTools, blast, mod, cueOK } from './timemachine-kit.js';
import { xmasTools, bang } from './xmas-kit.js';

const TRACK = [
  [10, 58], [112, 58], [141, 50], [162, 29], [170, 0], [162, -29], [141, -50], [112, -58], [40, -58], [-20, -66], [-70, -92],
  [-124, -88], [-156, -56], [-160, -14], [-140, 22], [-152, 56], [-128, 88], [-80, 84], [-40, 62],
];
const W = 16, PI = Math.PI, TAU = PI * 2, START = 24;
const TB = { w: 372, d: 256 };
const CLOCK = { x: 112, z: 0, R: 58, face: 78, period: 12, len: 57, phase: 1.5 };
// the second hand turns clockwise (seen from above), one turn in CLOCK.period seconds: its angle at time t
const handA = (t) => mod((t - CLOCK.phase) / CLOCK.period, 1) * TAU - PI;
const BOMB = { x: -22, z: -84, period: 13, warn: 2.2, phase: 6, r: 26, force: 11 };
const bombU = (t) => mod(t - BOMB.phase, BOMB.period);

let A = null;

export default {
  id: 'midnight',
  name: 'Stroke of Midnight',
  blurb: 'A minute to twelve on the party table: drift round the clock, mind its second hand and the table bomb.',
  vehicle: 'bob',
  seed: 2359,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -TB.w / 2, maxX: TB.w / 2, minZ: -TB.d / 2, maxZ: TB.d / 2 },
  fallOffEdges: true,
  floorY: -76,
  offCourse: 16,
  offroad: { kind: 'slow', margin: 1.5 },
  skidColor: 0x8a7a5a,
  dustColor: 0xf2e6c8,
  headlights: { intensity: 44, distance: 50, angle: 0.62, color: 0xfff0d8 },
  dust: {
    normal: null,
    slow: { color: 0x5a6aa8, size: 0.7, life: 0.4, up: 2, grav: 10, alpha: 0.35, grow: 1.4, rate: 0.8 },
    sticky: { color: 0xff9ae0, size: 0.6, life: 0.4, up: 2.4, grav: 22, alpha: 0.85, grow: 1, rate: 1.6 },
    slick: { color: 0xffe9a8, size: 0.6, life: 0.45, up: 3, grav: 26, alpha: 0.6, grow: 1, rate: 1.6 },
  },
  lighting: {
    sunDir: [-0.3, 1, 0.5], sunColor: 0xffdcb0, sunIntensity: 2.0,
    hemiSky: 0x6a76a6, hemiGround: 0x3a2e3a, hemiIntensity: 0.66,
    envIntensity: 0.4, exposure: 1.02, background: 0x0a0a16, shadowRadius: 2.6,
  },
  noGrid(track) { const a = track.nearest(CLOCK.x, CLOCK.R).s, b = track.nearest(CLOCK.x, -CLOCK.R).s, c = track.nearest(BOMB.x, -66).s; return [[a - 14, b + 6], [c - 30, c + 26]]; },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, table, startLine, sAt } = TM;
    const X = xmasTools(TM);
    A = { haz: [], hand: null, sparks: [], prevB: null, bits: null, fw: null, flames: [] };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const shiny = K.phys({ color: 0xffffff, roughness: 0.18, metalness: 0.7, clearcoat: 1, vertexColors: true });
    const glass = K.phys({ color: 0xdfeee8, roughness: 0.04, transparent: true, opacity: 0.32, clearcoat: 1 });

    // ---------------- the cloth: midnight blue with small gold stars; the paper runner ----------------
    table({ w: TB.w, d: TB.d, wood: [0x5a3a2a, 0x2e1c14, 0x7a5238], floorA: '#1a1622', floorB: '#120f1a' });
    {
      const c = TX.makeCanvas(256), g = c.getContext('2d'), rr = K.rng(6);
      g.fillStyle = '#1c2452'; g.fillRect(0, 0, 256, 256);
      for (let i = 0; i < 2600; i++) { g.fillStyle = `rgba(${rr() < 0.5 ? '90,110,190' : '8,10,30'},${0.05 + rr() * 0.08})`; g.fillRect(rr() * 256, rr() * 256, 2, 2); }
      const star = (x, y, rad) => { g.beginPath(); for (let i = 0; i < 10; i++) { const a = (i / 10) * TAU - PI / 2, q = i % 2 ? rad * 0.45 : rad; g.lineTo(x + Math.cos(a) * q, y + Math.sin(a) * q); } g.fill(); };
      g.fillStyle = '#e8b93a'; for (let j = 0; j < 4; j++) for (let i = 0; i < 4; i++) star(32 + i * 64 + (j % 2) * 32, 32 + j * 64, 5 + ((i + j) % 2) * 3);
      K.mesh(new T.PlaneGeometry(TB.w + 6, TB.d + 6), K.std({ map: TX.toTexture(c, { repeat: [8, 5.5] }), roughness: 0.95 }), 0, 0.02, 0, { rx: -PI / 2, cast: false });
      const pc = TX.makeCanvas(128, 128), pg = pc.getContext('2d');
      pg.fillStyle = '#f6efe0'; pg.fillRect(0, 0, 128, 128);
      for (let i = 0; i < 900; i++) { pg.fillStyle = `rgba(150,130,90,${0.03 + rr() * 0.05})`; pg.fillRect(rr() * 128, rr() * 128, 3, 1); }
      pg.fillStyle = '#e8b93a'; pg.fillRect(6, 0, 5, 128); pg.fillRect(117, 0, 5, 128);
      K.ribbon({ mat: K.std({ map: TX.toTexture(pc), roughness: 0.8 }), y: 0.09, vScale: 14 });
      startLine(START, 0.12, '#1c2452', '#f6efe0');
    }

    // ---------------- the clock: its face under the bend, hands at a minute to twelve, the sweeping second hand ----------------
    {
      const { x, z, face, len } = CLOCK;
      const c = TX.makeCanvas(1024), g = c.getContext('2d');
      g.fillStyle = '#232a3c'; g.beginPath(); g.arc(512, 512, 506, 0, TAU); g.fill();
      g.strokeStyle = '#e8b93a'; g.lineWidth = 14; g.beginPath(); g.arc(512, 512, 498, 0, TAU); g.stroke();
      const k = 512 / face;
      g.fillStyle = '#f2e2b0'; g.strokeStyle = '#f2e2b0'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(13 * k)}px "Lilita One", sans-serif`;
      for (let i = 1; i <= 12; i++) { const a = (i / 12) * TAU - PI / 2; g.fillText(String(i), 512 + Math.cos(a) * 36 * k, 512 + Math.sin(a) * 36 * k + 4); }
      for (let i = 0; i < 60; i++) { const a = (i / 60) * TAU, r0 = (i % 5 ? 72 : 69) * k, r1 = 75 * k; g.lineWidth = i % 5 ? 3 : 8; g.beginPath(); g.moveTo(512 + Math.cos(a) * r0, 512 + Math.sin(a) * r0); g.lineTo(512 + Math.cos(a) * r1, 512 + Math.sin(a) * r1); g.stroke(); }
      K.mesh(new T.CircleGeometry(face, 72), K.std({ map: TX.toTexture(c, { wrap: false }), roughness: 0.6 }), x, 0.05, z, { rx: -PI / 2, cast: false });
      K.mesh(new T.TorusGeometry(face + 1, 1.6, 8, 72), K.metal(0xe8b93a, 0.3), x, 0.8, z, { rx: PI / 2 });
      // hour hand just short of twelve, minute hand on the 59th minute (twelve is towards the back of the table)
      const hand = (L, w, ang, col) => { const m = K.mesh(new T.BoxGeometry(L, 0.5, w), K.std({ color: col, roughness: 0.4 }), x + Math.cos(ang) * L * 0.4, 0.45, z + Math.sin(ang) * L * 0.4, { cast: false }); m.rotation.y = -ang; return m; };
      hand(26, 3, -PI / 2 - 0.04, 0xf2e2b0); hand(44, 2, -PI / 2 - TAU / 60, 0xf2e2b0);
      // the second hand: red, thin, with a counterweight; it reaches the middle of the road
      const sh = new T.Group(); K.add(sh); sh.position.set(x, 1.1, z);
      const bar = new T.Mesh(new T.BoxGeometry(len + 10, 0.7, 1.5), K.std({ color: 0xd8202a, roughness: 0.4, emissive: 0xd8202a, emissiveIntensity: 0.35 })); bar.position.x = (len - 10) / 2; bar.castShadow = true;
      const tip = new T.Mesh(new T.CylinderGeometry(2.2, 2.2, 0.8, 16), K.std({ color: 0xd8202a, roughness: 0.4 })); tip.position.x = -10;
      const hub = new T.Mesh(new T.CylinderGeometry(3, 3, 1.6, 20), K.metal(0xe8b93a, 0.3));
      sh.add(bar, tip, hub);
      A.hand = sh;
      K.mover({ type: 'box', hw: len / 2 - 4, hd: 0.9, h: 3 }, (t) => { const a = handA(t); return { x: x + Math.cos(a) * (len / 2 + 4), z: z + Math.sin(a) * (len / 2 + 4), angle: a }; });
      K.circle(x, z, 3, 2);
      // for the computer drivers and the warning: the inner half of the bend is closed wherever the hand will be
      for (let d = -75; d <= 75; d += 25) {
        const a = (d * PI) / 180, s = sAt(x + Math.cos(a) * CLOCK.R, z + Math.sin(a) * CLOCK.R);
        const near = (t, w) => { let q = handA(t) - a; q = Math.atan2(Math.sin(q), Math.cos(q)); return Math.abs(q) < w; };
        A.haz.push({ s, lo: -W / 2, hi: 0.8, warn: 'Second hand', busy: (t) => near(t, 0.27), warnBusy: (t) => near(t, 0.4) });
      }
    }

    // ---------------- the table bomb: its fuse sparkles, then it pops and showers the road with confetti ----------------
    {
      const { x, z } = BOMB;
      toy([P(G.cyl(4.2, 4.6, 9, 20), 0xc8283a, 0, 4.5, 0), P(G.cyl(4.3, 4.3, 1, 20), 0xe8b93a, 0, 8.6, 0), P(G.cyl(4.7, 4.7, 0.8, 20), 0xe8b93a, 0, 0.4, 0), P(G.cyl(0.14, 0.14, 3.4, 5), 0x3a3a3a, 0, 10.6, 0, { rz: 0.3 })], paint, x, 0, z);
      for (let i = 0; i < 6; i++) { const a = (i / 6) * TAU; toy([P(G.box(1.2, 0.2, 1.2), 0xfff2b0, Math.cos(a) * 4.5, 3 + (i % 3) * 2, Math.sin(a) * 4.5, { ry: a, rx: PI / 4 })], shiny, x, 0, z); }
      A.fuse = K.mesh(new T.SphereGeometry(0.8, 8, 6), K.std({ color: 0xfff2b0, emissive: 0xffc23a, emissiveIntensity: 0, roughness: 0.3 }), x - 0.5, 12.4, z, { cast: false });
      K.circle(x, z, 4.8, 10); K.contact(x, z, 6.5, 6.5, 0.45);
      const bits = [], cols = [0xffd27a, 0xff5a4a, 0x7ad0ff, 0x9dff7a, 0xff9ae0, 0xffffff];
      for (let i = 0; i < 90; i++) bits.push({ x, y: -5, z, s: 1, color: r.pick(cols) });
      A.bits = K.instances(new T.BoxGeometry(0.9, 0.08, 0.9), K.std({ color: 0xffffff, roughness: 0.4, metalness: 0.4 }), bits, { colors: true, cast: false });
      A.bitSeed = bits.map(() => [r() * TAU, r.range(5, BOMB.r), r.range(18, 34), r() * 6]);
      const s = sAt(x, -66);
      A.haz.push({ s, lo: -W / 2, hi: W / 2, warn: 'Table bomb', busy: (t) => { const u = bombU(t); return u > BOMB.period - 0.5 || u < 0.3; }, warnBusy: (t) => { const u = bombU(t); return u > BOMB.period - BOMB.warn - 0.4 || u < 0.3; } });
    }

    // ---------------- crémant: a tipped bottle, the spill (slick), flutes; streamers (sticky); sparklers ----------------
    {
      const p = track.place(sAt(-150, 4), 2);
      const sp = K.spill(p.x, p.z, 6.4, K.liquid(0xf2d27a, { roughness: 0.06, transparent: true, opacity: 0.7 }), { lump: 0.5, stretch: 1.9, angle: 0.9, thick: 0.08, y: 0.13 });
      K.surface('slick', { poly: sp.poly });
      const bx = p.x + 24, bz = p.z - 4;
      if (X.clear(K, bx, bz, 9)) {
        toy([P(G.cyl(4.2, 4.2, 15, 20), 0x1f4a2a, 0, 4.2, 0, { rz: PI / 2 }), P(G.cyl(1.4, 4.2, 6, 20), 0x1f4a2a, -10.4, 4.2, 0, { rz: PI / 2 }), P(G.cyl(1.4, 1.4, 5, 14), 0xe8b93a, -15.6, 4.2, 0, { rz: PI / 2 }), P(G.cyl(4.25, 4.25, 6, 20), 0xf6efe0, 1, 4.2, 0, { rz: PI / 2 })], shiny, bx, 0, bz, 0.25);
        K.capsule(bx - 14, bz + 3.6, bx + 7, bz - 1.8, 4.2, 8.4); K.contact(bx - 3, bz, 15, 6, 0.45, 0.25);
      }
      const flute = K.lathe([[0, 0.1], [3.2, 0.1], [3.2, 0.4], [0.4, 0.7], [0.4, 9], [1.4, 10], [2.6, 14], [2.9, 22], [2.7, 22], [2.4, 14.2], [0.3, 10.4], [0, 10.4]], 20);
      let n = 0;
      for (const [fx, fz, full] of [[-100, 26, 1], [-112, 44, 1], [-88, 52, 0], [60, 20, 1], [44, 6, 0], [-60, -30, 1], [0, 100, 1], [140, 104, 0], [-176, -112, 1]]) {
        if (n >= 7 || !X.clear(K, fx, fz, 4.5)) continue;
        K.mesh(flute, glass, fx, 0, fz);
        if (full) K.mesh(new T.CylinderGeometry(2.6, 1.3, 7, 14), K.liquid(0xf2d27a, { roughness: 0.1, transparent: true, opacity: 0.75 }), fx, 16.5, fz, { cast: false });
        K.circle(fx, fz, 3.3, 22); K.contact(fx, fz, 4.6, 4.6, 0.35); n++;
      }
      const q = track.place(sAt(-104, 86), 0);
      const st = K.spill(q.x, q.z, 5.2, K.std({ color: 0xff9ae0, roughness: 0.7 }), { lump: 0.8, stretch: 2, angle: 0.4, thick: 0.1, y: 0.13 });
      K.surface('sticky', { poly: st.poly });
      const curls = [];
      for (let i = 0; i < 46; i++) curls.push({ x: q.x + r.range(-10, 10), y: 0.5, z: q.z + r.range(-6, 6), ry: r() * 6, rx: PI / 2, s: r.range(0.7, 1.5), color: r.pick([0xff9ae0, 0x7ad0ff, 0xffd27a, 0x9dff7a]) });
      K.instances(new T.TorusGeometry(1.2, 0.16, 5, 14, PI * 1.5), K.std({ color: 0xffffff, roughness: 0.6 }), curls, { colors: true, cast: false });
      for (const [sx, sz] of [[40, 84], [-30, 30], [150, -100]]) {
        if (!X.clear(K, sx, sz, 3)) continue;
        toy([P(G.cyl(2.6, 3, 2, 14), 0x8a8e96, 0, 1, 0), P(G.cyl(0.1, 0.1, 16, 5), 0x8a8e96, 0, 10, 0, { rz: 0.12 }), P(G.cyl(0.3, 0.3, 9, 6), 0x5a5a5a, -1.1, 14, 0, { rz: 0.12 })], paint, sx, 0, sz);
        const m = K.mesh(new T.IcosahedronGeometry(1.6, 0), K.std({ color: 0xfff6d0, emissive: 0xffd27a, emissiveIntensity: 3, roughness: 0.3 }), sx - 1.7, 18.6, sz, { cast: false });
        A.sparks.push(m); K.circle(sx, sz, 2.8, 4);
      }
    }

    // ---------------- luck for the new year: a marzipan pig, a clover, a horseshoe; the year in gold; candles ----------------
    {
      const sp = X.freeSpot(K, [[-40, 6], [-70, 30], [50, 96], [-20, -20]], 13);
      if (sp) X.yearSign(K, sp[0], sp[1]);
      const pig = X.freeSpot(K, [[-104, -40], [-96, -8], [30, 100]], 7);
      if (pig) { toy([P(G.sph(4.4, 14), 0xf4a8b8, 0, 4.4, 0, { sx: 1.3 }), P(G.sph(2.8, 12), 0xf4a8b8, 5.6, 5.6, 0), P(G.cyl(1.2, 1.2, 1, 10), 0xe88aa0, 8.2, 5.4, 0, { rz: PI / 2 }), P(G.cone(0.9, 1.6, 4), 0xe88aa0, 5, 8.2, 1.4), P(G.cone(0.9, 1.6, 4), 0xe88aa0, 5, 8.2, -1.4), P(G.sph(0.3, 6), 0x1d1d1d, 7.6, 6.6, 1), P(G.sph(0.3, 6), 0x1d1d1d, 7.6, 6.6, -1), ...[[-2.4, 1.6], [-2.4, -1.6], [2.6, 1.6], [2.6, -1.6]].map(([lx, lz]) => P(G.cyl(0.8, 0.8, 2, 8), 0xe88aa0, lx, 1, lz)), P(G.sph(1.3, 8), 0x2f8a3a, 8.8, 4.2, 1.6, { sy: 0.2 })], paint, pig[0], 0, pig[1], 0.5); K.circle(pig[0], pig[1], 6, 9); K.contact(pig[0], pig[1], 8, 6, 0.4); }
      const hs = X.freeSpot(K, [[70, -10], [90, 14], [-60, -50]], 6);
      if (hs && Math.hypot(hs[0] - CLOCK.x, hs[1] - CLOCK.z) > CLOCK.R + W) { K.mesh(new T.TorusGeometry(4.4, 1, 6, 20, PI * 1.35), K.metal(0xc8ccd4, 0.3), hs[0], 0.9, hs[1], { rx: -PI / 2, rz: 2.2 }); K.circle(hs[0], hs[1], 4.6, 2); }
      for (const [cx, cz, h] of [[60, 104, 16], [-140, 110, 12], [-176, 40, 14], [20, -110, 13]]) if (X.clear(K, cx, cz, 3)) { const cd = X.candle(K, cx, cz, h, 1.7, 0xf6efe0); A.flames.push(cd.flame); K.circle(cx, cz, 1.9, h); }
      TM.flat(-40, 108, 74, 11, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#e8b93a'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.84)}px "Lilita One", sans-serif`; g.fillText('PROSIT NEIJOER!', w / 2, h * 0.55, w * 0.96); }, { y: 0.06, px: 512 }).material.transparent = true;
    }

    // ---------------- confetti on the cloth, poppers going off overhead, corks to shove ----------------
    {
      const bits = [], cols = [0xffd27a, 0xff5a4a, 0x7ad0ff, 0x9dff7a, 0xff9ae0, 0xffffff, 0xe8b93a];
      for (let i = 0; i < 380; i++) bits.push({ x: r.range(-182, 182), y: 0.1, z: r.range(-124, 124), ry: r() * TAU, s: r.range(0.6, 1.3), color: r.pick(cols) });
      K.instances(new T.CircleGeometry(0.6, 6).rotateX(-PI / 2), K.std({ color: 0xffffff, roughness: 0.4, metalness: 0.3 }), bits.filter((b) => K.offRoad(b.x, b.z, 0.5)), { colors: true, cast: false });
      A.fw = X.fireworks(K, [[-90, 30, -30], [40, 34, 96], [-150, 30, 100], [30, 32, -100], [-60, 28, 40], [150, 34, -110], [70, 30, 10]], { every: 1.6, spread: 14, size: 0.7, life: 1.8 });
      for (const [x, z] of [[60, 58], [150, 40], [160, -30], [70, -58], [-46, -78], [-140, -74], [-158, -30], [-146, 40], [-100, 88], [-20, 60]]) {
        const p = track.place(sAt(x, z), r.range(-5.5, 5.5));
        const m = K.add(new T.Mesh(TM.geoOf([P(G.cyl(1.2, 1.5, 2.6, 12), 0xc8a06a, 0, 1.3, 0), P(G.sph(1.75, 10), 0xd2ac74, 0, 3.1, 0, { sy: 0.7 })]), K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true })));
        K.physics.addDynamic({ x: p.x, z: p.z, r: 1.7, m: 0.25, h: 4, mesh: m, friction: 3, baseY: 0, slide: true });
      }
    }
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.hand) return;
    const racing = game.state === 'race' || game.state === 'attract';
    const u = bombU(time), pu = A.prevB;
    A.prevB = u;
    if (pu != null && cueOK(game) && pu < BOMB.period - BOMB.warn && u >= BOMB.period - BOMB.warn) game.sound.noiseBurst(BOMB.warn, { freq: 6000, q: 0.6, type: 'highpass', vol: 0.1 });
    if (pu != null && pu > u) {
      A.popT = time;
      if (racing) blast(game, BOMB.x, BOMB.z, BOMB.r, BOMB.force, { shake: 0.4, stun: 0.25, clack: 0 });
      if (cueOK(game)) bang(game, [BOMB.x, 8, BOMB.z], 0.3);
    }
    const s = A.fw.due(time);
    if (s && cueOK(game)) game.sound.noiseBurst(0.12, { freq: 2400, q: 1, type: 'bandpass', vol: 0.12, pan: game.panOf(s[0], s[2]) });
  },

  animate(time) {
    if (!A || !A.hand) return;
    A.hand.rotation.y = -handA(time);
    const u = bombU(time), warn = u > BOMB.period - BOMB.warn;
    A.fuse.material.emissiveIntensity = warn ? 2.5 + 2.5 * Math.sin(time * 40) : 0;
    A.fuse.scale.setScalar(warn ? 1 + 0.5 * Math.abs(Math.sin(time * 23)) : 0.6);
    // the confetti the bomb threw: up and out, then it lies on the road for a while and fades away
    const since = A.popT != null ? time - A.popT : 99, e = A.bits.instanceMatrix.array;
    A.bitSeed.forEach(([a, d, up, spin], i) => {
      const o = i * 16, f = Math.min(1, since / 0.9), show = since < 7, s = show ? (since > 5 ? (7 - since) / 2 : 1) : 0.0001;
      const cs = Math.cos(spin + since * (f < 1 ? 9 : 0)), sn = Math.sin(spin + since * (f < 1 ? 9 : 0));
      e[o] = cs * s; e[o + 2] = -sn * s; e[o + 5] = s; e[o + 8] = sn * s; e[o + 10] = cs * s; e[o + 15] = 1;
      e[o + 12] = BOMB.x + Math.cos(a) * d * f; e[o + 13] = show ? 0.16 + (f < 1 ? 9 + up * f * (1 - f) * 1.6 - 9 * f : 0) : -9; e[o + 14] = BOMB.z + Math.sin(a) * d * f;
      e[o + 1] = e[o + 3] = e[o + 4] = e[o + 6] = e[o + 7] = e[o + 9] = e[o + 11] = 0;
    });
    A.bits.instanceMatrix.needsUpdate = true;
    A.sparks.forEach((m, i) => { const k = 0.7 + 0.6 * Math.abs(Math.sin(time * 31 + i * 2)) * Math.abs(Math.sin(time * 17 + i)); m.scale.setScalar(k); m.rotation.set(time * 9, time * 7 + i, 0); });
    for (const f of A.flames) { const q = 1 + 0.12 * Math.sin(time * 13 + f.id) + 0.08 * Math.sin(time * 23); f.scale.set(q, 1.9 * q, q); }
    A.fw.animate(time);
  },
};
