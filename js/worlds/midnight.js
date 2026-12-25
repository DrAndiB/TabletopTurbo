// World: Stroke of Midnight (Gudde Rutsch!, Silvester Cup 4 of 4, the last table of the game). The party table on
// New Year's Eve, a minute before twelve. Bobsleighs drift a paper runner laid across the midnight-blue cloth; at
// the far end it swings round the face of the big clock that was taken off the wall, where the red second hand
// sweeps the inside of the bend against the traffic (keep to the outside, or time it). A table bomb pops every so
// often and showers the road with confetti (its fuse sparkles first), crémant has been spilt from a tipped bottle
// (slick), paper streamers lie across the runner (sticky), and corks roll about between the glasses.
import { tmTools, blast, mod, ss, cueOK } from './timemachine-kit.js';
import { xmasTools, bang } from './xmas-kit.js';
import { loadProps } from '../props.js';
import { pour, joined } from '../liquids.js';
import { pointInPoly } from '../util.js';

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

// ---------------- the pieces built here for the version with models ----------------
// the cloth: woven midnight blue with scattered gold foil stars and the creases it was folded by; the paper runner on it
function clothAndRunner(K, tb, TX) {
  const T = K.THREE, rr = K.rng(41), S = 1024, c = TX.makeCanvas(S), g = c.getContext('2d');
  g.fillStyle = '#1b2350'; g.fillRect(0, 0, S, S);
  for (let i = 0; i < 60; i++) { const x = rr() * S, y = rr() * S, R = 90 + rr() * 160; for (const dx of [-S, 0, S]) for (const dy of [-S, 0, S]) { const q = g.createRadialGradient(x + dx, y + dy, 0, x + dx, y + dy, R), a = i % 2 ? '60,78,160' : '8,10,34'; q.addColorStop(0, `rgba(${a},0.10)`); q.addColorStop(1, `rgba(${a},0)`); g.fillStyle = q; g.fillRect(x + dx - R, y + dy - R, 2 * R, 2 * R); } }
  for (let y = 0; y < S; y += 4) for (let x = 0; x < S; x += 4) { const up = ((x + y) / 4) % 2; g.fillStyle = up ? `rgba(120,140,225,${0.05 + rr() * 0.08})` : `rgba(4,6,24,${0.10 + rr() * 0.12})`; g.fillRect(x, y, up ? 4 : 3, up ? 2 : 4); }
  // stars: ten facets each, light and dark in turn, wrapped round the edges of the tile
  const star = (x0, y0, rad, turn) => {
    for (const dx of [-S, 0, S]) for (const dy of [-S, 0, S]) {
      const x = x0 + dx, y = y0 + dy; if (x < -rad || y < -rad || x > S + rad || y > S + rad) continue;
      const at = (i) => { const a = turn + (i / 10) * TAU - PI / 2, q = i % 2 ? rad * 0.43 : rad; return [x + Math.cos(a) * q, y + Math.sin(a) * q]; };
      for (let i = 0; i < 10; i++) { const u = at(i), v = at(i + 1); g.fillStyle = g.strokeStyle = i % 2 ? '#c8912a' : '#f4cd62'; g.lineWidth = 0.8; g.beginPath(); g.moveTo(x, y); g.lineTo(...u); g.lineTo(...v); g.closePath(); g.fill(); g.stroke(); }
    }
  };
  const put = [], far = (x, y, d) => put.every(([a, b, e]) => { let u = Math.abs(a - x), v = Math.abs(b - y); u = Math.min(u, S - u); v = Math.min(v, S - v); return Math.hypot(u, v) > d + e; });
  for (const [n, lo, hi, gap] of [[10, 30, 38, 92], [16, 17, 23, 50], [44, 4, 7, 22]]) for (let k = 0, i = 0; i < n && k < 4000; k++) { const x = rr() * S, y = rr() * S; if (!far(x, y, gap)) continue; put.push([x, y, gap * 0.5]); star(x, y, lo + rr() * (hi - lo), (rr() - 0.5) * 0.7); i++; }
  // folded twice each way: soft creases, told by the shading of the corners
  const w = tb.w + 6, d = tb.d + 6, line = (half, folds) => { const o = new Set(folds.flatMap((f) => [f - 1.6, f - 0.35, f + 0.35, f + 1.6])); for (let i = 0; i <= 44; i++) o.add(-half + (i / 44) * half * 2); return [...o].sort((a, b) => a - b); };
  const fx = [-93, 0, 93], fz = [-43, 43], xs = line(w / 2, fx), zs = line(d / 2, fz), pos = [], uv = [], col = [], idx = [];
  const crease = (v, folds) => { for (const f of folds) { const u = v - f; if (Math.abs(u) < 0.5) return u < 0 ? 1.34 : 0.74; } return 1; };
  for (const z of zs) for (const x of xs) { pos.push(x, 0, z); uv.push(x / w + 0.5, 0.5 - z / d); const k = crease(x, fx) * crease(z, fz) * (1 + 0.09 * Math.sin(x * 0.05 + 1.3 * Math.sin(z * 0.043)) + 0.05 * Math.sin(z * 0.11 + x * 0.03)); col.push(k, k, k); }
  const nx = xs.length; for (let b = 0; b < zs.length - 1; b++) for (let a = 0; a < nx - 1; a++) { const i = b * nx + a; idx.push(i, i + nx, i + 1, i + 1, i + nx, i + nx + 1); }
  const geo = new T.BufferGeometry(); geo.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); geo.setAttribute('uv', new T.Float32BufferAttribute(uv, 2)); geo.setAttribute('color', new T.Float32BufferAttribute(col, 3)); geo.setIndex(idx); geo.computeVertexNormals();
  K.mesh(geo, K.std({ map: TX.toTexture(c, { repeat: [8, 5.5] }), roughness: 0.9, vertexColors: true }), 0, 0.02, 0, { cast: false });
  // the runner: heavy cream paper with a double gold line and pale fireworks printed on it
  const M = 512, B = 42, pc = TX.makeCanvas(M + 2 * B, M), h = pc.getContext('2d'); // (B: a strip on either side for its shadow on the cloth)
  h.translate(B, 0); h.fillStyle = '#f5eddc'; h.fillRect(0, 0, M, M);
  for (let i = 0; i < 2600; i++) { h.fillStyle = `rgba(${rr() < 0.5 ? '255,252,240' : '150,128,88'},${0.04 + rr() * 0.07})`; h.fillRect(rr() * M, rr() * M, 2 + rr() * 12, 1.2); }
  for (const [bx, by, R, n] of [[190, 130, 92, 18], [330, 372, 78, 16], [150, 400, 40, 12], [366, 160, 36, 12]]) for (let i = 0; i < n; i++) {
    const a = (i / n) * TAU, q = R * (i % 2 ? 0.72 : 1); h.strokeStyle = h.fillStyle = 'rgba(206,164,84,0.30)'; h.lineWidth = 2.4; h.lineCap = 'round'; h.beginPath(); h.moveTo(bx + Math.cos(a) * R * 0.22, by + Math.sin(a) * R * 0.22); h.lineTo(bx + Math.cos(a) * q * 0.86, by + Math.sin(a) * q * 0.86); h.stroke(); h.beginPath(); h.arc(bx + Math.cos(a) * q, by + Math.sin(a) * q, 3.4, 0, TAU); h.fill();
  }
  for (const m of [0, 1]) { const X = (u, v) => (m ? M - u - v : u); h.fillStyle = '#d9a336'; h.fillRect(X(20, 22), 0, 22, M); h.fillStyle = '#f3cf6e'; h.fillRect(X(25, 7), 0, 7, M); h.fillStyle = '#d9a336'; h.fillRect(X(52, 5), 0, 5, M); h.fillStyle = 'rgba(120,96,60,0.30)'; h.fillRect(X(0, 4), 0, 4, M); }
  for (const m of [0, 1]) { const x0 = m ? M + B : -B, x1 = m ? M : 0, q = h.createLinearGradient(x0, 0, x1, 0); q.addColorStop(0, 'rgba(0,0,0,0)'); q.addColorStop(0.5, 'rgba(0,0,0,0.16)'); q.addColorStop(1, 'rgba(0,0,0,0.60)'); h.clearRect(Math.min(x0, x1), 0, B, M); h.fillStyle = q; h.fillRect(Math.min(x0, x1), 0, B, M); }
  K.ribbon({ mat: K.std({ map: TX.toTexture(pc), roughness: 0.72, transparent: true }), y: 0.09, vScale: 16, widthFn: (v) => v * (1 + 2 * B / M) }).renderOrder = -1;
}

