const MAX_MERCATOR_LAT = (2 * Math.atan(Math.exp(Math.PI)) - Math.PI / 2) * (180 / Math.PI);

function latLonToMercatorSvg(lat, lon, width = 3000, height = 3000) {
  const clampedLon = Math.max(-180, Math.min(180, lon));
  const clampedLat = Math.max(-MAX_MERCATOR_LAT, Math.min(MAX_MERCATOR_LAT, lat));

  const x = (clampedLon + 180) * (width / 360);
  const latRad = (clampedLat * Math.PI) / 180;
  const psi = Math.log(Math.tan(Math.PI / 4 + latRad / 2));
  const y = height * (0.5 - psi / (2 * Math.PI));

  return { x, y };
}
