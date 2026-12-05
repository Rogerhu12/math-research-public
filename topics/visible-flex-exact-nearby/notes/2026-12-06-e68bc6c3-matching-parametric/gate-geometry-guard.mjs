import fs from "node:fs";
import path from "node:path";
import {makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
import {library} from "./metric-library.mjs";
const [dir,atlas,firstArg="93",endArg="922"]=process.argv.slice(2),G=JSON.parse(fs.readFileSync(atlas));
if(G.coordinate!=="translated")throw Error("translated geometry atlas");
const first=Number(firstArg),end=Number(endArg),L=makeLibrary(),libs=G.knots.map(v=>library(v,30000)),tab=G.tables.map(z=>z.map(t=>t.map(r=>r.map(BigInt))));
const T=L.buildTrig(8),h=(G.knots[2]-G.knots[0])/2,offsets=G.knots.map(s=>L.mul(L.interval(".005"),L.interval(String(s))));
const cap=x=>x*(1+2e-13)+1e-18;
let minA=Infinity,minK=Infinity,count=0;
for(let j=first;j<end;j+=8){
 const k=Math.min(j+8,end),raw=fs.readFileSync(path.join(dir,"gate-piece-"+j+"-"+k+".jsonl"),"utf8").trim().split("\n");
 for(const line of raw){
  const q=JSON.parse(line),co=libs.map((lib,k)=>lib.metricLocal(tab[k],L.add(L.fi(q.y0),offsets[k]),L.add(L.fi(q.y1),offsets[k])));
  const s=Math.max(0,Math.floor((q.y0-.000626)*G.grid)-1),e=Math.min(G.errors.length-1,Math.ceil((q.y1+.000626)*G.grid)+1);
  const spatial=G.errors.slice(s,e+1).reduce((a,v)=>a.map((n,k)=>Math.max(n,v[k])),[0,0,0,0]);
  function low(key,idx){
   const err=cap(1.25*Math.max(...co.map(g=>g[key].err))+.385*h**3*spatial[idx]);
   const a=co.map(g=>L.poly(0,g[key].r,0)),mid=L.minus(L.scaled(a[1],2),L.scaled(L.sum(a[0],a[2]),.5));
   return Math.min(...[a[0],mid,a[2]].map(z=>L.boundPoly(z,1,T)))-err-1e-13;
  }
  const a=low("a",0),K=low("K",2);if(!(a>0&&K>0&&a*K>=q.aD))throw Error("factor guard "+q.j);
  minA=Math.min(minA,a);minK=Math.min(minK,K);count++;
 }
}
console.log(JSON.stringify({count,minA,minK}));

