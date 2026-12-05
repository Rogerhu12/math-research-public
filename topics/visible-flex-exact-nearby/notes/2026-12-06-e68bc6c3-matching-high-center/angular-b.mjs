import fs from "node:fs";
import path from "node:path";
import {readTrial,makeLibrary} from "./common.mjs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const [dir]=process.argv.slice(2),trial=readTrial(path.join(dir,"inner.json.gz")),L=makeLibrary();
const {add,mul,div,sub,absMax,maximum,square}=fixed;let bound=0n;
for(let i=34;i<=604;i++){
 const p=trial.nodes[i],q=trial.nodes[i+1],n=Math.max(p.u.length,q.u.length);
 const h=sub(L.fi(q.y),L.fi(p.y)),h2=div(square(h),20);
 let sum=0n;for(let j=0;j<n;j++){let mode=0n;
  for(const [s,o] of [[1,p],[-1,q]]){const a=L.fi(o.u[j]||0),b=div(mul(mul(s,h),L.fi(o.uy[j]||0)),5),c=mul(h2,L.fi(o.uyy[j]||0));
   for(const z of [a,add(a,b),add(add(a,mul(2,b)),c)])mode=maximum(mode,absMax(z));}
  sum+=BigInt(2*(j+1))*mode;
 }
 bound=maximum(bound,sum);
}
console.log(JSON.stringify({trial:"27fab478d5ee661355e130e734e53f1699439604d0897e6026a2c68ce89410c2",first:34,last:604,upperB:String(bound),scale:String(fixed.S)}));
