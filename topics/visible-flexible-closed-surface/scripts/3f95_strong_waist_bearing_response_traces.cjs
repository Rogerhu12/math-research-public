'use strict';
// Rebuild the exact R464 coefficient arrays for the closed-return experiment.
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs');
const H=require('./3f95_strong_waist_equator_bearing_physical.cjs');
const Q=require('./3f95_strong_waist_equator_bearing_continuous_gram.cjs');
const P=require('./3f95_strong_waist_bearing_spacetime_production.cjs');
const fs=require('node:fs'),pth=require('node:path'),crypto=require('node:crypto');
function run(out,b4=.015,b8=0){
 fs.mkdirSync(out,{recursive:true});let first,seam;const ids=[],model=C.shooting();
 for(const side of [-1,1]){
  const opt={end:.64,N:256,M:80,degree:103,cells:65,sub:12,b4,b8,six:0};
  const fields=Array.from({length:17},(_,k)=>H.produce(model,(1-Math.cos(Math.PI*k/16))/2,side,opt));
  const trace=Q.timeTrace(fields),h=crypto.createHash('sha256'),fd=fs.openSync(pth.join(out,'trace-'+side+'.bin'),'w');
  try{
   for(const node of trace)for(const time of node)for(const der of time)for(const axis of der){
    const raw=Buffer.from(axis.buffer,axis.byteOffset,axis.byteLength);h.update(raw);fs.writeSync(fd,raw);
   }
  }finally{fs.closeSync(fd);}
  ids.push(h.digest('hex'));
  if(side===-1)first=trace[0];else seam=P.compareSeams(first,trace[0],.36/65,103);
 }
 const expected=['ed48d7a8020ee7eb9476977d505ebe6d292dbcc4ac2f9c311621618eab7f49d6','cc67bf3165f05bcf44013f096662665bb20875267ce6fceae96ac310fb04d75f'];
 const result={shape:[66,17,3,3,207],ids,metric:'b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db',b4,b8,registered:ids.every((v,i)=>v===expected[i]),model,seam};
 fs.writeFileSync(pth.join(out,'parents.json'),JSON.stringify(result,null,2)+'\n');return result;
}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run(process.argv[2],...process.argv.slice(3).map(Number))));