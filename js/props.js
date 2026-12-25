// Scenery made in Blender (_dev/props): loads models/<table>.props and hands out its objects. Like the vehicles they
// have no textures: colour, roughness, metal, lacquer and occlusion are stored per vertex, and fine surface detail
// (bread pores, orange peel, flaky pastry) is worked out in the shader and fades away with distance.
import * as THREE from '../vendor/three.bundle.js';
import { loadMeshes, CarMaterial } from './carmodels.js';

const cache = new Map(); // table -> promise of { head, geo }

// Resolves to { mesh(name), place(name, x, y, z, opts) }, or to null if the file can't be had: the table then builds its simple versions.
export async function loadProps(table, group = null) {
  const files = table.split(' '); // several names: one set out of several files
  for (const f of files) if (!cache.has(f)) cache.set(f, loadMeshes(`${f}.props`));
  let model;
  try { const sets = await Promise.all(files.map((f) => cache.get(f))); model = sets.length === 1 ? sets[0] : { head: sets[0].head, geo: Object.assign({}, ...sets.map((m) => m.geo)) }; } catch (e) { for (const f of files) cache.delete(f); console.warn(`objects of ${table} not loaded, using the simple ones`, e); return null; }
  const mat = new PropMaterial(), thin = new PropMaterial(); thin.side = THREE.DoubleSide;
  const matte = new PropMaterial(); matte.clearcoat = 0; matte.glow = mat.glow; // for objects without any lacquer: looks the same and costs a good part less per pixel
  const leafy = new PropMaterial(); leafy.clearcoat = 0; leafy.side = THREE.DoubleSide; leafy.glow = thin.glow; // the same for thin ones
  const fit = (own, geo) => ((own !== mat && own !== thin) || lacquered(geo) ? own : own === mat ? matte : leafy);
  return {
    mat, thin, matte, leafy, head: model.head, // thin: for leaves and petals, drawn from both sides
    // many copies as instanced meshes, one per name and square of the table, so what is out of sight costs nothing.
    // list: { x, y, z, ry, s, sx, sy, sz (stretched), color }; cell: size of the squares, or 0 for one mesh that stays editable;
    // name: may be a list of variants, one per square: a variant costs no extra draw call that way;
    // plain: only the main solid (the first part in the Blender script) casts a shadow, not the wheels, lamps and handles on it
    many(name, list, { cell = 80, cast = true, plain = false, mat: wish = mat } = {}) {
      const sorted = new Map(), out = [], m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), c = new THREE.Color();
      for (const o of list) { const a = cell ? Math.floor(o.x / cell) : 0, b = cell ? Math.floor(o.z / cell) : 0, key = `${a} ${b}`; if (!sorted.has(key)) sorted.set(key, Object.assign([], { geo: model.geo[Array.isArray(name) ? name[(((a + b * 2) % name.length) + name.length) % name.length] : name] })); sorted.get(key).push(o); }
      for (const part of sorted.values()) {
        const own = fit(wish, part.geo), im = new THREE.InstancedMesh(own.wear(part.geo), own, part.length);
        part.forEach((o, i) => {
          const s = o.s ?? 1; m4.compose(new THREE.Vector3(o.x, o.y ?? 0, o.z), q.setFromAxisAngle(up, o.ry ?? 0), new THREE.Vector3(s * (o.sx ?? 1), s * (o.sy ?? 1), s * (o.sz ?? 1))); im.setMatrixAt(i, m4);
          if (part[0].color != null) im.setColorAt(i, c.set(o.color));
        });
        if (plain) firstCasts(im);
        im.castShadow = cast; im.receiveShadow = true; im.computeBoundingSphere(); this.group.add(im); out.push(im);
      }
      return out;
    },
    has: (name) => name in model.geo,
    // a single one in a colour of its own, for things that move
    one(name, color = 0xffffff, wish = mat) { const own = fit(wish, model.geo[name]), m = new THREE.InstancedMesh(own.wear(model.geo[name]), own, 1); m.setMatrixAt(0, new THREE.Matrix4()); m.setColorAt(0, new THREE.Color(color)); m.castShadow = m.receiveShadow = true; m.computeBoundingSphere(); return m; },
    mesh(name, wish = mat) { const own = fit(wish, model.geo[name]), m = new THREE.Mesh(own.wear(model.geo[name]), own); m.castShadow = m.receiveShadow = true; return m; },
    place(name, x, y, z, { ry = 0, scale = 1, plain = false, mat: own = mat } = {}) { const m = this.mesh(name, own); if (plain) firstCasts(m); m.position.set(x, y, z); m.rotation.y = ry; m.scale.setScalar(scale); this.group.add(m); return m; },
    // a mesh built here, in one of the surfaces of PropMaterial. color: sRGB hex; code: see below
    dress(geo, { color = 0xffffff, rough = 0.8, metal = 0, coat = 0, code = 0, mat: wish = mat } = {}, x = 0, y = 0, z = 0, ry = 0) {
      const n = geo.attributes.position.count, c = [color >> 16 & 255, color >> 8 & 255, color & 255, code], k = [rough, metal, coat, 1].map((v) => v * 255), fill = (v) => { const a = new Uint8Array(n * 4); for (let i = 0; i < n; i++) a.set(v, i * 4); return new THREE.BufferAttribute(a, 4, true); };
      geo.setAttribute('aCol', fill(c)); geo.setAttribute('aMat', fill(k));
      const own = fit(wish, geo), m = new THREE.Mesh(own.wear(geo), own); m.position.set(x, y, z); m.rotation.y = ry; m.castShadow = m.receiveShadow = true; this.group.add(m); return m;
    },
    group,
  };
}

