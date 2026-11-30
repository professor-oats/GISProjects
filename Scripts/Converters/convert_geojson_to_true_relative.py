import json
import math
import urllib.request
from typing import List

# Canvas dimensions: Gall-Peters standard aspect ratio (W / H = pi)
WIDTH = 3142
HEIGHT = 1000

GEOJSON_URL = (
    "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/"
    "master/geojson/ne_110m_admin_0_countries.geojson"
)
OUTPUT_SVG = "world_equal_area_gall_peters.svg"


def project_equal_area(lon: float, lat: float, width: float, height: float) -> str:
    """Project WGS84 (lon, lat) to Gall-Peters true equal-area SVG coordinates."""
    lon_clamped = max(-180.0, min(180.0, float(lon)))
    lat_clamped = max(-90.0, min(90.0, float(lat)))

    # Horizontal coordinate: linear across longitude [-180, 180]
    x = (lon_clamped + 180.0) * (width / 360.0)

    # Vertical coordinate: sine-proportional across latitude [-90, 90]
    lat_rad = math.radians(lat_clamped)
    y = (height / 2.0) * (1.0 - math.sin(lat_rad))

    return f"{x:.2f},{y:.2f}"


def ring_to_path(ring: List[List[float]], width: float, height: float) -> str:
    """Convert an individual coordinate ring into an SVG path segment."""
    if not ring:
        return ""
    start = project_equal_area(ring[0][0], ring[0][1], width, height)
    cmds = [f"M{start}"]
    for pt in ring[1:]:
        cmds.append(f"L{project_equal_area(pt[0], pt[1], width, height)}")
    cmds.append("Z")
    return " ".join(cmds)


def geometry_to_svg_path(geometry: dict, width: float, height: float) -> str:
    """Extract coordinates from GeoJSON Polygons/MultiPolygons into SVG path data."""
    geom_type = geometry.get("type")
    coords = geometry.get("coordinates", [])
    parts = []

    if geom_type == "Polygon":
        for ring in coords:
            parts.append(ring_to_path(ring, width, height))
    elif geom_type == "MultiPolygon":
        for polygon in coords:
            for ring in polygon:
                parts.append(ring_to_path(ring, width, height))

    return " ".join(parts)


def main():
    print(f"Fetching Natural Earth GeoJSON from {GEOJSON_URL}...")
    req = urllib.request.Request(
        GEOJSON_URL, headers={"User-Agent": "EqualArea-SVG-Builder/1.0"}
    )
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    features = data.get("features", [])
    print(f"Loaded {len(features)} features. Building Equal-Area SVG...")

    svg_lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" width="100%" height="100%">',
        "  <defs>",
        "    <style>",
        "      .ocean { fill: #0f172a; }",
        "      .country { fill: #334155; stroke: #0f172a; stroke-width: 0.6; stroke-linejoin: round; }",
        "      .country:hover { fill: #38bdf8; cursor: pointer; }",
        "      .antarctica { fill: #475569; }",
        "    </style>",
        "  </defs>",
        f'  <!-- Gall-Peters Equal Area Projection (exact relative land surface areas) -->',
        f'  <rect class="ocean" width="{WIDTH}" height="{HEIGHT}" />',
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

        path_d = geometry_to_svg_path(geom, WIDTH, HEIGHT)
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

    print(f"Generated clean Equal-Area SVG: {OUTPUT_SVG}")


if __name__ == "__main__":
    main()

