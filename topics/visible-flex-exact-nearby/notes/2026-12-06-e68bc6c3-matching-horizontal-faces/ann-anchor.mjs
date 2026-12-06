import {original,run} from "../2026-12-06-e68bc6c3-matching-high-strip/reference.mjs";
import {fourth} from "./pressure.mjs";
const [sArg,tArg,dir]=process.argv.slice(2),s=Number(sArg),t=Number(tArg);
if(s < -1 || s > 1 || !Number.isInteger(s*128) || ![0,1].includes(t) || !dir)throw Error("side, dyadic frequency, output");
const sel=original("../2026-12-06-e68bc6c3-matching-pulse-center/select.mjs","1df9db4b1ddd80d192e5319e43365092a584d1996b48585002de17008e27ff1c");
const accurate=fourth||process.env.R422_WING==="1";
const code=accurate?sel:sel.replace("input,208,650,55,0,6,.38,.035,209","input,192,490,49,0,6,.38,.035,193");
process.argv.splice(2,process.argv.length-2,"inner",dir,String(t),String(s));await run(code);
