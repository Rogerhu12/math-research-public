"use strict";

// Lower bound for the relative angular Gram error on an unchanged R358 native span.
// All comparisons in the mathematical certificate are exact integer comparisons.
function gcd(a,b){return b===0n?(a<0n?-a:a):gcd(b,a%b)}
function rational(a,b=1n){
 a=BigInt(a);b=BigInt(b);if(!b)throw Error("Zero denominator");
 if(b<0n){a=-a;b=-b}const d=gcd(a,b);return [a/d,b/d]
}
const add=(x,y)=>rational(x[0]*y[1]+y[0]*x[1],x[1]*y[1]);
const sub=(x,y)=>add(x,[-y[0],y[1]]);
const mul=(x,y)=>rational(x[0]*y[0],x[1]*y[1]);
const div=(x,y)=>mul(x,[y[1],y[0]]);
const pow=(x,n)=>rational(x[0]**BigInt(n),x[1]**BigInt(n));
const lt=(x,y)=>x[0]*y[1]<y[0]*x[1];
const show=x=>x.map(String).join("/");
function binary64(v){
 if(!(Number.isFinite(v)&&v>0))throw Error("Need positive finite normal");
 const b=new ArrayBuffer(8),d=new DataView(b);d.setFloat64(0,v);
 const z=d.getBigUint64(0),e=Number((z>>52n)&2047n);
 if(e===0||e===2047)throw Error("Expected a positive normal");
 const m=(1n<<52n)+(z&((1n<<52n)-1n)),k=e-1075;
 return k>=0?rational(m<<BigInt(k)):rational(m,1n<<BigInt(-k))
}
function prove(){
 const Q=rational,one=Q(1),s0=Q(2,5),h=Q(9,500),eps=Q(1,10000),c=Q(49,100);
 const f0=add(one,mul(eps,pow(s0,4))),p0=mul(Q(4),mul(eps,pow(s0,3)));
 const c0=mul(Q(12),mul(eps,pow(s0,2)));
 const fs=add(add(f0,mul(p0,h)),div(mul(add(mul(Q(2),c0),c),pow(h,2)),Q(6)));
 const ps=add(p0,div(mul(add(c0,c),h),Q(2))),mu2=div(c,fs);
 const g0=.4+.018, g1=1.046, knot=q=>binary64(g0+(g1-g0)*q/128);
 const lo=Q(5898,10000),hi=Q(5946,10000),center=div(add(lo,hi),Q(2));
 const width=div(sub(hi,lo),Q(2)),sstar=add(s0,h);
 const dt=sub(hi,sstar),x2=mul(mu2,pow(dt,2));
 // For 0<=x<1, cosh x<=1/(1-x^2/2), sinh(x)/x<=1/(1-x^2/6).
 const fUpper=add(div(fs,sub(one,div(x2,Q(2)))),div(mul(ps,dt),sub(one,div(x2,Q(6)))));
 const pLower=add(ps,mul(mu2,sub(lo,sstar))); // f>=1 on this interval
 const tests={
  unmasked:lt(Q(406,1000),sstar),left_inside:lt(knot(35),lo),right_inside:lt(hi,knot(36)),
  retained:lt(hi,Q(3,5)),positive_profile:lt(one,fs),positive_initial_speed:lt(Q(0),ps),
  mu2:lt(Q(12,25),mu2),exp_series:lt(x2,one),f_upper:lt(fUpper,Q(11,10)),
  p_lower:lt(Q(2,25),pLower)};
 const d11=mul(pow(Q(48,25),5),Q(4,25)),gUpper=Q(121,100);
 const cheb=div(mul(d11,pow(width,11)),mul(gUpper,Q(1024n*39916800n)));
 const uniform=div(mul(d11,pow(div(sub(hi,lo),Q(11)),11)),mul(gUpper,Q(2048)));
 tests.chebyshev=lt(Q(1284n,10n**42n),cheb);
 tests.uniform=lt(Q(1840n,10n**43n),uniform);
 if(!Object.values(tests).every(Boolean))throw Error(JSON.stringify(tests));
 return {field:"5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90",
  native_indices:[291,292],knot_rationals:[show(knot(35)),show(knot(36))],
  fixed_inner_interval:[show(lo),show(hi)],center:show(center),halfwidth:show(width),
  full_relative_lower_chebyshev:show(cheb),full_relative_lower_equispaced:show(uniform),tests}
}
if(typeof module!=="undefined"&&require.main===module)console.log(JSON.stringify(prove(),null,2));
if(typeof module!=="undefined")module.exports={prove};
