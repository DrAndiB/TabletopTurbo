// Spilt liquids with a body: a rounded rim, a slightly uneven surface, colour and opacity that follow the depth, and a
// soaked edge on the table. All puddles of one liquid become a single mesh plus one for the soaked edges.
import * as THREE from '../vendor/three.bundle.js';
import { pointInPoly, segDist } from './util.js';

// rim, deep: colour where it is thin and thick; clear: opacity at the rim (1 = opaque); wave, size: height and length of the surface swell, shade: how much its hollows darken
const LOOKS = {
  milk: { rim: 0xc9d6e6, deep: 0xe8e3d9, clear: 0.55, solid: 0.97, wave: 0.18, size: 5.5, depth: 2.0, rough: 0.06, soak: 0x4a4038, dark: 0.40, shade: 0.13 },
  jam: { rim: 0x9c0a14, deep: 0x4c030c, clear: 1, solid: 1, wave: 0.15, size: 3.6, depth: 3.2, rough: 0.12, soak: 0x4a0508, dark: 0.55, shade: 0.3 },
  // rain puddle and mud on a dirt path; sky: clouds mirrored in it, more strongly than real water would from above
  water: { rim: 0x6a4f34, deep: 0x40352a, clear: 0.25, solid: 0.90, wave: 0.02, size: 6, depth: 2.6, rough: 0.04, soak: 0x2e1f12, dark: 0.62, shade: 0.05, wide: 2.0, sky: 0.62 },
  // looks only, for the Christmas tables: snow melted indoors, slush, egg wash, apple sauce
  melt: { rim: 0xc4d6de, deep: 0x7f9aa8, clear: 0.12, solid: 0.42, wave: 0.03, size: 5, depth: 2.4, rough: 0.02, soak: 0x5a4632, dark: 0.30, shade: 0.06, wide: 1.8 },
  slush: { rim: 0xe6eef6, deep: 0x8fa6ba, clear: 0.80, solid: 0.94, wave: 0.12, size: 2.6, depth: 2.6, rough: 0.12, soak: 0x4a5a6a, dark: 0.35, shade: 0.22, wide: 1.6 },
  egg: { rim: 0xf4c44a, deep: 0xe08a12, clear: 0.55, solid: 0.88, wave: 0.12, size: 4.2, depth: 2.8, rough: 0.05, soak: 0x9a7430, dark: 0.34, shade: 0.12 },
  applesauce: { rim: 0xf2d488, deep: 0xd9a848, clear: 0.95, solid: 1, wave: 0.22, size: 2.6, depth: 2.4, rough: 0.16, soak: 0x9a7a40, dark: 0.36, shade: 0.28 },
  lake: { rim: 0x86c4b4, deep: 0x0d4552, clear: 0.30, solid: 0.94, wave: 0.02, size: 7, depth: 8.5, rough: 0.04, soak: 0x2c3a22, dark: 0.40, shade: 0.06, wide: 1.6, sky: 0.34 }, // mountain lake: pale green shallows, dark in the middle
  mud: { rim: 0x5c3a1c, deep: 0x3e220c, clear: 0.80, solid: 1, wave: 0.10, size: 2.7, depth: 1.8, rough: 0.30, soak: 0x3a2716, dark: 0.55, shade: 0.35, wide: 1.8 },
  cocoa: { rim: 0x7a4326, deep: 0x32150a, clear: 1, solid: 1, wave: 0.12, size: 4.2, depth: 2.6, rough: 0.10, soak: 0x3a1c10, dark: 0.50, shade: 0.25 },
  // toy slime: glows through at the thin rim, slow to close again
  slime: { rim: 0x8df04a, deep: 0x46bd1e, clear: 0.62, solid: 0.95, wave: 0.16, size: 4.6, depth: 3.4, rough: 0.05, soak: 0x1c3a0c, dark: 0.45, shade: 0.22 },
  butter: { rim: 0xf2cc50, deep: 0xd99416, clear: 0.62, solid: 0.92, wave: 0.14, size: 4, depth: 2.4, rough: 0.04, soak: 0x9a7430, dark: 0.32, shade: 0.10, wide: 1.6 }, // melted
  oil: { rim: 0xd9a24a, deep: 0xa8661c, clear: 0.30, solid: 0.62, wave: 0.10, size: 5, depth: 3.0, rough: 0.02, soak: 0x4a2a10, dark: 0.34, shade: 0.10, wide: 1.8 }, // lane oil: thin and clear
  wine: { rim: 0xa01228, deep: 0x3a0410, clear: 0.62, solid: 0.94, wave: 0.03, size: 5, depth: 2.6, rough: 0.03, soak: 0x4a1018, dark: 0.40, shade: 0.08, wide: 1.8 }, // red
  riesling: { rim: 0xd9c46a, deep: 0xa98a2c, clear: 0.40, solid: 0.72, wave: 0.03, size: 5, depth: 2.8, rough: 0.03, soak: 0x2a2416, dark: 0.45, shade: 0.08, wide: 1.8 }, // white wine
  syrup: { rim: 0xff9ad2, deep: 0xd23f92, clear: 0.72, solid: 0.97, wave: 0.13, size: 4.2, depth: 3.0, rough: 0.10, soak: 0x5a2444, dark: 0.45, shade: 0.18 }, // molten candy floss
  coffee: { rim: 0x54290f, deep: 0x1c0b04, clear: 0.72, solid: 0.97, wave: 0.03, size: 5, depth: 3.4, rough: 0.05, soak: 0x3a2010, dark: 0.45, shade: 0.08, wide: 1.8 },
  paint: { rim: 0x27aba6, deep: 0x178581, clear: 1, solid: 1, wave: 0.10, size: 5.2, depth: 2.6, rough: 0.07, soak: 0x1c2a26, dark: 0.45, shade: 0.16 }, // teal wall paint
  motoroil: { rim: 0x6e3d10, deep: 0x1e1004, clear: 0.42, solid: 0.93, wave: 0.04, size: 6, depth: 2.4, rough: 0.02, soak: 0x1c0f05, dark: 0.55, shade: 0.10, wide: 2.2 }, // look only, flows like oil
  glue: { rim: 0xf2efe6, deep: 0xe4ddcc, clear: 0.55, solid: 0.98, wave: 0.12, size: 4.4, depth: 2.6, rough: 0.08, soak: 0x3a3428, dark: 0.42, shade: 0.16 }, // white craft glue, still wet
  splash: { rim: 0x9fb8c2, deep: 0x4f6c78, clear: 0.14, solid: 0.40, wave: 0.03, size: 5, depth: 2.4, rough: 0.02, soak: 0x4a4a48, dark: 0.34, shade: 0.06, wide: 2.0, sky: 0.45 }, // look only: clear water on paper and lacquer
  acid: { rim: 0xdde8a8, deep: 0x9db84e, clear: 0.30, solid: 0.74, wave: 0.03, size: 5, depth: 3.0, rough: 0.02, soak: 0x3e4428, dark: 0.36, shade: 0.06, wide: 1.8 }, // dilute hydrochloric acid, yellowish
  potion: { rim: 0x8cff6a, deep: 0x18b83a, clear: 0.55, solid: 0.94, wave: 0.12, size: 4.6, depth: 3.2, rough: 0.03, soak: 0x0c3a14, dark: 0.45, shade: 0.24 }, // witch's brew
  wax: { rim: 0xf4ecd6, deep: 0xdccfae, clear: 0.72, solid: 1, wave: 0.12, size: 3.8, depth: 1.8, rough: 0.16, soak: 0x4a3420, dark: 0.36, shade: 0.12 }, // molten candle wax
  ink: { rim: 0x24409c, deep: 0x070d38, clear: 0.80, solid: 0.99, wave: 0.03, size: 5, depth: 2.4, rough: 0.03, soak: 0x1c3088, dark: 0.60, shade: 0.08, wide: 1.5 }, // royal blue, soaking into paper
  suds: { rim: 0xffdcf2, deep: 0xe58acb, clear: 0.50, solid: 0.88, wave: 0.12, size: 4.4, depth: 3.0, rough: 0.05, soak: 0x8a6a80, dark: 0.22, shade: 0.12, wide: 1.6 }, // pink bubble bath
  lather: { rim: 0xffffff, deep: 0xdcecf4, clear: 0.34, solid: 0.62, wave: 0.10, size: 3.6, depth: 2.4, rough: 0.12, soak: 0x7a8890, dark: 0.18, shade: 0.12, wide: 1.6 }, // soapy smear
  cola: { rim: 0x8a4a1c, deep: 0x210a03, clear: 0.55, solid: 0.95, wave: 0.03, size: 5, depth: 3.0, rough: 0.03, soak: 0x0a1a10, dark: 0.55, shade: 0.08, wide: 2.2 },
  soy: { rim: 0x5a2208, deep: 0x140502, clear: 0.66, solid: 0.97, wave: 0.03, size: 5, depth: 2.6, rough: 0.03, soak: 0x2a1408, dark: 0.45, shade: 0.08, wide: 1.8 },
  wasabi: { rim: 0xa9cf52, deep: 0x7fae30, clear: 1, solid: 1, wave: 0.16, size: 3.0, depth: 1.8, rough: 0.55, soak: 0x2a3414, dark: 0.40, shade: 0.28 }, // green paste
  cocktail: { rim: 0x8ae8ff, deep: 0x0a7ac8, clear: 0.35, solid: 0.86, wave: 0.03, size: 5, depth: 3.0, rough: 0.02, soak: 0x0a1a2a, dark: 0.45, shade: 0.08, wide: 1.8 }, // blue
  fakeblood: { rim: 0x9a0c18, deep: 0x2a0206, clear: 0.74, solid: 0.98, wave: 0.03, size: 5, depth: 2.4, rough: 0.04, soak: 0x2a0608, dark: 0.45, shade: 0.10, wide: 1.8 }, // stage blood
  vinegar: { rim: 0xe6dcae, deep: 0xb8a968, clear: 0.24, solid: 0.58, wave: 0.03, size: 5, depth: 3.0, rough: 0.02, soak: 0x4a4430, dark: 0.36, shade: 0.06, wide: 1.8 },
  tar: { rim: 0x1a120c, deep: 0x050403, clear: 0.9, solid: 1, wave: 0.14, size: 4.4, depth: 2.4, rough: 0.08, soak: 0x14100a, dark: 0.55, shade: 0.16 }, // tar pit
  coolant: { rim: 0x5affec, deep: 0x0c9c92, clear: 0.42, solid: 0.88, wave: 0.03, size: 5, depth: 3.0, rough: 0.02, soak: 0x04201e, dark: 0.45, shade: 0.08, wide: 1.8 }, // glowing coolant
  honey: { rim: 0xe39418, deep: 0x984300, clear: 0.42, solid: 0.90, wave: 0.12, size: 5.5, depth: 4.2, rough: 0.05, soak: 0x5a3206, dark: 0.45, shade: 0.12 },
};

