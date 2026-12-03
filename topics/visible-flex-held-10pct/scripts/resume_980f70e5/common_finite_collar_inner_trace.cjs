"use strict";
const fs=require("node:fs"),path=require("node:path"),crypto=require("node:crypto");
const {collect}=require("./common_finite_collar_build.cjs"),{exactInner,Q}=require("./common_finite_collar_verify.cjs"),{canonical,install}=require("./joint_cap_extended_dirichlet.cjs"),{solve}=require("./raw100_inward_height.cjs");
const read=p=>JSON.parse(fs.readFileSync(p)),sha=p=>crypto.createHash("sha256").update(fs.readFileSync(p)).digest("hex");
function binary(x){if(!x)return new Q(0);const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x);const w=v.getBigUint64(0),e=Number((w>>52n)&2047n),mant=w&((1n<<52n)-1n);let n=(e?mant+(1n<<52n):mant)*(x<0?-1n:1n),d=(e||1)-1075;return d>=0?new Q(n<<BigInt(d)):new Q(n,1n<<BigInt(-d));}
function compare(doc,edge){return [edge.height.slice(0,97),edge.radial.slice(0,97)].map((ref,b)=>Array.from({length:3-b},(_,j)=>doc.jet[2][b].reduce((sum,st,k)=>sum.add(new Q(...st.split("/")).sub(binary(ref[k]||0)).abs().mul(new Q((2*k)**j))),new Q(0)).toString()));}
function run(r,g,p,out){const c=read(p),s=path.resolve(path.dirname(p),c.shared_definition.file);if(sha(r)!==c.base_raw||sha(r)!=="9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7"||sha(g)!=="acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5"||sha(s)!==c.shared_definition.sha256)throw Error("Wrong physical input");
 const raw=install(read(r),c,read(s)),id=crypto.createHash("sha256").update(JSON.stringify(canonical(raw))+"\n").digest("hex");
 if(id!=="988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278"||id!==c.complete_cartesian_words_sha256)throw Error("R260 physical curve required");
 const geo=read(g),F=collect(raw,geo,{width:.00045,modes:224,nodes:1024,step:.000035,orders:256,innerOnly:true}),doc=exactInner(raw,F),
 ed=solve(raw,geo,{nodes:1024,modes:224,step:.000035,stop:.2566,orders:224}).records.at(-1);
 doc.canonical_curve=id;doc.source=sha(__filename);doc.reference_height_sha256=crypto.createHash("sha256").update(JSON.stringify({h:ed.height.slice(0,97),p:ed.radial.slice(0,97)})+"\n").digest("hex");doc.full_height_difference=compare(doc,ed);fs.writeFileSync(out,JSON.stringify(doc)+"\n");
}
if(require.main===module){if(process.argv.length!==6)throw Error("Expected raw, metric, cap controls and output.");run(...process.argv.slice(2));}
module.exports={compare,run};