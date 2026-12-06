/* Signed low physical moments and the actual Gauss-area projection.
 * Reuses the full actual F time models and the current Green sampling clock.
 * The already certified R497 maximum residual is not rerun as a gate.
 */
import {I,Z,U,add,sub,mul,div,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {timeBallAlgebra,upper as up} from './2026-12-06-e68bc6c3-R487-green-time-ball.mjs';
import {sampleAngularTimeModel} from './2026-12-06-e68bc6c3-R487-green-cubic-trial.mjs';
import {certifiedComplexDFT} from './2026-12-06-e68bc6c3-R487-certified-physical-angular-dft.mjs';
export function makeSignedPhysicalFieldObserver(endTime,observer,{size=1024,maximumMode=7}={}){
 const O=6,B=timeBallAlgebra(O),T=endTime,a=I(.43),warp=[U],alias=[];
 for(let j=1;j<=220;j++)warp.push(mul(warp[j-1],scale(a,-1)));
 for(let j=0;j<=maximumMode;j++)alias.push(toFloat(mul(I('.0000002'),div(add(exp(scale(I('.017'),-size+j)),exp(scale(I('.017'),-size-j))),sub(U,exp(scale(I('.017'),-size))))))[1]);
 let basis=null,area=Z,southU=null,northU=null,leaves=0,maxAlias=Math.max(...alias),maxMomentError=0;
 const sum=v=>{let z=0;for(const x of v)z=up(z+x);return z;};
 function at(sample,k){const c=new Float64Array(O+1);for(let n=0;n<sample.powers.length;n++)c[n]=sample.powers[n][k];return B.make(c,typeof sample.error==='number'?sample.error:sample.error[k]);}
 function scalar(q){return B.fromIntervals(q.l.map((r,k)=>[r[0],q.h[k][0]]),q.error[0]);}
 function endpoint(q,s){let z=Z;for(let k=0;k<q.l.length;k++){let v=[I(q.l[k][0])[0],I(q.h[k][0])[1]];if(s<0&&k%2)v=scale(v,-1);z=add(z,v);}const e=I(q.error[0]);return add(z,[-e[1],e[1]]);}
 function observe(l,r,F,cache){
  if(!F.F)throw Error('actual residual model required for signed moments');
  if(!basis){
   const big=cache.basis,step=big.size/size;if(!Number.isInteger(step))throw Error('incompatible physical sample grids');
   const subset=row=>Float64Array.from({length:size},(_,j)=>row[j*step]);
   basis={...big,size,C:big.C.map(subset),S:big.S.map(subset),wr:subset(big.wr),wi:subset(big.wi),we:subset(big.we)};
  }
  const step=cache.basis.size/size,fs=sampleAngularTimeModel(F.F,basis,O),wi=scalar(F.wi2),areaWeight=B.inverse(wi),
   out=Array.from({length:O+1},()=>new Float64Array(size)),errors=new Float64Array(size);
  for(let i=0;i<size;i++){
   const k=i*step,v=B.scale(at(cache.V,k),2),p=at(cache.P,k),va=at(cache.VA,k),
    W=B.subtract(v,B.multiply(wi,B.add(B.multiply(p,p),B.multiply(va,va)))),ir=B.sqrtInverse(W),
    factor=B.multiply(areaWeight,B.multiply(ir,B.multiply(ir,ir))),f=B.multiply(at(fs,i),factor);
   for(let k=0;k<=O;k++)out[k][i]=f.c[k];errors[i]=f.e;
  }
  const df=out.map(row=>certifiedComplexDFT(basis,row)),meanError=up(sum(errors)/size),
   lo=Array.from({length:O+1},()=>new Float64Array(maximumMode+1)),hi=lo.map(()=>new Float64Array(maximumMode+1)),error=new Float64Array(maximumMode+1);
  for(let j=0;j<=maximumMode;j++){
   let e=up(meanError+alias[j]);for(let k=0;k<=O;k++){lo[k][j]=hi[k][j]=df[k].re[j];e=up(e+df[k].er[j]);}error[j]=e;maxMomentError=Math.max(maxMomentError,e);
  }
  observer.add(l,r,{l:lo,h:hi,error});
  // Exact Mobius push-forward mean: <cos(jy)>=(-a)^j.
  let fm=B.constant(0);
  for(let j=0;j<=F.F.degree;j++){
   const row=B.fromIntervals(F.F.l.map((rr,k)=>[rr[j],F.F.h[k][j]]),F.F.error[j]),w=toFloat(warp[j]),mid=(w[0]+w[1])/2,rad=up(Math.max(mid-w[0],w[1]-mid)),z=B.scale(row,mid);
   z.e=up(z.e+rad*B.norm(row)*(1+2**-48));fm=B.add(fm,z);
  }
  const density=B.multiply(areaWeight,fm),width=sub(I(r),I(l));let mean=Z;
  for(let k=0;k<=O;k+=2)mean=add(mean,div(I(density.c[k]),I(k+1)));
  const fee=I(density.e);area=add(area,mul(width,add(mean,[-fee[1],fee[1]])));
  if(l===0)southU=endpoint(F.u,-1);if(r===T)northU=endpoint(F.u,1);leaves++;
 }
 function finish(caps={}){
  if(!southU||!northU)throw Error('signed area endpoints absent');
  const c=div(area,scale(sub(southU,northU),2));
  return{status:'actual signed low forcing and Gauss-area moments; no nonlinear zero asserted',leaves,fftNodes:size,maximumMode,
   completeLowWithSignedCaps:observer.finish(caps),maximumMomentUniformError:maxMomentError,maximumRetainedAliasFee:maxAlias,
   annularGaussAreaOverTwoPi:toFloat(area),annularAreaCancellingConstant:toFloat(c),cutRadialU:{south:toFloat(southU),north:toFloat(northU)},
   scope:'F has no frozen KW term here; add its already paid separate weak bound. Signed cap sources are supplied in the same outward-conormal convention.'};
 }
 return{observe,finish};
}
