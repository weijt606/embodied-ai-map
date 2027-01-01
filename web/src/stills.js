// Draws the category pictures in web/img/. Not part of the website, see README.md.
import * as T from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { studio, mesh, turn, bolts, materials, housing, gripper, tex, canvas } from './parts.js';

const M = materials(), rb = (w, h, d, r, m, x = 0, y = 0, z = 0) => mesh(new RoundedBoxGeometry(w, h, d, 8, r), m, x, y, z);
const glass = new T.MeshPhysicalMaterial({ color: 0x08090a, roughness: .09, clearcoat: 1, clearcoatRoughness: .03 }), lamp = new T.MeshBasicMaterial({ color: 0xff5a14 });
const across = (r, w, m, x = 0, y = 0, z = 0) => { const o = mesh(turn([[0, -w / 2], [r, -w / 2, r * .15], [r, w / 2, r * .15], [0, w / 2]], 48).rotateY(Math.PI / 2), m, x, y, z); return o; };
const group = (...a) => { const g = new T.Group(); g.add(...a); return g; };

// Dexterous hand: fingers grow along +y and curl towards +z.
function hand(curl, spread = .05, thumb = [.5, .35, .3]) {
  const g = new T.Group();
  g.add(rb(1.62, 1.5, .5, .2, M.paint, 0, .1, 0), rb(1.3, 1.05, .1, .05, M.rubber, .02, .12, .25), rb(1.24, 1.0, .1, .05, M.cast, 0, .15, -.25));
  const b = bolts(M, 4, .6, .05, 0, Math.PI / 4); b.rotation.y = Math.PI; b.position.set(0, .15, -.3); g.add(b);
  const up = a => a.rotateX(-Math.PI / 2);
  g.add(mesh(up(turn([[.0, -1.05], [.44, -1.05], [.44, -.6, .05], [0, -.6]])), M.dark), mesh(up(turn([[.5, -1.0], [.53, -.98, .01], [.53, -.84, .01], [.5, -.82]])), M.alu), mesh(up(turn([[0, -2.3], [.5, -2.3], [.56, -1.1, .07], [0, -1.1]])), M.paint), mesh(up(turn([[.565, -1.5], [.575, -1.49], [.57, -1.42], [.56, -1.41]])), M.dark));
  const finger = (lens, w, bend) => {
    const root = new T.Group(); let at = root;
    lens.forEach((l, i) => {
      const n = new T.Group(); if (i) n.position.y = lens[i - 1]; n.rotation.x = bend[i]; at.add(n); at = n;
      const d = w * (1 - i * .08), tip = i === lens.length - 1;
      n.add(across(d * .5, d * 1.06, M.alu), across(d * .3, d * 1.16, M.dark), rb(d * .5, l * .5, d * .5, .03, M.dark, 0, l * .3, 0));
      n.add(rb(d * .96, l * (tip ? .84 : .66), d * .92, d * .26, M.paint, 0, l * (tip ? .6 : .53), 0));
      if (tip) n.add(rb(d * .74, l * .6, d * .3, d * .13, M.rubber, 0, l * .64, d * .36));
    });
    return root;
  };
  [-.6, -.2, .2, .6].forEach((x, i) => { const k = [.86, .97, 1, .92][i], f = finger([.72 * k, .52 * k, .46 * k], .35, curl[i]); f.position.set(x, .92, 0); f.rotation.z = -(i - 1.5) * spread; g.add(f); });
  const t = finger([.6, .5, .46], .38, thumb), m = new T.Group(); m.add(t); m.position.set(.74, -.28, .12); m.rotation.set(.35, .75, -.95); g.add(m, across(.25, .3, M.cast, .74, -.28, .1));
  return g;
}

