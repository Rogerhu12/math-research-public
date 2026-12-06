/* Continuous complete-angular residual of the single physical C4 field.
 * The recorded weighted moments use the Mobius material angle y; physical
 * angular changes of variables require their own norm prices.
 */
import {I,Z,U,fromFloat,add,sub,mul,div,scale,abs,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {prepareDirectedMetricClock} from './2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
import {angularTaylor} from './2026-12-06-e68bc6c3-R487-angular-time-model.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
function compose(p,a,b){
 let out=[Z];for(let j=p.length-1;j>=0;j--){const q=Array.from({length:out.length+1},()=>Z);for(let k=0;k<out.length;k++){q[k]=add(q[k],mul(a,out[k]));q[k+1]=add(q[k+1],mul(b,out[k]));}q[0]=add(q[0],p[j]);out=q;}while(out.length>1&&out.at(-1)[0]===0n&&out.at(-1)[1]===0n)out.pop();return out;
}
function splitBernstein(p){
 const a=p.map(x=>x.slice()),l=[a[0]],r=[a.at(-1)];for(let n=p.length-1;n>0;n--){for(let j=0;j<n;j++)a[j]=[(a[j][0]+a[j+1][0])>>1n,(a[j][1]+a[j+1][1]+1n)>>1n];l.push(a[0]);r.push(a[n-1]);}return[l,r.reverse()];
}
function splitBlock(b){const L={v:[],p:[],q:[]},R={v:[],p:[],q:[]};for(const kind of ['v','p','q'])for(const p of b[kind]){const[a,z]=splitBernstein(p);L[kind].push(a);R[kind].push(z);}return[L,R];}
export function certifyContinuousPhysicalResidual(runtime,metricData,{timeOrder=6,goal=1e-6,primitiveTolerance='1e-18',onProgress=()=>{}}={}){
 const {state,times}=runtime;if(state.degree!==96||state.warp!==.43)throw Error('this price is for final N96');
 const D=directedR487Metric(metricData,{eta:state.gamma,lambda:state.lambda_metric??0,order:9}),
  Q=prepareDirectedMetricClock(D,Array.from(new Set([...times,5.05,6])).sort((a,b)=>a-b),{tolerance:primitiveTolerance,onProgress}),
  T=angularTaylor(timeOrder),a=fromFloat(state.warp),a2=mul(a,a),den=sub(U,a2),
  angularJ=T.fromPowers([[scale(div(add(U,a2),den),3)],[scale(div(a,den),6)]]),
  one=T.constant(1),two=T.constant(2),pack=packBalancedJets(runtime),modeBounds=[],peaks=[],moments=Array(7).fill(0);
 let cells=0,leaves=0,split=0,integral=0,maxF=0,maxDepth=0;
 function observe(block,parent,aFrac,bFrac,left,right,depth){
  const c=I((aFrac+bFrac)/2),h=I((bFrac-aFrac)/2),restriction=p=>compose(p,c,h),
   m=parent.model,u=T.fromPowers([restriction(m.u)],0,[m.uRemainder]),k=T.fromPowers([restriction(m.k)],0,[m.kRemainder]),
   w=T.fromPowers([restriction(parent.reciprocal)],0,[parent.reciprocalRemainder]),
   v=T.fromBernstein(block.v),p=T.fromBernstein(block.p),q=T.fromBernstein(block.q),
   va=T.product(angularJ,T.derivative(v)),vaa=T.product(angularJ,T.derivative(va)),pa=T.product(angularJ,T.derivative(p)),
   up=T.product(u,p),Bss=T.subtract(T.product(T.subtract(q,up),w),one),
   Btt=T.subtract(T.product(T.add(vaa,up),w),one),Bst=T.product(T.subtract(pa,T.product(u,va)),w),
   W=T.subtract(T.product(two,v),T.product(w,T.add(T.product(p,p),T.product(va,va)))),
   F=T.subtract(T.subtract(T.product(Bss,Btt),T.product(Bst,Bst)),T.product(T.product(k,w),W)),
   s=T.summary(F),bound=s.moments[0];
  if(bound>goal&&depth<14){const mid=(left+right)/2,frac=(aFrac+bFrac)/2,[l,r]=splitBlock(block);if(mid===left||mid===right)throw Error('unresolved residual interval');split++;observe(l,parent,aFrac,frac,left,mid,depth+1);observe(r,parent,frac,bFrac,mid,right,depth+1);return;}
  if(!Number.isFinite(bound)||bound>goal)throw Error('continuous residual goal not met '+JSON.stringify({left,right,bound,depth}));
  leaves++;maxDepth=Math.max(maxDepth,depth);maxF=Math.max(maxF,bound);const width=toFloat(mul(sub(fromFloat(parent.b),fromFloat(parent.a)),I((bFrac-aFrac)/2)))[1];integral=(integral+width*bound)*(1+2**-48);
  for(let j=0;j<7;j++)moments[j]=Math.max(moments[j],s.moments[j]);for(let j=0;j<s.coefficients.length;j++)modeBounds[j]=Math.max(modeBounds[j]||0,s.coefficients[j]);
  if(peaks.length<8||bound>peaks.at(-1).bound){peaks.push({left,right,bound,depth});peaks.sort((a,b)=>b.bound-a.bound);peaks.length=Math.min(peaks.length,8);}
 }
 const balanced=visitBalancedElements(pack,Q.times,(i,l,r,b)=>{const parent=Q.byInterval.get(l+'|'+r);if(!parent)throw Error('metric and scalar intervals differ');observe(b,parent,-1,1,l,r,0);cells++;if(cells%200===0)onProgress({scalarCells:cells,leaves,split,maxF,integral});});
 return {status:'directed continuous time and complete angular residual bound on the final genuine balanced C4 field',
  degree:state.degree,nodes:times.length,eta:state.gamma,lambdaMetric:state.lambda_metric,lambdaKW:state.lambda,
  timeOrder,goal,originalCommonCells:cells,leaves,split,maxDepth,maxF,radialIntegral:integral,
  angularCoordinate:'Mobius material y; weights are (1+|j|)^s, not unpriced physical-angle weights',
  maximumPerSliceMoments:moments,coefficientwiseWholeRadialBounds:modeBounds,peaks,metricPrimitive:Q.summary,
  balance:{L:balanced.L,R:balanced.R},scope:'finite polar cut to finite polar cut; true R484 cap residual is a separate zero-chart obligation'};
}
