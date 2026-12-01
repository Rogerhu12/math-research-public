'use strict';

// Generated coefficient data stay in the caller's output directory.
const fs=require('node:fs');
const path=require('node:path');
const crypto=require('node:crypto');
const producer=require('./3f95_r262_d2_planar_band_field.cjs');
const observer=require('./3f95_r262_d2_planar_band_observe.cjs');

function exportBody(name, n, panels, directory) {
  if(!Object.hasOwn(producer.cases,name)) throw Error('unrecognized case');
  const body=producer.build(producer.cases[name],n,panels,.54);
  return exportField(body, name, directory);
}

function exportField(body, name, directory, degree=body.n/2, provenance={}) {
  const n=2*degree, panels=body.panels;
  const count=body.rows.length*9*(degree+1);
  const bytes=Buffer.alloc(count*8);
  let i=0;
  for(const row of body.rows) for(const xyz of row) for(const derivative of xyz) {
    if (derivative.length !== degree+1) throw Error('unexpected Fourier degree');
    for(const value of derivative) {bytes.writeDoubleLE(value,i); i+=8;}
  }
  const digest=crypto.createHash('sha256').update(bytes).digest('hex');
  if (digest!==observer.coefficientDigest(body)) throw Error('coefficient layout');
  const header={
    ...provenance,
    schema:'R395-D2-world-P-Pv-Pvv-at-fixed-radial-knots-v1',
    target:'R395-original-angular-mean-and-original-inner-marks',
    registration:'constant speed material u',case:name,n,panels,
    amplitudes:body.c,knots:body.knots,sha256:digest,
    equator:{vertical_speed:'391/160',vertical_acceleration:'5/2'}
  };
  fs.mkdirSync(directory,{recursive:true});
  fs.writeFileSync(path.join(directory,'pva.f64le'),bytes);
  fs.writeFileSync(path.join(directory,'identity.json'),JSON.stringify(header)+'\n');
  return {case:name,n,panels,coefficientSHA:digest,bytes:i};
}
if(require.main===module) {
  if(process.argv.length!==6) throw Error('case angles panels output-directory');
  console.log(JSON.stringify(exportBody(process.argv[2],Number(process.argv[3]),
    Number(process.argv[4]),process.argv[5])));
}
module.exports={exportBody,exportField};
