import fs from "node:fs";
import crypto from "node:crypto";
const donor=fs.readFileSync(new URL("../../results/R471-averaged-shape-scalars.mjs",import.meta.url),"utf8");
if(crypto.createHash("sha256").update(donor).digest("hex")!=="5115e932e9585b36a6686a6b8dd76ce01fe0784da41e8ec1c09f3d37eddefc1b")throw Error("unbound R471 arithmetic");
const a=donor.indexOf("function gcd("),b=donor.indexOf("function budgets(){");
if(a<0||b<=a)throw Error("no rational operations");
const report=Function(donor.slice(a,b)+ringPrices.toString()+"\nreturn ringPrices();")();
console.log(JSON.stringify(report));
function ringPrices(){
 const PI=q("3.14160"),pi=q("3.14159"),aMin=q(".752"),aEarly=q(".972"),H=q("7.27"),M=q("1.1796");
 function positiveUpper(predicate,max){let l=0n,r=BigInt(max),d=10n**7n;
  while(l+1n<r){const k=(l+r)/2n;if(predicate(frac(k,d)))r=k;else l=k;}
  const v=frac(r,d);check(predicate(v),"upper lattice point");return v;}
 const cosL=x=>sum(1,mul(-1,div(sq(x),2)),div(pow(x,4),24),mul(-1,div(pow(x,6),720)));
 const sinU=x=>sum(x,mul(-1,div(pow(x,3),6)),div(pow(x,5),120));
 const sinL=x=>sub(x,div(pow(x,3),6));
 const q2Max=add(sq(".7"),sq(div(".237",aMin)));
 check(lt(q2Max,sq(".770"))&&lt(q(1),mul(3,cosL(div(mul(".770",PI),2)))),"persistent latitude");
 check(lt(sq(add(".59",mul("1.31",".291"))),sub(1,mul(".025",sq("1.31")))),"latitude .59 is before .5");
 const Mhi=sum(div(".568","1.14"),div(".59",aEarly),div(".41",aMin));
 const gaps=[];let saving=q(0);
 for(let j=-14;j<12;j++){const l=div(j,20),r=j===11?q(".567"):div(j+1,20),v=lt(mul(-1,l),r)?r:mul(-1,l);
  const amin=j>=0?q("1.14"):j>=-11?aEarly:aMin;
  const u2=div(mul(add(sq(v),sq(div(".237",amin))),sq(PI)),16);
  const u=positiveUpper(z=>lt(u2,sq(z)),7000000);
  const cs=cosL(u),tan2=sq(div(sinU(u),cs)),ang=positiveUpper(z=>lt(tan2,sinL(z)),7500000);
  const gam=div(sum(1,div(mul(2,ang),pi),mul(v,div(sub(div(1,cs),1),u))),cs);
  const gamma=frac(BigInt(up(gam)),10n**12n);
  check(lt(gamma,"2.73"),"strict saving in this ring");
  const step=div(mul(sub(r,l),sub("2.73",gamma)),sq("1.31"));saving=add(saving,step);
  gaps.push(up(gamma));}
 const mean=sub("3.011345",div(saving,Mhi)),lead=div(prod(PI,H,mean),M);
 const cap=positiveUpper(v=>lt(div(mul("2.73","1.31"),aMin),sq(v)),24000000);
 const b=sum(".5",div(1,aMin)),D=sum(".5",div(3,aMin)),corr=div(mul(D,cap),mul(4,pi)),I=q(".918255");
 const gain=n=>div(sum(lead,corr,div(sum(mul(2,b),mul(n*n,I)),pi)),"1.14");
 check(lt(gain(2),43)&&lt(gain(4),46),"final circular rows");
 const delta=add(".000000090968",".00000001823609"),d=mul(51,delta);
 return {scale:"1e12",ringUpper:gaps,savedMassLower:down(saving),totalCurvatureUpper:up(Mhi),weightedMeanUpper:up(mean),
  n2GainUpper:up(gain(2)),n4GainUpper:up(gain(4)),fullInputPricesUpper:[up(mul(43,delta)),up(mul(46,delta))],
  previousLowFourthLower:down(add(".0000039461",d)),previousNegativeHighFourthLower:down(add(".0000031445036",d))};}
