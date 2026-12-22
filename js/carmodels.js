// Vehicle models made in Blender (_dev/vehicles): loads models/<type>.car and builds the parts cars.js moves.
// Colour, roughness, metal, lacquer and ambient occlusion are stored per vertex, so a whole body is one draw call
// without textures, and one shader serves every vehicle in every colour.
import * as THREE from '../vendor/three.bundle.js';

const cache = new Map(); // type -> { head, geo }
// ?cars=old: the vehicles built in code, to compare; ?cars=switch: a button in the race flips between both (main.js)
const CARS = new URLSearchParams(location.search).get('cars');
let simple = CARS === 'old';
export const simpleCars = () => simple;
export const setSimpleCars = (on) => { simple = on; };

async function unzip(res) {
  const bytes = new Uint8Array(await res.arrayBuffer());
  if (bytes[0] !== 0x1f || bytes[1] !== 0x8b) return bytes.buffer; // the server unpacked it already
  return new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
}

// Reads a model file written by _dev/vehicles/vh_lib.py: { head, geo: { name: BufferGeometry } }.
export async function loadMeshes(file) {
  const res = await fetch(new URL(`../models/${file}`, import.meta.url));
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  const buf = await unzip(res), n = new DataView(buf).getUint32(0, true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))), base = 4 + n, geo = {};
  for (const [name, m] of Object.entries(head.meshes)) {
    const g = new THREE.BufferGeometry(), at = (Kind, off, len, size, norm = true) => new THREE.BufferAttribute(new Kind(buf, base + off, len * size), size, norm);
    const p = new Int16Array(buf, base + m.pos, m.n * 4), pos = new Float32Array(m.n * 3);
    for (let i = 0; i < m.n; i++) for (let k = 0; k < 3; k++) pos[i * 3 + k] = p[i * 4 + k] / 32767 * m.s;
    g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('normal', at(Int8Array, m.nrm, m.n, 4));
    if (m.uv != null) g.setAttribute('uv', at(Uint16Array, m.uv, m.n, 2));
    else { g.setAttribute('aCol', at(Uint8Array, m.col, m.n, 4)); g.setAttribute('aMat', at(Uint8Array, m.mat, m.n, 4)); }
    g.setIndex(at(m.wide ? Uint32Array : Uint16Array, m.idx, m.t * 3, 1, false));
    g.computeBoundingSphere(); g.computeBoundingBox(); g.userData.keep = true; // shared by all copies: disposeCar() leaves it alone
    if (m.first) g.userData.first = m.first; // triangles of the first part, the main solid
    geo[name] = g;
  }
  return { head, geo };
}

// Resolves to true once the model is there. If it can't be had (offline, old browser) the car built in code is used.
export async function loadCarModel(type) {
  if (CARS === 'old') return false;
  if (cache.has(type)) return true;
  try {
    cache.set(type, await loadMeshes(`${type}.car`));
    return true;
  } catch (e) { console.warn(`vehicle model ${type} not loaded, using the simple one`, e); return false; }
}

export const carModel = (type) => (!simple && cache.get(type)) || null;

// Physical material that reads its surface from the vertices. aCol: colour and paint code (1 player's colour, 2 dark
// shade, 3 headlamp, 4 tail lamp); aMat: roughness, metal, lacquer, occlusion.
export class CarMaterial extends THREE.MeshPhysicalMaterial {
  constructor(body = 0xffffff, dark = 0x888888) {
    super({ roughness: 1, metalness: 1, clearcoat: 1, clearcoatRoughness: 0.05 });
    this.paint = { uBody: { value: new THREE.Color(body) }, uDark: { value: new THREE.Color(dark) } };
  }

  copy(src) {
    super.copy(src);
    this.paint = { uBody: { value: src.paint.uBody.value.clone() }, uDark: { value: src.paint.uDark.value.clone() } };
    return this;
  }

  customProgramCacheKey() { return 'car-vertex-surface'; }

  onBeforeCompile(s) {
    Object.assign(s.uniforms, this.paint);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aCol; attribute vec4 aMat; varying vec4 vCol; varying vec4 vMat;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvCol = aCol; vMat = aMat;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec4 vCol; varying vec4 vMat; uniform vec3 uBody; uniform vec3 uDark;')
      .replace('#include <color_fragment>', `#include <color_fragment>
        float paintCode = floor(vCol.a * 255.0 + 0.5);
        vec3 own = pow(max(vCol.rgb, 0.0), vec3(2.2)); // smoothed edges can reach slightly below 0
        diffuseColor.rgb = own * (paintCode == 1.0 ? uBody : paintCode == 2.0 ? uDark : vec3(1.0));`)
      .replace('#include <roughnessmap_fragment>', 'float roughnessFactor = clamp(vMat.x, 0.0, 1.0);')
      .replace('#include <metalnessmap_fragment>', 'float metalnessFactor = clamp(vMat.y, 0.0, 1.0);')
      .replace('#include <emissivemap_fragment>', 'if (paintCode > 2.5) totalEmissiveRadiance += own * (paintCode < 3.5 ? 0.75 : 0.55);')
      .replace('#include <lights_physical_fragment>', '#include <lights_physical_fragment>\nmaterial.clearcoat = clamp(vMat.z, 0.0, 1.0);')
      .replace('#include <aomap_fragment>', `float occ = clamp(vMat.w, 0.0, 1.0);
        reflectedLight.indirectDiffuse *= occ; reflectedLight.indirectSpecular *= occ;
        reflectedLight.directDiffuse *= mix(0.45, 1.0, occ); reflectedLight.directSpecular *= mix(0.3, 1.0, occ);
        clearcoatSpecularIndirect *= occ; clearcoatSpecularDirect *= mix(0.3, 1.0, occ);`);
  }
}
