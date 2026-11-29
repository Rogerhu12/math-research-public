// Directed IEEE-754 interval verification of the short-window inverse gauge.
function certify(seed,n,lambdaLeft,lambdaRight,halfwidth) {
  if((n & 1) || n<512) throw Error("even normal mesh required");
  const f64=new Float64Array(1), u64=new BigUint64Array(f64.buffer);
  const next=(x,dir)=>{
    if(!Number.isFinite(x)) throw Error("non-finite endpoint");
    if(x===0) return dir*Number.MIN_VALUE;
    f64[0]=x;
    u64[0]+=(dir===Math.sign(x)?1n:-1n);
    return f64[0];
  };
  const lo=x=>next(x,-1), hi=x=>next(x,1);
  const C=x=>[x,x], add=(a,b)=>[lo(a[0]+b[0]),hi(a[1]+b[1])];
  const neg=a=>[-a[1],-a[0]], sub=(a,b)=>add(a,neg(b));
  const mul=(a,b)=>{const v0=a[0]*b[0],v1=a[0]*b[1],v2=a[1]*b[0],v3=a[1]*b[1];
    return [lo(Math.min(v0,v1,v2,v3)),hi(Math.max(v0,v1,v2,v3))];};
  const scale=(a,b)=>mul(a,C(b)), div=(a,b)=>{
    if(!(b[0]>0)) throw Error("positive denominator required");
    return mul(a,[lo(1/b[1]),hi(1/b[0])]);};
  const ratio=(a,b)=>div(C(a),C(b)), span=(a,b)=>[a[0],b[1]];
  const absmax=a=>Math.max(Math.abs(a[0]),Math.abs(a[1]));
  const PI=[3.141592653589793,3.141592653589794];
  // The machine literals in PI straddle pi. Verify that fact by Machin's
  // formula using rational BigInts (binary64 endpoints are exactly dyadic).
  function machinCheck() {
    const Q=1n<<110n;
    function atani(d) {
      let a=0n,b=0n,p=d,sign=1n;
      for(let j=0n;j<40n;j++){
        const den=(2n*j+1n)*p,t=Q/den;
        if(sign>0n){a+=t;b+=t+1n;}else{a-=t+1n;b-=t;}
        sign=-sign;p*=d*d;
      }
      return [a,b+Q/(81n*p)+1n];
    }
    const A=atani(5n),B=atani(239n);
    function dyadic(x){f64[0]=x;const v=u64[0],e=Number((v>>52n)&2047n)-1023-52;
      return ((1n<<52n)+(v&((1n<<52n)-1n)))<<(110n+BigInt(e));}
    if(!(dyadic(PI[0])<16n*A[0]-4n*B[1] && 16n*A[1]-4n*B[0]<dyadic(PI[1])))
      throw Error("Machin bracket failed");
  }
  machinCheck();
  const L=div(PI,C(3)), dx=div(L,C(n));
  function trig(z, sine) {
    // Sum through j=12; the signed next term encloses the alternating
    // tail since |z|<=pi+0.01 and all subsequent magnitudes decrease.
    const z2=mul(z,z);
    let term=sine?z:C(1),sum=term;
    for(let j=1;j<=13;j++){
      const d=sine?2*j*(2*j+1):2*j*(2*j-1);
      term=div(mul(term,z2),C(d));
      const signed=(j%2)?neg(term):term;
      if(j===13) return add(sum,[Math.min(0,signed[0]),Math.max(0,signed[1])]);
      sum=add(sum,signed);
    }
  }
  const quarter=[C(0)];
  for(let i=1;i<n/2;i++)quarter.push(trig(div(scale(PI,i),C(n)),true));
  quarter.push(C(1));
  function sinBin(i) {
    i=((i%(2*n))+2*n)%(2*n);
    if(i<=n/2) return quarter[i];
    if(i<=n) return quarter[n-i];
    if(i<=3*n/2) return neg(quarter[i-n]);
    return neg(quarter[2*n-i]);
  }
  const one=C(1), zero=C(0), k=C(.5), oldLam=C(.256), S0=C(.675), S=C(halfwidth), b=C(.3);
  const m0=add(S0,scale(b,.5)),m=add(S,scale(b,.5));
  function window(u,s) {
    function point(x) {
      if(x<=s[0])return zero;
      const t=div(sub(C(x),s),b);
      if(t[0]>=1)return one;
      const refl=t[0]>.5,v=refl?sub(one,t):t;
      const v2=mul(v,v),v5=mul(mul(v2,v2),v);
      let h=add(C(-315),scale(v,70));
      for(const c of [540,-420,126])h=add(mul(h,v),C(c));
      const val=mul(v5,h);
      return refl?sub(one,val):val;
    }
    const out=span(point(u[0]),point(u[1]));
    return [Math.max(0,Math.min(1,out[0])),Math.max(0,Math.min(1,out[1]))];
  }
  const a=seed.seed_normal_support_coefficients;
  const weights=[],prims=[];
  let A=zero,DR=zero;
  for(let j=1;j<=a.length;j++) {
    const w=3*j,v=scale(C(a[j-1]),(1-w*w)*(j%2?-1:1));
    weights.push(v);prims.push(div(v,C(w)));A=add(A,C(absmax(v)));DR=add(DR,scale(C(absmax(v)),w));
  }
  if(!(A[1]<1)) throw Error("old base not certified positive");
  const gauge=C(a[0]), stations=[zero],nodesR=[];
  for(let i=0;i<=n;i++){
    let y=scale(dx,i),r=one;
    for(let j=1;j<=a.length;j++){
      y=add(y,mul(prims[j-1],sinBin(i*j)));
      r=add(r,mul(weights[j-1],sinBin(i*j+n/2)));
    }
    if(i)stations.push(i===n?L:y);
    nodesR.push(r);
  }
  const W0=stations.map(u=>window(u,S0)),Ws=stations.map(u=>window(u,S));
  let left=zero,right=zero;
  for(let i=0;i<n;i++){left=add(left,W0[i]);right=add(right,W0[i+1]);}
  const P=mul(dx,span(left,right));
  const oldBeta=div(sub(sub(L,P),mul(k,m0)),sub(L,m0));
  const common=[],radErr=scale(mul(DR,dx),.5);
  for(let i=0;i<n;i++){
    const du=sub(stations[i+1],stations[i]);
    if(!(du[0]>0))throw Error("material nodes overlap");
    const r=[lo(Math.min(nodesR[i][0],nodesR[i+1][0])-radErr[1]),
             hi(Math.max(nodesR[i][1],nodesR[i+1][1])+radErr[1])];
    const wA=span(W0[i],W0[i+1]),chiA=sub(one,wA),wB=span(Ws[i],Ws[i+1]);
    const K=add(div(sub(one,mul(oldLam,chiA)),r),mul(oldLam,add(mul(k,chiA),mul(oldBeta,wA))));
    common.push({du,K,w:wB,c:sub(one,wB)});
  }
  const solve=(lam,needGauge,needSlope=false)=>{
    let top=zero,bot=zero;
    const chunks=common.map(({du,K,w,c})=>{
      const d=sub(one,mul(lam,c));
      top=add(top,mul(du,div(mul(c,sub(K,k)),d)));
      bot=add(bot,mul(du,div(w,d)));
      return {du,K,w,c,d};
    });
    const beta=div(top,bot);let min=Infinity,max=0,p=zero,qint=zero;
    for(const chunk of chunks) {
      const {du,K,w,c,d}=chunk;
      const B=div(sub(K,mul(lam,add(mul(k,c),mul(beta,w)))),d);
      if(needSlope) chunk.B=B;
      min=Math.min(min,B[0]);max=Math.max(max,B[1]);
      if(needGauge){
        const end=add(p,mul(du,B));
        const left=Math.max(0,p[0]),right=Math.min(L[1],end[1]);
        // cos(3 phi) decreases on [0,L]. Clip using the exact phi bounds
        // to the pi endpoint if the outward angle goes beyond true pi.
        const ca=trig(scale(C(left),3),false),cb=trig(scale(C(right),3),false);
        const l=(3*right>=PI[0]) ? -1 : cb[0];
        qint=add(qint,mul(du,[l,ca[1]]));p=end;
      }
    }
    if(!(min>0))throw Error("base curvature sign unresolved");
    const result={lambda:lam,beta,base_curvature:[min,max],q:needGauge?div(qint,scale(L,4)):null};
    if(needSlope) {
      let integral=zero;
      for(const {du,B,w,c,d} of chunks)
        integral=add(integral,mul(du,div(mul(c,sub(B,k)),d)));
      // The integral of B is constant, which determines the derivative of lambda*beta.
      const compensationDerivative=div(integral,bot);
      let angle=zero,angleDerivative=zero,gaugeDerivativeIntegral=zero;
      for(const {du,B,w,c,d} of chunks) {
        const curvatureDerivative=div(sub(mul(c,sub(B,k)),mul(w,compensationDerivative)),d);
        const end=add(angle,mul(du,B));
        const angleCell=[Math.max(0,angle[0]),Math.min(L[1],end[1])];
        const sine=trig(scale(angleCell,3),true);
        const sineCell=[Math.max(0,sine[0]),Math.min(1,sine[1])];
        // The curvature derivative can change sign within a cell.
        const derivativeCell=add(angleDerivative,mul([0,du[1]],curvatureDerivative));
        gaugeDerivativeIntegral=add(gaugeDerivativeIntegral,mul(du,mul(sineCell,derivativeCell)));
        angle=end;
        angleDerivative=add(angleDerivative,mul(du,curvatureDerivative));
      }
      result.gauge_derivative=div(scale(gaugeDerivativeIntegral,-3),scale(L,4));
      if(!(result.gauge_derivative[1]<0))throw Error("gauge monotonicity unresolved");
    }
    return result;
  };
  const whole=solve([lambdaLeft,lambdaRight],false,halfwidth===.36);
  const leftGauge=solve(C(lambdaLeft),true),rightGauge=solve(C(lambdaRight),true);
  if(!(leftGauge.q[0]>gauge[1] && rightGauge.q[1]<gauge[0]))throw Error("gauge signs unresolved");
  return {normal_intervals:n,old_beta:oldBeta,whole,left:leftGauge,right:rightGauge,
    source_run_sha256:seed.source_run_sha256};
}

