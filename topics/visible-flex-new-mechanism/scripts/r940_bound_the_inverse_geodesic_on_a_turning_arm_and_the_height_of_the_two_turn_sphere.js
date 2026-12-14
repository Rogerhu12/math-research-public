'use strict';
// All scalar arrays in this file use units of 10^(-12).
const U=1000000000000n, pi=3141592653590n, n=2048n;
const min=(a,b)=>a<b?a:b, mul=(a,b)=>a*b/U;
const sq=x=>x*x;
function root(z){
  if(z<0n) throw Error('negative');
  if(z<2n) return z;
  let x=z,y=(x+1n)/2n;
  while(y<x){x=y;y=(x+z/x)/2n;}
  return x;
}
function sc(x,c){
  if(x>2n*U||x< -2n*U) throw Error('too large');
  let w=c?U:x,v=w;
  for(let j=c?2n:3n;j<=25n;j+=2n){
    w=-w*x*x/(j*(j-1n)*U*U);
    v+=w;
  }
  return v;
}
const s=x=>sc(x,false), c=x=>sc(x,true);
const lengths=[60000000000n,107100000000n,1961000000000n,pi*3025n/1000n,4300000000000n];
const total=lengths.reduce((a,b)=>a+b), core=total-pi+1815000000000n;
function position(r,off,last){
  let beta=last?1450000000000n:pi,angle=0n;
  const turns=[0n,35000000000n,pi-beta-1850000000000n,beta,0n];
  let x=0n,y=0n;
  for(let j=0;j<5;j++){
    const q=turns[j],L=lengths[j]-off*q,step=min(L,r);
    if(step<=0n) break;
    const end=angle+q*step/L;
    if(q){
      x+=lengths[j]*(s(end)-s(angle))/q;
      y+=lengths[j]*(c(angle)-c(end))/q;
    } else {
      x+=mul(step,c(angle)); y+=mul(step,s(angle));
    }
    angle=end;r-=step;
  }
  return [x-off*s(angle),y+off*c(angle),angle];
}
const H=75000000000n,right=10900000000000n,start=10310000000000n;
const p=(right-start)/5n,a=root(sq(60000000000n)+sq(74n*p/100n));
function roof(r){
  const before=min(3730000000000n,550000000000n+3180000000000n*
     min(r*U/3493100000000n,(core-r)*U/(core-4393100000000n))/U);
  if(r>right) return H;
  if(r>start) return H+sq(right-r)/(10n*U);
  if(r<5n*U) return before;
  const x=74n*(start-r)/100n;
  let ch=U,sh=0n,term=U;
  for(let j=1n;j<=36n;j++){
    term=mul(term,x)/j;
    if(j%2n) sh+=term; else ch+=term;
  }
  const late=H+sq(right-start)/(10n*U)
       +(mul(a,ch-U)+mul(74n*p/100n,sh))*10000n/5476n;
  return min(late,before);
}
const d2=(P,Q)=>sq(P[0]-Q[0])+sq(P[1]-Q[1]);
const d3=(P,Q,h)=>root(d2(P,Q)+sq(h));
const pt=[];
const A=position(2128100000000n,0n,false),B=position(5758100000000n,2n,false);
let max=0n,path=100n*U;
for(let i=0n;i<=n;i++){
  let r=i*core/n,P=position(r,1n,false),W=roof(r);
  let h=W+950000000000n;
  path=min(path,d3(P,A,h)+d3(P,B,h));
  pt.push([P,W]);
  for(const [Q,H] of pt){
    let d=d2(P,Q)+sq(W+H);
    if(d>max) max=d;
  }
}

let jMax=0n;
const K=480000000000n, M=512n, N=1024n;
for(let i=0n;i<M;i++){
  const P=3n*(U-K*i/M)/5n;
  let hi=0n;
  for(let j=0n;j<N;j++){
    const C=c(pi*j/(2n*N)),D=U-mul(K*i/M,C),Dmin=U-mul(K*(i+1n)/M,C);
    hi+=P*U*U/(Dmin*root(sq(D)-sq(P)));
  }
  hi=mul(hi,pi)/N;
  if(hi>jMax) jMax=hi;
}
let il=0n,ih=0n,jl=0n,jh=0n;
const P=3n*(U-K)/5n, Q=32768n;
for(let j=0n;j<=Q;j++){
  const D=U-mul(K,c(pi*j/(2n*Q))),B=root(sq(D)-sq(P));
  const w=D*U/B,b=P*U*U/(D*B);
  if(j<Q){ih+=w;jh+=b;}
  if(j>0n){il+=w;jl+=b;}
}
console.log([root(max),path,jMax,...[il,ih,jl,jh].map(z=>mul(z,pi)/Q)].map(String).join(' '));
