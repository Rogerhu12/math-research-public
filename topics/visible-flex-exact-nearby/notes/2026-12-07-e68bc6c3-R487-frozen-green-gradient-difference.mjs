/* Whole radial gradient comparison between the fixed C9 KW coordinate and
 * the cubic base trial. Positivity of the exact convolution kernel is used.
 */
import {I,Z,add,sub,mul,div,scale,abs,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {makeFrozenCubicGreenTrial} from './2026-12-06-e68bc6c3-R487-green-cubic-trial.mjs';
export function certifyFrozenGreenGradientDifference(harmonic,{subdivisions=16,smoothing=.002}={}){
 const t=harmonic.time,H=harmonic.H,N=t.length-1,e=harmonic.degree+1,
  tq=t.map(I),hq=H.map(r=>r.map(I)),sigma=I(smoothing),trial=makeFrozenCubicGreenTrial(harmonic),
  slopes=Array.from({length:N},(_,i)=>hq[i].map((v,j)=>div(sub(hq[i+1][j],v),sub(tq[i+1],tq[i])))),
  ext=Array.from({length:e},(_,j)=>I(j?0:1));
 const low=q=>q[0],high=q=>q[1],hull=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
 function loc(q){if(q[0]<0n)return-1;if(q[1]>=tq[N][0])return N;let l=0,r=N;while(r-l>1){const m=(l+r)>>1;if(tq[m][0]<=q[0])l=m;else r=m;}return l;}
 function value(q,i,j){if(i<0)return add(hq[0][j],mul(ext[j],q));if(i>=N)return add(hq[N][j],mul(ext[j],sub(q,tq[N])));return add(hq[i][j],mul(slopes[i][j],sub(q,tq[i])));}
 function range(rows){let r=[I(rows[0][0])[0],I(rows[0][1])[1]],tail=0n;for(let k=1;k<rows.length;k++){const a=I(rows[k][0]),b=I(rows[k][1]),m=abs([a[0],b[1]]);tail+=m;}return[r[0]-tail,r[1]+tail];}
 function distance(a,b){const q=sub(a,b);return abs(q);}
 let tau=0n,theta=0n,cells=0,worstTau=null,worstTheta=null;
 for(let i=0;i<N;i++)for(let s=0;s<subdivisions;s++){
  const l=s?t[i]+(t[i+1]-t[i])*s/subdivisions:t[i],r=s+1===subdivisions?t[i+1]:t[i]+(t[i+1]-t[i])*(s+1)/subdivisions,
   L=sub(I(l),sigma),R=add(I(r),sigma),a=loc(L),b=loc(R),hc=trial.atCell(l,r);
  let dt=0n,da=0n;
  for(let j=0;j<e;j++){
   let dr=a<0||a>=N?ext[j]:slopes[a][j],vr=hull(value(L,a,j),value(R,b,j));
   for(let k=a+1;k<=b;k++){dr=hull(dr,k<0||k>=N?ext[j]:slopes[k][j]);if(k>=0&&k<=N)vr=hull(vr,hq[k][j]);}
   dt+=distance(range(hc.radials[j]),dr);if(j)da+=BigInt(3*j)*distance(range(hc.values[j]),vr);
  }
  if(dt>tau){tau=dt;worstTau=[l,r];}if(da>theta){theta=da;worstTheta=[l,r];}cells++;
 }
 return{status:'directed full-time comparison of the actual frozen C9 profile and cubic base',
  inputGitBlob:'06884e98284f039250d88d3af7ae484ebe5567e4',subdivisions,cells,smoothing,
  physicalTauDerivativeDifferenceUpper:toFloat([tau,tau])[1],physicalThetaDerivativeDifferenceUpper:toFloat([theta,theta])[1],worstTau,worstTheta,
  usage:'For the final mean-flux corrected Green trial add its reported maxMeanDerivativeCorrection to the tau bound, then multiply that bound by the reported max radial scale. The theta bound is unchanged.',
  proof:'the C9 derivative is the positive unit-mass convolution of the exact P1 slopes; each component lies in their full expanded-window hull; value components use the corresponding exact P1 endpoint and knot hulls'};
}
