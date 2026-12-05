/* All-mode R446 residual and strong tangential second-form observer for the
   seven-term exact boundary selected by the full waist diagnostics. */
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";

function readChecked(name,hashKind,value){
 const buf=readFileSync(new URL("./2026-12-06-e68bc6c3-"+name,import.meta.url));
 const hash=createHash(hashKind==="git"?"sha1":"sha256");
 if(hashKind==="git")hash.update("blob "+buf.length+"\0");
 if(hash.update(buf).digest("hex")!==value)throw Error("pinned source "+name);
 return buf.toString("utf8");
}
function replaceOnce(source,before,after){
 if(source.split(before).length!==2)throw Error("source anchor "+before);
 return source.replace(before,after);
}
const nums=[0,-86230918345,0,1955863717,-9100418932,-3683991708,-805238726,-52984050,...Array(8).fill(0)];
const sum=nums.reduce((a,n,j)=>a+16*j*j*Math.abs(n),0);
if(sum!==5969999999936) throw Error("all-harmonic budget");
const {N,start,m:count,c0,data}=JSON.parse(readChecked("seven-harmonic-positive-rim-nodes.json","sha256","c75df7badf2de489d99c29c6cea58a5e6e9fb2cb8bed7ef08c1ed77d172ad6fe"));
const buf=Buffer.from(data,"base64");
if(N!==128||start!==4||count!==16||buf.length!==125*16*3*8)throw Error("trial layout");
let offset=0;
const vals=Array.from({length:125},()=>Array.from({length:16},()=>Array.from({length:3},()=>{
 const v=buf.readDoubleLE(offset);offset+=8;
 if(!Number.isFinite(v))throw Error("nonfinite jet");
 return v;
})));
for(let j=0;j<16;j++){
 if(vals[0][j][0]!== (j===0?c0:0)||vals[0][j][1]!==0||vals[0][j][2]!==0)throw Error("inner constant jet");
 if(vals[124][j][0]!==nums[j]/1e15)throw Error("outer height");
}
const base=readChecked("amplitude-exact-annulus.mjs","git","632ac4030ed6600fdee62ded283645cfce44d82d");
const polar=readChecked("amplitude-fourmode-polar.mjs","git","c2aba72637e2c165b1cc67b115645439464cf628");
const old=readChecked("positive-dirichlet-rim-certificate.mjs","sha256","8065e1205767aa17b8082305be74bfe9fb474b47bfbc3ba8ea291dfea750e02e");
let science=old.slice(old.indexOf("const arithmetic="),old.indexOf("const nodes=readTrial();"));
science=replaceOnce(science,"i>256","i>32");
science=replaceOnce(science,"if(i===vals.length-2&&j===5)v=d(pt(-1),pt(100000));",
 "if(i===vals.length-2)v=d(pt(nums[j]),pt(1e15));");
const run=new Function("base","polar","nums","nodes",science+"return rowsOn(polarModels(),nodes,polarField,8);");
const report=run(base,polar,nums,{N,start,m:count,c0,vals});
const {groups,...overview}=report,betaMax=Math.max(...groups.map(x=>x.dn));
if(!(groups.length===124&&report.maxResidual<2.797e-6&&report.integratedResidualOverC<4.021e-7&&
 report.minAngularHessian>.14050&&report.maxHessianPerturbation<.01929&&report.maxGradientPerturbation<.001383&&
 report.maxK<.979&&betaMax<1.097e-5))throw Error("positive-port enclosure failed");
for(const q of groups)if(!(q.amount>0&&q.dn>0&&q.minc>.14050))throw Error("barrier layer");
console.log(JSON.stringify({verified:true,...overview,betaMax,rimRadialDerivatives:vals.at(-1).map(q=>q[1]),
 ...(process.argv.includes("--layers")?{groups}: {})}));
