/* Complete principal remainder after the signed E46 field derivative at R497. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const read=(path,digest)=>{
 const v=readFileSync(path);
 if(createHash('sha256').update(v).digest('hex')!==digest)throw Error('different signed tube');
 return v.toString('utf8');
};
const rows=JSON.parse(read(process.argv[2],'46740e61729748d724517a408fad1a14557318e766f7864bd6fe3455e229cc22'));
const total=read(process.argv[3],'e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848').trim().split('\n').map(JSON.parse);
const middle=JSON.parse(readFileSync(new URL('2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json',import.meta.url),'utf8'));
middle.upper[56]=middle.upper[56].map((x,k)=>Math.max(x,[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181][k]));
const sum=(...x)=>x.reduce(add,Z),prod=(...x)=>x.reduce(mul,U),mx=(x,y)=>x[1]>y[1]?x:y;
const inflate=x=>add(mul(I(x),I('1.00000000000004')),I('1e-116'));
const useLocal=process.argv.includes('--local-curvature');
const separate=process.argv.includes('--separate-reference');
if(separate&&!useLocal)throw Error('separating the measured reference requires local physical radii');
const eta=I(useLocal?'1.030581e-12':'1.350335e-12'),xi=I(useLocal?'1.8463060e-7':'2.170103e-7'),ell=I(7/2048);
const w0=I('1.58'),w2=sq(w0),ac=I('2.32'),a1=I('.789'),a2=I('3.132'),su=I('.4');

let curvatureGrid, relativeCuts=[];
if(useLocal){
 const {physicalSlopeCurvature}=await import('./2026-12-06-e68bc6c3-R487-low-schur-physical-curvature-column.mjs');
 const data=JSON.parse(readFileSync(new URL('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url),'utf8'));
 const model=physicalSlopeCurvature(data,4.061398403453756e-6,6.581255954053919e-7);
 const bits=1n<<128n, left=bits/64n, right=bits*17n/8n;
 const cuts=[...new Set([left,right,...model.pieceCuts.flat(),...Array.from({length:1089},(_,i)=>BigInt(i)*bits/512n)])]
   .filter(t=>t>=left&&t<=right).sort((a,b)=>a<b?-1:a>b?1:0);
 const mag=v=>(v[1]>-v[0]?v[1]:-v[0])<<32n;
 curvatureGrid=cuts.slice(1).map((t,i)=>{
   const z=model.at([cuts[i],t]);
   return [Number(cuts[i])/2**128,Number(t)/2**128,mag(z.c),mag(z.dc)];
 });
 // Partitioning boundaries may be rounded. The physical-to-relative query
 // widens both ends before it chooses every intersected Q128 model row.
 relativeCuts=Array.from({length:545},(_,i)=>4.63176731631273+i/256);
}
function metricColumn(lo,hi,inv){
 if(!useLocal||!inv)return [I(14),I('2499.092')];
 const l=lo-4.63176731631273-5e-13,r=hi-4.63176731631273+5e-13;
 let g=0n,dg=0n;
 for(const [a,b,c,dc] of curvatureGrid)if(a<=r&&l<=b){if(c>g)g=c;if(dc>dg)dg=dc;}
 const oldSlope=I(14),oldCurv=I('2499.092'),cs=mul([0n,g],inv),cd=mul([0n,dg],sq(inv));
 return [cs[1]<oldSlope[1]?cs:oldSlope,cd[1]<oldCurv[1]?cd:oldCurv];
}

function price(jets,ref,shell,type,flat,first,pv,clock){
 const [g1,g2]=metricColumn(clock[0],clock[1],ref.inv);
 const [v,t,a,x,m,c]=jets.map(inflate),{P,A,W,C,M,X,K,w,cm}=ref;
 const dw1=sum(scale(v,2),scale(add(mul(P,t),mul(A,a)),2)),dw2=add(sq(t),sq(a));
 const dw=add(dw1,dw2),low=sub(W,dw);
 if(low[0]<=0n)throw Error('zero scalar denominator');
 const j0=div(U,prod(W,sqrt(W))),jz=div(U,prod(low,sqrt(low)));
 const jp=div(scale(jz,3,2),low),jpp=div(scale(jz,15,8),sq(low));
 const remJ=add(mul(jp,dw2),mul(jpp,sq(dw))),shiftJ=mul(jp,dw);
 const old=[C,M,X],h=[c,m,x],fixed=old.map((u,i)=>add(mul(u,remJ),mul(h[i],shiftJ)));
 const gam0=shell?mul(xi,sq(ell)):Z,gam1=shell?mul(xi,ell):Z;
 const gamma=add(mul(I('1.235'),eta),gam0),slope=add(mul(g1,eta),div(gam1,w0));
 const y=shell?[mul(ac,gam0),div(mul(ac,gam1),w0),div(mul(a1,gam0),w0),
    div(mul(ac,add(xi,mul(su,gam1))),w2),div(mul(a1,add(gam1,mul(su,gam0))),w2),
    div(add(mul(a2,gam0),prod(su,ac,gam1)),w2)]:[Z,Z,Z,Z,Z,Z];
 const e=exp(gamma),e2=sq(e),p1=add(P,t),a0=add(A,a);
 const dp=add(mul(sub(e,U),p1),mul(e,y[1])),da=add(mul(sub(e,U),a0),mul(e,y[2]));
 const wm=sum(scale(y[0],2),mul(dp,add(scale(p1,2),dp)),mul(da,add(scale(a0,2),da)));
 const L=sub(low,wm);
 if(L[0]<=0n)throw Error('zero metric denominator');
 const j=div(U,prod(L,sqrt(L))),dj=div(prod(I('1.5'),j,wm),L);
 const mov=old.map((q,i)=>add(mul(sub(e2,U),sum(U,q,h[i])),
     mul(e2,add([y[5],y[4],y[3]][i],mul(slope,i===1?add(a0,y[2]):add(p1,y[1]))))));
 const p=old.map((q,i)=>sum(fixed[i],mul(j,mov[i]),mul(add(q,h[i]),dj)));
 if(type){
   const fb=I('1.885e-9'),Y=add(X,div(fb,cm)),cc=sub(cm,c),ct=sub(cc,mov[0]);
   if(ct[0]<=0n)throw Error('zero type-fixed denominator');
   const delta1=div(sum(scale(mul(M,m),2),mul(K,dw1),mul(Y,c)),cm);
   const remY=div(sum(sq(m),mul(K,dw2),mul(delta1,c)),cc),yd=add(delta1,remY);
   const dk=add(mul(sub(e2,U),K),mul(e2,add(mul(g2,eta),shell?div(xi,w2):Z)));
   const ym=div(sum(mul(mov[1],add(scale(add(M,m),2),mov[1])),mul(K,wm),
       useLocal?Z:mul(dk,sum(I('4.426'),dw,wm)),mul(add(Y,yd),mov[0])),ct);
   const cubicDifference=sum(separate?Z:mul(j0,div(fb,cm)),mul(Y,remJ),mul(yd,shiftJ),mul(j0,remY),
       mul(add(Y,yd),dj),mul(j,ym),useLocal?div(dk,mul(ct,sqrt(L))):Z);
   p[2]=flat?cubicDifference:mx(p[2],cubicDifference);
 }
 if(first){
   // The compact type change vanishes here. Price the whole true difference
   // and the subtracted linear term separately, including the high extension.
   for(let i=0;i<3;i++)p[i]=sum(I(pv[i]),mul(old[i],mul(jp,dw1)),mul(j0,h[i]));
 }
 p.push(sum(I(pv[3]),prod(I(2),K,sq(w),jp,dw1)));
 if(separate)p.push(type?div(sq(ref.inv),cm):Z,type?div(U,cm):Z);
 return p.map(x=>toFloat(x)[1]);
}
const T=11.969690529955187,rowsOut=[];
function take(lo,hi,jet,ref,first=false){
 const points=[lo,...[4.29,4.54,6.215780,6.229946,6.86,7.11,...relativeCuts].filter(t=>lo<t&&t<hi),hi].sort((a,b)=>a-b);
 for(let i=1;i<points.length;i++){
  const l=points[i-1],r=points[i],pv=total.filter(s=>s[0]<r&&s[1]>l);
  if(!pv.length)throw Error('missing actual material cell');
  rowsOut.push([Math.max(0,l-4e-12),Math.min(T,r+4e-12),
   ...price(jet,ref,l<6.229946&&r>6.215780,l<7.11&&r>4.29,l>=4.54&&r<=6.86,first,
            Array.from({length:4},(_,k)=>Math.max(...pv.map(s=>s[2+k]))),[l,r])]);
 }
}
for(let b=0;b<2;b++){
 const width=(b?3.0599999999:2.3999999999)/240;
 for(let i=0;i<240;i++){
  const wcap=mul(I(b?'.009734':'.01832'),exp(prod(I('1.002'),I(b?'3.060000001':'2.400000001'),div(I(i+1),I(240)))));
  const w=wcap[1]<I('.208')[1]?wcap:I('.208');
  const jet=rows.polar[b].jets[i].slice();
  if(!i)jet[3]=toFloat(add(I(jet[3]),I('1.5e-7')))[1];
  take(b?T-(i+1)*width:i*width,b?T-i*width:(i+1)*width,jet,
    {P:I('.794'),A:I('.015'),W:I('3.46'),C:I('3.860'),M:I('.071'),X:I('4.274'),K:I(3),w},!i);
 }
}
for(let i=0;i<96;i++){
 const u=middle.upper[i].map(inflate),W=exp(scale(log(u[11]),-2,3));
 take(middle.groups[i],middle.groups[i+1],rows.middle[i],
 {P:I('1.514'),A:I('.514'),W,C:I('7.525'),M:I('1.141'),X:I('8.152'),K:u[15],w:u[7],inv:u[8],
  cm:mx(I('.38821'),div(U,prod(u[0],u[11])))});
}
rowsOut.sort((a,b)=>a[0]-b[0]);let end=0;
for(const r of rowsOut){if(r[0]>end||r[0]>=r[1])throw Error('time coverage');end=Math.max(end,r[1]);}
if(end!==T)throw Error('missing north pole');
const bytes=rowsOut.map(r=>JSON.stringify(r)).join('\n')+'\n';
if(process.argv[4])writeFileSync(process.argv[4],bytes);
console.log(JSON.stringify({rows:rowsOut.length,sha256:createHash('sha256').update(bytes).digest('hex'),
max:Array.from({length:4},(_,i)=>Math.max(...rowsOut.map(q=>q[i+2])))}));
