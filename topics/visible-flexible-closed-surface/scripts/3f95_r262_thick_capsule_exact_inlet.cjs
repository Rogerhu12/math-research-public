'use strict';

/* Exact scalar estimates for the actual negative-curvature inlet of the thick capsule.
   Fractions are decimal strings or ratios, with BigInt cross products in every test. */
function gcd(a,b) {
  if (a<0n) a=-a;
  while (b) { const t=a%b; a=b; b=t; }
  return a;
}
function q(v,w=1n) {
  let a=BigInt(v),b=BigInt(w);
  if (!b) throw Error('zero denominator');
  if (b<0n) { a=-a; b=-b; }
  const g=gcd(a,b);
  return [a/g,b/g];
}
const add=(a,b)=>q(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);
const neg=a=>q(-a[0],a[1]);
const sub=(a,b)=>add(a,neg(b));
const mul=(a,b)=>q(a[0]*b[0],a[1]*b[1]);
const div=(a,b)=>q(a[0]*b[1],a[1]*b[0]);
const pow=(a,k)=>q(a[0]**BigInt(k),a[1]**BigInt(k));
const lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
function prove() {
  const O=q(1), e=q(1,50), L=q(1,125), piHi=q(355,113), piLo=q(333,106);
  const M=q(243727,113521), amp=q(3,20), y=div(L,e);
  const bHi=div(O,piLo), bLo=sub(div(O,piHi),div(mul(piHi,e),mul(q(4),sub(O,e))));
  const rLo=sub(sub(O,mul(amp,M)),bHi), rHi=sub(add(O,mul(amp,M)),bLo);
  const k=mul(div(piHi,sub(O,e)),mul(pow(y,3),add(sub(q(10),mul(q(15),y)),mul(q(6),pow(y,2)))));
  const angle=mul(L,k), fLo=sub(O,bHi), a=div(angle,fLo);
  const tanHi=div(angle,sub(O,div(pow(angle,2),q(2))));
  const mu2=div(k,fLo);
  const logKLo=div(mul(q(3),pow(sub(O,y),2)),L);
  const low=q(359,1000), high=q(41,40);
  const growth=mul(a,mul(high,add(O,mul(mu2,pow(high,2)))));
  const halfDiff=div(sub(high,low),q(2)), nMax=div(O,low);
  const m2=mul(mu2,pow(mul(nMax,halfDiff),2)), limit=q(16,5);
  const tests={rLo:lt(low,rLo),bootstrap:lt(add(rHi,mul(L,growth)),high),
    muIncreasing:lt(add(mul(k,tanHi),a),logKLo),muSquared:lt(mu2,q(3,2)),
    lNonpositive:lt(mul(nMax,halfDiff),O),negativeShape:lt(mul(mu2,high),limit),
    positiveShape:lt(m2,mul(limit,sub(limit,nMax))),thickBudget:lt(mul(q(31,100),limit),O)};
  const xySupport=sub(sub(O,amp),bHi),xySize=add(sub(add(O,amp),bLo),L),
        mHi=q(23,20);
  tests.magnitudeM=lt(m2,pow(mHi,2));
  tests.positivePolarDirection=lt(q(1,2),sub(sub(xySupport,L),mul(xySize,mul(L,mHi))));
  tests.positiveNormalProjection=lt(q(1,2),sub(sub(xySupport,L),mul(xySize,mul(L,limit))));
  if (Object.values(tests).some(x=>!x)) throw Error(JSON.stringify(tests));
  const result={length:L,inletRadiusLower:rLo,inletRadiusUpper:rHi,radiusMin:low,radiusMax:high,
    warpLogSlopeUpper:a,curvatureSquaredUpper:mu2,shapeOperatorUpper:limit,
    outerTangentialDerivativeMagnitudeBound:mHi,signedPolarMarginsLower:q(1,2)};
  return {tests,bounds:Object.fromEntries(Object.entries(result).map(([k,v])=>[k,v.join('/')]))};
}
if (typeof module!=='undefined') { module.exports={prove}; if (require.main===module) console.log(JSON.stringify(prove())); }
