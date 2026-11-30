import json
import math
import urllib.request
from typing import List, Tuple

WIDTH = 3600
PADDING = 40.0

# Equal Earth projection constants (Šavrič et al., 2018)
A1 = 1.340264
A2 = -0.081106
A3 = 0.000893
A4 = 0.003796
M = math.sqrt(3.0) / 2.0

GEOJSON_URL = (
    "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/"
    "master/geojson/ne_110m_admin_0_countries.geojson"
)
OUTPUT_SVG = "world_equal_earth.svg"


def equal_earth_raw(lon_deg: float, lat_deg: float) -> Tuple[float, float]:
    """Project (lon, lat) in degrees to raw unit-sphere Equal Earth (x, y)."""
    lon_clamped = max(-180.0, min(180.0, float(lon_deg)))
    lat_clamped = max(-90.0, min(90.0, float(lat_deg)))

    lam = math.radians(lon_clamped)
    phi = math.radians(lat_clamped)

    sin_arg = max(-1.0, min(1.0, M * math.sin(phi)))
    theta = math.asin(sin_arg)
    t2 = theta * theta
    t6 = t2 * t2 * t2

    denom = M * (A1 + 3.0 * A2 * t2 + t6 * (7.0 * A3 + 9.0 * A4 * t2))
    x = (lam * math.cos(theta)) / denom
    y = theta * (A1 + A2 * t2 + t6 * (A3 + A4 * t2))
    return x, y


def compute_bounds() -> Tuple[float, float, float, float]:
    """Compute exact min/max (x, y) across full [-180..180, -90..90] domain."""
    xs, ys = [], []
    # Sample perimeter and interior grid to capture extreme extents accurately
    for i in range(-180, 181, 5):
        for j in (-90, 90):
            x, y = equal_earth_raw(i, j)
            xs.append(x)
            ys.append(y)
    for j in range(-90, 91, 5):
        for i in (-180, 180):
            x, y = equal_earth_raw(i, j)
            xs.append(x)
            ys.append(y)
    return min(xs), max(xs), min(ys), max(ys)


def make_projector(width: float, padding: float):
    """Return a uniform-scale (lon, lat) -> 'x,y' SVG coordinate function."""
    min_x, max_x, min_y, max_y = compute_bounds()
    raw_w = max_x - min_x
    raw_h = max_y - min_y

    # Uniform scale preserves equal-area proportions without stretching
    scale = (width - 2.0 * padding) / raw_w
    height = round(raw_h * scale + 2.0 * padding, 2)

    def project(lon_deg: float, lat_deg: float) -> str:
        rx, ry = equal_earth_raw(lon_deg, lat_deg)
        sx = padding + (rx - min_x) * scale
        # Flip Y so north (+y in projection) is up (-y in SVG)
        sy = padding + (max_y - ry) * scale
        return f"{sx:.2f},{sy:.2f}"

    return project, height


def ring_to_path(ring: List[List[float]], project_fn) -> str:
    if not ring:
        return ""
    start = project_fn(ring[0][0], ring[0][1])
    cmds = [f"M{start}"]
    for pt in ring[1:]:
        cmds.append(f"L{project_fn(pt[0], pt[1])}")
    cmds.append("Z")
    return " ".join(cmds)


def geometry_to_svg_path(geometry: dict, project_fn) -> str:
    geom_type = geometry.get("type")
    coords = geometry.get("coordinates", [])
    parts = []

    if geom_type == "Polygon":
        for ring in coords:
            parts.append(ring_to_path(ring, project_fn))
    elif geom_type == "MultiPolygon":
        for polygon in coords:
            for ring in polygon:
                parts.append(ring_to_path(ring, project_fn))

    return " ".join(parts)


def main():
    print(f"Fetching Natural Earth GeoJSON from {GEOJSON_URL}...")
    req = urllib.request.Request(
        GEOJSON_URL, headers={"User-Agent": "EqualEarth-SVG-Builder/1.0"}
    )
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    project_fn, height = make_projector(WIDTH, PADDING)
    features = data.get("features", [])
    print(f"Building Equal Earth SVG ({WIDTH}x{height}) for {len(features)} features...")

    svg_lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {WIDTH} {height}" width="100%" height="100%">',
        "  <defs>",
        "    <style>",
        "      .ocean { fill: #0f172a; }",
        "      .country { fill: #334155; stroke: #0f172a; stroke-width: 0.65; stroke-linejoin: round; }",
        "      .country:hover { fill: #38bdf8; cursor: pointer; }",
        "      .antarctica { fill: #475569; }",
        "    </style>",
        "  </defs>",
        f'  <rect class="ocean" width="{WIDTH}" height="{height}" />',
        '  <g id="countries">',
    ]

    for feat in features:
        props = feat.get("properties", {})
        geom = feat.get("geometry", {})
        if not geom:
            continue

        iso_a3 = props.get("ISO_A3", "")
        if iso_a3 == "-99" or not iso_a3:
            iso_a3 = props.get("ADM0_A3", "UNK")

        country_name = props.get("NAME", "Unknown").replace("&", "&amp;")
        country_id = iso_a3.lower()
        extra_class = " antarctica" if iso_a3 in ("ATA", "AQ") else ""

        path_d = geometry_to_svg_path(geom, project_fn)
        if not path_d.strip():
            continue

        svg_lines.append(
            f'    <path id="{country_id}" '
            f'class="country{extra_class}" '
            f'data-iso="{iso_a3}" '
            f'data-name="{country_name}" '
            f'd="{path_d}">'
            f"<title>{country_name} ({iso_a3})</title>"
            f"</path>"
        )

    svg_lines.append("  </g>")
    svg_lines.append("</svg>")

    with open(OUTPUT_SVG, "w", encoding="utf-8") as f:
        f.write("\n".join(svg_lines))

    print(f"Saved Equal Earth SVG to {OUTPUT_SVG}")


if __name__ == "__main__":
    main()
