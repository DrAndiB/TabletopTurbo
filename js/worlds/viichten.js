// World: Viichten Advent (Gudde Rutsch!, Wantermaart Cup 3 of 4). A giant Advent calendar lies flat on the table, its
// picture the night sky over Vianden (Veianen / Viichten) with the white castle on its rock, in pop-up cardboard, at
// the top. Toy snowmobiles climb to it on a snowy road in three switchbacks. Four of the calendar's doors lie in the
// road: each in turn rattles, glows and drops open over half the road for a moment (steer for the other half, or wait).
// The chairlift's chairs glide overhead, a snow ramp jumps the west straight, black ice waits in two hairpins, and
// snowballs roll where they are pushed. Timbered houses, lit fir trees and the lift's stations stand about.
import { tmTools, mod, cueOK } from './timemachine-kit.js';
import { xmasTools } from './xmas-kit.js';

const TRACK = [
  [-140, 92], [-40, 96], [60, 92], [126, 84], [152, 58], [142, 30], [104, 20], [20, 22], [-60, 20], [-100, 16], [-122, -8],
  [-100, -32], [-60, -36], [40, -36], [96, -38], [130, -46], [146, -70], [130, -94], [96, -102], [40, -102], [-60, -100],
  [-126, -92], [-156, -62], [-160, 0], [-158, 62],
];
const W = 15, PI = Math.PI, TAU = PI * 2, START = 40;
const TB = { w: 372, d: 258 };
// the four doors in the road: [x, z] to find the spot, the side of the road they cover (-1 left, 1 right), their number
const DOORS = [[10, 96, 1, 6], [-10, 21, -1, 13], [20, -36, 1, 20], [-30, -101, -1, 24]];
const DOOR = { period: 10, warn: 1.4, open: 2.3, hw: 6.5 };
const doorU = (i, t) => mod(t - 2 - i * (DOOR.period / DOORS.length), DOOR.period);
const doorOpen = (u) => u < DOOR.open;
const doorWarn = (u) => u > DOOR.period - DOOR.warn;
// the chairlift: from the valley station (south-west) to the castle hill (north-east)
const LIFT = { x0: -150, z0: 62, x1: 150, z1: -70, y: 24, n: 5, period: 40 };

let A = null;

