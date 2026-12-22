// Scenery made in Blender (_dev/props): loads models/<table>.props and hands out its objects. Like the vehicles they
// have no textures: colour, roughness, metal, lacquer and occlusion are stored per vertex, and fine surface detail
// (bread pores, orange peel, flaky pastry) is worked out in the shader and fades away with distance.
import * as THREE from '../vendor/three.bundle.js';
import { loadMeshes, CarMaterial } from './carmodels.js';

const cache = new Map(); // table -> promise of { head, geo }

// Resolves to { mesh(name), place(name, x, y, z, opts) }, or to null if the file can't be had: the table then builds its simple versions.
export async function loadProps(table, group = null) {
  if (!cache.has(table)) cache.set(table, loadMeshes(`${table}.props`));
  let model;
  try { model = await cache.get(table); } catch (e) { cache.delete(table); console.warn(`objects of ${table} not loaded, using the simple ones`, e); return null; }
  const mat = new PropMaterial();
  return {
    mesh(name) { const m = new THREE.Mesh(model.geo[name], mat); m.castShadow = m.receiveShadow = true; return m; },
    place(name, x, y, z, { ry = 0, scale = 1 } = {}) { const m = this.mesh(name); m.position.set(x, y, z); m.rotation.y = ry; m.scale.setScalar(scale); this.group.add(m); return m; },
    group,
  };
}

// aCol.a says which detail a surface has: 10 bread crumb, 11 orange peel, 12 pastry and crust, 13 banana, 14 apple,
// 15 printed tin feathers, 16 the same around the chick's head, 17 linen with a woven border, 18 gingham.
export class PropMaterial extends CarMaterial {
  customProgramCacheKey() { return 'prop-vertex-surface'; }

