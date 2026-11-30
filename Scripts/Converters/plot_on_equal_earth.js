const EE_A1 = 1.340264;
const EE_A2 = -0.081106;
const EE_A3 = 0.000893;
const EE_A4 = 0.003796;
const EE_M = Math.sqrt(3) / 2;

function equalEarthRaw(lonDeg, latDeg) {
  const lon = Math.max(-180, Math.min(180, lonDeg));
  const lat = Math.max(-90, Math.min(90, latDeg));
  const lam = (lon * Math.PI) / 180;
  const phi = (lat * Math.PI) / 180;

  const theta = Math.asin(Math.max(-1, Math.min(1, EE_M * Math.sin(phi))));
  const t2 = theta * theta;
  const t6 = t2 * t2 * t2;

  const denom = EE_M * (EE_A1 + 3 * EE_A2 * t2 + t6 * (7 * EE_A3 + 9 * EE_A4 * t2));
  const x = (lam * Math.cos(theta)) / denom;
  const y = theta * (EE_A1 + EE_A2 * t2 + t6 * (EE_A3 + EE_A4 * t2));
  return { x, y };
}
