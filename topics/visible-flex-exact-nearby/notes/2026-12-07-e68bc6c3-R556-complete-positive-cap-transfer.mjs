import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {deserialize} from 'node:v8';
import {middleDirectionalRows} from './2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs';
import {polarDirectionalRows} from './2026-12-07-e68bc6c3-R539-outer-polar-green-prices.mjs';
// Directed arithmetic for the selected nonlinear field, using its previously certified per-section jet bounds.
const U=1n<<128n;
const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
const ceil=(a,b)=>-floor(-a,b);
function I(v){
 const [part,ex='0']=String(v).toLowerCase().split('e');
 const [integer,frac='']=part.split('.');
 const power=Number(ex)-frac.length;
 const numerator=BigInt((integer||'0')+frac)*U*10n**BigInt(Math.max(0,power));
 const den=10n**BigInt(Math.max(0,-power));
 return [floor(numerator,den),ceil(numerator,den)];
}
const low=a=>a.reduce((x,y)=>x<y?x:y),high=a=>a.reduce((x,y)=>x>y?x:y);
const plus=(...a)=>a.reduce(([l,h],[s,t])=>[l+s,h+t],I(0));
const minus=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const times=(...a)=>a.reduce((x,y)=>{const t=x.flatMap(v=>y.map(w=>v*w));return[floor(low(t),U),ceil(high(t),U)];},I(1));
const div=(a,b)=>{if(b[0]<=0n)throw Error('denominator');return times(a,[floor(U*U,b[1]),ceil(U*U,b[0])]);};
const sq=a=>times(a,a),abs=a=>[0n,high([-a[0],a[1]])];
function intsqrt(n){
 if(n<0n)throw Error('radicand');if(n<2n)return n;
 let r=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const y=(r+n/r)>>1n;if(y>=r)return r;r=y;}
}
const rt=a=>[intsqrt(a[0]*U),1n+intsqrt(a[1]*U)];
const hyp=(a,b)=>rt(plus(sq(a),sq(b)));
const up=x=>Number(x[1])/Number(U)*(1+3e-15)+1e-30;
const down=x=>Number(x[0])/Number(U)*(1-3e-15)-1e-30;

