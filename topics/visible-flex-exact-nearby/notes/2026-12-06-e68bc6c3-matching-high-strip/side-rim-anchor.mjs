import {original,run} from "./reference.mjs";
import fs from "node:fs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const [sArg,tArg,tmp]=process.argv.slice(2),s=Number(sArg),idx=Number(tArg),t=idx/16;if(![-1,1].includes(s)||!Number.isInteger(idx)||idx<0||idx>16||!tmp)throw Error("side, dyadic index, temporary folder");
if(idx===8){const r=JSON.parse(fs.readFileSync(new URL("../2026-12-06-e68bc6c3-matching-first-faces/receipt.json",import.meta.url)));console.log(JSON.stringify({s,t,reference:"R451",moment:r[String(s)].join.pressureMoment}));}
else{
const donor="../2026-12-06-e68bc6c3-matching-pulse-center/select.mjs",s0=original(donor,"1df9db4b1ddd80d192e5319e43365092a584d1996b48585002de17008e27ff1c"),k=s0.indexOf('if(stage==="root"){');
if(k<0)throw Error("finite pressure selector");
const code=s0.slice(0,k).replace('return d<.022?12:d<.032?4:1;','return y<.09?12:d<.022?12:d<.032?4:1;')+
 'const field=solver("root")(input,208,330,49,0,6,.34,.035,209),z=jets(field).root[0],L=makeLibrary(),a=L.rootMetric(L.sub(L.rational(2,3),L.rational("993993685275221","10000000000000000000")))[0],moment=L.div(L.fi(z.P[1]),L.mul(2,a));console.log(JSON.stringify({s,t,coefficient:z.P[1],moment:moment.map(String)}));';
process.argv.splice(2,process.argv.length-2,"root",tmp,String(t),String(s));await run(code);}
