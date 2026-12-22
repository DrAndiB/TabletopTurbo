// Spilt liquids with a body: a rounded rim, a slightly uneven surface, colour and opacity that follow the depth, and a
// soaked edge on the table. All puddles of one liquid become a single mesh plus one for the soaked edges.
import * as THREE from '../vendor/three.bundle.js';

// rim, deep: colour where it is thin and thick; clear: opacity at the rim (1 = opaque); wave, size: height and length of the surface swell, shade: how much its hollows darken
const LOOKS = {
  milk: { rim: 0xc9d6e6, deep: 0xe8e3d9, clear: 0.55, solid: 0.97, wave: 0.18, size: 5.5, depth: 2.0, rough: 0.06, soak: 0x4a4038, dark: 0.40, shade: 0.13 },
  jam: { rim: 0x9c0a14, deep: 0x4c030c, clear: 1, solid: 1, wave: 0.15, size: 3.6, depth: 3.2, rough: 0.12, soak: 0x4a0508, dark: 0.55, shade: 0.3 },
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

// pools: [{ poly, x, z, y, h }]: outline around the centre x, z; y: table height, h: depth of the liquid.
// Returns { mesh, heightAt(pool, dx, dz) }.
export function pour(K, pools, kind) {
  const L = LOOKS[kind], rim = new THREE.Color(L.rim), deep = new THREE.Color(L.deep), soak = new THREE.Color(L.soak), c = new THREE.Color();
  const pos = [], col = [], idx = [], ePos = [], eCol = [], eIdx = [];
  const swell = (x, z) => { const k = 6.283 / L.size; return (Math.sin(x * k + 1.7 * Math.sin(z * k * 0.6)) + Math.sin(z * k * 1.13 + 1.4 * Math.sin(x * k * 0.7 + 2)) + 0.6 * Math.sin((x + z) * k * 1.7 + 1)) / 2.6; };
  const heightAt = (p, x, z, d, w) => { const u = Math.min(1, d / w), body = Math.sqrt(Math.max(0, 1 - (1 - u) ** 2)); return p.h * (body + smooth(w * 0.5, w * 3, d) * (L.wave / 0.33) * swell(x, z)); };
  for (const p of pools) {
    const ring = refine(p.poly), n = ring.length, len = ring.map(([x, z]) => Math.hypot(x - p.x, z - p.z) + 0.2), min = Math.min(...len);
    const big = min > 3, w = Math.min(0.75, min * 0.55), inner = big ? (kind === 'jam' ? 22 : 11) : 2, rows = [];
    for (let k = 0; k <= 5; k++) rows.push([w * (1 - Math.cos(k / 5 * Math.PI / 2)), 0]); // distance from the rim, share of the rest
    for (let k = 1; k < inner; k++) rows.push([w, k / inner]);
    const start = pos.length / 3;
    const vertex = (x, z, d) => {
      const t = smooth(0, big ? L.depth : min, d), a = L.clear + (L.solid - L.clear) * smooth(0, 1, Math.min(1, d / w));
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
    const e0 = ePos.length / 3, wide = Math.min(1.15, 0.3 + min * 0.25);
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
  const mesh = new THREE.Mesh(g, K.phys({ vertexColors: true, transparent: L.clear < 1, roughness: L.rough, clearcoat: 1, clearcoatRoughness: 0.02, envMapIntensity: 1.3 }));
  mesh.receiveShadow = true; mesh.renderOrder = L.clear < 1 ? 2 : 0; K.group.add(mesh);
  return { mesh, top: (p, x, z) => p.y + heightAt(p, x, z, 9, 0.75) };
}
