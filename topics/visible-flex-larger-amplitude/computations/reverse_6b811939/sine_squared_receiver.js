'use strict';
const {createMeridian,softChanges}=require('./three_moment_polar_metric.js');
const {run,waist}=require('./three_moment_cauchy_circle.js');
const {rimTests}=require('./three_moment_circle_tests.js');
const R=.88,B=5.5,d=.09,cut=3*Math.PI/8,alpha=.3,normalizationSteps=65536;
function raw(phi) {
  const u=(phi-cut)/d;
  const eta=u<=-1?0:u>=1?1:1/(1+Math.exp(-2*u/(1-u*u)));
  return 1+B*eta+alpha*Math.sin(phi)**2*(1-eta);
}
function integrate(fn) {
  const h=Math.PI/(2*normalizationSteps);let s=0,c=0;
  for(let j=0;j<=normalizationSteps;j++){
    const y=(j===0||j===normalizationSteps?1:j%2?4:2)*fn(j*h)-c,t=s+y;
    c=(t-s)-y;s=t;
  }return s*h/3;
}
const scale=R/(2/Math.PI*integrate(raw)),density=phi=>scale*raw(phi);
function read(Q=8192,N=3072,advance=true,emitRim=false) {
 const changes=advance?[...softChanges,[.405,.428,-.4],[.52,.65,.4]]:softChanges;
 const tauCut=advance?.41894281547605106:.4518025044302676;
 const a=scale*integrate(p=>raw(p)*Math.sin(p)),b=scale*integrate(p=>raw(p)*Math.cos(p));
 const world=run(Q,N,'cut',1,{changes,tauCut},density),tests=rimTests(world.rim.rows);
 if(!emitRim)delete world.rim;
 return {Q,N,advance,R,B,d,cut,alpha,normalizationSteps,scale,a,b,gap:a-b,
   diameterCeiling:5*(a-b),shortMaterialWidth:2*(Math.PI/2-cut-d)*(1+B)*scale/R,
   waistMaximumCurvature:1/scale,tauCut,metric:createMeridian(changes).summary(8192),world,tests};
}
module.exports={density,scale,read};
if(require.main===module)console.log(JSON.stringify(read(Number(process.argv[2]||8192),Number(process.argv[3]||3072),process.argv[4]!=='soft',process.argv[5]==='rim')));
