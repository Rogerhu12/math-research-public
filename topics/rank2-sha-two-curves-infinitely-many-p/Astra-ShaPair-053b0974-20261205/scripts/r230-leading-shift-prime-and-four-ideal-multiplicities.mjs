// Exhaust the real coordinates and the order generators in one shifted shell.
import assert from "node:assert/strict";

const shift = 25;
const index = 41;
const trace = shift * index;
const z = 16;
const prime = trace ** 2 - 3 * z ** 2;
assert.equal(prime, 1049857);
for (let divisor = 2; divisor * divisor <= prime; divisor++) {
  assert.notEqual(prime % divisor, 0);
}
assert.equal(prime % 12, 1);
assert.equal(trace % 125, shift);
assert.equal(z % 125, 16); // A unit at 5. The local unit used here is 16.
for (let lower = 1; lower <= shift; lower++) {
  const norm = lower * index;
  const bound = Math.floor(Math.sqrt(norm ** 2 / 3));
  const hits = [];
  for (let coordinate = -bound; coordinate <= bound; coordinate++) {
    if ((norm ** 2 - 3 * coordinate ** 2) % prime === 0) hits.push(coordinate);
  }
  assert.deepEqual(hits, lower === shift ? [-z, z] : []);
}

// Write X=(a+ic)/2 and Y=(b+id)/2. The order requires X+Y and 2Y integral.
let generators = 0;
const values = new Map();
const twiceBound = Math.floor(Math.sqrt(4 * trace));
const secondBound = Math.floor(Math.sqrt(4 * trace / 3));
for (let a = -twiceBound; a <= twiceBound; a++) {
  for (let c = -twiceBound; c <= twiceBound; c++) {
    for (let b = -secondBound; b <= secondBound; b++) {
      if ((a - b) % 2 !== 0) continue;
      const dSquared = (4 * trace - a*a - c*c - 3*b*b) / 3;
      if (dSquared < 0 || !Number.isInteger(Math.sqrt(dSquared))) continue;
      const root = Math.sqrt(dSquared);
      for (const d of new Set([root, -root])) {
        if ((c - d) % 2 !== 0 || Math.abs(c*b - a*d) !== 2*z) continue;
        const real = (a*a - c*c + 3*b*b - 3*d*d) / 4;
        const imag = (a*c + 3*b*d) / 2;
        assert.equal(real ** 2 + imag ** 2, prime);
        const key = [real, imag].join(",");
        values.set(key, (values.get(key) ?? 0) + 1);
        generators++;
      }
    }
  }
}
assert.equal(generators, 48);
assert.deepEqual([...values.keys()].sort(), ["-609,-824","-609,824","609,-824","609,824"]);
assert.deepEqual([...values.values()], [12,12,12,12]);
console.log({shift, index, prime, lowerShiftsExcluded: shift - 1, generators,
  gaussianValues: Object.fromEntries(values)});
