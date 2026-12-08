'use strict';
const M=require('./c2_polarized_guard_movie'),F=require('./c2_polarized_cubic_fit'),E=require('./c2_polarized_fulltime_exchange'),G=require('./c2_polarized_continuous_case'),T=require('./c2_polarized_fulltime_envelope'),C=require('./c2_polarized_time_curvature');
function run(emit=()=>{},allTrials=false,keep=false){
 const original=M.run(emit,true),base=original.each,pass=allTrials?[2,3,4,1]:[2];let chosen;
 for(let k of pass){const [u,x]=base[k],z=E.fit(F.word,36,4,u,x,6,80,32),a=F.audit(F.word,36,4,120,54,u,z.x,original.ret.D0);if(k===2)chosen=z.x;
 emit({trial:k,attempts:z.hist.length,G:a.G,CD:a.CD});}
 const stable=G.run(emit,original),a=stable.each.map(([u,x],k)=>[u,k===2?chosen:x]);
 const test=C.envelope(10/original.ret.D0,12,a),out=T.audit(F.word,36,4,a,120,54,12,test.observe);
 return {out,bernstein:test.result(),...(keep?{each:a}:{})};
}
module.exports={run};if(require.main===module)console.log(JSON.stringify(run(x=>console.log(JSON.stringify(x)),process.argv.includes('--all-trials'))));