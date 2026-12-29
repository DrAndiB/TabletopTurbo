// World: Viichten Advent (Gudde Rutsch!, Wantermaart Cup 3 of 4). A giant Advent calendar lies flat on the table, its
// picture the night sky over Vianden (Veianen / Viichten) with the white castle on its rock, in pop-up cardboard, at
// the top. Toy snowmobiles climb to it on a snowy road in three switchbacks. Four of the calendar's doors lie in the
// road: each in turn rattles, glows and drops open over half the road for a moment (steer for the other half, or wait).
// The chairlift's chairs glide overhead, a snow ramp jumps the west straight, black ice waits in two hairpins, and
// snowballs roll where they are pushed. Timbered houses, lit fir trees and the lift's stations stand about.
import { tmTools, mod, cueOK } from './timemachine-kit.js';
import { xmasTools } from './xmas-kit.js';
import { loadProps } from '../props.js';
import { pointInPoly } from '../util.js';

const TRACK = [
  [-140, 92], [-40, 96], [60, 92], [126, 84], [152, 58], [142, 30], [104, 20], [20, 22], [-60, 20], [-100, 16], [-122, -8],
  [-100, -32], [-60, -36], [40, -36], [96, -38], [130, -46], [146, -70], [130, -94], [96, -102], [40, -102], [-60, -100],
  [-126, -92], [-156, -62], [-160, 0], [-158, 62],
];
const W = 15, PI = Math.PI, TAU = PI * 2, START = 40;
const TB = { w: 372, d: 258 };
// the four doors in the road: [x, z] to find the spot, the side of the road they cover (-1 left, 1 right), their number
const DOORS = [[10, 96, 1, 6], [-10, 21, -1, 13], [20, -36, 1, 20], [-30, -101, -1, 24]];
// warn: seconds before it opens that the computer drivers keep clear; show: that it shakes and glows and people are told
const DOOR = { period: 10, warn: 1.4, show: 2.5, open: 2.3, hw: 6.5 };
const doorU = (i, t) => mod(t - 2 - i * (DOOR.period / DOORS.length), DOOR.period);
const doorOpen = (u) => u < DOOR.open;
const doorWarn = (u) => u > DOOR.period - DOOR.warn;
const doorShow = (u) => u > DOOR.period - DOOR.show;
// the chairlift: from the valley station (south-west) to the castle hill (north-east)
const LIFT = { x0: -150, z0: 62, x1: 150, z1: -70, y: 24, n: 5, period: 40, chairs: 12, r: 3.3, round: 84 }; // chairs, r, round: number, half the width and time of the lift that goes round (models)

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
    A = { haz: [], doors: [], chairs: [], lights: [], prev: [], masts: [], lift: null };
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const card = K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true });
    const plain = K.std({ color: 0xffffff, roughness: 0.9 });
    const lit = K.std({ color: 0xffffff, roughness: 0.6, vertexColors: true, emissive: 0xffc070, emissiveIntensity: 0.4 });
    // objects from Blender (_dev/props/viichten.py, xmas.py); without them the simple versions below
    const BL = K.simpleProps ? null : await loadProps('viichten xmas', K.group);
    TM.use(BL);

    // ---------------- the calendar: a printed night over the Our valley, door numbers and all ----------------
    table({ w: TB.w, d: TB.d, wood: [0x6e4428, 0x3e2414, 0x8e5e38], floorA: '#2a2a3a', floorB: '#1e1e2a' });
    const CW = TB.w - 10, CD = TB.d - 10;
    if (BL) printNight(K, CW, CD);
    else {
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
      const lump = (p) => ({ x: p.x + r.range(-0.4, 0.4), y: 0, z: p.z + r.range(-0.4, 0.4), ry: r() * 6, s: r.range(1.0, 1.7), sy: r.range(0.5, 0.9), color: 0xffffff });
      if (BL) { for (const side of [-1, 1]) track.edgePoints(side, 2.8, 0.8).forEach(lump); }
      else edges(new T.SphereGeometry(1, 10, 6, 0, TAU, 0, PI / 2), plain, 2.8, 0.8, lump, { cast: false });
      startLine(START, 0.09, '#8a1a22', '#ffffff');
    }

    // ---------------- the four doors in the road ----------------
    {
      const hd = W * 0.29;
      DOORS.forEach(([x, z, side, num], i) => {
        const s = sAt(x, z), lat = side * (W / 2 - hd - 0.4), p = track.place(s, lat);
        const hole = K.trapdoor(p.x, p.z, DOOR.hw, hd, p.angle, false);
        const pivot = new T.Group(), hinge = track.place(s, lat + side * hd), south = Math.cos(p.angle) < 0 ? PI : 0; // (the number reads from the camera's side)
        pivot.position.set(hinge.x, 0.09, hinge.z); pivot.rotation.y = -p.angle; K.group.add(pivot);
        A.haz.push({ s, lo: Math.min(lat - hd, lat + hd), hi: Math.max(lat - hd, lat + hd), early: 3.4, warn: `Door ${num} opens: keep ${side < 0 ? 'right' : 'left'}!`, busy: (t) => { const u = doorU(i, t); return doorOpen(u) || doorWarn(u); }, warnBusy: (t) => { const u = doorU(i, t); return doorOpen(u) || doorShow(u); } });
        if (BL) {
          const ry = south - p.angle, pit = BL.place(`pit${i + 1}`, p.x, 0.075, p.z, { ry }), glow = BL.place('doorglow', p.x, 0.085, p.z, { ry }), flap = BL.mesh(`door${i + 1}`);
          pit.visible = glow.visible = false; pit.castShadow = glow.castShadow = false;
          flap.position.set(0, 0, -side * hd); flap.rotation.y = south; pivot.add(flap);
          A.doors.push({ hole, pit, pivot, glow, side, x: p.x, z: p.z, s });
          return;
        }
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
        if (south) { dt.center.set(0.5, 0.5); dt.rotation = PI; }
        const dm = K.std({ map: dt, roughness: 0.8, emissive: 0xff3a1a, emissiveIntensity: 0 });
        const flap = new T.Mesh(new T.BoxGeometry(DOOR.hw * 2, 0.16, hd * 2), [K.std({ color: 0xf2e6c8 }), K.std({ color: 0xf2e6c8 }), dm, K.std({ color: 0xd8c8a0 }), K.std({ color: 0xf2e6c8 }), K.std({ color: 0xf2e6c8 })]);
        flap.position.set(0, 0, -side * hd); flap.receiveShadow = true;
        pivot.add(flap);
        A.doors.push({ hole, pit, pivot, dm, side, x: p.x, z: p.z, s });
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
      if (BL) shadowShare(BL.place('castle', cx, 0, cz), 0.4); else toy(parts, card);
      // lit windows
      const win = [];
      for (let i = 0; i < 9; i++) win.push(P(G.box(1.6, 2.6, 0.3), 0xffd27a, cx - 24 + i * 4, 12, cz + 6.6));
      for (const [x, y, z] of [[36, 20, 3.6], [36, 12, 3.6], [22, 11, 7], [-36, 15, 6.4], [-46, 10, 11.3]]) win.push(P(G.box(1.4, 2.4, 0.3), 0xffd27a, cx + x, y, cz + z));
      if (!BL) toy(win, K.std({ color: 0xffd27a, emissive: 0xffb84a, emissiveIntensity: 1.6, vertexColors: true }), 0, 0, 0, 0, { cast: false });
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
        A.masts.push(sp);
        if (!BL) toy([P(G.cyl(0.7, 1.1, h, 8), 0x8a8e96, 0, h / 2, 0), P(G.box(9, 0.7, 0.9), 0x8a8e96, 0, h, 0), P(G.rbox(5, 4, 5, 0.6), 0x8a5a32, 0, 2, 0), P(G.box(6, 0.7, 6), 0xf6fbff, 0, 4.4, 0)], card, sp[0], 0, sp[1], -ang + PI / 2);
        K.circle(sp[0], sp[1], 3, 12, { mat: 'metal' }); K.contact(sp[0], sp[1], 4.5, 4.5, 0.35);
      }
      if (BL) A.lift = liftRound(K, BL, A.masts);
      else K.mesh(new T.CylinderGeometry(0.12, 0.12, len, 5).rotateZ(PI / 2), K.std({ color: 0x2a2a30, roughness: 0.6 }), (LIFT.x0 + LIFT.x1) / 2, LIFT.y, (LIFT.z0 + LIFT.z1) / 2, { ry: -ang, cast: false });
      const chair = () => [P(G.cyl(0.1, 0.1, 5, 4), 0x3a3a40, 0, -2.5, 0), P(G.box(4.4, 0.4, 1.6), 0xc8283a, 0, -5, 0), P(G.box(4.4, 2, 0.3), 0xc8283a, 0, -4, -0.8),
        P(G.cyl(0.6, 0.8, 1.8, 8), 0x2f6fe0, -1, -3.9, 0), P(G.sph(0.6, 8), 0xf1c7a4, -1, -2.6, 0), P(G.cyl(0.6, 0.8, 1.8, 8), 0xf2c23a, 1, -3.9, 0), P(G.sph(0.6, 8), 0xf1c7a4, 1, -2.6, 0)];
      for (let k = 0; k < LIFT.n && !BL; k++) {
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
      if (BL) { sp.mesh.removeFromParent(); blackIce(K, BL, sp.poly, p); }
    }
    {
      const s = sAt(-160, 6), len = 9, h = 2.4, p = track.at(s);
      K.ramp(p.x, p.z, p.angle, len, W + 1, h, 0).mat = 'soft';
      if (BL) BL.place('kicker', p.x, 0.03, p.z, { ry: -p.angle });
      else K.mesh(wedge(len, h, 0.6, W + 1), K.std({ color: 0xf6faff, roughness: 0.9 }), p.x, 0.05, p.z).rotation.y = -p.angle;
      for (const sd of [-1, 1]) { const q = track.place(s + 3, sd * (W / 2 + (BL ? 2.5 : 1.6))); toy([P(G.cyl(0.25, 0.25, 6, 5), 0xc8283a, 0, 3, 0), P(G.box(2.4, 1.4, 0.2), 0xf2c23a, 1.2, 5.2, 0)], paint, q.x, 0, q.z, 0, { model: 'slalom' }); }
    }

    // ---------------- the town below the castle: houses, trees with lights, snow ----------------
    {
      const roofs = [0xc8283a, 0x1f8a5b, 0x2f6fe0, 0xe8b93a];
      let k = 0;
      for (const [x, z, a] of [[-60, 58, 0.1], [-20, 60, -0.1], [30, 56, 0.05], [80, 54, 0.12], [-30, -8, 0.0], [20, -8, 0.06], [70, -8, -0.05], [-150, -114, 0.2], [150, 112, -0.3], [120, -14, 0.1]]) {
        if (!X.clear(K, x, z, 9)) continue;
        if (BL) shadowShare(BL.place(`houses${(k++ % 3) + 1}`, x, 0, z, { ry: -a }), 0.4); else toy(X.chalet(14, 10, 8, roofs[k++ % 4]), lit, x, 0, z, a);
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
      const g = BL ? null : A.cal.g, used = new Set(DOORS.map((d) => d[3])), printed = [];
      let n = 1;
      if (g) { g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = '64px "Lilita One", sans-serif'; }
      for (const [x, z] of [[-150, 30], [-66, -68], [66, -8], [-120, 60], [150, 8], [-10, 58], [58, 58], [112, 112], [-60, 112], [20, 114], [-110, -112], [70, -114], [150, -112], [-140, -30], [44, -70], [0, -10], [-80, 40], [100, 60], [-170, -70], [170, 40]]) {
        while (used.has(n)) n++;
        if (n > 24) break;
        if (!X.clear(K, x, z, 8)) continue;
        if (BL) { printed.push({ n, x, z }); used.add(n); continue; }
        g.setLineDash([16, 10]); g.lineWidth = 5; g.strokeStyle = 'rgba(255,214,110,0.95)'; g.strokeRect(px(x) - 54, pz(z) - 40, 108, 80);
        g.setLineDash([]); g.lineWidth = 7; g.strokeStyle = '#14233a'; g.strokeText(String(n), px(x), pz(z) + 4);
        g.fillStyle = '#ffd66e'; g.fillText(String(n), px(x), pz(z) + 4);
        used.add(n);
      }
      if (BL) printDoors(K, BL, X, printed); else A.calTex.needsUpdate = true;
    }

    // ---------------- snowballs to push ----------------
    for (const [x, z, rad] of [[-80, 96, 2.2], [90, 90, 1.8], [60, 22, 2.4], [-40, 20, 1.6], [0, -36, 2.2], [110, -40, 1.8], [80, -102, 2.4], [-100, -98, 1.8], [-160, -30, 2.0], [-158, 40, 1.6]]) {
      const p = track.place(sAt(x, z), r.range(-5, 5)), m = K.add(BL ? new T.Group().add(BL.mesh('snowball')) : new T.Mesh(geoOf([P(G.ico(rad), 0xfafdff, 0, 0, 0)]), K.std({ vertexColors: true, roughness: 0.95, flatShading: true })));
      if (BL) m.children[0].scale.setScalar(rad);
      K.physics.addDynamic({ x: p.x, z: p.z, r: rad, m: 0.2 * rad * rad, h: rad * 2, mesh: m, friction: 3.5, baseY: rad, mat: 'soft' });
    }
    if (BL) { snowBanks(K, BL); joinShadows(K); }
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
        if (pu < DOOR.period - DOOR.show && u >= DOOR.period - DOOR.show) game.sound.cue('tick', { x: D.x, z: D.z, game });
        if (pu > u) game.sound.cue('clank', { x: D.x, z: D.z, game, vol: 0.7 });
      }
      if (doorOpen(u) || doorWarn(u)) for (const e of game.cars) { const d = (((D.s - e.trackS) % game.track.length) + game.track.length) % game.track.length; if (d < 26 && d > 0) e.holdT = 0.25; }
    });
  },

  animate(time) {
    if (!A || !A.doors.length) return;
    A.doors.forEach((D, i) => {
      const u = doorU(i, time), warn = doorShow(u);
      let a = 0;
      if (u < 0.18) a = u / 0.18; else if (u < DOOR.open - 0.3) a = 1; else if (u < DOOR.open) a = (DOOR.open - u) / 0.3;
      D.pivot.rotation.z = 0; D.pivot.rotation.x = D.side * a * 1.75 + (warn ? Math.sin(time * 40) * 0.035 : 0);
      D.pit.visible = a > 0.02;
      if (D.glow) D.glow.visible = warn && Math.sin(time * 18) > -0.2;
      else D.dm.emissiveIntensity = warn ? 0.5 + 0.5 * Math.sin(time * 18) : 0;
    });
    A.chairs.forEach((c, k) => {
      const [x, z, u] = A.liftAt(k, time), sway = Math.sin(time * 1.3 + k) * 0.06;
      c.m.position.set(x, LIFT.y, z); c.m.rotation.z = sway;
      c.m.visible = u > 0.02 && u < 0.98;
      c.sh.position.set(x + 6, 0.07, z + 5); c.sh.visible = c.m.visible;
    });
    if (A.lift) A.lift.move(time);
    for (const l of A.lights) l.twinkle(time);
  },
};

