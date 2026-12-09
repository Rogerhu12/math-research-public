// Standalone outward checks for the northern two-carrier secant and sine charge.
// All magnitudes are exact rationals. Only the displayed summary uses decimals.
function gcd(a, b) {
  while (b !== 0n) [a, b] = [b, a % b];
  return a < 0n ? -a : a;
}
function fraction(a, b = 1n) {
  if (b <= 0n) throw Error("nonpositive denominator");
  const g = gcd(a, b);
  return [a / g, b / g];
}
function q(value) {
  if (Array.isArray(value)) return value;
  const [whole, suffix = ""] = String(value).split(".");
  return fraction(BigInt(whole + suffix), 10n ** BigInt(suffix.length));
}
function add(a, b) {
  const [n, d] = q(a), [p, e] = q(b);
  return fraction(n * e + p * d, d * e);
}
function mul(a, b) {
  const [n, d] = q(a), [p, e] = q(b);
  return fraction(n * p, d * e);
}
function div(a, b) {
  const [n, d] = q(a), [p, e] = q(b);
  return fraction(n * e, d * p);
}
function pow(a, k) {
  const [n, d] = q(a);
  return fraction(n ** BigInt(k), d ** BigInt(k));
}
let checks = 0;
function lt(a, b, name) {
  const [n, d] = q(a), [p, e] = q(b);
  if (n * e >= p * d) throw Error(name);
  checks += 1;
}
function expLower(x) {
  let total = q(1), term = q(1);
  for (let k = 1; k <= 64; k += 1) {
    term = div(mul(term, x), k);
    total = add(total, term);
  }
  return total;
}
function secantCharge(m, M, B, C) {
  return div(mul(5, add(div(mul(M, C), 6), div(pow(B, 2), 4))), pow(m, 2));
}
const real = secantCharge(".9015611125", "1.139416560", "3.364", "5582");
const analytic = secantCharge(".809", "1.531", "28", "144000");
lt(real, 6539, "actual real label pole");
lt(analytic, 282209, "analytic label pole at common fixed s");
lt(div(282209, ".00028"), 1008000000, "real angular derivative");
const omega = q("4.59"), s0 = q(".0000038249"), theta = q(".000018");
lt(mul(omega, s0), theta, "common core angle");
const sincLower = add(1, mul(fraction(-1n, 6n), pow(theta, 2)));
const cosLower = add(1, mul(fraction(-1n, 2n), pow(theta, 2)));
const sine = div(mul(fraction(5n, 108n), pow(omega, 2)), pow(sincLower, 2));
lt(sine, "1.1", "regular sine term");
lt(div(1, cosLower), pow("1.000001", 6), "height amplitude");
lt(pow("1.000001", 2), 2, "pointwise sector disk");
// The constant raised to the sixth power bounds (5/216)/sinc(theta)/cos(theta)^(7/6).
const rate = q(".02315");
lt(pow(div(fraction(5n, 216n), sincLower), 6),
   mul(pow(rate, 6), pow(cosLower, 7)), "high-frequency amplitude difference");
const cases = [
  [22, "6.5410203", ".189191", ".4704", ".281209"],
  [24, "7.9273146", ".087344", "1.4253", "1.337956"],
  [26, "9.3136090", ".039683", "1.7747", "1.735017"]
];
for (const [k, logUpper, charge, leadingMargin, margin] of cases) {
  const J = 2n ** BigInt(k);
  const logArg = div(mul(s0, J), rate);
  lt(1, logArg, "interior splitting point");
  lt(logArg, expLower(logUpper), "upper logarithm, order " + k);
  const conjugated = add("6540.1", div(mul(fraction(17n, 60n), "1008000000"), J));
  const coeff = mul(mul(mul("4.000002", conjugated), rate), add("1.5", logUpper));
  // The positive factor left after division by J^(2/3) is compared by cubing.
  lt(pow(coeff, 3), mul(pow(charge, 3), pow(J, 2)), "two carriers, order " + k);
  const sum = add(margin, charge);
  if (sum[0] * q(leadingMargin)[1] !== q(leadingMargin)[0] * sum[1])
    throw Error("leading margin accounting, order " + k);
  checks += 1;
  console.log("J=2^" + k + " charge<" + charge + " retained margin>" + margin);
}
console.log("rational checks passed: " + checks);
