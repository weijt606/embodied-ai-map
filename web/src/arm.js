// Interactive robot arm for the home page. Built into web/arm.js, see web/src/README.md.
import * as T from 'three';

const TAU = Math.PI * 2, box = document.querySelector('.arm'), calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const links = [...document.querySelectorAll('.joint')];

function studio(renderer) {
  // Softboxes and dark flags, like a product shoot: this is what the metal reflects.
  const s = new T.Scene(); s.background = new T.Color(0x96979a);
  const card = (w, h, x, y, z, v, tint = 0xffffff) => {
    const m = new T.Mesh(new T.PlaneGeometry(w, h), new T.MeshBasicMaterial({ color: new T.Color(tint).multiplyScalar(v), side: T.DoubleSide }));
    m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m);
  };
  card(14, 7, 0, 11, 3, 5.2); card(4, 13, -12, 3, 6, 6.5, 0xfffaf2); card(2.2, 13, 12, 2, 2, 5, 0xf1f6ff); card(9, 2.2, 3, 4, 13, 2.6);
  card(26, 26, 0, -9, 0, .52, 0xe9e4da); card(3.4, 14, -6, 1, 13, .05); card(4, 14, 9, 0, 10, .07); card(20, 5, 0, 3, -13, .5);
  const g = new T.PMREMGenerator(renderer), env = g.fromScene(s, .018).texture; g.dispose(); return env;
}

const canvas = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; };
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const tex = (c, rep) => { const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; if (rep) t.repeat.set(...rep); t.anisotropy = 8; return t; };
const grain = (px, lo, hi) => canvas(256, 256, (g, w, h) => { const d = g.createImageData(w, h); for (let i = 0; i < d.data.length; i += 4) { const v = lo + rnd() * (hi - lo); d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); if (px > 1) { g.filter = `blur(${px}px)`; g.drawImage(g.canvas, 0, 0); } });

function materials() {
  const cast = tex(grain(1.4, 70, 190), [2.2, 2.2]), fine = tex(grain(1, 110, 150), [3, 3]);
  const turned = tex(canvas(512, 512, (g, w) => { // concentric lathe marks
    g.fillStyle = '#808080'; g.fillRect(0, 0, w, w);
    for (let r = 2; r < 360; r += .9) { const v = 96 + rnd() * 70; g.strokeStyle = `rgb(${v},${v},${v})`; g.lineWidth = 1; g.beginPath(); g.arc(w / 2, w / 2, r, 0, TAU); g.stroke(); }
  }));
  const P = o => new T.MeshPhysicalMaterial(o);
  return {
    paint: P({ color: 0xf0f0ee, roughness: .42, metalness: 0, clearcoat: .55, clearcoatRoughness: .22, bumpMap: fine, bumpScale: .12 }),
    cast: P({ color: 0x4a4c4f, roughness: .5, metalness: .6, bumpMap: cast, bumpScale: .9 }),
    alu: P({ color: 0xd3d6d8, roughness: .27, metalness: 1, anisotropy: .75, bumpMap: turned, bumpScale: .25 }),
    steel: P({ color: 0x9a9fa4, roughness: .3, metalness: 1 }), dark: P({ color: 0x15171a, roughness: .7, metalness: .3 }),
    rubber: P({ color: 0x1b1d1f, roughness: .82, metalness: 0, sheen: .25 }), turned,
  };
}

const mesh = (g, m, x = 0, y = 0, z = 0) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o; };
// A lathe along +z with rounded corners: pts are [radius, z, corner radius].
function turn(pts, seg = 96) {
  const out = [];
  pts.forEach(([r, z, c = 0], i) => {
    const a = pts[i - 1], b = pts[i + 1];
    if (!c || !a || !b) return out.push(new T.Vector2(r, z));
    const p = new T.Vector2(r, z), u = new T.Vector2(a[0], a[1]).sub(p).setLength(c).add(p), v = new T.Vector2(b[0], b[1]).sub(p).setLength(c).add(p);
    for (let k = 0; k <= 6; k++) { const t = k / 6; out.push(new T.Vector2((1 - t) ** 2 * u.x + 2 * t * (1 - t) * p.x + t * t * v.x, (1 - t) ** 2 * u.y + 2 * t * (1 - t) * p.y + t * t * v.y)); }
  });
  const g = new T.LatheGeometry(out, seg); g.rotateX(Math.PI / 2); return g;
}
function bolts(M, n, R, r, z, off = 0) {
  const g = new T.Group(), head = turn([[0, 0], [r, 0], [r, r * .8, r * .25], [r * .62, r * .8], [r * .55, r * .25], [0, r * .25]].map(p => p), 28), hex = new T.CylinderGeometry(r * .52, r * .52, r * .1, 6).rotateX(Math.PI / 2);
  for (let i = 0; i < n; i++) { const a = off + i / n * TAU, x = Math.cos(a) * R, y = Math.sin(a) * R; g.add(mesh(head, M.steel, x, y, z), mesh(hex, M.dark, x, y, z + r * .3)); }
  return g;
}

