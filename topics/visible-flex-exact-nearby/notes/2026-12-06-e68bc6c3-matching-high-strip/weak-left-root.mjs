import fs from "node:fs";
import path from "node:path";
import {readTrial,makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
import {library} from "./metric-library.mjs";
import {rootProjected} from "../2026-12-06-e68bc6c3-matching-weak-first/weak-root.mjs";
const [dir,geo]=process.argv.slice(2),G=JSON.parse(fs.readFileSync(geo)),tab=G.tables[0].map(t=>t.map(w=>w.map(BigInt))),M=library(-.0625,1800),L={...makeLibrary(),metricLocal:M.metricLocal},rows=[];
for(let i=0;i<400;i+=10){const r=readTrial(path.join(dir,"m-"+i+".json.gz"));for(const z of r)if(rows.length<397)rows.push([z.s.y,z[1][0][1],z[1][1][1]]);}
const J=rootProjected(rows,L,tab,32);if(BigInt(J.W[1])>=L.S||BigInt(J.minimumA)<=L.interval("1.14")[1])throw Error("first moment root factors");console.log(JSON.stringify(J));
