import fs from "node:fs";
import {gunzipSync} from "node:zlib";
import path from "node:path";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
import {library} from "./metric-library.mjs";
function geometryGuard(rows,geo,libs,tab,L,fx){
const {interval:I,add,sub,mul,div,radical,square}=fx,W=L.buildTrig(8),keys=['a','v','K'],hr=(geo.knots[2]-geo.knots[0])/2;
const offsets=geo.knots.map(s=>mul(I('.005'),I(String(s))));let minLo=Infinity,minHi=Infinity,clo=Infinity,chi=-Infinity;
for(const row of rows){const actual=libs.map((lib,j)=>lib.metricLocal(tab[j],add(L.fi(row.y0),offsets[j]),add(L.fi(row.y1),offsets[j]))),b=Math.max(0,Math.floor((row.y0-.000626)*geo.grid)-1),e=Math.min(geo.errors.length-1,Math.ceil((row.y1+.000626)*geo.grid)+1),ds=[0,0,0];for(let k=b;k<=e;k++)for(let j=0;j<3;j++)ds[j]=Math.max(ds[j],geo.errors[k][j]);
 const box=keys.map((key,j)=>{const q=actual.map(z=>L.poly(0,z[key].r,0)),p=[q[0],L.minus(L.scaled(q[1],2),L.scaled(L.sum(q[0],q[2]),.5)),q[2]];
 const E=(1.25*Math.max(...actual.map(z=>z[key].err))+.385*hr**3*ds[j])*(1+2e-13)+1e-18;
 return [L.fi(Math.min(...p.map(z=>L.boundPoly(z,1,W)))-E-1e-12)[0],L.fi(-Math.min(...p.map(z=>L.boundPoly(z,-1,W)))+E+1e-12)[1]];});
 const [a,v,K]=box,G=sub(I(1),square(v)),rr=div(mul(a,K),mul(G,radical(G,2n))),rl=L.fi(row.rl),rh=L.fi(row.rh),alpha=L.fi(row.adr),minad=mul(mul(a,K),rr);
 if(!(G[0]>0n&&rr[0]>rl[1]&&rr[1]<rh[0]&&minad[0]>alpha[1]))throw Error("radial gauge coverage "+row.j);
 minLo=Math.min(minLo,Number(rr[0]-rl[1])/1e30);minHi=Math.min(minHi,Number(rh[0]-rr[1])/1e30);
 clo=Math.min(clo,Number(rr[0])/1e30);chi=Math.max(chi,Number(rr[1])/1e30);
}
return {leaves:rows.length,minLo,minHi,minRadius:clo,maxRadius:chi};}
const [dir,atlas,firstArg="1200",endArg="4119"]=process.argv.slice(2);
const first=Number(firstArg),end=Number(endArg),G=JSON.parse(fs.readFileSync(atlas)),libs=G.knots.map(s=>library(s,30000)),t=G.tables.map(z=>z.map(a=>a.map(b=>b.map(BigInt))));
const rows=fs.readdirSync(dir).filter(f=>f.startsWith("part-")&&f.endsWith(".jsonl.gz")).flatMap(f=>gunzipSync(fs.readFileSync(path.join(dir,f))).toString().trim().split("\n").map(x=>JSON.parse(x))).filter(r=>r.j>=first&&r.j<end);
console.log(JSON.stringify(geometryGuard(rows,G,libs,t,makeLibrary(),fixed)));

