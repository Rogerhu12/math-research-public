// Exact outward constants in the interior energy estimate for a full mixed boundary trace.
import fs from "node:fs";
import crypto from "node:crypto";
const text=fs.readFileSync(new URL("R395-positive-cap-budget.mjs",import.meta.url),"utf8");
const digest=crypto.createHash("sha1").update("blob "+Buffer.byteLength(text)+"\0").update(text).digest("hex");
if(digest!=="0edd08b166f11c1ee3f9fd46330f34ccd1aa4d5f")throw Error("Unrecognized interval source");
const names=["S","interval","rational","range","sub","add","mul","div","square","radical","expNegative","requireBound"];
const {S,interval,rational,range,sub,add,mul,div,square,radical,expNegative,requireBound}=
 Function(text.slice(0,text.indexOf("const lead="))+";return {"+names.join(",")+"}")();
const H=interval('7.34'),rootA=interval('1.14'),Tmin=interval('1.06');
const left=interval('.18'),right=interval('.43'),ell=sub(right,left),aMin=interval('.66');
const kLow=add(interval('.025'),mul(interval('2.997'),expNegative(square(div(interval('.146'),interval('.2225'))))));
requireBound(kLow[0]>interval('1.96')[1],'curvature on cutoff interval');
requireBound(mul(rootA,sub(1,div(right,Tmin)))[0]>aMin[1],'concavity to common positive section');
const k=interval('1.96'), W=interval(11), b=div(1,aMin),br=div(1,rootA),I=div(right,square(aMin));
const pi=range(interval('3.14159'),interval('3.14160'));
const F=mul(div(square(H),mul(2,k)),add(div(mul(2,pi),ell),b));
const sqrt2=radical(interval(2),2n);
const mode=n=>div(add(div(F,sqrt2),div(add(add(b,br),mul(I,add(n*n,W))),pi)),rootA);
const mean=div(add(F,div(add(add(b,br),mul(I,W)),2)),rootA);
const G2=div(square(pi),radical(interval(720),2n)),G1=interval('.317');
const smoothOutput=div(add(mul(F,G2),div(add(mul(add(add(b,br),mul(I,W)),G1),mul(2,I)),2)),rootA);
requireBound(mean[1]<328n*S && mode(2)[1]<232n*S && mode(4)[1]<236n*S && smoothOutput[1]<121n*S,"full weak transfer");
console.log(JSON.stringify(Object.fromEntries(Object.entries({kLow,F,mean,cos2:mode(2),cos4:mode(4),green:smoothOutput,I}).map(([name,row])=>[name,row.map(String)]))));