// ---------------- the winter table with models: the printed picture, snow banks, ice, the lift ----------------

// Flat printing on the calendar: coloured shapes in the order they are drawn, all in one mesh, sharp at any distance
function printer(K) {
  const { THREE: T } = K, pos = [], col = [], idx = [], c = new T.Color();
  const v = (x, z, color) => { c.set(color); pos.push(x, 0, z); col.push(c.r, c.g, c.b); return pos.length / 3 - 1; };
  const tri = (a, b, d) => { const X = (i) => pos[i * 3], Z = (i) => pos[i * 3 + 2]; if ((Z(b) - Z(a)) * (X(d) - X(a)) - (X(b) - X(a)) * (Z(d) - Z(a)) > 0) idx.push(a, b, d); else idx.push(a, d, b); };
  const S = {
    poly(pts, color) { const o = pos.length / 3; for (const [x, z] of pts) v(x, z, color); for (const f of T.ShapeUtils.triangulateShape(pts.map(([x, z]) => new T.Vector2(x, z)), [])) tri(o + f[0], o + f[1], o + f[2]); },
    fan(x, z, pts, color, rim = color) { const m = v(x, z, color), o = m + 1; for (const p of pts) v(p[0], p[1], rim); pts.forEach((_, i) => tri(m, o + i, o + ((i + 1) % pts.length))); },
    disc(x, z, r, color, rim = color, n = 28) { S.fan(x, z, [...Array(n)].map((_, i) => [x + r * Math.cos((i / n) * TAU), z + r * Math.sin((i / n) * TAU)]), color, rim); },
    star(x, z, r, color, n = 4, k = 0.22, a = 0) { S.fan(x, z, [...Array(n * 2)].map((_, i) => { const q = i % 2 ? r * k : r, t = a + (i * PI) / n; return [x + q * Math.sin(t), z - q * Math.cos(t)]; }), color); },
    rect(x0, z0, x1, z1, color) { S.poly([[x0, z0], [x1, z0], [x1, z1], [x0, z1]], color); },
    // a band between lines: rows of [zAt(x), colour] from north to south
    band(x0, x1, step, rows) { const n = Math.ceil((x1 - x0) / step), o = pos.length / 3; for (let i = 0; i <= n; i++) { const x = x0 + ((x1 - x0) * i) / n; for (const [zAt, color] of rows) v(x, zAt(x), color); } const m = rows.length; for (let i = 0; i < n; i++) for (let j = 0; j < m - 1; j++) { const a = o + i * m + j; tri(a, a + m, a + 1); tri(a + 1, a + m, a + m + 1); } },
    grid(nx, nz, at) { const o = pos.length / 3; for (let i = 0; i <= nx; i++) for (let j = 0; j <= nz; j++) v(...at(i, j)); for (let i = 0; i < nx; i++) for (let j = 0; j < nz; j++) { const a = o + i * (nz + 1) + j; tri(a, a + nz + 1, a + 1); tri(a + 1, a + nz + 1, a + nz + 2); } },
    line(pts, w, color) { for (let i = 0; i < pts.length - 1; i++) { const [a, b] = pts[i], [x, z] = pts[i + 1], l = Math.hypot(x - a, z - b) || 1, nx = (-(z - b) / l) * w / 2, nz = ((x - a) / l) * w / 2; S.poly([[a + nx, b + nz], [x + nx, z + nz], [x - nx, z - nz], [a - nx, b - nz]], color); } },
    done(y, order) {
      const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('color', new T.Float32BufferAttribute(col, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(pos.map((_, i) => (i % 3 === 1 ? 1 : 0)), 3)); g.setIndex(idx);
      const m = K.mesh(g, K.std({ color: 0xffffff, vertexColors: true, roughness: 0.85, depthFunc: T.AlwaysDepth }), 0, y, 0, { cast: false }); m.renderOrder = order; return m; // (drawn first of all, one shape over the other: what lies underneath then costs nothing)
    },
  };
  return S;
}

// the picture: a winter night over the Our valley, in paper-cut layers
function printNight(K, CW, CD) {
  const { THREE: T } = K, rr = K.rng(24), S = printer(K), rnd = (a, b) => a + (b - a) * rr(), hw = CW / 2, hd = CD / 2;
  // hills in layers: a bright line of snow along the crest, darker towards the foot
  const crest = (z0, a, b, p) => (x) => z0 + a * Math.sin(x * 0.021 + p) + b * Math.sin(x * 0.055 + 2.1 * p) + 0.35 * b * Math.sin(x * 0.13 + p);
  const layers = [[38, 7, 3, 0.4, '#a9c2ec', '#4d74bf', '#5a82ca'], [54, 6, 3.4, 2.3, '#bcd2f4', '#5c86cf', '#6a94d8'], [71, 5, 2.6, 4.4, '#cfe0fa', '#6c97d8', '#7ba6e2'], [97, 4, 2.2, 1.2, '#e2eefe', '#7fa9e2', '#8fb6ea'], [112, 3, 1.6, 3.3, '#eef6ff', '#92b8ea', '#a5c6f0']].map(([z0, a, b, p, top, mid, low]) => ({ at: crest(z0, a, b, p), top, mid, low }));
  // the sky with the milky way and the moon's glow, coloured at the corners of a fine grid: no steps, no texture
  const mx = 82, mz = -73, C = (h) => new T.Color(h), stops = [[0, C('#0c1846')], [0.35, C('#1a3684')], [0.62, C('#3f69bb')], [1, C('#5f8bd0')]], milk = C('#5f7fd0'), glow = C('#fff2c8'), c = new T.Color(), nx = 90, nz = 60;
  S.grid(nx, nz, (i, j) => {
    const x = -hw + (i / nx) * CW, z = Math.min(-hd + (j / nz) * CD, layers[0].at(x) + 3), u = (z + hd) / CD, k = stops.findIndex(([q]) => q >= u), [a, ca] = stops[Math.max(0, k - 1)], [b, cb] = stops[k], way = Math.exp(-(((z + 40 + 0.24 * x + 6 * Math.sin(x * 0.05)) / 22) ** 2)) * (0.7 + 0.3 * Math.sin(x * 0.11 + z * 0.07)), d = Math.hypot(x - mx, z - mz);
    c.copy(ca).lerp(cb, b > a ? (u - a) / (b - a) : 0).lerp(milk, 0.30 * way).lerp(glow, Math.min(1, 0.62 * Math.exp(-((d / 17) ** 2)) + 0.16 * Math.exp(-((d / 40) ** 2)))); return [x, z, c];
  });
  const board = new T.BoxGeometry(CW, 1.2, CD), sides = [...board.index.array]; sides.splice(12, 6); board.setIndex(sides); // (the picture is its top)
  K.mesh(board, K.std({ color: 0xa81c30, roughness: 0.8 }), 0, -0.58, 0, { cast: false });
  // stars, the moon with its craters, thin clouds
  for (let i = 0; i < 420; i++) { const x = rnd(-hw, hw), z = rnd(-hd, 44), big = rr() < 0.07; if (Math.hypot(x - mx, z - mz) < 17) continue; S.star(x, z, big ? rnd(1.5, 2.4) : rnd(0.35, 0.95), big ? '#fff2c4' : ['#ffffff', '#cfe0ff', '#fff0cc'][i % 3], 4, big ? 0.16 : 0.34, big ? 0 : rr()); }
  S.disc(mx, mz, 11.5, '#fff7dc', '#ffe9ae', 44);
  for (const [x, z, r] of [[-3.6, -3.4, 2.5], [3.8, 1.6, 3.0], [-2.6, 4.8, 1.7], [4.6, -5.4, 1.4], [-7.4, 1.2, 1.2], [0.6, -7.6, 1.0]]) S.disc(mx + x, mz + z, r, '#f3dca0', '#ecd08c', 20);
  const cloud = (x, z, w, col) => S.poly([...[...Array(17)].map((_, i) => [x - w + (i / 16) * 2 * w, z - Math.sin((i / 16) * PI) * w * 0.10 * (1 + 0.6 * Math.sin(i * 1.7))]), ...[...Array(9)].map((_, i) => [x + w - (i / 8) * 2 * w, z + Math.sin((i / 8) * PI) * w * 0.035])], col);
  cloud(mx + 7, mz + 7.5, 19, '#4a6cb4'); cloud(mx - 12, mz - 4, 12, '#38589f'); for (const [x, z, w] of [[-118, -72, 20], [-86, -18, 24], [28, 6, 26], [100, 6, 18], [-150, -108, 16]]) cloud(x, z, w, '#3a5ba6');
  const tree = (x, z, h, dark, snow) => { S.rect(x - h * 0.035, z - h * 0.12, x + h * 0.035, z, '#2a2440'); for (let i = 0; i < 4; i++) { const w = h * (0.30 - 0.055 * i), b = z - h * (0.08 + 0.21 * i), t = b - h * 0.34; S.poly([[x - w, b], [x - w * 0.5, b + h * 0.02], [x, b - h * 0.015], [x + w * 0.5, b + h * 0.02], [x + w, b], [x, t]], dark); S.poly([[x, t], [x + w * 0.62, b - h * 0.13], [x + w * 0.30, b - h * 0.15], [x + w * 0.05, b - h * 0.10], [x - w * 0.22, b - h * 0.16], [x - w * 0.52, b - h * 0.16]], snow); } };
  const house = (x, z, w, wall, roof = '#eaf3ff') => { const h = w * 0.62; S.rect(x - w / 2, z - h, x + w / 2, z, wall); S.poly([[x - w * 0.60, z - h * 0.96], [x - w * 0.34, z - h * 1.75], [x + w * 0.34, z - h * 1.75], [x + w * 0.60, z - h * 0.96]], roof); S.rect(x + w * 0.16, z - h * 2.0, x + w * 0.27, z - h * 1.7, '#7a4a48'); for (const q of [-0.30, 0, 0.30]) S.rect(x + q * w - w * 0.075, z - h * 0.75, x + q * w + w * 0.075, z - h * 0.35, '#ffd36a'); };
  layers.forEach((L, i) => {
    const foot = (x) => (layers[i + 1] ? Math.min(hd, layers[i + 1].at(x) + 1.5) : hd), upTo = (d) => (x) => Math.min(foot(x), L.at(x) + d); // each hill only as far as the next one covers it
    S.band(-hw, hw, 4, [[upTo(0), L.top], [upTo(1.3), L.top], [upTo(5 + i), L.mid], [upTo(26), L.low], [foot, L.low]]);
    const dark = ['#2a4688', '#22407e', '#1d3a74', '#1a3568', '#17305e'][i], snow = ['#8fabdc', '#a4beea', '#bcd2f4', '#d2e3fb', '#e6f1ff'][i];
    const list = [...Array(34 - i * 3)].map(() => { const x = rnd(-hw + 8, hw - 8); return [x, L.at(x) + rnd(1.5, 9 + i), rnd(7, 10.5) * (0.75 + 0.13 * i)]; }).sort((a, b) => a[1] - b[1]);
    for (const [x, z, h] of list) tree(x, z, h, dark, snow);
    if (i === 1) for (const [x, w, wall] of [[-84, 8, '#e8c9a0'], [-73, 6.5, '#d9a79a'], [-46, 8, '#c9d2c4'], [4, 7, '#e8c9a0'], [14, 8.5, '#d9b27a'], [66, 7, '#d9a79a']]) house(x, L.at(x) + 7.5, w, wall);
    if (i === 2) { // the village round its church, and the river Our
      for (const [x, w, wall] of [[-34, 9, '#efd6ac'], [-22, 8, '#e0aa98'], [-4, 8.5, '#efd6ac'], [8, 9, '#cfd8c8'], [104, 9, '#e8c088'], [-118, 9, '#cfd8c8']]) house(x, L.at(x) + 8, w, wall);
      const x = -13, z = L.at(-13) + 7.5; S.rect(x - 2.2, z - 13, x + 2.2, z, '#f2e2c4'); S.poly([[x - 2.7, z - 13], [x, z - 22], [x + 2.7, z - 13]], '#33508e'); S.rect(x - 0.5, z - 11, x + 0.5, z - 8, '#ffd36a'); S.star(x, z - 23, 1.3, '#ffe28a', 5, 0.42);
      const mid = (q) => 90 + 3.2 * Math.sin(q * 0.032 + 1) + 1.4 * Math.sin(q * 0.09); S.band(-hw, hw, 4, [[(q) => mid(q) - 3.4, '#dcebff'], [(q) => mid(q) - 2.6, '#2f5cae'], [(q) => mid(q), '#234c9c'], [(q) => mid(q) + 2.6, '#2f5cae'], [(q) => mid(q) + 3.4, '#dcebff']]);
      for (let j = 0; j < 46; j++) { const q = rnd(-hw + 6, hw - 6), w = rnd(1.5, 5), y = mid(q) + rnd(-2, 2); S.line([[q - w, y], [q + w, y]], 0.28, '#9fc4f2'); }
    }
  });
  // gold frame with a star in each corner
  const frame = (d, w, col) => { const a = hw - d, b = hd - d; S.rect(-a, -b, a, -b + w, col); S.rect(-a, b - w, a, b, col); S.rect(-a, -b, -a + w, b, col); S.rect(a - w, -b, a, b, col); };
  frame(0, 3.2, '#a81c30'); frame(3.2, 1.7, '#f0c455'); frame(6, 0.5, '#f0c455');
  for (const a of [-1, 1]) for (const b of [-1, 1]) { S.disc(a * (hw - 7), b * (hd - 7), 5.2, '#a81c30', '#a81c30', 24); S.star(a * (hw - 7), b * (hd - 7), 4.6, '#f0c455', 5, 0.42); }
  S.done(0.032, -100);
}

// the numbered doors that are only printed, and the title: one sheet of print; some doors have been opened already
function printDoors(K, BL, X, list) {
  const { THREE: T, TX } = K, open = list.filter(({ x, z }) => X.clear(K, x, z, 11) && X.clear(K, x, z - 14, 12)).sort((a, b) => a.n - b.n).slice(0, 5), shut = list.filter((d) => !open.includes(d) && Math.abs(d.x) < 160 && !(d.z > 100 && Math.abs(d.x) < 90)); // (not over the frame or the title)
  open.forEach(({ x, z }, i) => BL.place(`window${(i % 4) + 1}`, x, 0.05, z, { mat: BL.thin }).castShadow = false);
  const c = TX.makeCanvas(2048, 2048), g = c.getContext('2d'), pos = [], uv = [], idx = [], cw = 512, ch = 384;
  const quad = (x, z, w, d, u0, v0, u1, v1) => { const o = pos.length / 3; for (const [a, b] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) { pos.push(x + (a * w) / 2, 0, z + (b * d) / 2); uv.push(a < 0 ? u0 : u1, 1 - (b < 0 ? v0 : v1)); } idx.push(o, o + 2, o + 1, o, o + 3, o + 2); };
  const star = (x, y, r, n = 5, k = 0.45) => { g.beginPath(); for (let i = 0; i < n * 2; i++) { const q = i % 2 ? r * k : r, a = (i * PI) / n; g.lineTo(x + q * Math.sin(a), y - q * Math.cos(a)); } g.closePath(); g.fill(); };
  shut.slice(0, 16).forEach(({ n, x, z }, i) => {
    const x0 = (i % 4) * cw, y0 = Math.floor(i / 4) * ch, col = ['#a81c30', '#1c6a4c', '#23479c', '#8a5a14'][n % 4];
    g.save(); g.translate(x0, y0);
    g.fillStyle = col; g.globalAlpha = 0.80; g.fillRect(22, 22, cw - 44, ch - 44); g.globalAlpha = 1;
    g.strokeStyle = 'rgba(8,14,40,0.55)'; g.lineWidth = 9; g.strokeRect(20, 20, cw - 40, ch - 40);
    g.strokeStyle = '#fff6dc'; g.lineWidth = 6; g.setLineDash([22, 13]); g.strokeRect(20, 20, cw - 40, ch - 40); g.setLineDash([]);
    g.strokeStyle = 'rgba(240,196,85,0.9)'; g.lineWidth = 4; g.strokeRect(44, 44, cw - 88, ch - 88);
    g.fillStyle = '#f0c455'; for (const [a, b] of [[80, 80], [cw - 80, 80], [80, ch - 80], [cw - 80, ch - 80]]) star(a, b, 24);
    g.strokeStyle = 'rgba(240,196,85,0.45)'; g.lineWidth = 5; g.beginPath(); g.arc(cw / 2, ch / 2, 128, 0, 7); g.stroke();
    g.font = '210px "Lilita One", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = 22; g.strokeStyle = '#14203c'; g.strokeText(String(n), cw / 2, ch / 2 + 12); g.fillStyle = '#ffdf86'; g.fillText(String(n), cw / 2, ch / 2 + 12);
    g.restore();
    quad(x, z, 19.6, 14.7, x0 / 2048, y0 / 2048, (x0 + cw) / 2048, (y0 + ch) / 2048);
  });
  g.font = '150px "Lilita One", sans-serif'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; g.lineWidth = 26; g.strokeStyle = '#1c3470'; g.strokeText('Schéi Chrëschtdeeg · Veianen', 1024, 1800, 1960); g.fillStyle = '#ffe9b0'; g.fillText('Schéi Chrëschtdeeg · Veianen', 1024, 1800, 1960);
  quad(0, 110.8, 138, 13.5, 0, 1700 / 2048, 1, 1900 / 2048);
  const q = new T.BufferGeometry(); q.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); q.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); q.setAttribute('normal', new T.Float32BufferAttribute(pos.map((_, i) => (i % 3 === 1 ? 1 : 0)), 3)); q.setIndex(idx);
  K.mesh(q, K.std({ map: TX.toTexture(c, { wrap: false }), transparent: true, roughness: 0.8, depthWrite: false }), 0, 0.036, 0, { cast: false }).renderOrder = -2;
}

