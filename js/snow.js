// Falling snow over the outdoor tables of Gudde Rutsch! (a world sets `snow: true`): a few hundred points just in
// front of the camera, drawn by the game itself at the game's resolution. (It used to be two full-screen CSS layers
// over the canvas, one of them blurred: more pixels for the phone to blend each frame than the game renders.)
import * as THREE from '../vendor/three.bundle.js';

const N = 260;

export class Snowfall {
  constructor(R) {
    this.R = R;
    const c = document.createElement('canvas'); c.width = c.height = 32;
    const g = c.getContext('2d'), gr = g.createRadialGradient(16, 16, 0, 16, 16, 16);
    gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(0.55, 'rgba(255,255,255,0.75)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
    g.fillStyle = gr; g.fillRect(0, 0, 32, 32);
    this.tex = new THREE.CanvasTexture(c);
    // each flake: where it is across the view (u), its phase down the view (v), its depth, speed and sway
    this.seed = new Float32Array(N * 5);
    let s = 12345; const r = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
    for (let i = 0; i < N; i++) { this.seed[i * 5] = r() * 2.3 - 1.15; this.seed[i * 5 + 1] = r(); this.seed[i * 5 + 2] = 16 + r() * r() * 50; this.seed[i * 5 + 3] = 0.1 + r() * 0.09; this.seed[i * 5 + 4] = r() * 6.28; }
    this.geo = new THREE.BufferGeometry();
    this.geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(N * 3), 3).setUsage(THREE.DynamicDrawUsage));
    this.mat = new THREE.PointsMaterial({ map: this.tex, size: 0.27, sizeAttenuation: true, transparent: true, opacity: 0.85, depthTest: false, depthWrite: false, color: 0xffffff });
    this.points = new THREE.Points(this.geo, this.mat);
    this.points.frustumCulled = false; this.points.renderOrder = 50;
    R.scene.add(this.points);
    this.update(0);
  }

  update(time) {
    const cam = this.R.camera, p = this.geo.attributes.position.array, S = this.seed;
    const th = Math.tan((cam.fov * Math.PI) / 360), tw = th * cam.aspect;
    for (let i = 0; i < N; i++) {
      const o = i * 5, d = S[o + 2], v = 1.15 - (((S[o + 1] + time * S[o + 3]) % 1) * 2.3);
      p[i * 3] = (S[o] + 0.03 * Math.sin(time * 0.9 + S[o + 4])) * d * tw;
      p[i * 3 + 1] = v * d * th;
      p[i * 3 + 2] = -d;
    }
    this.geo.attributes.position.needsUpdate = true;
    this.points.position.copy(cam.position); this.points.quaternion.copy(cam.quaternion);
  }

  dispose() { this.R.scene.remove(this.points); this.geo.dispose(); this.mat.dispose(); this.tex.dispose(); }
}
