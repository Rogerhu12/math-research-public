import fs from "node:fs";
import path from "node:path";
import {readTrial,writeTrial} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const [dir,out]=process.argv.slice(2);
if(!out)throw Error("annulus-trial.mjs SELECTED-DIR OUTPUT");
const names=["raw-m/inner.json.gz","inner.json.gz","raw-p/inner.json.gz"];
const trials=names.map(p=>readTrial(path.join(dir,p)));
const offsets=[-.000625,0,.000625],first=Math.max(...trials.map((z,j)=>z.nodes[0].y-offsets[j])),last=Math.min(...trials.map((z,j)=>z.nodes.at(-1).y-offsets[j]));
const Y=trials[1].nodes.map(n=>n.y).filter(y=>y>=Math.max(first,.035)&&y<=Math.min(last,.607));
const curves=trials.map((d,j)=>d.weights.map(([y,w])=>[y-offsets[j],w]));
const W=[...new Set(curves.flatMap(z=>z.map(p=>p[0])).filter(y=>y>Y[0]&&y<Y.at(-1)).concat(Y[0],Y.at(-1)))].sort((a,b)=>a-b);
function index(a,y,fn){let i=0,j=a.length-1;while(j-i>1){const m=(i+j)>>1;if(fn(a[m])<=y)i=m;else j=m;}return i;}
function row(data,y){
 const ns=data.nodes,i=index(ns,y,v=>v.y),l=ns[i],r=ns[i+1],h=r.y-l.y,t=(y-l.y)/h,n=Math.max(l.u.length,r.u.length),u=[],uy=[],uyy=[];
 for(let j=0;j<n;j++){
  const a0=l.u[j]??0,a1=h*(l.uy[j]??0),a2=h*h*(l.uyy[j]??0)/2,p=(r.u[j]??0)-a0-a1-a2,
   q=h*(r.uy[j]??0)-a1-2*a2,s=h*h*(r.uyy[j]??0)-2*a2,a3=10*p-4*q+s/2,a4=-15*p+7*q-s,a5=6*p-3*q+s/2;
  u.push(a0+t*(a1+t*(a2+t*(a3+t*(a4+t*a5)))));
  uy.push((a1+t*(2*a2+t*(3*a3+t*(4*a4+5*t*a5))))/h);
  uyy.push((2*a2+t*(6*a3+t*(12*a4+20*t*a5)))/(h*h));
 }
 const a1=h*l.mean_y,r1=h*r.mean_y,d=r.mean-l.mean,a2=3*d-2*a1-r1,a3=a1+r1-2*d;
 return {y,u,uy,uyy,mean:l.mean+t*(a1+t*(a2+t*a3)),mean_y:(a1+t*(2*a2+3*t*a3))/h};
}
function weight(data,y){const w=data.weights,i=index(w,y,v=>v[0]),l=w[i],r=w[i+1];return l[1]+(r[1]-l[1])*(y-l[0])/(r[0]-l[0]);}
const nodes=trials.map((data,j)=>Y.map(y=>({...row(data,y+offsets[j]),y}))),weights=trials.map((data,j)=>W.map(y=>weight(data,y+offsets[j])));
const hash=writeTrial(out,{Y,W,nodes,weights,weightCurves:curves,k:trials.map(v=>v.k)});
console.log("annulus",Y.length,W.length,Y[0],Y.at(-1),hash);

