import {writeFileSync} from 'node:fs';
import {I,Z,U,add,sub,mul,div,exp,toFloat,abs,rat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const pa=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+(b[i]||0n));
const pm=(a,b)=>{const c=Array(a.length+b.length-1).fill(0n);a.forEach((x,i)=>b.forEach((y,j)=>c[i+j]+=x*y));return c;};
const pd=a=>a.slice(1).map((x,i)=>x*BigInt(i+1));
const pow=(x,k)=>{let q=U;for(let i=0;i<k;i++)q=mul(q,x);return q;};
const bin=(n,k)=>{let s=1n;for(let i=1;i<=k;i++)s=s*BigInt(n+1-i)/BigInt(i);return s;};
export function bumpBounds(N=2048){
 const h=[0n,1n,-1n],hp=[1n,-2n],h2=pm(h,h),polys=[];let p=[1n];
 for(let n=0;n<=6;n++){polys.push(p);if(n<6)p=pa(pm(h2,pd(p)),pm(pa(hp,pm(h,hp).map(x=>-BigInt(2*n)*x)),p));}
 const output=[];
 for(let n=0;n<=6;n++){
  let maximum=0n,arg=0;
  for(let c=0;c<N;c++){
   const right=rat(BigInt(c+1),BigInt(2*N)),mid=rat(BigInt(2*c+1),BigInt(4*N)),rad=rat(1n,BigInt(4*N));
   const p=polys[n];let pmag=0n;
   for(let j=0;j<p.length;j++){
    let coeff=Z;
    for(let k=j;k<p.length;k++)if(p[k])coeff=add(coeff,mul(I(p[k]*bin(k,j)),pow(mid,k-j)));
    pmag+=mul([0n,abs(coeff)],pow(rad,j))[1];
   }
   const hr=mul(right,sub(U,right));let x=div(U,hr);
   const peak=I(Math.max(4,2*n));if(x[1]<peak[0])x=peak;
   // x^(2n)exp(4-x) is decreasing beyond max(4,2n).
   // Replacing an x>=128 by 128 keeps an upper bound and avoids underflow.
   if(x[0]>I(128)[0])x=I(128);
   const v=mul([0n,pmag],mul(exp(sub(I(4),x)),pow(x,2*n)))[1];
   if(v>maximum){maximum=v;arg=c;}
  }
  output.push({n,max:toFloat([0n,maximum])[1],arg,scaleBits:160,closedCells:N,domain:'[0,1/2]; reflection gives [1/2,1]'});
 }
 const rounded=[1,5,40,600,15000,600000,50000000];
 // The n=0 maximum is exactly 1 by the defining exponent.
 for(let n=1;n<=6;n++)if(output[n].max>=rounded[n])throw Error('bump derivative gate');
 return {status:'directed complete compact bump derivatives through order six',formula:'psi(1+z)=exp(4-1/(z(1-z))) for 0<z<1; zero outside',recursion:'P_(n+1)=h^2 P_n\' + (h\'-2n h h\')P_n; psi^(n)=exp(4-1/h)P_n/h^(2n)',roundedBounds:rounded,rows:output};
}
if(process.argv[1]?.endsWith('R538-bump-six-derivatives.mjs')){
 const r=bumpBounds();if(process.argv[2])writeFileSync(process.argv[2],JSON.stringify(r,null,2)+'\n');console.log(JSON.stringify(r,null,2));
}