  onBeforeCompile(s) {
    super.onBeforeCompile(s);
    s.vertexShader = s.vertexShader.replace('attribute vec4 aCol;', 'attribute vec4 aCol; varying vec3 vObj;').replace('vCol = aCol;', 'vCol = aCol; vObj = position;');
    s.fragmentShader = s.fragmentShader.replace('varying vec4 vCol;', `varying vec4 vCol; varying vec3 vObj; uniform mat3 normalMatrix;
      float h13(vec3 p) { p = fract(p * vec3(0.1031, 0.1030, 0.0973)); p += dot(p, p.yxz + 33.33); return fract((p.x + p.y) * p.z); }
      vec3 h33(vec3 p) { p = fract(p * vec3(0.1031, 0.1030, 0.0973)); p += dot(p, p.yxz + 33.33); return fract((p.xxy + p.yxx) * p.zyx); }
      float vnoise(vec3 p) { vec3 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
        return mix(mix(mix(h13(i), h13(i + vec3(1, 0, 0)), f.x), mix(h13(i + vec3(0, 1, 0)), h13(i + vec3(1, 1, 0)), f.x), f.y),
          mix(mix(h13(i + vec3(0, 0, 1)), h13(i + vec3(1, 0, 1)), f.x), mix(h13(i + vec3(0, 1, 1)), h13(i + vec3(1, 1, 1)), f.x), f.y), f.z); }
      // distance to the nearest pit centre of a jittered 2x2x2 neighbourhood, in cells
      float pits(vec3 p) { vec3 i = floor(p - 0.5), f = p - i; float d = 9.0; for (int k = 0; k < 8; k++) { vec3 o = vec3(k & 1, (k >> 1) & 1, k >> 2), q = o + 0.25 + 0.5 * h33(i + o) - f; d = min(d, dot(q, q)); } return sqrt(d); }
      float relief(vec3 p, int kind) {
        float h = 0.0;
        if (kind == 10) h = -0.05 * smoothstep(0.42, 0.08, pits(p * 2.6)) - 0.03 * smoothstep(0.45, 0.1, pits(p * 5.5)) + 0.02 * vnoise(p * 4.0);
        else if (kind == 11) h = -0.020 * smoothstep(0.5, 0.05, pits(p * 4.6));
        else if (kind == 12) h = 0.05 * vnoise(p * vec3(1.4, 3.5, 1.4)) + 0.02 * vnoise(p * 6.0);
        return h;
      }`)
      .replace('float paintCode = floor(vCol.a * 255.0 + 0.5);', `float paintCode = 0.0; int kind = int(vCol.a * 255.0 + 0.5);
        float px = length(fwidth(vObj)), nearby = 1.0 - smoothstep(0.10, 0.34, px); // px: table units per pixel`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        if (kind >= 10 && kind <= 12 && nearby > 0.0) {
          float e = max(0.03, px), h0 = relief(vObj, kind); vec3 g = vec3(relief(vObj + vec3(e, 0, 0), kind), relief(vObj + vec3(0, e, 0), kind), relief(vObj + vec3(0, 0, e), kind)) - h0;
          vec3 gv = normalMatrix * (g / e); normal = normalize(normal - nearby * (gv - dot(gv, normal) * normal));
        }`)
      .replace('diffuseColor.rgb = own', `if (kind >= 10) {
          if (kind == 10) own *= 1.0 - nearby * (0.42 * smoothstep(0.40, 0.10, pits(vObj * 2.6)) + 0.25 * smoothstep(0.42, 0.12, pits(vObj * 5.5)));
          else if (kind == 11) own *= 1.0 - 0.12 * nearby * smoothstep(0.4, 0.1, pits(vObj * 4.6));
          else if (kind == 12) own *= 1.0 + 0.30 * (vnoise(vObj * vec3(1.4, 3.5, 1.4)) - 0.5) + 0.22 * nearby * (vnoise(vObj * 6.0) - 0.5);
          else if (kind == 13) { float f = smoothstep(0.30, 0.16, pits(vObj * 1.7) + 0.30 * vnoise(vObj * 5.0)) * smoothstep(0.35, 0.60, vnoise(vObj * 0.6 + 3.0)); own = mix(own, vec3(0.12, 0.055, 0.02), 0.75 * f * nearby); }
          else if (kind == 14) own = mix(own, vec3(0.80, 0.55, 0.25), 0.55 * nearby * smoothstep(0.20, 0.10, pits(vObj * 2.2)));
          else if (kind == 15 || kind == 16) {
            vec3 q = kind == 16 ? vObj - vec3(1.15, 5.15, 0.0) : vObj - vec3(0.0, 3.0, 0.0);
            float row = (acos(clamp(q.y / length(q), -1.0, 1.0)) - 0.45) * (kind == 16 ? 2.9 : 4.2), a = fract(atan(q.z, q.x) / 6.28318 * (kind == 16 ? 16.0 : 22.0) + 0.5 * mod(floor(row), 2.0)) - 0.5;
            float line = abs(fract(row) - 1.5 * sqrt(max(0.0, 0.25 - a * a))), soft = 0.05 + px;
            own = mix(own, vec3(0.86, 0.36, 0.02), smoothstep(0.5, -2.0, q.y) * 0.35);
            own = mix(own, vec3(0.72, 0.20, 0.01), 0.75 * nearby * (1.0 - smoothstep(soft, soft + 0.10, line)) * smoothstep(0.0, 0.4, row));
          }
          else if (kind == 17) {
            float d = min(abs(abs(vObj.z) - 5.35), abs(abs(vObj.x) - 9.9)), s = 0.05 + 0.5 * px;
            own = mix(own, vec3(0.03, 0.10, 0.34), 0.8 * max(1.0 - smoothstep(0.20 - s * 0.5, 0.20 + s, d), 0.8 * (1.0 - smoothstep(0.05, 0.05 + s, abs(d - 0.48)))));
            own *= 1.0 - 0.16 * nearby * (0.5 + 0.5 * sin(vObj.x * 24.0) * sin(vObj.z * 24.0));
          }
          else if (kind == 18) {
            vec2 k = smoothstep(vec2(-0.5 * px - 0.03), vec2(0.5 * px + 0.03), sin(vObj.xz * 2.9) * 0.34);
            own *= mix(vec3(1.0), vec3(0.62, 0.035, 0.03), (k.x + k.y) * 0.5) * (1.0 - 0.18 * nearby * (0.5 + 0.5 * sin(vObj.x * 26.0) * sin(vObj.z * 26.0)));
          }
        }
        diffuseColor.rgb = own`)
      .replace('if (paintCode > 2.5) totalEmissiveRadiance', 'if (paintCode > 9.5) totalEmissiveRadiance');
  }
}
