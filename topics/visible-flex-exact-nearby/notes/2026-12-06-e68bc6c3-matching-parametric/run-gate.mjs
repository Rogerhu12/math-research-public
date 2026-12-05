import fs from "node:fs";
import path from "node:path";
import {fileURLToPath} from "node:url";
import {spawnSync} from "node:child_process";
const dir=process.argv[2];
if(!dir)throw Error("run-gate.mjs WORK-DIRECTORY");
const kernel=fileURLToPath(new URL("./annulus.mjs",import.meta.url));
for(let j=93;j<922;j+=8){
 const end=Math.min(922,j+8),file=path.join(dir,"gate-piece-"+j+"-"+end+".jsonl");
 const ids=Array.from({length:end-j},(_,i)=>j+i);
 if(fs.existsSync(file)){
  const rows=fs.readFileSync(file,"utf8").trim().split("\n").map(s=>JSON.parse(s));
  if(!ids.every(v=>rows.some(r=>r.j===v)))throw Error("incomplete shard "+file);
  continue;
 }
 const args=[kernel,path.join(dir,"translated-annulus.json.gz"),path.join(dir,"trans-geometry.json"),ids.join(","),"1"];
 const result=spawnSync(process.execPath,args,{encoding:"utf8"});
 if(result.status!==0)throw Error(result.stderr||String(result.error));
 const rows=result.stdout.trim().split("\n").map(s=>JSON.parse(s));
 if(!ids.every(v=>rows.some(r=>r.j===v)))throw Error("incomplete fresh shard "+file);
 fs.writeFileSync(file+".new",result.stdout);
 fs.renameSync(file+".new",file);
}