function head() {
  const g = group(rb(1.9, 1.62, 1.6, .62, M.paint, 0, 0, 0), rb(1.62, 1.0, .5, .24, M.dark, 0, .03, .6), rb(1.55, .93, .5, .23, glass, 0, .03, .64));
  for (const x of [-.33, .33]) g.add(rb(.13, .3, .03, .014, lamp, x, .05, .886));
  for (const k of [-1, 1]) { const e = group(mesh(turn([[0, 0], [.42, 0], [.42, .13, .03], [.3, .15, .02], [.28, .1], [0, .1]]), M.alu), mesh(turn([[0, .1], [.25, .1], [.25, .15, .03], [0, .15]]), M.cast), bolts(M, 6, .35, .03, .135)); e.rotation.y = k * Math.PI / 2; e.position.set(k * .92, 0, 0); g.add(e); }
  const up = a => a.rotateX(-Math.PI / 2); for (let i = 0; i < 5; i++) g.add(mesh(up(turn([[.3, -.9 - i * .09], [.4, -.86 - i * .09, .03], [.3, -.82 - i * .09]])), M.rubber));
  g.add(mesh(up(turn([[0, -1.5], [.95, -1.5], [.8, -1.3, .1], [.44, -1.24, .03], [0, -1.24]])), M.paint), mesh(up(turn([[.44, -1.26], [.48, -1.2, .02], [.4, -1.2]])), M.alu));
  return g;
}

function drives() {
  const g = new T.Group();
  for (let i = 0; i < 4; i++) {
    const s = group(rb(2.3, .42, 1.6, .09, M.paint), rb(2.1, .26, .1, .05, glass, 0, 0, .78), rb(2.34, .05, 1.64, .02, M.alu, 0, -.1, 0)); s.position.set(i === 2 ? .0 : 0, i * .52, i === 2 ? .42 : 0);
    for (let k = 0; k < 9; k++) s.add(rb(.05, .1, .02, .009, M.steel, -.3 + k * .12, 0, .83));
    const d = mesh(new T.CircleGeometry(.035, 24), lamp, -.86, 0, .835); d.castShadow = false; s.add(d); g.add(s);
  }
  for (const [x, z] of [[-.98, -.62], [.98, -.62], [-.98, .5], [.98, .5]]) g.add(mesh(new T.CylinderGeometry(.06, .06, 2.1, 24), M.steel, x, .78, z));
  g.add(rb(2.6, .14, 1.9, .06, M.cast, 0, -.34, 0)); return g;
}

function virtual() { // the same gripper, as a simulator sees it
  const g = new T.Group(), real = gripper(M), ghost = new T.MeshPhysicalMaterial({ color: 0xffffff, transparent: true, opacity: .22, roughness: .1, depthWrite: false }), ink = new T.LineBasicMaterial({ color: 0x1a1b1d });
  real.userData.jaws.forEach((j, i) => { j.position.y = (i ? -1 : 1) * .44; });
  real.traverse(o => { if (o.isMesh) { o.material = ghost; o.castShadow = false; o.add(new T.LineSegments(new T.EdgesGeometry(o.geometry, 14), ink)); } });
  real.rotation.z = -Math.PI / 2; real.position.y = 1.78; g.add(real);
  const grid = tex(canvas(1024, 1024, (c, w) => { c.fillStyle = '#f2f2f0'; c.fillRect(0, 0, w, w); c.strokeStyle = '#3a3b3d'; c.lineWidth = 3; for (let i = 1; i < 10; i++) { const p = i * w / 10; c.beginPath(); c.moveTo(p, 0); c.lineTo(p, w); c.moveTo(0, p); c.lineTo(w, p); c.stroke(); } })); grid.colorSpace = T.SRGBColorSpace;
  const top = mesh(new T.PlaneGeometry(2.5, 2.5).rotateX(-Math.PI / 2), new T.MeshPhysicalMaterial({ map: grid, roughness: .5 }), 0, -.398, 0); g.add(rb(2.7, .2, 2.7, .07, M.cast, 0, -.5, 0), top);
  g.add(rb(.44, .44, .44, .04, new T.MeshPhysicalMaterial({ color: 0xff5a14, roughness: .4, clearcoat: .4 }), 0, -.17, 0)); return g;
}

function exploded() {
  const g = new T.Group(), h = housing(M, .95, 1.3, ''), k = h.userData.cap, [shell, back, seal, ring, screws] = h.children;
  shell.position.z = -1.0; back.position.z = -.62; seal.position.z = -.1; seal.scale.setScalar(1.04); ring.position.z = .55; screws.position.z = 1.3; k.position.z = 2.3;
  const gear = new T.Shape(), n = 28; for (let i = 0; i < n * 4; i++) { const a = i / (n * 4) * Math.PI * 2, r = i % 4 < 2 ? .7 : .62; gear[i ? 'lineTo' : 'moveTo'](Math.cos(a) * r, Math.sin(a) * r); } const hole = new T.Path(); hole.absarc(0, 0, .3, 0, 7); gear.holes.push(hole);
  const w = mesh(new T.ExtrudeGeometry(gear, { depth: .2, bevelSize: .012, bevelThickness: .012, bevelSegments: 2, curveSegments: 48 }), M.steel, 0, 0, .15); g.add(h, w);
  g.add(mesh(new T.CylinderGeometry(.1, .1, 3.4, 32).rotateX(Math.PI / 2), M.alu, 0, 0, .3)); return g;
}

