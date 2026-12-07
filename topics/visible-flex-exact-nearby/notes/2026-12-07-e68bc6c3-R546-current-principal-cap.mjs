import {readFileSync,writeFileSync,renameSync} from 'node:fs';
import {join} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {positiveReferenceCurvature} from './2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs';
import {materialAngularDerivative as thetaDerivative,cosineTable as table} from './2026-12-06-e68bc6c3-R498-turning-liouville-potential.mjs';

const {ONE,I,as,add,sub,mul,div,neg,sq,zero,one,two,hull,min,max,upper,originals}=pairedFieldPrimitives();
const abs=q=>max(q[1],-q[0]);
// The entire new moderate controls vanish on these positive collars.
// Add the independently proved q_m physical derivative boxes before any nonlinear algebra.
const lockedTwiceC=zero;

const perturbInput={v:I('.000000000002849424'),p:mul(I('1.723'),I('.00000000002047814')),
 q:add(mul(sq(I('1.723')),I('.000000001006')),mul(I('1.723'),I('.00000000002047814'))),r:I('.000141')};
const scalarPerturbation=(key,order)=>perturbInput[key][1]*21n**BigInt(order);

function isqrt(n){if(!n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=a=>[isqrt(ONE*a[0]),isqrt(ONE*a[1])+1n];
const fact=[1,1,2,6,24,120,720];
function algebra(n){
 const con=x=>Array.from({length:n+1},(_,j)=>j?zero:x),plus=(a,b)=>a.map((x,j)=>add(x,b[j])),
  minus=(a,b)=>a.map((x,j)=>sub(x,b[j])),prod=(a,b)=>a.map((_,j)=>{let q=zero;for(let k=0;k<=j;k++)q=add(q,mul(a[k],b[j-k]));return q;}),
  quot=(a,b)=>{const z=[];for(let j=0;j<=n;j++){let q=a[j];for(let k=1;k<=j;k++)q=sub(q,mul(b[k],z[j-k]));z.push(div(q,b[0]));}return z;},
  root=a=>{const z=[rt(a[0])];for(let j=1;j<=n;j++){let q=a[j];for(let k=1;k<j;k++)q=sub(q,mul(z[k],z[j-k]));z.push(div(q,mul(two,z[0])));}return z;},
  scale=(a,x)=>a.map(q=>mul(q,x)),der=a=>a.slice(1).map((q,j)=>mul(I(j+1),q)).concat([zero]);
 return {con,plus,minus,prod,quot,root,scale,der};
}
function coefficients({con,plus,minus,prod,quot},z){
 const {v,p,q,e,h,i,w,u,k}=z,w2=prod(w,w),U=con(one);
 const X=minus(quot(minus(q,prod(u,p)),w2),U),Y=quot(minus(i,prod(u,e)),w2),b=minus(U,quot(plus(h,prod(u,p)),w2)),
 W=minus(plus(plus(v,v),con(lockedTwiceC)),quot(plus(prod(p,p),prod(e,e)),w2)),det=minus(minus(con(zero),prod(X,b)),prod(Y,Y));
 if(W[0][0]<=0n||b[0][0]<=0n)throw Error('lost conic sign');
 const detTerm=quot(prod(p,det),prod(W,b)),g=minus(minus(con(zero),u),plus(detTerm,detTerm)),
 H=plus(minus(minus(con(zero),quot(prod(u,X),b)),detTerm),quot(prod(p,k),prod(w2,b)));
 return{a:plus(g,H),d:minus(g,H),difference:plus(H,H),b,W};
}
function rangeFields(c,specs,half,tab,fn,perturb=scalarPerturbation){
 const fields=[],step=div(I('3.141592653589794'),I(half)),fee=div(sq(step),I(8));
 for(const [key,n] of specs){
  let z=c[key].map(h=>h.reduce(hull));
  for(let k=0;k<=n;k++){
   fields.push({key,k,z,err:mul(fee,[0n,z.reduce((v,a,j)=>v+BigInt(j*j)*abs(a),0n)])[1]});
   if(k<n)z=thetaDerivative(z,k%2===1);
  }
 }
 function evalAt(j){return fields.map(f=>{let q=zero;for(let l=0;l<f.z.length;l++){
  let idx=(f.k%2?half/2-j*l:j*l)%(2*half);if(idx<0)idx+=2*half;
  q=add(q,mul(f.z[l],tab[idx]));}return q;});}
 let last=evalAt(0);
 for(let j=1;j<=half;j++){
  const right=evalAt(j),m={};fields.forEach((f,k)=>{const h=hull(last[k],right[k]);const qe=perturb(f.key,f.k);(m[f.key]??=[]).push([h[0]-f.err-qe,h[1]+f.err+qe]);});fn(m);last=right;
 }
}
export function closeRoot(c,g,q0,side,out,half,tab,perturb=scalarPerturbation){
 const Al=algebra(4),{con,prod,quot,root,der,plus,scale}=Al;
 rangeFields(c,[['v',6],['p',5],['q',4]],half,tab,m=>{
  const jet=(v,off=0)=>Array.from({length:5},(_,j)=>div(v[j+off],I(fact[j])));
  const C=coefficients(Al,{v:jet(m.v),p:jet(m.p),q:jet(m.q),e:jet(m.v,1),h:jet(m.v,2),i:jet(m.p,1),w:con(g.w),u:con(g.u),k:con(zero)}),
   speed=quot(scale(root(C.W),q0),scale(C.b,g.w));
  for(const label of ['a','d','mean','difference']){
   let A=label==='mean'?scale(plus(scale(C.a,I(3)),scale(C.d,I(2))),div(one,I(10))):C[label];
   if(!side)A=A.map(neg);
   for(let j=0;j<5;j++){out[label][j]=out[label][j]?hull(out[label][j],A[0]):A[0];A=prod(speed,der(A));}
  }
 },perturb);
}
function rawQtime(packet,l){
 const a=packet.times;let i=0,h=a.length-1;while(h-i>1){let m=(h+i)>>1;if(a[m]<=l)i=m;else h=m;}
 if(a[i]<6&&a[i+1]>5.05)throw Error('central bubble in positive root observer');
 const Q=originals(packet,i),scale=div(I(5),sub(as(a[i+1]),as(a[i])));
 return Q.map(row=>row.slice(1).map((q,j)=>mul(scale,sub(q,row[j]))));
}
function closeCollar(c,g,kdot,out,half,tab){
 const Al=algebra(1);
 rangeFields(c,[['v',3],['p',2],['q',1],['r',0]],half,tab,m=>{
  const [v,e,h,v3]=m.v,[p,i,p2]=m.p,[q,q1]=m.q,r=m.r[0],w=g.w,u=g.u,k=g.k,w2=sq(w),
   b=sub(one,div(add(h,mul(u,p)),w2)),drift=div(div(sub(i,mul(u,e)),w2),b),
   d=(z,beta,gamma)=>[z,add(beta,mul(drift,gamma))];
  const A=coefficients(Al,{v:d(v,p,e),p:d(p,q,i),q:d(q,r,q1),e:d(e,i,h),h:d(h,p2,v3),i:d(i,q1,p2),
    w:[w,mul(u,w)],u:[u,neg(k)],k:[k,kdot]});
  for(const tag of ['a','d']){out[tag][0]=max(out[tag][0],abs(A[tag][0]));out[tag][1]=max(out[tag][1],abs(add(A[tag][1],sq(A[tag][0]))));}
 });
}

export function priceCurrentPrincipalCapTransfer(runtime,data,rr,mean,rootHalf=1024,collarHalf=256){
 const packet=packBalancedJets(runtime),rad=physicalRadiusOracle(data,rr.eta,rr.lambdaMetric),oracle=positiveReferenceCurvature(data,rr.eta,true),
  S=rr.southJoinQ160.map(BigInt),den=1n<<32n,offset=[S[0]/den,(S[1]+den-1n)/den],radii=[.001,.003,.006],tabs=[table(rootHalf),table(collarHalf)];
 if(rr.stateSha256!==mean.identity||rr.eta!==runtime.state.gamma||rr.lambdaMetric!==runtime.state.lambda_metric)throw Error('physical identities disagree');
 const ranges=rr.roots.map((r,s)=>{const l=Number(BigInt(r.lowerQ160))/2**160-4e-15,h=Number(BigInt(r.upperQ160))/2**160+4e-15;
  if((as(l)[1]<<32n)>BigInt(r.lowerQ160)||(as(h)[0]<<32n)<BigInt(r.upperQ160))throw Error('root escaped');
  return{l,h,face:radii.map(d=>s?h+d+4e-15:l-d-4e-15)};}),
 roots=ranges.map(()=>({a:Array(5),d:Array(5),mean:Array(5),difference:Array(5),cells:0})),collars=ranges.map(()=>radii.map(()=>({a:[0n,0n],d:[0n,0n],cells:0})));
 visitBalancedElements(packet,ranges.flatMap(x=>[x.l,x.h,...x.face]),(i,l,r,c)=>{
  for(const [s,gap] of ranges.entries()){
   if(l>=gap.l&&r<=gap.h){closeRoot(c,rad.atMaterial(l,r),[as(mean.q0[s][0])[0],as(mean.q0[s][1])[1]],s,roots[s],rootHalf,tabs[0]);roots[s].cells++;}
   const which=gap.face.map((f,j)=>((s?l>=gap.l&&r<=f:l>=f&&r<=gap.h)?j:-1)).filter(j=>j>=0);
   if(!which.length)continue;
   const T=[as(l)[0]-offset[1],as(r)[1]-offset[0]],kdot=oracle.rootSlope(T),g=rad.atMaterial(l,r),v={a:[0n,0n],d:[0n,0n]};
   closeCollar({...c,r:rawQtime(packet,l)},g,kdot,v,collarHalf,tabs[1]);
   for(const j of which){const b=collars[s][j];for(const key of ['a','d'])for(let k=0;k<2;k++)b[key][k]=max(b[key][k],v[key][k]);b.cells++;}
  }
 });
 const encode=s=>({turn:s?'north':'south',rootHalf,rootCells:roots[s].cells,
  rootDerivativesPhiQ128:Object.fromEntries(['a','d','mean','difference'].map(k=>[k,roots[s][k].map(x=>x.map(String))])),
  collars:collars[s].map((b,j)=>({physicalDistance:radii[j],closedCells:b.cells,
   rates: Object.fromEntries(['a','d'].map(k=>[k,b[k].map(String)]))}))});
 if(roots.some(x=>!x.cells)||collars.flat().some(x=>!x.cells))throw Error('incomplete true collar');
 return {field:'both actual R540 q_m; uniform certified physical derivative boxes through three radial derivatives',addedMetricZeroOnWholePositiveCollars:true,status:'Current two-jet and piecewise third-jet root and collar enclosures',baseState:rr.stateSha256,rootHalf,collarHalf,sides:[0,1].map(encode)};
}