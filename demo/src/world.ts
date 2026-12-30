import * as THREE from "three";
import { Frame, type EN } from "./frame";
import { Place, Tile, type Building, type TileData } from "./tile";

/** A region published by a municipality's repository. Only data is read from it, never code. */
export interface Region { id: string; name: string; repository: string; world: string }
interface Manifest { format: string; region: { origin: { lon: number; lat: number } }; zoom: number; cells: number; tiles: { key: string; url: string; bytes: number; buildings: number }[] }
interface Entry { key: string; url: string; place: Place; state: "away" | "loading" | "building" | "here" | "failed"; retry: number; tile: Tile | null; work: Generator<void> | null; waiting: ((ok: boolean) => void)[] }
/** A building outline in the region's frame, for walking into walls */
interface Wall { p: EN[]; tile: Tile }

const G = 25;   // collision grid, metres

export class World {
  readonly group = new THREE.Group(); readonly frame: Frame;
  private entries = new Map<string, Entry>(); private grid = new Map<string, Wall[]>(); private loading = 0;
  /** where the viewer is about to be: tiles around it are kept as well */
  target: EN | null = null;
  onUnload: (tile: Tile) => void = () => {};

  static async open(url: string, radius: number, shadows: boolean): Promise<World> {
    // always ask for the newest list of tiles; the tiles themselves have a new name for each version
    const r = await fetch(url, { cache: "no-cache" }); if (!r.ok) throw new Error(`list of tiles: ${r.status}`);
    const m = (await r.json()) as Manifest; if (m.format !== "vn-demo-tiles-1") throw new Error("the map data has an unknown format");
    return new World(m, new URL(url, location.href), radius, shadows);
  }
  /** radius: how far away tiles are loaded, metres */
  private constructor(private manifest: Manifest, base: URL, readonly radius: number, private shadows: boolean) {
    this.frame = new Frame(manifest.region.origin.lon, manifest.region.origin.lat, manifest.zoom);
    for (const t of manifest.tiles) {
      const [, x, y] = t.key.split("/").map(Number), url = new URL(t.url, base); if (url.origin !== base.origin) continue;
      this.entries.set(`${x}/${y}`, { key: t.key, url: url.href, place: new Place(this.frame, x, y), state: "away", retry: 0, tile: null, work: null, waiting: [] });
    }
  }

  private entry(e: number, n: number): Entry | undefined { const [x, y] = this.frame.toTile(...this.frame.toLatLon(e, n)); return this.entries.get(`${Math.floor(x)}/${Math.floor(y)}`); }
  /** is there map data here, loaded or not */
  exists(e: number, n: number): boolean { return !!this.entry(e, n); }
  tileAt(e: number, n: number): Tile | null { return this.entry(e, n)?.tile ?? null; }
  /** ground height, or null where no tile is loaded */
  ground(e: number, n: number): number | null { const x = this.entry(e, n); return x?.tile ? x.tile.ground(e - x.place.mid[0], n - x.place.mid[1]) : null; }
  get tiles(): Tile[] { return [...this.entries.values()].flatMap((x) => (x.tile ? [x.tile] : [])); }
  get buildingMeshes(): THREE.Mesh[] { return this.tiles.flatMap((t) => (t.buildingMesh ? [t.buildingMesh] : [])); }
  get total(): number { return this.manifest.tiles.length; }

  /** call once per frame: starts and ends tiles around the viewer, and spends a few milliseconds on building them */
  update(e: number, n: number, budget = 5) {
    const near = [...this.entries.values()].map((x) => ({ x, d: Math.min(x.place.distance(e, n), this.target ? x.place.distance(...this.target) : Infinity) })).sort((a, b) => a.d - b.d), now = performance.now();
    for (const { x, d } of near) {
      if (x.state === "here") { if (d > this.radius + 300) this.unload(x); else x.tile!.detail(d < 350); }
      else if (d < this.radius && this.loading < 4 && (x.state === "away" || (x.state === "failed" && now > x.retry))) void this.fetch(x);
    }
    for (const { x, d } of near) {
      if (x.state !== "building") continue;
      if (d > this.radius + 300) { this.unload(x); continue; }
      while (performance.now() - now < budget) if (x.work!.next().done) { this.arrive(x); break; }
      if (performance.now() - now >= budget) break;
    }
  }

