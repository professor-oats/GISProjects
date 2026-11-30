```
Command Line Usage

1. World Map (Full extent, Equal Earth):
Bash

python geojson_to_svg.py world.geojson -p equal_earth --global-extent -o world_equal_earth.svg

2. World Map (Full extent, Mercator):
Bash

python geojson_to_svg.py world.geojson -p mercator --global-extent -o world_mercator.svg

3. City or Regional Dataset (Auto-crop to bounds):
When feeding regional data (e.g., California highways, London subway lines, or Swedish postal codes), omit --global-extent. It will automatically zoom the SVG canvas tight to the dataset boundaries:
Bash

python geojson_to_svg.py gothenburg_districts.geojson -o gothenburg.svg

Programmatic Python Usage

You can also import it directly into your own data pipeline:
Python

import json
from geojson_to_svg import geojson_to_svg

with open("data.geojson", "r") as f:
    geojson = json.load(f)

svg_str = geojson_to_svg(
    geojson,
    projection="equal_earth",
    width=2400,
    force_global=True
)
```
