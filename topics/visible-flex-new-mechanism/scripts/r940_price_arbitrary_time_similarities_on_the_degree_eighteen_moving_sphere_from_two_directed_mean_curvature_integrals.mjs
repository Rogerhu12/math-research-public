// Complete physical area/mean intervals at T18 angle knots 34 and 38, artifact 16627327698.
function certifyScaleInvariantMomentPrice() {
  const scale = 10n ** 28n;
  function decimal(value) {
    const [m, e = "0"] = value.toString().toLowerCase().split("e");
    const [a, b = ""] = m.split(".");
    const k = 28 + Number(e) - b.length;
    if (k < 0) throw Error("decimal has excessive precision");
    return BigInt(a + b) * 10n ** BigInt(k);
  }
  const point = x => [x, x];
  const absolute = x => x < 0n ? -x : x;
  function floorDiv(x, y) {
    if (y <= 0n) throw Error("positive divisor required");
    return x < 0n ? -((-x + y - 1n) / y) : x / y;
  }
  const ceilDiv = (x, y) => -floorDiv(-x, y);
  const plus = (a, b) => [a[0] + b[0], a[1] + b[1]];
  const minus = (a, b) => [a[0] - b[1], a[1] - b[0]];
  const ratio = (a, n, d) => [floorDiv(a[0] * n, d), ceilDiv(a[1] * n, d)];
  function product(a, b) {
    const four = [a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1]];
    const lo = four.reduce((l,v) => l < v ? l : v);
    const hi = four.reduce((l,v) => l > v ? l : v);
    return [floorDiv(lo, scale), ceilDiv(hi, scale)];
  }
  function atanReciprocal(q) {
    let total = point(0n);
    for (let k=0; k<24; k++) {
      const den = BigInt(2*k+1) * q ** BigInt(2*k+1);
      const term = [floorDiv(scale,den),ceilDiv(scale,den)];
      total = k%2 === 0 ? plus(total, term) : minus(total, term);
    }
    return [total[0], total[1]+ceilDiv(scale,49n*q**49n)];
  }
  const pi = minus(ratio(atanReciprocal(5n),16n,1n),ratio(atanReciprocal(239n),4n,1n));

  function quotient(a,b) {
    if(a[0]<0n||b[0]<=0n)throw Error("positive quotient required");
    return [floorDiv(a[0]*scale,b[1]),ceilDiv(a[1]*scale,b[0])];
  }
  function isqrt(n) {
    if(n<0n)throw Error("negative radicand");
    if(n<2n)return n;
    let old=1n<<BigInt(Math.ceil(n.toString(2).length/2));
    for(;;) {
      const next=(old+n/old)/2n;
      if(next>=old)return old;
      old=next;
    }
  }
  const root=a=>[isqrt(a[0]*scale),isqrt(a[1]*scale)+1n];
  const val=x=>point(decimal(x));
  const ball=(v,r)=>[decimal(v)-decimal(r),decimal(v)+decimal(r)];
  const A34=ball("23.54888267","4.56e-9"), M34=ball("18.10710","1.98e-6");
  const A38=ball("23.54892084","6.43e-9"), M38=ball("18.10640","4.65e-6");
  const F34=quotient(M34,root(A34)),F38=quotient(M38,root(A38));
  const diff=minus(F34,F38);
  const time=ratio(pi,4n,108n);
  const one=point(scale), e0=val(".000610"), e=val(".0000045175"), r=val(".29902");
  const area=val("23.58"), floorF=val("3.730");
  const activeUpper=quotient(product(A34,plus(one,e0)),minus(one,e0));
  if(activeUpper[1]>=area[0])throw Error("area upper bound");
  const b=ratio(quotient(product(e,plus(one,e0)),minus(one,e)),36n,1n);
  const tau=quotient(ratio(e,2n,1n),minus(one,e));
  const normalized=quotient(product(plus(one,e),plus(b,product(plus(ratio(e0,36n,1n),b),tau))),
                            product(minus(one,e),minus(one,e0)));
  const coarse=quotient(root(area),ratio(r,2n,1n));
  const rough=product(time,product(coarse,normalized));
  if(F38[0]-rough[1]<=floorF[1])throw Error("mean lost its positive lower bound");
  const corrected=product(coarse,minus(one,quotient(product(product(r,r),product(floorF,floorF)),area)));
  const cost=product(time,product(corrected,normalized));
  if(diff[0]<=cost[1])throw Error("similarity exclusion does not close");
  return Object.fromEntries(Object.entries({trueDifferenceLower:diff[0],maximumHypotheticalDifference:cost[1],
    lowerSlope:quotient(diff,time)[0],upperHypotheticalSlope:product(corrected,normalized)[1],
    normalizedDerivativeUpper:normalized[1],errorExcluded:e[0]}).map(([k,v])=>[k,String(v)]));
}

console.log(JSON.stringify(certifyScaleInvariantMomentPrice(),null,2));
