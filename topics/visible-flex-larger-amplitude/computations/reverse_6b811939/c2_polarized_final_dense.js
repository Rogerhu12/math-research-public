'use strict';
const F=require('./c2_polarized_cubic_fit'),V=require('./c2_polarized_continuation'),A=require('./c2_polarized_signed_axis'),M=require('./c2_polarized_final_movie'),E=require('./c2_polarized_fulltime_envelope'),T=require('./c2_polarized_time_curvature');
function dense(each){const w=F.word,D0=A.scan(V.frozen(w,w.b,240).w,w.b,192,true,1).D,s=T.envelope(10/D0,12,each),e=E.audit(w,36,4,each,240,108,12,s.observe,{D0});return {e,polynomial:s.result()};}
function run(emit=()=>{}){const m=M.run(emit,true,true);emit({ordinary:m.out,polynomial:m.bernstein});return dense(m.each);}
module.exports={run,dense};if(require.main===module)console.log(JSON.stringify(run(x=>console.log(JSON.stringify(x)))));