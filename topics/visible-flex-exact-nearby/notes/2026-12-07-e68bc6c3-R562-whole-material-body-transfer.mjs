import {I,Z,U,add,sub,mul,div,sq,sqrt,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {middleDirectionalRows} from './2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs';
import {polarDirectionalRows} from './2026-12-07-e68bc6c3-R539-outer-polar-green-prices.mjs';
import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
const sum=(...v)=>v.reduce(add,Z),prod=(...v)=>v.reduce(mul,U);
const top=a=>toFloat(a)[1],hi=(a,b)=>a[1]>b[1]?a:b,inf=(a,b)=>a[0]<b[0]?a:b;
const positive=a=>[a[0]>0n?a[0]:0n,a[1]>0n?a[1]:0n];
const floorSource=a=>add(mul(I(a),I('1.00000000000004')),I('1e-120'));
const spec={
 3:{energy:'2.135727e-9',shell:'3.25e-6',width:7/2048,left:6.212,right:6.231,threshold:'.000024'},
 7:{energy:'3.465329e-9',shell:'3.30e-6',width:1/2048,left:6.23048,right:6.23300,threshold:'.000109'}
};
function evaluateCell(r,m,inside){
 const p=spec[m],eta=div(I(p.energy),I(16)),xi=I(p.shell),ell=I(p.width),w=I('1.58'),w2=sq(w);
 const z=r.jet.map((x,j)=>add(mul(I(r.factor),I(x)),I(['2.85e-12','2.048e-11','2.437e-12','1.006e-9','1.006e-9','1.006e-9'][j])));
 let gamma=mul(I('1.235'),eta),slope=mul(I(14),eta),curvature=mul(I('2499.092'),eta);
 if(inside){
  const A=I('2.32'),A1=I('.789'),A2=I('3.132'),u=I('.4'),g=mul(xi,sq(ell)),g1=mul(xi,ell);
  gamma=add(gamma,g);slope=add(slope,div(g1,w));curvature=add(curvature,div(xi,w2));
  [mul(A,g),div(mul(A,g1),w),div(mul(A1,g),w),div(mul(A,add(xi,mul(u,g1))),w2),div(mul(A1,add(g1,mul(u,g))),w2),
   div(add(mul(A2,g),prod(u,A,g1)),w2)].forEach((v,i)=>{z[i]=add(z[i],v);});
 }
 const e=exp(gamma),e2=sq(e),de=sub(e,U),de2=sub(e2,U),[v,rad,ang,rr,ra,aa]=z;
 const dp=add(mul(de,r.P),mul(e,rad)),da=add(mul(de,r.A),mul(e,ang));
 const dw=sum(scale(v,2),mul(dp,add(scale(r.P,2),dp)),mul(da,add(scale(r.A,2),da)));
 const H=(h,b,g)=>add(mul(de2,add(U,b)),mul(e2,add(h,mul(slope,g))));
 const dx=H(rr,r.X,add(r.P,rad)),dm=H(ra,r.M,add(r.A,ang)),dc=H(aa,r.C,add(r.P,rad));
 const kphys=add(mul(de2,r.K),mul(e2,curvature)),dk=mul(sq(r.w),curvature),wlow=sub(r.W,dw);
 if(wlow[0]<=0n||sub(r.cm,dc)[0]<=0n)throw Error('nonpositive denominator');
 const wn=sub(U,div(dw,r.W)),rho=div(U,mul(wn,sqrt(wn))),rel=sub(rho,U),j=mul(r.J,rho);
 const radial=add(mul(rel,r.D),mul(j,dc)),mixed=add(mul(rel,r.S),mul(j,dm)),rawAngular=add(mul(rel,r.XJ),mul(j,dx));
 const deltaKW=add(mul(kphys,add(I('4.426'),dw)),mul(r.K,dw));
 const fj0=mul(r.J,I('1.885e-9')),fj=mul(rho,sum(fj0,mul(r.D,dx),mul(r.XJ,dc),scale(mul(r.S,dm),2),
   mul(r.J,sum(mul(dx,dc),sq(dm),deltaKW))));
 const ct=sub(r.cm,dc),ctRatio=sub(U,div(dc,r.cm)),t0=add(r.XJ,div(fj0,r.cm));
 const typeAngular=sum(mul(rel,t0),div(mul(j,add(scale(mul(r.mc,dm),2),mul(r.xc,dc))),ctRatio),
   div(mul(j,sum(sq(dm),deltaKW,div(mul(I('1.885e-9'),dc),r.cm))),ct));
 const potential=sum(scale(add(prod(r.J,r.K,sq(r.w),rel),mul(j,dk)),2),
  prod(I(3),sq(r.w),add(div(mul(e2,fj),wlow),div(fj0,r.W))));
 return {radial,mixed,angular:hi(rawAngular,typeAngular),potential};
}
export function materialBodyTransfer(mid,polar,m,provided){
 const p=spec[m],whole={radial:Z,mixed:Z,angular:Z,potential:Z},threshold=I(p.threshold);
 let excess=Z,count=0;
 function charge(r,length,inside=false){
  const v=evaluateCell(r,m,inside);for(const k of Object.keys(whole))whole[k]=hi(whole[k],v[k]);
  excess=add(excess,mul(length,positive(sub(v.potential,threshold))));count++;
 }
 for(const north of [false,true]){
  const grid=provided?(north?provided.n:provided.s):polarDirectionalRows(polar,m,north).jets;
  const width=div(I(north?'3.060000001':'2.400000001'),I(240));
  for(let i=0;i<grid.length;i++){
   const w=inf(I('.208'),mul(I(north?'.009734':'.01832'),exp(prod(I('1.002'),width,I(i+1)))));
   charge({jet:grid[i],factor:'2',J:I('.156'),D:prod(I('.156'),I('3.860')),S:prod(I('.156'),I('.071')),XJ:prod(I('.156'),I('4.274')),
   K:I(3),w,P:I('.794'),A:I('.015'),W:I('3.46'),X:I('4.274'),M:I('.071'),C:I('3.860'),cm:I('.38821'),mc:I('.0182'),xc:I('1.107')},width);
  }
 }
 const jmid=provided?provided.jets:middleDirectionalRows(mid,m);
 for(let i=0;i<jmid.length;i++){
  const t=mid.upper[i].map(floorSource),J=t[11],cm=hi(I('.38821'),div(U,mul(t[0],J)));
  const r={jet:jmid[i],factor:'2.24',J,D:t[12],S:t[13],XJ:t[14],K:t[15],w:t[7],P:I('1.512'),A:I('.513'),
    W:exp(scale(log(J),-2,3)),X:I('8.152'),M:I('1.141'),C:I('7.525'),cm,mc:div(t[2],I(2)),xc:t[1]};
  const a=mid.groups[i],b=mid.groups[i+1],margin=I('1e-12'),length=add(sub(I(b),I(a)),margin);
  if(a<p.right&&b>p.left){
   const l=Math.max(a,p.left),u=Math.min(b,p.right);
   charge(r,add(sub(I(u),I(l)),margin),true);
   charge(r,add(sub(length,sub(I(u),I(l))),margin));
  }else charge(r,length);
 }
 const grad=add(hi(whole.radial,whole.angular),whole.mixed),raw=add(hi(grad,threshold),mul(I('1.000000001'),excess));
 return {m,activeAngularModes:'all',cells:count,gradientCoefficient:top(grad),pointwise:Object.fromEntries(Object.entries(whole).map(([k,v])=>[k,top(v)])),threshold:p.threshold,integratedExcess:top(excess),completeH1FormDifference:top(raw)};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const read=s=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-'+s+'-coefficient-receipt.json',import.meta.url)));
 const mid=read('middle-radial'),polar=read('outer-polar');
 console.log(JSON.stringify([3,7].map(m=>materialBodyTransfer(mid,polar,m)),null,2));
}
