// No dependencies. The fixed inputs are exact. The printed intervals
// refer to the piecewise constant reference before smoothing.
'use strict';
const scale=10n**45n;
function floor(a,b) {
  if(b<0n) return floor(-a,-b);
  return a/b-(a%b<0n ? 1n:0n);
}
function lowerRoot(a){
  if(a<0n) throw Error('root');
  if(a===0n)return 0n;
  let b=a,c;
  while((c=(b+a/b)>>1n)<b)b=c;
  return b;
}
const L=x=>Array.isArray(x)?x:[BigInt(x)*scale,BigInt(x)*scale];
const neg=x=>[-L(x)[1],-L(x)[0]];
const plus=(...x)=>x.map(L).reduce(([a,b],[c,d])=>[a+c,b+d]);
const mul=(...x)=>x.map(L).reduce(([a,b],[c,d])=>{
  let k=[a*c,a*d,b*c,b*d].sort((p,q)=>p<q?-1:p>q?1:0);
  return [floor(k[0],scale),-floor(-k[3],scale)];
});
const div=(x,y)=>{
  let [a,b]=L(y);if(a<=0n&&b>=0n)throw Error('zero');
  return mul(x,[floor(scale**2n,b),-floor(-(scale**2n),a)]);
};
const sq=x=>mul(x,x);
const root=x=>[lowerRoot(scale*L(x)[0]),1n+lowerRoot(scale*L(x)[1])];
const sym=x=>[neg(x)[0],L(x)[1]];
function atanRecip(k){
  let s=L(0),w=div(1,k);
  for(let i=0;i<42;i++){
    s=plus(s,div(w,2*i+1));w=div(neg(w),sq(k));
  }
  return plus(s,sym(w));
}
const pi=plus(mul(16,atanRecip(5)),mul(-4,atanRecip(239)));
function logRatio(z){
  // x=(z-1)/(z+1)
  const x=div(plus(z,-1),plus(z,1));
  let s=L(0),w=x;
  if(x[0]<0n||x[1]*3n>=scale)throw Error('log');
  for(let k=0;k<42;k++){s=plus(s,div(w,2*k+1));w=mul(w,x,x)}
  return plus(mul(2,s),sym(mul(3,w)));
}
const E=div(31,20),a=L(5),tau=plus(div(pi,2),neg(atanRecip(div(39,20))));
const b0=logRatio(E),phase=[b0,tau];
function atEnd(v){return plus(...v)}
function PS(...args){
 let z=[];
 for(let v of args)for(let i=0;i<v.length;i++)z[i]=plus(z[i]||0,v[i]);
 return z;
}
function PM(...args){
 return args.reduce((a,b)=>{
   let z=Array.from({length:a.length+b.length-1},()=>L(0));
   for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)
     z[i+j]=plus(z[i+j],mul(a[i],b[j]));
   return z;
 });
}
const sc=(k,v)=>v.map(x=>mul(k,x)),prod=(k,...vs)=>sc(k,PM(...vs));
function ts(j,h,L0){
 let T=mul(j,h); if(T[1]>=scale*9n)throw Error('ts');
 let c=[],s=[],x=L(1);
 for(let k=0;k<84;k++){
  c[k]=k%2?L(0):x;s[k]=k%2?x:L(0);
  x=div(mul(k%2?L0:1,x,T),k+1);
 }
 c[0]=plus(c[0],sym(mul(2,x)));
 s[0]=plus(s[0],sym(mul(2,x)));
 return [c,s]
}
const grid=phase.map((t,i)=>[0,...[1,2,3,4,5,6,7,8].map(j=>ts(j,t,i?-1:1))]);
function transfer(i,j,u,v){
 const [c,s]=grid[i][j],a=i?L(1):L(5);
 return [PS(sc(u,c),sc(div(v,a),s)),PS(sc(v,c),sc(mul(i?-1:1,a,u),s))];
}
function propagate(i,f,p,F,T,R,S){
 const B=i?-1:25, J=plus(mul(B,F,F),neg(sq(T)));
 const r=plus(R,neg(mul(div(J,8),plus(sq(f),div(mul(5,p,p),B))))),v=plus(S,neg(div(mul(J,f,p),2)));
 const [fn,pn]=transfer(i,1,f,p),[Yn,tn]=transfer(i,2,F,T),[rn,vn]=transfer(i,4,r,v);
 const Ra=PS(rn,prod(div(J,8),fn,fn),prod(div(mul(5,J),8*B),pn,pn));
 const Sa=PS(vn,prod(div(J,2),fn,pn));
 return [fn,pn,Yn,tn,Ra,Sa]
}
function data(C){
 let d=propagate(0,1,0,1,0,neg(C),0);
 return [d,propagate(1,...d.map(atEnd))]
}
function pair(j){return transfer(1,j,...transfer(0,j,1,0).map(atEnd)).map(atEnd)}
const [F,T]=pair(2),q=div(neg(T),F);
function den(j){const [h,w]=pair(j);return plus(w,mul(q,h))}
const [,,, ,R0,S0]=data(0)[1].map(atEnd);
const C=div(plus(S0,mul(q,R0)),den(4));
const blocks=data(C),[f,p,phi,u,r,v]=blocks[1].map(atEnd);
function Laurent(f,p){
  return [div(plus(f,div(p,q)),2),L(0),div(plus(f,neg(div(p,q))),2)]
}
// On the end the f,p arrays stand for y*f,y*p while
// the other four arrays stand for phi/y^2,T/y^2,R/y^4,S/y^4.
blocks.push([Laurent(f,p),Laurent(p,mul(q,q,f)),[phi],[neg(mul(q,phi))],[r],[neg(mul(q,r))]]);
function evaluate(i){
 const [f,p,F,T,R,S]=blocks[i],B=[L(25),L(-1),sq(q)][i],A=PM(F,F),J=PM(T,T),g=PM(p,p);
 const D=PS(PM(g,A),prod(-4,f,p,F,T),PM(f,f,J));
 const M=PS(prod(-2,g,F),PM(f,p,T));
 const h0=prod(div(-1,4),F,PS(sc(B,A),sc(3,J)));
 const h1=PS(prod(div(1,4),g,F,PS(sc(mul(3,B),A),J)),prod(div(neg(B),6),F,D),
             prod(neg(B),F,i===2?[0,0,...R]:R),prod(-1,T,i===2?[0,0,...S]:S));
 const a=PS(PM(M,h0),prod(-2,F,h1)),b=PM(M,h1);
 const integrate=(z,shift)=>mul([div(b0,5),tau,div(1,q)][i],
   plus(...z.map((t,k)=>div(t,k+(i===2?shift:1)))));
 return [integrate(a,6),integrate(b,4)];
}
const values=blocks.map((_,i)=>evaluate(i)),A=plus(...values.map(v=>v[0])),B=plus(...values.map(v=>v[1]));
const b=root(div(neg(A),B)),q0=mul(q,b);
const [f1,p1]=blocks[0].map(atEnd);
const z1=div(p1,mul(25,b,f1));
const z2=plus(z1,div(atEnd(grid[1][1][1]),mul(b,f1,f)));
const top=plus(z2,div(1,mul(b,f,plus(p,mul(q,f)))));
const Q=plus(1,mul(b,b,p,p),neg(mul(q0,q0,f,f)));
const checks={b0,tau,q,F,den4:den(4),den6:den(6),den8:den(8),C,A,B,b,c2:mul(b,b,C),
 f1,p1,f,p,q0,z1,z2,top,Q,waist:mul(25,b,b),cap:mul(q0,q0,f,f,f)};
function write(v){
 let w=(v<0n?-v:v).toString().padStart(10,'0');
 return (v<0n?'-':'')+w.slice(0,-9)+'.'+w.slice(-9);
}
for(let [name,[lo,hi]] of Object.entries(checks))
 console.log(name,write(floor(lo,10n**36n)),write(-floor(-hi,10n**36n)));
