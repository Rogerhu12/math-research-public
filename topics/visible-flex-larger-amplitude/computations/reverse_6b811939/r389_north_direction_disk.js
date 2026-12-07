'use strict';
function northPolarFamily(A,base,j=4,nr=14,chart='C'){const disk=A.makeSpin(t=>base.spinMetric(t),j,nr,chart),R=base.r,g=base.gamma,a=-base.n[1]/R,n0=Array.from({length:j},(_,k)=>chart==='C'?(k===0?-a*(g+1)**2/4:0):(base.m[k]||0)/R);let last=null;
 function instance(v,model){const b=model.boundary(),n=b.n.slice(0,j+1).map(z=>R*z),m=b.mout.slice(0,j).map(z=>R*z);return {...base,n,m,mInput:v,model,cap:(radius=R)=>({metric:x=>radius*model.metric(x)/R,coeff:x=>model.coeff(x).map(r=>r.map(z=>z*R/radius)),KAt:x=>model.KAt(x)*(R/radius)**2})};}
 function fit(v){let z;try{z=disk.fit(v,last?.y||null);}catch(e){let y=null;for(let i=1;i<=12;i++){z=disk.fit(v.map(a=>i*a/12),y);y=z.y;}}last=z;return instance(v,z);}
 return {disk,n0,fit,instance};}
module.exports={northPolarFamily};