const A=plus,P=times,D=div,Z=I(0),O=I(1),H=x=>Number(x[1])/2**128*(1+4e-15)+1e-30;
const positiveFloat=x=>I((Number(x)*(1+1e-12)+1e-15).toPrecision(17));
const imin=(a,b)=>[a[0]<b[0]?a[0]:b[0],a[1]<b[1]?a[1]:b[1]];
const imax=(a,b)=>[a[0]>b[0]?a[0]:b[0],a[1]>b[1]?a[1]:b[1]];
const eta=D(I('2.135727e-9'),I(16)),W=I('4.4243'),P0=I('1.512'),A0=I('.513');
function price(jets,basis,section){
 const [h,hp,ha,hss,hm,hcc]=jets;
 const {w,iw,b,W0,X,C,M,K,diff,ratio,u}=basis;
 const {zeta,g,g1,g2}=section;
 const R=P(zeta,sq(iw)),dscale=P(I('2.00001'),g,eta),du=P(g1,eta);
 const q=A(h,I('2.849424e-12')),dp=A(hp,I('2.047814e-11')),da=A(ha,I('2.436718e-12'));
 const dW=A(P(I(2),q),P(A(O,dscale),A(P(I(2),P0,dp),P(I(2),A0,da),sq(dp),sq(da))),P(dscale,I('2.55')));
 const frame=(H,b0,s,a)=>A(P(dscale,b0),P(A(O,dscale),A(H,I('1.006e-9'),P(du,iw,A(s,a)))));
 const dX=frame(hss,A(O,X),P0,dp),dM=frame(hm,M,A0,da),dC=frame(hcc,A(O,C),P0,dp);
 const dK=A(P(dscale,K),P(A(O,dscale),g2,eta));
 const F=A(I('1.885e-9'),P(C,dX),P(X,dC),P(I(2),M,dM),P(dX,dC),sq(dM),P(K,dW),P(dK,A(W,dW)));
 const DV=A(P(I(2),dK),D(P(I(3),F),minus(W0,dW))),qs=D(O,minus(O,D(dC,b))),dpR=P(w,dp,R);
 const density=P(qs,A(P(W,A(P(I(2),dK),P(I(2),K,dscale))),D(P(I(3),F),minus(O,D(dW,W0))),P(I(2),K,W,dpR),P(W,DV,A(dpR,dscale))));
 const drift=P(qs,W,R,A(P(du,diff),P(A(u,du),A(dX,dC)),P(u,ratio,dC)));
 const lower=P(qs,W,I(2),K,D(dC,b));
 const deltaD=P(D(O,P(W0,rt(W0))),A(dC,P(A(C,dC),D(P(I('1.501'),dW),minus(W0,dW)))));
 return {T:A(density,drift,lower),density,drift,lower,deltaD,F,dW,dX,dM,dC,R};
}
// Sampled times bound exact endpoints of R495's nondecreasing piecewise affine upper path.
const landmarks=[
 [[2.1504,'.028177'],[3.9149,'.465527']],
 [[1.3999,'.006179'],[3.0166,'.025067'],[4.0833,'.123323'],[4.8666,'.475080']]
];
function zBound(side,t){
 const q=landmarks[side].find(([breakpoint])=>t+1e-10<breakpoint);
 return I(q?q[1]:side?'3.042810':'1.275516');
}
function outwardInvW(t0,step,cut){
 const t=P(I('.97'),t0,step);
 let term=O,sum=O;
 for(let k=1;k<=24;k++){term=D(P(term,t),I(k));sum=A(sum,term);}
 return D(O,P(cut,sum));
}
export function positiveTransfer(mid,outer){
 const mj=middleDirectionalRows(mid,3),pj=[false,true].map(n=>polarDirectionalRows(outer,3,n));
 const region=[[],[],[],[]];
 const Tn=11.969690529955187;
 const scaled=(a,k)=>a.map(v=>P(I(v),I(k)));
 for(const side of [0,1]){
  const zcap=I(side?'3.042810':'1.275516'),b=I(side?'.4724':'.5507'),W0=I(side?'1.1246':'.6444'),Ccap=I(side?'1.398':'2.88');
  for(let i=0;i<mid.upper.length;i++){
   const l=mid.groups[i],r=mid.groups[i+1];if(side?r<6.230:l>4.672)continue;
   const a=mid.upper[i].map(positiveFloat),invJ=P(W,rt(W)),C=imin(Ccap,P(a[12],invJ));
   const basis={b,W0,X:imin(I('8.152'),P(a[14],invJ)),C,M:imin(I('1.141'),P(a[13],invJ)),K:imin(I('2.51'),a[15]),
      w:a[7],iw:a[8],u:imin(I('1.002'),a[9]),ratio:a[10],diff:imin(I('7.764'),P(a[10],C))};
   const active=l<6.757&&r>4.647;
   region[2*side].push(price(scaled(mj[i],'2.24'),basis,{zeta:zBound(side,side?Tn-l:r),g:I('1.235'),g1:active?I('13.261'):Z,g2:active?I('2499.092'):Z}));
  }
  const rows=outer.rows.filter(v=>v.side===(side?'north':'south')),N=240,len=I(side?'3.0599999999':'2.3999999999'),step=D(len,I(N)),cut=I(side?'.00973327':'.01831563');
  for(let i=0;i<N;i++){
   const end=(i+1)*(side?3.06:2.4)/N;
   const row=rows.find(v=>v.length+1e-10>=end);if(!row)throw Error('missing collar record');
   const ratio=positiveFloat(row.ellipticCoefficients[0]),C=Ccap;
   const basis={b,W0,X:P(C,A(O,ratio)),C,M:P(C,D(positiveFloat(row.ellipticCoefficients[1]),I(2))),K:I(side?'2.51':'.999'),
    w:positiveFloat(row.wUpper),iw:outwardInvW(I(i),step,cut),u:I('1.002'),ratio,diff:P(ratio,C)};
   region[2*side+1].push(price(scaled(pj[side].jets[i],'2'),basis,{zeta:zBound(side,end),g:side?I('1.235'):Z,g1:Z,g2:Z}));
  }
 }
 const summary=region.map(rows=>Object.fromEntries(Object.keys(rows[0]).map(k=>[k,H(rows.reduce((a,r)=>imax(a,r[k]),Z))])));
 const robin=[['1.347589683','1.275515444'],['.459475923','3.042809897']].map(([norm,z],s)=>H(P(A(I(norm),I(Math.max(summary[2*s].deltaD,summary[2*s+1].deltaD))),I(z))));
 if(summary.some(a=>a.T>=.005)||robin[0]>=1.720||robin[1]>=1.399)throw Error(JSON.stringify({summary,robin}));
 return {scaleBits:128,energy:'2.135727e-9',norm:'physical time and dtheta/(2pi)',names:['southMiddle','southPolar','northMiddle','northPolar'],summary,robin};
}

// Optional verification from the already hash-identified one-day physical cache.
export function checkClock(path,reported){
 const raw=readFileSync(path),sha=x=>createHash('sha256').update(x).digest('hex');
 if(sha(raw)!=='089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb')throw Error('physical cache');
 const data=deserialize(raw),t=data.currentTimes;
 if(t.length!==7232||sha(JSON.stringify(t))!=='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8')throw Error('material clock');
 const ids=[[64,128],[7168,7104,7040,6976]],sides=reported.parts.polarSupersolutions.sides;
 return ids.map((list,s)=>list.map((i,k)=>{
   const n=s?i:i+1,sample=sides[s].entireAssumingAbsFAtMostOneOver600.sample.find(v=>v.i===i);
   const out=s?t[7231]-t[n]:t[n];
   if(!(out-1e-12>landmarks[s][k][0] && sample.zUpper+1e-12<Number(landmarks[s][k][1])))throw Error('landmark');
   return {panel:i,node:n,materialTime:t[n],envelope:sample.zUpper};
 }));
}

if(process.argv[1]?.endsWith('R556-complete-positive-cap-transfer.mjs')){
 if(process.argv[2]){
   const receipt=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json',import.meta.url)));
   console.log(JSON.stringify(checkClock(process.argv[2],receipt),null,2));
 }else{
   const read=n=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-'+n+'-coefficient-receipt.json',import.meta.url)));
   console.log(JSON.stringify(positiveTransfer(read('middle-radial'),read('outer-polar')),null,2));
 }
}
