import vm from "node:vm";
import {fixed,profileFour} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {read,requireSHA256} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const candidates=[[["3.0018057032771","0.0670363922257","-0.0002729005144","0.0000029770246"],["3.0685721720130","0.0664994992061","-0.0002639734067","0.0000027695191"],["3.1348104673315","0.0659798397591","-0.0002556683811","0.0000025788676"],["3.2005372175771","0.0654762200787","-0.0002479349302","0.0000024032380"],["3.2657679059636","0.0649875419031","-0.0002407280350","0.0000022410285"],["3.3305169608602","0.0645127922257","-0.0002340074771","0.0000020908379"],["3.3947978364466","0.0640510342918","-0.0002277372356","0.0000019514383"],["3.4586230849412","0.0636013997231","-0.0002218849700","0.0000018217578"]],[["2.9871471471821","0.0668073948385","-0.0002710099687","0.0000029357780"],["3.0536864678299","0.0662741592685","-0.0002622065609","0.0000027291551"],["3.1197011496926","0.0657579125009","-0.0002540225957","0.0000025392225"],["3.1852075788202","0.0652574655216","-0.0002464080551","0.0000023641830"],["3.2502210004697","0.0647717239867","-0.0002393183076","0.0000022024683"],["3.3147556086171","0.0642996781308","-0.0002327134199","0.0000020527048"],["3.3788246260329","0.0638403939556","-0.0002265575730","0.0000019136945"],["3.4424403761100","0.0633930055224","-0.0002208185397","0.0000017843903"]]];
const side=Number(process.env.R422_MATERIAL),eighth=Number(process.env.R422_EIGHTH);
if(![-1,1].includes(side)||!Number.isInteger(eighth)||eighth<0||eighth>7)throw Error("R422_MATERIAL and R422_EIGHTH required");
const coef=candidates[(side+1)/2][eighth].map(fixed.interval),eps=fixed.interval(".00000008");
const {interval,add,sub,mul}=fixed,base=read("../../results/R395-positive-cap-budget.mjs");
const original=read("../2026-12-05-a95a6ced-positive-cap/validate.cjs");
requireSHA256(original,"86b25e04dfc4ce0017eb329df982b905048215da91728ac9b6ff08c85c4e5914");
export function library(t,terminal=1800){
 if(!(t>=eighth/8&&t<=(eighth+1)/8))throw Error("frequency outside its shooting eighth");
 const T=interval(String(t)),x=sub(mul(8,T),eighth),m=coef.reduceRight((a,b)=>add(b,mul(x,a)),interval(0)),A=[sub(m,eps)[0],add(m,eps)[1]];
 const fn=y=>{const [b,j]=profileFour(y,T,interval(side));return b.map((v,l)=>add(v,mul(A,j[l])));};
 let root=original.slice(original.indexOf("const {S,interval"),original.indexOf("const raw=fs.readFileSync"))
  .replace(/function metricProfile\(y\)\{[^\n]*\}/,"function metricProfile(y){return current(y).slice(0,3);}")
  .replace(/function rawThird\(y\)\{[\s\S]*?\n\}\nfunction metricLocal/,"function rawThird(y){return current(y)[3];}\nfunction metricLocal").replaceAll("30200",String(terminal));
 return Function("vm","metricSource","current",root+"return {buildTable,metricLocal,fi,buildTrig};")(vm,base,fn);
}

