// Exact fixed-point checks for the R399 physical mixed-row barriers.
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

const frozen = sub(rational(2,3), rational("993993685275221","10000000000000000000"));
const [radius, slope] = rootMetric(frozen);

function checkCollar() {
  const amplitude = range(interval("3.3665"),interval("3.3670"));
  const count = 4800, divisions = 20000;
  const step = rational(1,divisions);
  const h2 = div(square(step),2), h3 = div(mul(square(step),step),6);
  let a = radius, v = slope;
  let tauUpper = interval(0), tauLower = interval(0);
  let gainUpper = interval(0), gainLower = interval(0), gainRotation = interval(0);
  let smallestGap = S;
  for (let i=0; i<count; i++) {
    const old = rational(i,divisions), y = range(old,rational(i+1,divisions));
    const [K,Kp,Kpp] = profile(y)(amplitude);
    const [k,kp] = profile(old)(amplitude);
    const aw = add(a,mul(step,range(-2,2))), vw = add(v,mul(step,range(-8,8)));
    requireBound(aw[0]>S && aw[1]<2n*S && 0n<vw[0] && vw[1]<S &&
      K[0]>=0n && absMax(mul(K,aw))<8n*S, "collar enclosure "+i);
    const a2 = square(aw), b = div(vw,aw);
    const pUpper = add(interval(".215"),mul(y,add(interval("1.35"),mul(interval("8.3"),y))));
    const du = add(interval("1.35"),mul(interval("16.6"),y));
    const pLower = sub(4,mul(2,y));
    tauUpper = add(tauUpper,div(step,mul(a2,pUpper)));
    tauLower = add(tauLower,div(step,mul(a2,pLower)));
    requireBound(tauUpper[1]<interval(".39")[0] && tauLower[1]<interval(".07")[0],
      "single valued Hamilton--Jacobi clock "+i);
    const upperRhs = add(div(1,mul(a2,sub(1,mul(2,tauUpper)))),
      mul(div(b,pUpper),add(mul(a2,K),div(square(interval(".25")),a2))));
    smallestGap = minimum(smallestGap,sub(du,upperRhs)[0]);
    // q_b'' >= -1, b>0 and a>1 give lower RHS >= -1; P_lower'=-2.
    gainUpper = add(gainUpper,mul(step,div(mul(a2,K),pUpper)));
    gainLower = add(gainLower,mul(step,div(mul(a2,K),pLower)));
    gainRotation = add(gainRotation,mul(step,div(mul(a2,K),radical(sub(1,square(vw)),2n))));
    const third = neg(add(mul(Kp,aw),mul(K,vw)));
    const fourth = neg(add(add(mul(Kpp,aw),mul(2,mul(Kp,vw))),neg(mul(square(K),aw))));
    const newA = add(add(a,mul(step,v)),add(neg(mul(h2,mul(k,a))),mul(h3,third)));
    const newV = add(sub(v,mul(step,mul(k,a))),
      add(neg(mul(h2,add(mul(kp,a),mul(k,v)))),mul(h3,fourth)));
    a = newA; v = newV;
  }
  const upperExcess = sub(gainUpper,gainRotation);
  const lowerExcess = sub(gainRotation,gainLower);
  requireBound(smallestGap>interval(".12")[1] && upperExcess[0]>interval(".255")[1] &&
    lowerExcess[0]>interval(".37")[1], "signed collar margin");
  return {upperDifferentialGap:smallestGap, upperExcess:upperExcess[0],
    lowerExcess:lowerExcess[0], upperClock:tauUpper[1], lowerClock:tauLower[1]};
}

function decimal(s) {
  const [mantissa,exponent="0"]=s.split("e"), [left,right=""]=mantissa.split(".");
  const num=BigInt(left+right), shift=Number(exponent)-right.length;
  return shift<0 ? rational(num,10n**BigInt(-shift)) : rational(num*10n**BigInt(shift),1);
}

function atanInverse(k) {
  const x=rational(1,k), x2=square(x);
  let term=x, sum=interval(0);
  for(let j=0;j<30;j++) {
    sum=add(sum,div(term,2*j+1));
    term=neg(mul(term,x2));
  }
  const next=absMax(div(term,61));
  return add(sum,[-next,next]);
}

