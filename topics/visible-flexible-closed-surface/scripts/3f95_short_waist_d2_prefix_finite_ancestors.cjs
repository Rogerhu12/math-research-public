'use strict';

const fs=require('node:fs'),path=require('node:path');
const producer=require('./3f95_short_waist_d2_prefix_closed_production.cjs');
const finite=require('./3f95_short_waist_d2_prefix_finite.cjs');

const [band,out]=process.argv.slice(2);
const {body,stages,record}=producer.run(band,path.join(out,'child'));
if(record.finite_field!=='f6d0bf19c409a461fbdebc2b199744a053acc02fa35ea12fde07ae835733e19d')
  throw Error('actual regenerated finite field differs from R445: '+record.finite_field);
for(let i=0;i<stages.length;i++){
  const st=stages[i],mode=i?6:4,radial=i?17:12;
  finite.write(finite.build(body,st.controls,mode,radial),path.join(out,'ancestor-'+i),
               st.record.field,record.original_band,mode,radial);
}
// A small lossless list of genuinely selected numerical controls enables
// direct recovery of this position without a new optimization.
const c=fs.readFileSync(path.join(out,'child','controls.f64le'));
console.log(JSON.stringify({stage:'R445-selected-controls',sha256:record.controls,
  finite_field:record.finite_field,length:c.length/8,base64_f64le:c.toString('base64')}));
