import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {readTrial,makeLibrary} from "./common.mjs";
const dir=process.argv[2],v=readTrial(path.join(dir,"inner.json.gz")),bytes=fs.readFileSync(path.join(dir,"metric-table.json"));
if(crypto.createHash("sha256").update(bytes).digest("hex")!=="6eacd776a13a163e0af3c75a30ea66491f9aa5ff28534887daf11709f404f91a")throw Error("high metric table");
const tab=JSON.parse(bytes).map(r=>r.map(w=>w.map(BigInt))),L=makeLibrary(),T=L.buildTrig(1024),lookup=y=>{let i=0,j=v.nodes.length-1;while(j-i>1){const m=(i+j)>>1;if(v.nodes[m].y<=y)i=m;else j=m;}return i;};
const start=3770,end=4125;if(v.weights.length<=end||v.weights[start][0]<1.3)throw Error("polar circles");
const out=L.polarCross(v,tab,T,lookup,new Map(),start,end);if(!(BigInt(out.upperGap[0])>0n&&BigInt(out.lowerGap[1])<0n))throw Error(JSON.stringify(out));
console.log(JSON.stringify({...out,from:v.weights[start][0],to:v.weights[end][0],k:v.k},null,2));

