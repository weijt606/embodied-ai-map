// Materials, studio light and machine parts shared by arm.js and stills.js.
import * as T from 'three';

const TAU = Math.PI * 2;

export function studio(renderer) {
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

export const canvas = (w, h, draw) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); return c; };
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
export const tex = (c, rep) => { const t = new T.CanvasTexture(c); t.wrapS = t.wrapT = T.RepeatWrapping; if (rep) t.repeat.set(...rep); t.anisotropy = 8; return t; };
const grain = (px, lo, hi) => canvas(256, 256, (g, w, h) => { const d = g.createImageData(w, h); for (let i = 0; i < d.data.length; i += 4) { const v = lo + rnd() * (hi - lo); d.data[i] = d.data[i + 1] = d.data[i + 2] = v; d.data[i + 3] = 255; } g.putImageData(d, 0, 0); if (px > 1) { g.filter = `blur(${px}px)`; g.drawImage(g.canvas, 0, 0); } });

export function materials() {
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

export const mesh = (g, m, x = 0, y = 0, z = 0) => { const o = new T.Mesh(g, m); o.position.set(x, y, z); o.castShadow = o.receiveShadow = true; return o; };
// A lathe along +z with rounded corners: pts are [radius, z, corner radius].
export function turn(pts, seg = 96) {
  const out = [];
  pts.forEach(([r, z, c = 0], i) => {
    const a = pts[i - 1], b = pts[i + 1];
    if (!c || !a || !b) return out.push(new T.Vector2(r, z));
    const p = new T.Vector2(r, z), u = new T.Vector2(a[0], a[1]).sub(p).setLength(c).add(p), v = new T.Vector2(b[0], b[1]).sub(p).setLength(c).add(p);
    for (let k = 0; k <= 6; k++) { const t = k / 6; out.push(new T.Vector2((1 - t) ** 2 * u.x + 2 * t * (1 - t) * p.x + t * t * v.x, (1 - t) ** 2 * u.y + 2 * t * (1 - t) * p.y + t * t * v.y)); }
  });
  const g = new T.LatheGeometry(out, seg); g.rotateX(Math.PI / 2); return g;
}
export function bolts(M, n, R, r, z, off = 0) {
  const g = new T.Group(), head = turn([[0, 0], [r, 0], [r, r * .8, r * .25], [r * .62, r * .8], [r * .55, r * .25], [0, r * .25]].map(p => p), 28), hex = new T.CylinderGeometry(r * .52, r * .52, r * .1, 6).rotateX(Math.PI / 2);
  for (let i = 0; i < n; i++) { const a = off + i / n * TAU, x = Math.cos(a) * R, y = Math.sin(a) * R; g.add(mesh(head, M.steel, x, y, z), mesh(hex, M.dark, x, y, z + r * .3)); }
  return g;
}

export function cap(M, r, number) {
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

export function housing(M, r, d, number) {
  const g = new T.Group(), f = d / 2;
  g.add(mesh(turn([[0, -f], [r * .94, -f, .05], [r, -f + .1, .05], [r, f - .1, .05], [r * .95, f, .04], [r * .78, f]]), M.paint), mesh(new T.CircleGeometry(r * .8, 64), M.dark, 0, 0, f - .09));
  g.add(mesh(turn([[r, -.055], [r + .018, -.045, .008], [r + .018, .045, .008], [r, .055]]), M.dark)); // seal
  g.add(mesh(turn([[r * .9, f - .02], [r * .9, f + .05, .018], [r * .72, f + .05, .014], [r * .7, f - .05]]), M.alu)); // clamp ring
  g.add(bolts(M, 8, r * .81, r * .05, f + .045, .39));
  const c = cap(M, r * .69, number); c.position.z = f + .01; g.add(c); g.userData.cap = c; g.userData.z = f + .01;
  return g;
}

export function link(M, len, r0, r1) {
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

export function gripper(M) {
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