// what the snow plough pushed aside: a ridge of snow along both edges of the road
function snowBanks(K, BL) {
  const { THREE: T, track } = K, L = track.length, n = Math.ceil(L / 1.6), prof = [[-0.12, 0], [0.12, 0.5], [0.6, 0.98], [1.35, 0.86], [2.2, 0.38], [3.1, 0]], m = prof.length, pos = [], idx = [], solid = K.physics.colliders.filter((c) => !c.moverFn && c.h > 2);
  for (const side of [-1, 1]) {
    const o = pos.length / 3, w = (i, k, p) => Math.sin((i / n) * TAU * k + p + side);
    for (let i = 0; i < n; i++) {
      const s = (i / n) * L, wide = 1 + 0.16 * w(i, 61, 0) + 0.12 * w(i, 143, 2), mid = track.place(s, side * (W / 2 + 1.2)), free = !K.offRoad(mid.x, mid.z, 0.3) ? 0 : solid.some((c) => K.physics.circleVsCollider(mid.x, mid.z, 1.9, c)) ? 0.3 : 1; // (nothing where another stretch of road runs, low where something stands)
      const h = free * (0.95 + 0.20 * w(i, 47, 1) + 0.16 * w(i, 113, 3) + 0.14 * w(i, 257, 5));
      prof.forEach(([d, y], j) => { const p = track.place(s, side * (W / 2 + (d < 0 ? d + 0.1 * w(i, 199, j) : d * wide + 0.15 * w(i, 311, j * 1.7)))); pos.push(p.x, y * h + (y ? 0.10 * w(i, 389, j * 2.1) * h : 0), p.z); });
    }
    for (let i = 0; i < n; i++) for (let j = 0; j < m - 1; j++) { const a = o + i * m + j, b = o + ((i + 1) % n) * m + j; if (side > 0) idx.push(a, a + 1, b, a + 1, b + 1, b); else idx.push(a, b, a + 1, a + 1, b, b + 1); }
  }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals();
  if (g.attributes.normal.getY(2) < 0) { for (let i = 0; i < idx.length; i += 3) [idx[i + 1], idx[i + 2]] = [idx[i + 2], idx[i + 1]]; g.setIndex(idx); g.computeVertexNormals(); }
  BL.dress(g, { color: 0xf1f6ff, rough: 0.85, code: 31 }).castShadow = false;
  const a = g.attributes.aCol.array; for (let i = 0; i < a.length / 4; i++) { const j = i % m; if (j === 0 || j === m - 1 || j === 1) a.set(j === 1 ? [222, 233, 250] : [176, 198, 232], i * 4); } // blue shade at the foot
}

