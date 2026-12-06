import {physicalSlopeCurvature} from './2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,as,add,sub,neg,mul,div,sq,hull,zero,one,two,ep,min,max,upper}=pairedFieldPrimitives();
const val=x=>[x,x],mid=x=>(x[0]+x[1])>>1n;
function isqrt(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const b=(x+n/x)>>1n;if(b>=x)return x;x=b;}}
const root=a=>[isqrt(a[0]*ONE),isqrt(a[1]*ONE)+1n],ex=a=>[ep(a[0])[0],ep(a[1])[1]];
export function physicalRadiusOracle(data,eta,lambdaMetric,options={}){
 const S=physicalSlopeCurvature(data,eta,lambdaMetric),end=S.baseEnd[1],tol=I(options.averageLogWidth??'.000003')[0],
  amplitudeTol=options.amplitudeAverageWidth?I(options.amplitudeAverageWidth)[0]:null,maxDepth=options.maxDepth??14,nominal=options.initialCells??512;
 if(S.baseEnd[0]!==end||nominal<4||!Number.isInteger(nominal)||tol<=0n)throw Error('unsupported bridge partition');
 const cuts=[0n,end,...S.pieceCuts.flat(),...Array.from({length:nominal+1},(_,i)=>end*BigInt(i)/BigInt(nominal))].filter(x=>x>=0n&&x<=end),
 mesh=Array.from(new Set(cuts)).sort((a,b)=>a<b?-1:1),leaves=[],U0=root(sub(one,sq(I('.998'))));let sum=zero,amplitudeSum=zero,used=0;
 function areas(l,r){if(l===r)return [zero,zero];const t=(l+r)>>1n,h=val(r-l),m=S.at(val(t)),d=S.at([l,r]),left=div(sq(val(t-l)),two),right=div(sq(val(r-t)),two),integrate=(u,p)=>add(mul(h,u),add(mul(neg(left),p),mul(right,p)));return [integrate(m.u,neg(d.k)),integrate(m.c,d.dc)];}
 function walk(l,r,depth){if(r<=l)return;const [inc,amp]=areas(l,r);
  if(depth<maxDepth&&(inc[1]-inc[0]>(r-l)*tol/ONE||amplitudeTol!==null&&amp[1]-amp[0]>(r-l)*amplitudeTol/ONE)){const t=(l+r)>>1n;walk(l,t,depth+1);walk(t,r,depth+1);return;}
  leaves.push({l,r,initial:sum,amplitude:amplitudeSum});sum=add(sum,inc);amplitudeSum=add(amplitudeSum,amp);used=Math.max(used,depth);}
 for(let i=1;i<mesh.length;i++)walk(mesh[i-1],mesh[i],0);
 function logsAt(t){if(t===end)return [sum,amplitudeSum];let l=0,r=leaves.length-1;while(l<r){const m=(l+r)>>1;if(leaves[m].r<=t)l=m+1;else r=m;}
  const c=leaves[l];if(t<c.l||t>c.r)throw Error('uncovered bridge radius');const [g,a]=areas(c.l,t);return [add(c.initial,g),add(c.amplitude,a)];}
 function south(t){const e=ep(t);return div(mul(two,e),add(add(one,U0),mul(sub(one,U0),sq(e))));}
 function north(t){const s=val(t-end),g=ex(mul(two,s)),ig=div(one,g),co=div(add(g,ig),two),si=div(sub(g,ig),two),den=add(I('.4175'),add(mul(I('.5825'),co),mul(I('.75'),si)));return div(ex(sum),root(den));}
 function atBridge(z){const k=S.at(z),parts=[],amplitudes=[];
  if(z[0]<0n){parts.push(hull(south(z[0]),south(min(z[1],0n))));amplitudes.push(zero);}
  if(z[1]>=0n&&z[0]<=end){const l=max(0n,z[0]),r=min(z[1],end),t=(l+r)>>1n,state=S.at([l,r]),initial=logsAt(t),log=add(initial[0],mul([l-t,r-t],state.u));parts.push(ex(log));amplitudes.push(add(initial[1],mul([l-t,r-t],state.c)));}
  if(z[1]>end){parts.push(hull(north(max(z[0],end)),north(z[1])));amplitudes.push(amplitudeSum);}return {...k,w:parts.reduce(hull),amplitudeLogDerivative:amplitudes.reduce(hull)};}
 function atMaterial(l,r=l){const lower=Array.isArray(l)?l:as(l),hi=Array.isArray(r)?r:as(r);return atBridge(sub([lower[0],hi[1]],S.southJoin));}
 return {atBridge,atMaterial,receipt:{eta,lambdaMetric,leaves:leaves.length,depth:used,requestedAverageLogWidth:options.averageLogWidth??'.000003',northLogQ128:sum.map(String),amplitudeLogDerivativeQ128:amplitudeSum.map(String),amplitudeLogWidth:upper(amplitudeSum[1]-amplitudeSum[0]),northLogWidth:upper(sum[1]-sum[0]),northScaleWidth:upper(ex(sum)[1]-ex(sum)[0])}};
}
