import json
import urllib.request
from typing import List, Union

# Canvas dimensions (2:1 aspect ratio matches -180..180 lon / -90..90 lat)
WIDTH = 3600
HEIGHT = 1800

# Natural Earth 1:110m Admin 0 Countries GeoJSON (includes Antarctica)
GEOJSON_URL = (
    "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/"
    "master/geojson/ne_110m_admin_0_countries.geojson"
)
OUTPUT_SVG = "world_wgs84_equirectangular.svg"


def project_point(lon: float, lat: float, width: float, height: float) -> str:
    """Linearly map WGS84 (lon, lat) to SVG (x, y) coordinates."""
    # Clamp coordinates to valid ranges to prevent bounding artifacts
    lon = max(-180.0, min(180.0, float(lon)))
    lat = max(-90.0, min(90.0, float(lat)))

    x = (lon + 180.0) * (width / 360.0)
    y = (90.0 - lat) * (height / 180.0)
    return f"{x:.2f},{y:.2f}"


def ring_to_path(ring: List[List[float]], width: float, height: float) -> str:
    """Convert a single coordinate ring into an SVG path sub-command."""
    if not ring:
        return ""
    start = project_point(ring[0][0], ring[0][1], width, height)
    path_cmds = [f"M{start}"]
    for pt in ring[1:]:
        path_cmds.append(f"L{project_point(pt[0], pt[1], width, height)}")
    path_cmds.append("Z")
    return " ".join(path_cmds)


def geometry_to_svg_path(geometry: dict, width: float, height: float) -> str:
    """Extract all rings from Polygon or MultiPolygon into an SVG path 'd' attribute."""
    geom_type = geometry.get("type")
    coords = geometry.get("coordinates", [])
    d_parts = []

    if geom_type == "Polygon":
        for ring in coords:
            d_parts.append(ring_to_path(ring, width, height))
    elif geom_type == "MultiPolygon":
        for polygon in coords:
            for ring in polygon:
                d_parts.append(ring_to_path(ring, width, height))

    return " ".join(d_parts)


def main():
    print(f"Fetching Natural Earth GeoJSON from {GEOJSON_URL}...")
    req = urllib.request.Request(
        GEOJSON_URL, headers={"User-Agent": "WGS84-SVG-Builder/1.0"}
    )
    with urllib.request.urlopen(req) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    features = data.get("features", [])
    print(f"Loaded {len(features)} features. Building SVG...")

    svg_lines = [
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'viewBox="0 0 {WIDTH} {HEIGHT}" width="100%" height="100%">',
        "  <defs>",
        "    <style>",
        "      .ocean { fill: #0f172a; }",
        "      .country { fill: #334155; stroke: #0f172a; stroke-width: 0.75; stroke-linejoin: round; }",
        "      .country:hover { fill: #38bdf8; cursor: pointer; }",
        "      .antarctica { fill: #475569; }",
        "    </style>",
        "  </defs>",
        f'  <!-- Base Ocean Grid: covers full WGS84 range [-180..180, -90..90] -->',
        f'  <rect class="ocean" width="{WIDTH}" height="{HEIGHT}" />',
        '  <g id="countries">',
    ]

    for feat in features:
        props = feat.get("properties", {})
        geom = feat.get("geometry", {})
        if not geom:
            continue

        # Extract standard identifiers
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

    print(f"Generated clean WGS84 equirectangular SVG: {OUTPUT_SVG}")


if __name__ == "__main__":
    main()
