// Run beside the published 219 certificate; read the original A219 coefficient list.
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';
const old=readFileSync(new URL('./brandt219-certificate.mjs',import.meta.url),'utf8');
const {period,mod,powMod}=runInNewContext(old+'\n({period,mod,powMod})',{console:{log(){}}});
const tables=readFileSync(new URL('../results/R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md',import.meta.url),'utf8');
const polynomial=tables.match(/\nA219=\[([^\]]+)\]/)[1].split(',').map(BigInt);
const q=929, iq=324, n=1161;
const A=[5,-30], B=[-2,0], kappa=[-6,-16];
if(A[0]**2+A[1]**2+B[0]**2+B[1]**2!==q) throw Error('norm');
const u=mod(iq*(A[0]+iq*A[1])*powMod(B[0],q-2,q),q);
const {H,gen,N}=period(q);
let k=0;while(k<N&&powMod(gen,4*k,q)!==powMod(u,4,q))k++;
if(k===N||powMod(u,4,q)!==602||H[k].some(x=>x!==0))throw Error('physical angle');

const zero=()=>Array(n+1).fill(0);
function constant(v){const a=zero();a[0]=mod(v,q);return a}
const scaled=(a,c)=>a.map(x=>mod(x*c,q));
const sum=(a,b)=>a.map((x,i)=>mod(x+b[i],q));
const timesX=a=>[0,...a.slice(0,n)];
function mul(a,b){
  return a.map((_,i)=>{let v=0;for(let k=0;k<=i;k++)v+=a[k]*b[i-k];return v%q});
}
function div(a,b){
  if(!b[0])throw Error('nonunit series');
  const v=zero(), bi=powMod(b[0],q-2,q);
  for(let i=0;i<=n;i++){let x=a[i];for(let j=1;j<=i;j++)x-=b[j]*v[i-j];v[i]=mod(x*bi,q)}
  return v;
}
function power(a,h){
  let v=constant(1);
  for(;h;h=Math.floor(h/2)){if(h%2)v=mul(v,a);a=mul(a,a)}
  return v;
}
function root(a){
  if(a[0]!==1)throw Error('unnormalized root');
  const v=constant(1);
  for(let i=1;i<=n;i++){let x=a[i];for(let j=1;j<i;j++)x-=v[j]*v[i-j];v[i]=mod(x*((q+1)/2),q)}
  return v;
}
const one=constant(1), t=root(sum(one,scaled(timesX(one),-1)));
const P=[one,t], O=[zero(),one];
// A point is (s(alpha*z)/s(z),t(alpha*z)), both series in X=s(z)^4.
function add([a,b],[c,d]){
  const ac=mul(a,c),den=sum(one,timesX(mul(ac,ac)));
  const r=div(sum(mul(a,d),mul(c,b)),den);
  return [r,root(sum(one,scaled(timesX(power(r,4)),-1)))];
}
function normFactor(a,b){
  if(a<0){a=-a;b=-b}
  const si=b<0?-iq:iq, I=[constant(si),t];
  function step(v,prev,D,h,axis,J){
    for(let k=0;k<h;k++){
      const nx=div(mul(mul(D,D),sum(one,scaled(timesX(mul(v[0],v[0])),axis))),prev);
      prev=D;D=nx;v=add(v,J);
    }
    return [v,D];
  }
  const [va,Da]=a?step(P,one,one,a-1,1,P):[O,one];
  const [vi,Di]=a?step(add(P,I),one,t,a-1,1,P):[I,one];
  return b?step(vi,Da,Di,Math.abs(b)-1,-1,I):[va,Da];
}
const [v,Da]=normFactor(...A),[w,Dk]=normFactor(...kappa);
const X_A=timesX(power(v[0],4));
let oldPolynomial=zero();
for(let j=polynomial.length-1;j>=0;j--)oldPolynomial=sum(mul(oldPolynomial,X_A),constant(Number(polynomial[j]%929n)));
let g=mul(mul(power(Da,219),power(Dk,3)),oldPolynomial);
g=div(mul(mul(g,v[1]),w[1]),t);
if(g[232]!==0||g[1161]!==142)throw Error('Cartier coefficient');
console.log({q,iq,u4:602,H:H[k],g232:g[232],g1161:g[1161]});
