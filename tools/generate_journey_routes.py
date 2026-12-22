#!/usr/bin/env python3
"""Work out how each road in Journeys*.md actually travels, for the map beside it.

Every stop after the first says how its traveler arrived:
    data-by="sea"    a course over water, keeping off the coast where there is room
    data-by="land"   a road over land, crossing water only where nothing else will do
    data-by="lost"   overland before 670 LC, across country that is sea on today's map
    data-by="wave"   not a road at all: a shock spreading from the first stop
A stop with no data-by is drawn as a plain curve.

Reads the territory map already inside site/assets/data/world-map.js, so the mod is not
needed. Writes site/assets/data/journeys.js. Rerun after changing the stops:

    python3 tools/generate_journey_routes.py        (needs numpy, pillow, scipy, scikit-image)
"""
import base64
import io
import json
import re
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt
from skimage.graph import MCP_Geometric
from skimage.measure import approximate_polygon

ROOT = Path(__file__).resolve().parents[1]
CELL = 4  # map pixels to a grid square


def load():
    text = (ROOT / "site/assets/data/world-map.js").read_text(encoding="utf-8")
    world = json.loads(text[text.index("=") + 1:text.rindex("}") + 1])
    rows = {r[0]: r for r in world["rows"]}
    img = np.asarray(Image.open(io.BytesIO(base64.b64decode(world["ids"].split(",", 1)[1]))).convert("RGB")).astype(int)
    ids = img[..., 0] * 256 + img[..., 1]
    kind = np.ones(ids.max() + 1, int)
    rough = np.zeros(ids.max() + 1)
    for r in world["rows"]:
        kind[r[0]] = r[2]
        terrain = world["terrain"][r[6]] if r[6] >= 0 else ""
        rough[r[0]] = 5 if r[2] == 3 else 2 if "Mountain" in terrain else .6 if "Hills" in terrain or "Marsh" in terrain else 0
    h, w = ids.shape

    def shrink(a):
        return a.reshape(h // CELL, CELL, w // CELL, CELL).mean((1, 3))
    return rows, shrink((kind[ids] == 1).astype(float)), shrink(rough[ids])


def costs(water, rough):
    offshore = distance_transform_edt(water > .5)
    sea = np.where(water > .3, 1 + 2.2 * np.exp(-offshore / 2.2), 60.)
    land = np.where(water < .6, 1 + rough, 45.)
    return {"sea": sea, "land": land, "lost": np.where(water < .6, 1 + rough * .5, 1.25)}


def travel(cost, a, b):
    start, end = [(min(int(p[1] // CELL), cost.shape[0] - 1), min(int(p[0] // CELL), cost.shape[1] - 1)) for p in (a, b)]
    finder = MCP_Geometric(cost)
    finder.find_costs([start], [end])
    path = np.array(finder.traceback(end), float)
    if len(path) > 8:  # take the grid's corners off, and keep the ends where they are
        k = np.array([1, 2, 3, 4, 3, 2, 1]) / 16
        for _ in range(4):
            padded = np.vstack([path[:1]] * 3 + [path] + [path[-1:]] * 3)
            path = np.column_stack([np.convolve(padded[:, i], k, "valid") for i in (0, 1)])
    path = approximate_polygon(path, .3)
    points = [[round((x + .5) * CELL), round((y + .5) * CELL)] for y, x in path]
    points[0], points[-1] = list(a), list(b)
    return points


def main():
    rows, water, rough = load()
    cost, routes, roads, before = costs(water, rough), {}, {}, None
    lines = [(page.stem, line) for page in sorted(ROOT.glob("Journeys-*.md"))
             for line in page.read_text(encoding="utf-8").splitlines()]
    for page, line in lines:
        if line.startswith("## "):
            before = None
            name = line[3:].strip()
            anchor = re.sub(r"[^a-z0-9]+", "-", name.lower().replace("'", "")).strip("-")
            stops = roads.setdefault(anchor, [])
        stop = re.search(r'<span data-stop="(\d+)"([^>]*)>', line)
        if not stop:
            continue
        here, by = int(stop.group(1)), re.search(r'data-by="(\w+)"', stop.group(2))
        if here not in rows:
            raise SystemExit(f"no territory {here} on the map")
        name = re.search(r'data-name="([^"]+)"', stop.group(2))
        stops.append([here, by.group(1) if by else ""] + ([name.group(1)] if name else []))
        if before and by and by.group(1) != "wave" and before != here:
            if by.group(1) not in cost:
                raise SystemExit(f"unknown data-by: {by.group(1)}")
            a, b = [(rows[i][12], rows[i][13]) for i in (before, here)]
            routes[f"{before}-{here}-{by.group(1)}"] = travel(cost[by.group(1)], a, b)
        before = here
    out = ROOT / "site/assets/data/journeys.js"
    out.write_text("window.OMNI_ROUTES=" + json.dumps(routes, separators=(",", ":")) + ";\n"
                   "window.OMNI_ROADS=" + json.dumps(roads, separators=(",", ":")) + ";\n", encoding="utf-8", newline="\n")
    print(f"{len(roads)} roads, {len(routes)} legs, {out.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
