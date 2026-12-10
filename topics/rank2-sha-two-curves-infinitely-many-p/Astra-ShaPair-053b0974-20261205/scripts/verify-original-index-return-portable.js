"use strict";
// A complete exact finite-field certificate for the fixed original-index return.
// All field products are below 2^53. No floating-point division represents a field inverse.
const cases = [
  {d:137, ell:1201217, i:1200121, P:[3,954561], expected:[591872,1008194,34754]},
  {d:219, ell:12278017, i:12274513, P:[630270,10802675], expected:[1327104,12100723,3668663]}
];
function assert(ok,msg){if(!ok)throw new Error(msg);}
function gcd(a,b){while(b){const c=a%b;a=b;b=c;}return a;}
function jacobi(a,n){a=((a%n)+n)%n;let r=1;while(a){while(!(a&1)){a/=2;if(n%8===3||n%8===5)r=-r;}[a,n]=[n,a];if(a%4===3&&n%4===3)r=-r;a%=n;}return n===1?r:0;}
function prime(n){if(n<2)return false;for(let t=2;t*t<=n;t+=(t===2?1:2))if(n%t===0)return false;return true;}
function runCase(c){
 const {d,ell,i,P,expected}=c, f=8*d, D=d*d;
 assert(prime(ell),"test modulus is prime");
 assert(ell*ell<Number.MAX_SAFE_INTEGER,"exact field product bound");
 const mod=x=>((x%ell)+ell)%ell, mul=(a,b)=>(a*b)%ell;
 function pow(a,n){let r=1;a=mod(a);while(n){if(n%2)r=mul(r,a);a=mul(a,a);n=Math.floor(n/2);}return r;}
 function inv(a){a=mod(a);assert(a!==0,"nonzero denominator");return pow(a,ell-2);}
 function slope(A,B){
  if(A[0]===B[0]){assert(A[1]===B[1]&&A[1]!==0,"finite tangent");return mul(mod(3*mul(A[0],A[0])-D),inv(2*A[1]));}
  return mul(mod(B[1]-A[1]),inv(B[0]-A[0]));
 }
 function add(A,B){if(A===null)return B;if(B===null)return A;if(A[0]===B[0]&&mod(A[1]+B[1])===0)return null;
  const s=slope(A,B),x=mod(mul(s,s)-A[0]-B[0]);return [x,mod(mul(s,mod(A[0]-x))-A[1])];}
 assert(mul(i,i)===ell-1,"Gaussian i");
 assert(mul(P[1],P[1])===mod(mul(mul(P[0],P[0]),P[0])-mul(mod(D),P[0])),"point on original curve");
 const A=Array(f);A[0]=null;for(let j=1;j<f;j++)A[j]=add(A[j-1],P);
 assert(add(A[f-1],P)===null,"f-torsion");
 const idx=j=>((j%f)+f)%f;
 const B=A.map(Q=>Q===null?null:[mod(-Q[0]),mul(i,Q[1])]);
 const gp=(a,b)=>add(A[idx(a)],B[idx(b)]);
 const tests=d===137?[[f/2,-f/2],[88,32],[88,-32]]:[[f/2,-f/2],[f/3,0],[192,72],[192,-72]];
 for(const [a,b]of tests)assert(gp(a,b)!==null,"Gaussian primitivity");
 function completedZeta(j){
  if(j===0)return 0;
  const Q=A[j],n=f/gcd(f,j),m=n-1;
  let R=null,C=0;
  for(const bit of m.toString(2)){
   if(R!==null){C=mod(2*C+slope(R,R));R=add(R,R);}
   if(bit==="1"){if(R===null)R=Q;else{C=mod(C+slope(R,Q));R=add(R,Q);}}
  }
  assert(R!==null&&R[0]===Q[0]&&mod(R[1]+Q[1])===0,"torsion zeta addition chain");
  return mul(mod(-C),inv(n));
 }
 const e=A.map((_,j)=>completedZeta(j));
 function markedV(a,b){
  const j=idx(f/2-a),k=idx(f/2-b),R=A[j],S=B[k];
  if(R===null)return mul(mod(-i),e[k]);
  if(S===null)return e[j];
  return mod(e[j]-mul(i,e[k])+slope(R,S));
 }
 function eps(a,b){
  const chi=jacobi((a*a+b*b)%d,d);if(!chi)return 0;
  let ar=a,bi=b,u=1;
  for(let n=0;n<4;n++){
   if(((ar%2)+2)%2===1&&((bi%2)+2)%2===0&&((ar+bi)%4+4)%4===1)return chi===1?u:mod(-u);
   [ar,bi]=[-bi,ar];u=mul(u,i);
  }
  throw new Error("unique primary associate");
 }
 let sum=0,count=0;
 for(let a=0;a<f;a++)for(let b=0;b<f;b++){
  if((a+b)%2!==1)continue;
  const w=eps(a,b);if(!w)continue;
  const R=gp(5*a+4*b,4*a-5*b);assert(R!==null,"beta preserves primitive old point");
  sum=mod(sum+mul(mul(w,R[0]),markedV(a,b)));count++;
 }
 const value=mul(sum,inv(4*f)),out=[count,sum,value];
 assert(out.every((x,j)=>x===expected[j]),"full old sum matches certificate: "+JSON.stringify(out));
 return {d,ell,values:out};
}
if(typeof module!=="undefined"&&typeof require!=="undefined"&&require.main===module){
 for(const c of cases)console.log(JSON.stringify(runCase(c)));
}
