'use strict';
const model=require('./3f95_short_waist_d2_full_complement.cjs');
const steps=require('./3f95_short_waist_d2_closed_position_steps.cjs');
function observe(c,base=steps.fixed,m=4,k=17) {
  const phases=[0,.273,Math.PI/2],tests=[];
  for(const h of phases) {
    let tested=0,maxGram=0,maxK=0,minNZ=1,labels=new Set();
    for(const d of [-.0018,-.0009,0,.0009,.0018]) {
      const n=96,offset=(d-h)*n/(2*Math.PI);
      const spec={...base,angles:n,offset,flatSamples:120,junctions:4};
      const pack=model.full(spec);
      pack.tables=pack.tables.filter(x=>(x.chart===1||x.chart===4)&&Math.abs(x.r-1.01)<.003005);
      const points=steps.prepare(pack,m,k,n,offset);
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
  const prefix=require('./3f95_root_material_margin_d2_prefix.cjs');
  const setup=require('./3f95_short_waist_d2_fixed_prefix_positions.cjs');
  const kernel=require('./3f95_r262_d2_planar_band_observe.cjs');
  const body=prefix.build();if(kernel.coefficientDigest(body)!==prefix.registered)throw Error('216-cut identity');
  const fs=require('node:fs'),raw=fs.readFileSync(process.argv[2]);
  const m=Number(process.argv[3]||4),k=Number(process.argv[4]||12);
  const count=steps.prepare({tables:[],S:1},m,k,24).cols.length;
  if(raw.length!==count*8)throw Error('wrong number of position coefficients');
  const c=Array.from({length:count},(_,i)=>raw.readDoubleLE(8*i));
  console.log(JSON.stringify({sha256:require('node:crypto').createHash('sha256').update(raw).digest('hex'),marks:observe(c,setup.section(body),m,k)},null,2));
}
module.exports={observe};