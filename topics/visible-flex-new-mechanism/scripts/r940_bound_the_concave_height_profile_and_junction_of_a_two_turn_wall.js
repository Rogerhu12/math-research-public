'use strict';
// All scalar arrays in this file use units of 10^(-12).
const U=1000000000000n, pi=3141592653590n, n=1024n;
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
const peak=3943100000000n, span=450000000000n;
function roof(r){
  return min(3730000000000n,550000000000n+3180000000000n*
    min(r*U/(peak-span),(core-r)*U/(core-peak-span))/U);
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
const chords=[false,true].map(last=>{
  const P=position(U,0n,last),Q=position(total,0n,last),a=Q[2];
  let R=[Q[0]-s(a)-s(a-pi/4n),Q[1]+c(a)+c(a-pi/4n)];
  return root(d2(P,R));
});
let maxBend=0n,mincos=U;
for(let i=0n;i<=n;i++){
  let h=(pi-1450000000000n)*i/n,beta=pi-h;
  let r=lengths[3]*U/beta,L=r-2n*U,w=2n*h*U/L;
  let d=root(4n*U*U+2n*r*L*(U-c(w))/U);
  if(d>maxBend) maxBend=d;
  mincos=min(mincos,(mul(r,c(w))-L)*U/d);
}
console.log([root(max),path,...chords,maxBend,mincos].map(String).join(' '));
