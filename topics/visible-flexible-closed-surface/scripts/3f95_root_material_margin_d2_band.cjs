'use strict';

// One fixed finite R395 outer-band position field, with a larger real
// material displacement margin. Refining observer arguments never changes it.
const original=require('./3f95_r262_d2_planar_band_field.cjs');
const observer=require('./3f95_r262_d2_planar_band_observe.cjs');
const amplitudes=Object.freeze([.29073,.20,-.01435,.00008]);
const registered='0794feadba4ff5329b44aac1698a2b74bee83e206838422fbf2ca7a612591f1e';

function build() {
  const body=original.build(Array.from(amplitudes),96,224,.54);
  return {...body,angularCutoff:40,
    rows:body.rows.map(row=>row.map(axis=>axis.map(values=>values.slice(0,41))))};
}

if(require.main===module) {
  const body=build();
  const coefficientSHA=observer.coefficientDigest(body);
  const angularSamples=Number(process.argv[2]||1024);
  const radialFactor=Number(process.argv[3]||4);
  const shift=Number(process.argv[4]||.5);
  console.log(JSON.stringify({
    coefficientSHA,registered,registered_coefficient_match:coefficientSHA===registered,
    angularCutoff:40,continuous_certificate:false,closed_surface:false,
    ...observer.observe(body,angularSamples,radialFactor,shift)
  }));
}

module.exports={build,amplitudes,registered};
