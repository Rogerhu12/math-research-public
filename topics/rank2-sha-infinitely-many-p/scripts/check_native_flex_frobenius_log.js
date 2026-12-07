"use strict";
// Independent division-polynomial comparison modulo p^2, on Hensel-lifted points.
// Run: node scripts/check_native_flex_frobenius_log.js
function checkFlexLogFrobenius(p){
 const modulus=p*p, q=modulus;
 const m=(n,k=modulus)=>((n%k)+k)%k;
 const invInt=(n,k)=>{let a=m(n,k),b=k,x=1,y=0;while(b){let t=Math.floor(a/b);[a,b]=[b,a-t*b];[x,y]=[y,x-t*y];}if(a!==1)throw Error("nonunit");return m(x,k);};
 const add=(a,b,k=modulus)=>[m(a[0]+b[0],k),m(a[1]+b[1],k)];
 const neg=(a,k=modulus)=>[m(-a[0],k),m(-a[1],k)];
 const sub=(a,b,k=modulus)=>add(a,neg(b,k),k);
 const mul=(a,b,k=modulus)=>[m(a[0]*b[0]-a[1]*b[1],k),m(a[0]*b[1]+a[1]*b[0],k)];
 const sc=(a,n,k=modulus)=>[m(a[0]*n,k),m(a[1]*n,k)];
 const iv=(a,k=modulus)=>sc([a[0],m(-a[1],k)],invInt(a[0]*a[0]+a[1]*a[1],k),k);
 const div=(a,b,k=modulus)=>mul(a,iv(b,k),k);
 const pow=(a,n,k=modulus)=>{if(n<0)return pow(iv(a,k),-n,k);let r=[1,0];while(n){if(n&1)r=mul(r,a,k);a=mul(a,a,k);n=Math.floor(n/2);}return r;};
 const eq=(a,b,k=modulus)=>m(a[0]-b[0],k)===0&&m(a[1]-b[1],k)===0;
 const squareRoots=new Map();for(let r=0;r<p;r++)for(let s=0;s<p;s++){const a=[r,s],b=mul(a,a,p);squareRoots.set(b[0]+p*b[1],a);}
 const points=[];
 for(let r=1;r<p&&points.length<5;r++)for(let s=1;s<p&&points.length<5;s++){
  const x=[r,s],rhs=add(pow(x,3,p),[1,0],p),y0=squareRoots.get(rhs[0]+p*rhs[1]);if(!y0||eq(y0,[0,0],p)||eq(y0,[1,0],p)||eq(y0,[-1,0],p))continue;
  const err=sub(add(pow(x,3),[1,0]),mul(y0,y0));if(err.some(n=>n%p))throw Error("lift");
  const dy=div(err.map(n=>n/p),sc(y0,2,p),p),y=add(y0,sc(dy,p));
  if(!eq(mul(y,y),add(pow(x,3),[1,0])))throw Error("curve lift");
  points.push({x,y});
 }
 const N=(p-2)/3,L=2*N+1;
 let numerator=1,denominator=1,fact=1,fp=1;
 for(let j=0;j<L;j++){let v=2+3*j;if(v%p===0)v/=p;numerator=m(numerator*v,p);denominator=m(denominator*3,p);fact=m(fact*(j+1),p);}
 for(let j=0;j<N;j++)fp=m(fp*4,p);
 const lambda=m(fp*numerator*invInt(denominator*fact,p),p);
 function evalPolys(n,t){
  let coeff=1,scale=m(invInt(4,p),p),scaleN=1;for(let i=0;i<n;i++)scaleN=m(scaleN*scale,p);
  let P=[0,0],I=[0,0];
  let choose=1n;
  for(let j=0;j<=2*n;j++){
   if(j)choose=choose*BigInt(2*n-j+1)/BigInt(j);
   const a=m(Number(choose%BigInt(p))*(j%2?-1:1)*scaleN,p),degree=j-n,term=sc(pow(t,degree,p),a,p);
   P=add(P,term,p);if(degree)I=add(I,sc(term,invInt(degree,p),p),p);
  }
  return {P,I};
 }
 const checks=[];
 for(const {x,y} of points){
  const cache=new Map(),cube=pow(x,3);
  [ [0,[0,0]],[1,[1,0]],[2,sc(y,2)],[3,sc(mul(x,add(cube,[4,0])),3)],[4,sc(mul(y,sub(add(pow(x,6),sc(cube,20)),[8,0])),4)] ].forEach(([n,v])=>cache.set(n,v));
  function psi(n){if(cache.has(n))return cache.get(n);const k=Math.floor(n/2);let v;if(n&1)v=sub(mul(psi(k+2),pow(psi(k),3)),mul(psi(k-1),pow(psi(k+1),3)));else v=div(mul(psi(k),sub(mul(psi(k+2),pow(psi(k-1),2)),mul(psi(k-2),pow(psi(k+1),2)))),sc(y,2));cache.set(n,v);return v;}
  const px=div(sub(mul(x,pow(psi(p),2)),mul(psi(p-1),psi(p+1))),pow(psi(p),2));
  const py=div(sub(mul(psi(p+2),pow(psi(p-1),2)),mul(psi(p-2),pow(psi(p+1),2))),sc(mul(y,pow(psi(p),3)),4));
  if(!eq(mul(py,py),add(pow(px,3),[1,0])))throw Error("division coordinate");
  if(!eq(px,x,p)||!eq(py,neg(y),p))throw Error("Frob");
  const t=div(sub(y,[1,0]),add(y,[1,0])),ny=neg(py),phit=div(sub(ny,[1,0]),add(ny,[1,0]));
  const error=sub(div(phit,pow(t,q)),[1,0]);if(error.some(a=>a%p))throw Error("ratio");
  const delta=error.map(a=>a/p);
  const nvalue=evalPolys(N,t),lvalue=evalPolys(L,t);
  const predicted=neg(add(mul(pow(nvalue.P,p,p),lvalue.I,p),sc(pow(nvalue.I,p,p),lambda,p),p),p);
  checks.push({x,y_mod_p:y.map(a=>a%p),delta,predicted,pass:eq(delta,predicted,p)});
 }
 return {p,N,lambda,checks};
}
const results=[11,23,47,59].map(checkFlexLogFrobenius);
if(results.some(r=>r.checks.some(c=>!c.pass)))throw new Error("fixed flex logarithm identity failed");
console.log(JSON.stringify(results,null,2));
