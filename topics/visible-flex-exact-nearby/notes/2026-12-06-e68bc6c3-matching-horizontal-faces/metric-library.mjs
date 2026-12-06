import vm from "node:vm";
import {fixed,profileFour} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {read,requireSHA256} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const t=Number(process.env.R422_FREQUENCY);
if(![0,1].includes(t))throw Error("fixed horizontal frequency");
const {interval,add,sub,mul}=fixed,I=interval;
const A=[["2.9944369910720","-.0073291402461",".0000394341575","-.0000001378014"],["3.5137696354885","-.0081948516837",".0000397489789","-.0000001853009"]][t].map(I);
const eps=I(".000000005"),base=read("../../results/R395-positive-cap-budget.mjs");
const original=read("../2026-12-05-a95a6ced-positive-cap/validate.cjs");
requireSHA256(original,"86b25e04dfc4ce0017eb329df982b905048215da91728ac9b6ff08c85c4e5914");
export function library(s,terminal=1800){
 if(!(s>=-1&&s<=1))throw Error("material outside shooting tube");
 const x=interval(String(s)),m=A.reduceRight((a,b)=>add(b,mul(x,a)),interval(0)),amp=[sub(m,eps)[0],add(m,eps)[1]];
 const fn=y=>{const [b,j]=profileFour(y,I(t),x);return b.map((v,l)=>add(v,mul(amp,j[l])));};
 let root=original.slice(original.indexOf("const {S,interval"),original.indexOf("const raw=fs.readFileSync"))
  .replace(/function metricProfile\(y\)\{[^\n]*\}/,"function metricProfile(y){return current(y).slice(0,3);}")
  .replace(/function rawThird\(y\)\{[\s\S]*?\n\}\nfunction metricLocal/,"function rawThird(y){return current(y)[3];}\nfunction metricLocal").replaceAll("30200",String(terminal));
 return Function("vm","metricSource","current",root+"return {buildTable,metricLocal,fi,buildTrig};")(vm,base,fn);
}

