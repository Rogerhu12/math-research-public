import path from "node:path";
import fs from "node:fs";
import crypto from "node:crypto";
import {readTrial,makeLibrary} from "./common.mjs";
const [dir,mode,index="0",stride="1",fromArg="0",toArg="2890"] = process.argv.slice(2);
if(!dir||!["polar","annulus"].includes(mode))throw Error("inner-check.mjs DIR polar|annulus [INDEX STRIDE]");
const {nodes:nn,weights,oldWeights,k}=readTrial(path.join(dir,"inner.json.gz"));
const data={nodes:nn,weights,k},lib=makeLibrary(),tab=lib.buildTrig(1024),segCache=new Map();
const cache=path.join(dir,"metric-table.json");
function checkedTable(){if(!fs.existsSync(cache))return lib.buildTable();const bytes=fs.readFileSync(cache);if(crypto.createHash("sha256").update(bytes).digest("hex")!=="0b489507323542ab467aa410d7376563e2edd8c4f31297a02d5df1fb7d5241eb")throw Error("metric table integrity");return JSON.parse(bytes).map(r=>r.map(v=>v.map(BigInt)));}
const table=checkedTable();
const {onSegment,fi,div,add,sub,mul,pack,section,metricLocal,bothSignedFields,boundPoly,minus,unit,ab}=lib;
if(nn.length!==579||weights.length!==2891)throw Error("annulus shape");
 function regularPair(i){
   const left=nn[i],right=nn[i+1],m=Math.max(left.u.length,right.u.length);
   function pad(n){
     if(n.u.length===m)return n;
     const node={...n};
     for(const key of ["u","uy","uyy"])node[key]=Array.from({length:m},(_,j)=>n[key][j]??0);
     return node;
   }
   return onSegment(pad(left),pad(right),null);
 }
 function lookup(y){let lo=0,hi=nn.length-1;while(hi-lo>1){const i=(lo+hi)>>1;if(nn[i].y<=y)lo=i;else hi=i;}return lo;}

if(mode==="polar"){
 const left=oldWeights.findIndex(row=>row[0]>1.18),right=oldWeights.length-1,lo=oldWeights[left][0],hi=oldWeights[right][0];
 const result=lib.polarCross({nodes:nn,weights:oldWeights,k},table,tab,lookup,segCache,left,right);
 if(!(BigInt(result.upperGap[0])>0n&&BigInt(result.lowerGap[1])<0n))throw Error("polar crossing");
 const knots=[...new Set([...weights,...oldWeights].map(v=>v[0]).filter(y=>y>=lo&&y<=hi))].sort((a,b)=>a-b);
 function value(w,y){let i=0,j=w.length-1;while(j-i>1){const m=(i+j)>>1;if(w[m][0]<=y)i=m;else j=m;}
   const t=div(sub(fi(y),fi(w[i][0])),sub(fi(w[i+1][0]),fi(w[i][0])));
   return add(fi(w[i][1]),mul(t,sub(fi(w[i+1][1]),fi(w[i][1]))));}
 let margin=1n<<200n;
 for(const y of knots){const b=sub(value(weights,y),value(oldWeights,y))[0];if(b<margin)margin=b;}
 if(margin<=0n)throw Error("polar weight domination");
 console.log("polar",lo,hi,knots.length,Number(margin)/1e30,result);
}else{
 const start=Number(index),step=Number(stride);
 if(!Number.isSafeInteger(start)||!Number.isSafeInteger(step)||step<1||start<0||start>=step)throw Error("invalid shard");
 const begin=Number(fromArg),end=Number(toArg);if(!Number.isSafeInteger(begin)||!Number.isSafeInteger(end)||begin<0||end>weights.length-1||begin>=end)throw Error("invalid range");
 const trials=[];for(let j=start;j+1<weights.length;j+=step)if(j>=begin&&j<end)trials.push(j);
 const stats={count:0,splits:0,lo:Infinity};
 function visit(widx,i,y0,y1,depth){if(segCache.size>3)segCache.clear();if(!segCache.has(i))segCache.set(i,regularPair(i));
 const left=fi(y0),right=fi(y1),yc=div(add(left,right),2),hr=div(sub(right,left),2);
 const [wa,w0]=weights[widx],[wb,w1]=weights[widx+1],ws=div(sub(fi(w1),fi(w0)),sub(fi(wb),fi(wa))),
 w=pack([[add(fi(w0),mul(ws,sub(yc,fi(wa))))],[mul(ws,hr)]],0),wy=pack([[ws]],0);
 const f=section(segCache.get(i),left,right),mt=metricLocal(table,left,right);
 const {A,plus:fp,negativeMinus:fm}=bothSignedFields(f,mt,w,wy);const amin=boundPoly(minus(A,w),1,tab);
 const low=Math.min(boundPoly(fp,1,tab),boundPoly(fm,1,tab));
 if(amin<=0||low<=0){if(depth>=8)throw Error(JSON.stringify({widx,i,y0,y1,depth,low,amin,fpe:fp.err,fme:fm.err, fpRadTail:fp.r.slice(1).reduce((a,q)=>a+q.reduce((b,z)=>b+Number(ab(z))/Number(unit),0),0), norm:fp.norm}));
 const mid=(y0+y1)/2;stats.splits++;visit(widx,i,y0,mid,depth+1);visit(widx,i,mid,y1,depth+1);return;}
 stats.count++;stats.lo=Math.min(stats.lo,low);
 }
 stats.failures=[];for(const j of trials){try{const [a]=weights[j],[b]=weights[j+1];const i=lookup(a),cuts=[a];for(let q=i+1;q<nn.length&&nn[q].y<b;q++)cuts.push(nn[q].y);cuts.push(b);
 for(let q=0;q+1<cuts.length;q++)visit(j,lookup((cuts[q]+cuts[q+1])/2),cuts[q],cuts[q+1],0);if(j%20===start%20)console.log("through",j,stats.lo);}catch(err){stats.failures.push([j,String(err.message).slice(0,340)]);}}

 console.log("annulus",start,step,trials.length,stats);
 if(stats.failures.length||!(stats.lo>0))throw Error("annular sign failure");
 fs.writeFileSync(path.join(dir,`ann-${start}-${step}-${begin}-${end}.json`),JSON.stringify(stats));
}

