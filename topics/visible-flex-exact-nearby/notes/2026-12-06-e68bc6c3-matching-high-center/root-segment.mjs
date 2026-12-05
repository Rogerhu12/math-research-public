import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {readTrial,makeLibrary,input,mixed,width,slope} from "./common.mjs";
const [parts,atlas,dir,sg,from,to]=process.argv.slice(2),sign=Number(sg),start=Number(from),end=Number(to);
const grid=JSON.parse(fs.readFileSync(path.join(parts,"root-grid.json"))),cross=grid.cross;
if(![-1,1].includes(sign)||!(start>=0&&end<=cross[1]&&end>start))throw Error("segment arguments");
const source=fs.readFileSync(new URL("../2026-12-06-e68bc6c3-matching-pulse-center/root-check.mjs",import.meta.url),"utf8");
if(crypto.createHash("sha256").update(source).digest("hex")!=="1ca6a1740f560297fd1820a9c6b4293390181ba3ba98fafa8784bcc743f352e9")throw Error("root kernel");
const code=source.slice(source.indexOf("function bounded("),source.indexOf("const states=")),{fields,parametricWave,meshCell,bounded}=Function(code+";return {fields,parametricWave,meshCell,bounded};")();
const L=makeLibrary(1700),bytes=fs.readFileSync(atlas);
if(crypto.createHash("sha256").update(bytes).digest("hex")!=="6eacd776a13a163e0af3c75a30ea66491f9aa5ff28534887daf11709f404f91a")throw Error("metric table");
const table=JSON.parse(bytes).map(r=>r.map(v=>v.map(BigInt))),W=8192,R=128,trig=L.buildTrig(W/2),rad={rad:L.buildTrig(R).co};
const a=L.rootMetric(L.sub(L.rational(2,3),L.rational("993993685275221","10000000000000000000")))[0],mid=Number(a[0]+a[1])/2e30,q0=Array.from({length:385},(_,j)=>j&&j<=input.length?mid*mid*input[j-1]/(2*j):0);
const error=[0,0,0];
for(let j=1;j<=mixed.length;j++){const q=L.div(L.mul(L.square(a),L.rational(BigInt(mixed[j-1]),2n**52n)),2*j),e=Number(L.absMax(L.sub(q,L.fi(q0[j]))))/1e30;for(let n=0;n<3;n++)error[n]+=e*(2*j)**n;}
if(!(error[0]<1e-13&&error[1]<1e-10&&error[2]<1e-10))throw Error("rim input");
let cached=-1,group;function get(i){const block=i-i%12;if(block!==cached){group=readTrial(path.join(parts,"root-"+block+".gz"));cached=block;}const q=group[i%12];return {r:{...q,q:q[sign].q,qy:q[sign].qy},m:{m0:q.m.mean,d0:q.m.mean_y}};}
fs.mkdirSync(dir,{recursive:true});const p=i=>path.join(dir,"root-"+sign+"-"+i+".json"),state=start?JSON.parse(fs.readFileSync(p(start))):{e0:1e-10,e1:1e-10,dl:-1e-13,dh:1e-13,F:1},idx=(sign+1)/2,states=[{},{}];states[idx]=state;states.only=idx;
let v=get(start),left=fields(v.r,start===0,W,trig,q0);
for(let k=start;k<end;k++){const next=get(k+1),right=fields(next.r,false,W,trig,q0),g=L.metricLocal(table,L.fi(left.y),L.fi(right.y));
 meshCell(left,right,g,v.m,next.m,k>=cross[0],W,R,384,states,width,slope,rad,parametricWave);bounded(state);
 if((k+1)%12===0||k+1===end||k+1===cross[0]){fs.writeFileSync(p(k+1)+".new",JSON.stringify(state));fs.renameSync(p(k+1)+".new",p(k+1));}left=right;v=next;}
console.log(JSON.stringify({start,end,sign,state}));

