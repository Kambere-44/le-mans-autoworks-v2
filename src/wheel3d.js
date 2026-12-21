// Interactive 3D wheel assembly for the free 20-point health check.
// Bundled to an IIFE with esbuild so the site also works when opened from disk.
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

function init(root) {
  const canvas = root.querySelector('canvas');
  const stage = root.querySelector('.wheel-stage');
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const dpr = window.devicePixelRatio || 1;
  // phones and low-core machines get a lighter render
  const lowPower = (navigator.hardwareConcurrency || 4) <= 4 || window.matchMedia('(max-width: 760px)').matches;

  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: !lowPower && dpr < 2, alpha: true, powerPreference: 'high-performance' });
  } catch (e) {
    root.classList.add('no-webgl');
    return;
  }
  renderer.setPixelRatio(Math.min(dpr, lowPower ? 1 : 1.5));
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.05;
  renderer.outputColorSpace = THREE.SRGBColorSpace;

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;

  const camera = new THREE.PerspectiveCamera(27, 1, 0.1, 100);
  camera.position.set(3.4, 1.2, 4.6);

  const controls = new OrbitControls(camera, canvas);
  controls.enableZoom = false;
  controls.enablePan = false;
  controls.enableDamping = true;
  controls.dampingFactor = 0.08;
  controls.minPolarAngle = Math.PI * 0.22;
  controls.maxPolarAngle = Math.PI * 0.62;
  controls.autoRotate = !reduce;
  controls.autoRotateSpeed = 0.6;
  controls.target.set(0, 0.15, 0);

  const key = new THREE.DirectionalLight(0xffffff, 2.2);
  key.position.set(4, 5, 3);
  scene.add(key);
  const rim = new THREE.DirectionalLight(0xffd9d9, 1.2);
  rim.position.set(-4, 2, -3);
  scene.add(rim);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x222428, 0.5));

  // ---------- materials
  const rubber = new THREE.MeshStandardMaterial({ color: 0x1a1b1d, roughness: 0.88, metalness: 0.0 });
  const alloy = new THREE.MeshStandardMaterial({ color: 0xc9ccd1, roughness: 0.28, metalness: 1.0 });
  const darkAlloy = new THREE.MeshStandardMaterial({ color: 0x3b3f45, roughness: 0.4, metalness: 0.9 });
  const disc = new THREE.MeshStandardMaterial({ color: 0x8e9196, roughness: 0.45, metalness: 1.0 });
  const caliperRed = new THREE.MeshStandardMaterial({ color: 0xd3121d, roughness: 0.35, metalness: 0.2 });
  const springMat = new THREE.MeshStandardMaterial({ color: 0xd3121d, roughness: 0.4, metalness: 0.5 });
  const strutMat = new THREE.MeshStandardMaterial({ color: 0x2a2d31, roughness: 0.35, metalness: 0.8 });

  const assembly = new THREE.Group();
  scene.add(assembly);
  const spinning = new THREE.Group(); // tyre + rim + disc rotate together
  assembly.add(spinning);

  // ---------- tyre: lathe profile around the axle (Y axis), then turned to face camera
  const R = 1.0, W = 0.62, rimR = 0.66;
  const pts = [];
  const half = W / 2;
  pts.push(new THREE.Vector2(rimR - 0.01, -half + 0.03));
  for (let i = 0; i <= 12; i++) {
    const t = i / 12; // sidewall bulge
    pts.push(new THREE.Vector2(rimR + (R - rimR) * t, -half - Math.sin(t * Math.PI) * 0.05 + t * 0.02));
  }
  for (let i = 0; i <= 10; i++) {
    const t = i / 10; // tread crown
    pts.push(new THREE.Vector2(R + Math.sin(t * Math.PI) * 0.025, -half + 0.04 + t * (W - 0.08)));
  }
  for (let i = 12; i >= 0; i--) {
    const t = i / 12;
    pts.push(new THREE.Vector2(rimR + (R - rimR) * t, half + Math.sin(t * Math.PI) * 0.05 - t * 0.02));
  }
  pts.push(new THREE.Vector2(rimR - 0.01, half - 0.03));
  const tyre = new THREE.Mesh(new THREE.LatheGeometry(pts, 72), rubber);
  tyre.rotation.x = Math.PI / 2;
  spinning.add(tyre);

  // tread blocks
  const blockGeo = new THREE.BoxGeometry(0.07, 0.035, 0.16);
  const blocks = new THREE.InstancedMesh(blockGeo, rubber, 72 * 3);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), s = new THREE.Vector3(1, 1, 1), p = new THREE.Vector3();
  let n = 0;
  for (let row = 0; row < 3; row++) {
    for (let i = 0; i < 72; i++) {
      const a = (i / 72) * Math.PI * 2 + (row % 2 ? Math.PI / 72 : 0);
      const z = (row - 1) * 0.19;
      p.set(Math.cos(a) * (R + 0.03), Math.sin(a) * (R + 0.03), z);
      q.setFromEuler(new THREE.Euler(0, 0, a + Math.PI / 2 + (row === 1 ? 0 : (row === 0 ? 0.35 : -0.35))));
      m.compose(p, q, s);
      blocks.setMatrixAt(n++, m);
    }
  }
  spinning.add(blocks);

  // ---------- rim
  const barrel = new THREE.Mesh(new THREE.CylinderGeometry(rimR, rimR, W - 0.1, 64, 1, true), darkAlloy);
  barrel.rotation.x = Math.PI / 2;
  barrel.material.side = THREE.DoubleSide;
  spinning.add(barrel);
  const lip = new THREE.Mesh(new THREE.TorusGeometry(rimR - 0.005, 0.022, 10, 72), alloy);
  lip.position.z = half - 0.06;
  spinning.add(lip);
  const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.17, 0.19, 0.12, 48), alloy);
  hub.rotation.x = Math.PI / 2;
  hub.position.z = half - 0.12;
  spinning.add(hub);
  const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.09, 0.09, 0.02, 48), caliperRed);
  cap.rotation.x = Math.PI / 2;
  cap.position.z = half - 0.055;
  spinning.add(cap);
  for (let i = 0; i < 5; i++) { // lug nuts
    const a = (i / 5) * Math.PI * 2;
    const nut = new THREE.Mesh(new THREE.CylinderGeometry(0.022, 0.022, 0.05, 6), alloy);
    nut.rotation.x = Math.PI / 2;
    nut.position.set(Math.cos(a) * 0.125, Math.sin(a) * 0.125, half - 0.06);
    spinning.add(nut);
  }
  // twin spokes from an extruded tapered shape
  const spokeShape = new THREE.Shape();
  spokeShape.moveTo(-0.035, 0.16);
  spokeShape.lineTo(0.035, 0.16);
  spokeShape.lineTo(0.06, rimR - 0.02);
  spokeShape.lineTo(-0.02, rimR - 0.02);
  spokeShape.closePath();
  const spokeGeo = new THREE.ExtrudeGeometry(spokeShape, { depth: 0.07, bevelEnabled: true, bevelSize: 0.01, bevelThickness: 0.012, bevelSegments: 2 });
  for (let i = 0; i < 10; i++) {
    const spoke = new THREE.Mesh(spokeGeo, alloy);
    const a = (Math.floor(i / 2) / 5) * Math.PI * 2 + (i % 2 ? 0.16 : -0.16);
    spoke.rotation.z = a;
    spoke.position.z = half - 0.16;
    spinning.add(spoke);
  }

  // ---------- drilled brake disc (extruded ring with holes)
  const discShape = new THREE.Shape();
  discShape.absarc(0, 0, 0.56, 0, Math.PI * 2, false);
  const inner = new THREE.Path();
  inner.absarc(0, 0, 0.24, 0, Math.PI * 2, true);
  discShape.holes.push(inner);
  for (let ring = 0; ring < 3; ring++) {
    const rr = 0.36 + ring * 0.065;
    for (let i = 0; i < 18; i++) {
      const a = (i / 18) * Math.PI * 2 + ring * 0.12;
      const h = new THREE.Path();
      h.absarc(Math.cos(a) * rr, Math.sin(a) * rr, 0.012, 0, Math.PI * 2, true);
      discShape.holes.push(h);
    }
  }
  const brakeDisc = new THREE.Mesh(new THREE.ExtrudeGeometry(discShape, { depth: 0.06, bevelEnabled: false, curveSegments: 20 }), disc);
  brakeDisc.position.z = -0.05;
  spinning.add(brakeDisc);

  // ---------- static parts: caliper, strut, spring
  const fixed = new THREE.Group();
  assembly.add(fixed);
  const calShape = new THREE.Shape();
  calShape.absarc(0, 0, 0.6, Math.PI * 0.12, Math.PI * 0.42, false);
  calShape.absarc(0, 0, 0.42, Math.PI * 0.42, Math.PI * 0.12, true);
  calShape.closePath();
  const caliper = new THREE.Mesh(new THREE.ExtrudeGeometry(calShape, { depth: 0.2, bevelEnabled: true, bevelSize: 0.02, bevelThickness: 0.02, bevelSegments: 3 }), caliperRed);
  caliper.position.z = -0.12;
  fixed.add(caliper);

  const strut = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 1.5, 32), strutMat);
  strut.position.set(0.1, 1.35, -0.42);
  fixed.add(strut);
  class Helix extends THREE.Curve {
    getPoint(t, target = new THREE.Vector3()) {
      const a = t * Math.PI * 2 * 6;
      return target.set(Math.cos(a) * 0.17, t * 1.0 - 0.5, Math.sin(a) * 0.17);
    }
  }
  const spring = new THREE.Mesh(new THREE.TubeGeometry(new Helix(), 160, 0.022, 8, false), springMat);
  spring.position.set(0.1, 1.45, -0.42);
  fixed.add(spring);
  const knuckle = new THREE.Mesh(new THREE.BoxGeometry(0.22, 0.5, 0.14), strutMat);
  knuckle.position.set(0.05, 0.42, -0.36);
  fixed.add(knuckle);

  assembly.position.y = -0.35;
  assembly.rotation.y = -0.35;

  // ---------- ground shadow
  const shadowCanvas = document.createElement('canvas');
  shadowCanvas.width = shadowCanvas.height = 128;
  const sctx = shadowCanvas.getContext('2d');
  const grd = sctx.createRadialGradient(64, 64, 4, 64, 64, 64);
  grd.addColorStop(0, 'rgba(0,0,0,0.55)');
  grd.addColorStop(1, 'rgba(0,0,0,0)');
  sctx.fillStyle = grd;
  sctx.fillRect(0, 0, 128, 128);
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(3, 1.4), new THREE.MeshBasicMaterial({ map: new THREE.CanvasTexture(shadowCanvas), transparent: true, depthWrite: false }));
  shadow.rotation.x = -Math.PI / 2;
  shadow.position.y = -1.37;
  scene.add(shadow);

  // ---------- hotspots (anchored to the fixed or spinning frame)
  const parts = {
    tread: { mesh: [tyre, blocks], anchor: new THREE.Vector3(0.0, R + 0.04, 0.05), frame: fixed },
    pressure: { mesh: [tyre], anchor: new THREE.Vector3(-0.83, -0.45, half - 0.02), frame: fixed },
    brakes: { mesh: [brakeDisc, caliper], anchor: new THREE.Vector3(0.28, 0.42, 0.1), frame: fixed },
    alignment: { mesh: [lip, hub], anchor: new THREE.Vector3(0, -0.1, half), frame: fixed },
    suspension: { mesh: [spring, strut], anchor: new THREE.Vector3(0.1, 1.55, -0.25), frame: fixed },
  };
  const original = new Map(), glow = new Map();
  Object.values(parts).forEach((part) => part.mesh.forEach((mesh) => {
    if (original.has(mesh)) return;
    original.set(mesh, mesh.material);
    const hm = mesh.material.clone();
    hm.emissive = new THREE.Color(0xd3121d);
    hm.emissiveIntensity = 0.55;
    glow.set(mesh, hm);
  }));
  function setActive(id) {
    original.forEach((mat, mesh) => { mesh.material = mat; });
    if (!id || !parts[id]) return;
    parts[id].mesh.forEach((mesh) => { mesh.material = glow.get(mesh); });
  }
  const hotspotEls = [...root.querySelectorAll('[data-hotspot]')];
  const listEls = [...root.querySelectorAll('[data-part]')];
  const detail = root.querySelector('.wheel-detail');
  function activate(id, fromUser) {
    hotspotEls.forEach((el) => el.setAttribute('aria-pressed', String(el.dataset.hotspot === id)));
    listEls.forEach((el) => el.classList.toggle('is-active', el.dataset.part === id));
    setActive(id);
    const src = root.querySelector(`[data-part-info="${id}"]`);
    if (detail && src) detail.innerHTML = src.innerHTML;
    if (fromUser) controls.autoRotate = false;
    requestRender();
  }
  hotspotEls.forEach((el) => el.addEventListener('click', () => activate(el.dataset.hotspot, true)));
  listEls.forEach((el) => el.addEventListener('click', () => activate(el.dataset.part, true)));

  // ---------- sizing / render loop (only while visible)
  function resize() {
    const w = stage.clientWidth, h = stage.clientHeight;
    stageW = w; stageH = h;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.fov = w < 520 ? 29 : 27;
    camera.updateProjectionMatrix();
    requestRender();
  }
  new ResizeObserver(resize).observe(stage);

  let visible = false, raf = 0, last = performance.now(), lastDraw = 0, scrollBoost = 0, lastY = window.scrollY, dragging = false;
  controls.addEventListener('start', () => { dragging = true; });
  controls.addEventListener('end', () => { dragging = false; });
  window.addEventListener('scroll', () => {
    if (!visible) return;
    const dy = Math.abs(window.scrollY - lastY);
    lastY = window.scrollY;
    scrollBoost = Math.min(scrollBoost + dy * 0.002, 3);
  }, { passive: true });

  const v = new THREE.Vector3();
  let stageW = 0, stageH = 0;
  function placeHotspots() {
    const w = stageW, h = stageH;
    hotspotEls.forEach((el) => {
      const part = parts[el.dataset.hotspot];
      if (!part) return;
      v.copy(part.anchor);
      part.frame.localToWorld(v);
      v.project(camera);
      el.style.transform = `translate(${(v.x * 0.5 + 0.5) * w}px, ${(-v.y * 0.5 + 0.5) * h}px)`;
      el.style.opacity = v.z < 1 ? '1' : '0';
    });
  }
  function frame(now) {
    raf = 0;
    const minGap = dragging || scrollBoost > 0.05 ? 0 : 1000 / 30;
    if (now - lastDraw < minGap - 1) { if (visible && !reduce) raf = requestAnimationFrame(frame); return; }
    lastDraw = now;
    const dt = Math.min((now - last) / 1000, 0.05);
    last = now;
    if (!reduce) spinning.rotation.z -= dt * (0.35 + scrollBoost);
    scrollBoost *= 0.92;
    controls.update();
    renderer.render(scene, camera);
    placeHotspots();
    if (visible && !reduce) raf = requestAnimationFrame(frame);
  }
  function requestRender() { if (!raf) raf = requestAnimationFrame(frame); }
  controls.addEventListener('change', requestRender);
  new IntersectionObserver((entries) => {
    visible = entries[0].isIntersecting;
    if (visible) { last = performance.now(); requestRender(); }
  }, { threshold: 0.05 }).observe(root);

  resize();
  renderer.compile(scene, camera);
  root.classList.add('is-ready');
  activate(root.dataset.default || 'brakes', false);
  }

document.querySelectorAll('[data-wheel3d]').forEach((root) => {
  if (!('IntersectionObserver' in window)) { init(root); return; }
  const io = new IntersectionObserver((entries) => {
    if (!entries[0].isIntersecting) return;
    io.disconnect();
    const start = () => init(root);
    if ('requestIdleCallback' in window) requestIdleCallback(start, { timeout: 400 }); else setTimeout(start, 50);
  }, { rootMargin: '600px 0px' });
  io.observe(root);
});
