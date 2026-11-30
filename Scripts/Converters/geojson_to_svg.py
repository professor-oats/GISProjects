#!/usr/bin/env python3
import json
import math
import sys
import argparse
from typing import List, Tuple, Dict, Any, Optional

# --- PROJECTION ENGINES ---

def proj_equirectangular(lon: float, lat: float) -> Tuple[float, float]:
    """WGS84 degrees directly onto Cartesian plane."""
    return lon, lat

def proj_mercator(lon: float, lat: float) -> Tuple[float, float]:
    """Conformal Mercator with high-latitude safety clamp."""
    max_lat = 85.05112878
    clamped_lat = max(-max_lat, min(max_lat, lat))
    lat_rad = math.radians(clamped_lat)
    psi = math.log(math.tan(math.pi / 4.0 + lat_rad / 2.0))
    # Return (x, y) where y grows upward
    return lon, math.degrees(psi)

def proj_gall_peters(lon: float, lat: float) -> Tuple[float, float]:
    """Equal-area cylindrical projection."""
    clamped_lat = max(-90.0, min(90.0, lat))
    lat_rad = math.radians(clamped_lat)
    # y = sin(lat), normalized roughly to degree scale
    return lon, math.sin(lat_rad) * 90.0

def proj_equal_earth(lon: float, lat: float) -> Tuple[float, float]:
    """Equal Earth pseudocylindrical projection."""
    a1, a2, a3, a4 = 1.340264, -0.081106, 0.000893, 0.003796
    lon_rad = math.radians(max(-180.0, min(180.0, lon)))
    lat_rad = math.radians(max(-90.0, min(90.0, lat)))

    sin_theta = max(-1.0, min(1.0, (math.sqrt(3.0) / 2.0) * math.sin(lat_rad)))
    theta = math.asin(sin_theta)
    t2 = theta * theta
    t6 = t2 * t2 * t2

    denom = 3.0 * (a1 + 3.0 * a2 * t2 + t6 * (7.0 * a3 + 9.0 * a4 * t2))
    x = (2.0 * math.sqrt(3.0) * lon_rad * math.cos(theta)) / denom
    y = theta * (a1 + a2 * t2 + t6 * (a3 + a4 * t2))
    return x * 100.0, y * 100.0  # Scale up for numeric stability

PROJECTIONS = {
    "equirectangular": proj_equirectangular,
    "mercator": proj_mercator,
    "equal_earth": proj_equal_earth,
    "gall_peters": proj_gall_peters
}

# --- GEOMETRY PROCESSING ---

def transform_pt(pt: List[float], proj_fn, bounds: Tuple[float, float, float, float],
                 width: float, height: float, padding: float) -> str:
    """Project (lon, lat) and map into SVG pixel space (origin top-left)."""
    min_x, max_x, min_y, max_y = bounds
    px, py = proj_fn(float(pt[0]), float(pt[1]))
    
    usable_w = width - (2.0 * padding)
    usable_h = height - (2.0 * padding)
    
    span_x = (max_x - min_x) or 1.0
    span_y = (max_y - min_y) or 1.0
    
    # SVG X goes left -> right; Y goes top -> bottom
    svg_x = padding + ((px - min_x) / span_x) * usable_w
    svg_y = padding + ((max_y - py) / span_y) * usable_h
    return f"{svg_x:.2f},{svg_y:.2f}"

def ring_to_path(ring: List[List[float]], proj_fn, bounds, w, h, pad) -> str:
    if not ring:
        return ""
    start = transform_pt(ring[0], proj_fn, bounds, w, h, pad)
    cmds = [f"M{start}"]
    for pt in ring[1:]:
        cmds.append(f"L{transform_pt(pt, proj_fn, bounds, w, h, pad)}")
    cmds.append("Z")
    return " ".join(cmds)

def line_to_path(line: List[List[float]], proj_fn, bounds, w, h, pad) -> str:
    if not line:
        return ""
    start = transform_pt(line[0], proj_fn, bounds, w, h, pad)
    cmds = [f"M{start}"]
    for pt in line[1:]:
        cmds.append(f"L{transform_pt(pt, proj_fn, bounds, w, h, pad)}")
    return " ".join(cmds)

