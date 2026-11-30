function latLonToSvg(lat, lon, svgWidth = 3600, svgHeight = 1800) {
  return {
    x: (lon + 180) * (svgWidth / 360),
    y: (90 - lat) * (svgHeight / 180)
  };
}
