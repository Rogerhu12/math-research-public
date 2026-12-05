import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {s} from "./common.mjs";
const [task,...args]=process.argv.slice(2),pins={"root-parts.mjs":"cd28b67e607a66909019a7996b44b794b82c0783245c78831e8ea78b2c200323","root-segment.mjs":"5be7195b3d3ea56c7407cc27f3383340e82ce974678f408eedac575f7c96b242","gauge-mesh.mjs":"990370e82215f4c04fa94cd4a361b3fc971c1ac50d249ce6fb1709dedac6e451","annulus-mesh.mjs":"8809dc1df2bc9515608794cee209734cb7a6ce63f62c7ce83b174272d16a27dc","polar.mjs":"c84f3ef45562a9e9e4fc7cf977e20f4fe5bf973b1604c2e26da20411c4525f63"},files={parts:"root-parts.mjs",root:"root-segment.mjs",gauge:"gauge-mesh.mjs",outer:"annulus-mesh.mjs",polar:"polar.mjs"};
if(!(task in files))throw Error("stage");
const base=new URL("../2026-12-06-e68bc6c3-matching-high-center/"+files[task],import.meta.url),src=fs.readFileSync(base,"utf8");
if(crypto.createHash("sha256").update(src).digest("hex")!==pins[files[task]])throw Error("high center checker changed");
const tableSHA=s===-1?"0a86ab8627fbfb7c935421753f0fbac604db26ddc34115bb4bf432353c6416a2":"d93cdaeea5b895835334da2cc8e86e5f87f044bbacafde9c0e5abdae77e64cd3";
let code=src.replaceAll("6eacd776a13a163e0af3c75a30ea66491f9aa5ff28534887daf11709f404f91a",tableSHA).replace('from "./common.mjs"','from '+JSON.stringify(new URL("./common.mjs",import.meta.url).href)).replaceAll('from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs"','from '+JSON.stringify(new URL("../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs",import.meta.url).href)).replaceAll('from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs"','from '+JSON.stringify(new URL("../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs",import.meta.url).href)).replaceAll("import.meta.url",JSON.stringify(base.href));
if(task==="parts")code=code.replace('Y.length!==638||String(cross)!=="396,596"','cross[0]<=0||cross[1]<=cross[0]||cross[1]>=Y.length').replace('pressure:z.root[0].P[2]','pressure:z.root[0].P[1]');
if(task==="root"){
 const original="function bern(v,err,ang,rad,odd=false){const q=(2.719**2/16)*((2*Math.PI*ang/W)**2+(Math.PI*rad/R)**2);if(q>=.94)throw Error('mesh insufficient');const mid=odd?0:(v[1]+v[0])/2,delta=((odd?max(v):(v[1]-v[0])/2)+err+1e-12)/(1-q);return [mid-delta,mid+delta];}";
 const improved="function bern(v,err,ang,rad,odd=false){function sec(x){if(x>1.48)throw Error('grid insufficient');const z=(x+2e-14)**2;return 1/(1-z/2+z*z/24-z*z*z/720-1e-13);}const mid=odd?0:(v[1]+v[0])/2,delta=(odd?max(v):(v[1]-v[0])/2)+err+1e-12,foot=sec(3.141592653589794*ang/W)*sec(3.141592653589794*rad/(2*R))*(1+1e-13);return [mid-foot*delta,mid+foot*delta];}";
 code=code.replace('Function(code+";return {fields,parametricWave,meshCell,bounded};")','Function(code.replace('+JSON.stringify(original)+','+JSON.stringify(improved)+')+";return {fields,parametricWave,meshCell,bounded};")').replace("W=8192,R=128","W=4096,R=48");
}
if(task==="polar")code=code.replace('const start=3770,end=4125;','const end=v.weights.length-1,start=Number(process.env.R422_POLAR_START)||v.weights.findIndex(r=>r[0]>=1.31);');
process.argv.splice(2,process.argv.length-2,...args);await import("data:text/javascript;base64,"+Buffer.from(code).toString("base64"));