// the soft shadow spots under everything that stands still: one mesh for each strength instead of one for each spot
function joinShadows(K) {
  const { THREE: T } = K, by = new Map();
  for (const m of [...K.group.children]) if (m.isMesh && m.geometry === K._blobGeo) { const k = Math.round(m.material.opacity * 10); if (!by.has(k)) by.set(k, []); by.get(k).push(m); }
  for (const L of by.values()) {
    const im = new T.InstancedMesh(K._blobGeo, L[0].material, L.length); im.renderOrder = 1;
    L.forEach((m, i) => { m.updateMatrix(); im.setMatrixAt(i, m.matrix); m.removeFromParent(); }); im.computeBoundingSphere(); K.group.add(im);
  }
}

// black ice: dark and mirror-smooth in the middle, white frost at the rim, a few cracks
function blackIce(K, BL, poly, mid) {
  const { THREE: T } = K, rr = K.rng(9), rings = [[1, 0xf4f9ff], [0.93, 0xc4dcf0], [0.82, 0x86b2d6], [0.55, 0x4d7eac], [0, 0x3f6f9e]], n = poly.length, pos = [], col = [], idx = [];
  const put = (x, y, z, c) => { pos.push(x, y, z); col.push(c); return pos.length / 3 - 1; };
  rings.forEach(([k, c], j) => poly.forEach(([x, z]) => put(mid.x + (x - mid.x) * k, j ? 0.10 : 0.07, mid.z + (z - mid.z) * k, c)));
  for (let j = 0; j < rings.length - 1; j++) for (let i = 0; i < n; i++) { const a = j * n + i, b = j * n + ((i + 1) % n); idx.push(a, b, a + n, b, b + n, a + n); }
  for (let q = 0; q < 9; q++) {
    let a = rr() * TAU, x = mid.x + (rr() - 0.5) * 3, z = mid.z + (rr() - 0.5) * 3, w = 0.13;
    for (let i = 0; i < 6; i++) { const l = 0.7 + rr() * 1.1, x1 = x + Math.cos(a) * l, z1 = z + Math.sin(a) * l, nx = -Math.sin(a) * w, nz = Math.cos(a) * w, e = w * 0.72; if (!pointInPoly(mid.x + (x1 - mid.x) / 0.86, mid.z + (z1 - mid.z) / 0.86, poly)) break; const o = put(x + nx, 0.112, z + nz, 0xd6e8f6); put(x - nx, 0.112, z - nz, 0xd6e8f6); put(x1 - nx * e / w, 0.112, z1 - nz * e / w, 0xd6e8f6); put(x1 + nx * e / w, 0.112, z1 + nz * e / w, 0xd6e8f6); idx.push(o, o + 1, o + 2, o, o + 2, o + 3); x = x1; z = z1; w = e; a += (rr() - 0.5) * 1.3; }
  }
  for (let i = 0; i < idx.length; i += 3) { const [a, b, c] = [idx[i] * 3, idx[i + 1] * 3, idx[i + 2] * 3]; if ((pos[b + 2] - pos[a + 2]) * (pos[c] - pos[a]) - (pos[b] - pos[a]) * (pos[c + 2] - pos[a + 2]) < 0) [idx[i + 1], idx[i + 2]] = [idx[i + 2], idx[i + 1]]; }
  const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(pos.map((_, i) => (i % 3 === 1 ? 1 : 0)), 3)); g.setIndex(idx);
  const m = BL.dress(g, { rough: 0.05, coat: 1 }), a = g.attributes.aCol; m.castShadow = false;
  col.forEach((c, i) => { a.array[i * 4] = c >> 16 & 255; a.array[i * 4 + 1] = c >> 8 & 255; a.array[i * 4 + 2] = c & 255; });
}

