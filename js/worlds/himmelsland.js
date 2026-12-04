// World: Am Himmelsland (Christmas edition, Kleeschen Cup 4 of 4). Kleeschen's letter office the evening before
// 6 December, where the children's letters to "1, Spillstrooss, L-3290 Am Himmelsland" are sorted. Toy formula cars
// race on a strip of kraft paper with airmail chevrons in Luxembourg's colours, round a sorting table under two desk
// lamps: an express belt carries them along the south straight, a return belt runs against them on the inside of the
// north straight, a giant date stamp slams "6 DEC" onto the middle of the road (squeeze past on the outside or time
// it), an ink pad has leaked (slick) and the glue pot has tipped over (sticky). A parcel chute makes a jump over a mail
// sack. Pigeonholes for every town, stacks of letters, parcels, Kleeschen's golden book and his mitre fill the table.
import { tmTools, blast, mod, ss, clamp, cueOK } from './timemachine-kit.js';
import { xmasTools, LUX } from './xmas-kit.js';

const TRACK = [
  [-96, 92], [-20, 94], [60, 92], [112, 82], [140, 54], [148, 12], [140, -30], [118, -66], [80, -88], [20, -94], [-40, -94],
  [-90, -88], [-124, -70], [-134, -46], [-116, -30], [-70, -26], [-10, -28], [44, -28], [78, -20], [92, 0], [82, 20], [52, 30],
  [-10, 32], [-70, 36], [-116, 46], [-142, 66], [-134, 86],
];
const W = 15, PI = Math.PI, START = 40;
const TB = { w: 340, d: 250 };
// belts: centre, heading (radians, the direction the belt moves), half length, lateral span [v0, v1] across the belt
// (+v = right of its heading), speed
const BELTS = [
  { name: 'express', cx: 20, cz: 93, ang: 0, hl: 44, v0: -9, v1: 9, sp: 13 },
  { name: 'return', cx: 10, cz: -94, ang: 0, hl: 46, v0: 0, v1: 8.5, sp: 10 },
];
// the date stamp: pivots on a post north of the middle leg and slams onto the road
const STAMP = { x: 4, roadZ: -28, period: 6.2, phase: 1.1, lat: -2, wAcross: 11, wAlong: 9 };
const stampU = (t) => mod(t - STAMP.phase, STAMP.period);
// arm angle: 0 = down on the road, 1 = raised; it winds up higher before the slam
function stampLift(u) {
  if (u < 0.15) return 1 - ss(0, 0.15, u) * 1.0; // slam (from u = 0)
  if (u < 1.0) return 0;                          // pressed down
  if (u < 1.8) return ss(1.0, 1.8, u);            // lift
  if (u < 4.9) return 1;                          // up
  return 1 + 0.3 * ss(4.9, 6.0, u);               // winding up
}

let A = null;