// the dial and its brass bezel, which runs under the paper where the runner crosses it
function dial(K, TX, { x, z, face }, BL) {
  const T = K.THREE, S = 2048, m = S / 2, k = m / face, c = TX.makeCanvas(S), g = c.getContext('2d'), CREAM = '#f6e9c0';
  const bg = g.createRadialGradient(m, m, 0, m, m, m); bg.addColorStop(0, '#34406a'); bg.addColorStop(0.45, '#232b49'); bg.addColorStop(1, '#141a2e'); g.fillStyle = bg; g.beginPath(); g.arc(m, m, m - 2, 0, TAU); g.fill();
  for (let i = 0; i < 240; i++) { const a = (i / 240) * TAU; g.strokeStyle = i % 2 ? 'rgba(255,236,190,0.055)' : 'rgba(0,0,0,0.10)'; g.lineWidth = 5; g.beginPath(); g.moveTo(m + Math.cos(a) * 27 * k * 0.12, m + Math.sin(a) * 27 * k * 0.12); g.lineTo(m + Math.cos(a) * 26 * k, m + Math.sin(a) * 26 * k); g.stroke(); } // sunburst in the middle
  const ring = (rad, w, col) => { g.strokeStyle = col; g.lineWidth = w * k; g.beginPath(); g.arc(m, m, rad * k, 0, TAU); g.stroke(); };
  ring(26.4, 0.5, '#d9a336'); ring(27.4, 0.16, '#d9a336'); ring(45.6, 0.18, 'rgba(217,163,54,0.75)'); ring(75.6, 0.34, CREAM); ring(77.2, 1.7, '#d9a336'); ring(68.2, 0.16, 'rgba(246,233,192,0.6)');
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(13 * k)}px "Lilita One", sans-serif`; g.lineJoin = 'round';
  for (let i = 1; i <= 12; i++) {
    const a = (i / 12) * TAU - PI / 2, u = m + Math.cos(a) * 36.4 * k, v = m + Math.sin(a) * 36.4 * k + 4, t = String(i);
    g.fillStyle = 'rgba(0,0,0,0.45)'; g.fillText(t, u + 6, v + 9); g.strokeStyle = '#c8912a'; g.lineWidth = 11; g.strokeText(t, u, v); g.fillStyle = CREAM; g.fillText(t, u, v);
  }
  for (let i = 0; i < 60; i++) {
    const a = (i / 60) * TAU, big = i % 5 === 0, r0 = (big ? 69 : 72.2) * k, r1 = 75 * k; g.strokeStyle = CREAM; g.lineWidth = big ? 20 : 6; g.beginPath(); g.moveTo(m + Math.cos(a) * r0, m + Math.sin(a) * r0); g.lineTo(m + Math.cos(a) * r1, m + Math.sin(a) * r1); g.stroke();
    if (big) { g.strokeStyle = '#d9a336'; g.lineWidth = 7; g.beginPath(); g.moveTo(m + Math.cos(a) * (r0 + 12), m + Math.sin(a) * (r0 + 12)); g.lineTo(m + Math.cos(a) * (r1 - 8), m + Math.sin(a) * (r1 - 8)); g.stroke(); }
  }
  g.fillStyle = '#e8bd55'; g.font = `${Math.round(4.6 * k)}px "Lilita One", sans-serif`; g.fillText('GUDDE RUTSCH', m, m + 14.5 * k);
  K.mesh(new T.CircleGeometry(face, 96), K.std({ map: TX.toTexture(c, { wrap: false }), roughness: 0.5 }), x, 0.05, z, { rx: -PI / 2, cast: false });
  const prof = [[-2.0, 0], [-1.9, 0.7], [-1.45, 1.25], [-1.0, 1.3], [-0.85, 1.05], [-0.6, 1.05], [-0.4, 1.6], [0.2, 2.15], [0.9, 2.1], [1.5, 1.5], [1.8, 0.8], [1.9, 0]], n = 288, pos = [], idx = [], pn = prof.length;
  for (let i = 0; i <= n; i++) {
    const a = (i / n) * TAU, cs = Math.cos(a), sn = Math.sin(a), off = K.track.nearest(x + cs * (face + 1), z + sn * (face + 1)).dist - W / 2, up = 0.02 + 0.98 * ss(0.3, 11, off);
    for (const [u, y] of prof) pos.push(cs * (face + 1 + u), 0.02 + y * up, sn * (face + 1 + u));
    if (i < n) for (let j = 0; j < pn - 1; j++) { const o = i * pn + j; idx.push(o, o + pn, o + 1, o + 1, o + pn, o + pn + 1); }
  }
  const geo = new T.BufferGeometry(); geo.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); geo.setIndex(idx); geo.computeVertexNormals();
  BL.dress(geo, { color: 0xf0bf4c, rough: 0.3, metal: 0.75, coat: 0.4 }, x, 0, z);
}

// champagne flutes: one mesh each for all the glass, all the wine and its bubbles
function flutes(K, list) {
  const T = K.THREE, full = list.filter((o) => o.full), top = 19.4, rr = K.rng(9);
  const glass = K.glass(0xffffff, 0.07, { side: T.FrontSide, envMapIntensity: 1.6 });
  // the rim and the flanks, where one looks through more glass, are denser and catch the light
  glass.onBeforeCompile = (sh) => { sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', 'float flank = pow(1.0 - abs(dot(normalize(vViewPosition), normal)), 2.0); diffuseColor.a = mix(diffuseColor.a, 0.7, flank); outgoingLight += vec3(0.24, 0.26, 0.32) * flank;\n#include <opaque_fragment>'); };
  const prof = [[0.01, 0], [3.2, 0], [3.3, 0.12], [3.1, 0.3], [0.55, 0.45], [0.32, 1.2], [0.3, 8.2], [0.5, 8.7], [0.42, 9.2], [1.2, 10.3], [2.1, 12.6], [2.55, 16], [2.6, 20], [2.5, 22], [2.38, 22], [2.48, 20], [2.43, 16], [1.98, 12.7], [1.05, 10.5], [0.2, 10.1], [0.01, 10.1]];
  K.instances(K.lathe(prof, 36), glass, list, { cast: false }).renderOrder = 4;
  const wine = K.instances(K.lathe([[0.01, 10.15], [1.0, 10.55], [1.93, 12.75], [2.38, 16], [2.42, top - 0.1], [2.3, top], [0.01, top]], 30), K.phys({ color: 0xe6a82c, emissive: 0x9a6208, emissiveIntensity: 0.6, roughness: 0.06, clearcoat: 1, transparent: true, opacity: 0.8, depthWrite: false }), full, { cast: false }); wine.renderOrder = 2;
  // foam along the glass and pearls rising from the bottom
  const pearls = []; for (const o of full) for (let k = 0; k < 16; k++) { const a = rr() * TAU, q = k < 9 ? 0.18 : 0.4 + rr() * 1.2; pearls.push({ x: o.x + Math.cos(a) * q, z: o.z + Math.sin(a) * q, y: 11, s: 0.10 + rr() * 0.08, ph: rr() * 9, sp: 2.2 + rr() * 1.6 }); }
  const foam = pearls.length; for (const o of full) for (let k = 0; k < 26; k++) { const a = (k / 26) * TAU + rr() * 0.2, q = 2.18 + rr() * 0.12; pearls.push({ x: o.x + Math.cos(a) * q, z: o.z + Math.sin(a) * q, y: top, s: 0.09 + rr() * 0.10 }); }
  const im = K.instances(new T.SphereGeometry(1, 7, 4), new T.MeshBasicMaterial({ color: 0xfff4cc, transparent: true, opacity: 0.85, depthWrite: false }), pearls, { cast: false, receive: false }), e = im.instanceMatrix; im.renderOrder = 3; im.boundingSphere = new T.Sphere(im.boundingSphere.center.clone(), im.boundingSphere.radius + 10);
  A.bubbles = (time) => { for (let i = 0; i < foam; i++) { const b = pearls[i]; e.array[i * 16 + 13] = 10.9 + mod(time * b.sp + b.ph, top - 11.1); } e.needsUpdate = true; };
}

// paper streamers: each a list of [x, y, z, half width across x, z] and a colour, collected and drawn as one mesh
const LUCK = [-60, -50]; // the horseshoe
const PARTY = [0xf05aa8, 0x35b4ea, 0xf7c23a, 0x6ccf52, 0xf2603a, 0x9a6cf0];
function tangle(papers, rr, poly, at) { // over the sticky spot, thick enough to be seen as something to steer round
  const xs = poly.map((p) => p[0]), zs = poly.map((p) => p[1]), lo = [Math.min(...xs), Math.min(...zs)], hi = [Math.max(...xs), Math.max(...zs)], inside = (x, z) => pointInPoly(x, z, poly);
  for (let n = 0, k = 0; n < 62 && k < 3000; k++) {
    let x = lo[0] + rr() * (hi[0] - lo[0]), z = lo[1] + rr() * (hi[1] - lo[1]), a = rr() * TAU, turn = 0; if (!inside(x, z)) continue;
    const path = [], ph = rr() * 9, kink = 0.4 + rr() * 0.3, side = rr() < 0.5 ? -1 : 1;
    for (let i = 0; i < 46; i++) {
      turn = turn * 0.88 + (rr() - 0.5) * 0.34; a += turn; let t = 0; while (t < 14 && !inside(x + Math.cos(a) * 0.9, z + Math.sin(a) * 0.9)) { a += 0.45 * side; t++; } // (turns back at the edge)
      if (t === 14) break; x += Math.cos(a) * 0.42; z += Math.sin(a) * 0.42; path.push([x, z, a, Math.abs(Math.sin(i * kink + ph))]);
    }
    if (path.length < 12) continue; papers.push({ path, w: 0.27, y: 0.13 + (n % 25) * 0.014, h: 0.5, color: PARTY[Math.floor(rr() * PARTY.length)] }); n++;
  }
}
function streamers(K, X, papers, rr) { // thrown over the table in loops, clear of the runner and of whatever stands there
  const free = (a, b) => X.clear(K, a, b, 1.4) && Math.hypot(a - CLOCK.x, b - CLOCK.z) > CLOCK.face + 5 && Math.hypot(a - LUCK[0], b - LUCK[1]) > 8 && !(Math.abs(a + 40) < 39 && Math.abs(b - 108) < 8);
  for (let n = 0, k = 0; n < 24 && k < 2500; k++) {
    let x = (rr() - 0.5) * 360, z = (rr() - 0.5) * 244, a = rr() * TAU, f = rr() * TAU, turn = 0, ok = true; const path = [], R0 = 1.3 + rr() * 0.9, side = rr() < 0.5 ? -1 : 1, N = 110 + Math.floor(rr() * 70), at = (u, v, q, R) => [u + Math.cos(q) * R, v + Math.sin(q) * R];
    let [u0, v0] = at(x, z, f, R0);
    for (let i = 0; i < N && ok; i++) {
      turn = turn * 0.94 + (rr() - 0.5) * 0.05; a += turn; x += Math.cos(a) * 0.15; z += Math.sin(a) * 0.15; f += side * 0.22; const [u, v] = at(x, z, f, R0 * (0.78 + 0.22 * Math.sin(i * 0.05 + 1)));
      ok = i % 4 > 0 || free(u, v); path.push([u, v, Math.atan2(v - v0, u - u0), 0.5 + 0.5 * Math.sin(f * 1.0 + 0.8)]); u0 = u; v0 = v;
    }
    if (!ok) continue; papers.push({ path: path.slice(1), w: 0.30, y: 0.05, rise: 0.0022, h: 0.34, color: PARTY[n % PARTY.length] }); n++;
  }
}
function paperMesh(K, papers, BL) { // all of it, with the curls and the confetti (models: x, y, z, ry, s, sx, shape)
  const T = K.THREE, pos = [], col = [], idx = [], c = new T.Color(), shapes = {};
  for (const { path, w, h, color, rise = 0, x, y, z, ry, s, sx = 1, shape } of papers) {
    c.set(color); let o = pos.length / 3;
    if (shape) {
      const g = shapes[shape] ||= BL.mesh(shape).geometry, p = g.attributes.position, a = g.attributes.aCol, cs = Math.cos(ry), sn = Math.sin(ry);
      for (let i = 0; i < p.count; i++) { const u = p.getX(i) * s * sx, v = p.getZ(i) * s, k = (a.array[i * a.itemSize] / 255) ** 2.2; pos.push(x + u * cs + v * sn, y + p.getY(i) * s, z - u * sn + v * cs); col.push(c.r * k, c.g * k, c.b * k); }
      const n = g.index ? g.index.count : p.count; for (let i = 0; i < n; i++) idx.push(o + (g.index ? g.index.getX(i) : i));
    } else path.forEach(([px, pz, a, up], i) => {
      const sh = 0.72 + 0.36 * up; for (const q of [-1, 1]) { pos.push(px - Math.sin(a) * w * q, y + rise * i + h * up * up, pz + Math.cos(a) * w * q); col.push(c.r * sh, c.g * sh, c.b * sh); }
      if (i) idx.push(o - 2, o - 1, o, o - 1, o + 1, o); o += 2;
    });
  }
  const geo = new T.BufferGeometry(); geo.setAttribute('position', new T.Float32BufferAttribute(pos, 3)); geo.setAttribute('color', new T.Float32BufferAttribute(col, 3)); geo.setIndex(idx); geo.computeVertexNormals();
  K.mesh(geo, K.std({ color: 0xffffff, roughness: 0.5, vertexColors: true, side: T.DoubleSide }), 0, 0, 0, { cast: false });
}

// the soft shadows under things, all in one
function contacts(K, TX, list) {
  const T = K.THREE; K.instances(new T.PlaneGeometry(2, 2).rotateX(-PI / 2), new T.MeshBasicMaterial({ color: 0x000000, transparent: true, opacity: 0.36, alphaMap: TX.blobShadowTexture(), depthWrite: false }), list.map(([x, z, sx, sz = sx, , a = 0]) => ({ x, y: 0.06, z, sx, sz, sy: 1, ry: -a })), { cast: false, receive: false }).renderOrder = 1;
}

// the warm light that candles and sparklers throw on the cloth
function warmth(K, TX, list) {
  const T = K.THREE, c = TX.makeCanvas(128), g = c.getContext('2d'), q = g.createRadialGradient(64, 64, 0, 64, 64, 64); for (const [o, a] of [[0, 0.75], [0.25, 0.4], [0.6, 0.1], [1, 0]]) q.addColorStop(o, `rgba(255,255,255,${a})`); g.fillStyle = q; g.fillRect(0, 0, 128, 128);
  K.instances(new T.PlaneGeometry(2, 2).rotateX(-PI / 2), new T.MeshBasicMaterial({ color: 0x9a6c34, map: TX.toTexture(c, { wrap: false }), transparent: true, blending: T.AdditiveBlending, depthWrite: false }), list.map(([x, z, s]) => ({ x, y: 0.14, z, s })), { cast: false, receive: false }).renderOrder = 1;
}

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
  wetColors: { wine: 0xc9ac54 }, // tracks that wheels carry out of the spilt Crémant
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
    // objects made in Blender (_dev/props/midnight.py); without them (props=old, or no file) the simple shapes below stay
    const BL = K.simpleProps ? null : await loadProps('midnight xmas', K.group); TM.use(BL);
    const { G, P, toy, table, startLine, sAt } = TM;
    const X = xmasTools(TM);
    A = { haz: [], hand: null, sparks: [], prevB: null, bits: null, fw: null, flames: [], model: !!BL, bubbles: null };
    const glows = [], papers = [], shades = []; // models only: [x, z, radius] of warm light on the cloth; strips of paper streamer; contact shadows
    const contact = (...a) => (BL ? shades.push(a) : K.contact(...a));
    const paint = K.plastic(0xffffff, 0.45, { vertexColors: true });
    const shiny = K.phys({ color: 0xffffff, roughness: 0.18, metalness: 0.7, clearcoat: 1, vertexColors: true });
    const glass = K.phys({ color: 0xdfeee8, roughness: 0.04, transparent: true, opacity: 0.32, clearcoat: 1 });

    // ---------------- the cloth: midnight blue with small gold stars; the paper runner ----------------
    table({ w: TB.w, d: TB.d, wood: [0x5a3a2a, 0x2e1c14, 0x7a5238], floorA: '#1a1622', floorB: '#120f1a' });
    if (BL) clothAndRunner(K, TB, TX); else {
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
    }
    startLine(START, 0.12, '#1c2452', '#f6efe0');

    // ---------------- the clock: its face under the bend, hands at a minute to twelve, the sweeping second hand ----------------
    {
      const { x, z, face, len } = CLOCK;
      const sh = new T.Group();
      if (BL) {
        dial(K, TX, CLOCK, BL);
        BL.place('hands', x, 0.06, z).castShadow = false; // hour and minute hand, a minute to twelve
        sh.add(BL.mesh('sechand'));
      } else {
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
        const bar = new T.Mesh(new T.BoxGeometry(len + 10, 0.7, 1.5), K.std({ color: 0xd8202a, roughness: 0.4, emissive: 0xd8202a, emissiveIntensity: 0.35 })); bar.position.x = (len - 10) / 2; bar.castShadow = true;
        const tip = new T.Mesh(new T.CylinderGeometry(2.2, 2.2, 0.8, 16), K.std({ color: 0xd8202a, roughness: 0.4 })); tip.position.x = -10;
        const hub = new T.Mesh(new T.CylinderGeometry(3, 3, 1.6, 20), K.metal(0xe8b93a, 0.3));
        sh.add(bar, tip, hub);
      }
      K.add(sh); sh.position.set(x, 1.1, z);
      A.hand = sh;
      K.mover({ mat: 'metal', type: 'box', hw: len / 2 - 4, hd: 0.9, h: 3 }, (t) => { const a = handA(t); return { x: x + Math.cos(a) * (len / 2 + 4), z: z + Math.sin(a) * (len / 2 + 4), angle: a }; });
      K.circle(x, z, 3, 2, { mat: 'metal' });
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
      if (BL) {
        BL.place('bomb', x, 0, z);
        A.fuse = BL.mesh('sparkstar'); A.fuse.castShadow = false; A.fuse.position.set(x - 0.5, 12.5, z); K.group.add(A.fuse);
      } else {
        toy([P(G.cyl(4.2, 4.6, 9, 20), 0xc8283a, 0, 4.5, 0), P(G.cyl(4.3, 4.3, 1, 20), 0xe8b93a, 0, 8.6, 0), P(G.cyl(4.7, 4.7, 0.8, 20), 0xe8b93a, 0, 0.4, 0), P(G.cyl(0.14, 0.14, 3.4, 5), 0x3a3a3a, 0, 10.6, 0, { rz: 0.3 })], paint, x, 0, z);
        for (let i = 0; i < 6; i++) { const a = (i / 6) * TAU; toy([P(G.box(1.2, 0.2, 1.2), 0xfff2b0, Math.cos(a) * 4.5, 3 + (i % 3) * 2, Math.sin(a) * 4.5, { ry: a, rx: PI / 4 })], shiny, x, 0, z); }
        A.fuse = K.mesh(new T.SphereGeometry(0.8, 8, 6), K.std({ color: 0xfff2b0, emissive: 0xffc23a, emissiveIntensity: 0, roughness: 0.3 }), x - 0.5, 12.4, z, { cast: false });
      }
      K.circle(x, z, 4.8, 10, { mat: 'paper' }); contact(x, z, 6.5, 6.5, 0.45);
      const bits = [], cols = [0xffd27a, 0xff5a4a, 0x7ad0ff, 0x9dff7a, 0xff9ae0, 0xffffff];
      for (let i = 0; i < 90; i++) bits.push({ x, y: -5, z, s: 1, color: r.pick(cols) });
      if (BL) { A.bits = BL.many('conf1', bits, { cell: 0, cast: false, mat: BL.thin })[0]; A.bits.boundingSphere = new T.Sphere(new T.Vector3(x, 8, z), BOMB.r + 12); } // (they fly out of the sphere they start in)
      else A.bits = K.instances(new T.BoxGeometry(0.9, 0.08, 0.9), K.std({ color: 0xffffff, roughness: 0.4, metalness: 0.4 }), bits, { colors: true, cast: false });
      A.bitSeed = bits.map(() => [r() * TAU, r.range(5, BOMB.r), r.range(18, 34), r() * 6]);
      const s = sAt(x, -66);
      A.haz.push({ s, lo: -W / 2, hi: W / 2, warn: 'Table bomb', busy: (t) => { const u = bombU(t); return u > BOMB.period - 0.5 || u < 0.3; }, warnBusy: (t) => { const u = bombU(t); return u > BOMB.period - BOMB.warn - 0.4 || u < 0.3; } });
    }

    // ---------------- crémant: a tipped bottle, the spill (slick), flutes; streamers (sticky); sparklers ----------------
    {
      const p = track.place(sAt(-150, 4), 2);
      const sp = K.spill(p.x, p.z, 6.4, K.liquid(0xf2d27a, { roughness: 0.06, transparent: true, opacity: 0.7 }), { lump: 0.5, stretch: 1.9, angle: 0.9, thick: 0.08, y: 0.13 });
      K.surface('slick', { poly: sp.poly, liquid: 'wine' });
      if (BL) { sp.mesh.removeFromParent(); pour(K, [{ poly: joined([sp.poly], p.x, p.z, 90, 0), x: p.x, z: p.z, y: 0.12, h: 0.3, near: true }], 'wine', { look: 'riesling', envMapIntensity: 1.2 }); }
      const bx = p.x + 24, bz = p.z - 4;
      if (X.clear(K, bx, bz, 9)) {
        if (BL) BL.place('bottle', bx, 0, bz, { ry: 0.25 });
        else toy([P(G.cyl(4.2, 4.2, 15, 20), 0x1f4a2a, 0, 4.2, 0, { rz: PI / 2 }), P(G.cyl(1.4, 4.2, 6, 20), 0x1f4a2a, -10.4, 4.2, 0, { rz: PI / 2 }), P(G.cyl(1.4, 1.4, 5, 14), 0xe8b93a, -15.6, 4.2, 0, { rz: PI / 2 }), P(G.cyl(4.25, 4.25, 6, 20), 0xf6efe0, 1, 4.2, 0, { rz: PI / 2 })], shiny, bx, 0, bz, 0.25);
        K.capsule(bx - 14, bz + 3.6, bx + 7, bz - 1.8, 4.2, 8.4, { mat: 'glass' }); contact(bx - 3, bz, 15, 6, 0.45, 0.25);
      }
      const glasses = [];
      const flute = K.lathe([[0, 0.1], [3.2, 0.1], [3.2, 0.4], [0.4, 0.7], [0.4, 9], [1.4, 10], [2.6, 14], [2.9, 22], [2.7, 22], [2.4, 14.2], [0.3, 10.4], [0, 10.4]], 20);
      let n = 0;
      for (const [fx, fz, full] of [[-100, 26, 1], [-112, 44, 1], [-88, 52, 0], [60, 20, 1], [44, 6, 0], [-60, -30, 1], [0, 100, 1], [140, 104, 0], [-176, -112, 1]]) {
        if (n >= 7 || !X.clear(K, fx, fz, 4.5)) continue;
        if (BL) glasses.push({ x: fx, z: fz, full }); else K.mesh(flute, glass, fx, 0, fz);
        if (full && !BL) K.mesh(new T.CylinderGeometry(2.6, 1.3, 7, 14), K.liquid(0xf2d27a, { roughness: 0.1, transparent: true, opacity: 0.75 }), fx, 16.5, fz, { cast: false });
        K.circle(fx, fz, 3.3, 22, { mat: 'glass' }); contact(fx, fz, 4.6, 4.6, 0.35); n++;
      }
      if (BL) flutes(K, glasses);
      const q = track.place(sAt(-104, 86), 0);
      const st = K.spill(q.x, q.z, 5.2, K.std({ color: 0xff9ae0, roughness: 0.7 }), { lump: 0.8, stretch: 2, angle: 0.4, thick: 0.1, y: 0.13 });
      K.surface('sticky', { poly: st.poly });
      if (BL) { st.mesh.removeFromParent(); tangle(papers, K.rng(77), st.poly, q); }
      const curls = [];
      for (let i = 0; i < 46; i++) curls.push({ x: q.x + r.range(-10, 10), y: 0.5, z: q.z + r.range(-6, 6), ry: r() * 6, rx: PI / 2, s: r.range(0.7, 1.5), color: r.pick([0xff9ae0, 0x7ad0ff, 0xffd27a, 0x9dff7a]) });
      if (BL) curls.filter((o) => pointInPoly(o.x, o.z, st.poly)).forEach((o, i) => papers.push({ ...o, y: 0.2, s: o.s * 0.62, sx: i % 2 ? 0.75 : 1.2, shape: 'curl' }));
      else K.instances(new T.TorusGeometry(1.2, 0.16, 5, 14, PI * 1.5), K.std({ color: 0xffffff, roughness: 0.6 }), curls, { colors: true, cast: false });
      for (const [sx, sz] of [[40, 84], [-30, 30], [150, -100]]) {
        if (!X.clear(K, sx, sz, 3)) continue;
        if (BL) { BL.place('sparkler', sx, 0, sz); glows.push([sx - 1.7, sz, 15]); }
        else toy([P(G.cyl(2.6, 3, 2, 14), 0x8a8e96, 0, 1, 0), P(G.cyl(0.1, 0.1, 16, 5), 0x8a8e96, 0, 10, 0, { rz: 0.12 }), P(G.cyl(0.3, 0.3, 9, 6), 0x5a5a5a, -1.1, 14, 0, { rz: 0.12 })], paint, sx, 0, sz);
        const m = BL ? BL.mesh('sparkstar') : K.mesh(new T.IcosahedronGeometry(1.6, 0), K.std({ color: 0xfff6d0, emissive: 0xffd27a, emissiveIntensity: 3, roughness: 0.3 }), sx - 1.7, 18.6, sz, { cast: false });
        if (BL) { m.castShadow = false; m.position.set(sx - 1.7, 18.6, sz); K.group.add(m); }
        A.sparks.push(m); K.circle(sx, sz, 2.8, 4, { mat: 'metal' });
      }
    }

    // ---------------- luck for the new year: a marzipan pig, a clover, a horseshoe; the year in gold; candles ----------------
    {
      const sp = X.freeSpot(K, [[-40, 6], [-70, 30], [50, 96], [-20, -20]], 13);
      if (sp) X.yearSign(K, sp[0], sp[1]);
      const pig = X.freeSpot(K, [[-104, -40], [-96, -8], [30, 100]], 7);
      if (pig) { if (BL) BL.place('pig', pig[0], 0, pig[1], { ry: -0.5, scale: 0.86 }); else toy([P(G.sph(4.4, 14), 0xf4a8b8, 0, 4.4, 0, { sx: 1.3 }), P(G.sph(2.8, 12), 0xf4a8b8, 5.6, 5.6, 0), P(G.cyl(1.2, 1.2, 1, 10), 0xe88aa0, 8.2, 5.4, 0, { rz: PI / 2 }), P(G.cone(0.9, 1.6, 4), 0xe88aa0, 5, 8.2, 1.4), P(G.cone(0.9, 1.6, 4), 0xe88aa0, 5, 8.2, -1.4), P(G.sph(0.3, 6), 0x1d1d1d, 7.6, 6.6, 1), P(G.sph(0.3, 6), 0x1d1d1d, 7.6, 6.6, -1), ...[[-2.4, 1.6], [-2.4, -1.6], [2.6, 1.6], [2.6, -1.6]].map(([lx, lz]) => P(G.cyl(0.8, 0.8, 2, 8), 0xe88aa0, lx, 1, lz)), P(G.sph(1.3, 8), 0x2f8a3a, 8.8, 4.2, 1.6, { sy: 0.2 })], paint, pig[0], 0, pig[1], 0.5); K.circle(pig[0], pig[1], 6, 9, { mat: 'soft' }); contact(pig[0], pig[1], 8, 6, 0.4); }
      // (the search below ends at a place on the dial, so the simple table has no horseshoe; this one lies further from the road than a bob gets)
      if (BL) BL.place('horseshoe', LUCK[0], 0.03, LUCK[1], { ry: 0.7 });
      const hs = X.freeSpot(K, [[70, -10], [90, 14], [-60, -50]], 6);
      if (hs && Math.hypot(hs[0] - CLOCK.x, hs[1] - CLOCK.z) > CLOCK.R + W) { K.mesh(new T.TorusGeometry(4.4, 1, 6, 20, PI * 1.35), K.metal(0xc8ccd4, 0.3), hs[0], 0.9, hs[1], { rx: -PI / 2, rz: 2.2 }); K.circle(hs[0], hs[1], 4.6, 2, { mat: 'metal' }); }
      for (const [cx, cz, h] of [[60, 104, 16], [-140, 110, 12], [-176, 40, 14], [20, -110, 13]]) if (X.clear(K, cx, cz, 3)) { const cd = X.candle(K, cx, cz, h, 1.7, 0xf6efe0); A.flames.push(cd.flame); K.circle(cx, cz, 1.9, h, { mat: 'soft' }); glows.push([cx, cz, 13]); }
      if (BL) BL.place('greeting', -40, 0.03, 108).castShadow = false;
      else TM.flat(-40, 108, 74, 11, (g, w, h) => { g.clearRect(0, 0, w, h); g.fillStyle = '#e8b93a'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.font = `${Math.round(h * 0.84)}px "Lilita One", sans-serif`; g.fillText('PROSIT NEIJOER!', w / 2, h * 0.55, w * 0.96); }, { y: 0.06, px: 512 }).material.transparent = true;
    }

    // ---------------- confetti on the cloth, poppers going off overhead, corks to shove ----------------
    {
      const bits = [], cols = [0xffd27a, 0xff5a4a, 0x7ad0ff, 0x9dff7a, 0xff9ae0, 0xffffff, 0xe8b93a];
      for (let i = 0; i < 380; i++) bits.push({ x: r.range(-182, 182), y: 0.1, z: r.range(-124, 124), ry: r() * TAU, s: r.range(0.6, 1.3), color: r.pick(cols) });
      const lying = bits.filter((b) => K.offRoad(b.x, b.z, 0.5));
      if (BL) lying.forEach((b, i) => papers.push({ ...b, y: 0.03, shape: ['conf1', 'conf2', 'conf1', 'conf3', 'conf1'][i % 5] })); // discs, stars, strips
      else K.instances(new T.CircleGeometry(0.6, 6).rotateX(-PI / 2), K.std({ color: 0xffffff, roughness: 0.4, metalness: 0.3 }), lying, { colors: true, cast: false });
      A.fw = X.fireworks(K, [[-90, 30, -30], [40, 34, 96], [-150, 30, 100], [30, 32, -100], [-60, 28, 40], [150, 34, -110], [70, 30, 10]], { every: 1.6, spread: 14, size: 0.7, life: 1.8 });
      for (const [x, z] of [[60, 58], [150, 40], [160, -30], [70, -58], [-46, -78], [-140, -74], [-158, -30], [-146, 40], [-100, 88], [-20, 60]]) {
        const p = track.place(sAt(x, z), r.range(-5.5, 5.5));
        const one = BL && BL.mesh('mcork'); if (one) one.scale.setScalar(1.12);
        const m = BL ? K.add(new T.Group().add(one)) : K.add(new T.Mesh(TM.geoOf([P(G.cyl(1.2, 1.5, 2.6, 12), 0xc8a06a, 0, 1.3, 0), P(G.sph(1.75, 10), 0xd2ac74, 0, 3.1, 0, { sy: 0.7 })]), K.std({ color: 0xffffff, roughness: 0.9, vertexColors: true })));
        K.physics.addDynamic({ x: p.x, z: p.z, r: 1.7, m: 0.25, h: 4, mesh: m, friction: 3, baseY: 0, slide: true, mat: 'wood' });
      }
      if (BL) { streamers(K, X, papers, K.rng(18)); paperMesh(K, papers, BL); warmth(K, TX, glows); contacts(K, TX, shades); }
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
    if (A.model) {
      A.fuse.visible = warn; A.fuse.scale.setScalar(1.05 + 0.7 * Math.abs(Math.sin(time * 23))); A.fuse.rotation.set(time * 11, time * 7, 0);
      if (A.bubbles) A.bubbles(time);
    } else {
      A.fuse.material.emissiveIntensity = warn ? 2.5 + 2.5 * Math.sin(time * 40) : 0;
      A.fuse.scale.setScalar(warn ? 1 + 0.5 * Math.abs(Math.sin(time * 23)) : 0.6);
    }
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
