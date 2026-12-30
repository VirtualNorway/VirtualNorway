// The same projection and tile grid as tools/build_tiles.py: a flat transverse Mercator frame around the region's origin.
const A = 6378137, F = 1 / 298.257222101, n = F / (2 - F), R = (A / (1 + n)) * (1 + n ** 2 / 4 + n ** 4 / 64), S = (2 * Math.sqrt(n)) / (1 + n), RAD = Math.PI / 180;
const AL = [n / 2 - (2 * n ** 2) / 3 + (5 * n ** 3) / 16 + (41 * n ** 4) / 180, (13 * n ** 2) / 48 - (3 * n ** 3) / 5 + (557 * n ** 4) / 1440, (61 * n ** 3) / 240 - (103 * n ** 4) / 140, (49561 * n ** 4) / 161280];

export type EN = [east: number, north: number];

function mercator(lat: number, lon: number, lon0: number): EN {
  const s = Math.sin(lat * RAD), l = (lon - lon0) * RAD, t = Math.sinh(Math.atanh(s) - S * Math.atanh(S * s));
  const xi = Math.atan2(t, Math.cos(l)), eta = Math.atanh(Math.sin(l) / Math.sqrt(1 + t * t));
  let e = eta, u = xi;
  AL.forEach((c, i) => { const j = 2 * (i + 1); e += c * Math.cos(j * xi) * Math.sinh(j * eta); u += c * Math.sin(j * xi) * Math.cosh(j * eta); });
  return [R * e, R * u];
}

export class Frame {
  private n0: number; readonly tiles: number;
  constructor(readonly lon0: number, readonly lat0: number, readonly zoom: number) { this.n0 = mercator(lat0, lon0, lon0)[1]; this.tiles = 2 ** zoom; }
  /** metres east and north of the region's origin */
  toLocal(lat: number, lon: number): EN { const [e, u] = mercator(lat, lon, this.lon0); return [e, u - this.n0]; }
  toLatLon(e: number, u: number): [lat: number, lon: number] {
    let lat = this.lat0 + u / 111400, lon = this.lon0 + e / (111320 * Math.cos(this.lat0 * RAD));
    for (let i = 0; i < 5; i++) { const [a, b] = this.toLocal(lat, lon); lat += (u - b) / 111400; lon += (e - a) / (111320 * Math.cos(lat * RAD)); }
    return [lat, lon];
  }
  /** position in the tile grid; the whole part is the tile, the fraction the place in it from its north-west corner */
  toTile(lat: number, lon: number): [x: number, y: number] { return [((lon + 180) / 360) * this.tiles, ((1 - Math.asinh(Math.tan(lat * RAD)) / Math.PI) / 2) * this.tiles]; }
  fromTile(x: number, y: number): EN { return this.toLocal(Math.atan(Math.sinh(Math.PI * (1 - (2 * y) / this.tiles))) / RAD, (x / this.tiles) * 360 - 180); }
}
