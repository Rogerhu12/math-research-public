'use strict';
// Rebuild one full Cartesian receiving boundary from independent polar and radial inputs.
// Layout: this file, r1390_actual_port.js, south_two_peak.js, south_pole_port.js,
// beside the south sources; reverse_6b811939 is a sibling directory.
const {makeSpin}=require('../reverse_6b811939/r389_inner_m_disk');
const {capMetric,fit,liftSpin}=require('./south_two_peak');
const {poleD}=require('./south_pole_port');
const {build,cut}=require('./r1390_actual_port');
const weights=[1.336719679932487,1.5955390821368434,2.0852540485768185,1.8035940837917204,0.8649277458647509,0.34749915383046737,0.2299757553036723];
const input={"R":1.1602048017001125,"p":-0.5272256742211793,"K":0.19013924404163388,"n":[0.7156806354630939,-0.6962148056666755,0.3875714094438504,-0.16582630050327474,0.09134534641605724,-0.0426991338132219,0.023973188957832802,-0.0011820270782868293],"m":[-0.3125410074187707,-0.18181159128552904,0.002705119605785607,-0.004885235438276413,-0.013735851268654498,0.004728764712777666,-0.010191854323742663]};
function run(kind,mode,Q){
 if(!['near','ordinary'].includes(kind)||!['n','m'].includes(mode))throw Error('expected near|ordinary and n|m');
 if(!Number.isSafeInteger(Q)||Q<8||(Q&(Q-1)))throw Error('Q must be a power of two');
 if(kind==='near'){const v={...input,n:input.n.slice(),m:input.m.slice()};v.n[1]=0;v.m[0]=0;return build(v,weights,mode,13,26,Q);}
 const metric=capMetric(input.R,input.p,input.K,{weights});let prev=null;
 for(const [j,nr] of [[7,17],[9,20],[11,23],[13,26]]){
   const data=Array.from({length:j},(_,k)=>(mode==='n'?input.n[k+1]:input.m[k])||0);
   const seed=prev&&liftSpin(metric,makeSpin,prev.cap,prev.j,prev.nr,j,nr);
   prev={cap:fit(makeSpin(metric,j,nr,mode),data,seed),j,nr};
 }
 return {mode,J:13,N:26,first:mode==='n'?input.n[1]:input.m[0],d:poleD(prev.cap),...cut(prev.cap,metric,.12,Q,180)};
}
if(require.main===module){const [kind,mode,q]=process.argv.slice(2);console.log(JSON.stringify(run(kind,mode,Number(q||(kind==='near'?256:512)))));}
module.exports={run,input,weights};
