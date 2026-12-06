import fs from "node:fs";
import crypto from "node:crypto";
import {gunzipSync} from "node:zlib";
import {makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const raw=gunzipSync(fs.readFileSync(process.argv[2])),sha=crypto.createHash("sha256").update(raw).digest("hex");
if(sha!=="1b5fdad8d81ad6308ef1c3421416eb5f4e1a59d9578d66fb455ba7817e56dd5f")throw Error("transverse annular trial");
const D=JSON.parse(raw),L=makeLibrary(),lim=.15,norm=q=>q.norm+q.err+1e-14,peak={U:0,Uy:0,Bt:0,mean:0},fi=L.fi;let cells=0;
for(let i=0;i+1<D.Y.length&&D.Y[i]<lim;i++){for(const v of D.nodes){const a=v[i],b=v[i+1],N=Math.max(a.u.length,b.u.length),pad=n=>({...n,...Object.fromEntries(["u","uy","uyy"].map(k=>[k,Array.from({length:N},(_,h)=>n[k][h]??0)]))});
 const q=L.section(L.onSegment(pad(a),pad(b),null),fi(D.Y[i]),fi(D.Y[i+1]));for(const key of Object.keys(peak))peak[key]=Math.max(peak[key],norm(q[key]));}cells++;}
const W=1.25*Math.max(...D.weightCurves.flatMap(row=>row.map(x=>Math.abs(x[1]))))*(1+1e-12)+1e-14;
for(const k of Object.keys(peak))peak[k]=1.25*peak[k]*(1+1e-12)+1e-14;
const Z=peak.mean+2*.568*peak.U+1.236*peak.Uy+W,B=(peak.Bt+3*.568*Z)*(1+1e-12)+1e-13;
console.log(JSON.stringify({sha,lim,cells,peak,W,Z,B}));if(!(B<25))throw Error("near-root normalized nonlinear bounds");