const smooth = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

// closed outline with one extra point between neighbours (Catmull-Rom), so the rim has no corners
function refine(poly) {
  const n = poly.length, out = [];
  for (let i = 0; i < n; i++) {
    const [a, b, c, d] = [poly[(i + n - 1) % n], poly[i], poly[(i + 1) % n], poly[(i + 2) % n]];
    out.push(b, [0, 1].map((k) => (9 * (b[k] + c[k]) - a[k] - d[k]) / 16));
  }
  return out;
}

// one outline around a puddle (the first one, around x, z) and the spills that run into it: each of them flows to the centre
export function joined(polys, x, z, n = 110, wide = 1.3) {
  const hull = (pts) => {
    const p = [...pts].sort((a, b) => a[0] - b[0] || a[1] - b[1]), half = (q) => { const h = []; for (const c of q) { while (h.length > 1 && (h.at(-1)[0] - h.at(-2)[0]) * (c[1] - h.at(-2)[1]) <= (h.at(-1)[1] - h.at(-2)[1]) * (c[0] - h.at(-2)[0])) h.pop(); h.push(c); } return h.slice(0, -1); };
    return [...half(p), ...half(p.reverse())];
  };
  const mouth = Array.from({ length: 16 }, (_, i) => [x + wide * Math.cos(i / 16 * 2 * Math.PI), z + wide * Math.sin(i / 16 * 2 * Math.PI)]), shapes = polys.map((p, i) => i ? hull([...p, ...mouth]) : p);
  let far = Array.from({ length: n }, (_, i) => {
    const dx = Math.cos(i / n * Math.PI * 2), dz = Math.sin(i / n * Math.PI * 2); let r = 0;
    for (const p of shapes) p.forEach(([x1, z1], j) => { const [x2, z2] = p[(j + 1) % p.length], ex = x2 - x1, ez = z2 - z1, D = dx * ez - dz * ex; if (Math.abs(D) < 1e-9) return; const t = ((x1 - x) * ez - (z1 - z) * ex) / D, u = ((x1 - x) * dz - (z1 - z) * dx) / D; if (u >= 0 && u <= 1 && t > r) r = t; });
    return r;
  });
  for (let k = 0; k < 2; k++) far = far.map((r, i) => 4 / (1 / far[(i + n - 1) % n] + 2 / r + 1 / far[(i + 1) % n])); // rounds the corners
  return far.map((r, i) => [x + r * Math.cos(i / n * Math.PI * 2), z + r * Math.sin(i / n * Math.PI * 2)]);
}

