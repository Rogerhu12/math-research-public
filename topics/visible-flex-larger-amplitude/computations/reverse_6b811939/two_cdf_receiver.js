'use strict';
const metric=require('./three_moment_polar_metric.js');
const {run,waist}=require('./three_moment_cauchy_circle.js');
const {rimTests}=require('./three_moment_circle_tests.js');

const R=.88,B=5.5,d=.09,cut=3*Math.PI/8,eps=.014,H=cut+d;
const mu=(cut-eps*H/2)/(1-eps), delta=H-mu,scale=R/(1+B/4);
const eta=u=>u<=-1?0:u>=1?1:1/(1+Math.exp(-2*u/(1-u*u)));
function density(phi) {
  const v=(1-eps)*eta((phi-mu)/delta)+eps*eta(2*phi/H-1);
  return scale*(1+B*v);
}
const changes=[...metric.softChanges,[.405,.428,-.4],[.52,.65,.4]];
const tauCut=.41894281547605106;
function read(Q=8192,N=3072,emitRim=false) {
  const g=metric.createMeridian(changes),info=g.summary(256);
  const whole=run(Q,N,'cut',1,{changes,tauCut},density);
  const w=waist(Q,density);
  const a=w[2],b=w[14*(Q/4)+3];
  const tests=rimTests(whole.rim.rows);
  let optical=0;const omega=R/(scale*(1+B)),root=info.zeroK.tau;
  for(let i=0;i<2048;i++) {const v=g.at(root*(i+.5)/2048);
    if(v.K<0)optical+=root/2048*v.r*Math.sqrt(-v.K)/Math.sqrt(omega**2-v.p**2);}
  if(!emitRim)delete whole.rim;
  return {Q,N,R,B,d,eps,H,mu,delta,scale,a,b,gap:a-b,shortHalfWidth:(Math.PI/2-H)/omega,
    tauCut,optical,metric:info,world:whole,tests};
}
module.exports={changes,tauCut,density,read};
if(require.main===module)console.log(JSON.stringify(read(Number(process.argv[2]||8192),Number(process.argv[3]||3072),process.argv[4]==='rim')));
