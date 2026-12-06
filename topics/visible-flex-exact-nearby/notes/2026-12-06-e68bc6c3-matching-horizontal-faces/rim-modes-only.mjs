import fs from "node:fs";
import crypto from "node:crypto";
import {corrections} from "../2026-12-06-e68bc6c3-matching-pulse-boundary-proxy.mjs";

const [face,material]=process.argv.slice(2).map(Number);
if(!((face===0&&[-.125,0,.125].includes(material))||(face===1&&[-.0625,-.03125,0].includes(material))))throw Error("use the R445 or R458 parameter knots");
if(process.versions.node!=="24.22.3")throw Error("use the selected Node 24.22.3");
const here=new URL(".",import.meta.url);
const read=k=>fs.readFileSync(new URL(k,here),"utf8");
const sha=x=>crypto.createHash("sha256").update(x).digest("hex");
function pin(x,expected){if(sha(x)!==expected)throw Error("changed source "+sha(x));}
const center=read("../2026-12-06-e68bc6c3-matching-pulse-center/select.mjs");
pin(center,"1df9db4b1ddd80d192e5319e43365092a584d1996b48585002de17008e27ff1c");
const common=read("../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs");
pin(common,"282f1340bb42555cdd9797dffcc4273f6d8fa885e761d4b92dc308b6b37cb31d");
const inputFile=read("../2026-12-05-a95a6ced-exact-384-mixed-cap-input.json");
const dn=JSON.parse(inputFile);
if(dn.denominator!==2**52||dn.mixedNumerators.length!==384||corrections[192].length!==192)throw Error("frozen finite input");
const input=corrections[192].map((d,i)=>(dn.mixedNumerators[i]+d)*2**-52);
pin(inputFile,"08c787f9be9250848e0e8878661964a0958759f44903652f7d11f6df3d1fe556");
pin(read("../2026-12-06-e68bc6c3-matching-pulse-boundary-proxy.mjs"),"48a440ce2b0a35fd083ac2f1f4cda80548f92fbe2152bda70f6d4d41d697387a");
const t=face,s=material,par={om:5.3+.8*t,c:.0196+.0377*t+.005*s,k:2};
let section=center.slice(center.indexOf("function solver(kind)"),center.indexOf("function jets(field)"));
if(face===1){
 const high=read("../2026-12-06-e68bc6c3-matching-high-strip/select-narrow.mjs");
 pin(high,"d0c4100b585dbf759f626cdeedc55c1838a33c52a2c8482ec2c64af73a943b3a");
 if(!high.includes("return y<.09?12:d<.022?12:d<.032?4:1;"))throw Error("R458 grid rule");
 section=section.replace("return d<.022?12:d<.032?4:1;","return y<.09?12:d<.022?12:d<.032?4:1;");
}
if(!section.includes('gauss.replace')||!common.includes('donor.mixedNumerators[i] + d'))throw Error("source extraction");
const highCap=Function("par","read","requireSHA256",section+";return solver('root');")(par,read,pin);
const field=highCap(input,288,540,57,0,6,.34,.035,0);
const P=field.V.map((c,j)=>field.sam0.a*(j?c:c+field.sam0.d0));
if(P.length!==289||field.err.length!==57||field.sam0.y!==0)throw Error("incomplete selector");
console.log(JSON.stringify({face,material,baseRadius:field.sam0.a,rim:P.slice(0,17),allRimPressureSHA256:sha(JSON.stringify(P)),inputSHA256:sha(inputFile),commonSHA256:sha(common),node:process.versions.node}));
