import fs from "node:fs";
import path from "node:path";
import {readTrial,writeTrial} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const [dir,out]=process.argv.slice(2);if(!out)throw Error("root-parts.mjs FINE-DATA PARTS");
fs.mkdirSync(out,{recursive:true});const z=readTrial(path.join(dir,"root.json.gz")),Y=z.root.map(r=>r.s.y),cross=[.04,.08].map(y=>Y.findIndex(x=>x>=y));
if(Y.length!==638||String(cross)!=="396,596")throw Error("fine root grid");
fs.writeFileSync(path.join(out,"root-grid.json"),JSON.stringify({cross,pressure:z.root[0].P[2],Y}));
for(let i=0;i<=cross[1];i+=12){const rows=[];
 for(let j=i;j<=Math.min(i+11,cross[1]);j++)rows.push({s:z.root[j].s,P:z.root[j].P,Py:z.root[j].Py,m:z.means[j],"-1":z.signed[-1][j],"1":z.signed[1][j]});
 writeTrial(path.join(out,"root-"+i+".gz"),rows);}

