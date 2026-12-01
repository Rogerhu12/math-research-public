'use strict';

// The independent prefix builder and the full source must agree on every
// stored double, including signed zero. Both byte digests identify this run.
const prefix = require('./3f95_root_material_margin_d2_prefix.cjs');
const full = require('./3f95_root_material_margin_d2_band.cjs');
const observer = require('./3f95_r262_d2_planar_band_observe.cjs');
const pack = require('./3f95_r262_d2_planar_band_export.cjs');

function main(directory, prefixSource=prefix, fullSource=full, literal=false) {
  const physical = prefixSource.build();
  const parent = fullSource.build();
  const parentSHA = observer.coefficientDigest(parent);
  if (literal && (parentSHA !== full.registered ||
      observer.coefficientDigest(physical) !== prefix.registered)) {
    throw Error('portable trig did not reproduce both registered physical archives: ' +
      parentSHA + ' / ' + observer.coefficientDigest(physical));
  }
  let count = 0;
  if (physical.panels !== 216 || parent.panels !== 224 ||
      physical.n !== 96 || physical.angularCutoff !== 40) throw Error('unregistered layout');
  for (let row = 0; row <= physical.panels; row++) {
    if (physical.knots[row] !== parent.knots[row]) throw Error('different material knot');
    for (let axis = 0; axis < 3; axis++) for (let order = 0; order < 3; order++) {
      const a = physical.rows[row][axis][order], b = parent.rows[row][axis][order];
      if (a.length !== 41 || b.length !== 41) throw Error('different angular cutoff');
      for (let k = 0; k < a.length; k++) {
        if (!Object.is(a[k], b[k])) throw Error('prefix differs from source polynomial');
        count++;
      }
    }
  }
  if (count !== 80073) throw Error('different coefficient count');
  const result = pack.exportField(physical, 'material-margin-prefix-216', directory, 40, {
    source_panels: 224, source_angular_samples: 96, source_angular_cutoff: 40,
    parent_coefficient_sha256: parentSHA, verified_source_coefficients: count
  });
  console.log(JSON.stringify({...result, parentSHA, registered:prefix.registered,
    exact_registered:result.coefficientSHA===prefix.registered, compared_doubles:count,
    expected_material_cut:physical.end, payload_bytes:result.bytes}));
}

if (require.main === module) {
  if (process.argv.length !== 3) throw Error('output directory required');
  main(process.argv[2]);
}

module.exports = { main };
