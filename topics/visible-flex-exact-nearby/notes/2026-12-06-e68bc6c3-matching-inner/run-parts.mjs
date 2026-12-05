import fs from "node:fs";
import path from "node:path";
import {spawnSync} from "node:child_process";
import {gzipSync,gunzipSync} from "node:zlib";
import {fileURLToPath} from "node:url";
const [trial,atlas,out,firstArg="1200",endArg="4119"]=process.argv.slice(2),first=Number(firstArg),end=Number(endArg);
if(!out||!Number.isInteger(first)||!Number.isInteger(end)||first<0||end<=first)throw Error("run-parts.mjs TRIAL ATLAS OUTPUT FIRST END");
fs.mkdirSync(out,{recursive:true});
function check(rows,l,r){const z=new Set(rows.map(q=>q.j));for(let j=l;j<r;j++)if(!z.has(j))throw Error("missing "+j);}
const kernel=fileURLToPath(new URL("./check.mjs",import.meta.url));
for(let r=end;r>first;r-=128){const l=Math.max(first,r-128),p=path.join(out,"part-"+l+"-"+r+".jsonl.gz");
 if(fs.existsSync(p)){check(gunzipSync(fs.readFileSync(p)).toString().trim().split("\n").map(s=>JSON.parse(s)),l,r);continue;}
 let rows=[];for(let j=l;j<r;j+=8){const m=Math.min(j+8,r),ids=Array.from({length:m-j},(_,i)=>i+j).join(",");
 const q=spawnSync(process.execPath,[kernel,trial,atlas,ids,"0"],{encoding:"utf8"});if(q.status!==0)throw Error(q.stderr||String(q.error));
 const v=q.stdout.trim().split("\n").map(s=>JSON.parse(s));check(v,j,m);rows.push(...v);}
 rows.sort((a,b)=>a.y0-b.y0);fs.writeFileSync(p+".new",gzipSync(rows.map(v=>JSON.stringify(v)).join("\n")+"\n"));fs.renameSync(p+".new",p);
}
