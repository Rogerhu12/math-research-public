'use strict';
const {waist}=require('./three_moment_cauchy_circle.js');
const R=.88,Kmax=2.0561,epsilon=.008;
const eta=u=>u<=-1?0:u>=1?1:1/(1+Math.exp(-2*u/(1-u*u)));
function definition(C=3.4,d=.15){
 const lo=1/C,hi=C/Kmax,theta=Math.PI/2*(hi-R)/(hi-lo),H=theta+d,
       mu=(theta-epsilon*H/2)/(1-epsilon),delta=H-mu;
 if(!(Number.isFinite(C)&&Number.isFinite(d)&&delta>0&&lo<R&&R<hi&&mu>delta&&H<Math.PI/2))throw Error('transition outside quadrant');
 const density=phi=>lo+(hi-lo)*((1-epsilon)*eta((phi-mu)/delta)+epsilon*eta(2*phi/H-1));
 return {C,d,lo,hi,theta,H,mu,delta,density};
}
function read(C=3.4,d=.15,Q=4096){
 if(!Number.isInteger(Q)||Q<8||Q%4)throw Error('Q must be a multiple of four, at least eight');
 const w=definition(C,d),z=waist(Q,w.density),coefficients=Array(10).fill(0);
 for(let i=0;i<Q;i++)for(let j=0;j<10;j++)coefficients[j]+=z[14*i]*Math.cos(4*j*Math.PI*i/Q)*(j?2:1)/Q;
 const a=z[2],b=z[14*(Q/4)+3];
 return {R,Kmax,epsilon,Q,normalAnglePanels:32768,...w,density:undefined,a,b,gap:a-b,
   materialDiameterCeiling:5*(a-b),shortMaterialWidth:2*(Math.PI/2-w.H)*w.hi/R,
   normalCurvatureCosineCoefficients:coefficients};
}
module.exports={definition,read};
if(require.main===module)console.log(JSON.stringify(read(Number(process.argv[2]||3.4),Number(process.argv[3]||.15),Number(process.argv[4]||4096))));