const open = [[.12, .2, .18], [.06, .14, .12], [.08, .16, .14], [.16, .24, .2]], beckon = [[.75, .95, .7], [.5, .75, .55], [.28, .5, .4], [.1, .22, .2]];
const SHOTS = {
  model: { make: head, yaw: -.5, pitch: .1 }, dataset: { make: drives, yaw: -.62, pitch: .34 }, simulator: { make: virtual, yaw: -.6, pitch: .3 }, framework: { make: exploded, yaw: .95, pitch: .26 },
  hardware: { make: () => hand(open, .09), yaw: .5, pitch: .08 }, dark: { make: () => { const h = hand(beckon, .07, [.35, .3, .25]); h.rotation.z = -Math.PI / 2 + .22; return h; }, yaw: -.35, pitch: .12, dark: true, w: 1600, h: 900 },
};

window.draw = name => {
  const s = SHOTS[name], w = s.w || 1000, h = s.h || 1000, R = new T.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true }); R.setSize(w, h); document.body.append(R.domElement);
  R.toneMapping = T.NeutralToneMapping; R.toneMappingExposure = s.dark ? .9 : .95; R.shadowMap.enabled = true; R.shadowMap.type = T.VSMShadowMap;
  const scene = new T.Scene(); scene.environment = studio(R); if (s.dark) scene.environmentIntensity = .3;
  const light = (c, v, x, y, z) => { const l = new T.DirectionalLight(c, v); l.position.set(x, y, z); l.castShadow = true; Object.assign(l.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4, near: .5, far: 24 }); l.shadow.mapSize.set(2048, 2048); l.shadow.radius = 9; l.shadow.blurSamples = 25; l.shadow.bias = -.0005; l.shadow.normalBias = .02; scene.add(l); return l; };
  if (s.dark) { light(0xffffff, 4.2, -3, 7, -2); light(0xdfe9ff, .9, 6, 3, 3); } else light(0xffffff, 1.5, -4, 8, 6);
  const o = s.make(); scene.add(o); o.updateMatrixWorld(true);
  const box = new T.Box3().setFromObject(o), c = box.getCenter(new T.Vector3());
  if (!s.dark) { const f = mesh(new T.PlaneGeometry(30, 30).rotateX(-Math.PI / 2), new T.ShadowMaterial({ color: 0x2b2a28, opacity: .26 }), 0, box.min.y - .005, 0); f.castShadow = false; scene.add(f); }
  const cam = new T.PerspectiveCamera(18, w / h, .1, 100), dir = new T.Vector3(Math.sin(s.yaw) * Math.cos(s.pitch), Math.sin(s.pitch), Math.cos(s.yaw) * Math.cos(s.pitch)); cam.position.copy(c).addScaledVector(dir, 20); cam.lookAt(c); cam.updateMatrixWorld();
  // Fit: measure the projected corners of every part, then move the camera to fill the frame.
  for (let k = 0; k < 4; k++) { const v = new T.Vector3(), b = new T.Box2(); o.traverse(m => { if (!m.isMesh) return; const p = m.geometry.attributes.position; for (let i = 0; i < p.count; i += 7) { v.fromBufferAttribute(p, i).applyMatrix4(m.matrixWorld).project(cam); b.expandByPoint(new T.Vector2(v.x, v.y)); } });
    const z = b.getSize(new T.Vector2()), q = b.getCenter(new T.Vector2()), dist = cam.position.distanceTo(c), half = Math.tan(9 * Math.PI / 180) * dist, x = new T.Vector3().setFromMatrixColumn(cam.matrixWorld, 0), y = new T.Vector3().setFromMatrixColumn(cam.matrixWorld, 1);
    const mv = x.multiplyScalar(q.x * half * w / h).add(y.multiplyScalar(q.y * half)); c.add(mv); cam.position.copy(c).addScaledVector(dir, dist * Math.max(z.x, z.y) / 2 / (s.dark ? .97 : .8)); cam.updateMatrixWorld(); }
  R.render(scene, cam); return R.domElement.toDataURL('image/png');
};
