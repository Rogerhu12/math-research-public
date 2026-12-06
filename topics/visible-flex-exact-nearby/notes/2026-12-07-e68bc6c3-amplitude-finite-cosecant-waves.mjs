// Exact rational prices for the normalized R516 cosecant waves.
function gcd(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b) [a, b] = [b, a % b];
  return a;
}
function fraction(num, den = 1n) {
  num = BigInt(num);
  den = BigInt(den);
  if (den === 0n) throw new RangeError("zero denominator");
  if (den < 0n) [num, den] = [-num, -den];
  const divisor = gcd(num, den);
  return [num / divisor, den / divisor];
}
const add = (a, b) => fraction(a[0]*b[1] + b[0]*a[1], a[1]*b[1]);
const mul = (a, b) => fraction(a[0]*b[0], a[1]*b[1]);
const div = (a, b) => fraction(a[0]*b[1], a[1]*b[0]);
const neg = a => [-a[0], a[1]];
const pow = (a, k) => fraction(a[0]**BigInt(k), a[1]**BigInt(k));
const lt = (a, b) => a[0]*b[1] < b[0]*a[1];
const max = (a, b) => lt(a, b) ? b : a;
const one = fraction(1), zero = fraction(0), potential = fraction(5, 36);
function upward(a, places) {
  const scale = 10n ** BigInt(places);
  const upper = (scale*a[0] + a[1] - 1n) / a[1];
  return String(upper/scale) + "." + String(upper%scale).padStart(places, "0");
}
function polynomials(order) {
  const rows = [[one]];
  for (let j = 0; j < order; j++) {
    const a = rows[j], b = Array(a.length + 1).fill(zero);
    for (let k = 0; k < a.length; k++) {
      if (k > 1) b[k-1] = add(b[k-1], mul(fraction(k), a[k]));
      b[k+1] = add(b[k+1], mul(a[k], add(fraction(k), div(potential, fraction(k+1)))));
    }
    rows.push(b);
  }
  return rows;
}
export function prices() {
  const mu = fraction(32*654, 1000), order = 16;
  const rows = polynomials(order + 1);
  let slopeError = zero;
  for (let j = 1; j <= order; j += 2) {
    slopeError = add(slopeError, div(rows[j][1], mul(pow(fraction(2), j), pow(mu, j+1))));
  }
  const amplitude = div(one, mul(
    add(one, neg(div(potential, mul(fraction(4), pow(mu, 2))))),
    add(one, neg(slopeError))));
  let core = zero;
  rows[order+1].forEach((coefficient, k) => {
    const denominator = mul(pow(fraction(20), k), pow(mu, order+1-k));
    core = add(core, div(coefficient, denominator));
  });
  core = mul(div(amplitude, pow(fraction(2), order)), core);

  const firstOmitted = 132;
  let firstTailTerm = one;
  for (let k = 0; k < firstOmitted; k++) {
    const denominator = mul(add(fraction(k), fraction(2,3)), fraction(k+1));
    firstTailTerm = mul(firstTailTerm, max(fraction(1,2), div(fraction(273), denominator)));
  }
  const end = mul(fraction(2*4*33*2), firstTailTerm);
  const coreMomentum = mul(fraction(101,100), core);
  const endMomentum = mul(fraction(8*(2+2*(2*firstOmitted+2))), firstTailTerm);
  if (!lt(max(core, coreMomentum), fraction(19, 10n**14n)) ||
      !lt(max(end, endMomentum), fraction(1, 10n**17n))) throw Error("wave enclosure");
  const delta = max(end, core);
  const firstBorn = mul(fraction(2,3), mul(delta, add(fraction(2), delta)));
  return {
    minimumMu: upward(mu, 3), coreOrder: order, coreRatio: "1/20",
    coreEnvelope: upward(core, 23), endpointTermCount: firstOmitted,
    endpointEnvelope: upward(end, 24), covariantMomentumCore: upward(coreMomentum, 23),
    covariantMomentumEnd: upward(endMomentum, 24), scaledFirstBornL1Factor: upward(firstBorn, 23)
  };
}
if (typeof process !== "undefined" && process.argv[1]?.endsWith("amplitude-finite-cosecant-waves.mjs")) {
  console.log(JSON.stringify(prices(), null, 2));
}
