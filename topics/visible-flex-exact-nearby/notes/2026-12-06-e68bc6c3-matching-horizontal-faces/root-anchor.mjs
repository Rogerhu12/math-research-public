import {original,run} from "../2026-12-06-e68bc6c3-matching-high-strip/reference.mjs";
import {fourth,epsilon,slope} from "./pressure.mjs";
const [sArg,tArg,dir]=process.argv.slice(2),s=Number(sArg),t=Number(tArg);
if(s < -1 || s > 1 || !Number.isInteger(s*128) || ![0,1].includes(t) || !dir)throw Error("side, dyadic frequency, output");
const sel=original("../2026-12-06-e68bc6c3-matching-pulse-center/select.mjs","1df9db4b1ddd80d192e5319e43365092a584d1996b48585002de17008e27ff1c");
const accurate=fourth||process.env.R422_WING==="1";
const rootSize=accurate?sel:sel.replace("input,288,540,57,0,6,.34,.035,289","input,208,330,49,0,6,.34,.035,209");
const code=rootSize.replace("return d<.022?12:d<.032?4:1;","return y<.09?12:d<.022?12:d<.032?4:1;").replace("(.000066-.0006*geom.y)","("+epsilon+"-"+slope+"*geom.y)");
process.argv.splice(2,process.argv.length-2,"root",dir,String(t),String(s));await run(code);