// pools: [{ poly, x, z, y, h }]: outline around the centre x, z; y: table height, h: depth of the liquid.
// near: colour by the distance to the nearest edge instead of along the ray from the centre (calmer in lobed puddles).
// The first pool is the one on the road: wheels stir it (Stir). Returns { mesh, top(pool, x, z), stir }.
export function pour(K, pools, kind, extra = {}) { // extra: material settings; look: another appearance for the same kind of liquid
  const { look = kind, ...settings } = extra, L = LOOKS[look], rim = new THREE.Color(L.rim), deep = new THREE.Color(L.deep), soak = new THREE.Color(L.soak), c = new THREE.Color();
  const pos = [], col = [], idx = [], ePos = [], eCol = [], eIdx = [];
  const swell = (x, z) => { const k = 6.283 / L.size; return (Math.sin(x * k + 1.7 * Math.sin(z * k * 0.6)) + Math.sin(z * k * 1.13 + 1.4 * Math.sin(x * k * 0.7 + 2)) + 0.6 * Math.sin((x + z) * k * 1.7 + 1)) / 2.6; };
  const heightAt = (p, x, z, d, w) => { const u = Math.min(1, d / w), body = Math.sqrt(Math.max(0, 1 - (1 - u) ** 2)); return p.h * (body + smooth(w * 0.5, w * 3, d) * (L.wave / 0.33) * swell(x, z)); };
  for (const p of pools) {
    const ring = refine(p.poly), n = ring.length, len = ring.map(([x, z]) => Math.hypot(x - p.x, z - p.z) + 0.2), min = Math.min(...len);
    const big = min > 3, w = Math.min(0.75, min * 0.55), inner = big ? (kind === 'jam' ? 22 : 11) : 2, rows = [];
    for (let k = 0; k <= 5; k++) rows.push([w * (1 - Math.cos(k / 5 * Math.PI / 2)), 0]); // distance from the rim, share of the rest
    for (let k = 1; k < inner; k++) rows.push([w, k / inner]);
    const start = pos.length / 3;
    const nearest = (x, z) => { let m = 1e9; for (let i = 0; i < n; i++) m = Math.min(m, segDist(x, z, ...ring[i], ...ring[(i + 1) % n]).d); return m; };
    const vertex = (x, z, d) => {
      const t = p.near ? 0.85 * smooth(0, L.depth * 0.8, nearest(x, z)) : smooth(0, big ? L.depth : min, d), a = L.clear + (L.solid - L.clear) * smooth(0, 1, Math.min(1, d / w));
      pos.push(x, p.y + heightAt(p, x, z, d, w), z); c.copy(rim).lerp(deep, t).multiplyScalar(1 + L.shade * t * swell(x, z)); col.push(c.r, c.g, c.b, a);
    };
    for (const [d0, share] of rows) for (let i = 0; i < n; i++) {
      const d = d0 + (len[i] - d0) * share, f = 1 - d / len[i], s = len[i] / (len[i] - 0.2);
      vertex(p.x + (ring[i][0] - p.x) * s * f, p.z + (ring[i][1] - p.z) * s * f, d);
    }
    vertex(p.x, p.z, min);
    const mid = start + rows.length * n;
    for (let k = 0; k < rows.length; k++) for (let i = 0; i < n; i++) {
      const j = (i + 1) % n, a = start + k * n + i, b = start + k * n + j;
      if (k === rows.length - 1) idx.push(a, mid, b); else idx.push(a, a + n, b, b, a + n, b + n);
    }
    // soaked edge: strongest under the rim, gone about a unit outside
    const e0 = ePos.length / 3, wide = Math.min(1.15, 0.3 + min * 0.25) * (L.wide ?? 1);
    for (const [out, alpha] of [[-0.35, L.dark], [0.12, L.dark], [0.45, L.dark * 0.45], [1, 0]]) for (let i = 0; i < n; i++) {
      const o = out > 0 ? out * wide * (1 + 0.35 * Math.sin(i / n * 44 + p.x) * Math.sin(i / n * 19)) : out * Math.min(1, min * 0.5), s = (len[i] + o) / (len[i] - 0.2);
      ePos.push(p.x + (ring[i][0] - p.x) * s, p.y + 0.015, p.z + (ring[i][1] - p.z) * s); eCol.push(soak.r, soak.g, soak.b, alpha);
    }
    for (let k = 0; k < 3; k++) for (let i = 0; i < n; i++) { const j = (i + 1) % n, a = e0 + k * n + i, b = e0 + k * n + j; eIdx.push(a, b, a + n, b, b + n, a + n); }
  }
  const make = (P, C, I) => { const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(C, 4)); g.setIndex(I); return g; };
  const edge = new THREE.Mesh(make(ePos, eCol, eIdx), new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false }));
  edge.renderOrder = 1; K.group.add(edge);
  const g = make(pos, col, idx); g.computeVertexNormals();
  const mat = K.phys({ vertexColors: true, transparent: L.clear < 1, roughness: L.rough, clearcoat: 1, clearcoatRoughness: 0.02, envMapIntensity: 1.3, ...settings }), stir = new Stir(pools[0], kind);
  mat.addEventListener('dispose', () => stir.tex.dispose());
  mat.customProgramCacheKey = () => `stirred-${kind === 'milk' ? 'milk' : L.sky ? `sky ${L.sky}` : 'other'}`;
  mat.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, { uStir: { value: stir.tex }, uBox: { value: stir.box }, uThin: { value: new THREE.Vector4(rim.r, rim.g, rim.b, L.clear) } });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec2 vPool;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvPool = position.xz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec2 vPool; uniform sampler2D uStir; uniform vec4 uBox; uniform vec4 uThin; uniform mat3 normalMatrix;')
      .replace('#include <color_fragment>', `#include <color_fragment>
        vec3 st = texture2D(uStir, (vPool - uBox.xy) * uBox.zw).xyz - 128.0 / 255.0; vec2 slope = st.xy * ${(255 / 63).toFixed(4)};
        float thin = clamp(-2.0 * st.z, 0.0, 1.0); // wheel grooves: less liquid, so lighter and clearer
        diffuseColor = mix(diffuseColor, uThin, 0.6 * thin);
        diffuseColor.rgb *= clamp(1.0 + ${kind === 'milk' ? '1.3' : '0.5'} * dot(slope, vec2(0.79, 0.61)), 0.6, 1.25);${L.sky ? `
        vec2 up = vPool + (vPool - cameraPosition.xz) / max(cameraPosition.y, 1.0) * 22.0 + slope * 26.0; // where the mirrored view meets the clouds
        float cl = sin(up.x * 0.21 + 1.6 * sin(up.y * 0.17)) + sin(up.y * 0.31 + 1.4 * sin(up.x * 0.23 + 2.0)) + 0.5 * sin((up.x - up.y) * 0.62 + 1.3 * sin(up.y * 0.5)) + 0.25 * sin(up.x * 1.3 + up.y * 1.1 + 2.0 * sin(up.x * 0.7));
        diffuseColor.rgb = mix(diffuseColor.rgb, mix(vec3(0.13, 0.28, 0.50), vec3(0.74, 0.80, 0.86), smoothstep(0.1, 1.7, cl)), ${L.sky.toFixed(2)} * smoothstep(0.35, 0.85, diffuseColor.a));` : ''}`)
      .replace('#include <clearcoat_normal_fragment_maps>', `#include <clearcoat_normal_fragment_maps>
        normal = normalize(normal - normalMatrix * vec3(slope.x, 0.0, slope.y)); clearcoatNormal = normal;`);
  };
  const mesh = new THREE.Mesh(g, mat);
  mesh.receiveShadow = true; mesh.renderOrder = L.clear < 1 ? 2 : 0; K.group.add(mesh);
  (K.liquids ||= []).push(stir);
  return { mesh, stir, top: (p, x, z) => p.y + heightAt(p, x, z, 9, 0.75) };
}

