// Principal-form remainder after the signed physical P24 field variation.
import { readFileSync, writeFileSync } from 'node:fs';
import { I,Z,U,add,sub,mul,div,sq,sqrt,scale,exp,log,toFloat } from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import { lockedTube } from './2026-12-07-e68bc6c3-R580-interior-physical-lock.mjs';
const take=(name)=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-'+name+'-coefficient-receipt.json',import.meta.url),'utf8'));
const middle=take('middle-radial');
middle.upper[56]=middle.upper[56].map((x,j)=>Math.max(x,[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181][j]));
const {rows}=lockedTube(true,true);
const sum=(...a)=>a.reduce(add,Z),prod=(...a)=>a.reduce(mul,U);
const inflate=x=>add(mul(I(x),I('1.00000000000004')),I('1e-116'));
const tr=a=>toFloat(a)[1],eta=div(I('4.505093e-11'),I(16)),xi=I('2.482509e-7');
const T=11.969690529955187;
const support=[6.215780,6.229946];
function price(jets,ref,shell){
 const [v,t,a,x,m,c]=jets.map(inflate);
 const {P,A,W,C,M,X,K,w}=ref;
 const dw=sum(scale(v,2),scale(add(mul(P,t),mul(A,a)),2),sq(t),sq(a));
 const low=sub(W,dw);
 if(low[0]<=0n)throw Error('field segment reaches zero');
 const J=div(U,mul(low,sqrt(low))),Jp=div(scale(J,3,2),low),Jpp=div(scale(J,15,8),sq(low));
 const remJ=add(mul(Jp,add(sq(t),sq(a))),mul(Jpp,sq(dw))),shiftJ=mul(Jp,dw);
 const rest=[C,M,X].map((coeff,i)=>add(mul(coeff,remJ),mul([c,m,x][i],shiftJ)));
 // The separately charged complete residual/geometric potential includes its
 // change; add the absolute linear field term already in the signed Hessian.
 const addPotential=prod(I(2),K,sq(w),Jp,sum(scale(v,2),scale(add(mul(P,t),mul(A,a)),2)));
 const w0=I('1.58'),w2=sq(w0),ell=I(7/2048),ac=I('2.32'),a1=I('.789'),a2=I('3.132'),u=I('.4');
 const gam0=shell?mul(xi,sq(ell)):Z,gam1=shell?mul(xi,ell):Z;
 const gam=add(mul(I('1.235'),eta),gam0),slope=add(mul(I(14),eta),div(gam1,w0));
 const y=shell?[mul(ac,gam0),div(mul(ac,gam1),w0),div(mul(a1,gam0),w0),
      div(mul(ac,add(xi,mul(u,gam1))),w2),div(mul(a1,add(gam1,mul(u,gam0))),w2),div(add(mul(a2,gam0),prod(u,ac,gam1)),w2)]:[Z,Z,Z,Z,Z,Z];
 const e=exp(gam),e2=sq(e),p1=add(P,t),a0=add(A,a);
 const dp=add(mul(sub(e,U),p1),mul(e,y[1])),da=add(mul(sub(e,U),a0),mul(e,y[2]));
 const dW=sum(scale(y[0],2),mul(dp,add(scale(p1,2),dp)),mul(da,add(scale(a0,2),da)));
 const L=sub(low,dW);
 if(L[0]<=0n)throw Error('metric segment reaches zero');
 const j=div(U,mul(L,sqrt(L))),dj=prod(I(1.5),j,div(dW,L));
 const principal=[C,M,X].map((h,i)=>{
   const old=add(h,[c,m,x][i]),p=i===1?add(a0,y[2]):add(p1,y[1]);
   const moved=add(mul(sub(e2,U),add(U,old)),mul(e2,add([y[5],y[4],y[3]][i],mul(slope,p))));
   return sum(rest[i],mul(j,moved),mul(old,dj));
 });
 return [...principal,addPotential].map(tr);
}
const out=[];
for(let b=0;b<2;b++){
 const width=(b?3.0599999999:2.3999999999)/240;
 for(let i=0;i<240;i++){
  const wcap=mul(I(b?'.009734':'.01832'),exp(prod(I('1.002'),I(b?'3.060000001':'2.400000001'),div(I(i+1),I(240)))));
  const w=wcap[1]<I('.208')[1]?wcap:I('.208');
  const lo=b?T-(i+1)*width:i*width,hi=b?T-i*width:(i+1)*width;
  out.push([Math.max(0,lo-4e-12),Math.min(T,hi+4e-12),...price(rows.polar[b].jets[i],{P:I('.794'),A:I('.015'),W:I('3.46'),C:I('3.860'),M:I('.071'),X:I('4.274'),K:I(3),w},false)]);
 }
}
for(let i=0;i<96;i++){
 const v=middle.upper[i].map(inflate),W=exp(scale(log(v[11]),-2,3));
 const ref={P:I('1.512'),A:I('.513'),W,C:I('7.525'),M:I('1.141'),X:I('8.152'),K:v[15],w:v[7]};
 const lo=middle.groups[i],hi=middle.groups[i+1],m=[lo,...support.filter(t=>lo<t&&t<hi),hi];
 for(let k=0;k<m.length-1;k++){
  out.push([m[k]-3e-12,m[k+1]+3e-12,...price(rows.middle[i],ref,m[k]<support[1]&&m[k+1]>support[0])]);
 }
}
out.sort((a,b)=>a[0]-b[0]);let end=0;
for(const [l,r] of out){if(l>end)throw Error('incomplete physical state');end=Math.max(end,r);}
if(end<T)throw Error('missed north cut');
writeFileSync(process.argv[2],out.map(x=>JSON.stringify(x)).join('\n')+'\n');
console.log(JSON.stringify({rows:out.length,maximum:[0,1,2,3].map(i=>Math.max(...out.map(q=>q[i+2])))}));
