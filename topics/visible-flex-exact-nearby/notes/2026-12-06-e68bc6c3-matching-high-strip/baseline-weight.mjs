import fs from "node:fs";
import crypto from "node:crypto";
import {gunzipSync} from "node:zlib";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const [file,expect]=process.argv.slice(2),raw=gunzipSync(fs.readFileSync(file)),digest=crypto.createHash("sha256").update(raw).digest("hex"),D=JSON.parse(raw);
if(expect&&expect!==digest)throw Error("trial digest");
const L=makeLibrary(),{S,interval:I,add,sub,mul,div,minimum,maximum}=fixed;
function weight(row,z){let left=0,right=row.length-1;while(right-left>1){let mid=(left+right)>>1;if(row[mid][0]<=z)left=mid;else right=mid;}
 const [a,w]=row[left],[b,v]=row[right];if(!(z>=a&&z<=b&&b>a))throw Error("weight-domain cover");return add(L.fi(w),mul(div(sub(L.fi(v),L.fi(w)),sub(L.fi(b),L.fi(a))),sub(L.fi(z),L.fi(a))));}
for(const curve of D.weightCurves){const W=new Set(D.W);if(curve.some(([z])=>z>D.W[0]&&z<D.W.at(-1)&&!W.has(z)))throw Error("uncovered affine break");}
let lo=S,hi=-S;for(const z of D.W){const q=D.weightCurves.map(r=>weight(r,z)),c=[q[0],sub(mul(2,q[1]),div(add(q[0],q[2]),2)),q[2]];for(const a of c){lo=minimum(lo,a[0]);hi=maximum(hi,a[1]);}}
console.log(JSON.stringify({trial:digest,from:D.W[0],to:D.W.at(-1),knots:D.W.length,bernsteinLow:String(lo),bernsteinHigh:String(hi),scale:String(S)}));if(lo<=0n)throw Error("positive baseline weight");
