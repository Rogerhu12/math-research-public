// Rational enclosures for the two rolling-ball Hu cap constructions.
// Every interval has endpoints on the decimal lattice of step 1e-12.
function certifyHuCapDimensions() {
  const scale = 1000000000000n;
  function floor(a, b) {
    return a >= 0n ? a / b : -((-a + b - 1n) / b);
  }
  function ceil(a, b) { return -floor(-a, b); }
  function fraction(n, d = 1) {
    return [floor(BigInt(n)*scale, BigInt(d)), ceil(BigInt(n)*scale, BigInt(d))];
  }
  function add(a,b) { return [a[0]+b[0], a[1]+b[1]]; }
  function sub(a,b) { return [a[0]-b[1], a[1]-b[0]]; }
  function mul(a,b) {
    const p=[a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1]];
    return [floor(p.reduce((u,v)=>u<v?u:v),scale),
            ceil(p.reduce((u,v)=>u>v?u:v),scale)];
  }
  function div(a,b) {
    if (b[0]<=0n) throw Error("Nonpositive interval divisor");
    return mul(a,[floor(scale*scale,b[1]),ceil(scale*scale,b[0])]);
  }
  function lt(a,b) { if (!(a[1]<b[0])) throw Error("Strict bound failed"); }
  function sq(a) {
    if (a[0]<0n) throw Error("Nonnegative square bound expected");
    return mul(a,a);
  }
  const zero=fraction(0), one=fraction(1), two=fraction(2);
  const halfPi=div([3141592653589n,3141592653590n],two);
  const gamma=fraction(997,1000), rho=fraction(31,100), w=fraction(12,1000),
        p=fraction(1185,1000), micro=fraction(4,1000), eta=fraction(1,10000);
  const delta=mul(sub(one,gamma),halfPi);
  const sin0=sub(delta,div(mul(sq(delta),delta),fraction(6)));
  const sin=[sin0[0],delta[1]];
  const cos0=sub(one,div(sq(delta),two));
  const cos=[cos0[0],add(cos0,div(sq(sq(delta)),fraction(24)))[1]];
  const chord=div(rho,gamma), leg=sub(p,mul(rho,halfPi));
  const splice=div(sq(w),mul(two,rho));
  const idealX=add(mul(chord,cos),mul(leg,sin));
  const idealY=sub(add(mul(chord,sub(one,sin)),mul(leg,cos)),div(gamma,two));
  const endX=[sub(idealX,splice)[0],add(add(idealX,splice),mul(micro,sin))[1]];
  const endY=[add(sub(idealY,splice),mul(micro,cos))[0],add(add(idealY,splice),micro)[1]];
  lt(fraction(3138,10000),endX); lt(endX,fraction(3146,10000));
  lt(fraction(5126,10000),endY); lt(endY,fraction(5134,10000));
  const radiusK=fraction(272,1000), radiusM=fraction(2707,10000);
  lt(mul(div(mul(two,delta),micro),radiusK),one);
  function quarterError(rad) {
    const length=div(mul(rad,halfPi),sub(one,eta));
    return add(mul(length,eta),mul(length,div(mul(halfPi,eta),mul(two,sub(one,eta)))));
  }
  const kh=quarterError(radiusK),mh=quarterError(radiusM),th=quarterError(fraction(28,100));
  const kBound=fraction(7875,10000), zWall=fraction(9468,10000), trueR=fraction(270259,1000000);
  lt(radiusK,sub(endX,kh));
  lt(add(sq(sub(endX,radiusK)),sq(endY)),sq(sub(sub(kBound,radiusK),kh)));
  const qmin=sub(radiusM,mh),qmax=add(radiusM,mh);
  lt(qmax,radiusK); lt(trueR,radiusM);
  lt(add(kBound,qmax),fraction(1059,1000));
  lt(add(sq(sub(kBound,radiusM)),sq(zWall)),
     sq(sub(sub(fraction(1350,1000),radiusM),mh)));
  lt(add(sq(sub(kBound,qmin)),sq(add(zWall,qmax))),sq(fraction(1350,1000)));
  const qtMin=sub(fraction(28,100),th),qtMax=add(fraction(28,100),th);
  lt(add(fraction(315,1000),trueR),add(fraction(315,1000),qtMin));
  lt(add(fraction(315,1000),mul(fraction(4),qtMax)),fraction(152,100));
  lt(add(qtMax,trueR),fraction(98,100));
  const materialHalf=sub(p,add(add(rho,splice),mul(delta,p)));
  lt(fraction(86918,100000),materialHalf);
  lt(sq(add(fraction(1351295,1000000),fraction(576,1000))),
     add(sq(p),sq(fraction(152,100))));
  const fmt=a=>a.map(v=>Number(v)/Number(scale));
  return {closingTurnX:fmt(endX),closingTurnY:fmt(endY),
          boundaryQuarterError:fmt(kh),initialQuarterError:fmt(mh),
          terminalQuarterError:fmt(th),initialFilletExtent:[fmt(qmin)[0],fmt(qmax)[1]],
          materialHalfChordGain:fmt(materialHalf)};
}
if (typeof module !== "undefined" && require.main === module) {
  console.log(JSON.stringify(certifyHuCapDimensions(),null,2));
}