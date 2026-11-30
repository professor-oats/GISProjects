import json
import math
import urllib.request
from typing import List

# Square canvas (1:1 aspect ratio at standard +-85.05112878 deg Mercator bounds)
WIDTH = 3000
HEIGHT = 3000

# Standard Web/Spherical Mercator latitude limit where y_mercator reaches +-pi
MAX_LAT = math.degrees(2.0 * math.atan(math.exp(math.pi)) - math.pi / 2.0)

GEOJSON_URL = (
    "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/"
    "master/geojson/ne_110m_admin_0_countries.geojson"
)
OUTPUT_SVG = "world_mercator.svg"


def project_mercator(lon: float, lat: float, width: float, height: float) -> str:
    """Project WGS84 (lon, lat) in degrees to true Mercator SVG (x, y)."""
    lon_clamped = max(-180.0, min(180.0, float(lon)))
    lat_clamped = max(-MAX_LAT, min(MAX_LAT, float(lat)))

    x = (lon_clamped + 180.0) * (width / 360.0)

    lat_rad = math.radians(lat_clamped)
    # Guard tan() argument away from pi/2
    lat_rad = max(-math.pi / 2.0 + 1e-9, min(math.pi / 2.0 - 1e-9, lat_rad))
    psi = math.log(math.tan(math.pi / 4.0 + lat_rad / 2.0))

    # Normalize psi from [-pi, pi] to [0, 1] top-to-bottom
    y = height * (0.5 - (psi / (2.0 * math.pi)))
    return f"{x:.2f},{y:.2f}"


def ring_to_path(ring: List[List[float]], width: float, height: float) -> str:
    """Convert a coordinate ring into an SVG path 'd' sub-path."""
    if not ring:
        return ""
    start = project_mercator(ring[0][0], ring[0][1], width, height)
    cmds = [f"M{start}"]
    for pt in ring[1:]:
        cmds.append(f"L{project_mercator(pt[0], pt[1], width, height)}")
    cmds.append("Z")
    return " ".join(cmds)


def geometry_to_svg_path(geometry: dict, width: float, height: float) -> str:
    """Convert GeoJSON Polygon or MultiPolygon into an SVG path 'd' string."""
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
    print(f"Downloading Natural Earth GeoJSON from {GEOJSON_URL}...")
    req = urllib.request.Request(
        GEOJSON_URL, headers={"User-Agent": "Mercator-SVG-Builder/1.0"}
    )
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    features = data.get("features", [])
    print(f"Processing {len(features)} features into Mercator SVG...")

    svg_lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" width="100%" height="100%">',
        "  <defs>",
        "    <style>",
        "      .ocean { fill: #0f172a; }",
        "      .country { fill: #334155; stroke: #0f172a; stroke-width: 0.7; stroke-linejoin: round; }",
        "      .country:hover { fill: #38bdf8; cursor: pointer; }",
        "      .antarctica { fill: #475569; }",
        "    </style>",
        "  </defs>",
        f'  <!-- Mercator projection [-180..180 lon, ~-{MAX_LAT:.2f}..+{MAX_LAT:.2f} lat] -->',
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

    print(f"Saved Mercator SVG to {OUTPUT_SVG} (max lat: +-{MAX_LAT:.4f} deg)")


if __name__ == "__main__":
    main()
