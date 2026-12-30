import * as THREE from "three";
import type { EN, Frame } from "./frame";

/** p outline (metres from the middle of the tile), g ground height, h wall height, r ridge height (ridge parallel to side 0-1), n building number and type,
    s status and t note for a building added from another source than the map data, f a planned building that does not exist yet,
    d parts of a building made from a recipe, l colours, k name, q what the shape is based on, m a marker that is not a building */
export interface Building { p: EN[]; g: number; h: number; r?: number; n: [number, number] | null; s?: string; t?: string; f?: 1; d?: Parts; l?: Look; k?: string; q?: string; m?: 1 }
/** Colours seen in photos: w walls, e the short ends when they differ, r roof, s stripes [from, to, colour] in metres above the ground. With e, stripes are only on the long sides. */
export interface Look { w: string; e?: string; r: string; s?: [number, number, string][] }
/** Boxes along (u) and across (v) a building from the point o; u is its direction. A box is [colour, u0, u1, v0, v1, z0, z1, times, step, z1 at u1]:
    z counts from the ground height, `times` repeats it upwards, and a last number makes its top slope. Colours 0 and 1 are the walls and the roof. */
export interface Parts { o: EN; u: EN; c: string[]; b: number[][] }
type Road = [kind: number, width: number, line: number[]];
/** One tile as published by a region. Heights are centimetres, each the change from the one before. */
export interface TileData { key: string; heights: number[]; cover: string; buildings: Building[]; roads: Road[]; trees: number[]; /** planned routes: width and line */ plans?: [number, number[]][] }

const WALL: Record<string, number> = { home: 0xe9e2d3, flats: 0xd9c4a8, shed: 0xbfb3a2, work: 0xb9c3cb, public: 0xd8b48c, other: 0xd9d6cf, planned: 0x9cc3df };
const ROOF: Record<string, number> = { home: 0x6b4f45, flats: 0x5d5b5c, shed: 0x6a6460, work: 0x59626a, public: 0x7a5140, other: 0x66615d, planned: 0x6f9dbd };

function category(type: number): string {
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
    // a triangle without area has no direction to light and shows up as a stray dot
    const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2], vx = c[0] - a[0], vy = c[1] - a[1], vz = c[2] - a[2];
    if (Math.hypot(uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx) < 1e-4) return;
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

const hex = (c: string) => parseInt(c.slice(1), 16);
function addParts(t: Tris, { o, u, c, b }: Parts, g: number, id: number) {
  const at = (x: number, y: number, z: number) => [o[0] + x * u[0] + y * u[1], o[1] + x * u[1] - y * u[0], g + z];
  for (const [k, u0, u1, v0, v1, z0, z1, times = 1, step = 0, slope = z1] of b) for (let i = 0; i < times; i++) {
    const d = i * step, color = hex(c[k]), low = [at(u0, v1, z0 + d), at(u1, v1, z0 + d), at(u1, v0, z0 + d), at(u0, v0, z0 + d)], top = [at(u0, v1, z1 + d), at(u1, v1, slope + d), at(u1, v0, slope + d), at(u0, v0, z1 + d)];
    for (let s = 0; s < 4; s++) { const n = (s + 1) % 4; t.quad(low[s], low[n], top[n], top[s], color, id); }
    t.quad(top[0], top[1], top[2], top[3], color, id); t.quad(low[3], low[2], low[1], low[0], color, id);
  }
}

