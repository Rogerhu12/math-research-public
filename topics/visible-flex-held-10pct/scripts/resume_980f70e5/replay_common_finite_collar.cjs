"use strict";
/* Rebuild the physical finite annulus and certify all material angles from its actual words. */
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const {install,canonical}=require("./joint_cap_extended_dirichlet.cjs");
const {collect}=require("./common_finite_collar_build.cjs");
const {bound,geometry,directPoint,Q,q}=require("./common_finite_collar_verify.cjs");
const digest=b=>crypto.createHash("sha256").update(b).digest("hex"),sha=p=>digest(fs.readFileSync(p)),read=p=>JSON.parse(fs.readFileSync(p));
const BASE="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7",G="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5",RIM="988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278";
function run(base,geo,cap,dest){
 const c=read(cap),g=read(geo),shared=path.resolve(path.dirname(cap),c.shared_definition.file);
 if(sha(base)!==BASE||c.base_raw!==BASE||sha(geo)!==G||sha(shared)!==c.shared_definition.sha256||c.complete_cartesian_words_sha256!==RIM)throw Error("Unexpected physical inputs");
 const raw=install(read(base),c,read(shared));if(digest(JSON.stringify(canonical(raw))+"\n")!==RIM)throw Error("Different material rim");
 const F=collect(raw,g,{width:.00045,modes:224,nodes:1024,step:.000035,orders:256});if(F.knots.length!==91||F.knots[0]!==.2566||F.knots.at(-1)!==Number.parseFloat(.295))throw Error("Incorrect complete collar domain");
 fs.mkdirSync(dest,{recursive:true});const write=(name,obj)=>fs.writeFileSync(path.join(dest,name),JSON.stringify(obj)+"\n");
 write("raw.json",raw);write("collar.json",F);const cells=[],shape=[],best={};let worst=q(0),where=0;
 for(let i=0;i+1<F.knots.length;i++){
    const g0=bound(F,i,raw,g),s=geometry(raw,F,i),z=new Q(...g0.rational.split("/"));cells.push(g0.rational);shape.push(s);
    if(z.cmp(worst)>0){worst=z;where=i;}
    for(const [key,word]of Object.entries(s)){const a=new Q(...word.split("/"));if(!best[key]||(["K","radius","eta"].includes(key)?a.cmp(best[key])>0:a.cmp(best[key])<0))best[key]=a;}
    if([0,28,48,89].includes(i))directPoint(F,i,q(2,7));
 }
 if(worst.cmp(q(1,10n**11n))>=0||best.K.cmp(q(1))>=0||best.eta.cmp(q(1,100))>=0||best.det.cmp(q(1,4))<=0||best.nz.cmp(q(99,100))<=0)throw Error("Newly reconstructed field failed the metric or geometry test");
 write("cells.json",{gram:cells,shape});const small={canonical_curve:RIM,unmarked_metric:g.metric,marked_metric:c.marked_metric,raw_input:BASE,metric_input:G,controls:sha(cap),shared_words:sha(shared),sources:Object.fromEntries(["common_cap_cartesian_cauchy.cjs","common_finite_collar_build.cjs","common_finite_collar_verify.cjs","replay_common_finite_collar.cjs"].map(n=>[n,sha(path.join(__dirname,n))])),field:sha(path.join(dest,"collar.json")),raw:sha(path.join(dest,"raw.json")),cells:sha(path.join(dest,"cells.json")),worst:where,gram:worst.toString(),geometry:Object.fromEntries(Object.entries(best).map(([k,v])=>[k,v.toString()])),display:{gram:worst.num(),geometry:Object.fromEntries(Object.entries(best).map(([k,v])=>[k,v.num()]))},scope:"The field is the finite Cartesian Hermite collar on its exact physical material domain. Its two endpoints are the actual finite Fourier jets."};
 write("receipt.json",small);console.log(JSON.stringify(small.display));
}
if(require.main===module){if(process.argv.length!==6)throw Error("Expected original raw, metric controls, cap controls, and output directory");run(...process.argv.slice(2));}
module.exports={run};