// aCol.a says which detail a surface has: 10 bread crumb, 11 orange peel, 12 pastry and crust, 13 banana, 14 apple,
// 15 printed tin feathers, 16 the same around the chick's head, 17 linen with a woven border, 18 gingham;
// 1 times the instance's colour, 20 glowing (aMat.x: strength / 4), 21 concrete in the instance's colour, 22 concrete,
// 24 glass over a lit atrium, 25 pebble in the instance's colour, 26 stone, 27 fired clay, 28 weathered wood along X, 29 sand,
// 30 gingerbread, times the instance's colour, 31 icing and sugar, 32 the same with the instance's colour underneath,
// 33 fur and wool, 34 dinosaur skin, 35 toy wood along X, 36 toy wood upright, 37 needles (times the instance's colour),
// 38 marbled urethane of a bowling ball in the instance's colour, 39 cork, 40 leather, 41 gift wrap in the instance's colour (made for
// the box 5 x 4 x 5 of xmas.py; the colour also picks the pattern), 42 glowing in the instance's colour (aMat.x: strength / 4), 43 sackcloth.
// The surfaces, as pieces of shader: [[codes], relief height at p] and [[codes], change of the colour `own`]. A material only gets those
// that its objects use: all of them together take Windows browsers 20 seconds to compile.
const RELIEF = [
  [[10], `h = -0.05 * smoothstep(0.42, 0.08, pits(p * 2.6)) - 0.03 * smoothstep(0.45, 0.1, pits(p * 5.5)) + 0.02 * vnoise(p * 4.0);`],
  [[11], `h = -0.020 * smoothstep(0.5, 0.05, pits(p * 4.6));`],
  [[12], `h = 0.05 * vnoise(p * vec3(1.4, 3.5, 1.4)) + 0.02 * vnoise(p * 6.0);`],
  [[25, 26], `h = 0.05 * vnoise(p * 2.6) + 0.018 * vnoise(p * 8.0);`],
  [[39], `h = 0.02 * vnoise(p * 6.0) - 0.07 * smoothstep(0.32, 0.10, pits(p * 1.6));`],
  [[27], `h = 0.022 * vnoise(p * 5.0) - 0.008 * smoothstep(0.30, 0.10, pits(p * 2.9));`],
  [[28], `h = 0.045 * vnoise(p * vec3(0.5, 8.0, 8.0)) - 0.04 * smoothstep(0.72, 0.80, vnoise(p * vec3(0.10, 6.0, 6.0) + 9.0));`],
  [[29], `h = 0.030 * vnoise(p * 5.0) + 0.016 * vnoise(p * 13.0);`],
  [[30], `h = 0.035 * vnoise(p * 3.2) - 0.024 * smoothstep(0.26, 0.10, pits(p * 1.9));`],
  [[31, 32], `h = (kind == 32 ? 0.030 : 0.012) * vnoise(p * 11.0) + 0.020 * vnoise(p * 2.3);`],
  [[33], `h = 0.050 * vnoise(p * vec3(6.0, 3.0, 6.0)) + 0.030 * vnoise(p * 13.0);`],
  [[34], `h = 0.030 * smoothstep(0.20, 0.55, pits(p * 1.5)) * -1.0 + 0.010 * vnoise(p * 7.0);`],
  [[43], `h = 0.030 * (sin((p.x + p.z) * 13.0) * sin((p.x - p.z) * 2.0 + p.y * 13.0)) + 0.02 * vnoise(p * 3.0);`],
  [[40], `h = -0.030 * smoothstep(0.34, 0.62, pits(p * 2.4)) + 0.008 * vnoise(p * 9.0);`],
  [[21, 22], `h = 0.018 * vnoise(p * 5.0) - 0.014 * smoothstep(0.26, 0.10, pits(p * 1.3));`],
];
const TINT = [
  [[20, 42], `{ gleam = own * vMat.x * 4.0; own *= 0.05; }`],
  [[41], `{ vec2 q = abs(vObj.x) > 2.47 ? vObj.zy : abs(vObj.z) > 2.47 ? vObj.xy : vObj.xz; float w = max(0.04, px), t = 0.0; vec3 k = vec3(0.92, 0.88, 0.80);
            #ifdef USE_COLOR
              int kindOf = int(fract(dot(vColor.rgb, vec3(7.13, 3.37, 5.71))) * 4.0);
            #else
              int kindOf = 0;
            #endif
            if (kindOf == 0) { vec2 g = q * 1.15; g.x += 0.5 * mod(floor(g.y), 2.0); vec2 f = fract(g) - 0.5; t = smoothstep(0.22 + w, 0.22 - w, length(f)); }
            else if (kindOf == 1) { float d = abs(fract((q.x + q.y) * 0.62) - 0.5); t = max(smoothstep(0.17 + w, 0.17 - w, d), 0.8 * smoothstep(0.05 + w * 0.7, 0.05 - w * 0.7, abs(d - 0.30))); }
            else if (kindOf == 2) { vec2 g = q * 0.85; g.x += 0.5 * mod(floor(g.y), 2.0); vec2 f = fract(g) - 0.5; float a = atan(f.x, f.y), r = length(f); t = smoothstep(w, -w, r - 0.20 - 0.11 * cos(a * 5.0)); k = vec3(0.90, 0.68, 0.26); }
            else { vec2 g = q * 0.80; g.x += 0.5 * mod(floor(g.y), 2.0); vec2 f = fract(g) - 0.5; float r = length(f), a = abs(mod(atan(f.x, f.y), 1.0472) - 0.5236), arm = r * sin(0.5236 - a); t = smoothstep(0.045 + w * 0.7, 0.045 - w * 0.7, min(abs(arm), abs(length(vec2(r - 0.26, arm)) - 0.07))) * step(r, 0.40); }
            own = mix(own, k, t * (kindOf == 2 ? 0.95 : 0.80)); }`],
  [[24], `{ gleam = arcade(vObj, normalize(vWp - cameraPosition)); own *= 0.05; }`],
  [[25], `own *= 0.80 + 0.30 * vnoise(vWp * 1.7) + 0.22 * nearby * (vnoise(vWp * 7.0) - 0.5);`],
  [[26], `own *= 0.84 + 0.30 * vnoise(vWp * 0.9) + nearby * (0.30 * (vnoise(vWp * 6.0) - 0.5) - 0.16 * smoothstep(0.30, 0.12, pits(vWp * 1.9)));`],
  [[39], `own *= (0.78 + 0.36 * vnoise(vObj * 1.2)) * (1.0 + nearby * (0.36 * (vnoise(vObj * 6.0) - 0.5) - 0.62 * smoothstep(0.32, 0.12, pits(vObj * 1.6))));`],
  [[27], `own *= 0.86 + 0.26 * vnoise(vWp * 0.8) + nearby * (0.22 * (vnoise(vWp * 5.5) - 0.5) - 0.12 * smoothstep(0.30, 0.12, pits(vWp * 2.9)));`],
  [[28], `own *= (0.74 + 0.44 * vnoise(vObj * vec3(0.12, 2.2, 2.2)) + nearby * 0.34 * (vnoise(vObj * vec3(0.5, 9.0, 9.0)) - 0.5)) * (1.0 - 0.45 * nearby * smoothstep(0.72, 0.80, vnoise(vObj * vec3(0.10, 6.0, 6.0) + 9.0)));`],
  [[29], `own *= 0.80 + 0.30 * vnoise(vWp * 1.1) * vnoise(vWp * 3.1 + 5.0) + 0.14 * vnoise(vWp * 0.5) + nearby * 0.40 * (vnoise(vObj * 9.0) - 0.5);`],
  [[21, 22], `own *= 0.86 + 0.34 * vnoise(vWp * 1.1) * vnoise(vWp * vec3(2.7, 0.9, 2.7) + 4.0) + nearby * (0.16 * vnoise(vWp * 9.0) - 0.16 * smoothstep(0.24, 0.12, pits(vWp * 1.3)));`],
  [[30], `own *= 0.80 + 0.36 * vnoise(vObj * 0.9) + nearby * (0.24 * (vnoise(vObj * 5.0) - 0.5) - 0.20 * smoothstep(0.26, 0.12, pits(vObj * 1.9)));`],
  [[31], `own *= 0.94 + 0.08 * vnoise(vObj * 1.4) + 0.10 * nearby * (vnoise(vObj * 12.0) - 0.5);`],
  [[32], `own = mix(own, vec3(0.86, 0.88, 0.94), mix(0.13, 0.55 * smoothstep(0.45, 0.80, vnoise(vObj * 24.0)), nearby));`],
  [[33], `{ float rim = 1.0 - abs(dot(normalize(vNormal), normalize(vViewPosition)));
            own *= 0.80 + 0.34 * vnoise(vObj * vec3(1.7, 1.0, 1.7)) + nearby * 0.46 * (vnoise(vObj * vec3(7.0, 3.5, 7.0)) - 0.5) + 0.55 * rim * rim; }`], // light caught in the hairs at the outline
  [[34], `own *= 0.92 + 0.14 * vnoise(vObj * 0.9) - 0.16 * nearby * smoothstep(0.34, 0.60, pits(vObj * 1.5));`],
  [[43], `own *= (0.80 + 0.34 * vnoise(vObj * 0.6)) * (1.0 + nearby * 0.34 * sin((vObj.x + vObj.z) * 13.0) * sin((vObj.x - vObj.z) * 2.0 + vObj.y * 13.0)) * (0.90 + 0.20 * vnoise(vObj * vec3(0.7, 9.0, 0.7)));`],
  [[40], `own *= (0.84 + 0.30 * vnoise(vObj * 0.35)) * (1.0 - 0.30 * nearby * smoothstep(0.36, 0.62, pits(vObj * 2.4)));`],
  [[35], `own *= 0.88 + 0.20 * vnoise(vObj * vec3(0.22, 2.6, 2.6)) + nearby * 0.18 * (vnoise(vObj * vec3(0.9, 13.0, 13.0)) - 0.5);`],
  [[38], `{ float w = vnoise(vObj * 0.23), a = vnoise(vObj * vec3(0.17, 0.30, 0.17) + 3.4 * w + 5.0), s = 0.5 + 0.5 * sin(26.0 * a + 5.0 * w); s *= s;
            own = mix(own * 0.16, own * 1.15 + dot(own, vec3(0.45)) * 0.35 * smoothstep(0.80, 1.0, s), s); }`],
  [[37], `own *= 0.62 + 0.70 * vnoise(vObj * vec3(3.1, 2.3, 3.1));`],
  [[36], `own *= 0.88 + 0.20 * vnoise(vObj * vec3(2.6, 0.22, 2.6)) + nearby * 0.18 * (vnoise(vObj * vec3(13.0, 0.9, 13.0)) - 0.5);`],
  [[10], `own *= 1.0 - nearby * (0.42 * smoothstep(0.40, 0.10, pits(vObj * 2.6)) + 0.25 * smoothstep(0.42, 0.12, pits(vObj * 5.5)));`],
  [[11], `own *= 1.0 - 0.12 * nearby * smoothstep(0.4, 0.1, pits(vObj * 4.6));`],
  [[12], `own *= 1.0 + 0.30 * (vnoise(vObj * vec3(1.4, 3.5, 1.4)) - 0.5) + 0.22 * nearby * (vnoise(vObj * 6.0) - 0.5);`],
  [[13], `{ float f = smoothstep(0.30, 0.16, pits(vObj * 1.7) + 0.30 * vnoise(vObj * 5.0)) * smoothstep(0.35, 0.60, vnoise(vObj * 0.6 + 3.0)); own = mix(own, vec3(0.12, 0.055, 0.02), 0.75 * f * nearby); }`],
  [[14], `own = mix(own, vec3(0.80, 0.55, 0.25), 0.55 * nearby * smoothstep(0.20, 0.10, pits(vObj * 2.2)));`],
  [[15, 16], `{
            vec3 q = kind == 16 ? vObj - vec3(1.15, 5.15, 0.0) : vObj - vec3(0.0, 3.0, 0.0);
            float row = (acos(clamp(q.y / length(q), -1.0, 1.0)) - 0.45) * (kind == 16 ? 2.9 : 4.2), a = fract(atan(q.z, q.x) / 6.28318 * (kind == 16 ? 16.0 : 22.0) + 0.5 * mod(floor(row), 2.0)) - 0.5;
            float line = abs(fract(row) - 1.5 * sqrt(max(0.0, 0.25 - a * a))), soft = 0.05 + px;
            own = mix(own, vec3(0.86, 0.36, 0.02), smoothstep(0.5, -2.0, q.y) * 0.35);
            own = mix(own, vec3(0.72, 0.20, 0.01), 0.75 * nearby * (1.0 - smoothstep(soft, soft + 0.10, line)) * smoothstep(0.0, 0.4, row));
          }`],
  [[17], `{
            float d = min(abs(abs(vObj.z) - 5.35), abs(abs(vObj.x) - 9.9)), s = 0.05 + 0.5 * px;
            own = mix(own, vec3(0.03, 0.10, 0.34), 0.8 * max(1.0 - smoothstep(0.20 - s * 0.5, 0.20 + s, d), 0.8 * (1.0 - smoothstep(0.05, 0.05 + s, abs(d - 0.48)))));
            own *= 1.0 - 0.16 * nearby * (0.5 + 0.5 * sin(vObj.x * 24.0) * sin(vObj.z * 24.0));
          }`],
  [[18], `{
            vec2 k = smoothstep(vec2(-0.5 * px - 0.03), vec2(0.5 * px + 0.03), sin(vObj.xz * 2.9) * 0.34);
            own *= mix(vec3(1.0), vec3(0.62, 0.035, 0.03), (k.x + k.y) * 0.5) * (1.0 - 0.18 * nearby * (0.5 + 0.5 * sin(vObj.x * 26.0) * sin(vObj.z * 26.0)));
          }`],
];
const ARCADE = `// the shopping arcade under a skylight: a tiled floor about 6 below, a planter, passers-by and a row of ceiling lights
      vec3 arcade(vec3 p, vec3 v) {
        vec2 q = p.xz - v.xz / min(v.y, -0.2) * -5.5; vec2 t = abs(fract(q * 0.55) - 0.5); float tile = smoothstep(0.44, 0.48, max(t.x, t.y));
        vec3 c = mix(vec3(0.62, 0.44, 0.24), vec3(0.80, 0.60, 0.36), mod(floor(q.x * 0.55) + floor(q.y * 0.55), 2.0)) * (1.0 - 0.45 * tile);
        float d = length(q - vec2(0.6, -0.4)); c = mix(c, vec3(0.30, 0.20, 0.10), smoothstep(1.95, 1.85, d)); c = mix(c, vec3(0.05, 0.16, 0.05) + 0.12 * vnoise(vec3(q * 3.0, 1.0)), smoothstep(1.65, 1.5, d));
        vec2 g = floor(q * 0.6), f = fract(q * 0.6) - 0.5; float who = h13(vec3(g, 3.0)); if (who > 0.80 && d > 2.4) c = mix(c, vec3(who - 0.75, 0.10, 0.30 - 0.25 * who) * 0.9, smoothstep(0.24, 0.18, length(f)));
        vec2 l = p.xz - v.xz / min(v.y, -0.2) * -2.0; float lamp = smoothstep(0.22, 0.12, abs(abs(l.y) - 2.0)) * smoothstep(0.36, 0.30, abs(fract(l.x * 0.4) - 0.5));
        return c * (0.55 + 0.45 * smoothstep(5.0, 1.0, length(q * vec2(0.7, 1.0)))) + vec3(1.6, 1.35, 0.95) * lamp;
      }`;

