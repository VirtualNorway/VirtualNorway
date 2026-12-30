import * as THREE from "three";
import { ghost } from "./tile";
import { World, type Region, type Tile } from "./world";

const $ = <T extends HTMLElement>(id: string) => document.getElementById(id) as T;
const canvas = $<HTMLCanvasElement>("view"), touch = matchMedia("(pointer: coarse)").matches, params = new URLSearchParams(location.search);
const EYE = 1.7, WALK = 4, RUN = 12, SKY = 0xbcd3df, RADIUS = Number(params.get("radius")) || (touch ? 1000 : 2000);

/** Place names and positions: Kartverket, Stedsnavn. You start on the nearest road or path, looking towards the place. With `air`, you start flying at that spot: metres up and pitch. */
const PLACES: { name: string; lat: number; lon: number; heading: number; air?: [number, number] }[] = [
  { name: "Røa", lat: 59.94744, lon: 10.64273, heading: 20 },
  { name: "Røa X", lat: 59.94639, lon: 10.64349, heading: 25, air: [55, -28] },
  { name: "Røa church", lat: 59.94915, lon: 10.64329, heading: 0 },
  { name: "Hovseter school", lat: 59.94967, lon: 10.65572, heading: 200 },
  { name: "Setra borettslag", lat: 59.95075, lon: 10.6516, heading: 138, air: [42, -22] },
  { name: "Hovseter T-bane", lat: 59.94634, lon: 10.65502, heading: 330 },
  { name: "Voksen church", lat: 59.957, lon: 10.64936, heading: 0 },
  { name: "Bogstad farm", lat: 59.97159, lon: 10.62745, heading: 0 },
  { name: "Huseby Park (planned)", lat: 59.94605, lon: 10.6561, heading: 32, air: [60, -22] },
  { name: "Røa tunnel (planned)", lat: 59.9457, lon: 10.6385, heading: 30, air: [430, -52] },
];

function buildingName(type: number | undefined): string {
  if (!type) return "Building";
  const two = Math.floor(type / 10), one = Math.floor(type / 100);
  if (type === 412) return "Railway or T-bane station";
  if (type === 612) return "Kindergarten";
  if (two === 61 && type !== 611) return "School";
  if (type === 671) return "Church or chapel";
  if (two === 67) return "Religious building";
  if (two === 65) return "Sports building";
  if (two === 32) return "Shop or shopping centre";
  if (two === 31) return "Office building";
  if (two === 53) return "Restaurant or café";
  if (type === 431) return "Multi-storey car park";
  const names: Record<number, string> = { 11: "Detached house", 12: "Semi-detached house", 13: "Terraced or small apartment house", 14: "Apartment building", 15: "Residential building", 18: "Garage or outbuilding" };
  if (names[two]) return names[two];
  return ["Building", "Home", "Storage or workshop", "Business", "Transport building", "Accommodation", "Cultural building", "Health or care building", "Public building", "Building"][one] ?? "Building";
}