export default {
  id: 'himmelsland',
  name: 'Am Himmelsland',
  blurb: "Kleeschen's letter office: conveyor belts, a slamming date stamp and leaking ink.",
  vehicle: 'formula',
  seed: 412,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -TB.w / 2, maxX: TB.w / 2, minZ: -TB.d / 2, maxZ: TB.d / 2 },
  fallOffEdges: true,
  floorY: -76,
  offCourse: 16,
  offroad: { kind: 'slow', margin: 1.5 },
  skidColor: 0x3a2a1e,
  dustColor: 0xc8a87a,
  headlights: { intensity: 34, distance: 44, angle: 0.6, color: 0xfff0d8 },
  dust: {
    normal: { color: 0xd8bf96, size: 0.8, life: 0.4, up: 1.2, grav: 4, alpha: 0.2, grow: 1.8, rate: 0.35 },
    slick: { color: 0x1d2a5a, size: 0.6, life: 0.45, up: 2.4, grav: 24, alpha: 0.9, grow: 1, rate: 1.6 },
    sticky: { color: 0xf2eedc, size: 0.6, life: 0.4, up: 1.6, grav: 16, alpha: 0.85, grow: 1, rate: 1.4 },
    slow: { color: 0xb09070, size: 0.7, life: 0.4, up: 1.6, grav: 10, alpha: 0.4, grow: 1.4, rate: 0.8 },
  },
  lighting: {
    sunDir: [0.3, 1.25, 0.15], sunColor: 0xffd9a8, sunIntensity: 2.5,
    hemiSky: 0xb8c4e0, hemiGround: 0x5a4232, hemiIntensity: 0.5,
    envIntensity: 0.4, exposure: 0.96, background: 0x141420, shadowRadius: 2.6,
  },
  noGrid(track) {
    const s = track.nearest(STAMP.x, STAMP.roadZ).s;
    return [[s - 26, s + 10]];
  },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, geoOf, wedge, table, startLine, scatter, sAt } = TM;
    const X = xmasTools(TM);
    A = { prevU: null, belts: [], carry: [], haz: [], stamp: null, imprint: null, lamps: [] };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const matte = K.std({ color: 0xffffff, roughness: 0.85, vertexColors: true });
    const plain = K.std({ color: 0xffffff, roughness: 0.85 });

    // ---------------- the sorting table: dark oak with a green leather top ----------------
    table({ w: TB.w, d: TB.d, wood: [0x6e4428, 0x3e2414, 0x8e5e38], floorA: '#3a3440', floorB: '#2a2630' });
    {
      const felt = TX.feltTextures({ size: 512, color: 0x2f5a3e, seed: 23 });
      for (const t of Object.values(felt)) t.repeat.set(6, 4.5);
      K.mesh(new T.BoxGeometry(TB.w - 22, 0.3, TB.d - 22), K.std({ map: felt.map, normalMap: felt.normalMap, roughness: 0.95 }), 0, 0.0, 0, { cast: false });
      // tooled gold border on the leather
      const b = TB.w / 2 - 14, d = TB.d / 2 - 14, gm = K.std({ color: 0xc9a24a, roughness: 0.4, metalness: 0.6 });
      for (const [x, z, w, dd] of [[0, -d, 2 * b, 0.8], [0, d, 2 * b, 0.8], [-b, 0, 0.8, 2 * d], [b, 0, 0.8, 2 * d]]) K.mesh(new T.BoxGeometry(w, 0.1, dd), gm, x, 0.18, z, { cast: false });
    }

    // ---------------- the road: kraft paper with airmail chevrons in red, white and light blue ----------------
    {
      const kr = TX.mottledTextures({ size: 256, a: 0xc7a27a, b: 0xb48e66, seed: 19, period: 12, bump: 1 });
      for (const t of Object.values(kr)) if (t && t.isTexture) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(1.5, 1); }
      K.ribbon({ mat: K.std({ map: kr.map, normalMap: kr.normalMap, normalScale: new T.Vector2(0.4, 0.4), roughness: 0.92 }), y: 0.22, vScale: 12 });
      const c = TX.makeCanvas(32, 192), g = c.getContext('2d');
      g.fillStyle = '#ffffff'; g.fillRect(0, 0, 32, 192);
      ['#ed2939', '#ffffff', '#00a1de', '#ffffff'].forEach((col, k) => {
        g.fillStyle = col;
        for (let i = -1; i < 3; i++) { const y = i * 192 + k * 48; g.beginPath(); g.moveTo(0, y); g.lineTo(32, y + 16); g.lineTo(32, y + 40); g.lineTo(0, y + 24); g.closePath(); g.fill(); }
      });
      const mat = K.std({ map: TX.toTexture(c), roughness: 0.7 });
      for (const sd of [-1, 1]) K.ribbon({ mat, width: 1.5, y: 0.26, vScale: 8, offset: sd * (W / 2 - 0.4) });
      startLine(START, 0.27, '#1d2a4a', '#f2e6c8');
      // a postmark-style ring beside the start
      const q = track.at(START - 14), pm = TX.makeCanvas(256), pg = pm.getContext('2d');
      pg.strokeStyle = 'rgba(200,40,58,0.8)'; pg.lineWidth = 9; pg.beginPath(); pg.arc(128, 128, 108, 0, 7); pg.stroke(); pg.beginPath(); pg.arc(128, 128, 78, 0, 7); pg.stroke();
      pg.fillStyle = 'rgba(200,40,58,0.85)'; pg.textAlign = 'center'; pg.textBaseline = 'middle'; pg.font = '64px "Lilita One", sans-serif'; pg.fillText('6·12', 128, 132, 130);
      K.mesh(new T.PlaneGeometry(18, 18), K.std({ map: TX.toTexture(pm, { wrap: false }), transparent: true, roughness: 0.8, depthWrite: false }), q.x, 0.2, q.z + 15, { rx: -PI / 2, cast: false });
    }

    // ---------------- the belts: black rubber on rollers, sliding along (carry happens in tick) ----------------
    for (const b of BELTS) {
      const ca = Math.cos(b.ang), sa = Math.sin(b.ang), len = 2 * b.hl, wid = b.v1 - b.v0, vc = (b.v0 + b.v1) / 2;
      const cx = b.cx - sa * vc, cz = b.cz + ca * vc;
      const bc = TX.makeCanvas(64, 256), bg = bc.getContext('2d');
      bg.fillStyle = '#26262a'; bg.fillRect(0, 0, 64, 256);
      bg.fillStyle = '#34343a'; for (let i = 0; i < 256; i += 16) bg.fillRect(0, i, 64, 6);
      bg.fillStyle = 'rgba(242,210,74,0.9)'; for (let i = 0; i < 256; i += 64) { bg.beginPath(); bg.moveTo(16, i + 40); bg.lineTo(32, i + 16); bg.lineTo(48, i + 40); bg.lineTo(40, i + 40); bg.lineTo(32, i + 28); bg.lineTo(24, i + 40); bg.closePath(); bg.fill(); }
      const tx = TX.toTexture(bc, { repeat: [1, len / 24] });
      const top = new T.Mesh(new T.PlaneGeometry(wid, len).rotateX(-PI / 2).rotateY(-b.ang - PI / 2), K.std({ map: tx, roughness: 0.75 }));
      // the arrows should point the way the belt moves
      if (b.sp < 0) tx.rotation = PI;
      top.position.set(cx, 0.32, cz); top.receiveShadow = true; K.group.add(top);
      // side rails and end rollers
      const rail = K.metal(0xa8acb4, 0.35);
      for (const sd of [-1, 1]) K.mesh(new T.BoxGeometry(len + 2, 1.0, 0.8), rail, cx - sa * sd * (wid / 2 + 0.4), 0.5, cz + ca * sd * (wid / 2 + 0.4), { ry: -b.ang, cast: false });
      for (const e of [-1, 1]) K.mesh(new T.CylinderGeometry(0.7, 0.7, wid, 14).rotateX(PI / 2), K.metal(0x8a8e96, 0.3), cx + ca * e * b.hl, 0.4, cz + sa * e * b.hl, { ry: -b.ang, cast: false });
      A.belts.push({ ...b, tx, ca, sa, rep: len / 24 });
    }
    // the computer drivers keep off the return belt (it runs against them on the inside of the north straight)
    {
      const b = BELTS[1];
      for (let u = -b.hl + 6; u <= b.hl - 6; u += 16) {
        const s = sAt(b.cx + u, b.cz);
        A.haz.push({ s, lo: -W / 2, hi: -0.5, busy: () => true });
      }
    }

    // ---------------- the date stamp on its post ----------------
    {
      const sS0 = sAt(STAMP.x, STAMP.roadZ), head = track.place(sS0, STAMP.lat);
      const D = 26, H = 20, px = head.x, pz = head.z - D; // the post stands north of the road; the arm pivots at its top
      toy([P(G.cyl(5, 6, 2, 20), 0x2c2c30, 0, 1, 0), P(G.cyl(1.6, 1.8, H, 12), 0x3a3a40, 0, H / 2, 0), P(G.box(5, 5, 5), 0x2c2c30, 0, H, 0)], K.metal(0xffffff, 0.35, { vertexColors: true }), px, 0, pz);
      K.circle(px, pz, 6, H + 4); K.contact(px, pz, 8, 8, 0.45);
      // built in its down pose: the arm slopes from the pivot to the stamp, which sits flat on the road
      const arm = new T.Group(); arm.position.set(px, H, pz);
      const drop = H - 5.6, aLen = Math.hypot(drop, D);
      arm.add(new T.Mesh(geoOf([
        P(G.box(1.8, 1.8, aLen), 0x8a1a22, 0, -drop / 2, D / 2, { rx: Math.atan2(drop, D) }),
        P(G.box(STAMP.wAcross, 1.2, STAMP.wAlong), 0x1a1a1a, 0, -H + 0.9, D),
        P(G.rbox(STAMP.wAcross + 1, 3.2, STAMP.wAlong + 1, 0.6), 0x5a3a22, 0, -H + 3.1, D),
        P(G.cyl(1.4, 1.7, 3.6, 12), 0x8a1a22, 0, -H + 6.4, D),
        P(G.sph(2.0, 12), 0xc8283a, 0, -H + 8.6, D),
      ]), K.plastic(0xffffff, 0.35, { vertexColors: true })));
      arm.traverse((o) => { if (o.isMesh) o.castShadow = true; });
      K.group.add(arm);
      const reach = D;
      // a warning lamp on the post blinks while it winds up
      const lamp = K.mesh(new T.SphereGeometry(1.2, 12, 8), K.std({ color: 0x5a1010, emissive: 0xff3a1a, emissiveIntensity: 0, roughness: 0.4 }), px, H + 3.6, pz, { cast: false });
      const imc = TX.makeCanvas(256, 256), ig = imc.getContext('2d');
      ig.clearRect(0, 0, 256, 256); ig.strokeStyle = '#b8202e'; ig.fillStyle = '#b8202e'; ig.lineWidth = 12;
      ig.strokeRect(16, 16, 224, 224); ig.textAlign = 'center'; ig.font = '76px "Lilita One", sans-serif'; ig.fillText('6 DEC', 128, 118, 210); ig.font = '28px "Rubik", sans-serif'; ig.fillText('AM HIMMELSLAND', 128, 176, 210);
      const imp = K.mesh(new T.PlaneGeometry(STAMP.wAlong, STAMP.wAcross), K.std({ map: TX.toTexture(imc, { wrap: false }), transparent: true, opacity: 0, roughness: 0.6, depthWrite: false }), head.x, 0.3, head.z, { cast: false });
      imp.rotation.order = 'YXZ'; imp.rotation.y = -head.angle; imp.rotation.x = -PI / 2;
      A.stamp = { arm, lamp, imp, x: head.x, z: head.z, reach, col: K.box(head.x, head.z, STAMP.wAlong / 2, STAMP.wAcross / 2, head.angle, 0) };
      const sS = sAt(head.x, head.z);
      A.haz.push({ s: sS, lo: STAMP.lat - STAMP.wAcross / 2, hi: STAMP.lat + STAMP.wAcross / 2, warn: 'Date stamp', busy: (t) => { const u = stampU(t); return u < 1.25 || u > 5.6; } });
      A.stampS = sS;
    }

    // ---------------- the leaking ink pad (slick) on the lower leg, the glue pot (sticky) on the west bend ----------------
    {
      const s = sAt(18, 31), p = track.place(s, -(W / 2 - 3.5));
      const sp = K.spill(p.x, p.z, 5.2, K.liquid(0x1b2550, { roughness: 0.05 }), { lump: 0.4, stretch: 1.8, angle: 0.1, thick: 0.08, y: 0.3 });
      K.surface('slick', { poly: sp.poly });
      const ix = p.x + 4, iz = p.z + 15;
      toy([P(G.rbox(14, 1.6, 9, 0.6), 0x2c2c30, 0, 0.8, 0), P(G.box(12.4, 0.3, 7.4), 0x1b2550, 0, 1.6, 0), P(G.rbox(14, 0.8, 9, 0.4), 0x8a1a22, 0, 3.8, -5.6, { rx: -1.1 })], paint, ix, 0, iz, 0.3);
      K.box(ix, iz, 7, 4.5, 0.3, 2); K.contact(ix, iz, 9, 6, 0.35, 0.3);
      const g = sAt(-138, -56), q = track.place(g, W / 2 - 3);
      const gl = K.spill(q.x, q.z, 4.8, K.liquid(0xf2eedc, { roughness: 0.2 }), { lump: 0.5, stretch: 1.5, angle: 1.2, thick: 0.12, y: 0.3 });
      K.surface('sticky', { poly: gl.poly });
      toy([P(G.cyl(3.2, 3.6, 7, 16), 0xd8d2c0, 0, 0, 0, { rz: PI / 2 }), P(G.cyl(2.2, 2.2, 1, 14), 0x8a5a2a, 4, 0, 0, { rz: PI / 2 }), P(G.cyl(0.4, 0.4, 9, 6), 0x8a5a2a, 6, 1, 2, { rz: 1.2 })], paint, q.x - 9, 3.4, q.z + 1, 0.4);
      K.circle(q.x - 9, q.z + 1, 4, 7);
    }

    // ---------------- the parcel chute: a jump over a mail sack on the lower leg ----------------
    {
      const s = sAt(-56, 35), len = 9, h = 2.6, p = track.at(s);
      K.ramp(p.x, p.z, p.angle, len, W + 1.5, h, 0);
      const m = K.mesh(wedge(len, h, 1.2, W + 1.5), K.std({ color: 0xb08a5a, roughness: 0.9 }), p.x, 0.22, p.z); m.rotation.y = -p.angle;
      const ls = Math.hypot(len, h), cg = new T.PlaneGeometry(ls, W + 1.5).rotateX(-PI / 2).rotateZ(Math.atan2(h, len));
      const lab = TX.makeCanvas(256, 128), lg = lab.getContext('2d');
      lg.fillStyle = '#c8a070'; lg.fillRect(0, 0, 256, 128); lg.fillStyle = '#e8d8b0'; lg.fillRect(0, 52, 256, 24); lg.fillStyle = '#7a1a22'; for (const y of [20, 100]) for (let x = 30; x < 256; x += 60) { lg.beginPath(); lg.moveTo(x, y - 12); lg.lineTo(x + 24, y); lg.lineTo(x, y + 12); lg.closePath(); lg.fill(); }
      const cm = K.mesh(cg, K.std({ map: TX.toTexture(lab, { wrap: false }), roughness: 0.9 }), p.x, h / 2 + 0.3, p.z, { cast: false }); cm.rotation.y = -p.angle;
      // the mail sack lies just past the lip, on the far edge of the road, half off it
      const q = track.place(s - len / 2 - 9, -(W / 2 + 2));
      toy([P(G.sph(1, 14), 0x8a7a5a, 0, 3.2, 0, { sx: 7, sy: 3.2, sz: 5 }), P(G.cyl(1.6, 2.4, 2.4, 10), 0x8a7a5a, 6.4, 4.4, 0, { rz: -0.6 }), P(G.tor(1.8, 0.35, PI * 2, 10), 0xc8283a, 5.4, 4.6, 0, { ry: PI / 2, rz: -0.6 })], matte, q.x, 0, q.z, p.angle);
      K.circle(q.x, q.z, 5, 5); K.contact(q.x, q.z, 8, 6, 0.4, p.angle);
    }

    // ---------------- the pigeonholes along the north edge, a town on every slot ----------------
    {
      const towns = ['Stad', 'Esch-Uelzecht', 'Diddeleng', 'Déifferdeng', 'Réimech', 'Gréiwemaacher', 'Iechternach', 'Diekrech', 'Ettelbréck', 'Wolz', 'Klierf', 'Veianen'];
      const cols = 6, rows = 2, cw = 34, ch = 16, x0 = -cw * cols / 2, z = -TB.d / 2 + 4, y0 = 2;
      const wood = K.std({ color: 0x7a4e2c, roughness: 0.7 });
      K.mesh(new T.BoxGeometry(cw * cols + 4, ch * rows + 6, 14), wood, 0, y0 + (ch * rows + 6) / 2 - 1, z - 3);
      K.box(0, z - 3, (cw * cols + 4) / 2, 7, 0, 40);
      const lc = TX.makeCanvas(1024, 288), lg = lc.getContext('2d'), parts = [], labels = [];
      lg.fillStyle = '#f2e6c8'; lg.fillRect(0, 0, 1024, 288); lg.fillStyle = '#2a1a10'; lg.textAlign = 'center'; lg.textBaseline = 'middle'; lg.font = '30px "Rubik", sans-serif';
      towns.forEach((t, i) => lg.fillText(t, (i % 2) * 512 + 256, Math.floor(i / 2) * 48 + 25, 480));
      for (let i = 0; i < cols * rows; i++) {
        const cx = x0 + (i % cols) * cw + cw / 2, cy = y0 + 2 + (rows - 1 - Math.floor(i / cols)) * ch + ch / 2;
        parts.push(P(G.box(cw - 3, ch - 3, 1), 0x2a1a10, cx, cy, z + 3.6));
        const n = 2 + (i * 7) % 4;
        for (let k = 0; k < n; k++) parts.push(P(G.box(16 + (k % 2) * 3, 0.3, 9), r.pick([0xf6f1e4, 0xe8d8b8, 0xf2e4e4, 0xe4ecf6]), cx + r.range(-4, 4), cy - ch / 2 + 2 + k * 1.2, z + 5 + r.range(0, 2), { ry: r.range(-0.15, 0.15) }));
        const g = new T.PlaneGeometry(cw - 8, 4.2).translate(cx, cy + ch / 2 - 0.4, z + 4.2), uv = g.attributes.uv, ux = i % 2, uy = Math.floor(i / 2);
        for (let j = 0; j < uv.count; j++) uv.setXY(j, (ux + uv.getX(j)) / 2, 1 - (uy + 1) / 6 + uv.getY(j) / 6);
        labels.push(g);
      }
      toy(parts, K.std({ vertexColors: true, roughness: 0.9 }));
      K.add(new T.Mesh(K.BufferGeometryUtils.mergeGeometries(labels), K.std({ map: TX.toTexture(lc, { wrap: false }), roughness: 0.8 })), { cast: false });
    }

    // ---------------- the desk lamps: warm pools of light on the leather ----------------
    for (const [lx, lz, a] of [[-150, -104, 0.7], [152, 104, -2.4]]) {
      // a banker's lamp: a heavy brass foot, a stem with a yoke, the long green glass shade lit from inside, a pull chain
      const brass = 0xc9a24a, half = (rad, len) => new T.CylinderGeometry(rad, rad, len, 20, 1, true, PI / 2, PI);
      const sx0 = 7, sy0 = 24, sl = 26;
      toy([P(G.cyl(6.4, 7.6, 1.4, 28), brass, 0, 0.7, 0), P(G.cyl(4.2, 6, 1.2, 28), brass, 0, 2, 0), P(G.sph(2.2, 12), brass, 0, 3.4, 0, { sy: 0.8 }),
        P(G.cyl(0.9, 0.9, 16.5, 12), brass, 0, 11.6, 0), P(G.sph(1.4, 10), brass, 0, 20, 0), P(G.cyl(0.7, 0.7, 8.4, 10), brass, 3.4, 22.2, 0, { rz: -1.0 }),
        P(G.cyl(0.55, 0.55, sl + 1.6, 10), brass, sx0, sy0 + 0.4, 0, { rx: PI / 2 }),
        P(G.cyl(0.12, 0.12, 5.5, 6), brass, sx0 + 3, sy0 - 4.2, sl * 0.3), P(G.sph(0.5, 8), brass, sx0 + 3, sy0 - 7.2, sl * 0.3)],
      K.metal(0xffffff, 0.3, { vertexColors: true }), lx, 0, lz, a);
      const caps = [-1, 1].map((sd) => P(new T.CircleGeometry(7, 20, 0, PI), 0x1f8a52, sx0, sy0 - 3.4, sd * (sl / 2), { ry: sd > 0 ? 0 : PI }));
      toy([P(half(7, sl), 0x1f8a52, sx0, sy0 - 3.4, 0, { rx: PI / 2 }), ...caps], K.phys({ color: 0xffffff, vertexColors: true, roughness: 0.12, clearcoat: 1, clearcoatRoughness: 0.08, emissive: 0x1a8a4a, emissiveIntensity: 0.55, side: T.DoubleSide }), lx, 0, lz, a);
      toy([P(half(6.6, sl - 0.6), 0xfff2cc, sx0, sy0 - 3.4, 0, { rx: PI / 2 }), P(G.cyl(1.3, 1.3, sl * 0.7, 10), 0xfff6dc, sx0, sy0 - 1.2, 0, { rx: PI / 2 })], K.std({ color: 0xffffff, vertexColors: true, emissive: 0xffe2a8, emissiveIntensity: 1.5, roughness: 0.5, side: T.BackSide }), lx, 0, lz, a, { cast: false });
      K.circle(lx, lz, 8, 30); K.contact(lx, lz, 10, 10, 0.4);
      const c = TX.makeCanvas(256), g = c.getContext('2d'), gr = g.createRadialGradient(128, 128, 0, 128, 128, 128);
      gr.addColorStop(0, 'rgba(255,214,150,0.5)'); gr.addColorStop(0.6, 'rgba(255,196,120,0.18)'); gr.addColorStop(1, 'rgba(255,196,120,0)');
      g.fillStyle = gr; g.fillRect(0, 0, 256, 256);
      const fx = lx + Math.cos(a) * 30, fz = lz + Math.sin(a) * 30;
      const pool = K.mesh(new T.PlaneGeometry(120, 120), new T.MeshBasicMaterial({ map: TX.toTexture(c, { wrap: false }), transparent: true, blending: T.AdditiveBlending, depthWrite: false }), fx, 0.35, fz, { rx: -PI / 2, cast: false });
      pool.renderOrder = 2; A.lamps.push(pool);
    }

    // ---------------- letters, parcels and Kleeschen's things in the infields ----------------
    // six envelope designs in one atlas (3 x 2 cells of 256 x 160); stacks and loose letters are merged meshes
    const atlas = TX.makeCanvas(768, 320), ag = atlas.getContext('2d');
    for (let i = 0; i < 6; i++) {
      const ox = (i % 3) * 256, oy = Math.floor(i / 3) * 160, rr = K.rng(i + 3), child = i % 2 === 0;
      ag.save(); ag.translate(ox, oy);
      ag.fillStyle = ['#f6f1e4', '#f2e4e4', '#e8eef6', '#f6ecd8', '#f4f0e8', '#eef4e8'][i]; ag.fillRect(0, 0, 256, 160);
      ag.fillStyle = '#d8283a'; ag.fillRect(196, 14, 44, 52); ag.fillStyle = '#f6f1e4'; ag.fillRect(200, 18, 36, 44);
      ag.fillStyle = '#ed2939'; ag.fillRect(204, 22, 28, 12); ag.fillStyle = '#ffffff'; ag.fillRect(204, 34, 28, 12); ag.fillStyle = '#00a1de'; ag.fillRect(204, 46, 28, 12);
      ag.fillStyle = child ? '#2c4a8a' : '#3a2a22'; ag.font = `${child ? 20 : 18}px "Rubik", sans-serif`;
      ['Kleeschen', '1, Spillstrooss', 'L-3290 Am Himmelsland'].forEach((l, j) => ag.fillText(l, 40 + rr() * 8, 92 + j * 22, 180));
      if (child) { ag.fillStyle = '#e8b93a'; for (let k = 0; k < 5; k++) { ag.beginPath(); ag.arc(30 + k * 18, 30, 5, 0, 7); ag.fill(); } }
      ag.restore();
    }
    const envMat = K.std({ map: TX.toTexture(atlas, { wrap: false }), roughness: 0.85 });
    const sheets = [], bodies = [];
    const sheet = (x, y, z, w, d, rot, cell) => {
      const g = new T.PlaneGeometry(w, d).rotateX(-PI / 2).rotateY(-rot).translate(x, y, z), uv = g.attributes.uv;
      const cx = cell % 3, cy = Math.floor(cell / 3);
      for (let i = 0; i < uv.count; i++) uv.setXY(i, (cx + uv.getX(i)) / 3, 1 - (cy + 1) / 2 + uv.getY(i) / 2);
      sheets.push(g);
    };
    const stack = (x, z, n, a) => {
      bodies.push(P(G.box(16, n * 0.5, 10), 0xf2ead8, x, n * 0.25, z, { ry: -a }));
      for (let k = Math.max(0, n - 3); k < n; k++) sheet(x + r.range(-0.8, 0.8), 0.27 + k * 0.5, z + r.range(-0.8, 0.8), 16, 10, a + r.range(-0.2, 0.2), Math.floor(r() * 6));
      K.box(x, z, 8.5, 5.5, a, 0.5 * n + 0.3); K.contact(x, z, 10, 7, 0.35, a);
    };
    for (const [x, z, n, a] of [[-60, 62, 9, 0.2], [-30, 66, 5, -0.3], [98, 60, 12, 0.1], [-110, 12, 6, 0.4], [-84, -60, 8, -0.2], [100, -62, 7, 0.5], [128, -6, 4, 0.2], [-160, 104, 6, 0]]) {
      if (K.offRoad(x, z, 8)) stack(x, z, n, a);
    }
    for (let i = 0; i < 26; i++) { const x = r.range(-160, 160), z = r.range(-112, 112); if (K.offRoad(x, z, 7)) sheet(x, 0.2 + r() * 0.05, z, 14, 9, r() * 6, Math.floor(r() * 6)); }
    K.add(new T.Mesh(K.BufferGeometryUtils.mergeGeometries(sheets), envMat), { cast: false });
    if (bodies.length) toy(bodies, matte);
    // parcels tied with string
    for (const [x, z, w, h, d, a, col] of [[40, 62, 18, 10, 14, 0.15, 0xc8a070], [62, 56, 12, 8, 10, -0.2, 0xb8905e], [-6, 2, 14, 9, 12, 0.3, 0xc8a070], [30, -62, 16, 8, 12, -0.1, 0xb8905e], [-150, -6, 12, 10, 12, 0.4, 0xc8a070]]) {
      if (!K.offRoad(x, z, 9)) continue;
      toy([P(G.rbox(w, h, d, 0.4), col, 0, h / 2, 0), P(G.box(w + 0.1, h + 0.1, 0.4), 0xf2e6c8, 0, h / 2, 0), P(G.box(0.4, h + 0.1, d + 0.1), 0xf2e6c8, 0, h / 2, 0), P(G.tor(1.2, 0.25, PI * 2, 8), 0xf2e6c8, 0, h + 0.3, 0, { rx: PI / 2 })], matte, x, 0.2, z, a);
      K.box(x, z, w / 2, d / 2, a, h); K.contact(x, z, w / 2 + 1.5, d / 2 + 1.5, 0.35, a);
    }
    // Kleeschen's golden book on its stand (between the middle legs) and his mitre on a parcel
    {
      const bx = -40, bz = 2;
      const pg = TX.makeCanvas(512, 256), g = pg.getContext('2d');
      g.fillStyle = '#f6eed6'; g.fillRect(0, 0, 512, 256); g.fillStyle = '#c9a24a'; g.fillRect(252, 0, 8, 256);
      g.fillStyle = '#8a1a22'; g.font = '30px "Lilita One", sans-serif'; g.fillText('Brav', 30, 44); g.fillText('Brav', 290, 44);
      g.fillStyle = '#3a2a22'; g.font = '19px "Rubik", sans-serif';
      for (let i = 0; i < 8; i++) { g.fillText('★ ' + ['Lena', 'Noah', 'Mia', 'Ben', 'Emma', 'Luca', 'Sofia', 'Max'][i], 30, 80 + i * 22); g.fillText('★ ' + ['Léa', 'Tom', 'Zoé', 'Paul', 'Lisa', 'Finn', 'Ana', 'Jo'][i], 290, 80 + i * 22); }
      toy([P(G.box(30, 1.2, 16), 0xc9a24a, 0, 3.6, 0, { rx: -0.35 }), P(G.box(4, 4, 8), 0x5a3a22, 0, 1.6, 2)], K.metal(0xffffff, 0.4, { vertexColors: true }), bx, 0, bz);
      K.mesh(new T.PlaneGeometry(29, 15), K.std({ map: TX.toTexture(pg, { wrap: false }), roughness: 0.8 }), bx, 4.35, bz, { rx: -PI / 2 + 0.35, cast: false });
      K.box(bx, bz, 15, 8, 0, 5); K.contact(bx, bz, 17, 10, 0.4);
      const ink = K.std({ color: 0x1b2550, roughness: 0.2 });
      K.mesh(new T.CylinderGeometry(2.4, 2.6, 4, 16), ink, 12, 2, 54); K.circle(12, 54, 2.8, 4);
      toy([P(G.cyl(0.25, 0.1, 16, 6), 0xf6f2ea, 0, 0, 0, { rz: PI / 2 }), P(G.sph(1.6, 8), 0xf6f2ea, 6, 0.4, 0, { sx: 3, sy: 0.3 })], matte, 18, 3, 56, 0.4).rotation.z = 0.3;
    }
    // a little Kleeschen and the Housecker sorting on the east side, a Luxembourg flag on the pigeonholes
    toy(X.kleeschen(12), paint, 66, 0, 0, PI / 2 + 0.4);
    K.circle(66, 0, 2.2, 12);
    toy(X.housecker(11), paint, 48, 0, -8, PI / 2 - 0.5);
    K.circle(48, -8, 2, 11);
    toy(X.flag(16), paint, 96, 39, -TB.d / 2 + 2);
    void LUX;
    // stamps scattered about
    scatter(new T.PlaneGeometry(2.4, 2.8), K.std({ color: 0xffffff, roughness: 0.8, side: T.DoubleSide }), 40, [-165, 165, -115, 115], 2, (x, z) => ({ x, y: 0.22, z, rx: -PI / 2, rz: r() * 6, color: r.pick([0xd8283a, 0x2a6ab8, 0x2a8a4a, 0xe8b93a, 0x7a4ab8]) }), { cast: false });
    // fairy lights along the top of the pigeonholes
    A.lights = X.fairyLights(K, [[-104, 40, -TB.d / 2 + 6], [104, 40, -TB.d / 2 + 6]], 3);
    void plain; void clamp;
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.stamp) return;
    const st = game.state, moving = st === 'race' || st === 'roundEnd' || st === 'attract';
    // ---- belts carry what is on them (the car's own velocity is relative to the rubber)
    for (const e of game.cars) {
      const c = e.car;
      let cs = A.carry[c.index];
      if (!cs) cs = A.carry[c.index] = { f: 0, bx: 0, bz: 0 };
      let f = 0, bx = 0, bz = 0;
      if (!e.out && c.state === 'drive' && !c.airborne && moving) {
        for (const b of A.belts) {
          const dx = c.x - b.cx, dz = c.z - b.cz, u = dx * b.ca + dz * b.sa, v = -dx * b.sa + dz * b.ca;
          const k = clamp((b.hl - Math.abs(u)) / 1.5, 0, 1) * clamp((v - b.v0) / 1.2 + 0.5, 0, 1) * clamp((b.v1 - v) / 1.2 + 0.5, 0, 1);
          if (k > f) { f = k; bx = b.ca * b.sp; bz = b.sa * b.sp; }
        }
      }
      // entering or leaving the belt keeps the ground speed continuous
      c.vx -= f * bx - cs.f * cs.bx; c.vz -= f * bz - cs.f * cs.bz;
      c.x += f * bx * dt; c.z += f * bz * dt;
      cs.f = f; cs.bx = bx; cs.bz = bz;
    }
    // ---- the stamp: collider only while it is down, a blast and a thump as it lands
    const u = stampU(time), pu = A.prevU, S = A.stamp;
    A.prevU = u;
    S.col.h = u < 1.0 ? 6 : 0;
    if (pu != null && pu > u) {
      blast(game, S.x, S.z, 6.5, 16, { shake: 0.35, stun: 0.45 });
      S.hit = time;
      if (cueOK(game)) game.sound.cue('snap', { x: S.x, z: S.z, game });
    }
    if (pu != null && cueOK(game) && pu < 4.9 && u >= 4.9) game.sound.cue('clank', { x: S.x, z: S.z, game });
    for (const h of A.haz) if (h.s === A.stampS && h.busy(time)) for (const e of game.cars) { const d = (((h.s - e.trackS) % game.track.length) + game.track.length) % game.track.length; if (d < 28 && d > 0) e.holdT = 0.25; }
  },

  animate(time) {
    if (!A || !A.stamp) return;
    const S = A.stamp, u = stampU(time), lift = stampLift(u);
    S.arm.rotation.x = -lift * 0.72; // lift > 0 swings the stamp up off the road
    S.lamp.material.emissiveIntensity = u > 4.9 ? (Math.floor(time * 6) % 2 ? 2.4 : 0.3) : 0;
    const since = S.hit != null ? time - S.hit : 9;
    S.imp.material.opacity = since < 0 ? 0 : Math.max(0, 1 - since / 2.6) * 0.9;
    for (const b of A.belts) b.tx.offset.y = -(time * b.sp) / (2 * b.hl) * b.rep;
    if (A.lights) A.lights.twinkle(time);
  },
};
