// Interactive robot arm for the home page. Built into web/arm.js, see web/src/README.md.
import * as T from 'three';
import { studio, canvas, tex, mesh, turn, bolts, materials, housing, link, gripper } from './parts.js';

const box = document.querySelector('.arm'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const links = [...document.querySelectorAll('.joint')];

function start() {
  const view = document.createElement('canvas'); view.setAttribute('aria-hidden', 'true');
  const R = new T.WebGLRenderer({ canvas: view, antialias: true, alpha: true, powerPreference: 'low-power' });
  R.toneMapping = T.NeutralToneMapping; R.toneMappingExposure = .92; R.shadowMap.enabled = true; R.shadowMap.type = T.VSMShadowMap;
  const scene = new T.Scene(), cam = new T.PerspectiveCamera(20, 2, 1, 60), M = materials(); scene.environment = studio(R);
  const key = new T.DirectionalLight(0xffffff, 1.35); key.position.set(-3.5, 9, 6.5); key.target.position.set(3, 1, 0); key.castShadow = true;
  Object.assign(key.shadow.camera, { left: -6, right: 7, top: 6, bottom: -5, near: 1, far: 24 }); key.shadow.mapSize.set(1536, 1536); key.shadow.radius = 22; key.shadow.blurSamples = 25; key.shadow.bias = -.0006; key.shadow.normalBias = .02; scene.add(key, key.target);
  const floor = new T.Mesh(new T.PlaneGeometry(40, 20).rotateX(-Math.PI / 2), new T.ShadowMaterial({ color: 0x2b2a28, opacity: .2 })); floor.receiveShadow = true; scene.add(floor);
  const blob = new T.Mesh(new T.PlaneGeometry(2.9, 2.3).rotateX(-Math.PI / 2), new T.MeshBasicMaterial({ transparent: true, depthWrite: false, map: tex(canvas(256, 256, g => { const a = g.createRadialGradient(128, 128, 40, 128, 128, 126); a.addColorStop(0, 'rgba(25,24,22,.6)'); a.addColorStop(.45, 'rgba(25,24,22,.25)'); a.addColorStop(1, 'rgba(25,24,22,0)'); g.fillStyle = a; g.fillRect(0, 0, 256, 256); })) })); blob.position.y = .004; scene.add(blob);

  // Base
  const up = geo => geo.rotateX(-Math.PI / 2), base = new T.Group(); scene.add(base);
  base.add(mesh(up(turn([[0, 0], [1, 0], [1, .2, .04], [.9, .25, .03], [0, .25]])), M.cast));
  const ring = bolts(M, 10, .86, .055, .24); ring.rotation.x = -Math.PI / 2; base.add(ring);
  base.add(mesh(up(turn([[.74, .24], [.74, .33, .02], [.7, .36], [0, .36]])), M.alu));
  const arm = new T.Group(); scene.add(arm);
  arm.add(mesh(up(turn([[.68, .34], [.66, .7, .15], [.52, 1.15, .2], [.5, 1.6, .2], [.3, 1.9], [0, 1.9]])), M.paint));

  const r = [.66, .6, .55, .5, .46], L = [1.9, 1.84, 1.78, 1.7], depth = [1.16, 1.06, .98, .9, .84], rest = [.6, -1.19, 1.19, -1.16, .84], q = [...rest], hubs = [];
  let parent = arm;
  for (let i = 0; i < 5; i++) {
    const node = new T.Group(); node.position.set(i ? L[i - 1] : 0, i ? 0 : 1.72, 0); node.rotation.z = q[i]; parent.add(node);
    const h = housing(M, r[i], depth[i], links[i].querySelector('b').textContent); node.add(h); hubs.push({ node, h, push: 0, v: 0, want: 0 });
    if (i < 4) node.add(link(M, L[i], r[i], r[i + 1]));
    parent = node;
  }
  const hand = gripper(M); hand.position.x = .36; parent.add(hand);

  // Inverse kinematics: damped steps towards the target, always pulled back to the rest pose.
  const tip = a => { let x = 0, y = 1.72, t = 0; const p = []; for (let i = 0; i < 5; i++) { t += a[i]; p.push([x, y]); const l = i < 4 ? L[i] : 1.5; x += Math.cos(t) * l; y += Math.sin(t) * l; } return { x, y, p }; };
  const home = tip(rest), aim = { x: 0, y: 0 }, goal = { x: 0, y: 0 }; let grip = 0, gripTo = 0, yaw = 0;
  const solve = () => {
    for (let k = 0; k < 6; k++) { const t = tip(q), ex = home.x + goal.x - t.x, ey = home.y + goal.y - t.y; for (let i = 0; i < 5; i++) { const jx = -(t.y - t.p[i][1]), jy = t.x - t.p[i][0]; q[i] += T.MathUtils.clamp((jx * ex + jy * ey) * .02, -.06, .06) + (rest[i] - q[i]) * .007; } }
  };

  const v = new T.Vector3();
  function place() { // keep the real links on top of the rendered joints
    const w = box.clientWidth, hgt = box.clientHeight;
    hubs.forEach(({ h }, i) => {
      v.set(0, 0, h.userData.z + .06); h.localToWorld(v); v.project(cam); const x = (v.x + 1) / 2 * w, y = (1 - v.y) / 2 * hgt;
      v.set(0, r[i] * .7, h.userData.z); h.getWorldPosition(v); const c = v.clone().project(cam); v.y += r[i] * .7; v.project(cam);
      const size = Math.abs(v.y - c.y) * hgt; // a half NDC unit is half the height, so this is the diameter
      links[i].style.cssText = `left:${x.toFixed(1)}px;top:${y.toFixed(1)}px;width:${size.toFixed(1)}px`;
    });
  }
  function size() {
    const w = box.clientWidth, h = box.clientHeight; R.setPixelRatio(Math.min(Math.max(devicePixelRatio, 1.6), 2)); R.setSize(w, h, false); cam.aspect = w / h;
    const wide = 10.7; cam.position.set(.6, 3.9, 0); const dist = wide / 2 / Math.tan(T.MathUtils.degToRad(cam.fov / 2)) / cam.aspect; cam.position.z = dist; cam.lookAt(3.72, 1.9, 0); cam.updateProjectionMatrix(); wake();
  }
  let raf = 0, seen = true, last = 0;
  function frame(now) {
    raf = 0; const dt = Math.min((now - last) / 16.7, 3) || 1; last = now; const k = 1 - Math.pow(.93, dt);
    goal.x += (aim.x - goal.x) * k; goal.y += (aim.y - goal.y) * k; grip += (gripTo - grip) * (1 - Math.pow(.82, dt)); yaw += (aim.x * .05 - yaw) * k;
    let moving = Math.hypot(aim.x - goal.x, aim.y - goal.y) > .002 || Math.abs(gripTo - grip) > .003;
    solve(); arm.rotation.y = yaw; let turnSum = 0;
    hubs.forEach((o, i) => { const before = o.node.rotation.z; o.node.rotation.z = q[i]; turnSum += q[i]; o.h.userData.cap.rotation.z = -turnSum; if (Math.abs(before - q[i]) > 2e-4) moving = true; o.v += ((o.want - o.push) * .22 - o.v * .32) * dt; o.push += o.v * dt; if (Math.abs(o.v) > 1e-4 || Math.abs(o.want - o.push) > 1e-3) moving = true; o.h.userData.cap.position.z = o.h.userData.z + o.push; const lamp = o.h.userData.cap.userData.lamp.material, lit = o.want ? 1 : 0; lamp.opacity += (lit - lamp.opacity) * k * 1.6; if (Math.abs(lit - lamp.opacity) > .01) moving = true; });
    hand.userData.jaws.forEach((j, i) => { j.position.y = (i ? -1 : 1) * (.3 - grip * .15); });
    scene.updateMatrixWorld(); place(); R.render(scene, cam);
    if (moving && seen) wake();
  }
  function wake() { if (!raf) { raf = requestAnimationFrame(frame); } }

  box.querySelector('.pic').replaceWith(view); view.className = 'view'; box.classList.add('live');
  new ResizeObserver(size).observe(box); new IntersectionObserver(([e]) => { seen = e.isIntersecting; if (seen) wake(); }).observe(box); size();
  links.forEach((a, i) => { const set = z => () => { hubs[i].want = z; wake(); }; a.addEventListener('pointerenter', set(.07)); a.addEventListener('focus', set(.07)); a.addEventListener('pointerleave', set(0)); a.addEventListener('blur', set(0)); a.addEventListener('pointerdown', set(-.06)); a.addEventListener('pointerup', set(.07)); });
  if (!calm) {
    const hero = box.closest('.hero');
    hero.addEventListener('pointermove', e => { if (e.pointerType === 'touch') return; const b = box.getBoundingClientRect(); aim.x = T.MathUtils.clamp(((e.clientX - b.left) / b.width - .8) * 1.5, -1.1, .45); aim.y = T.MathUtils.clamp((.5 - (e.clientY - b.top) / b.height) * 2.2, -.9, 1); wake(); });
    hero.addEventListener('pointerleave', () => { aim.x = aim.y = 0; gripTo = 0; wake(); });
    hero.addEventListener('pointerdown', () => { gripTo = 1; wake(); }); addEventListener('pointerup', () => { gripTo = 0; wake(); });
  }
}

if (box && links.length === 5) (document.fonts ? document.fonts.load('450 40px Archivo', '0123456789') : Promise.resolve()).catch(() => 0).then(() => { try { start(); } catch (e) { console.warn('3D view unavailable, showing the picture instead.', e); } });
