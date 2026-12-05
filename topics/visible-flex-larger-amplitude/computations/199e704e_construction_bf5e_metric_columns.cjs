"use strict";
// Re-evaluate the native 8725 shoulder on the fixed sampling grid and differentiate three prescribed radial inputs.
const fs=require("node:fs"),path=require("node:path"),{createRequire}=require("node:module"),crypto=require("node:crypto");
const dir=path.resolve(__dirname),digest=s=>crypto.createHash("sha256").update(s).digest("hex");
const instrument=(name,sha,marker,replacement,runargs)=>{
 const file=path.join(dir,name),code=fs.readFileSync(file,"utf8");
 if(digest(code)!==sha||code.split(marker).length!==2)throw Error("Unexpected parent source "+name);
 process.argv=[process.argv[0],file,...runargs];
 const out=replacement(code,marker);new Function("require","__dirname","__filename",out)(createRequire(file),dir,file);
};
const [mode,...args]=process.argv.slice(2);
if(mode==="cone"){
 instrument("199e704e_construction_bf5e_cone.cjs","3056957e5fcf41a21cca559ba3b5f0df8170c5cc48485c7640089ef7f8b639b6","const n=1024,r=edges.r",(s,k)=>s.replace(k,"const n=2048,r=edges.r"),args);
}else if(mode==="radial"){
 const suffix=`
 if(data.identity.canonical!=="87253e6e3dbbc46c58475c9ea35a8de14315d9f92c8e6c95202799b825eb2a55")throw Error("Unknown base curve");
 const K=18,N=92;fs.mkdirSync(out,{recursive:true});
 function current(tag,i,v,prior){a.fill(0);if(i>=0)a[i]=v;
  const field=op.originalFull(eq,data.raw,fixed,K,N,prior.c,prior,null,null,free,solve,rule);
  if(field.radial_rule!=="lobatto6"||field.dense.length+1!==field.grid.length||field.final.f>1e-10)throw Error("Incomplete radial response");
  let jets;const b=op.audit(field,eq,data.raw,fixed,256,3,null,free,z=>jets=z),f=field.final;
  save(tag+".json",{canonical:data.identity.canonical,K,N,delta:v,index:i,G:f.gap,native:f.f,endpoint:[...f.right,f.mean],cartesian:jets.final.map((y,i)=>y.map((w,j)=>w.map((x,k)=>x-jets.target[i][j][k]-(j===0&&k===2?jets.dz:0)))),sampled_six:b.translated_six});
  console.log(JSON.stringify({tag,native:f.f,G:f.gap}));return field;
 }
 const z=current("zero",-1,0,warm.field);
 for(const i of [0,1,6])for(const [name,v]of [["p",.00015],["m",-.00015]])current(name+i,i,v,z);
 `;
 instrument("199e704e_construction_bf5e_metric.cjs","714843a8e2d98c4eb97a195022c55fa48ee6a079ed6fae319ad55f276c3b882c","const K=Number(kArg),N=Number(nArg),field=op.originalFull",(s,k)=>s.slice(0,s.indexOf(k))+suffix,args);
}else throw Error("Expected radial or cone");
