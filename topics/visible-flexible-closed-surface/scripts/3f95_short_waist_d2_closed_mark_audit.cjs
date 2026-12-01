'use strict';
const model=require('./3f95_short_waist_d2_full_complement.cjs');
const steps=require('./3f95_short_waist_d2_closed_position_steps.cjs');
function observe(c) {
  const phases=[0,.273,Math.PI/2],tests=[];
  for(const h of phases) {
    let tested=0,maxGram=0,maxK=0,minNZ=1,labels=new Set();
    for(const d of [-.0018,-.0009,0,.0009,.0018]) {
      const n=48,offset=(d-h)*n/(2*Math.PI);
      const spec={...steps.fixed,angles:n,offset,flatSamples:120,junctions:4};
      const pack=model.full(spec);
      pack.tables=pack.tables.filter(x=>(x.chart===1||x.chart===4)&&Math.abs(x.r-1.01)<.003005);
      const points=steps.prepare(pack,4,17,n,offset);
      for(const s of points.data) {
        const centers=s.chart===4?[0,2*Math.PI/3,4*Math.PI/3]:[0];
        const label=centers.findIndex(a=>(s.rad-1.01*Math.cos(s.theta+h-a))**2+(1.01*Math.sin(s.theta+h-a))**2<.003**2);
        if(label<0)continue;
        const v=steps.sample(s,c,h);tested++;maxGram=Math.max(maxGram,v.gram);
        maxK=Math.max(maxK,v.K);minNZ=Math.min(minNZ,Math.abs(v.nn[2]));labels.add(s.chart+':'+label);
      }
    }
    if(labels.size!==4||tested<100)throw Error('four material discs not all sampled');
    tests.push({h,tested,labels:labels.size,maxGram,maxK,min_abs_normal_z:minNZ});
  }
  return tests;
}
if(require.main===module) {
  const fs=require('node:fs'),raw=fs.readFileSync(process.argv[2]);
  if(raw.length!==126*8)throw Error('126 actual position coefficients required');
  const c=Array.from({length:126},(_,i)=>raw.readDoubleLE(8*i));
  console.log(JSON.stringify({sha256:require('node:crypto').createHash('sha256').update(raw).digest('hex'),marks:observe(c)},null,2));
}
module.exports={observe};