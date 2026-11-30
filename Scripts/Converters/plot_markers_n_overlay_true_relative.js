function latLonToEqualAreaSvg(lat, lon, width = 3142, height = 1000) {
  const clampedLon = Math.max(-180, Math.min(180, lon));
  const clampedLat = Math.max(-90, Math.min(90, lat));

  const x = (clampedLon + 180) * (width / 360);
  const latRad = (clampedLat * Math.PI) / 180;
  const y = (height / 2) * (1 - Math.sin(latRad));

  return { x, y };
}

