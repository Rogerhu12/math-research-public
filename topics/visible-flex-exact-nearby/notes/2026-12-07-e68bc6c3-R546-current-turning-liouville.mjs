import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';

const {ONE,I,as,add,sub,mul,div,neg,sq,zero,one,two,hull,min,max,upper}=pairedFieldPrimitives();
const abs=q=>max(q[1],-q[0]);
const lockedC=zero;

const perturbInput={v:I('.000000000002849424'),p:mul(I('1.723'),I('.00000000002047814')),
 q:add(mul(sq(I('1.723')),I('.000000001006')),mul(I('1.723'),I('.00000000002047814'))),r:I('.000141')};
const scalarPerturbation=(key,order)=>perturbInput[key][1]*21n**BigInt(order);

function isqrt(n){if(n===0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=x=>[isqrt(x[0]*ONE),isqrt(x[1]*ONE)+1n];
const warp=as(.43),base=div(mul(I(3),add(one,sq(warp))),sub(one,sq(warp))),swing=div(mul(I(3),warp),sub(one,sq(warp)));
function thetaDerivative(q,oddInput){
 const odd=!oddInput,r=q.map((a,j)=>mul(I(odd?-j:j),a)),z=Array.from({length:q.length+1},()=>zero);
 for(let j=0;j<r.length;j++){
  z[j]=add(z[j],mul(base,r[j]));if(odd&&j===0)continue;
  const a=mul(swing,r[j]);z[j+1]=add(z[j+1],a);if(!odd||j!==1)z[Math.abs(j-1)]=add(z[Math.abs(j-1)],a);
 }
 return z;
}
function table(half){
 if(half<16||(half&(half-1)))throw Error('dyadic half-circle resolution required');
 const n=2*half,tab=Array(half+1);tab[0]=one;tab[half]=neg(one);tab[half/2]=zero;
 function cos(j){j=((j%n)+n)%n;if(j>half)j=n-j;if(j>half/2)return neg(cos(half-j));return tab[j]??(tab[j]=rt(div(add(one,cos(2*j)),two)));}
 return Array.from({length:n},(_,j)=>cos(j));
}
export function priceCircle(c,g,q0,half,tab,perturb=scalarPerturbation){
 const {w,u}=g,w2=sq(w),phase=I('3.141592653589794'),width=div(phase,I(half)),errScale=div(sq(width),I(8)),fields=[];
 for(const [a,n] of [[c.v,4],[c.p,3]]){
  let h=a.map(v=>v.reduce(hull));fields.push({z:h,odd:false});
  for(let k=1;k<=n;k++){h=thetaDerivative(h,k%2===0);fields.push({z:h,odd:k%2===1});}
 }
 for(const f of fields)f.error=mul(errScale,[0n,f.z.reduce((s,a,j)=>s+BigInt(j*j)*abs(a),0n)])[1];
 function values(i){return fields.map(f=>{
  let v=zero;for(let j=0;j<f.z.length;j++){
   let l=(f.odd?half/2-i*j:i*j)%(2*half);if(l<0)l+=2*half;v=add(v,mul(f.z[j],tab[l]));
  }return v;
 });}
 let left=values(0),vmax=0n,dmax=0n,gmax=0n,wmin=null,bmin=null;
 for(let j=1;j<=half;j++){
  const right=values(j),[v,v1,v2,v3,v4,p,p1,p2,p3]=fields.map((f,k)=>{const z=hull(left[k],right[k]),qe=perturb(k<5?'v':'p',k<5?k:k-5);return [z[0]-f.error-qe,z[1]+f.error+qe];});
  const W=sub(mul(two,add(v,lockedC)),div(add(sq(p),sq(v1)),w2)),b=sub(one,div(add(v2,mul(u,p)),w2));if(W[0]<=0n||b[0]<=0n)throw Error('loss of pole or angular metric type');
  const W1=sub(mul(two,v1),div(mul(two,add(mul(p,p1),mul(v1,v2))),w2)),
   W2=sub(mul(two,v2),div(mul(two,add(add(sq(p1),mul(p,p2)),add(sq(v2),mul(v1,v3)))),w2)),
   W3=sub(mul(two,v3),div(mul(two,add(add(mul(I(3),mul(p1,p2)),mul(p,p3)),add(mul(I(3),mul(v2,v3)),mul(v1,v4)))),w2)),
   b1=neg(div(add(v3,mul(u,p1)),w2)),b2=neg(div(add(v4,mul(u,p2)),w2)),l1=div(b1,b),l2=sub(div(b2,b),sq(l1)),f=div(sq(q0),mul(two,mul(w2,sq(b)))),
   h=add(neg(W2),add(div(sq(W1),W),mul(l1,W1))),
   dh=add(neg(W3),add(sub(div(mul(two,mul(W1,W2)),W),mul(W1,sq(div(W1,W)))),add(mul(l2,W1),mul(l1,W2)))),
   speed=div(mul(q0,rt(W)),mul(w,b)),pot=mul(f,h),curvDerivative=mul(mul(speed,f),sub(dh,mul(two,mul(l1,h)))),
   logDerivative=mul(speed,div(W1,W));
  vmax=max(vmax,abs(pot));dmax=max(dmax,abs(curvDerivative));gmax=max(gmax,abs(logDerivative));wmin=wmin===null?W[0]:min(wmin,W[0]);bmin=bmin===null?b[0]:min(bmin,b[0]);left=right;
 }
 return {potential:vmax,derivative:dmax,logSlope:gmax,wmin,bmin};
}
export function priceCurrentTurningLiouville(runtime,data,roots,qReceipt,half=2048){
 if(roots.stateSha256!==qReceipt.identity||runtime.state.gamma!==roots.eta||runtime.state.lambda_metric!==roots.lambdaMetric)throw Error('port, metric and angular means must refer to the same field');
 const packed=packBalancedJets(runtime),src=physicalRadiusOracle(data,roots.eta,roots.lambdaMetric),tab=table(half),spans=roots.roots.map(r=>[Number(BigInt(r.lowerQ160))/2**160-4e-15,Number(BigInt(r.upperQ160))/2**160+4e-15]);
 for(let k=0;k<2;k++){const l=as(spans[k][0])[1]<<32n,r=as(spans[k][1])[0]<<32n;if(l>BigInt(roots.roots[k].lowerQ160)||r<BigInt(roots.roots[k].upperQ160))throw Error('root escaped the physical double bracket');}
 const output=[null,null],count=[0,0];
 visitBalancedElements(packed,spans.flat(),(i,l,r,coeff)=>{
  for(let k=0;k<2;k++)if(l>=spans[k][0]&&r<=spans[k][1]&&r>l){
   const q0=[as(qReceipt.q0[k][0])[0],as(qReceipt.q0[k][1])[1]],v=priceCircle(coeff,src.atMaterial(l,r),q0,half,tab),a=output[k];
   output[k]=a?{potential:max(a.potential,v.potential),derivative:max(a.derivative,v.derivative),logSlope:max(a.logSlope,v.logSlope),wmin:min(a.wmin,v.wmin),bmin:min(a.bmin,v.bmin)}:v;count[k]++;
  }
 });
 if(count.includes(0))throw Error('did not visit both actual turning-circle intervals');
 return {field:'both actual R540 q_m; the new physical root principal density is retained',status:'Current complete curvature-angle Liouville potential and its angular derivative',baseState:roots.stateSha256,halfAngularCells:half,rootSpans:spans,count,
    bounds:output.map((r,k)=>({side:k?'north':'south',physicalMean:qReceipt.q0[k],integer:Object.fromEntries(Object.entries(r).map(([n,a])=>[n,String(a)])),upper:{potential:upper(r.potential),derivative:upper(r.derivative),logSlope:upper(r.logSlope)}}))};
}
