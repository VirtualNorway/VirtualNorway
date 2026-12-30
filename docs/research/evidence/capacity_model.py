"""Capacity and cost model behind docs/operations/capacity-and-cost.md.

Every constant below is an assumption unless marked measured or sourced.
Change them when POC results arrive and regenerate the tables.
Evidence for the inception phase, not production code.
"""
MB, GB = 1.0, 1000.0
# Source repository, MB per detailed building including history
BLEND, TEXTURES, PREVIEW, JSON_ = 1.5, 4.0, 0.25, 0.05
SAVES, TEXTURE_VERSIONS = 4, 1.5
blend_hist = SAVES * (BLEND + PREVIEW + JSON_) + TEXTURE_VERSIONS * TEXTURES
recipe_hist = SAVES * (PREVIEW + JSON_)
RECIPE_SHARE = 0.7  # share of detailed buildings made from a recipe
# Published files, MB
NEAR, MID, RECORD = 0.6, 0.15, 0.005
CANONICAL = 3.0           # Unity/Blender download, goes to Releases
BASELINE = 0.004          # per building inside merged tiles
TILE_KM2, TERRAIN = 0.373, 0.25
USD, EUR = 9.9826, 10.6435  # Norges Bank 2026-12-29

ROWS = [  # buildings, share detailed, buildings per km2
    (10, .5, 500), (100, .2, 500), (1_000, .1, 500), (10_000, .05, 500),
    (100_000, .02, 500), (1_000_000, .01, 100), (5_000_000, .005, 15)]


def r2(stored_gb, requests_m=0):
    extra = max(0, requests_m - 10)
    return (max(0, stored_gb - 10) * .0185 + extra * .36) * USD


def size(mb):
    return f"{mb/1e6:.1f} TB" if mb >= 1e6 else f"{mb/GB:.1f} GB" if mb >= GB else f"{mb:.0f} MB"


def row(n, share, density):
    d = n * share
    tiles = max(1, n / density / TILE_KM2)
    source = d * ((1 - RECIPE_SHARE) * blend_hist + RECIPE_SHARE * recipe_hist)
    allblend = d * blend_hist
    web = d * (NEAR + MID + RECORD) + n * BASELINE + tiles * TERRAIN
    return d, tiles, source, allblend, web, d * CANONICAL


if __name__ == "__main__":
    print(f"history per building: blend {blend_hist:.1f} MB, recipe {recipe_hist:.1f} MB")
    mix = (1 - RECIPE_SHARE) * blend_hist + RECIPE_SHARE * recipe_hist
    for limit in (1000, 5000):
        print(f"{limit} MB repository: {limit/blend_hist:.0f} blend-only, {limit/mix:.0f} mixed, {limit/recipe_hist:.0f} recipe-only")
    print(f"800 MB site: {(800-100)/(NEAR+MID+RECORD):.0f} detailed buildings with 100 MB left for baseline and terrain")
    print("| Buildings | Detailed | Tiles | Source repo, mixed | Source repo, all .blend | Web files | Canonical GLB | R2 storage NOK/month |")
    print("|---|---|---|---|---|---|---|---|")
    for n, s, dens in ROWS:
        d, t, a, b, w, c = row(n, s, dens)
        print(f"| {n:,} | {d:,.0f} | {t:,.0f} | {size(a)} | {size(b)} | {size(w)} | {size(c)} | {r2((w+c)/GB):,.0f} |")
    print("Full rebuild at 60 s per detailed building, 20 parallel jobs:")
    for n, s, _ in ROWS:
        print(f"  {n:,}: {n*s*60/20/3600:.1f} h")
    for mb in (10, 25, 60):
        print(f"{mb} MB per visit: {100_000/mb:,.0f} visits on Pages; 50,000 visits = {50_000*mb/1e6:.2f} TB")