  private async fetch(x: Entry) {
    x.state = "loading"; this.loading++;
    try {
      const r = await fetch(x.url); if (!r.ok) throw new Error(`${x.key}: ${r.status}`);
      x.tile = null; const t = new Tile((await r.json()) as TileData, x.place, this.manifest.cells); x.work = this.assemble(x, t); x.state = "building";
    } catch (err) { console.warn("Tile could not be loaded", x.key, err); x.state = "failed"; x.retry = performance.now() + 10000; for (const w of x.waiting.splice(0)) w(false); }
    finally { this.loading--; }
  }
  private *assemble(x: Entry, t: Tile): Generator<void> {
    yield* t.build(this.shadows);
    const [me, mn] = x.place.mid;
    for (const b of t.buildings) {
      this.addWall({ p: b.p.map(([a, c]) => [a + me, c + mn]), tile: t }); if (!b.d) continue;
      // parts large enough to matter that hang low over the ground, such as a balcony, also stop you
      const { o, u } = b.d;
      for (const [, u0, u1, v0, v1, z0, z1] of b.d.b) {
        const p = [[u0, v0], [u0, v1], [u1, v1], [u1, v0]].map(([a, c]) => [o[0] + a * u[0] + c * u[1], o[1] + a * u[1] - c * u[0]] as EN), [ce, cn] = [(p[0][0] + p[2][0]) / 2, (p[0][1] + p[2][1]) / 2], up = t.ground(ce, cn) - b.g;
        if (Math.min(u1 - u0, v1 - v0) > 0.5 && Math.max(u1 - u0, v1 - v0) < 20 && z0 < up + 2 && z1 > up + 0.3) this.addWall({ p: p.map(([a, c]) => [a + me, c + mn]), tile: t });
      }
    }
    x.tile = t;
  }
  private arrive(x: Entry) { x.state = "here"; x.work = null; this.group.add(x.tile!.group); for (const w of x.waiting.splice(0)) w(true); }
  private unload(x: Entry) {
    const t = x.tile; x.tile = null; x.work = null; x.state = "away"; for (const w of x.waiting.splice(0)) w(false); if (!t) return;
    this.onUnload(t); t.dispose();
    for (const [k, l] of this.grid) { const rest = l.filter((w) => w.tile !== t); if (rest.length) { if (rest.length < l.length) this.grid.set(k, rest); } else this.grid.delete(k); }
  }
  private addWall(w: Wall) {
    const es = w.p.map((q) => q[0]), ns = w.p.map((q) => q[1]);
    for (let x = Math.floor((Math.min(...es) - 1) / G); x <= Math.floor((Math.max(...es) + 1) / G); x++)
      for (let y = Math.floor((Math.min(...ns) - 1) / G); y <= Math.floor((Math.max(...ns) + 1) / G); y++) { const k = `${x},${y}`, l = this.grid.get(k); if (l) l.push(w); else this.grid.set(k, [w]); }
  }

  /** resolves when everything within the given distance is ready; false if the tile at the point could not be loaded */
  async ready(e: number, n: number, distance: number, progress: (part: number) => void = () => {}): Promise<boolean> {
    this.target = [e, n];
    const want = [...this.entries.values()].filter((x) => x.place.distance(e, n) <= distance).sort((a, b) => a.place.distance(e, n) - b.place.distance(e, n)); let done = 0;
    await Promise.all(want.map((x) => {
      const step = () => progress(++done / want.length); if (x.state === "here") { step(); return; }
      if (x.state === "away" || x.state === "failed") void this.fetch(x);
      return new Promise<void>((ok) => x.waiting.push(() => { step(); ok(); }));
    }));
    return this.ground(e, n) !== null;
  }

  private walls(e: number, n: number): Wall[] { return this.grid.get(`${Math.floor(e / G)},${Math.floor(n / G)}`) ?? []; }
  collide(e: number, n: number, radius: number): EN {
    for (let pass = 0; pass < 3; pass++) {
      let moved = false;
      for (const { p } of this.walls(e, n)) {
        let inside = false, best = Infinity, be = 0, bn = 0, ne = 0, nn = 0;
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
  }
  inside(e: number, n: number): boolean {
    return this.walls(e, n).some(({ p }) => {
      let r = false;
      for (let i = 0; i < p.length; i++) { const [ax, ay] = p[i], [bx, by] = p[(i + 1) % p.length]; if (ay > n !== by > n && e < ((bx - ax) * (n - ay)) / (by - ay) + ax) r = !r; }
      return r;
    });
  }
  /** nearest point on a road or path in the loaded tiles, with open space around it, a little away from the given point */
  nearestRoad(e: number, n: number): EN {
    let best = 400, at: EN = [e, n];
    for (const t of this.tiles) { const [me, mn] = t.place.mid; for (const [, , l] of t.roads) for (let k = 0; k < l.length; k += 2) {
      const x = l[k] + me, y = l[k + 1] + mn, d = Math.hypot(x - e, y - n); if (d < 25 || d >= best) continue;
      const [ce, cn] = this.collide(x, y, 9); if (ce === x && cn === y) { best = d; at = [x, y]; }
    } }
    return at;
  }
}
export type { Building, Tile };
