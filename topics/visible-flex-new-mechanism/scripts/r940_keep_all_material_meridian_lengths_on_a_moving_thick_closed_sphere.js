"use strict";
// Fixed-point directed boxes for all meridian stations and all opposite angular clocks.
const S=100000000n, P=(n)=>[BigInt(n)*S,BigInt(n)*S];
const floor=(n,d)=>n>=0n?n/d:-((-n+d-1n)/d), ceil=(n,d)=>-floor(-n,d);
const frac=(n,d)=>[floor(BigInt(n)*S,BigInt(d)),ceil(BigInt(n)*S,BigInt(d))];
const add=(x,y)=>[x[0]+y[0],x[1]+y[1]],sub=(x,y)=>[x[0]-y[1],x[1]-y[0]];
const min=(...x)=>x.reduce((a,b)=>a<b?a:b),max=(...x)=>x.reduce((a,b)=>a>b?a:b);
function mul(x,y){const v=[x[0]*y[0],x[0]*y[1],x[1]*y[0],x[1]*y[1]];return [floor(min(...v),S),ceil(max(...v),S)];}
function sq(x){const z=mul(x,x);return [max(0n,z[0]),z[1]];}
function div(x,y){if(y[0]<=0n)throw Error("nonpositive denominator");return mul(x,[floor(S*S,y[1]),ceil(S*S,y[0])]);}
function verify(N=384){
  const a=frac(11,5),c=frac(66,25),g=frac(93,25),pi=[314159265n,314159266n];
  const rate=sq(div(mul(c,pi),g)),acc=div(mul(c,sq(pi)),mul(P(2),sq(g)));
  let mer=0n,par=0n,minden=100n*S,inner=100n*S;
  for(let i=0;i<N;i++){
    // Independent axial coordinate i/N for the initial centered inball.
    const x=[frac(i,N)[0],frac(i+1,N)[1]],arg=div(mul(pi,x),P(2));
    const sinLo=sub(arg,div(mul(sq(arg),arg),P(6)))[0];
    const sy=[max(0n,sinLo),max(0n,sinLo)];
    const inR=add(a,mul(c,sq(sy))),inZ=mul(g,sub(P(1),x));
    inner=min(inner,add(sq(inR),sq(inZ))[0]);
    // t is y/c for the independent meridional curvature price.
    const t=x,y=mul(c,t);
    const y1sq=mul(rate,mul(t,sub(P(1),t))),y2=mul(acc,sub(P(1),mul(P(2),t)));
    for(let j=0;j<N;j++){
      const h=[frac(-5*N+11*j,6*N)[0],frac(-5*N+11*(j+1),6*N)[1]];
      const u=add(y,mul(a,h)),w=mul(sq(a),sub(P(1),sq(h)));
      const r2=add(sq(u),w),den=add(r2,mul(sq(u),y1sq));
      const num=add(mul(mul(u,r2),y2),mul(w,y1sq));
      const km2=div(sq(num),mul(sq(den),den)),kp2=div(P(1),den);
      mer=max(mer,km2[1]);par=max(par,kp2[1]);minden=min(minden,den[0]);
    }
  }
  if(mer>=97022500n||par>=81000000n||minden<=S||inner<=1369000000n)throw Error("enlarge the partition");
  return {boxes:N*N,maxMeridianSquared:String(mer),maxParallelSquared:String(par),minDenominator:String(minden),minInitialRadiusSquared:String(inner),unit:String(S)};
}
if(require.main===module)console.log(JSON.stringify(verify()));
module.exports={verify};