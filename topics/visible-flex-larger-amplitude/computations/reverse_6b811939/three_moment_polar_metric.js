'use strict';

// x=tanh(tau)=cos(colatitude) runs from the waist to either pole in absolute value.
// tau is conformal length with ds=r d(tau). No sampled input or fitted cap data.
const r0 = .88;
const e0 = 1 + r0*r0;
const defaultChanges = [
  [.12, .27, .22], [.30, .66, -3.14],
  [.88149, 1.06149, .52], [1.03, 1.30, .6256]
];
const softChanges=[[.06,.19,-.36],[.32,.68,-1.95],[.85664,1.12664,.5356]];
const tauCut=.4518025044302676;
const monoChanges = [[.045, .135, -.38], [.36, .51, -1.3944]];

function step(x) {
  if (x <= 0) return [0, 0];
  if (x >= 1) return [1, 0];
  const logOdds = 1/x - 1/(1-x);
  const small = Math.exp(-Math.abs(logOdds));
  const w = logOdds >= 0 ? small/(1+small) : 1/(1+small);
  const dw = small/(1+small)**2 * (1/x**2 + 1/(1-x)**2);
  return [w, dw];
}

function createMeridian(changes=defaultChanges, N=8192) {
  const T = Math.max(...changes.map(x=>x[1]));
  if (!Number.isInteger(N) || N<16) throw new Error('N must be at least 16.');
  if (Math.abs(changes.reduce((a,row)=>a+row[2],e0))>2e-15)
    throw new Error('The literal changes must end at zero.');
  function coefficient(t) {
    if (t>=T) return [0,0];
    let e=e0, et=0;
    for (const [a,b,delta] of changes) {
      const [w,dw]=step((t-a)/(b-a));
      e+=delta*w;
      et+=delta*dw/(b-a);
    }
    return [e,et];
  }
  function rhs(t, state) {
    const [u,v] = state;
    const r=1/u, p=-v/u;
    if (!(u>0) || !(Math.abs(p)<1)) throw new Error('Rotational reference loses chart.');
    return [v,(1-coefficient(t)[0])*u,r,r*Math.sqrt(1-p*p)];
  }
  function advance(t,y,h) {
    if (h===0) return y;
    const shifted=(k,d)=>y.map((a,i)=>a+d*k[i]);
    const a=rhs(t,y), b=rhs(t+h/2,shifted(a,h/2));
    const c=rhs(t+h/2,shifted(b,h/2)), d=rhs(t+h,shifted(c,h));
    return y.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);
  }
  const dt=T/N, table=[[1/r0,0,0,0]];
  for (let i=0;i<N;i++) table.push(advance(i*dt,table[i],dt));
  const [uT,vT,sT,zT] = table[N];
  const A=(uT+vT)*Math.exp(-T)/2, B=(uT-vT)*Math.exp(T)/2;
  if (!(A>0 && B>0)) throw new Error('Positive round tail requires A,B>0.');
  const KT=4*A*B, radius=1/Math.sqrt(KT), pT=-vT/uT;
  const center=zT+radius*pT, pole=center+radius;
  const sPole=sT+radius*(Math.PI/2+Math.asin(pT));
  function at(t) {
    if (!(t>=0)) throw new Error('Use nonnegative conformal length on the half.');
    let u,v,s,z, K, r,p, e,et;
    if (t>=T) {
      const y=Math.exp(-2*t);
      r=Math.exp(-t)/(A+B*y); p=(-A+B*y)/(A+B*y);
      K=KT; s=sPole-radius*(Math.PI/2+Math.asin(p)); z=center-radius*p;
      e=et=0;
    } else {
      const i=Math.min(N-1,Math.floor(t/dt));
      [u,v,s,z]=advance(i*dt,table[i],t-i*dt);
      r=1/u; p=-v/u; [e,et]=coefficient(t); K=(1-e)*u*u-v*v;
    }
    return {tau:t, s,z,r,p,K,E:e, K_s:r===0?0:-et/r**3};
  }
  function sphere(x) {
    if (!(Math.abs(x)<=1)) throw new Error('x must belong to [-1,1].');
    const y=Math.abs(x),sign=Math.sign(x), t=Math.atanh(y);
    const v=at(t);
    let lam,dlam;
    if (t>=T) {
      lam=1/(A+B+(A-B)*y); dlam=sign*(B-A)*lam*lam;
    } else {
      lam=v.r/Math.sqrt(1-y*y); dlam=sign*lam*(v.p+y)/(1-y*y);
    }
    return {...v,x,lambda:lam,lambda_x:dlam,signedS:sign*v.s};
  }
  function disk(t,cut=tauCut) {
    if (!(t>=0&&t<=1)) throw new Error('t is the squared conformal disk radius.');
    const tau=t===0?Infinity:cut-Math.log(t)/2, v=at(tau);
    let lambda,lambda_t;
    if (tau>=T) {
      const a=A*Math.exp(cut), b=B*Math.exp(-cut);
      lambda=1/(a+b*t); lambda_t=-b*lambda*lambda;
    } else {
      lambda=v.r/Math.sqrt(t);lambda_t=lambda*(-v.p-1)/(2*t);
    }
    return {t,tau,r:v.r,K:v.K,pout:-v.p,lambda,lambda_t};
  }
  function summary(n=8192) {
    let C=1/radius, bigR=Math.max(Math.abs(pole),Math.hypot(1/uT,zT));
    let eMin=0,maxP=0,minP=0;
    for (let i=0;i<=n;i++) {
      const f=at(T*i/n), b=Math.sqrt(1-f.p*f.p);
      C=Math.max(C,b/f.r, Math.abs(f.K)*f.r/b);
      bigR=Math.max(bigR,Math.hypot(f.r,f.z));
      eMin=Math.min(eMin,f.E);maxP=Math.max(maxP,f.p);minP=Math.min(minP,f.p);
    }
    let l=0,h=T;
    if (!(at(l).K<0 && at(h).K>0)) throw new Error('No bracket for first K=0.');
    for(let i=0;i<60;i++) {let m=(l+h)/2; if(at(m).K<0)l=m;else h=m;}
    return {changes,T,N,A,B,KT,radius,sPole,referencePoleZ:pole,
      referenceCenteredTwoR:2*bigR,referenceC:C,eMin,minP,maxP,
      zeroK:at((l+h)/2), roundStart:at(T),lambdaPole:sphere(1).lambda};
  }
  return {at,sphere,disk,summary,A,B,KT,T,sPole,r0};
}
module.exports={createMeridian,defaultChanges,softChanges,monoChanges,tauCut,step};
if (require.main===module) {
  const word = process.argv[2]||'signed';
  if (!['signed','soft','monotone'].includes(word)) throw new Error('Use signed, soft or monotone.');
  console.log(JSON.stringify(createMeridian(word==='signed'?defaultChanges:word==='soft'?softChanges:monoChanges,
     Number(process.argv[3]||8192)).summary()));
}