function firstCasts(m) { const g = m.geometry, n = g.userData.first * 3; m.onBeforeShadow = () => g.setDrawRange(0, n); m.onAfterShadow = () => g.setDrawRange(0, Infinity); }

// is there lacquer anywhere on this geometry?
function lacquered(geo) {
  if (geo.userData.coat === undefined) { const a = geo.attributes.aMat.array; let c = false; for (let i = 2; i < a.length && !c; i += 4) c = a[i] > 0; geo.userData.coat = c; }
  return geo.userData.coat;
}

export class PropMaterial extends CarMaterial {
  constructor() { super(); this.glow = { uGlow: { value: 1 } }; this.codes = new Set(); this.snow = 0; this.calm = false; } // glow: brightness of the glowing parts; snow: how much of it lies on whatever faces up (0 none, 1 all covered), for the winter tables; calm: relief only really close up, for grounds that fill the picture

  // call it for every geometry that gets this material: takes note of its surfaces
  wear(geo) {
    const had = this.codes.size;
    if (!geo.userData.codes) { const a = geo.attributes.aCol.array, c = geo.userData.codes = new Set(); for (let i = 3; i < a.length; i += 4) c.add(a[i]); }
    for (const c of geo.userData.codes) if (c >= 10) this.codes.add(c);
    if (this.codes.size > had) this.needsUpdate = true;
    return geo;
  }