async function start() {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, powerPreference: "high-performance" });
  const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(68, 1, 0.15, 4500);
  camera.rotation.order = "YXZ"; scene.background = new THREE.Color(SKY); scene.fog = new THREE.Fog(SKY, RADIUS * 0.25, RADIUS);
  const sun = new THREE.DirectionalLight(0xfff1dc, 2.6), dir = new THREE.Vector3(-0.55, 0.62, 0.56).normalize();
  scene.add(new THREE.HemisphereLight(0xdcebf5, 0x7c8163, 1.5), sun, sun.target);
  const shadows = !touch && params.get("shadows") !== "0";
  if (shadows) {
    renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
    Object.assign(sun.shadow.camera, { left: -170, right: 170, top: 170, bottom: -170, near: 1, far: 900 }); sun.shadow.bias = -0.0006; sun.shadow.normalBias = 0.3;
  }

  const listed = await fetch("regions.json"); if (!listed.ok) throw new Error("no list of regions");
  const region = ((await listed.json()) as { regions: Region[] }).regions[0];
  const world = await World.open(import.meta.env.VITE_REGION_WORLD || region.world, RADIUS, shadows); scene.add(world.group);

  // state: position east/north, height above ground, heading clockwise from north, pitch
  const me = { e: 0, n: 0, up: EYE, heading: 0, pitch: 0, fly: false }, keys = new Set<string>(), stick = { x: 0, y: 0 };
  const setMode = (fly: boolean) => {
    if (fly && !me.fly) { me.up = Math.max(me.up, 45); me.pitch = Math.min(me.pitch, -0.3); }
    if (!fly && me.fly) me.pitch = 0;
    me.fly = fly; const b = $("mode"); b.textContent = fly ? "Walk" : "Fly"; b.setAttribute("aria-pressed", String(fly)); $("lift").hidden = !fly;
  };
  // Moving far: the tiles around the new place load first, and the view stays where it is until they are ready.
  let trip = 0;
  const travel = async (e: number, n: number, arrive: () => void) => {
    const id = ++trip, busy = $("busy"); busy.textContent = "Loading the map…"; busy.hidden = !started;
    const ok = await world.ready(e, n, 250, (p) => { if (!started) $<HTMLProgressElement>("bar").value = p; });
    if (id !== trip) return; busy.hidden = true; world.target = null;
    if (ok) { arrive(); feet = world.ground(me.e, me.n) ?? feet; } else if (started) { busy.textContent = "This part of the map could not be loaded. Try again."; busy.hidden = false; setTimeout(() => { if (id === trip) busy.hidden = true; }, 5000); }
    else throw new Error("the map could not be loaded");
  };
  let started = false, feet = 0;
  const go = ({ lat, lon, heading, air }: typeof PLACES[number]) => { const [e, n] = world.frame.toLocal(lat, lon); return travel(e, n, () => {
    if (air) { setMode(true); Object.assign(me, { e, n, up: air[0], heading: THREE.MathUtils.degToRad(heading), pitch: THREE.MathUtils.degToRad(air[1]) }); return; }
    const [re, rn] = world.nearestRoad(e, n), [ce, cn] = world.collide(re, rn, 0.6);
    const towards = Math.hypot(e - ce, n - cn) > 12 ? Math.atan2(e - ce, n - cn) : THREE.MathUtils.degToRad(heading);
    Object.assign(me, { e: ce, n: cn, heading: towards, pitch: me.fly ? -0.35 : 0, up: me.fly ? Math.min(me.up, 60) : EYE });
  }); };
  const fromHash = (): Promise<void> | null => {
    const m = /c=([-\d.]+),([-\d.]+),([-\d.]+),([-\d.]+),([-\d.]+)/.exec(location.hash); if (!m) return null;
    const [lon, lat, up, heading, pitch] = m.slice(1).map(Number), [e, n] = world.frame.toLocal(lat, lon);
    if (![lon, lat, up, heading, pitch].every(Number.isFinite) || !world.exists(e, n)) return null;
    return travel(e, n, () => { setMode(up > 3); Object.assign(me, { e, n, up: Math.min(up, 900), heading: THREE.MathUtils.degToRad(heading), pitch: THREE.MathUtils.degToRad(THREE.MathUtils.clamp(pitch, -88, 88)) }); });
  };
  // tiles are built a little per frame, also before the first picture
  const early = setInterval(() => world.update(me.e, me.n, 12), 0);
  const first = fromHash() ?? go(PLACES[0]);
  try { await first; } finally { clearInterval(early); }
  started = true;
  addEventListener("hashchange", () => void fromHash());
  let saved = "";
  setInterval(() => {
    const deg = THREE.MathUtils.radToDeg, [lat, lon] = world.frame.toLatLon(me.e, me.n), h = `#c=${lon.toFixed(6)},${lat.toFixed(6)},${me.up.toFixed(1)},${((deg(me.heading) % 360 + 360) % 360).toFixed(1)},${deg(me.pitch).toFixed(1)}`;
    if (h !== saved) { saved = h; history.replaceState(null, "", h); }
  }, 1000);

  for (const p of PLACES) {
    const b = document.createElement("button"); b.type = "button"; b.textContent = p.name;
    b.onclick = () => { void go(p); canvas.focus(); }; $("places").append(b);
  }
  $("mode").onclick = () => { setMode(!me.fly); canvas.focus(); };
  $("about-open").onclick = () => $<HTMLDialogElement>("about").showModal();

  // keyboard
  const used = new Set(["KeyW", "KeyA", "KeyS", "KeyD", "KeyQ", "KeyE", "ArrowUp", "ArrowDown", "ArrowLeft", "ArrowRight", "ShiftLeft", "ShiftRight"]);
  addEventListener("keydown", (ev) => {
    if (ev.ctrlKey || ev.metaKey || ev.altKey || $<HTMLDialogElement>("about").open) return;
    if (ev.code === "KeyF" && !ev.repeat) setMode(!me.fly);
    if (ev.code === "Escape") select(null, -1);
    if (used.has(ev.code)) { keys.add(ev.code); hideHint(); if (ev.code.startsWith("Arrow")) ev.preventDefault(); }
  });
  addEventListener("keyup", (ev) => keys.delete(ev.code));
  addEventListener("blur", () => keys.clear());
  const hideHint = () => $("hint").classList.add("off");
  setTimeout(hideHint, 15000);
  if (touch) $("hint").textContent = "Use the pad to walk. Drag to look. Tap a building for details.";

  // look by dragging; a press without movement selects
  let drag: { id: number; x: number; y: number; moved: number } | null = null;
  canvas.addEventListener("pointerdown", (ev) => { if (drag) return; canvas.setPointerCapture(ev.pointerId); drag = { id: ev.pointerId, x: ev.clientX, y: ev.clientY, moved: 0 }; });
  canvas.addEventListener("pointermove", (ev) => {
    if (!drag || ev.pointerId !== drag.id) return;
    const dx = ev.clientX - drag.x, dy = ev.clientY - drag.y; drag.x = ev.clientX; drag.y = ev.clientY; drag.moved += Math.abs(dx) + Math.abs(dy);
    if (drag.moved > 5) { const k = touch ? 0.005 : 0.0035; me.heading -= dx * k; me.pitch = THREE.MathUtils.clamp(me.pitch + dy * k, -1.5, 1.5); }
  });
  canvas.addEventListener("pointerup", (ev) => { if (drag?.id === ev.pointerId) { if (drag.moved <= 5) pick(ev.clientX, ev.clientY); drag = null; } });
  canvas.addEventListener("pointercancel", () => { drag = null; });
  canvas.addEventListener("wheel", (ev) => { ev.preventDefault(); if (me.fly) me.up = THREE.MathUtils.clamp(me.up * Math.exp(ev.deltaY * 0.0012), 2, 900); }, { passive: false });

  // touch pad and lift buttons
  const pad = $("stick"), knob = pad.firstElementChild as HTMLElement; let padId = -1;
  const padMove = (ev: PointerEvent) => {
    const r = pad.getBoundingClientRect(); let x = (ev.clientX - r.left - r.width / 2) / 45, y = (ev.clientY - r.top - r.height / 2) / 45; const l = Math.max(1, Math.hypot(x, y));
    stick.x = x /= l; stick.y = y /= l; knob.style.transform = `translate(${x * 33}px,${y * 33}px)`;
  };
  pad.addEventListener("pointerdown", (ev) => { padId = ev.pointerId; pad.setPointerCapture(padId); padMove(ev); hideHint(); });
  pad.addEventListener("pointermove", (ev) => { if (ev.pointerId === padId) padMove(ev); });
  for (const t of ["pointerup", "pointercancel"]) pad.addEventListener(t, () => { padId = -1; stick.x = stick.y = 0; knob.style.transform = ""; });
  for (const b of $("lift").querySelectorAll("button")) {
    const k = b.dataset.k === "up" ? "KeyE" : "KeyQ"; b.addEventListener("pointerdown", () => keys.add(k));
    for (const t of ["pointerup", "pointercancel", "pointerleave"]) b.addEventListener(t, () => keys.delete(k));
  }

  // selection
  const ray = new THREE.Raycaster(), mark = new THREE.Mesh(undefined, new THREE.MeshLambertMaterial({ color: 0xffb347, emissive: 0x7a3d00, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3 }));
  mark.visible = false; scene.add(mark);
  function pick(x: number, y: number) {
    ray.setFromCamera(new THREE.Vector2((x / innerWidth) * 2 - 1, 1 - (y / innerHeight) * 2), camera);
    const hit = ray.intersectObjects(world.buildingMeshes, false)[0];
    if (hit?.face) select(hit.object.userData.tile as Tile, (hit.object as THREE.Mesh).geometry.getAttribute("bid").getX(hit.face.a)); else select(null, -1);
  }
  let marked: Tile | null = null; world.onUnload = (t) => { if (t === marked) select(null, -1); };
  function select(tile: Tile | null, i: number) {
    const panel = $("panel"); marked = tile; mark.visible = !!tile; panel.hidden = !tile; panel.replaceChildren(); if (!tile) return;
    const b = tile.buildings[i]; mark.geometry?.dispose(); mark.geometry = tile.solid(i); mark.position.copy(tile.group.position);
    const add = (tag: string, text: string, to: HTMLElement = panel) => { const el = document.createElement(tag); el.textContent = text; to.append(el); return el; };
    const x = add("button", "×"); x.className = "x"; x.setAttribute("aria-label", "Close"); x.onclick = () => select(null, -1);
    add("h2", b.k ?? buildingName(b.n?.[1])); const dl = add("dl", "");
    const row = (k: string, v: string) => { add("dt", k, dl); add("dd", v, dl); };
    if (b.s) row("Status", b.s);
    if (!b.m) row("Height", `about ${(b.r ?? b.h).toFixed(1)} m`), row("Roof", b.r === undefined ? "drawn flat" : "pitched, estimated");
    if (!b.m) row("Building no.", b.f ? "none yet" : b.n ? String(b.n[0]) : "not matched"); row("Quality", b.q ?? (b.f ? "Plain volume from the zoning plan" : b.d ? "Simplified model, measured size" : b.s ? "Plain volume from approved plans" : b.t ? "Plain volume from measured heights" : b.l ? "Generated volume, colours from photos" : "Generated volume"));
    add("p", b.t ?? "Type and number come from Kartverket's register. The outline is detected from images and the height is calculated. " + (b.l ? "The colours are simplified from drone photos, used with the photographer's permission." : "Nobody has checked this building yet."));
    const p = add("p", ""), a = add("a", `${region.name}'s buildings on GitHub`, p) as HTMLAnchorElement; if (region.repository.startsWith("https://github.com/")) a.href = region.repository;
  }

  const resize = () => { renderer.setPixelRatio(Math.min(devicePixelRatio, touch ? 1.5 : 2)); renderer.setSize(innerWidth, innerHeight, false); camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); };
  addEventListener("resize", resize); resize();

  let last = performance.now(); const frames: number[] = [];
  const on = (...k: string[]) => (k.some((c) => keys.has(c)) ? 1 : 0);
  renderer.setAnimationLoop((now) => {
    const dt = Math.min((now - last) / 1000, 0.1); frames.push(now - last); if (frames.length > 240) frames.shift(); last = now;
    me.heading += (on("ArrowRight") - on("ArrowLeft")) * 1.6 * dt;
    let f = on("KeyW", "ArrowUp") - on("KeyS", "ArrowDown") - stick.y, r = on("KeyD") - on("KeyA") + stick.x; const l = Math.max(1, Math.hypot(f, r)); f /= l; r /= l;
    const fast = on("ShiftLeft", "ShiftRight"), speed = me.fly ? Math.max(18, me.up * 0.7) * (fast ? 3 : 1) : fast ? RUN : WALK;
    const sin = Math.sin(me.heading), cos = Math.cos(me.heading), before = world.ground(me.e, me.n) ?? feet;
    // small steps, so that running never passes through a wall
    const dist = speed * dt, steps = me.fly ? 1 : Math.max(1, Math.ceil(dist / 0.4));
    for (let i = 0; i < steps && (f || r); i++) {
      const was: [number, number] = [me.e, me.n];
      // stop at the edge of the map, and on foot also where the ground has not loaded yet; slide along it when possible
      const de = ((sin * f + cos * r) * dist) / steps, dn = ((cos * f - sin * r) * dist) / steps, open = (e: number, n: number) => (me.fly ? world.exists(e, n) : world.tileAt(e, n) !== null);
      if (open(me.e + de, me.n + dn)) { me.e += de; me.n += dn; } else if (open(me.e + de, me.n)) me.e += de; else if (open(me.e, me.n + dn)) me.n += dn; else break;
      // between buildings that touch, being pushed out of one can mean into the next: stay put instead
      if (!me.fly) { const next = world.collide(me.e, me.n, 0.45); [me.e, me.n] = world.inside(...next) && !world.inside(...was) ? was : next; }
    }
    world.update(me.e, me.n);
    const g = world.ground(me.e, me.n) ?? before;
    if (me.fly) { me.up = THREE.MathUtils.clamp(me.up + before - g + (on("KeyE") - on("KeyQ")) * speed * 0.6 * dt, 2, 900); feet = g; }
    else { me.up += (EYE - me.up) * Math.min(1, dt * 6); feet += (g - feet) * Math.min(1, dt * 14); if (Math.abs(g - feet) > 3) feet = g; }
    camera.position.set(me.e, feet + me.up, -me.n); camera.rotation.set(me.pitch, -me.heading, 0);
    if (shadows) {
      const ahead = me.fly ? Math.min(140, me.up) : 60, q = 5; sun.target.position.set(Math.round((me.e + sin * ahead) / q) * q, g, -Math.round((me.n + cos * ahead) / q) * q);
      sun.position.copy(sun.target.position).addScaledVector(dir, 450);
    } else sun.position.copy(dir).multiplyScalar(100);
    ghost.visible = me.fly; renderer.render(scene, camera);
  });

  $("loading").remove(); canvas.focus();
  Object.assign(window, { demo: { me, world, renderer, stats: () => { const s = [...frames].sort((a, b) => a - b); return { medianMs: s[s.length >> 1], p95Ms: s[Math.floor(s.length * 0.95)], calls: renderer.info.render.calls, triangles: renderer.info.render.triangles, tiles: world.tiles.length, ofTiles: world.total, geometries: renderer.info.memory.geometries, buildings: world.tiles.reduce((s, t) => s + t.buildings.length, 0) }; } } });
}

start().catch((err) => {
  console.error(err); const l = $("loading"); l.classList.add("error");
  l.firstElementChild!.textContent = `The demo could not start (${err instanceof Error ? err.message : "unknown error"}). It needs a browser with WebGL 2. Try reloading the page.`;
});