import fs from "node:fs";
import { fileURLToPath } from "node:url";
import { createHash } from "node:crypto";
const path = fileURLToPath(new URL("geometry_f9f458c8_short_endpoint_seed.json", import.meta.url));
const raw = fs.readFileSync(path);
if(createHash("sha256").update(raw).digest("hex") !== "bca71379843ea1bd2a93c6554078b4d962e2b49775ea0d19d2e1010b73cd1bd7")
  throw Error("The complete accepted M48 input seed differs");
const seed = JSON.parse(raw.toString("utf8"));
const presets = new Map([
  [.58, [[2048,.256,.35],[8192,.277,.2805],[32768,.2783,.2791]]],
  [.36, [[2048,.35,.40],[8192,.372,.379],[32768,.3746,.3763]]],
]);
const args = process.argv.slice(2);
if(args.length && (args.length !== 2 || args[0] !== "--halfwidth"))
  throw Error("Usage: node geometry_f9f458c8_short_window_warm_cert.mjs [--halfwidth .58|.36]");
const halfwidth = args.length ? Number(args[1]) : .58;
const brackets = presets.get(halfwidth);
if(!brackets) throw Error("No registered root brackets for this halfwidth");
const rows = brackets.map(([n,a,b]) => certify(seed,n,a,b,halfwidth));
console.log(JSON.stringify(rows,null,2));
