import * as THREE from "three";

export interface Meta { origin: [number, number]; half: number; step: number; base: number; mLat: number; mLon: number; retrieved: string }
/** p outline (east, north), g ground, h wall height, r ridge height (ridge parallel to side 0-1), n building number and type */
export interface Building { p: [number, number][]; g: number; h: number; r?: number; n: [number, number] | null }
type Road = [kind: number, width: number, line: number[]];

export interface World {
  meta: Meta; buildings: Building[]; group: THREE.Group; buildingMeshes: THREE.Mesh[]; trees: number;
  ground(e: number, n: number): number;
  collide(e: number, n: number, radius: number): [number, number];
  inside(e: number, n: number): boolean;
  solid(i: number): THREE.BufferGeometry;
  /** nearest point on a road or path with open space around it, a little away from the given point */
  nearestRoad(e: number, n: number): [number, number];
}

const WALL: Record<string, number> = { home: 0xe9e2d3, flats: 0xd9c4a8, shed: 0xbfb3a2, work: 0xb9c3cb, public: 0xd8b48c, other: 0xd9d6cf };
const ROOF: Record<string, number> = { home: 0x6b4f45, flats: 0x5d5b5c, shed: 0x6a6460, work: 0x59626a, public: 0x7a5140, other: 0x66615d };

export function category(type: number): string {
  const two = Math.floor(type / 10), one = Math.floor(type / 100);
  if (two === 18) return "shed";
  if (two === 14 || two === 15) return "flats";
  if (one === 1) return "home";
  if (one >= 2 && one <= 5) return "work";
  if (one === 6 || one === 7) return "public";
  return "other";
}

class Tris {
  pos: number[] = []; col: number[] = []; id: number[] = [];
  private c = new THREE.Color();
  tri(a: number[], b: number[], c: number[], color: number, id: number) {
    this.c.set(color);
    for (const v of [a, b, c]) { this.pos.push(v[0], v[2], -v[1]); this.col.push(this.c.r, this.c.g, this.c.b); this.id.push(id); }
  }
  quad(a: number[], b: number[], c: number[], d: number[], color: number, id: number) { this.tri(a, b, c, color, id); this.tri(a, c, d, color, id); }
  geometry() {
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(this.pos, 3));
    g.setAttribute("color", new THREE.Float32BufferAttribute(this.col, 3));
    g.setAttribute("bid", new THREE.Float32BufferAttribute(this.id, 1));
    g.computeVertexNormals();
    return g;
  }
}

function addBuilding(t: Tris, b: Building, id: number) {
  const kind = category(b.n?.[1] ?? 0), wall = WALL[kind], roof = ROOF[kind];
  const lo = b.g - 2, hi = b.g + b.h, p = b.p, n = p.length;
  for (let i = 0; i < n; i++) {
    const a = p[i], c = p[(i + 1) % n];
    t.quad([a[0], a[1], lo], [c[0], c[1], lo], [c[0], c[1], hi], [a[0], a[1], hi], wall, id);
  }
  if (b.r !== undefined) {
    const top = b.g + b.r, mid = (a: number[], c: number[]) => [(a[0] + c[0]) / 2, (a[1] + c[1]) / 2, top];
    const m1 = mid(p[1], p[2]), m0 = mid(p[3], p[0]);
    t.tri([...p[1], hi], [...p[2], hi], m1, wall, id);
    t.tri([...p[3], hi], [...p[0], hi], m0, wall, id);
    // roof with a small overhang, continuing its own slope
    const over = 0.4, L = Math.hypot(m1[0] - m0[0], m1[1] - m0[1]) || 1, u = [(m1[0] - m0[0]) / L, (m1[1] - m0[1]) / L];
    const eave = (q: number[], m: number[], s: number) => { const k = over / (Math.hypot(q[0] - m[0], q[1] - m[1]) || 1); return [q[0] + (q[0] - m[0]) * k + u[0] * s * over, q[1] + (q[1] - m[1]) * k + u[1] * s * over, hi - (top - hi) * k + 0.05]; };
    const r1 = [m1[0] + u[0] * over, m1[1] + u[1] * over, top + 0.05], r0 = [m0[0] - u[0] * over, m0[1] - u[1] * over, top + 0.05];
    const e0 = eave(p[0], m0, -1), e1 = eave(p[1], m1, 1), e2 = eave(p[2], m1, 1), e3 = eave(p[3], m0, -1);
    t.quad(e0, e1, r1, r0, roof, id); t.quad(e2, e3, r0, r1, roof, id);
    t.quad(r0, r1, e1, e0, roof, id); t.quad(r1, r0, e3, e2, roof, id);   // underside
  } else {
    for (const f of THREE.ShapeUtils.triangulateShape(p.map((q) => new THREE.Vector2(q[0], q[1])), []))
      t.tri([...p[f[0]], hi], [...p[f[1]], hi], [...p[f[2]], hi], roof, id);
  }
}