// What wheels do to a puddle, on a grid of heights: grooves that slowly close in jam, honey and cocoa, ripples in milk.
// Looks only. A puddle nobody has touched for a while costs nothing.
const CELL = 0.2;
const FLOW = { soy: { wave: 6, calm: 1.5 }, wasabi: { close: 1.2 }, cocktail: { wave: 6, calm: 1.5 }, fakeblood: { wave: 5, calm: 1.7 }, vinegar: { wave: 6, calm: 1.5 }, jam: { close: 2.6 }, butter: { close: 0.9 }, oil: { close: 0.8 }, wine: { wave: 6, calm: 1.6 }, coffee: { wave: 6, calm: 1.5 }, acid: { wave: 6, calm: 1.5 }, potion: { close: 0.9 }, wax: { close: 0.5 }, syrup: { close: 2.2 }, glue: { close: 2.4 }, ink: { wave: 6, calm: 1.5 }, suds: { close: 0.9 }, lather: { close: 0.8 }, cola: { wave: 5.5, calm: 1.6 }, paint: { close: 1.9 }, tar: { close: 2.4 }, coolant: { wave: 6, calm: 1.5 }, honey: { close: 1.7 }, mud: { close: 5 }, cocoa: { close: 1.1 }, slime: { close: 3.2 }, milk: { wave: 5, calm: 1.3 }, water: { wave: 6.5, calm: 1.5 }, lake: { wave: 6.5, calm: 1.2 } }; // close: seconds; wave: speed, calm: damping per second
export class Stir {
  constructor(pool, kind) {
    const xs = pool.poly.map((p) => p[0]), zs = pool.poly.map((p) => p[1]), x0 = Math.min(...xs) - 0.6, z0 = Math.min(...zs) - 0.6;
    const W = Math.ceil((Math.max(...xs) + 0.6 - x0) / CELL), H = Math.ceil((Math.max(...zs) + 0.6 - z0) / CELL);
    Object.assign(this, { kind, poly: pool.poly, flow: FLOW[kind], x0, z0, W, H, h: new Float32Array(W * H), v: new Float32Array(W * H), inside: new Uint8Array(W * H), px: new Uint8Array(W * H * 4).fill(128), busy: 0, late: 0 });
    for (let j = 1; j < H - 1; j++) for (let i = 1; i < W - 1; i++) this.inside[j * W + i] = pointInPoly(x0 + (i + 0.5) * CELL, z0 + (j + 0.5) * CELL, pool.poly) ? 1 : 0;
    this.box = new THREE.Vector4(x0, z0, 1 / (W * CELL), 1 / (H * CELL));
    this.tex = new THREE.DataTexture(this.px, W, H); this.tex.minFilter = this.tex.magFilter = THREE.LinearFilter; this.tex.needsUpdate = true;
  }

