import fs from "node:fs";
import path from "node:path";
import {readTrial,writeTrial} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const [inputs,out,tag]=process.argv.slice(2);
if(!["m","zero","p"].includes(tag)||!out)throw Error("resample.mjs INPUTS OUTPUT m|zero|p");
fs.mkdirSync(out,{recursive:true});
const grid=path.join(out,"material-y.json");
if(!fs.existsSync(grid)){
 const {root}=readTrial(path.join(inputs,"surface-zero/root.json.gz"));
 fs.writeFileSync(grid,JSON.stringify(root.slice(0,437).map(n=>n.s.y)));
}
const Y=JSON.parse(fs.readFileSync(grid)),data=readTrial(path.join(inputs,"surface-"+tag,"root.json.gz"));
if(Y.length!==437||Y[0]!==0||!(Y[436]>.08&&Y[436]<.083))throw Error("material grid");
function cubic(u,v,du,dv,h,t){
 const p=h*du,r=h*dv,d=v-u,a=3*d-2*p-r,b=p+r-2*d;
 return [u+t*(p+t*(a+t*b)),(p+t*(2*a+3*t*b))/h];
}
function pair(u,v,du,dv,h,t){
 const vals=[],der=[];for(let j=0;j<u.length;j++){
  const [a,b]=cubic(u[j],v[j],du[j],dv[j],h,t);vals.push(a);der.push(b);
 }
 return [vals,der];
}
let idx=0,part=[];
for(let j=0;j<Y.length;j++){
 const y=Y[j];while(idx+2<data.root.length&&data.root[idx+1].s.y<y)idx++;
 const l=data.root[idx],r=data.root[idx+1],h=r.s.y-l.s.y,t=(y-l.s.y)/h;
 if(!(t>=-1e-11&&t<=1+1e-11))throw Error("range");
 const [P,Py]=pair(l.P,r.P,l.Py,r.Py,h,t),ml=data.means[idx],mr=data.means[idx+1],
  [m0,d0]=cubic(ml.mean,mr.mean,ml.mean_y,mr.mean_y,h,t);
 const row={s:{y},P,Py,m:{m0,d0}};
 for(const sg of [-1,1]){
  const u=data.signed[sg][idx],v=data.signed[sg][idx+1];
  row[sg]=pair(u.q,v.q,u.qy,v.qy,h,t);
 }
 part.push(row);
 if(j%10===9||j===Y.length-1){
   const start=j+1-part.length;writeTrial(path.join(out,tag+"-"+start+".json.gz"),part);part=[];
 }
}
console.log("selected",tag,Y.length);

