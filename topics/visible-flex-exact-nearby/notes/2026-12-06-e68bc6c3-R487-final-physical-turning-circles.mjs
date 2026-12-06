/* New high-precision locations of the final physical turning circles.
 * The existing R487 whole-rectangle theorem supplies uniqueness. This file
 * supplies new endpoint signs at precision needed by the cubic phase clock.
 * A successful receipt is consumed directly; do not rerun it as a gate.
 */
import {I,add,sub,sym,fd,cd,ONE,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
export function certifyFinalPhysicalTurns(data){
 const metric=directedR487Metric(data,{eta:4.061398403453756e-6,lambda:6.581255954053919e-7,order:9}),roots=[];
 function at(n){const t=sub([n,n],metric.southJoin),v=metric.evaluate(t,I(1),t);return add(v.k[0],sym(v.kError));}
 function decimal(n,up=false){const v=(up?cd:fd)(n*10n**40n,ONE),sign=v<0n?'-':'',s=(v<0n?-v:v).toString().padStart(41,'0');return sign+s.slice(0,-40)+'.'+s.slice(-40);}
 for(const [left,right,orientation] of [['4.67141821484','4.67141821485',-1],['6.23092033107','6.23092033109',1]]){
  let l=I(left)[0],r=I(right)[1],iterations=0,kL=at(l),kR=at(r);
  const sign=x=>x[0]>0n?1:x[1]<0n?-1:0;
  if(sign(kL)!==-orientation||sign(kR)!==orientation)throw Error('initial exact sign bracket');
  const target=I('1e-35')[0];
  while(r-l>target){const m=(l+r)>>1n,v=at(m),s=sign(v);if(!s)throw Error('insufficient metric point precision');if(s===orientation){r=m;kR=v;}else{l=m;kL=v;}iterations++;}
  const local=sub([l,r],metric.southJoin),jet=metric.evaluate(local,I(1),local);
  roots.push({orientation,iterations,uIntervalQ160:jet.u[0].map(String),kTaylor1Through6Q160:jet.k.slice(1,7).map(x=>x.map(String)),kFlatFee:jet.kError.map(String),lowerQ160:String(l),upperQ160:String(r),decimalOutward:[decimal(l),decimal(r,true)],widthUpper:toFloat([0n,r-l])[1],kAtLower:kL.map(String),kAtUpper:kR.map(String)});
 }
 return {status:'directed point bisection of both actual final physical turning circles; uniqueness uses the existing full R487 control-rectangle theorem',
  eta:4.061398403453756e-6,lambdaMetric:6.581255954053919e-7,
  stateSha256:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',
  scaleBits:160,metricInputBlob:'b844742506799542ecd964a445608022326d098d',
  metricModelCommit:'e5a4ea48cf040c9bedbbf9782cb0a6e06c10441d',arithmeticCommit:'05b525791602f2942b0df6bdee49a9b11cc82892',
  southJoinQ160:metric.southJoin.map(String),southJoinDecimalOutward:[decimal(metric.southJoin[0]),decimal(metric.southJoin[1],true)],roots};
}