  // a wheel rolled from (ax, az) to (bx, bz) in dt seconds
  wheel(ax, az, bx, bz, dt) {
    const { W, H, x0, z0, h, v, inside, flow } = this, R = flow.wave ? 0.62 : 0.46, out = flow.wave ? R : R * 1.9, moved = Math.hypot(bx - ax, bz - az);
    if (moved < 0.005 || moved > 4) return;
    const i0 = Math.max(1, Math.floor((Math.min(ax, bx) - out - x0) / CELL)), i1 = Math.min(W - 2, Math.ceil((Math.max(ax, bx) + out - x0) / CELL));
    const j0 = Math.max(1, Math.floor((Math.min(az, bz) - out - z0) / CELL)), j1 = Math.min(H - 2, Math.ceil((Math.max(az, bz) + out - z0) / CELL));
    if (i0 > i1 || j0 > j1) return;
    const push = Math.min(1, moved / Math.max(dt, 1e-3) / 18); // full strength from a moderate speed on
    for (let j = j0; j <= j1; j++) for (let i = i0; i <= i1; i++) {
      const k = j * W + i; if (!inside[k]) continue;
      const u = segDist(x0 + (i + 0.5) * CELL, z0 + (j + 0.5) * CELL, ax, az, bx, bz).d / R;
      if (flow.wave) { if (u < 1) v[k] -= push * (1 - u * u) * 210 * dt; } else if (u < 1) h[k] = Math.min(h[k], -0.95 * (1 - u ** 4));
      else if (u < 1.9 && h[k] > -0.05) h[k] = Math.max(h[k], 0.42 * Math.sin((u - 1) / 0.9 * Math.PI)); // pushed up on both sides
    }
    this.busy = flow.wave ? 4 : flow.close * 4.5;
  }

