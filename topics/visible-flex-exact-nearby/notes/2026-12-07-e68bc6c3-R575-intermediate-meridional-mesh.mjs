import {pathToFileURL} from 'node:url';
import {readFileSync} from 'node:fs';
import {I,U,Z,ONE,add,sub,mul,div,sq,sqrt,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
function reductionTable(middle){
 const inflate=x=>add(mul(I(x),I('1.00000000000005')),I('1e-110'));
 const lo=(a,b)=>a[0]<b[0]?a:b,hi=(a,b)=>a[1]>b[1]?a:b;
 const reg=middle.upper.map(row=>({d:sub(div(U,inflate(row[0])),I('.000028')),s:add(inflate(row[13]),I('.000022')),g:add(inflate(row[14]),I('.000045'))}));
 const qc=div(U,I('4549.86')),qf=div(U,I('8160.86')),V=I(4000);
 const bounds=[24,32,46,64,96,128,256,354,355,512,768,896,900];
 return bounds.map(m=>{
  const estimate=(d,s,g,q)=>{const p=mul(I(3*m),q); return sub(d,add(mul(I(2),mul(s,p)),add(mul(g,sq(p)),mul(V,sq(q)))));};
  let polar=estimate(I('.129'),I('.014'),Z,qc),pos=I(8),neg=I(8);
  for(let i=0;i<96;i++){
   const j=Math.min(95,i+1),a=reg[i],b=reg[j],d=lo(a.d,b.d),s=hi(a.s,b.s),g=hi(a.g,b.g);
   const l=middle.groups[i],r=middle.groups[j+1];
   if(l<4.673 || r>6.228)pos=lo(pos,estimate(d,s,Z,qc));
   if(r>4.670 && l<6.233)neg=lo(neg,estimate(d,s,g,qf));
  }
  const d=lo(polar,lo(pos,neg)),factor=add(U,mul(I(1+9*m*m),sq(qc)));
  if(d[0]<=0n)throw Error('nonpositive meridional lower bound '+m);
  return {m,polarLower:toFloat(polar)[0],positiveMiddleLower:toFloat(pos)[0],mixedMiddleLower:toFloat(neg)[0],allDerivativeLower:toFloat(d)[0],zeroNodeMaterialInverse:toFloat(div(factor,d))[1],nodalDimension:19602*(m+1)+2};
 });
}
export function adaptiveMaterialMesh(mid,m,goal){
 const inflate=x=>add(mul(I(x),I('1.00000000000005')),I('1e-110'));
 const ceiling=a=>Number((a[1]+ONE-1n)/ONE),n=I(3*m),pi0=I('3.14');
 let sum=U;for(let j=1;j<=m;j++)sum=add(sum,div(I(2),sqrt(I(1+9*j*j))));const C=sqrt(mul(I('1.000000001'),sum));
 const rho=add(mul(mul(I('1.3344e-8'),C),add(div(I(2),I('.629')),I('25.467'))),div(mul(I('5.049e-9'),I('12.1')),I('.629')));
 const points=[0,...mid.groups,11.969690529955187,4.670,6.233].sort((a,b)=>a-b);
 const counts=[];let total=0,largest=Z,cert=I(8);
 for(let i=0;i+1<points.length;i++){
   const l=points[i],r=points[i+1],j=mid.groups.findIndex((x,k)=>k<96&&x<=l&&mid.groups[k+1]>=r);
   let d=I('.129'),s=I('.014'),g=Z,V=I('.042');
   if(j>=0){const a=mid.upper[j];d=sub(div(U,inflate(a[0])),I('.000028'));s=add(inflate(a[13]),I('.000022'));V=add(scale(mul(sq(inflate(a[7])),mul(inflate(a[11]),inflate(a[15]))),2),I('.000014575'));if(l>=4.67&&r<=6.233)g=add(inflate(a[14]),I('.000045'));}
   d=sub(d,rho);V=add(V,mul(rho,add(U,sq(n))));const L=sub(I(r),I(l)),pool=sub(d,I(goal)),lin=mul(n,s),quad=add(mul(g,sq(n)),V);
   const hmax=div(mul(pi0,pool),add(lin,sqrt(add(sq(lin),mul(quad,pool)))));
   const count=Math.max(1,ceiling(div(L,hmax))),h=div(L,I(count)),q=div(h,pi0);
   const D=sub(d,add(scale(mul(lin,q),2),mul(quad,sq(q))));
   if(D[0]<I(goal)[0])throw Error('cell lower bound');
   if(D[0]<cert[0])cert=D;if(h[1]>largest[1])largest=h;
   counts.push(count);total+=count;
 }
 const H2=add(U,mul(add(U,sq(n)),sq(div(largest,pi0))));
 return {m,goal,weakPotential:toFloat(rho)[1],total,dimension:(total+1)*(m+1)+2,minimum:toFloat(cert)[0],maxStep:toFloat(largest)[1],zeroInverse:toFloat(div(H2,cert))[1],counts};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 const mid=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json',import.meta.url),'utf8'));
 const rows=reductionTable(mid),adaptive=[24,32,128,354,512,900].map(m=>{
  const {counts,...price}=adaptiveMaterialMesh(mid,m,'.06');
  if(counts.reduce((x,y)=>x+y,0)!==price.total)throw Error('mesh count');
  return {...price,withExtraGaugeNodeDimension:price.dimension+m+1};
 });
 if(rows.find(x=>x.m===354).allDerivativeLower<.08797911330||adaptive.find(x=>x.m===354).total!==2152)throw Error('changed intermediate-mode certificate');
 console.log(JSON.stringify({common:rows,adaptive},null,2));
}
