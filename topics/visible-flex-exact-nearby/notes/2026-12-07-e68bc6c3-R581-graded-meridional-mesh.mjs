import {readFileSync} from 'node:fs';
import {I,U,Z,ONE,add,sub,mul,div,sq,sqrt,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const hi=(a,b)=>a[1]>b[1]?a:b,ceil=x=>Number((x[1]+ONE-1n)/ONE);
function count(mid,m,goal){
 const n=I(3*m),pi=I('3.14'),inflate=x=>add(mul(I(x),I('1.00000000000005')),I('1e-110'));
 let ec=U;for(let j=1;j<=m;j++)ec=add(ec,div(I(2),sqrt(I(1+9*j*j))));
 const C=sqrt(mul(I('1.000000001'),ec)),rho=add(mul(mul(I('1.3344e-8'),C),add(div(I(2),I('.629')),I('25.467'))),div(mul(I('5.049e-9'),I('12.1')),I('.629')));
 const a=4.670,c=6.233,points=[a,...mid.groups.filter(x=>x>a&&x<c),c],totals=Array(m+1).fill(0);
 let inverse=Z,dmin=I(9),common=0;
 for(let k=0;k+1<points.length;k++){
  const l=points[k],r=points[k+1],L=sub(I(r),I(l)),i=mid.groups.findIndex((x,j)=>j<96&&x<=l&&mid.groups[j+1]>=r);
  if(i<0)throw Error('uncovered central group');
  const row=mid.upper[i],D=sub(sub(div(U,inflate(row[0])),I('.000028')),rho),S=add(inflate(row[13]),I('.000022')),G=add(add(inflate(row[14]),I('.000045')),rho),V=add(add(scale(mul(sq(inflate(row[7])),mul(inflate(row[11]),inflate(row[15]))),2),I('.000014575')),rho);
  const pool=sub(D,I(goal)),lin=mul(n,S),w=add(mul(sq(n),G),V),q=div(pool,add(lin,sqrt(add(sq(lin),mul(w,pool)))));
  let pmax=Z,vmax=Z,H2=U;
  for(let j=0;j<=m;j++){
   const nj=I(3*j),wj=add(mul(sq(nj),G),V),qj=mul(q,sqrt(div(w,wj))),N=Math.max(1,ceil(div(L,mul(pi,qj))));
   const P=div(L,mul(pi,I(N)));totals[j]+=N;
   pmax=hi(pmax,mul(nj,P));vmax=hi(vmax,mul(wj,sq(P)));H2=hi(H2,add(U,mul(add(U,sq(nj)),sq(P))));
   if(j===m)common+=N;
  }
  const d=sub(D,add(scale(mul(S,pmax),2),vmax));
  if(d[0]<I(goal)[0])throw Error('lower bound');if(d[0]<dmin[0])dmin=d;inverse=hi(inverse,div(H2,d));
 }
 return {m,goal,groups:points.length-1,common,dimension:totals.reduce((x,y)=>x+y+1,2),lowest:totals[0],highest:totals[m],minimum:toFloat(dmin)[0],middleInverse:toFloat(inverse)[1]};
}
const mid=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json',import.meta.url),'utf8'));
console.log(JSON.stringify([46,96,192,354].map(m=>count(mid,m,'.06'))));
