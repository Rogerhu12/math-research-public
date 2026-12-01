'use strict';

// Exact coefficient restriction of the registered 0794 finite field.
// This does not re-integrate the Cauchy equation on a new angular grid.
const parent=require('./3f95_root_material_margin_d2_band.cjs');
const observer=require('./3f95_r262_d2_planar_band_observe.cjs');
const registered='9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e';

function build() {
  const full=parent.build(),panels=216;
  return {...full,panels,end:full.knots[panels],
    knots:full.knots.slice(0,panels+1),
    metricState:full.metricState.slice(0,panels+1),
    rows:full.rows.slice(0,panels+1)};
}

if(require.main===module) {
  const body=build(),coefficientSHA=observer.coefficientDigest(body);
  console.log(JSON.stringify({coefficientSHA,registered,
    registered_coefficient_match:coefficientSHA===registered,
    parent_coefficientSHA:parent.registered,
    exact_original_polynomial_restriction:true,
    continuous_certificate:false,closed_surface:false,
    ...observer.observe(body,Number(process.argv[2]||1024),
                       Number(process.argv[3]||4),Number(process.argv[4]||.5))}));
}

module.exports={build,registered,parentRegistered:parent.registered};