function cap(M, r, number) {
  const face = tex(canvas(512, 512, (g, w) => {
    g.fillStyle = '#08090a'; g.fillRect(0, 0, w, w); g.fillStyle = '#fff'; g.font = '450 212px Archivo, system-ui, sans-serif'; g.textAlign = 'center'; g.textBaseline = 'alphabetic';
    const m = g.measureText(number); g.fillText(number, w / 2, w / 2 + (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2);
  })); face.colorSpace = T.SRGBColorSpace;
  const glass = { color: 0x08090a, roughness: .12, metalness: 0, clearcoat: 1, clearcoatRoughness: .04 }, g = new T.Group();
  g.add(mesh(turn([[r, -.08], [r, .06, .045], [r * .9, .06]]), new T.MeshPhysicalMaterial(glass)));
  const disc = mesh(new T.CircleGeometry(r * .93, 96), new T.MeshPhysicalMaterial({ ...glass, color: 0xffffff, map: face, emissiveMap: face, emissive: 0xffffff, emissiveIntensity: .55 }), 0, 0, .06); disc.castShadow = false; g.add(disc);
  const lamp = new T.Mesh(new T.TorusGeometry(r * .84, r * .022, 12, 96), new T.MeshBasicMaterial({ color: 0xff5a14, transparent: true, opacity: 0 })); lamp.position.z = .064; g.add(lamp);
  const dot = new T.Mesh(new T.CircleGeometry(r * .055, 24), new T.MeshBasicMaterial({ color: 0xff5a14 })); dot.position.set(0, r * .66, .066); g.add(dot);
  g.userData.lamp = lamp; return g;
}

function housing(M, r, d, number) {
  const g = new T.Group(), f = d / 2;
  g.add(mesh(turn([[0, -f], [r * .94, -f, .05], [r, -f + .1, .05], [r, f - .1, .05], [r * .95, f, .04], [r * .78, f]]), M.paint), mesh(new T.CircleGeometry(r * .8, 64), M.dark, 0, 0, f - .09));
  g.add(mesh(turn([[r, -.055], [r + .018, -.045, .008], [r + .018, .045, .008], [r, .055]]), M.dark)); // seal
  g.add(mesh(turn([[r * .9, f - .02], [r * .9, f + .05, .018], [r * .72, f + .05, .014], [r * .7, f - .05]]), M.alu)); // clamp ring
  g.add(bolts(M, 8, r * .81, r * .05, f + .045, .39));
  const c = cap(M, r * .69, number); c.position.z = f + .01; g.add(c); g.userData.cap = c; g.userData.z = f + .01;
  return g;
}

function link(M, len, r0, r1) {
  const g = new T.Group(), w0 = r0 * .62, w1 = r1 * .62, s = new T.Shape();
  s.moveTo(0, w0); s.bezierCurveTo(len * .3, w0 * .82, len * .7, w1 * .82, len, w1); s.lineTo(len, -w1); s.bezierCurveTo(len * .7, -w1 * .82, len * .3, -w0 * .82, 0, -w0);
  const pocket = new T.Path(), a = r0 * 1.12, b = len - r1 * 1.12, h = Math.min(w0, w1) * .42, q = .07;
  pocket.moveTo(a + q, h); pocket.lineTo(b - q, h); pocket.quadraticCurveTo(b, h, b, h - q); pocket.lineTo(b, -h + q); pocket.quadraticCurveTo(b, -h, b - q, -h); pocket.lineTo(a + q, -h); pocket.quadraticCurveTo(a, -h, a, -h + q); pocket.lineTo(a, h - q); pocket.quadraticCurveTo(a, h, a + q, h);
  s.holes.push(pocket);
  g.add(mesh(new T.ExtrudeGeometry(s, { depth: .44, bevelEnabled: true, bevelSize: .035, bevelThickness: .035, bevelSegments: 4, curveSegments: 20 }).translate(0, 0, -.22), M.cast));
  g.add(mesh(new T.BoxGeometry(b - a + .1, h * 2 + .1, .2), M.cast)); // web behind the pocket
  for (const x of [a + .1, b - .1]) { const o = bolts(M, 1, 0, .034, .1); o.position.x = x; g.add(o); }
  const hose = new T.CatmullRomCurve3([[r0 * .2, w0 * .9, -.3], [len * .25, w0 * 1.28, -.34], [len * .5, w0 * 1.2, -.3], [len * .78, w1 * 1.3, -.34], [len - r1 * .2, w1 * .9, -.3]].map(p => new T.Vector3(...p)));
  g.add(mesh(new T.TubeGeometry(hose, 48, .052, 14), M.rubber));
  const clip = mesh(new T.TorusGeometry(.066, .016, 12, 28).rotateY(Math.PI / 2), M.steel); clip.position.copy(hose.getPoint(.5)); g.add(clip);
  return g;
}

function gripper(M) {
  const g = new T.Group();
  const along = geo => geo.rotateY(Math.PI / 2);
  g.add(mesh(along(turn([[0, 0], [.2, 0], [.2, .5, .03], [.27, .53, .03], [.27, .66, .03], [0, .66]])), M.paint), mesh(along(turn([[.2, .36], [.215, .37], [.215, .44], [.2, .45]])), M.alu));
  const bar = new T.Shape(); const W = .13, H = .42; bar.moveTo(0, -H); bar.lineTo(W * 2, -H); bar.lineTo(W * 2, H); bar.lineTo(0, H);
  g.add(mesh(new T.ExtrudeGeometry(bar, { depth: .3, bevelEnabled: true, bevelSize: .025, bevelThickness: .025, bevelSegments: 4 }).translate(.68, 0, -.15), M.cast));
  const jaws = [1, -1].map(k => {
    const j = new T.Group(), s = new T.Shape(); s.moveTo(0, .09); s.lineTo(.3, .09); s.lineTo(.84, -.06); s.lineTo(.84, -.14); s.lineTo(.3, -.09); s.lineTo(0, -.09);
    j.add(mesh(new T.ExtrudeGeometry(s, { depth: .17, bevelEnabled: true, bevelSize: .02, bevelThickness: .02, bevelSegments: 4 }).translate(.97, 0, -.085), M.alu), mesh(new T.BoxGeometry(.36, .045, .19), M.rubber, 1.62, -.155, 0), mesh(new T.BoxGeometry(.12, .2, .24), M.steel, 1, 0, 0));
    j.scale.y = k; g.add(j); return j;
  });
  g.userData.jaws = jaws; return g;
}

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
