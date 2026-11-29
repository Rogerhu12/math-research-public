#!/usr/bin/env node
"use strict";
// Exact decimal-rational scalar tests for the R321 and R327 two-collar reach proof.
function gcd(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b) [a, b] = [b, a % b];
  return a;
}
class Q {
  constructor(n, d = 1n) {
    if (d <= 0n) throw Error("Nonpositive denominator");
    const g = gcd(n,d);
    this.n = n/g;
    this.d = d/g;
  }
  add(b) { return new Q(this.n*b.d+b.n*this.d, this.d*b.d); }
  sub(b) { return new Q(this.n*b.d-b.n*this.d, this.d*b.d); }
  mul(b) { return new Q(this.n*b.n, this.d*b.d); }
  div(b) { return new Q(this.n*b.d, this.d*b.n); }
  pow(k) { return new Q(this.n**BigInt(k), this.d**BigInt(k)); }
  lt(b) { return this.n*b.d < b.n*this.d; }
  toString() { return this.n + "/" + this.d; }
}
function D(decimal) {
  const [ip, fp = ""] = String(decimal).split(".");
  const scale = 10n**BigInt(fp.length);
  return new Q(BigInt(ip || "0")*scale+BigInt(fp || "0"), scale);
}
function certificate() {
  const r=D(".115"), L=D(".16"), k=D("5.169"), b=D("1.12");
  const h=D(".020164"), v=D(".0013"), dc=D(".271"), t=D(".71"), C=D("1.095");
  const a=D(".63").mul(D(".270")).pow(2);
  const vertical=D(3200).div(D(7)).mul(L.pow(7));
  const intrinsic=C.mul(b).mul(dc);
  const support=D(".7815").sub(D(".0131072"));
  const checks={
    collarHorizontal: D(20).mul(L.pow(4)).lt(h),
    collarVertical: vertical.lt(v),
    referenceProduct: h.pow(2).add(v.pow(2)).lt(D(".02022").pow(2)) &&
        D(2).mul(r.add(D(".02022"))).lt(dc),
    shorterNormals: k.mul(dc).div(D(2)).lt(t),
    arcCosine: D(".70").pow(2).lt(D(1).sub(t.pow(2))),
    arcBelowPiOverK: k.mul(dc).div(D(".70")).lt(D("3.14")),
    inverseSineMajorant: D(1).lt(b.sub(b.pow(3).mul(t.pow(2)).div(D(6)))) &&
        b.mul(t).lt(D("1.57")),
    stripSlope: a.lt(D(".18").pow(2).mul(D(1).sub(a))),
    centralPathStretch: D(1).add(D(".18").pow(2)).add(D(".404").pow(2)).lt(C.pow(2)),
    collarPathStretch: D(1).add(D(10).mul(L.pow(4))).lt(C),
    intrinsicShort: intrinsic.lt(D(".333")) && D(".333").lt(D("3.14").mul(r)),
    bothPrincipalCurvatures: D("8.65").mul(r).lt(D(1)) && D("7.875").mul(r).lt(D(1)),
    R327InputRadius: D(".193496").lt(D(1).div(D("4.591883"))) &&
        D(1).div(D(".61699999")).lt(D("1.82")),
    R327PositionSupport: D(".7815").lt(D(".902609").mul(D(".866"))) &&
        D("1.100939").lt(D("1.277").mul(D(".866"))) &&
        D(".142").lt(support.sub(D("1.41").mul(D(".444")))) &&
        D(".186").lt(support.sub(D("1.311").mul(D(".444")))),
    R327ArmMixed: D("2.197").add(D("1.311")).pow(2)
        .add(D(".233").add(D(".511")).pow(2)).lt(D("3.830").pow(2))
  };
  for (const [key, ok] of Object.entries(checks)) if (!ok) throw Error(key);
  return {checks, collarVerticalDisplacementUpper: String(vertical),
    intrinsicLengthUpper: String(intrinsic), reach: String(r)};
}
if (require.main === module) {
  const result=JSON.stringify(certificate(),null,2)+"\n";
  if (!process.argv[2]) process.stdout.write(result);
  else require("node:fs").writeFileSync(process.argv[2],result,{flag:"wx"});
}
module.exports={certificate};