function baseTrig(x) {
  const x2=square(x);
  let tc=interval(1), ts=x, cs=tc, sn=ts;
  for(let j=1;j<=18;j++) {
    tc=neg(div(mul(tc,x2),(2*j)*(2*j-1)));
    ts=neg(div(mul(ts,x2),(2*j)*(2*j+1)));
    cs=add(cs,tc); sn=add(sn,ts);
  }
  const ce=absMax(div(mul(tc,x2),37*38)), se=absMax(div(mul(ts,x2),38*39));
  return [add(cs,[-ce,ce]),add(sn,[-se,se])];
}
const decimals=[
  "-0.161229027357508", "0.011615877253642482", "-0.0046919401661651905",
  "-0.013345202504127013", "0.004278625201640941", "-0.0031038913024428816",
  "-0.004274966785925956", "0.0020721845557442418", "-0.002255260639573163",
  "-0.0018122378934278577", "0.0012412708514063701", "-0.0017519141585891603",
  "-0.0007658060201734677", "0.0007458146805150304", "-0.0013878184218468533",
  "-0.0002454926566964651", "0.0004132565624658895", "-0.0010982099005289632",
  "0.000029384476048661013", "0.00018094892545209408", "-0.0008583093560374126",
  "0.00017239489913491586", "0.00001648976744589766", "-0.0006557149112637255",
  "0.00023753395085639758", "-0.0000980226203117792", "-0.0004839154448048466",
  "0.00025433814589429296", "-0.00017381782084884765", "-0.00033925365917235404",
  "0.00024083279550287263", "-0.00021888681951525262", "-0.00021935794657591053",
  "0.00020896322486313386", "-0.00023950510423555806", "-0.00012235715807398686",
  "0.00016711606371537247", "-0.00024095800440509586", "-0.00004647587435557265",
  "0.00012136951249044717", "-0.00022788245542195327", "0.000010167993037151916",
  "0.00007615176733119126", "-0.00020441143846375797", "0.000049638557539152976",
  "0.000034617031953103436", "-0.00017421840036023337", "0.00007418392011569616",
];

function checkInput() {
  const B=decimals.map(decimal), nCells=4096;
  const pi=sub(mul(16,atanInverse(5)),mul(4,atanInverse(239)));
  const radius2=square(radius), halfwidth=div(pi,4*nCells);
  let L1=interval(0),L2=interval(0),L3=interval(0);
  for(let j=0;j<B.length;j++) {
    const n=2*(j+1), ab=mul(radius2,[0n,absMax(B[j])]);
    L1=add(L1,ab); L2=add(L2,mul(n,ab)); L3=add(L3,mul(n*n,ab));
  }
  let qmin=9n*S,qmax=-9n*S,m1=0n,m2=0n;
  for(let i=0;i<nCells;i++) {
    const theta=mul(pi,rational(2*i+1,4*nCells));
    const [baseC,baseS]=baseTrig(mul(2,theta));
    let cs=interval(1),sn=interval(0),q=interval(0),dq=interval(0),ddq=interval(0);
    for(let j=0;j<B.length;j++) {
      const nextC=sub(mul(baseC,cs),mul(baseS,sn));
      sn=add(mul(baseS,cs),mul(baseC,sn)); cs=nextC;
      const n=2*(j+1), bc=mul(B[j],cs);
      q=add(q,div(bc,n)); dq=sub(dq,mul(B[j],sn)); ddq=sub(ddq,mul(n,bc));
    }
    q=mul(radius2,q); dq=mul(radius2,dq); ddq=mul(radius2,ddq);
    qmin=minimum(qmin,q[0]); qmax=maximum(qmax,q[1]);
    m1=maximum(m1,absMax(dq)); m2=maximum(m2,absMax(ddq));
  }
  const oscillation=qmax-qmin+mul(2,mul(halfwidth,L1))[1];
  const first=m1+mul(halfwidth,L2)[1],second=m2+mul(halfwidth,L3)[1];
  requireBound(oscillation<interval(".216")[0] && first<interval(".235")[0] &&
    second<interval(".988")[0], "48-harmonic true trigonometric input");
  return {oscillation,first,second};
}

for(const [name,values] of [["collar",checkCollar()],["finite polynomial",checkInput()]]) {
  console.log(name,Object.fromEntries(Object.entries(values).map(([key,v])=>[key,String(v)])));
}
console.log("fixed point scale",String(S));
