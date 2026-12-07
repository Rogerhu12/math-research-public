import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {packBalancedJets,visitBalancedElements} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {trueAngularWeakRows} from './2026-12-06-e68bc6c3-R487-low-schur-true-angular-weak-rows.mjs';
import {physicalGalerkinWeights} from './2026-12-06-e68bc6c3-R487-low-schur-true-physical-projection.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';

const {ONE,I,as,qr,max,min,absTop,upper,add,sub,mul,div,neg,sq,zero,one,two,scalar,ep}=pairedFieldPrimitives();
const sum=xs=>xs.reduce(add,zero),times=(...v)=>v.reduce(mul,one),sym=x=>[-absTop(x),absTop(x)];
const bound=x=>upper(absTop(x)),lower=q=>-upper(-q[0]);
function isqrt(n){if(n===0n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=x=>[isqrt(x[0]*ONE),isqrt(x[1]*ONE)+1n];
const norm=vector=>rt(sum(vector.map((v,i)=>scalar(sq(v),i?2:1))));
const dot=(r,c)=>sum(r.map((v,j)=>mul(v,c[j])));
function matrix(rows,channel){
 return Array.from({length:8},(_,i)=>Array.from({length:8},(_,j)=>{
  const l=rows[i+j],r=rows[Math.abs(i-j)];
  if(channel===1)return div(scalar(add(l,scalar(r,Math.sign(j-i))),3*j),two);
  if(channel===2)return div(scalar(sub(r,l),-9*i*j),two);
  return neg(div(add(l,r),two));
 }));
}
export function crossingTurn(P,selected){
 const run=P.makeRuntime(), radius=physicalRadiusOracle(P.metricData,run.state.gamma,run.state.lambda_metric);
 const bands=1024, observer=trueAngularWeakRows(14,bands,'.035'),weights=physicalGalerkinWeights(14,bands,'.035');
 const a=selected.heldCoefficients.map(as),q0=selected.frozenProjectedFlux.map(as);
 const L=1/2048,eps=L/64, north=6.230920331077978,L0=north-7*L/8-1e-12,L1=north+25*L/8+eps+1e-12;
 const extra=Array.from({length:129},(_,i)=>L0+(L1-L0)*i/128);
 extra[0]=L0;extra[128]=L1;
 const positive=I('0.000008'),ell=as(L),ga=sym(mul(positive,sq(ell))),gp=sym(mul(positive,ell)),gpp=sym(positive);
 const eg=[ep(ga[0])[0],ep(ga[1])[1]],invE2=div(one,sq(eg)),A0=sym(I('2.32')),A1=sym(I('.789')),A2=sym(I('3.132'));
 const Y0=sym(I('.00000000000285')),Y1=sym(I('.00000000002048')),Ya=sym(I('.000000000002437')),Y2=sym(I('.000000001006'));
 const peak=[0n,0n,0n,0n],boxes={};let previous=L1,leaves=0;
 function observe(k,v){const prev=boxes[k];boxes[k]=prev?[min(prev[0],v[0]),max(prev[1],v[1])]:v;}
 visitBalancedElements(packBalancedJets(run),extra,(ix,l,r,co)=>{
  if(r<=L0||l>=L1)return;
  if(r!==previous||l<L0)throw Error(`gap in descending true collar ${l} ${r} ${previous}`);
  previous=l;leaves++;
  const met=radius.atMaterial(l,r),w=met.w,W2=sq(w),wnew=mul(w,eg),w2=sq(wnew),iw=div(one,W2),k=sub(met.k,gpp),K=div(k,w2),u=add(met.u,gp);
  const table=Array.from({length:7},()=>[]);
  function calculate(raw,closed){
   const [v0,P,A,X0,M0,C0]=raw;
   const v=sum([v0,Y0,mul(ga,A0)]),p=sum([mul(w,P),mul(w,Y1),mul(gp,A0)]),a=sum([mul(w,A),mul(w,Ya),mul(ga,A1)]);
   const X=sub(mul(invE2,sum([X0,one,Y2,mul(iw,sum([mul(gpp,A0),neg(times(met.u,gp,A0)),neg(mul(gp,p))]))])),one);
   const M=mul(invE2,sum([M0,Y2,mul(iw,sum([mul(gp,A1),neg(times(met.u,ga,A1)),neg(mul(gp,a))]))]));
   const C=sub(mul(invE2,sum([C0,one,Y2,mul(iw,sum([mul(ga,A2),times(met.u,gp,A0),mul(gp,p)]))])),one);
   const W=sub(scalar(v,2),div(add(sq(p),sq(a)),w2)),inv=div(one,rt(W)),J=times(inv,inv,inv);
   if(C[1]>=0n||W[0]<=0n)throw Error('real type');
   // A correlated determinant difference avoids subtracting two O(1) values on an angular rectangle.
   const W0=sub(scalar(v0,2),add(sq(P),sq(A)));
   const dM=sum([mul(sub(invE2,one),M0),mul(invE2,sum([Y2,mul(iw,sum([mul(gp,A1),neg(times(met.u,ga,A1)),neg(mul(gp,a))]))]))]);
   const dC=sum([mul(sub(invE2,one),add(C0,one)),mul(invE2,sum([Y2,mul(iw,sum([mul(ga,A2),times(met.u,gp,A0),mul(gp,p)]))]))]);
   const dX=sum([mul(sub(invE2,one),add(X0,one)),mul(invE2,sum([Y2,mul(iw,sum([mul(gpp,A0),neg(times(met.u,gp,A0)),neg(mul(gp,p))]))]))]);
   const dp=sum([mul(w,Y1),mul(gp,A0)]),da=sum([mul(w,Ya),mul(ga,A1)]);
   const dW=sum([scalar(add(Y0,mul(ga,A0)),2),neg(mul(sub(invE2,one),add(sq(P),sq(A)))),
                  neg(mul(div(invE2,W2),sum([scalar(times(w,P,dp),2),sq(dp),scalar(times(w,A,da),2),sq(da)])))]);
   const dK=div(sub(mul(sub(invE2,one),met.k),mul(invE2,gpp)),W2);
   const F=sum([sym(I('.000000001885')),mul(X0,dC),mul(C0,dX),mul(dX,dC),neg(scalar(mul(M0,dM),2)),neg(sq(dM)),neg(mul(K,dW)),neg(mul(dK,W0))]);
   const V=add(scalar(K,2),div(scalar(F,3),W));
   if(closed){
    for(const [name,value] of Object.entries({w:wnew,u,k,K,X,M,C,W,p,a,v,F,D:neg(mul(C,J)),MC:div(M,C),XC:div(X,C)}))observe(name,value);
    const U1=mul(J,sum([mul(add(mul(u,A0),p),add(X,C)),times(V,p,A0),scalar(mul(M,add(a,A1)),2)]));
    const G=mul(J,sum([mul(X,A2),mul(add(scalar(mul(u,M),2),mul(V,a)),A1),times(w2,V,A0),
     mul(w2,sum([scalar(add(X,C),2),scalar(mul(K,v),4),mul(F,add(two,div(scalar(add(scalar(v,2),W),3),W)))]))]));
    observe('beta',U1);observe('G',G);observe('opticalDrift',add(div(mul(u,X),C),div(mul(F,p),mul(C,W))));
    return;
   }
   const rows=[mul(C,J),neg(mul(M,J)),mul(X,J),mul(J,add(scalar(k,2),div(scalar(mul(w2,F),3),W))),neg(inv),
    times(w2,J,add(scalar(add(add(X,C),scalar(mul(K,v),2)),-2),mul(F,sub(I(-2),div(scalar(sub(scalar(v,2),W),3),W))))),
    neg(mul(J,sub(mul(p,C),mul(a,M))))];
   rows.forEach((b,j)=>table[j].push(b));
  }
  observer.observeFields(co,met,(j,raw,rad)=>{calculate(raw,false);calculate(raw.map((v,k)=>add(v,[-rad[k],rad[k]])),true);},true);
  const rows=table.map((v,j)=>weights.project(v,I('1000000000000')[1],j===1));
  const [D,S,G,V]=rows.slice(0,4).map((row,j)=>matrix(row,j));
  const p1=D.map((row,j)=>add(dot(row,a),rows[4][j]));
  const p0=S.map((row,j)=>sub(dot(row,a),q0[j]));
  const q1=S.map((_,j)=>sub(add(dot(S.map(row=>row[j]),a),rows[6][j]),q0[j]));
  const q2=G.map((row,j)=>add(dot(row.map((v,i)=>add(v,V[j][i])),a),rows[5][j]));
  [p1,p0,q1,q2].forEach((v,j)=>peak[j]=max(peak[j],norm(v)[1]));
 });
 if(previous!==L0||leaves<128)throw Error('incomplete crossing coefficient sweep');
 const [p1,p0,q1,q2]=peak.map(v=>[0n,v]);
 const fourth=mul(sq(ell),sq(ell)),L3=mul(ell,sq(ell));
 const unit=sum([mul(p1,rt(div(scalar(L3,4),I(3)))),mul(p0,rt(scalar(mul(fourth,ell),2))),
    times(I('1.000008'),add(mul(q1,scalar(sq(ell),2)),mul(q2,scalar(L3,2))))]);
 return {state:P.stateSha256,time:P.timesSha256,width:L,firstStart:-7/8,kernelWidthFraction:1/64,
   coefficientInterval:8e-6,trueClosedLeaves:leaves,materialRange:[L0,L1],angularNodes:2*bands,
   fourWeakCoefficients:peak.map(upper),unitResidual:bound(unit),
   allAngleBounds:Object.fromEntries(Object.entries(boxes).map(([k,v])=>[k,[lower(v),upper(v[1])]]))};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const P=readVerifiedPhysicalCache(process.argv[2],'089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb');
 const r=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R487-broad-phase-control-receipt.json',import.meta.url),'utf8'));
 console.log('CROSSING_E7 '+JSON.stringify(crossingTurn(P,r.selected.find(x=>x.m===7))));
}
