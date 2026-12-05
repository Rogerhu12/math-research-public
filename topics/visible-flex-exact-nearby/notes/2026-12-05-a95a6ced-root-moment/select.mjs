import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import crypto from "node:crypto";
import {fileURLToPath} from "node:url";
import {execFileSync} from "node:child_process";
const dir=path.dirname(fileURLToPath(import.meta.url));
const out=path.resolve(process.argv[2]);
fs.mkdirSync(out,{recursive:true});
const work=fs.mkdtempSync(path.join(os.tmpdir(),"visible-flex-root-moment-"));
const hash=buffer=>crypto.createHash("sha256").update(buffer).digest("hex");
const source=fs.readFileSync(path.join(dir,"../2026-12-05-a95a6ced-exact-384-mixed-cap-input.json"));
const gitHash=crypto.createHash("sha1").update("blob "+source.length+"\0").update(source).digest("hex");
if(gitHash!=="3b75d82c71b012eb0ee3f8f76e49a0098efd6f4c")throw Error("Unexpected physical negative input");
const d=JSON.parse(source),input=path.join(work,"parameters.json"),field=path.join(work,"field.json"),inner=path.join(work,"interior-jets.json");
if(d.denominator!==2**52||d.mixedNumerators.length!==384)throw Error("Wrong angular normalization");
fs.writeFileSync(input,JSON.stringify({mixedNumerators:d.mixedNumerators.slice(0,256),m:320,N:1280,iter:36,omega:.65,stretch:.035,maxSaved:321}));
const run=(file,args)=>execFileSync(process.execPath,["--max-old-space-size=1250",path.join(dir,file),...args],{stdio:"inherit"});
try{
 run("gauss-design.mjs",[input,field]);
 run("physical-jets.mjs",[field,path.join(out,"root.json"),inner]);
 run("radial-weight.mjs",[inner,path.join(out,"annulus.json")]);
 for(const [name,want] of [["root.json","d585f000581b03751713e801d7dda2c1633673fbb71db961d652f94de6ae41cd"],["annulus.json","d7c448a44e45186a8ecc1b99a09d57225d86ed51c00543cd6fde8e2650c89cf7"]]){
   const got=hash(fs.readFileSync(path.join(out,name)));console.log(name,got);if(got!==want)throw Error("Selected bytes differ: "+name);
 }
}finally{fs.rmSync(work,{recursive:true,force:true});}
