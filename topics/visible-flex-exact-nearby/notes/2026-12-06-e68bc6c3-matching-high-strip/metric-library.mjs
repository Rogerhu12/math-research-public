import vm from "node:vm";
import {fixed,profileFour} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {read,requireSHA256} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const coef=["3.5137696354885","-.0081948516837",".0000397489789","-.0000001853009"].map(fixed.interval),eps=fixed.interval(".0000000015");
const {interval,add,sub,mul}=fixed,base=read("../../results/R395-positive-cap-budget.mjs");
const original=read("../2026-12-05-a95a6ced-positive-cap/validate.cjs");
requireSHA256(original,"86b25e04dfc4ce0017eb329df982b905048215da91728ac9b6ff08c85c4e5914");
export function library(s,terminal=1800){
 const S=interval(String(s)),m=coef.reduceRight((a,b)=>add(b,mul(S,a)),interval(0)),A=[sub(m,eps)[0],add(m,eps)[1]];
 const fn=y=>{const [b,j]=profileFour(y,interval(1),S);return b.map((v,l)=>add(v,mul(A,j[l])));};
 let root=original.slice(original.indexOf("const {S,interval"),original.indexOf("const raw=fs.readFileSync"))
  .replace(/function metricProfile\(y\)\{[^\n]*\}/,"function metricProfile(y){return current(y).slice(0,3);}")
  .replace(/function rawThird\(y\)\{[\s\S]*?\n\}\nfunction metricLocal/,"function rawThird(y){return current(y)[3];}\nfunction metricLocal").replaceAll("30200",String(terminal));
 return Function("vm","metricSource","current",root+"return {buildTable,metricLocal,fi,buildTrig};")(vm,base,fn);
}