function addBuilding(t: Tris, b: Building, id: number) {
  const kind = b.f ? "planned" : category(b.n?.[1] ?? 0), wall = b.d ? hex(b.d.c[0]) : b.l ? hex(b.l.w) : WALL[kind], roof = b.d ? hex(b.d.c[1]) : b.l ? hex(b.l.r) : ROOF[kind];
  const lo = b.g - 2, hi = b.g + b.h, p = b.p, n = p.length; if (b.d) addParts(t, b.d, b.g, id);
  const edges = p.map((a, i) => { const c = p[(i + 1) % n], x = c[0] - a[0], y = c[1] - a[1], l = Math.hypot(x, y) || 1; return { a, c, l, x: x / l, y: y / l }; }), main = edges.reduce((s, e) => (e.l > s.l ? e : s));
  for (const { a, c, l, x, y } of edges) {
    const across = !!b.l?.e && Math.abs(x * main.x + y * main.y) < 0.7, end = across && l > 5;   // short steps in a long side are not ends
    t.quad([a[0], a[1], lo], [c[0], c[1], lo], [c[0], c[1], hi], [a[0], a[1], hi], end ? hex(b.l!.e!) : wall, id);
    if (b.l?.s && !across && l > 1.5) for (const [z0, z1, color] of b.l.s) {   // just outside the wall
      const at = (s: number, z: number) => [a[0] + x * s + y * 0.06, a[1] + y * s - x * 0.06, b.g + z];
      t.quad(at(0.25, z0), at(l - 0.25, z0), at(l - 0.25, z1), at(0.25, z1), hex(color), id);
    }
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

// Thin, distant triangles can give an undefined colour, shown as black dots against the sky. They get the colour of the fog instead.
function safe<T extends THREE.Material>(m: T): T {
  m.onBeforeCompile = (s) => { s.fragmentShader = s.fragmentShader.replace("#include <fog_fragment>", "#include <fog_fragment>\n#ifdef USE_FOG\n  if (any(isnan(gl_FragColor)) || any(isinf(gl_FragColor))) gl_FragColor = vec4(fogColor, 1.0);\n#endif"); };
  return m;
}
const vertexColors = safe(new THREE.MeshLambertMaterial({ vertexColors: true }));
const roadMats = [0, 1, 2].map((k) => safe(new THREE.MeshLambertMaterial({ vertexColors: true, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2 - k, polygonOffsetUnits: -2 - k })));
/** a planned route shows faintly through what stands on top of it, seen from the air */
export const ghost = safe(new THREE.MeshBasicMaterial({ color: 0x1f7fc4, transparent: true, opacity: 0.45, depthTest: false, depthWrite: false, side: THREE.DoubleSide }));
const crownMat = safe(new THREE.MeshLambertMaterial({ side: THREE.DoubleSide })), trunkMat = safe(new THREE.MeshLambertMaterial({ color: 0x6b5644 }));
const lathe = (p: number[][], sides: number) => new THREE.LatheGeometry(p.map(([x, y]) => new THREE.Vector2(x, y)), sides);
const crown = lathe([[0, 0.12], [0.62, 0.3], [0.9, 0.52], [0.55, 0.82], [0, 1]], 7), farCrown = lathe([[0, 0.05], [0.88, 0.5], [0, 1]], 4);
const trunk = new THREE.CylinderGeometry(0.035, 0.06, 0.3, 6, 1, true).translate(0, 0.13, 0);
const GRASS = new THREE.Color(0x8fa866), FOREST = new THREE.Color(0x5b7345), ROCK = new THREE.Color(0x9a9484);

/** A loaded tile. Meshes use metres from its middle, so numbers sent to the graphics card stay small. */
export class Tile {
  readonly group = new THREE.Group(); readonly buildings: Building[]; readonly trees: number; readonly roads: Road[];
  buildingMesh: THREE.Mesh | null = null;
  private h: Float32Array; private W: number; private near: THREE.Object3D[] = []; private far: THREE.Object3D[] = []; private own: THREE.InstancedMesh[] = [];

  constructor(readonly data: TileData, readonly place: Place, readonly cells: number) {
    const W = (this.W = cells + 3), d = data.heights; if (d.length !== W * W) throw new Error(`${data.key}: wrong terrain size`);
    this.h = new Float32Array(W * W);
    for (let j = 0, first = 0; j < W; j++) { let v = (first += d[j * W]); this.h[j * W] = v / 100; for (let i = 1; i < W; i++) this.h[j * W + i] = (v += d[j * W + i]) / 100; }
    this.buildings = data.buildings; this.roads = data.roads; this.trees = data.trees.length / 3;
    this.group.position.set(place.mid[0], 0, -place.mid[1]);
  }

  /** ground height; x and y are metres from the middle of the tile */
  ground(x: number, y: number): number {
    const { h, W, cells } = this, [u, v] = this.place.uv(x, y), a = THREE.MathUtils.clamp(u * cells + 1, 0, W - 1.001), b = THREE.MathUtils.clamp(v * cells + 1, 0, W - 1.001);
    const i = Math.floor(a), j = Math.floor(b), fx = a - i, fy = b - j, k = j * W + i, p = h[k], q = h[k + W + 1];
    return fx >= fy ? p + fx * (h[k + 1] - p) + fy * (q - h[k + 1]) : p + fy * (h[k + W] - p) + fx * (q - h[k + W]);
  }

  /** builds the meshes in steps, so that a frame is never held up for long */
  *build(shadows: boolean): Generator<void> {
    this.terrain(); yield; yield* this.streets(); yield* this.houses(shadows); yield; this.forest(shadows);
  }

  private terrain() {
    const { h, W, cells, data } = this, M = cells + 1, pos = new Float32Array(M * M * 3), nor = new Float32Array(M * M * 3), col = new Float32Array(M * M * 3), idx = new Uint16Array(cells * cells * 6), c = new THREE.Color(), size = this.place.size / cells;
    for (let j = 0, k = 0, t = 0; j < M; j++) for (let i = 0; i < M; i++, k++) {
      const q = (j + 1) * W + i + 1, [x, y] = this.place.at(i / cells, j / cells), dx = (h[q + 1] - h[q - 1]) / (2 * size), dy = (h[q + W] - h[q - W]) / (2 * size), l = Math.hypot(dx, dy, 1);
      pos.set([x, h[q], -y], k * 3); nor.set([-dx / l, 1 / l, dy / l], k * 3);
      c.copy(GRASS).lerp(FOREST, Number(data.cover[k]) / 9).lerp(ROCK, THREE.MathUtils.smoothstep(Math.hypot(dx, dy), 0.5, 1));
      const s = Math.sin((i % cells) * 12.9898 + (j % cells) * 78.233) * 43758.5453; c.multiplyScalar(0.96 + 0.08 * (s - Math.floor(s))); col.set([c.r, c.g, c.b], k * 3);
      if (i < cells && j < cells) { idx.set([k, k + 1, k + M + 1, k, k + M + 1, k + M], t); t += 6; }
    }
    const g = new THREE.BufferGeometry();
    g.setAttribute("position", new THREE.BufferAttribute(pos, 3)); g.setAttribute("normal", new THREE.BufferAttribute(nor, 3)); g.setAttribute("color", new THREE.BufferAttribute(col, 3)); g.setIndex(new THREE.BufferAttribute(idx, 1));
    const m = new THREE.Mesh(g, vertexColors); m.receiveShadow = true; this.group.add(m);
  }

  private *streets(): Generator<void> {
    const strips = [new Tris(), new Tris(), new Tris()], plans = (this.data.plans ?? []).map(([w, l]): Road => [2, w, l]); let since = performance.now();
    for (const [kind, width, line] of [...this.roads, ...plans]) {
      const pts: THREE.Vector2[] = [], color = [0x6d6f73, 0xb9b2a3, 0x4fa3dc][kind], R = width / 2;
      const on = (e: number, n: number) => [e, n, this.ground(e, n) + [0.05, 0.07, 0.12][kind]];
      for (let k = 0; k + 3 < line.length; k += 2) {
        const a = new THREE.Vector2(line[k], line[k + 1]), b = new THREE.Vector2(line[k + 2], line[k + 3]), n = Math.max(1, Math.ceil(a.distanceTo(b) / 2.5));
        for (let i = 0; i < n; i++) pts.push(a.clone().lerp(b, i / n));
        if (k + 5 > line.length) pts.push(b);
      }
      const cols = Math.max(1, Math.ceil(width / 2)), rows = pts.map((p, i) => {
        const d = pts[Math.min(i + 1, pts.length - 1)].clone().sub(pts[Math.max(i - 1, 0)]).normalize();
        return Array.from({ length: cols + 1 }, (_, k) => { const s = (0.5 - k / cols) * width; return on(p.x - d.y * s, p.y + d.x * s); });
      });
      // round ends close the gaps where roads meet
      if (kind < 2) for (const p of [pts[0], pts[pts.length - 1]]) for (let i = 0; i < 12; i++) {
        const v = (s: number, r: number) => on(p.x + Math.cos((s / 12) * 2 * Math.PI) * r, p.y + Math.sin((s / 12) * 2 * Math.PI) * r);
        strips[kind].tri(v(0, 0), v(i, R / 2), v(i + 1, R / 2), color, -1); strips[kind].quad(v(i, R / 2), v(i, R), v(i + 1, R), v(i + 1, R / 2), color, -1);
      }
      for (let i = 0; i + 1 < rows.length; i++) for (let k = 0; k < cols; k++) strips[kind].quad(rows[i][k + 1], rows[i + 1][k + 1], rows[i + 1][k], rows[i][k], color, -1);
      if (performance.now() - since > 6) { yield; since = performance.now(); }
    }
    for (const [k, t] of strips.entries()) { if (!t.pos.length) continue; const m = new THREE.Mesh(t.geometry(), roadMats[k]); m.receiveShadow = true; this.group.add(m); if (k === 2) this.group.add(new THREE.Mesh(m.geometry, ghost)); yield; }
  }

  private *houses(shadows: boolean): Generator<void> {
    if (!this.buildings.length) return;
    const t = new Tris(); let since = performance.now();
    for (const [i, b] of this.buildings.entries()) { addBuilding(t, b, i); if (performance.now() - since > 6) { yield; since = performance.now(); } }
    const m = new THREE.Mesh(t.geometry(), vertexColors); m.castShadow = shadows; m.receiveShadow = true; m.userData.tile = this; this.buildingMesh = m; this.group.add(m);
  }

  /** one simple tree shape, sized by measured height, and a cheaper one for the distance */
  private forest(shadows: boolean) {
    const T = this.data.trees, n = this.trees; if (!n) return;
    const a = new THREE.InstancedMesh(crown, crownMat, n), b = new THREE.InstancedMesh(trunk, trunkMat, n), f = new THREE.InstancedMesh(farCrown, crownMat, n);
    const mx = new THREE.Matrix4(), q = new THREE.Quaternion(), up = new THREE.Vector3(0, 1, 0), v = new THREE.Vector3(), s = new THREE.Vector3(), c = new THREE.Color();
    for (let k = 0; k < n; k++) {
      const e = T[k * 3] / 10, u = T[k * 3 + 1] / 10, h = T[k * 3 + 2] / 10, w = Math.min(4.2, 0.7 + h * 0.17);
      q.setFromAxisAngle(up, k * 2.4); mx.compose(v.set(e, this.ground(e, u) - 0.1, -u), q, s.set(w, h, w)); a.setMatrixAt(k, mx);
      a.setColorAt(k, c.setHSL(0.26 + 0.03 * Math.sin(k * 7.1), 0.3, 0.3 + 0.05 * Math.sin(k * 3.7)));
    }
    b.instanceMatrix = f.instanceMatrix = a.instanceMatrix; f.instanceColor = a.instanceColor; a.castShadow = shadows;
    this.near = [a, b]; this.far = [f]; this.own = [a, b, f]; this.group.add(a, b, f); this.detail(true);
  }
  detail(near: boolean) { for (const o of this.near) o.visible = near; for (const o of this.far) o.visible = !near; }

  solid(i: number): THREE.BufferGeometry { const t = new Tris(); addBuilding(t, this.buildings[i], i); return t.geometry(); }
  dispose() {
    this.group.removeFromParent(); for (const m of this.own) m.dispose();
    this.group.traverse((o) => { if (o instanceof THREE.Mesh && !(o instanceof THREE.InstancedMesh)) o.geometry.dispose(); });
  }
}

/** Where a tile lies: its middle in the region's frame and its corners around that. */
export class Place {
  readonly mid: EN; readonly size: number; private c: EN[];
  constructor(frame: Frame, readonly x: number, readonly y: number) {
    const c = [[0, 1], [1, 1], [1, 0], [0, 0]].map(([i, j]) => frame.fromTile(x + i, y + j));   // sw, se, ne, nw
    this.mid = [0, 1].map((k) => c.reduce((s, p) => s + p[k], 0) / 4) as EN; this.c = c.map((p) => [p[0] - this.mid[0], p[1] - this.mid[1]]);
    this.size = Math.hypot(this.c[1][0] - this.c[0][0], this.c[1][1] - this.c[0][1]);
  }
  /** u from the west side, v from the south side, 0-1 */
  at(u: number, v: number): EN {
    const [a, b, c, d] = this.c, k = [(1 - u) * (1 - v), u * (1 - v), u * v, (1 - u) * v];
    return [k[0] * a[0] + k[1] * b[0] + k[2] * c[0] + k[3] * d[0], k[0] * a[1] + k[1] * b[1] + k[2] * c[1] + k[3] * d[1]];
  }
  uv(x: number, y: number): EN {
    const [a, b, , d] = this.c, ux = b[0] - a[0], uy = b[1] - a[1], vx = d[0] - a[0], vy = d[1] - a[1], det = ux * vy - vx * uy; let u = 0.5, v = 0.5;
    for (let i = 0; i < 3; i++) { const p = this.at(u, v), dx = x - p[0], dy = y - p[1]; u += (dx * vy - vx * dy) / det; v += (ux * dy - dx * uy) / det; }
    return [u, v];
  }
  /** metres from a point in the region's frame to the tile, 0 inside */
  distance(e: number, n: number): number { const h = this.size / 2; return Math.hypot(Math.max(0, Math.abs(e - this.mid[0]) - h), Math.max(0, Math.abs(n - this.mid[1]) - h)); }
}
