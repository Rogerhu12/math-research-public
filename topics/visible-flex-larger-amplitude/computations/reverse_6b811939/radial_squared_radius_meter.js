'use strict';

// Each positive-radius row is {s,r,p,K,points}; p=dr/ds, K=-r''/r are
// the TARGET radial metric jets; uniform material q, or positive point.weight.
// U=X_s, V=X_q/r, A=X_ss, B=X_sq/r, C=X_qq/r^2 are ordinary WORLD partials.
// Use one fixed world centre for the whole half body. Check the poles separately.
const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2];
const cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]];
function meter(stations,o=[0,0,0]){
  return stations.map(({s,r,p,K,points})=>{
    if(!(r>0 && points.length>0))throw Error('expected a positive regular latitude');
    let W=0,H=0,Z=0,lo=Infinity,alo=Infinity,ahi=-Infinity,gram=0;
    const field=points.map(({X,U,V,A,B,C,weight=1})=>{
      if(!(weight>0))throw Error('nonpositive angle weight');
      const Y=X.map((v,i)=>v-o[i]),u=dot(Y,U),v=dot(Y,V),h=dot(Y,Y)-u*u-v*v;
      const a=dot(U,U)+dot(Y,A)-1;
      const b=dot(U,V)+dot(Y,B)-p*v/r;
      const c=dot(V,V)+dot(Y,C)+p*u/r-1;
      const z=a*c-b*b,n=cross(U,V),sigma=dot(Y,n)/Math.hypot(...n);
      if(![h,z,sigma].every(Number.isFinite))throw Error('nonfinite physical jets');
      const e=dot(U,U)-1,g=dot(V,V)-1,f=dot(U,V);
      gram=Math.max(gram,Math.abs((e+g)/2)+Math.hypot((e-g)/2,f));
      W+=weight;H+=weight*h;Z+=weight*z;lo=Math.min(lo,h);
      alo=Math.min(alo,sigma);ahi=Math.max(ahi,sigma);return [z,h,weight];
    });
    const targetMean=(Z-K*H)/W,kn=H>0?Z/H:null;
    let sup=0,fluct=0,newSup=0,sq=0;
    for(const [z,h,w] of field){
      const e=z-K*h;sup=Math.max(sup,Math.abs(e));fluct=Math.max(fluct,Math.abs(e-targetMean));
      if(kn!==null){const a=z-kn*h;newSup=Math.max(newSup,Math.abs(a));sq+=w*a*a;}
    }
    return {s,r,p,K,minSupportSquared:lo,meanSupportSquared:H/W,actualSignedSupport:[alo,ahi],
      gram,targetMean,targetSup:sup,targetNonmeanSup:fluct,meanCorrectedK:kn,
      meanCorrectedRpp:kn===null?null:-r*kn,correctedSup:kn===null?null:newSup,
      correctedRMS:kn===null?null:Math.sqrt(sq/W)};
  });
}
module.exports={meter};