// the chairlift: masts, the endless rope round the wheels of both stations, chairs going up on one side and down on the other
function liftRound(K, BL, at) {
  const { THREE: T } = K, R = LIFT.r, last = at.length - 1, dir = (a, b) => { const l = Math.hypot(b[0] - a[0], b[1] - a[1]); return [(b[0] - a[0]) / l, (b[1] - a[1]) / l]; };
  const d = at.map((_, i) => { const a = dir(at[Math.max(0, i - 1)], at[Math.max(1, i)]), b = dir(at[Math.min(last - 1, i)], at[Math.min(last, i + 1)]), l = Math.hypot(a[0] + b[0], a[1] + b[1]); return [(a[0] + b[0]) / l, (a[1] + b[1]) / l]; });
  at.forEach(([x, z], i) => { const end = i === 0 || i === last; BL.place(end ? 'station' : 'mast', x, 0, z, { ry: end ? (i ? 0.35 : -0.25) : -Math.atan2(d[i][1], d[i][0]) }); }); // (the huts turn their front to the camera)
  const pts = [], side = (i, s) => [at[i][0] - d[i][1] * R * s, at[i][1] + d[i][0] * R * s];
  const span = (p, q) => { for (let k = 0; k < 24; k++) { const u = k / 24; pts.push(new T.Vector3(p[0] + (q[0] - p[0]) * u, LIFT.y - 5.2 * u * (1 - u), p[1] + (q[1] - p[1]) * u)); } };
  const wheel = (i, s) => { const [x, z] = side(i, s), a = Math.atan2(z - at[i][1], x - at[i][0]); for (let k = 0; k < 10; k++) { const t = a - (k / 10) * PI; pts.push(new T.Vector3(at[i][0] + Math.cos(t) * R, LIFT.y, at[i][1] + Math.sin(t) * R)); } };
  for (let i = 0; i < last; i++) span(side(i, 1), side(i + 1, 1));
  wheel(last, 1);
  for (let i = last; i > 0; i--) span(side(i, -1), side(i - 1, -1));
  wheel(0, -1);
  const n = pts.length, len = [0]; for (let i = 0; i < n; i++) len.push(len[i] + pts[i].distanceTo(pts[(i + 1) % n]));
  BL.dress(new T.TubeGeometry({ getPointAt: (u) => pts[Math.round(u * n) % n], getTangentAt: (u) => { const i = Math.round(u * n) % n; return pts[(i + 1) % n].clone().sub(pts[(i + n - 1) % n]).normalize(); }, computeFrenetFrames: T.Curve.prototype.computeFrenetFrames }, n, 0.11, 5, true), { color: 0x1c1c20, rough: 0.5, metal: 0.4 });
  const coats = [0xd8323a, 0x2f8a5a, 0x3a6fd8, 0xe06aa0, 0x7a4ab8, 0xf08a2c], list = [...Array(LIFT.chairs)].map((_, i) => ({ x: at[0][0], y: LIFT.y, z: at[0][1], color: coats[i % 6] })), [im] = BL.many('chair', list, { cell: 0, mat: BL.thin }); im.frustumCulled = false; shadowShare(im, 0.4);
  const o = new T.Object3D(); o.rotation.order = 'YZX';
  return { move(t) {
    for (let k = 0; k < LIFT.chairs; k++) {
      const s = mod(t / LIFT.round + k / LIFT.chairs, 1) * len[n]; let i = 0, j = n; while (j - i > 1) { const m = (i + j) >> 1; if (len[m] <= s) i = m; else j = m; }
      const a = pts[i], b = pts[(i + 1) % n], c = pts[(i + 2) % n], u = (s - len[i]) / (len[i + 1] - len[i]), h0 = Math.atan2(b.z - a.z, b.x - a.x); let h1 = Math.atan2(c.z - b.z, c.x - b.x) - h0; h1 -= Math.round(h1 / TAU) * TAU;
      o.position.lerpVectors(a, b, u); o.rotation.set(0.05 * Math.sin(t * 0.9 + k * 2), -(h0 + h1 * u), 0.05 * Math.sin(t * 1.3 + k)); o.updateMatrix(); im.setMatrixAt(k, o.matrix);
    }
    im.instanceMatrix.needsUpdate = true;
  } };
}

// only the first share of a model's triangles throws a shadow: its large parts (big_first in the Blender script)
function shadowShare(m, share) { const g = m.geometry, n = Math.floor((g.index.count * share) / 3) * 3; m.onBeforeShadow = () => g.setDrawRange(0, n); m.onAfterShadow = () => g.setDrawRange(0, Infinity); return m; }
