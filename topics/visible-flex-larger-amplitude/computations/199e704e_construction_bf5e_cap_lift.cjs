"use strict";
// Rebuild the 626-cell positive starting graph from both physical Dirichlet
// changes throughout the annulus. All equation/height words stay original.
const fs=require("node:fs"),path=require("node:path"),cp=require("node:child_process"),zlib=require("node:zlib"),crypto=require("node:crypto");
const [scripts0,root0,frac]=process.argv.slice(2),scripts=path.resolve(scripts0),root=path.resolve(root0);
const get=n=>require(path.join(scripts,n)),read=p=>JSON.parse(fs.readFileSync(p)),hash=b=>crypto.createHash("sha256").update(b).digest("hex");
const write=(p,v)=>fs.writeFileSync(p,JSON.stringify(v)+"\n"),say=x=>console.log(JSON.stringify(x));
const label="cap-"+frac, oldDir=path.join(root,"failed",label),out=path.join(root,"recovery",label);
fs.mkdirSync(out,{recursive:true});
const direction=path.join(root,"direction",frac),rawPath=path.join(scripts,"parameters/keep-shared-cap/raw-100.json"),geo=path.join(scripts,"parameters/null-original-returns/keep/annulus-final.json"),ctrl=path.join(direction,"keep-shared-cap/joint-full72-axis-return-cap.json");
const baseDir=path.join(root,"original/full/cap"),baseSource=path.join(baseDir,"quintic.json");
const bytes=fs.existsSync(baseSource)?fs.readFileSync(baseSource):zlib.gunzipSync(fs.readFileSync(baseSource+".gz"));
if(hash(bytes)!=="47297f5f5c5a04616143ed35e617bf4c2ebf9f1998099cd7abe4f69381bf157a")throw Error("Different mother");
const old=JSON.parse(bytes),core=get("common_cap_quintic_trial.cjs"),data=core.load(rawPath,geo,ctrl);
const seed=read(path.join(oldDir,"seed.json")),failed=read(path.join(oldDir,"quintic.json"));
core.validate(seed,data.identity);core.validate(failed,data.identity);
const expected=frac==="1"?"789327883d4a093b92eb15011af8ac122c083e89d815febc8b399b8487c32cca":"fad2466ff16e4c1e46fbd626fea87d95619cc6d91f56bc6d79e2c0b4c1c023e8";
if(hash(fs.readFileSync(path.join(oldDir,"quintic.json")))!==expected)throw Error("Different failed field");
for(const n of ["height-edge.json","cartesian-edge-0.json","cartesian-edge-1.json","cartesian-edge-2.json","identity.json"])fs.copyFileSync(path.join(oldDir,n),path.join(out,n));
const nodes=seed.radial.map(([a,b])=>a/b),N=nodes.length-1,len=nodes[N]-nodes[0],nm=seed.jets[0][0].length,shift=old.base-seed.base;
const eq=get("joint_quintic_equation.cjs"),kernel=get("raw100_inward_height.cjs");
function lift(slope){
 let jet=old.jets.map(node=>node.map(row=>row.slice()));
 for(let k=0;k<nm;k++){
  const d0=seed.jets[0][0][k]-old.jets[0][0][k]-(k?0:shift),d1=seed.jets[N][0][k]-old.jets[N][0][k]-(k?0:shift);
  const s0=slope*len*((seed.inner[1][k]||0)-(old.inner[1][k]||0)),s1=slope*len*((seed.outer.radial[k]||0)-(old.outer.radial[k]||0));
  const a=3*(d1-d0)-2*s0-s1,b=2*(d0-d1)+s0+s1;
  for(let i=0;i<=N;i++){
   const t=(nodes[i]-nodes[0])/len;
   jet[i][0][k]+=(k?0:shift)+d0+t*(s0+t*(a+t*b));
   jet[i][1][k]+=(s0+t*(2*a+3*b*t))/len;
   jet[i][2][k]+=(2*a+6*b*t)/(len*len);
  }
  jet[0][0][k]=seed.jets[0][0][k];jet[N][0][k]=seed.jets[N][0][k];
 }
 return jet;
}
let best=null;
for(const slope of [1,0]){
 const v=eq.collocationTrial({rat:seed.radial,jets:lift(slope)},data.raw,data.geo,kernel,{angles:512,steps:1});
 const last=v.history.at(-1);
 say({stage:"lift_replay",curve:seed.canonical,slope,old:failed.collocation.history.at(-1),lift:v.history[0],last});
 if(last[1]>0&&(!best||last[0]<best.history.at(-1)[0]))best=v;
}
if(!best)throw Error("Both extended seeds failed the actual positive branch");
const ret=eq.collocationTrial({rat:seed.radial,jets:best.jets},data.raw,data.geo,kernel,{angles:512,steps:24});
let w={...seed,jets:ret.jets,collocation:{angular_nodes:512,history:ret.history,method:"Original 512-angle cap rows, joint two-end cubic initial lift"}};
core.validate(w,data.identity);
const f=path.join(out,"quintic.json"),pre=path.join(out,"lifted-before-full-newton.json");
write(pre,w);write(f,w);say({stage:"actual_lifted_native",curve:w.canonical,field:hash(fs.readFileSync(f)),native:ret.history.at(-1)});
if(ret.history.at(-1)[0]>1.2e-10){
 const full=get("continue_original_cap_full_newton.cjs");
 let model=full.exactModel({rat:w.radial,jets:w.jets},data.raw,data.geo,512);
 w.collocation.history.push([model.base_residual,model.minimum_B]);model=null;write(pre,w);
 const fin=path.join(out,"full-newton");full.run(rawPath,geo,ctrl,pre,hash(fs.readFileSync(pre)),fin,"8");
 fs.copyFileSync(path.join(fin,"quintic.json"),f);w=read(f);
}
core.validate(w,data.identity);
write(path.join(out,"edge.json"),core.boundary(w));say({stage:"nonlinear_cap_return",curve:w.canonical,field:hash(fs.readFileSync(f)),F_and_minB:w.collocation.history.at(-1),boundary:core.boundary(w).difference_sizes});
const cart=path.join(out,"cartesian.json");
get("read_common_quintic_cartesian.cjs").run(rawPath,geo,ctrl,out,cart,1024,2);
core.verify(rawPath,geo,ctrl,out);