def collect_points(geom: Dict[str, Any]) -> List[Tuple[float, float]]:
    """Recursively collect all coordinates for bounding box calculation."""
    gtype = geom.get("type", "")
    coords = geom.get("coordinates", [])
    pts = []
    
    if gtype == "Point" and coords:
        pts.append((coords[0], coords[1]))
    elif gtype in ("MultiPoint", "LineString"):
        pts.extend((c[0], c[1]) for c in coords if len(c) >= 2)
    elif gtype in ("MultiLineString", "Polygon"):
        for ring in coords:
            pts.extend((c[0], c[1]) for c in ring if len(c) >= 2)
    elif gtype == "MultiPolygon":
        for poly in coords:
            for ring in poly:
                pts.extend((c[0], c[1]) for c in ring if len(c) >= 2)
    elif gtype == "GeometryCollection":
        for sub_geom in geom.get("geometries", []):
            pts.extend(collect_points(sub_geom))
    return pts

def render_geometry(geom: Dict[str, Any], proj_fn, bounds, w, h, pad,
                    attr_str: str, title: str) -> List[str]:
    """Convert a single GeoJSON geometry into SVG tags."""
    gtype = geom.get("type")
    coords = geom.get("coordinates", [])
    output = []
    title_tag = f"<title>{title}</title>" if title else ""

    if gtype == "Polygon":
        d = " ".join(ring_to_path(r, proj_fn, bounds, w, h, pad) for r in coords)
        if d.strip():
            output.append(f'  <path {attr_str} class="geo-polygon" d="{d}">{title_tag}</path>')

    elif gtype == "MultiPolygon":
        d = " ".join(
            ring_to_path(r, proj_fn, bounds, w, h, pad)
            for poly in coords for r in poly
        )
        if d.strip():
            output.append(f'  <path {attr_str} class="geo-polygon" d="{d}">{title_tag}</path>')

    elif gtype == "LineString":
        d = line_to_path(coords, proj_fn, bounds, w, h, pad)
        if d.strip():
            output.append(f'  <path {attr_str} class="geo-line" fill="none" d="{d}">{title_tag}</path>')

    elif gtype == "MultiLineString":
        d = " ".join(line_to_path(line, proj_fn, bounds, w, h, pad) for line in coords)
        if d.strip():
            output.append(f'  <path {attr_str} class="geo-line" fill="none" d="{d}">{title_tag}</path>')

    elif gtype == "Point":
        pt = transform_pt(coords, proj_fn, bounds, w, h, pad)
        cx, cy = pt.split(",")
        output.append(f'  <circle {attr_str} class="geo-point" cx="{cx}" cy="{cy}" r="3">{title_tag}</circle>')

    elif gtype == "MultiPoint":
        for c in coords:
            pt = transform_pt(c, proj_fn, bounds, w, h, pad)
            cx, cy = pt.split(",")
            output.append(f'  <circle {attr_str} class="geo-point" cx="{cx}" cy="{cy}" r="3">{title_tag}</circle>')

    elif gtype == "GeometryCollection":
        for sub_geom in geom.get("geometries", []):
            output.extend(render_geometry(sub_geom, proj_fn, bounds, w, h, pad, attr_str, title))

    return output

# --- MAIN CONVERTER ---