  update(dt) {
    if (this.busy <= 0) return;
    this.busy -= dt;
    const { W, H, h, v, inside, px, flow } = this, end = this.busy <= 0;
    if (end) { h.fill(0); v.fill(0); px.fill(128); this.tex.needsUpdate = true; return; }
    if (flow.wave) {
      this.late = Math.min(this.late + dt, 0.07);
      for (const S = 1 / 60; this.late >= S; this.late -= S) {
        const c = (flow.wave / CELL) ** 2 * S, keep = Math.exp(-flow.calm * S), sink = Math.exp(-0.8 * S);
        for (let j = 1; j < H - 1; j++) for (let k = j * W + 1, e = k + W - 2; k < e; k++) if (inside[k]) {
          const a = h[k]; // at the rim a wave runs back
          v[k] = (v[k] + c * ((inside[k - 1] ? h[k - 1] : a) + (inside[k + 1] ? h[k + 1] : a) + (inside[k - W] ? h[k - W] : a) + (inside[k + W] ? h[k + W] : a) - 4 * a)) * keep;
        }
        for (let k = 0; k < h.length; k++) if (inside[k]) h[k] = Math.max(-1, Math.min(1, (h[k] + v[k] * S) * sink));
      }
    } else {
      // thick liquid: sinks back, and flows in from the sides
      const keep = Math.exp(-dt / flow.close), mix = Math.min(0.2, dt * 0.9);
      for (let j = 1; j < H - 1; j++) for (let k = j * W + 1, e = k + W - 2; k < e; k++) if (inside[k] && (h[k] || h[k - 1] || h[k + 1] || h[k - W] || h[k + W])) h[k] = (h[k] + mix * (h[k - 1] + h[k + 1] + h[k - W] + h[k + W] - 4 * h[k]) * 0.5) * keep;
    }
    const at = (n, k) => (inside[n] ? h[n] : h[k]); // no false slope at the rim
    const tall = (flow.wave ? 0.42 : 0.26) / (2 * CELL) * 63, fade = Math.min(1, this.busy);
    for (let j = 1; j < H - 1; j++) for (let k = j * W + 1, e = k + W - 2; k < e; k++) if (inside[k]) {
      const o = k * 4, a = 128 + (at(k + 1, k) - at(k - 1, k)) * tall * fade, b = 128 + (at(k + W, k) - at(k - W, k)) * tall * fade;
      px[o] = a < 0 ? 0 : a > 255 ? 255 : a; px[o + 1] = b < 0 ? 0 : b > 255 ? 255 : b; px[o + 2] = 128 + (flow.wave ? 0 : 127 * fade * Math.max(-1, Math.min(1, h[k])));
    }
    this.tex.needsUpdate = true;
  }
}
