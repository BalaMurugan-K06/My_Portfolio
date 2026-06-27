/* ===================================================================
   Hero 3D — a draggable "skill constellation".
   Each node is a tool from the stack; lines connect nodes that are
   close together, evoking a small dependency graph rather than a
   generic spinning shape.
   =================================================================== */
(function () {
  const canvas = document.getElementById("hero-canvas");
  if (!canvas || typeof THREE === "undefined") return;

  const tooltip = document.getElementById("nodeTooltip");
  const visual = canvas.parentElement;

  let labels = ["Python", "Django", "React", "MySQL", "JWT", "TensorFlow", "OpenCV", "Git"];
  const dataEl = document.getElementById("node-labels");
  if (dataEl) {
    try {
      const parsed = JSON.parse(dataEl.textContent);
      if (Array.isArray(parsed) && parsed.length) labels = parsed;
    } catch (e) {/* fall back to defaults */}
  }
  labels = labels.slice(0, 9);

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 100);
  camera.position.z = 7.2;

  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

  function sizeRenderer() {
    const size = visual.clientWidth;
    renderer.setSize(size, size, false);
    camera.aspect = 1;
    camera.updateProjectionMatrix();
  }
  sizeRenderer();
  window.addEventListener("resize", sizeRenderer);

  // --- Build node positions on a rough sphere (golden-angle spiral) ---
  const group = new THREE.Group();
  scene.add(group);

  const nodeMeshes = [];
  const positions = [];
  const radius = 2.6;
  const n = labels.length;
  const goldenAngle = Math.PI * (3 - Math.sqrt(5));

  for (let i = 0; i < n; i++) {
    const y = 1 - (i / Math.max(n - 1, 1)) * 2;
    const r = Math.sqrt(Math.max(0, 1 - y * y));
    const theta = goldenAngle * i;
    const pos = new THREE.Vector3(Math.cos(theta) * r * radius, y * radius, Math.sin(theta) * r * radius);
    positions.push(pos);
  }

  const accentColor = new THREE.Color(0xffb454);
  const tealColor = new THREE.Color(0x4ddac2);

  const nodeGeo = new THREE.SphereGeometry(0.11, 16, 16);
  positions.forEach((pos, i) => {
    const isHub = i === 0;
    const mat = new THREE.MeshBasicMaterial({ color: isHub ? accentColor : tealColor });
    const mesh = new THREE.Mesh(nodeGeo, mat);
    mesh.position.copy(pos);
    mesh.userData.label = labels[i];
    mesh.userData.baseScale = isHub ? 1.6 : 1;
    mesh.scale.setScalar(mesh.userData.baseScale);
    group.add(mesh);
    nodeMeshes.push(mesh);

    // faint halo ring
    const haloGeo = new THREE.RingGeometry(0.16, 0.19, 24);
    const haloMat = new THREE.MeshBasicMaterial({
      color: isHub ? accentColor : tealColor,
      transparent: true,
      opacity: 0.35,
      side: THREE.DoubleSide,
    });
    const halo = new THREE.Mesh(haloGeo, haloMat);
    halo.position.copy(pos);
    halo.lookAt(camera.position);
    group.add(halo);
  });

  // --- Connect every node to the hub + nearest neighbour for a graph feel ---
  const lineMat = new THREE.LineBasicMaterial({ color: 0x4ddac2, transparent: true, opacity: 0.32 });
  function addLine(a, b) {
    const geo = new THREE.BufferGeometry().setFromPoints([a, b]);
    group.add(new THREE.Line(geo, lineMat));
  }
  for (let i = 1; i < positions.length; i++) {
    addLine(positions[0], positions[i]);
  }
  for (let i = 1; i < positions.length; i++) {
    let nearest = -1, best = Infinity;
    for (let j = 1; j < positions.length; j++) {
      if (i === j) continue;
      const d = positions[i].distanceTo(positions[j]);
      if (d < best) { best = d; nearest = j; }
    }
    if (nearest > -1) addLine(positions[i], positions[nearest]);
  }

  // subtle outer wireframe shell for depth
  const shellGeo = new THREE.IcosahedronGeometry(radius + 0.5, 1);
  const shellMat = new THREE.MeshBasicMaterial({ color: 0x2a3142, wireframe: true, transparent: true, opacity: 0.2 });
  group.add(new THREE.Mesh(shellGeo, shellMat));

  // --- Interaction: drag to rotate, auto-spin when idle ---
  let dragging = false, lastX = 0, lastY = 0;
  let velX = 0.0018, velY = 0.0009;
  let targetVelX = velX, targetVelY = velY;

  function pointerDown(e) {
    dragging = true;
    lastX = e.touches ? e.touches[0].clientX : e.clientX;
    lastY = e.touches ? e.touches[0].clientY : e.clientY;
    targetVelX = 0; targetVelY = 0;
  }
  function pointerMove(e) {
    if (!dragging) { handleHover(e); return; }
    const x = e.touches ? e.touches[0].clientX : e.clientX;
    const y = e.touches ? e.touches[0].clientY : e.clientY;
    const dx = x - lastX, dy = y - lastY;
    group.rotation.y += dx * 0.005;
    group.rotation.x += dy * 0.005;
    lastX = x; lastY = y;
  }
  function pointerUp() {
    dragging = false;
    targetVelX = 0.0018; targetVelY = 0.0009;
  }
  canvas.addEventListener("mousedown", pointerDown);
  canvas.addEventListener("mousemove", pointerMove);
  window.addEventListener("mouseup", pointerUp);
  canvas.addEventListener("touchstart", pointerDown, { passive: true });
  canvas.addEventListener("touchmove", pointerMove, { passive: true });
  canvas.addEventListener("touchend", pointerUp);

  // --- Hover tooltip via raycasting ---
  const raycaster = new THREE.Raycaster();
  const mouse = new THREE.Vector2();
  let hovered = null;

  function handleHover(e) {
    const rect = canvas.getBoundingClientRect();
    mouse.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
    mouse.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
    raycaster.setFromCamera(mouse, camera);
    const hits = raycaster.intersectObjects(nodeMeshes);

    if (hits.length) {
      const mesh = hits[0].object;
      if (hovered !== mesh) {
        if (hovered) hovered.scale.setScalar(hovered.userData.baseScale);
        hovered = mesh;
        mesh.scale.setScalar(mesh.userData.baseScale * 1.5);
      }
      tooltip.textContent = mesh.userData.label;
      tooltip.style.left = (e.clientX - rect.left) + "px";
      tooltip.style.top = (e.clientY - rect.top) + "px";
      tooltip.classList.add("show");
      canvas.style.cursor = "pointer";
    } else if (hovered) {
      hovered.scale.setScalar(hovered.userData.baseScale);
      hovered = null;
      tooltip.classList.remove("show");
      canvas.style.cursor = "grab";
    }
  }
  canvas.addEventListener("mouseleave", () => {
    if (hovered) hovered.scale.setScalar(hovered.userData.baseScale);
    hovered = null;
    tooltip.classList.remove("show");
  });

  // --- Render loop ---
  function animate() {
    requestAnimationFrame(animate);
    velX += (targetVelX - velX) * 0.05;
    velY += (targetVelY - velY) * 0.05;
    if (!dragging) {
      group.rotation.y += velX;
      group.rotation.x += velY * 0.4;
    }
    renderer.render(scene, camera);
  }
  animate();
})();
