import fs from "node:fs";
import crypto from "node:crypto";
import {spawnSync} from "node:child_process";
const direct=new URL("../2026-12-06-e68bc6c3-matching-low-face-amplitude.mjs",import.meta.url);
const raw=fs.readFileSync(direct,"utf8");
const want="1797f34e66876236edb671c329e76d6c1604d35d2131becaf613afd5954eb28d";
if(crypto.createHash("sha256").update(raw).digest("hex")!==want)throw Error("cubic checker source changed");
const input=raw.replace("isFace?3000:12000","12000");
if(input===raw)throw Error("missing endpoint integration selector");
const rows=[];
for(let j=0;j<16;j++){
 const m=String(-(2*j+1)/512),h=String(1/512);
 const r=spawnSync(process.execPath,["--input-type=module","-","face","1",m,h,"0.0000000015","3000"],{cwd:new URL(".",direct),encoding:"utf8",input});
 if(r.status!==0)throw Error(r.stderr||String(r.error));
 rows.push(JSON.parse(r.stdout));
}
const clearance=(q,side)=>side===0?1-q.end[0][1]-q.error[1]:q.end[1][0]-1-q.error[1];
console.log(JSON.stringify({cells:rows.length,maxEnergyVariation:Math.max(...rows.map(q=>q.error[1])),lowerClearance:Math.min(...rows.map(q=>clearance(q,0))),upperClearance:Math.min(...rows.map(q=>clearance(q,1)))}));
