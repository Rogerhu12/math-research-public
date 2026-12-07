// Verify the selected order-six endpoint of E': y^2 = x^3 - 648 over F_71.
'use strict';
const prime = 71;
const mod = value => ((value % prime) + prime) % prime;
function inverse(value) {
  for (let candidate = 1; candidate < prime; candidate += 1) {
    if (mod(value * candidate) === 1) return candidate;
  }
  throw new Error('zero denominator');
}
function add(left, right) {
  if (left === null) return right;
  if (right === null) return left;
  const [x, y] = left;
  const [u, v] = right;
  if (x === u && mod(y + v) === 0) return null;
  const slope = x === u ? mod(3 * x * x * inverse(2 * y)) : mod((v - y) * inverse(u - x));
  const newX = mod(slope * slope - x - u);
  return [newX, mod(slope * (x - newX) - y)];
}
function multiply(point, scalar) {
  let result = null;
  for (let index = 0; index < scalar; index += 1) result = add(result, point);
  return result;
}
function equal(label, actual, expected) {
  if (JSON.stringify(actual) !== JSON.stringify(expected)) {
    throw new Error(label + ': ' + JSON.stringify(actual) + ' instead of ' + JSON.stringify(expected));
  }
}
const q = [mod(97), mod(-955)];
equal('curve equation', mod(q[1] ** 2 - q[0] ** 3 + 648), 0);
const t = multiply(q, 4);
equal('4Q', t, [8, 19]);
equal('2T', multiply(t, 2), [29, 58]);
equal('3T', multiply(t, 3), [36, 0]);
equal('6T', multiply(t, 6), null);
const [x, y] = t;
const w = mod(y * y * inverse(mod(x ** 3)));
const h = mod((9 - 8 * w) * (1 - w) * inverse(w));
const hW = mod(8 - 9 * inverse(mod(w * w)));
const dW = mod(6 * 648 * y * inverse(mod(x ** 4)));
equal('W', w, 43);
equal('h', h, 30);
equal('dh/dW', hW, 5);
if (mod(hW * dW * inverse(h)) === 0) throw new Error('shallow derivative vanishes');
console.log('E24 fixed six-torsion calibration passed; Dlog h(T) mod 71 =', mod(hW * dW * inverse(h)));
