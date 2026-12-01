'use strict';

// The frozen metric is the R395 angular mean, evaluated at the actual R433 cut.
const {boundP} = require('./3f95_short_waist_r433_opening_volterra.cjs');
const unit = 1n << 112n;
const min = (a,b) => a < b ? a : b;
const max = (a,b) => a > b ? a : b;
function fl(a,b) {
  if (b<=0n) throw new RangeError('positive denominator required');
  return a<0n ? -((-a+b-1n)/b) : a/b;
}
const ce = (a,b) => -fl(-a,b);
function rat(p,q=1) {
  const n=BigInt(p)*unit, d=BigInt(q);
  return [fl(n,d),ce(n,d)];
}
const add = (a,b) => [a[0]+b[0],a[1]+b[1]];
const sub = (a,b) => [a[0]-b[1],a[1]-b[0]];
function mul(a,b) {
  const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
  return [fl(p.reduce(min),unit),ce(p.reduce(max),unit)];
}
function div(a,b) {
  if (b[0]<=0n) throw new RangeError('positive denominator required');
  return mul(a,[fl(unit*unit,b[1]),ce(unit*unit,b[0])]);
}
function sq(a) {
  const p=mul(a,a);
  return a[0]<=0n && a[1]>=0n ? [0n,p[1]] : p;
}
function isqrt(x) {
  if (x<0n) throw new RangeError('negative square');
  if (x<2n) return x;
  let u=1n<<BigInt(Math.ceil(x.toString(2).length/2));
  for (;;) {
    const y=(u+x/u)/2n;
    if(y>=u) return u;
    u=y;
  }
}
function sqrt(a) {
  const hi=isqrt(a[1]*unit);
  return [isqrt(a[0]*unit),hi*hi===a[1]*unit ? hi : hi+1n];
}
function cover(f,fp,K,n) {
  if (!Number.isSafeInteger(n)||n<1) throw Error('positive integer angular partition required');
  const one=rat(1),two=rat(2),k=div(fp,f);
  let lowerN=null,upperP=0n,lowerVertical=unit;
  for(let j=0;j<n;j++) {
    // x=cos(2 theta) ranges over all of [-1,1]. Subintervals are closed.
    const x=[rat(2*j-n,n)[0],rat(2*j+2-n,n)[1]],x2=sq(x);
    const rho=add(f,sub(mul(rat(3,10),x),mul(rat(7,100),sub(mul(two,x2),one))));
    const rp2=mul(rat(4),mul(sub(one,x2),sq(sub(rat(3,10),mul(rat(7,25),x)))));
    const vertical2=sub(one,sq(mul(k,rho)));
    const N=div(sqrt(vertical2),rho);
    const M2=div(mul(sq(k),rp2),mul(sq(rho),vertical2));
    const L=div(add(K,M2),N);
    const largest=div(add(add(N,L),sqrt(add(sq(sub(L,N)),mul(rat(4),M2)))),two);
    lowerN=lowerN===null ? N[0] : min(lowerN,N[0]);
    upperP=max(upperP,largest[1]);
    lowerVertical=min(lowerVertical,sqrt(vertical2)[0]);
  }
  if (lowerN*1000n<=527n*unit || upperP*1000n>=2698n*unit || lowerVertical*100n<=96n*unit)
    throw Error('advertised principal-curvature or vertical margin unresolved');
  return {
    bins:n, bits:112, min_normal_lower:String(lowerN),max_principal_upper:String(upperP),
    min_vertical_lower:String(lowerVertical),
    display:[lowerN,upperP,lowerVertical].map(q=>Number(q)/2**112)
  };
}
if (require.main===module) {
  const m=boundP(4096).intervals, box=key=>m[key].map(BigInt);
  console.log(JSON.stringify(cover(box('f'),box('fp'),box('K'),4096),null,2));
}
module.exports={cover};
