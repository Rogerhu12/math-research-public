import {I,Z,U,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {middleDirectionalRows} from './2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs';
import {polarDirectionalRows} from './2026-12-07-e68bc6c3-R539-outer-polar-green-prices.mjs';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
const sum=(...v)=>v.reduce(add,Z),prod=(...v)=>v.reduce(mul,U),smaller=(a,b)=>a[1]<b[1]?a:b;
const top=a=>toFloat(a)[1],roundPositive=v=>add(mul(I(v),I('1.00000000000004')),I('1e-120'));
export function angularSource(mid,polar,m,stored){
 const seven=m===7;if(!seven&&m!==3)throw Error('unsupported shooting proof');
 const energy=I(seven?'3.465329e-9':'2.135727e-9'),eta=scale(energy,1,16),xi=I(seven?'3.30e-6':'3.25e-6');
 const ell=I(seven?1/2048:7/2048),left=seven?6.23048:6.212,right=seven?6.233:6.231;
 const strip=I('.017'),inflate=exp(scale(strip,m)),P=I('1.511'),A=I('.512'),X=I('8.152'),M=I('1.141'),C=I('7.525');
 let bodySq=Z,cells=0,point=Z,cone=U;
 function cell(jet,factor,w,length,inside){
  const fixed=['2.85e-12','2.048e-11','2.437e-12','1.006e-9','1.006e-9','1.006e-9'];
  const z=jet.map((x,i)=>add(mul(I(factor),I(x)),I(fixed[i])));
  let g=mul(I('1.235'),eta),s=scale(eta,14),k=mul(I('2499.092'),eta);
  if(inside){
   const w0=I('1.58'),base=I('2.32'),der=I('.789'),u=I('.4'),d=mul(xi,sq(ell)),t=mul(xi,ell);
   g=add(g,d);s=add(s,div(t,w0));k=add(k,div(xi,sq(w0)));
   [mul(base,d),div(mul(base,t),w0),div(mul(der,d),w0),div(mul(base,sum(xi,mul(u,t))),sq(w0)),
    div(mul(der,sum(t,mul(u,d))),sq(w0)),div(sum(mul(I('3.132'),d),prod(u,base,t)),sq(w0))].forEach((v,i)=>{z[i]=add(z[i],v);});
  }
  const [v,rad,ang,rr,ra,aa]=z.map(h=>mul(h,inflate)),e=exp(g),e2=sq(e),de=sub(e,U),de2=sub(e2,U);
  const dp=sum(mul(de,P),mul(e,rad)),da=sum(mul(de,A),mul(e,ang));
  const dw=sum(scale(v,2),mul(dp,sum(scale(P,2),dp)),mul(da,sum(scale(A,2),da)));
  const h=(v,b,t)=>sum(mul(de2,sum(U,b)),mul(e2,sum(v,mul(s,t))));
  const dx=h(rr,X,sum(P,rad)),dc=h(aa,C,sum(P,rad)),dm=h(ra,M,sum(A,ang));
  const K=I('2.478'),dk=sum(mul(de2,K),mul(e2,k)),f=sum(I('2.7927e-8'),mul(C,dx),mul(X,dc),scale(mul(M,dm),2),mul(dx,dc),sq(dm),mul(dk,sum(I('7.001'),dw)),mul(K,dw));
  const wl=sub(I('.56890'),dw),cl=sub(I('.24325'),dc);if(wl[0]<=0n||cl[0]<=0n)throw Error('lost strip');
  if(wl[0]<cone[0])cone=wl;
  const weighted=div(prod(sq(w),e2,f),mul(wl,sqrt(wl)));
  const total=add(weighted,prod(energy,I(43),sum(U,div(dc,I('.24325')))));
  bodySq=sum(bodySq,mul(length,sq(total)));if(total[1]>point[1])point=total;cells++;
 }
 for(const north of [false,true]){
  const grid=stored?(north?stored.n:stored.s):polarDirectionalRows(polar,m,north).jets;
  const len=scale(I(north?'3.060000001':'2.400000001'),1,240);
  grid.forEach((v,i)=>cell(v,2,smaller(I('.208'),prod(I(north?'.009734':'.01832'),exp(prod(I('1.002'),len,I(i+1))))),len,false));
 }
 const grid=stored?stored.jets:middleDirectionalRows(mid,m);
 grid.forEach((v,i)=>{
  const w=roundPositive(mid.upper[i][7]),a=mid.groups[i],b=mid.groups[i+1],len=add(sub(I(b),I(a)),I('1e-12'));
  if(a<right&&b>left){const span=sub(I(Math.min(b,right)),I(Math.max(a,left)));
   cell(v,'2.24',w,add(span,I('1e-12')),true);cell(v,'2.24',w,sub(len,span),false);
  }else cell(v,'2.24',w,len,false);
 });
 const cap=[seven?'1.145217e-12':'1.024412e-12',seven?'1.121299e-13':'8.205169e-14'].map(I);
 const sharp=sqrt(sum(...cap.map(sq))),wide=I('.025'),tbound=I('1.000008');
 const rows=[16,47,128,256,512,1120,2049,4097].map(J=>{
  const wave=sqrt(add(U,I((3*J)**2))),body0=prod(sqrt(I(2)),sqrt(bodySq),exp(scale(strip,-J)));
  const cap0=prod(tbound,smaller(mul(sharp,exp(scale(log(I('1.01')),-J))),mul(wide,exp(scale(log(I('1.04')),-J)))),div(U,sqrt(scale(wave,2))));
  const zero=sum(div(body0,wave),cap0);
  // Each higher loss below is used only once j^r exp(-s j) is decreasing.
  return {firstMaterialIndex:J,dual:top(zero),oneLoss:J<128?null:top(sum(body0,mul(wave,cap0))),twoLosses:J<256?null:top(sum(mul(wave,body0),prod(wave,wave,cap0)))};
 });
 return {m,leaves:cells,positiveRealPartW:toFloat(cone)[0],strip:'.017',peak:top(point),continuationL2:top(sqrt(bodySq)),rows};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=s=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-'+s+'-coefficient-receipt.json',import.meta.url)));
 console.log(JSON.stringify([3,7].map(m=>angularSource(read('middle-radial'),read('outer-polar'),m)),null,2));
}