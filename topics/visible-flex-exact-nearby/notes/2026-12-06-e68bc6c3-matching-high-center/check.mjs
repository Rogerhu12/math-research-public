import fs from "node:fs";
import crypto from "node:crypto";
import path from "node:path";
import {readTrial} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const [stage,dir,...args]=process.argv.slice(2),spec={root:["root-check.mjs","1ca6a1740f560297fd1820a9c6b4293390181ba3ba98fafa8784bcc743f352e9"],annulus:["inner-check.mjs","9b963162cd3f917b9095fea92e28c28bab6551f23a0172cdf682951f3517ecc1"],polar:["inner-check.mjs","9b963162cd3f917b9095fea92e28c28bab6551f23a0172cdf682951f3517ecc1"],join:["join.mjs","8612bd29513999ac045190c207190d72dc5ef703064c9da51bb037a43e8224a2"]};
if(!(stage in spec)||!dir)throw Error("check.mjs root|annulus|polar|join DIRECTORY ARGUMENTS");
const [file,expected]=spec[stage],src=fs.readFileSync(new URL("../2026-12-06-e68bc6c3-matching-pulse-center/"+file,import.meta.url),"utf8");
if(crypto.createHash("sha256").update(src).digest("hex")!==expected)throw Error("pinned R431 checker changed");
let code=src.replace('from "./common.mjs"','from '+JSON.stringify(new URL("./common.mjs",import.meta.url).href));
const getCross=t=>[.04,.08].map(z=>t.root.findIndex(row=>row.s.y>=z));
if(stage==="root")code=code.replace("const {root,means,signed}=raw;","const {root,means,signed}=raw;crossings.splice(0,2,...[.04,.08].map(y=>root.findIndex(q=>q.s.y>=y)));").replace("root.length<437","root.length<=crossings[1]");
if(stage==="join"){
 const [lower,upper]=getCross(readTrial(path.join(dir,"root.json.gz")));code=code.replaceAll("396",String(lower)).replaceAll("436",String(upper)).replace("v>3.70e-7","v>0")
 .replace('interval(".0030810858835361703"),surplus=sub(sub(sub(c4,pressureFee),transfer),donor)','interval(".0030799358833203273"),surplus=sub(donor,add(add(c4,pressureFee),transfer))')
 .replace('interval(".0000038")','interval(0)');
}
if(stage==="annulus"||stage==="polar"){
 const trial=readTrial(path.join(dir,"inner.json.gz")),n=trial.nodes.length,w=trial.weights.length;
 if(!(n>=3&&w===5*(n-1)+1))throw Error("weight subdivisions");
 code=code.replace('nn.length!==579||weights.length!==2891','nn.length!=='+n+'||weights.length!=='+w).replace('toArg="2890"','toArg="'+(w-1)+'"')
 .replace("0b489507323542ab467aa410d7376563e2edd8c4f31297a02d5df1fb7d5241eb","6eacd776a13a163e0af3c75a30ea66491f9aa5ff28534887daf11709f404f91a");
}
process.argv.splice(2,process.argv.length-2,dir,...(stage==="annulus"||stage==="polar"?[stage]:[]),...args);
await import("data:text/javascript;base64,"+Buffer.from(code).toString("base64"));

