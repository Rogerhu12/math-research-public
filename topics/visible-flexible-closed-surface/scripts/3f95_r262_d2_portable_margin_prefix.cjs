'use strict';

// This is a deterministic finite arithmetic replay, whose output is accepted
// only when both complete pre-existing coefficient hashes are exactly matched.
const fs = require('node:fs');
const path = require('node:path');
const exporter = require('./3f95_r262_d2_margin_prefix_export.cjs');

function trigonometricValues() {
  const unit = 1n << 220n;
  function inverseTangent(denominator) {
    let term = unit / denominator, sum = 0n;
    for (let i = 0n; term; i++) {
      sum += (i % 2n ? -term : term) / (2n * i + 1n);
      term /= denominator * denominator;
    }
    return sum;
  }
  const pi = 16n * inverseTangent(5n) - 4n * inverseTangent(239n);
  const quadrant = pi / 2n;
  const bits = new DataView(new ArrayBuffer(8));
  function scaledDyadic(x) {
    bits.setFloat64(0, x);
    const word = bits.getBigUint64(0);
    const exponent = Number((word >> 52n) & 2047n);
    if (exponent === 0) throw Error('unexpected subnormal trigonometric argument');
    let mantissa = (word & ((1n << 52n) - 1n)) | (1n << 52n);
    if (word >> 63n) mantissa = -mantissa;
    return mantissa << BigInt(exponent - 1023 - 52 + 220);
  }
  const cache = new Map();
  return function values(x) {
    if (Math.abs(x) < 2 ** -30) return [x, 1, x];
    if (!Number.isFinite(x) || Math.abs(x) > 1048576) throw Error('argument outside the physical replay');
    if (cache.has(x)) return cache.get(x);
    const point = scaledDyadic(x);
    const index = (point + (point < 0n ? -quadrant / 2n : quadrant / 2n)) / quadrant;
    const reduced = point - index * quadrant, square = reduced * reduced / unit;
    let sa = reduced, ca = unit, sin = sa, cos = ca;
    for (let j = 1n; j <= 50n; j++) {
      sa = -(sa * square) / unit / ((2n * j) * (2n * j + 1n));
      ca = -(ca * square) / unit / ((2n * j) * (2n * j - 1n));
      sin += sa; cos += ca;
      if (!sa && !ca) break;
    }
    const j = Number((index % 4n + 4n) % 4n);
    const s = [sin,cos,-sin,-cos][j], c = [cos,-sin,-cos,sin][j];
    if (c === 0n) throw Error('undefined tangent in the finite replay');
    const result = [Number(s)/Number(unit), Number(c)/Number(unit), Number(s*unit/c)/Number(unit)];
    if (cache.size >= 131072) cache.clear();
    cache.set(x, result);
    return result;
  };
}

function loadFrozen(name, getDependency, math) {
  const filename = path.join(__dirname, name);
  const module = {exports:{}};
  const initialize = Function('module', 'require', 'Math', fs.readFileSync(filename, 'utf8'));
  initialize(module, getDependency, math);
  return module.exports;
}

function installPortableMath(math=Math) {
  const values = trigonometricValues();
  for (const [index,name] of ['sin','cos','tan'].entries()) math[name] = x => values(x)[index];
  return math;
}

function replay(directory) {
  const math = installPortableMath(Object.create(Math));
  const modules = new Map();
  const dependency = name => {
    if (name === './3f95_r262_d2_planar_band_observe.cjs') return require(name);
    if (!modules.has(name)) throw Error('unregistered replay dependency ' + name);
    return modules.get(name);
  };
  for (const name of ['3f95_short_waist_d2_periodic_cauchy_positions.cjs',
                     '3f95_r262_d2_planar_band_field.cjs',
                     '3f95_root_material_margin_d2_band.cjs',
                     '3f95_root_material_margin_d2_prefix.cjs']) {
    modules.set('./' + name, loadFrozen(name, dependency, math));
  }
  exporter.main(directory, dependency('./3f95_root_material_margin_d2_prefix.cjs'),
                dependency('./3f95_root_material_margin_d2_band.cjs'), true);
}

if (require.main === module) {
  if (process.argv.length !== 3) throw Error('output directory required');
  replay(process.argv[2]);
}

module.exports = { trigonometricValues, installPortableMath, replay };