  copy(src) { super.copy(src); this.codes = new Set(src.codes); this.snow = src.snow; this.calm = src.calm; return this; }

  customProgramCacheKey() { return `prop-vertex-surface ${this.clearcoat ? '' : 'matte '}${this.snow ? 'snow ' : ''}${this.calm ? 'calm ' : ''}${[...this.codes].sort()}`; }

  onBeforeCompile(s) {
    super.onBeforeCompile(s); Object.assign(s.uniforms, this.glow); if (this.snow) s.uniforms.uSnow = { value: this.snow };
    const { codes } = this, pick = (list) => list.map(([ks, src]) => [ks.filter((k) => codes.has(k)), src]).filter(([ks]) => ks.length).map(([ks, src]) => `if (${ks.map((k) => `kind == ${k}`).join(' || ')}) ${src}`).join('\n          else ');
    const shy = this.calm || [...codes].some((k) => k >= 30 && k !== 41 && k !== 42), strength = shy ? 'bumps' : 'nearby'; // relief of 30 to 32 only really close up: it covers whole streets, and from race height it is not seen but costs 7 ms on an Intel chip
    const bumpy = [...codes].filter((k) => RELIEF.some(([ks]) => ks.includes(k)));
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
        ${pick(RELIEF)}
        return h;
      }
      ${codes.has(24) ? ARCADE : ''}`)
      .replace('float paintCode = floor(vCol.a * 255.0 + 0.5);', `vec3 gleam = vec3(0.0); float paintCode = 0.0; int kind = int(vCol.a * 255.0 + 0.5);
        float px = length(fwidth(vObj)), nearby = 1.0 - smoothstep(0.10, 0.34, px); // px: table units per pixel`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        ${shy ? `float bumps = ${this.calm ? '' : 'kind < 30 ? nearby : '}1.0 - smoothstep(0.025, 0.05, px);` : ''}
        if (${strength} > 0.0 && (${bumpy.map((k) => `kind == ${k}`).join(' || ') || 'false'})) {
          bool wide = kind > 20 && kind < 28; vec3 at = wide ? vWp : vObj; float e = max(0.03, px); vec4 h;
          for (int k = 0; k < 4; k++) h[k] = relief(at + e * vec3(k == 1, k == 2, k == 3), kind);
          vec3 g = (h.yzw - h.x) / e, gv = wide ? mat3(viewMatrix) * g : normalMatrix * g; normal = normalize(normal - ${strength} * (gv - dot(gv, normal) * normal));
        }`)
      .replace('diffuseColor.rgb = own', `
        #ifdef USE_COLOR
          if (kind == 1 || kind == 21 || kind == 25 || kind == 30 || kind == 32 || kind == 37 || kind == 38 || kind >= 41) own *= vColor.rgb;
        #endif
        if (kind >= 10) {
          ${pick(TINT)}
        }
        diffuseColor.rgb = own`)
      .replace(/if \(paintCode > 2\.5\)[^;]*;/, 'totalEmissiveRadiance += gleam * uGlow;');
    if (!this.clearcoat) s.fragmentShader = s.fragmentShader.replace('material.clearcoat = clamp(vMat.z, 0.0, 1.0);', '').replace(/clearcoatSpecularIndirect \*= occ;[^;]*;/, '');
    if (this.snow) {
      s.fragmentShader = s.fragmentShader.replace('uniform float uGlow;', 'uniform float uGlow; uniform float uSnow; float white = 0.0;')
        .replace('diffuseColor.rgb = own', `{ // snow: where the surface faces up and nothing stands over it, in patches that follow the object, so that it does not swim on things that move
            float up = (gl_FrontFacing ? 1.0 : -1.0) * dot(normalize(vNormal), mat3(viewMatrix) * vec3(0.0, 1.0, 0.0)), lie = 0.62 * vnoise(vObj * 0.55 + 7.0) + 0.38 * vnoise(vObj * 2.1);
            white = kind == 20 || kind == 42 || kind == 24 ? 0.0 : smoothstep(0.34, 0.70, up) * smoothstep(0.98 - uSnow, 1.22 - uSnow, lie + 0.22) * smoothstep(0.12, 0.45, vMat.w) * smoothstep(0.05, 0.12, vMat.x); // (melts on what is wet)
            own = mix(own, vec3(0.90, 0.93, 0.98) * (0.95 + 0.08 * vnoise(vObj * 5.0)), white);
          }
          diffuseColor.rgb = own`)
        .replace('float roughnessFactor = clamp(vMat.x, 0.0, 1.0);', 'float roughnessFactor = mix(clamp(vMat.x, 0.0, 1.0), 0.85, white);')
        .replace('float metalnessFactor = clamp(vMat.y, 0.0, 1.0);', 'float metalnessFactor = clamp(vMat.y, 0.0, 1.0) * (1.0 - white);')
        .replace('material.clearcoat = clamp(vMat.z, 0.0, 1.0);', 'material.clearcoat = clamp(vMat.z, 0.0, 1.0) * (1.0 - white);');
    }
  }
}
