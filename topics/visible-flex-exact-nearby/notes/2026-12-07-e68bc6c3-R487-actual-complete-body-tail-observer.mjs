/* New complete high-angular source observation on the existing actual field.
 * No Green trial, low-source certificate or complex-coefficient certificate is rerun.
 */
import {certifiedPhysicalBasis,certifiedComplexDFT} from './2026-12-06-e68bc6c3-R487-certified-physical-angular-dft.mjs';
import {timeBallAlgebra,upper as up} from './2026-12-06-e68bc6c3-R487-green-time-ball.mjs';
import {sampleAngularTimeModel} from './2026-12-06-e68bc6c3-R487-green-cubic-trial.mjs';
import {makeCompleteSignedBodyTail} from './2026-12-06-e68bc6c3-R487-low-schur-complete-signed-body-tail.mjs';
export function makeActualCompleteBodyTail(endTime){
 const N=1024,O=6,B=timeBallAlgebra(O),
  basis=certifiedPhysicalBasis({size:N,degree:194,warp:.43}),
  tail=makeCompleteSignedBodyTail(endTime,{fftSize:N,lastMode:511,cuts:[7,46],strip:'.017',densityBound:'.0000002'});
 function at(sample,k){const c=new Float64Array(O+1);for(let n=0;n<sample.powers.length;n++)c[n]=sample.powers[n][k];return B.make(c,typeof sample.error==='number'?sample.error:sample.error[k]);}
 function scalar(q){return B.fromIntervals(q.l.map((r,k)=>[r[0],q.h[k][0]]),q.error[0]);}
 function observe(l,r,F){
  if(!F.F)throw Error('complete actual residual model absent');
  const V=sampleAngularTimeModel(F.v,basis,O),P=sampleAngularTimeModel(F.p,basis,O),
   VA=sampleAngularTimeModel(F.va,basis,O),fs=sampleAngularTimeModel(F.F,basis,O),
   wi=scalar(F.wi2),areaWeight=B.inverse(wi),
   out=Array.from({length:O+1},()=>new Float64Array(N));
  let sumError=0;
  for(let i=0;i<N;i++){
   const v=B.scale(at(V,i),2),p=at(P,i),va=at(VA,i),
    W=B.subtract(v,B.multiply(wi,B.add(B.multiply(p,p),B.multiply(va,va)))),
    ir=B.sqrtInverse(W),factor=B.multiply(areaWeight,B.multiply(ir,B.multiply(ir,ir))),
    f=B.multiply(at(fs,i),factor);
   for(let k=0;k<=O;k++)out[k][i]=f.c[k];
   sumError=up(sumError+f.e);
  }
  const df=out.map(row=>certifiedComplexDFT(basis,row)),meanError=up(sumError/N);
  tail.observe(l,r,df,meanError);
 }
 return {observe,finish:()=>tail.finish()};
}
