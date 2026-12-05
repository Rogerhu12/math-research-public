import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {fileURLToPath} from "node:url";
import {execFileSync} from "node:child_process";
const here=path.dirname(fileURLToPath(import.meta.url)),out=path.resolve(process.argv[2]);
const mode=process.argv[3]||"design";
const blob=(x)=>crypto.createHash("sha1").update("blob "+Buffer.byteLength(x)+"\0").update(x).digest("hex");
const sha256=x=>crypto.createHash("sha256").update(x).digest("hex");
function read(file,expected){
 const data=fs.readFileSync(path.join(here,file),"utf8");
 if(blob(data)!==expected)throw Error("Unexpected source "+file);
 return data;
}
const original=(name,hash)=>read("../2026-12-05-a95a6ced-root-moment/"+name,hash);
const write=(name,s)=>fs.writeFileSync(path.join(out,name),s);
const old=read("../../results/R395-positive-cap-budget.mjs","0edd08b166f11c1ee3f9fd46330f34ccd1aa4d5f");
const arith=read("../2026-12-05-a95a6ced-positive-cap/validate.cjs","0693c40ae8b84025ee63dbe15be4c2859f9a0cb3");
const core=read("../2026-12-05-a95a6ced-physical-mixed-potential.mjs","2ce8999a5b7a13f7b01a513970482c558ccf55f5");
const design=original("gauss-design.mjs","2829d234d917ff2b5672e91f4e971c52e1000554");
const donor=read("../2026-12-05-a95a6ced-exact-384-mixed-cap-input.json","3b75d82c71b012eb0ee3f8f76e49a0098efd6f4c");
const target=JSON.parse(donor);
if(target.denominator!==2**52||target.mixedNumerators.length!==384)throw Error("Physical Fourier normalization");
const rootHash="0cd4569d6865b087ec27ee4441cc4c0e7c8da14713a056479713e9b2225f3baa";
const annulusHash="0d6e284fbf5efe32ea95d7411729f5176dbf0fa642a7d11cfa3b94c3a63fd43e";
fs.mkdirSync(out,{recursive:true});
const run=(file,args)=>execFileSync(process.execPath,["--max-old-space-size=1500",file,...args],{stdio:"inherit",cwd:out});
if(mode==="prepare"||mode==="design"){
 write("metric.mjs",old.slice(0,old.indexOf("function report("))+"function report(){}\n");
 write("libmodified.cjs",arith.slice(arith.indexOf("const {S,interval"),arith.indexOf("const raw=fs.readFileSync")));
 write("root1.cjs",original("root-validate.cjs","1ef577fb489afa5b89f532df5e44146e0db607e2"));
 write("annulus1.cjs",original("annulus-validate.cjs","cfc715efed69a80e8b30329edbe35cbb89769c2b"));
 write("physical-jets.mjs",original("physical-jets.mjs","a9fdaf29e9a755be2774fb28d0c96b26b2f14199"));
 write("radial-weight.mjs",original("radial-weight.mjs","b5ef769f1affebcfdef5dc3603cecab6db785450"));
 write("design.mjs",'import fs from "node:fs";\n'+core.slice(core.indexOf("function smoothStep"),core.indexOf("// mixedSine")).replace("export function sampleR395Metric","function sampleR395Metric")+design.slice(design.indexOf("function highCap")));
 write("R399.mjs",read("../../results/R399-physical-mixed-disk-check.mjs","95935cca7d4efc0bc2bb9e63795252d2693b2367"));
 write("signed384.json",donor);
 write("parameters.json",JSON.stringify({mixedNumerators:target.mixedNumerators,m:416,N:1300,iter:38,omega:.65,stretch:.035,maxSaved:417}));
 const patch=read("metric-and-collars.patch","c249ef98fc7ad9cf1aa845e37e741e18ee65a9de");
 execFileSync("patch",["--batch","--no-backup-if-mismatch","--fuzz=0","-p0"],{cwd:out,input:patch,stdio:["pipe","inherit","inherit"]});
 if(mode==="design"){
   run("design.mjs",["parameters.json","field.json"]);
   run("physical-jets.mjs",["field.json","root.json","inner.json"]);
   run("radial-weight.mjs",["inner.json","annulus.json"]);
 }
}
if(mode==="prepare")process.exit(0);
if(mode==="amplitude"){
 const metric=fs.readFileSync(path.join(out,"metric.mjs"),"utf8");
 const code=metric.slice(0,metric.indexOf("function report("))+
"const ic=sub(rational(2,3),rational('993993685275221','10000000000000000000')),am=[interval('3.423640952'),interval('3.423640961')],states=am.map(()=>rootMetric(ic));const N=20000,h=rational(1,N),h2=div(square(h),2),h3=div(mul(square(h),h),6);\nfor(let i=0;i<21200;i++){const y=rational(i,N),y1=range(y,rational(i+1,N)),all=profile(y1),left=profile(y);for(let j=0;j<2;j++){const[a,v]=states[j],[K,Kp,Kpp]=all(am[j]),[k,kp]=left(am[j]),aw=add(a,mul(h,range(-2,2))),vw=add(v,mul(h,range(-8,8)));\n requireBound(absMax(vw)<2n*S&&absMax(mul(K,aw))<8n*S,'cell');\n const d3=neg(add(mul(Kp,aw),mul(K,vw))),d4=neg(add(add(mul(Kpp,aw),mul(2,mul(Kp,vw))),neg(mul(square(K),aw))));\n states[j]=[add(add(a,mul(h,v)),add(neg(mul(h2,mul(k,a))),mul(h3,d3))),add(sub(v,mul(h,mul(k,a))),add(neg(mul(h2,add(mul(kp,a),mul(k,v)))),mul(h3,d4)))];}}\nconst E=states.map(([a,v])=>add(square(v),mul(floorK,square(a))));console.log(JSON.stringify(E.map(e=>e.map(String))));requireBound(E[0][1]<S&&E[1][0]>S,'amplitude cross');";
 Function(code)();
 process.exit(0);
}
for(const [file,want] of [["root.json",rootHash],["annulus.json",annulusHash]]){
 const got=sha256(fs.readFileSync(path.join(out,file)));console.log(file,got);
 if(got!==want)throw Error("Selected bytes differ for "+file+" on "+process.version);
}
if(mode==="root")run("root1.cjs",["root.json","annulus.json"]);
else if(mode==="polar")run("annulus1.cjs",["annulus.json","polar"]);
else if(mode==="shard")run("annulus1.cjs",["annulus.json","shard",process.argv[4],process.argv[5]]);
else if(mode!=="design")throw Error("Expected prepare, design, amplitude, root, polar, or shard");