export default {
  id: 'viichten',
  name: 'Viichten Advent',
  blurb: 'Snowmobiles on a giant Advent calendar: up the switchbacks to Vianden castle, and mind the doors.',
  vehicle: 'snowmobile',
  seed: 613,
  snow: true,
  track: { points: TRACK, width: W, startS: START },
  bounds: { minX: -TB.w / 2, maxX: TB.w / 2, minZ: -TB.d / 2, maxZ: TB.d / 2 },
  fallOffEdges: true,
  floorY: -76,
  offCourse: 16,
  offroad: { kind: 'slow', margin: 1.5 },
  skidColor: 0x8aa6c4,
  dustColor: 0xf4f9ff,
  headlights: { intensity: 44, distance: 48, angle: 0.62, color: 0xfff0d8 },
  dust: {
    normal: { color: 0xf4f9ff, size: 0.9, life: 0.5, up: 2.2, grav: 6, alpha: 0.45, grow: 2, rate: 0.9 },
    slow: { color: 0xffffff, size: 1.1, life: 0.6, up: 3, grav: 7, alpha: 0.75, grow: 2.2, rate: 1.6 },
    slick: { color: 0xbfe2f6, size: 0.6, life: 0.45, up: 2.4, grav: 22, alpha: 0.7, grow: 1, rate: 1.4 },
  },
  lighting: {
    sunDir: [0.5, 0.9, 0.55], sunColor: 0x9fb4ee, sunIntensity: 1.25,
    hemiSky: 0x5f78c8, hemiGround: 0x3a3a5a, hemiIntensity: 0.7,
    envIntensity: 0.4, exposure: 1.0, background: 0x0c1226, shadowRadius: 2.6,
  },
  noGrid(track) { return DOORS.map(([x, z]) => { const s = track.nearest(x, z).s; return [s - 24, s + 10]; }); },

  // called when the table is left: drop what build() kept, so the whole scene can be freed
  unload() { A = null; },

  async build(K) {
    const { THREE: T, TX, r, track } = K;
    const TM = tmTools(K);
    const { G, P, toy, geoOf, wedge, table, startLine, edges, sAt } = TM;
    const X = xmasTools(TM);
    A = { haz: [], doors: [], chairs: [], lights: [], prev: [] };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const card = K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true });
    const plain = K.std({ color: 0xffffff, roughness: 0.9 });
    const lit = K.std({ color: 0xffffff, roughness: 0.6, vertexColors: true, emissive: 0xffc070, emissiveIntensity: 0.4 });

    // ---------------- the calendar: a printed night over the Our valley, door numbers and all ----------------
    table({ w: TB.w, d: TB.d, wood: [0x6e4428, 0x3e2414, 0x8e5e38], floorA: '#2a2a3a', floorB: '#1e1e2a' });
    const CW = TB.w - 10, CD = TB.d - 10;
    {
      const c = TX.makeCanvas(2048, 1408), g = c.getContext('2d'), rr = K.rng(24), sx = 2048 / CW, sz = 1408 / CD;
      const sky = g.createLinearGradient(0, 0, 0, 1408);
      sky.addColorStop(0, '#0e1a4a'); sky.addColorStop(0.45, '#1d3a86'); sky.addColorStop(1, '#3e6ab8');
      g.fillStyle = sky; g.fillRect(0, 0, 2048, 1408);
      for (let i = 0; i < 520; i++) { g.fillStyle = `rgba(255,255,${200 + rr() * 55},${0.35 + rr() * 0.6})`; const s = rr() < 0.08 ? 3.4 : 1 + rr() * 1.6; g.beginPath(); g.arc(rr() * 2048, rr() * 1408, s, 0, 7); g.fill(); }
      // the moon and its halo
      const mx = 1750, my = 250, halo = g.createRadialGradient(mx, my, 20, mx, my, 240);
      halo.addColorStop(0, 'rgba(255,250,220,0.55)'); halo.addColorStop(1, 'rgba(255,250,220,0)');
      g.fillStyle = halo; g.fillRect(mx - 240, my - 240, 480, 480);
      g.fillStyle = '#fff6d0'; g.beginPath(); g.arc(mx, my, 62, 0, 7); g.fill();
      // snowy hills rolling across the lower part of the picture
      for (const [y0, col] of [[900, '#6f95d6'], [1060, '#9dbbe8'], [1220, '#cfe0f6']]) {
        g.fillStyle = col; g.beginPath(); g.moveTo(0, 1408); g.lineTo(0, y0);
        for (let x = 0; x <= 2048; x += 64) g.lineTo(x, y0 + Math.sin(x * 0.006 + y0) * 46 + Math.sin(x * 0.017) * 18);
        g.lineTo(2048, 1408); g.closePath(); g.fill();
      }
      // gold border and the calendar's title
      g.strokeStyle = '#e8b93a'; g.lineWidth = 14; g.strokeRect(18, 18, 2012, 1372);
      g.fillStyle = '#1d3a86'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '76px "Lilita One", sans-serif';
      g.fillText('Schéi Chrëschtdeeg · Veianen', 1024, 1338, 1500);
      // the doors that are only printed: a dashed outline and a gold number, where the road and the scenery leave room
      A.cal = { c, g, sx, sz };
      const tex = TX.toTexture(c, { wrap: false });
      K.mesh(new T.BoxGeometry(CW, 1.2, CD), [K.std({ color: 0xc8283a, roughness: 0.8 }), K.std({ color: 0xc8283a, roughness: 0.8 }), K.std({ map: tex, roughness: 0.85 }), K.std({ color: 0x8a1a22 }), K.std({ color: 0xc8283a, roughness: 0.8 }), K.std({ color: 0xc8283a, roughness: 0.8 })], 0, -0.58, 0, { cast: false });
      A.calTex = tex;
    }
    const px = (x) => (x + CW / 2) * A.cal.sx, pz = (z) => (z + CD / 2) * A.cal.sz;

    // ---------------- the road: packed snow with sled tracks, snow banks along it ----------------
    {
      const c = TX.makeCanvas(128, 256), g = c.getContext('2d'), rr = K.rng(5);
      g.fillStyle = '#f2f7fd'; g.fillRect(0, 0, 128, 256);
      for (let i = 0; i < 500; i++) { g.fillStyle = `rgba(170,195,230,${rr() * 0.25})`; g.fillRect(rr() * 128, rr() * 256, 1 + rr() * 3, 2 + rr() * 9); }
      g.strokeStyle = 'rgba(150,180,220,0.55)'; g.lineWidth = 3; for (const x of [34, 46, 82, 94]) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, 256); g.stroke(); }
      K.ribbon({ mat: K.std({ map: TX.toTexture(c), roughness: 0.8 }), y: 0.06, vScale: 14 });
      edges(new T.SphereGeometry(1, 10, 6, 0, TAU, 0, PI / 2), plain, 2.8, 0.8, (p) => ({ x: p.x + r.range(-0.4, 0.4), y: 0, z: p.z + r.range(-0.4, 0.4), ry: r() * 6, s: r.range(1.0, 1.7), sy: r.range(0.5, 0.9), color: 0xffffff }), { cast: false });
      startLine(START, 0.09, '#8a1a22', '#ffffff');
    }

    // ---------------- the four doors in the road ----------------
    {
      const hd = W * 0.29;
      DOORS.forEach(([x, z, side, num], i) => {
        const s = sAt(x, z), lat = side * (W / 2 - hd - 0.4), p = track.place(s, lat);
        const hole = K.trapdoor(p.x, p.z, DOOR.hw, hd, p.angle, false);
        // the pit: dark, with a chocolate in it
        const pc = TX.makeCanvas(128), pg = pc.getContext('2d'), gr = pg.createRadialGradient(64, 64, 8, 64, 64, 90);
        gr.addColorStop(0, '#3a2414'); gr.addColorStop(1, '#0a0604'); pg.fillStyle = gr; pg.fillRect(0, 0, 128, 128);
        pg.fillStyle = '#6a3e1e'; pg.beginPath(); pg.moveTo(64, 30); pg.lineTo(76, 54); pg.lineTo(102, 56); pg.lineTo(82, 74); pg.lineTo(88, 100); pg.lineTo(64, 86); pg.lineTo(40, 100); pg.lineTo(46, 74); pg.lineTo(26, 56); pg.lineTo(52, 54); pg.closePath(); pg.fill();
        const pit = K.mesh(new T.PlaneGeometry(DOOR.hw * 2, hd * 2), K.std({ map: TX.toTexture(pc, { wrap: false }), roughness: 1 }), p.x, 0.075, p.z, { cast: false });
        pit.rotation.order = 'YXZ'; pit.rotation.y = -p.angle; pit.rotation.x = -PI / 2; pit.visible = false;
        // the door: a card flap with its number, hinged on the edge towards the roadside
        const dc = TX.makeCanvas(256, 128), dg = dc.getContext('2d');
        dg.fillStyle = ['#c8283a', '#1f8a5b', '#2f6fe0', '#e8b93a'][i]; dg.fillRect(0, 0, 256, 128);
        dg.setLineDash([14, 9]); dg.strokeStyle = '#fff'; dg.lineWidth = 6; dg.strokeRect(8, 8, 240, 112);
        dg.fillStyle = '#fff'; dg.textAlign = 'center'; dg.textBaseline = 'middle'; dg.font = '92px "Lilita One", sans-serif'; dg.fillText(String(num), 128, 70);
        const dt = TX.toTexture(dc, { wrap: false });
        if (Math.cos(p.angle) < 0) { dt.center.set(0.5, 0.5); dt.rotation = PI; } // the number reads from the camera's side
        const dm = K.std({ map: dt, roughness: 0.8, emissive: 0xff3a1a, emissiveIntensity: 0 });
        const pivot = new T.Group();
        const hinge = track.place(s, lat + side * hd);
        pivot.position.set(hinge.x, 0.09, hinge.z); pivot.rotation.y = -p.angle;
        const flap = new T.Mesh(new T.BoxGeometry(DOOR.hw * 2, 0.16, hd * 2), [K.std({ color: 0xf2e6c8 }), K.std({ color: 0xf2e6c8 }), dm, K.std({ color: 0xd8c8a0 }), K.std({ color: 0xf2e6c8 }), K.std({ color: 0xf2e6c8 })]);
        flap.position.set(0, 0, -side * hd); flap.receiveShadow = true;
        pivot.add(flap); K.group.add(pivot);
        A.doors.push({ hole, pit, pivot, dm, side, x: p.x, z: p.z, s });
        A.haz.push({ s, lo: Math.min(lat - hd, lat + hd), hi: Math.max(lat - hd, lat + hd), warn: `Door ${num} opens`, busy: (t) => { const u = doorU(i, t); return doorOpen(u) || doorWarn(u); } });
      });
    }

    // ---------------- Vianden castle in pop-up cardboard, on its rock at the top of the calendar ----------------
    {
      const cx = 0, cz = -69, slate = 0x3a4458, wall = 0xf2ede2, parts = [];
      // the rock
      for (let i = 0; i < 16; i++) parts.push(P(G.ico(r.range(5, 9)), r.pick([0x6a6258, 0x7a7266, 0x5a544c]), cx + r.range(-46, 46), r.range(0, 2.5), cz + r.range(-9, 9), { sy: 0.6 }));
      // curtain wall with crenellations
      parts.push(P(G.box(92, 6, 1.4), wall, cx, 6, cz + 10));
      for (let i = 0; i < 23; i++) parts.push(P(G.box(2, 1.4, 1.5), wall, cx - 44 + i * 4, 9.6, cz + 10));
      // the great hall (the palace) with its stepped gables and slate roof
      parts.push(P(G.box(40, 15, 13), wall, cx - 8, 10.5, cz));
      for (const sd of [-1, 1]) {
        parts.push(P(G.box(41, 0.8, 9), slate, cx - 8, 21, cz + sd * 3.3, { rx: sd * 0.72 }));
        for (let k = 0; k < 4; k++) parts.push(P(G.box(1.2, 2.2 + k * 1.9, 13 - k * 3.2), wall, cx - 8 + sd * 20.4, 18 + k * 0.95, cz));
      }
      // the chapel with its round apse, the white tower and two more towers
      parts.push(P(G.cyl(7, 7, 14, 16), wall, cx + 22, 10, cz), P(G.cone(7.8, 8, 16), slate, cx + 22, 21, cz));
      parts.push(P(G.box(9, 24, 9), wall, cx + 36, 15, cz - 1), P(G.cone(7.4, 10, 4), slate, cx + 36, 32, cz - 1, { ry: PI / 4 }), P(G.cyl(0.25, 0.25, 4, 5), 0xe8b93a, cx + 36, 38.6, cz - 1));
      parts.push(P(G.cyl(4.2, 4.6, 18, 12), wall, cx - 36, 12, cz + 2), P(G.cone(5.2, 8, 12), slate, cx - 36, 25, cz + 2));
      parts.push(P(G.cyl(3.2, 3.5, 12, 10), wall, cx - 46, 9, cz + 8), P(G.cone(4, 5.5, 10), slate, cx - 46, 17.6, cz + 8));
      // snow on the roofs
      parts.push(P(G.box(40, 0.6, 3), 0xf8fbff, cx - 8, 24.4, cz), P(G.cone(5, 3.4, 16), 0xf8fbff, cx + 22, 24, cz), P(G.cone(3.4, 3.6, 12), 0xf8fbff, cx - 36, 27.6, cz + 2));
      toy(parts, card);
      // lit windows
      const win = [];
      for (let i = 0; i < 9; i++) win.push(P(G.box(1.6, 2.6, 0.3), 0xffd27a, cx - 24 + i * 4, 12, cz + 6.6));
      for (const [x, y, z] of [[36, 20, 3.6], [36, 12, 3.6], [22, 11, 7], [-36, 15, 6.4], [-46, 10, 11.3]]) win.push(P(G.box(1.4, 2.4, 0.3), 0xffd27a, cx + x, y, cz + z));
      toy(win, K.std({ color: 0xffd27a, emissive: 0xffb84a, emissiveIntensity: 1.6, vertexColors: true }), 0, 0, 0, 0, { cast: false });
      K.box(cx, cz + 2, 50, 11, 0, 30); K.contact(cx, cz + 2, 54, 15, 0.4);
      // a Luxembourg flag on the white tower
      toy(X.flag(9), paint, cx + 36, 36, cz - 1);
    }

    // ---------------- the chairlift ----------------
    {
      const dx = LIFT.x1 - LIFT.x0, dz = LIFT.z1 - LIFT.z0, len = Math.hypot(dx, dz), ang = Math.atan2(dz, dx);
      // stations and a pylon (where there is room), the cable
      for (const [x, z, h] of [[LIFT.x0, LIFT.z0, LIFT.y], [(LIFT.x0 + LIFT.x1) / 2 + 6, (LIFT.z0 + LIFT.z1) / 2 + 12, LIFT.y], [LIFT.x1, LIFT.z1, LIFT.y]]) {
        const sp = X.freeSpot(K, [[x, z], [x + 8, z], [x - 8, z], [x, z + 8], [x, z - 8], [x + 12, z + 10], [x - 12, z - 10]], 3);
        if (!sp) continue;
        toy([P(G.cyl(0.7, 1.1, h, 8), 0x8a8e96, 0, h / 2, 0), P(G.box(9, 0.7, 0.9), 0x8a8e96, 0, h, 0), P(G.rbox(5, 4, 5, 0.6), 0x8a5a32, 0, 2, 0), P(G.box(6, 0.7, 6), 0xf6fbff, 0, 4.4, 0)], card, sp[0], 0, sp[1], -ang + PI / 2);
        K.circle(sp[0], sp[1], 3, 12); K.contact(sp[0], sp[1], 4.5, 4.5, 0.35);
      }
      K.mesh(new T.CylinderGeometry(0.12, 0.12, len, 5).rotateZ(PI / 2), K.std({ color: 0x2a2a30, roughness: 0.6 }), (LIFT.x0 + LIFT.x1) / 2, LIFT.y, (LIFT.z0 + LIFT.z1) / 2, { ry: -ang, cast: false });
      const chair = () => [P(G.cyl(0.1, 0.1, 5, 4), 0x3a3a40, 0, -2.5, 0), P(G.box(4.4, 0.4, 1.6), 0xc8283a, 0, -5, 0), P(G.box(4.4, 2, 0.3), 0xc8283a, 0, -4, -0.8),
        P(G.cyl(0.6, 0.8, 1.8, 8), 0x2f6fe0, -1, -3.9, 0), P(G.sph(0.6, 8), 0xf1c7a4, -1, -2.6, 0), P(G.cyl(0.6, 0.8, 1.8, 8), 0xf2c23a, 1, -3.9, 0), P(G.sph(0.6, 8), 0xf1c7a4, 1, -2.6, 0)];
      for (let k = 0; k < LIFT.n; k++) {
        const m = toy(chair(), paint, 0, LIFT.y, 0, -ang + PI / 2);
        const sh = K.contact(0, 0, 2.6, 1.4, 0.3, -ang);
        A.chairs.push({ m, sh });
      }
      A.liftAt = (k, t) => { const u = mod(t / LIFT.period + k / LIFT.n, 1); return [LIFT.x0 + dx * u, LIFT.z0 + dz * u, u]; };
    }

    // ---------------- black ice in two hairpins (slick), a snow ramp on the west straight ----------------
    for (const [x, z, lat, rad, ang] of [[150, 58, 2.5, 6, 0.9], [-122, -8, -2.5, 6, 1.4]]) {
      const p = track.place(sAt(x, z), lat);
      const sp = K.spill(p.x, p.z, rad, K.liquid(0x7fb6dc, { roughness: 0.04, transparent: true, opacity: 0.7 }), { lump: 0.4, stretch: 1.5, angle: ang, thick: 0.06, y: 0.08 });
      K.surface('slick', { poly: sp.poly });
    }
    {
      const s = sAt(-160, 6), len = 9, h = 2.4, p = track.at(s);
      K.ramp(p.x, p.z, p.angle, len, W + 1, h, 0);
      const m = K.mesh(wedge(len, h, 0.6, W + 1), K.std({ color: 0xf6faff, roughness: 0.9 }), p.x, 0.05, p.z); m.rotation.y = -p.angle;
      for (const sd of [-1, 1]) { const q = track.place(s + 3, sd * (W / 2 + 1.6)); toy([P(G.cyl(0.25, 0.25, 6, 5), 0xc8283a, 0, 3, 0), P(G.box(2.4, 1.4, 0.2), 0xf2c23a, 1.2, 5.2, 0)], paint, q.x, 0, q.z); }
    }

    // ---------------- the town below the castle: houses, trees with lights, snow ----------------
    {
      const roofs = [0xc8283a, 0x1f8a5b, 0x2f6fe0, 0xe8b93a];
      let k = 0;
      for (const [x, z, a] of [[-60, 58, 0.1], [-20, 60, -0.1], [30, 56, 0.05], [80, 54, 0.12], [-30, -8, 0.0], [20, -8, 0.06], [70, -8, -0.05], [-150, -114, 0.2], [150, 112, -0.3], [120, -14, 0.1]]) {
        if (!X.clear(K, x, z, 9)) continue;
        toy(X.chalet(14, 10, 8, roofs[k++ % 4]), lit, x, 0, z, a);
        K.box(x, z, 7, 5, a, 12); K.contact(x, z, 9.5, 7.5, 0.35, a);
      }
      for (const [x, z, h] of [[-100, 56, 18], [112, 50, 16], [-70, -6, 14], [100, -72, 16], [-92, -66, 18], [-170, 108, 14], [168, -8, 16], [60, -66, 12]]) {
        if (!X.clear(K, x, z, 6)) continue;
        toy(X.fir(h), card, x, 0, z);
        A.lights.push(X.firLights(K, x, z, h));
        K.circle(x, z, 1.5 * (h / 18), h); K.contact(x, z, 6.5 * (h / 18), 6.5 * (h / 18), 0.3);
      }
      X.snowfall(K, [-178, 178, -122, 122], { flakes: 420, heaps: 120 });
      // printed doors with gold numbers wherever the picture is still free
      const g = A.cal.g, used = new Set(DOORS.map((d) => d[3]));
      let n = 1;
      g.setLineDash([16, 10]); g.lineWidth = 5; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '64px "Lilita One", sans-serif';
      for (const [x, z] of [[-150, 30], [-66, -68], [66, -8], [-120, 60], [150, 8], [-10, 58], [58, 58], [112, 112], [-60, 112], [20, 114], [-110, -112], [70, -114], [150, -112], [-140, -30], [44, -70], [0, -10], [-80, 40], [100, 60], [-170, -70], [170, 40]]) {
        while (used.has(n)) n++;
        if (n > 24) break;
        if (!X.clear(K, x, z, 8)) continue;
        g.setLineDash([16, 10]); g.lineWidth = 5; g.strokeStyle = 'rgba(255,214,110,0.95)'; g.strokeRect(px(x) - 54, pz(z) - 40, 108, 80);
        g.setLineDash([]); g.lineWidth = 7; g.strokeStyle = '#14233a'; g.strokeText(String(n), px(x), pz(z) + 4);
        g.fillStyle = '#ffd66e'; g.fillText(String(n), px(x), pz(z) + 4);
        used.add(n);
      }
      A.calTex.needsUpdate = true;
    }

    // ---------------- snowballs to push ----------------
    for (const [x, z, rad] of [[-80, 96, 2.2], [90, 90, 1.8], [60, 22, 2.4], [-40, 20, 1.6], [0, -36, 2.2], [110, -40, 1.8], [80, -102, 2.4], [-100, -98, 1.8], [-160, -30, 2.0], [-158, 40, 1.6]]) {
      const p = track.place(sAt(x, z), r.range(-5, 5)), gg = geoOf([P(G.ico(rad), 0xfafdff, 0, 0, 0)]);
      const m = K.add(new T.Mesh(gg, K.std({ vertexColors: true, roughness: 0.95, flatShading: true })));
      K.physics.addDynamic({ x: p.x, z: p.z, r: rad, m: 0.2 * rad * rad, h: rad * 2, mesh: m, friction: 3.5, baseY: rad });
    }
  },

  aiHazards() { return A ? A.haz : null; },

  tick(dt, time, game) {
    if (!A || !A.doors.length) return;
    const racing = game.state === 'race' || game.state === 'attract' || game.state === 'roundEnd';
    A.doors.forEach((D, i) => {
      const u = doorU(i, time), open = racing && doorOpen(u), pu = A.prev[i];
      A.prev[i] = u;
      D.hole.open = open;
      if (pu != null && cueOK(game)) {
        if (pu < DOOR.period - DOOR.warn && u >= DOOR.period - DOOR.warn) game.sound.cue('tick', { x: D.x, z: D.z, game });
        if (pu > u) game.sound.cue('clank', { x: D.x, z: D.z, game, vol: 0.7 });
      }
      if (doorOpen(u) || doorWarn(u)) for (const e of game.cars) { const d = (((D.s - e.trackS) % game.track.length) + game.track.length) % game.track.length; if (d < 26 && d > 0) e.holdT = 0.25; }
    });
  },

  animate(time) {
    if (!A || !A.doors.length) return;
    A.doors.forEach((D, i) => {
      const u = doorU(i, time), warn = doorWarn(u);
      let a = 0;
      if (u < 0.18) a = u / 0.18; else if (u < DOOR.open - 0.3) a = 1; else if (u < DOOR.open) a = (DOOR.open - u) / 0.3;
      D.pivot.rotation.z = 0; D.pivot.rotation.x = D.side * a * 1.75 + (warn ? Math.sin(time * 40) * 0.035 : 0);
      D.pit.visible = a > 0.02;
      D.dm.emissiveIntensity = warn ? 0.5 + 0.5 * Math.sin(time * 18) : 0;
    });
    A.chairs.forEach((c, k) => {
      const [x, z, u] = A.liftAt(k, time), sway = Math.sin(time * 1.3 + k) * 0.06;
      c.m.position.set(x, LIFT.y, z); c.m.rotation.z = sway;
      c.m.visible = u > 0.02 && u < 0.98;
      c.sh.position.set(x + 6, 0.07, z + 5); c.sh.visible = c.m.visible;
    });
    for (const l of A.lights) l.twinkle(time);
  },
};