def geojson_to_svg(
    geojson_data: Dict[str, Any],
    projection: str = "equirectangular",
    width: float = 1200.0,
    height: Optional[float] = None,
    padding: float = 20.0,
    force_global: bool = False
) -> str:
    proj_fn = PROJECTIONS.get(projection.lower())
    if not proj_fn:
        raise ValueError(f"Unknown projection '{projection}'. Choose from: {list(PROJECTIONS.keys())}")

    features = geojson_data.get("features", [])
    if not features and "type" in geojson_data and geojson_data["type"] != "FeatureCollection":
        features = [{"type": "Feature", "geometry": geojson_data, "properties": {}}]

    # Determine Bounding Box
    if force_global:
        # Standard full-globe lon/lat bounds
        pts = [(-180.0, -90.0), (180.0, 90.0), (-180.0, 90.0), (180.0, -90.0)]
    else:
        pts = []
        for feat in features:
            geom = feat.get("geometry")
            if geom:
                pts.extend(collect_points(geom))
        if not pts:
            pts = [(-180.0, -90.0), (180.0, 90.0)]

    projected_pts = [proj_fn(p[0], p[1]) for p in pts]
    min_x = min(p[0] for p in projected_pts)
    max_x = max(p[0] for p in projected_pts)
    min_y = min(p[1] for p in projected_pts)
    max_y = max(p[1] for p in projected_pts)
    bounds = (min_x, max_x, min_y, max_y)

    # Compute height from native aspect ratio if omitted
    span_x = (max_x - min_x) or 1.0
    span_y = (max_y - min_y) or 1.0
    aspect_ratio = span_y / span_x

    if height is None:
        height = round(width * aspect_ratio, 2)
        # Avoid zero or degenerate height
        height = max(100.0, height)

    svg_header = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="100%" height="100%" data-projection="{projection}">',
        '  <defs>',
        '    <style>',
        '      .geo-polygon { fill: #334155; stroke: #0f172a; stroke-width: 0.5; stroke-linejoin: round; }',
        '      .geo-polygon:hover { fill: #38bdf8; }',
        '      .geo-line { stroke: #38bdf8; stroke-width: 1.5; stroke-linecap: round; }',
        '      .geo-point { fill: #f43f5e; stroke: #ffffff; stroke-width: 1; }',
        '    </style>',
        '  </defs>',
        f'  <rect width="{width}" height="{height}" fill="#0f172a" />',
        '  <g id="features">'
    ]

    body = []
    for idx, feat in enumerate(features):
        geom = feat.get("geometry")
        if not geom:
            continue
        props = feat.get("properties") or {}

        # Attribute extraction
        feat_id = feat.get("id") or props.get("id") or props.get("ISO_A3") or f"feat_{idx}"
        name = props.get("name") or props.get("NAME") or ""
        clean_name = str(name).replace("&", "&amp;").replace('"', '&quot;')

        attrs = [f'id="{feat_id}"']
        if name:
            attrs.append(f'data-name="{clean_name}"')
        for k, v in props.items():
            if k.lower() not in ("name", "id") and isinstance(v, (str, int, float)):
                clean_v = str(v).replace("&", "&amp;").replace('"', '&quot;')
                attrs.append(f'data-{k.lower()}="{clean_v}"')

        attr_str = " ".join(attrs)
        title = clean_name if clean_name else str(feat_id)
        body.extend(render_geometry(geom, proj_fn, bounds, width, height, padding, attr_str, title))

    svg_footer = ['  </g>', '</svg>']
    return "\n".join(svg_header + body + svg_footer)

# --- CLI INTERFACE ---

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Convert any GeoJSON file to an optimized SVG.")
    parser.add_argument("input", help="Path to input .geojson or .json file")
    parser.add_argument("-o", "--output", default="output.svg", help="Output SVG path (default: output.svg)")
    parser.add_argument("-p", "--projection", default="equirectangular",
                        choices=list(PROJECTIONS.keys()), help="Map projection (default: equirectangular)")
    parser.add_argument("-w", "--width", type=float, default=1600.0, help="SVG viewBox width (default: 1600)")
    parser.add_argument("--height", type=float, default=None, help="SVG viewBox height (auto-calculated if not set)")
    parser.add_argument("--padding", type=float, default=20.0, help="Canvas padding in pixels (default: 20)")
    parser.add_argument("--global-extent", action="store_true", help="Force global [-180..180, -90..90] bounding box")

    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)

    svg_content = geojson_to_svg(
        geojson_data=data,
        projection=args.projection,
        width=args.width,
        height=args.height,
        padding=args.padding,
        force_global=args.global_extent
    )

    with open(args.output, "w", encoding="utf-8") as f:
        f.write(svg_content)

    print(f"Successfully converted '{args.input}' -> '{args.output}' [{args.projection}]")
