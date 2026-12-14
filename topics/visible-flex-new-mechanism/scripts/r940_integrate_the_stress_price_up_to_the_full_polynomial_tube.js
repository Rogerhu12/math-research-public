"use strict";

// No floating-point operations enter any test. All inputs are the fixed
// constants from the proof. Angles and radii have denominator D.
const D=10n**12n, Q=10n**32n;
const B=298772800000n, R=298772100000n, beta=999891500000n;
function check(truth) { if (!truth) throw Error("bound failed"); }

// Taylor polynomial of degree n for sine (parity 1) or cosine (parity 0).
// Numerator and denominator at x/y in the common scale n! y^n.
function series(x,y,n,parity) {
  let den=1n;
  for (let j=1;j<=n;j++) den*=BigInt(j)*y;
  let factor=den, p=1n, num=0n;
  for (let j=0;j<=n;j++) {
    if (j%2===parity) num+=(j%4<2?1n:-1n)*p*factor;
    if (j<n) {
      p*=x;
      factor/=BigInt(j+1)*y;
    }
  }
  return [num,den];
}

function aboveRoot(r,x) {
  const [u,w]=series(beta*r*x,D*D*B,19,1);
  const [a,b]=series(x,D,17,1);
  return u*B*b > a*r*w;
}
function price(r) {
  let lo=0n, hi=1560000000000n;
  check(aboveRoot(r,hi));
  while (lo+1n<hi) {
    const m=(lo+hi)/2n;
    if (aboveRoot(r,m)) hi=m;
    else lo=m;
  }
  const [a,b]=series(hi,D,18,0);
  check(a>0n);
  return [(b-a)*Q/a+1n,hi];
}

let prev=D/5n, logPrice=0n, linearPrice=0n, cells=0;
while (prev<R) {
  let r=B-(B-prev)*99n/100n;
  if (r>R) r=R;
  check(prev<r);
  const [u]=price(r);
  logPrice+=u*(r-prev)/prev+1n;
  linearPrice+=u*(r-prev)/D+1n;
  cells++;
  prev=r;
}
check(cells===1180);
check(logPrice*10000000n<20735n*Q);
check(linearPrice*10000000n<5979n*Q);
console.log("cells, upper sums multiplied by 10^32",cells,logPrice,linearPrice);

// Input radius multiplied by 10^7, asserted price upper bound by 10^6.
for (const [shortRadius,limit] of [
  [1000000n,367n],[2000000n,590n],[2500000n,1086n],
  [2800000n,2676n],[2900000n,5629n],[2950000n,12980n],
  [2970000n,27544n],[2980000n,63149n],[2985000n,179326n],
  [2987000n,678394n],[2987500n,2194562n],[2987700n,18158468n],
  [2987721n,73154089n]
]) {
  const [u,x]=price(shortRadius*100000n);
  check(1000000n*u < limit*Q);
  console.log("radius * 10^7, angle * 10^12, price * 10^32",shortRadius,x,u);
}