/** A region published by a municipality's repository. Only data is read from it, never code. */
export interface Region { id: string; name: string; repository: string; data: string }

async function load(name: string, base: string): Promise<Response> {
  const r = await fetch(base + name);
  if (!r.ok) throw new Error(`${name}: ${r.status}`);
  return r;
}

export async function loadWorld(base: string, progress: (part: number) => void): Promise<World> {
  let done = 0; const step = <T,>(v: T) => { progress(++done / 5); return v; };
  const [meta, heights, buildings, roads, treeData] = await Promise.all([
    load("meta.json", base).then((r) => r.json() as Promise<Meta>).then(step),
    load("terrain.bin", base).then((r) => r.arrayBuffer()).then((b) => step(new Uint16Array(b))),
    load("buildings.json", base).then((r) => r.json() as Promise<Building[]>).then(step),
    load("roads.json", base).then((r) => r.json() as Promise<Road[]>).then(step),
    load("trees.bin", base).then((r) => r.arrayBuffer()).then((b) => step(new Int16Array(b))),
  ]);
  const { half, step: cell } = meta, N = (2 * half) / cell + 1, group = new THREE.Group();
  if (heights.length !== N * N) throw new Error("terrain size");
  const at = (i: number, j: number) => heights[j * N + i] / 100;
  const ground = (e: number, n: number) => {
    const x = THREE.MathUtils.clamp((e + half) / cell, 0, N - 1.001), y = THREE.MathUtils.clamp((n + half) / cell, 0, N - 1.001);
    const i = Math.floor(x), j = Math.floor(y), fx = x - i, fy = y - j, a = at(i, j), d = at(i + 1, j + 1);
    if (fx >= fy) { const b = at(i + 1, j); return a + fx * (b - a) + fy * (d - b); }
    const c = at(i, j + 1); return a + fy * (c - a) + fx * (d - c);
  };

  // trees first: ground under trees is drawn darker
  const shade = new Float32Array(N * N), T = treeData.length / 3;
  for (let k = 0; k < T; k++) {
    const i = Math.round((treeData[k * 3] / 10 + half) / cell), j = Math.round((treeData[k * 3 + 1] / 10 + half) / cell);
    if (i >= 0 && j >= 0 && i < N && j < N) shade[j * N + i] += treeData[k * 3 + 2] / 150;
  }

  // terrain in tiles so that what is behind the camera is not drawn
  const TILE = 50, ground_mat = new THREE.MeshLambertMaterial({ vertexColors: true });
  const grass = new THREE.Color(0x8fa866), forest = new THREE.Color(0x5b7345), rock = new THREE.Color(0x9a9484), c = new THREE.Color();
  for (let tj = 0; tj < N - 1; tj += TILE) for (let ti = 0; ti < N - 1; ti += TILE) {
    const w = Math.min(TILE, N - 1 - ti) + 1, h = Math.min(TILE, N - 1 - tj) + 1, pos: number[] = [], col: number[] = [], nor: number[] = [], idx: number[] = [];
    for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
      const I = ti + i, J = tj + j; pos.push(I * cell - half, at(I, J), half - J * cell);
      const dx = (at(Math.min(I + 1, N - 1), J) - at(Math.max(I - 1, 0), J)) / (2 * cell), dy = (at(I, Math.min(J + 1, N - 1)) - at(I, Math.max(J - 1, 0))) / (2 * cell);
      const l = Math.hypot(dx, dy, 1); nor.push(-dx / l, 1 / l, dy / l);
      let s = 0; for (let q = -1; q <= 1; q++) for (let p = -1; p <= 1; p++) s += shade[THREE.MathUtils.clamp(J + q, 0, N - 1) * N + THREE.MathUtils.clamp(I + p, 0, N - 1)];
      c.copy(grass).lerp(forest, Math.min(1, s / 4)).lerp(rock, THREE.MathUtils.smoothstep(Math.hypot(dx, dy), 0.5, 1));
      c.multiplyScalar(0.96 + 0.08 * ((Math.sin(I * 12.9898 + J * 78.233) * 43758.5453) % 1 + 1) / 2); col.push(c.r, c.g, c.b);
      if (i < w - 1 && j < h - 1) { const a = j * w + i, b = a + 1, e = a + w, d = e + 1; idx.push(a, b, d, a, d, e); }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute("normal", new THREE.Float32BufferAttribute(nor, 3));
    g.setAttribute("color", new THREE.Float32BufferAttribute(col, 3)); g.setIndex(idx);
    const m = new THREE.Mesh(g, ground_mat); m.receiveShadow = true; group.add(m);
  }

  // roads, laid on the terrain
  const strips = [new Tris(), new Tris()];
  for (const [kind, width, line] of roads) {
    const pts: THREE.Vector2[] = [];
    for (let k = 0; k + 3 < line.length; k += 2) {
      const a = new THREE.Vector2(line[k], line[k + 1]), b = new THREE.Vector2(line[k + 2], line[k + 3]), n = Math.max(1, Math.ceil(a.distanceTo(b) / 2.5));
      for (let i = 0; i < n; i++) pts.push(a.clone().lerp(b, i / n));
      if (k + 5 > line.length) pts.push(b);
    }
    const cols = Math.max(1, Math.ceil(width / 2)), rows = pts.map((p, i) => {
      const d = pts[Math.min(i + 1, pts.length - 1)].clone().sub(pts[Math.max(i - 1, 0)]).normalize();
      return Array.from({ length: cols + 1 }, (_, k) => { const s = (0.5 - k / cols) * width, e = p.x - d.y * s, n = p.y + d.x * s; return [e, n, ground(e, n) + (kind ? 0.07 : 0.05)]; });
    });
    // round ends close the gaps where roads meet
    const lift = kind ? 0.07 : 0.05, color = kind ? 0xb9b2a3 : 0x6d6f73, R = width / 2;
    for (const p of [pts[0], pts[pts.length - 1]]) for (let i = 0; i < 12; i++) {
      const v = (s: number, r: number) => { const e = p.x + Math.cos((s / 12) * 2 * Math.PI) * r, n = p.y + Math.sin((s / 12) * 2 * Math.PI) * r; return [e, n, ground(e, n) + lift]; };
      strips[kind].tri(v(0, 0), v(i, R / 2), v(i + 1, R / 2), color, -1); strips[kind].quad(v(i, R / 2), v(i, R), v(i + 1, R), v(i + 1, R / 2), color, -1);
    }
    for (let i = 0; i + 1 < rows.length; i++) for (let k = 0; k < cols; k++) strips[kind].quad(rows[i][k + 1], rows[i + 1][k + 1], rows[i + 1][k], rows[i][k], kind ? 0xb9b2a3 : 0x6d6f73, -1);
  }
  strips.forEach((t, k) => {
    const m = new THREE.Mesh(t.geometry(), new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2 - k, polygonOffsetUnits: -2 - k }));
    m.receiveShadow = true; group.add(m);
  });

  // buildings, merged per 500 m
  const tiles = new Map<string, Tris>(), grid = new Map<string, number[]>(), G = 25;
  buildings.forEach((b, id) => {
    const key = `${Math.floor(b.p[0][0] / 500)},${Math.floor(b.p[0][1] / 500)}`;
    if (!tiles.has(key)) tiles.set(key, new Tris());
    addBuilding(tiles.get(key)!, b, id);
    const es = b.p.map((q) => q[0]), ns = b.p.map((q) => q[1]);
    for (let x = Math.floor((Math.min(...es) - 1) / G); x <= Math.floor((Math.max(...es) + 1) / G); x++)
      for (let y = Math.floor((Math.min(...ns) - 1) / G); y <= Math.floor((Math.max(...ns) + 1) / G); y++) { const k = `${x},${y}`; grid.set(k, [...(grid.get(k) ?? []), id]); }
  });
  const buildingMat = new THREE.MeshLambertMaterial({ vertexColors: true });
  const buildingMeshes = [...tiles.values()].map((t) => { const m = new THREE.Mesh(t.geometry(), buildingMat); m.castShadow = m.receiveShadow = true; group.add(m); return m; });

  // trees: one simple shape, sized by measured height
  const crown = new THREE.LatheGeometry([[0, 0.12], [0.62, 0.3], [0.9, 0.52], [0.55, 0.82], [0, 1]].map(([x, y]) => new THREE.Vector2(x, y)), 7);
  const trunk = new THREE.CylinderGeometry(0.035, 0.06, 0.3, 6, 1, true).translate(0, 0.13, 0);
  const crownMat = new THREE.MeshLambertMaterial({ side: THREE.DoubleSide }), trunkMat = new THREE.MeshLambertMaterial({ color: 0x6b5644 });
  const cells = new Map<string, number[]>();
  for (let k = 0; k < T; k++) { const key = `${Math.floor(treeData[k * 3] / 2500)},${Math.floor(treeData[k * 3 + 1] / 2500)}`; const l = cells.get(key); if (l) l.push(k); else cells.set(key, [k]); }
  const mx = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), v = new THREE.Vector3(), s = new THREE.Vector3();
  for (const list of cells.values()) {
    const a = new THREE.InstancedMesh(crown, crownMat, list.length), b = new THREE.InstancedMesh(trunk, trunkMat, list.length);
    list.forEach((k, i) => {
      const e = treeData[k * 3] / 10, n = treeData[k * 3 + 1] / 10, h = treeData[k * 3 + 2] / 10, w = Math.min(4.2, 0.7 + h * 0.17);
      q.setFromAxisAngle(up, k * 2.4); mx.compose(v.set(e, ground(e, n) - 0.1, -n), q, s.set(w, h, w)); a.setMatrixAt(i, mx); b.setMatrixAt(i, mx);
      a.setColorAt(i, c.setHSL(0.26 + 0.03 * Math.sin(k * 7.1), 0.3, 0.3 + 0.05 * Math.sin(k * 3.7)));
    });
    a.castShadow = true; group.add(a, b);
  }

  const collide = (e: number, n: number, radius: number): [number, number] => {
    for (let pass = 0; pass < 3; pass++) {
      let moved = false;
      for (const id of grid.get(`${Math.floor(e / G)},${Math.floor(n / G)}`) ?? []) {
        const p = buildings[id].p; let inside = false, best = Infinity, be = 0, bn = 0, ne = 0, nn = 0;
        for (let i = 0; i < p.length; i++) {
          const [ax, ay] = p[i], [bx, by] = p[(i + 1) % p.length], dx = bx - ax, dy = by - ay, L2 = dx * dx + dy * dy || 1;
          if (ay > n !== by > n && e < (dx * (n - ay)) / dy + ax) inside = !inside;
          const t = THREE.MathUtils.clamp(((e - ax) * dx + (n - ay) * dy) / L2, 0, 1), qx = ax + t * dx, qy = ay + t * dy, d = Math.hypot(e - qx, n - qy);
          if (d < best) { best = d; be = qx; bn = qy; const L = Math.sqrt(L2); ne = dy / L; nn = -dx / L; }
        }
        if (inside || best < radius) {
          if (!inside && best > 1e-3) { ne = (e - be) / best; nn = (n - bn) / best; }
          e = be + ne * (radius + 0.01); n = bn + nn * (radius + 0.01); moved = true;
        }
      }
      if (!moved) break;
    }
    return [e, n];
  };
  const inside = (e: number, n: number) => (grid.get(`${Math.floor(e / G)},${Math.floor(n / G)}`) ?? []).some((id) => {
    const p = buildings[id].p; let r = false;
    for (let i = 0; i < p.length; i++) { const [ax, ay] = p[i], [bx, by] = p[(i + 1) % p.length]; if (ay > n !== by > n && e < ((bx - ax) * (n - ay)) / (by - ay) + ax) r = !r; }
    return r;
  });
  const nearestRoad = (e: number, n: number): [number, number] => {
    let best = Infinity, at: [number, number] = [e, n];
    for (const [, , l] of roads) for (let k = 0; k < l.length; k += 2) {
      const d = Math.hypot(l[k] - e, l[k + 1] - n); if (d < 25 || d >= best) continue;
      const [ce, cn] = collide(l[k], l[k + 1], 9); if (ce === l[k] && cn === l[k + 1]) { best = d; at = [l[k], l[k + 1]]; }
    }
    return at;
  };
  const solid = (i: number) => { const t = new Tris(); addBuilding(t, buildings[i], i); return t.geometry(); };
  return { meta, buildings, group, buildingMeshes, trees: T, ground, collide, inside, solid, nearestRoad };
}
