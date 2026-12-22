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
    mat, head: model.head,
    // many copies as instanced meshes, one per name and square of the table, so what is out of sight costs nothing.
    // list: { x, y, z, ry, s, sy (height), color }; cell: size of the squares, or 0 for one mesh that stays editable;
    // plain: only the main solid (the first part in the Blender script) casts a shadow, not the wheels, lamps and handles on it
    many(name, list, { cell = 80, cast = true, plain = false, mat: own = mat } = {}) {
      const sorted = new Map(), out = [], m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), c = new THREE.Color();
      for (const o of list) { const key = cell ? `${Math.floor(o.x / cell)} ${Math.floor(o.z / cell)}` : ''; if (!sorted.has(key)) sorted.set(key, []); sorted.get(key).push(o); }
      for (const part of sorted.values()) {
        const im = new THREE.InstancedMesh(model.geo[name], own, part.length);
        part.forEach((o, i) => {
          const s = o.s ?? 1; m4.compose(new THREE.Vector3(o.x, o.y ?? 0, o.z), q.setFromAxisAngle(up, o.ry ?? 0), new THREE.Vector3(s, s * (o.sy ?? 1), s)); im.setMatrixAt(i, m4);
          if (part[0].color != null) im.setColorAt(i, c.set(o.color));
        });
        if (plain) { const g = im.geometry, n = g.userData.first * 3; im.onBeforeShadow = () => g.setDrawRange(0, n); im.onAfterShadow = () => g.setDrawRange(0, Infinity); }
        im.castShadow = cast; im.receiveShadow = true; im.computeBoundingSphere(); this.group.add(im); out.push(im);
      }
      return out;
    },
    mesh(name) { const m = new THREE.Mesh(model.geo[name], mat); m.castShadow = m.receiveShadow = true; return m; },
    place(name, x, y, z, { ry = 0, scale = 1 } = {}) { const m = this.mesh(name); m.position.set(x, y, z); m.rotation.y = ry; m.scale.setScalar(scale); this.group.add(m); return m; },
    group,
  };
}

// aCol.a says which detail a surface has: 10 bread crumb, 11 orange peel, 12 pastry and crust, 13 banana, 14 apple,
// 15 printed tin feathers, 16 the same around the chick's head, 17 linen with a woven border, 18 gingham;
// 1 times the instance's colour, 20 glowing (aMat.x: strength / 4), 21 concrete in the instance's colour, 22 concrete,
// 24 glass over a lit atrium.
export class PropMaterial extends CarMaterial {
  constructor() { super(); this.glow = { uGlow: { value: 1 } }; } // brightness of the glowing parts

  customProgramCacheKey() { return 'prop-vertex-surface'; }

  onBeforeCompile(s) {
    super.onBeforeCompile(s); Object.assign(s.uniforms, this.glow);
    s.vertexShader = s.vertexShader.replace('attribute vec4 aCol;', 'attribute vec4 aCol; varying vec3 vObj; varying vec3 vWp;').replace('vCol = aCol;', `vCol = aCol; vObj = position;
      #ifdef USE_INSTANCING
        vWp = (modelMatrix * (instanceMatrix * vec4(position, 1.0))).xyz;
      #else
        vWp = (modelMatrix * vec4(position, 1.0)).xyz;
      #endif
      `);
    s.fragmentShader = s.fragmentShader.replace('varying vec4 vCol;', `varying vec4 vCol; varying vec3 vObj; varying vec3 vWp; uniform mat3 normalMatrix; uniform float uGlow;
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
        else if (kind >= 21) h = 0.018 * vnoise(p * 5.0) - 0.014 * smoothstep(0.26, 0.10, pits(p * 1.3));
        return h;
      }
      // the shopping arcade under a skylight: a tiled floor about 6 below, a planter, passers-by and a row of ceiling lights
      vec3 arcade(vec3 p, vec3 v) {
        vec2 q = p.xz - v.xz / min(v.y, -0.2) * -5.5; vec2 t = abs(fract(q * 0.55) - 0.5); float tile = smoothstep(0.44, 0.48, max(t.x, t.y));
        vec3 c = mix(vec3(0.62, 0.44, 0.24), vec3(0.80, 0.60, 0.36), mod(floor(q.x * 0.55) + floor(q.y * 0.55), 2.0)) * (1.0 - 0.45 * tile);
        float d = length(q - vec2(0.6, -0.4)); c = mix(c, vec3(0.30, 0.20, 0.10), smoothstep(1.95, 1.85, d)); c = mix(c, vec3(0.05, 0.16, 0.05) + 0.12 * vnoise(vec3(q * 3.0, 1.0)), smoothstep(1.65, 1.5, d));
        vec2 g = floor(q * 0.6), f = fract(q * 0.6) - 0.5; float who = h13(vec3(g, 3.0)); if (who > 0.80 && d > 2.4) c = mix(c, vec3(who - 0.75, 0.10, 0.30 - 0.25 * who) * 0.9, smoothstep(0.24, 0.18, length(f)));
        vec2 l = p.xz - v.xz / min(v.y, -0.2) * -2.0; float lamp = smoothstep(0.22, 0.12, abs(abs(l.y) - 2.0)) * smoothstep(0.36, 0.30, abs(fract(l.x * 0.4) - 0.5));
        return c * (0.55 + 0.45 * smoothstep(5.0, 1.0, length(q * vec2(0.7, 1.0)))) + vec3(1.6, 1.35, 0.95) * lamp;
      }`)
      .replace('float paintCode = floor(vCol.a * 255.0 + 0.5);', `vec3 gleam = vec3(0.0); float paintCode = 0.0; int kind = int(vCol.a * 255.0 + 0.5);
        float px = length(fwidth(vObj)), nearby = 1.0 - smoothstep(0.10, 0.34, px); // px: table units per pixel`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        if ((kind >= 10 && kind <= 12 || kind == 21 || kind == 22) && nearby > 0.0) {
          vec3 at = kind > 20 ? vWp : vObj; float e = max(0.03, px), h0 = relief(at, kind); vec3 g = vec3(relief(at + vec3(e, 0, 0), kind), relief(at + vec3(0, e, 0), kind), relief(at + vec3(0, 0, e), kind)) - h0;
          vec3 gv = kind > 20 ? mat3(viewMatrix) * (g / e) : normalMatrix * (g / e); normal = normalize(normal - nearby * (gv - dot(gv, normal) * normal));
        }`)
      .replace('diffuseColor.rgb = own', `
        #ifdef USE_COLOR
          if (kind == 1 || kind == 21) own *= vColor.rgb;
        #endif
        if (kind >= 10) {
          if (kind == 20 || kind == 24) { gleam = kind == 20 ? own * vMat.x * 4.0 : arcade(vObj, normalize(vWp - cameraPosition)); own *= 0.05; }
          else if (kind >= 21) own *= 0.86 + 0.34 * vnoise(vWp * 1.1) * vnoise(vWp * vec3(2.7, 0.9, 2.7) + 4.0) + nearby * (0.16 * vnoise(vWp * 9.0) - 0.16 * smoothstep(0.24, 0.12, pits(vWp * 1.3)));
          else if (kind == 10) own *= 1.0 - nearby * (0.42 * smoothstep(0.40, 0.10, pits(vObj * 2.6)) + 0.25 * smoothstep(0.42, 0.12, pits(vObj * 5.5)));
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
      .replace(/if \(paintCode > 2\.5\)[^;]*;/, 'totalEmissiveRadiance += gleam * uGlow;');
  }
}
