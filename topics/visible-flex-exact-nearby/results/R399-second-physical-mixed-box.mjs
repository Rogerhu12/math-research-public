// Exact fixed-point checks for the second R399 mixed-row box.
// The R395 prefix supplies its already pinned interval operations, frozen
// root enclosure and the true mollified curvature profile on a radial cell.
import fs from "node:fs";
import crypto from "node:crypto";
import vm from "node:vm";
const r395 = fs.readFileSync(new URL("R395-positive-cap-budget.mjs", import.meta.url), "utf8");
const blob = crypto.createHash("sha1").update("blob " + Buffer.byteLength(r395) + "\0")
  .update(r395).digest("hex");
if (blob !== "0edd08b166f11c1ee3f9fd46330f34ccd1aa4d5f") throw Error("Wrong R395 source.");
const end = r395.indexOf("function report(");
if (end < 0) throw Error("Missing end of R395 interval prelude.");
const {S, interval, rational, add, sub, mul, div, square, range, radical, neg,
       rootMetric, profile, minimum, maximum, absMax, requireBound} =
  vm.runInNewContext(r395.slice(0, end) +
    "({S,interval,rational,add,sub,mul,div,square,range,radical,neg,rootMetric,profile,minimum,maximum,absMax,requireBound})");

const frozen = sub(rational(2,3),rational("993993685275221","10000000000000000000"));
const amplitude = range(interval("3.3665"),interval("3.3670"));
const m = interval("1.15"), M2 = square(interval(".25"));
const eta = interval(".02"), clockSpeed = interval(5), barrierSpeed = interval(30);
const divisions = 20000, count = 4200, step = rational(1,divisions);
const h2 = div(square(step),2), h3 = div(mul(square(step),step),6);
let [a,v] = rootMetric(frozen);
let p = interval(".20"), tau = interval(0), tauLower = interval(0);
let upperGain = interval(0), lowerGain = interval(0), rotationalGain = interval(0);

for(let i=0; i<count; i++) {
  const old = rational(i,divisions), y = range(old,rational(i+1,divisions));
  const [K,Kp,Kpp] = profile(y)(amplitude), [k,kp] = profile(old)(amplitude);
  const aw = add(a,mul(step,range(-2,2))), vw = add(v,mul(step,range(-8,8)));
  requireBound(aw[0]>S && aw[1]<2n*S && 0n<vw[0] && vw[1]<S &&
    K[0]>=0n && absMax(mul(K,aw))<8n*S, "metric enclosure "+i);
  const a2 = square(aw), b = div(vw,aw), pLower = sub(4,mul(2,y));

  // Candidate positive speed and clock bounds on the entire cell.
  // Strict self-inclusion below proves these bounds by a first exit.
  const pw = range(p,add(p,mul(step,barrierSpeed)));
  const tw = range(tau,add(tau,mul(step,clockSpeed)));
  const determinant = sub(1,mul(2,mul(m,tw)));
  requireBound(determinant[0]>0n && pw[0]>0n, "clock determinant "+i);
  const tauPrime = div(1,mul(a2,pw));
  const pPrime = add(eta,add(div(m,mul(a2,determinant)),
    mul(div(b,pw),add(mul(a2,K),div(M2,a2)))));
  requireBound(tauPrime[0]>0n && tauPrime[1]<clockSpeed[0] &&
    pPrime[0]>0n && pPrime[1]<barrierSpeed[0], "auxiliary ODE enclosure "+i);
  tau = add(tau,mul(step,tauPrime));
  p = add(p,mul(step,pPrime));
  tauLower = add(tauLower,div(step,mul(a2,pLower)));
  upperGain = add(upperGain,mul(step,div(mul(a2,K),pw)));
  lowerGain = add(lowerGain,mul(step,div(mul(a2,K),pLower)));
  rotationalGain = add(rotationalGain,
    mul(step,div(mul(a2,K),radical(sub(1,square(vw)),2n))));

  const third = neg(add(mul(Kp,aw),mul(K,vw)));
  const fourth = neg(add(add(mul(Kpp,aw),mul(2,mul(Kp,vw))),neg(mul(square(K),aw))));
  const newA = add(add(a,mul(step,v)),add(neg(mul(h2,mul(k,a))),mul(h3,third)));
  const newV = add(sub(v,mul(step,mul(k,a))),
    add(neg(mul(h2,add(mul(kp,a),mul(k,v)))),mul(h3,fourth)));
  a = newA; v = newV;
}
const upperExcess = sub(upperGain,rotationalGain), lowerExcess = sub(rotationalGain,lowerGain);
requireBound(tau[1]<interval(".377")[0] && tauLower[1]<interval(".044")[0] &&
  upperExcess[0]>interval(".23178")[1] && lowerExcess[0]>interval(".31209")[1],
  "second full physical mixed-curvature box");
for(const [key,value] of Object.entries({p,tau,tauLower,upperExcess,lowerExcess}))
  console.log(key,value.map(String));
console.log("fixed point scale",String(S));
