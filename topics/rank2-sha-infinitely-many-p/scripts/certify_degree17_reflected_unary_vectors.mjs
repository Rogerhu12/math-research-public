// Exact finite checks for the degree-17, type-5 unary square.
import assert from "node:assert/strict";

const mod = (a, n) => ((a % n) + n) % n;
const chi = (r) => [0, 1, 0, 1, 0, -1, 0, -1][mod(r, 8)];
function addRoot64(coeffs, exponent, multiple) {
  const k = mod(exponent, 64);
  coeffs[k % 32] += k < 32 ? multiple : -multiple;
}
for (let h = 0; h < 32; h++) {
  const coeffs = Array(32).fill(0);
  for (const r of [1, 3, 5, 7]) {
    addRoot64(coeffs, -51 * (h*h + 4*r*r) - 408*h*r, chi(r));
  }
  if (h % 2 === 0) addRoot64(coeffs, -8, -4 * chi(h/2));
  assert(coeffs.every(x => x === 0));
}
for (let a = 0; a < 16; a++) {
  const coeffs = Array(32).fill(0);
  for (const r of [1, 3, 5, 7]) {
    if (mod(a-r, 4) === 0) {
      addRoot64(coeffs, -561*(a*a+r*r)-1326*a*r, chi(r));
    }
  }
  addRoot64(coeffs, 0, -chi(a));
  addRoot64(coeffs, 16, chi(a));
  assert(coeffs.every(x => x === 0));
}
// The chirp separates into moduli 16 and 17; all arguments below are
// exponents of e_272. The quadratic character of 2 on an odd residue is
// (-1)^((l^2-1)/8).
for (let l = 1; l < 272; l += 2) {
  assert.equal(mod(l*l - (17 + 136*((l*l-1)/8) - 16*l*l), 272), 0);
}

const F = (a) => mod(a, 17);
const indices = Array.from({length: 17}, (_, k) => k);
const squares = new Set(indices.slice(1).map(x => F(x*x)));
const legendre = (x) => F(x) === 0 ? 0 : squares.has(F(x)) ? 1 : -1;
const inverse = (x) => indices.find(i => F(x*i) === 1);
const elements = indices.flatMap(x =>
  indices.filter(y => F(x*x+3*y*y) === 1).map(y => [x,y]));
assert.equal(elements.length, 18);
const multiply = ([x,y], [u,v]) => [F(x*u-3*y*v), F(x*v+y*u)];
const exponent = ([x,y], a,b) => F(3*inverse(y)*(x*(a*a+b*b)-2*a*b));
const noncentral = elements.filter(([,y]) => y !== 0);
for (const g of noncentral) {
  for (const h of noncentral) {
    const product = multiply(g,h);
    for (const a of indices) {
      for (const c of indices) {
        // 17 times W(g)W(h) - 17 times W(gh) in Z[zeta_17].
        const coeffs = Array(17).fill(0);
        for (const b of indices) {
          const phase = F(exponent(g,a,b) + exponent(h,b,c));
          coeffs[phase] += legendre(g[1] * h[1]);
        }
        if (product[1] === 0) {
          if (F(product[0]*a) === c) coeffs[0] -= 17;
        } else {
          const phase = exponent(product,a,c);
          for (const t of indices) {
            // sqrt(17) is the positive classical quadratic Gauss sum.
            coeffs[F(phase+t)] += legendre(product[1]) * legendre(t);
          }
        }
        assert(coeffs.every(x => x === coeffs[0]));
      }
    }
  }
}
// The noncentral trace is -quadratic-character(g). Thus the representation
// restricts to the regular representation of T minus its quadratic character.
const torusSquares = new Set(elements.map(g => multiply(g,g).join(",")));
for (const g of noncentral) {
  const trace = -legendre(6*(g[0]-1));
  assert.equal(trace, torusSquares.has(g.join(",")) ? -1 : 1);
}
console.log("dyadic generators, CRT chirp, and all 17-adic noncentral torus products and traces verified");
