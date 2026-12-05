import fs from "node:fs";
import path from "node:path";
import {gunzipSync} from "node:zlib";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
function innerBudget(rows,qrArg=".00000477"){const {S,interval:I,rational:R,add,sub,mul,div,square,minimum,maximum}=fixed;
 function X(x){const d=new DataView(new ArrayBuffer(8));d.setFloat64(0,x);const u=d.getBigUint64(0),e=Number((u>>52n)&2047n),v=u&((1n<<52n)-1n),sign=u>>63n?-1n:1n,m=(e?v+(1n<<52n):v)*sign,k=e?e-1075:-1074;return k<0?R(m,1n<<BigInt(-k)):R(m<<BigInt(k),1);}
 const goal=I(".000000001"),pad=I(".0000000001"),coefpad=I(".00000001"),small=I(".000000000000001"),lim=I(".001"),pos=z=>[z[1],z[1]];
 let q=I(qrArg),minF=S,minA=20n*S,maxD=0n,trace=[],right=null,outerCost=zeroBound(),rootArea=zeroBound(); function zeroBound(){return I(0);}
 for(const row of rows.slice().sort((a,b)=>b.y0-a.y0)){if(right!==null&&row.y1!==right)throw Error("gap at "+right);right=row.y0;const h=sub(X(row.y1),X(row.y0)),alpha=sub(X(row.adr),pad),L=sub(X(row.low),pad),b1=add(X(row.b1r),coefpad),b2=add(X(row.b2r),coefpad),b3=add(X(row.b3r),coefpad);
 let cap=pos(add(mul(2,q),I(".000000001"))),B,left;for(let t=0;t<24;t++){if(cap[1]>=lim[0])throw Error("cap");B=add(add(b1,mul(b2,cap)),mul(b3,square(cap)));const den=sub(alpha,mul(h,B)),force=sub(goal,L);if(!(den[0]>0n&&alpha[0]>0n))throw Error("den");left=pos(add(div(add(mul(alpha,q),mul(h,[0n,maximum(0n,force[1])])),den),small));if(left[1]<=cap[0])break;cap=pos(mul(2,cap));}
 if(!(left[1]<=cap[0]&&left[0]>=q[1]))throw Error("boot");
 const resid=sub(add(L,mul(alpha,div(sub(left,q),h))),mul(B,left)),D=mul(add(X(row.rh),pad),left),admiss=sub(sub(X(row.amin),pad),D);
 if(row.j>=456&&row.j<1209){outerCost=add(outerCost,mul(h,D));rootArea=add(rootArea,h);}
 if(!(resid[0]>0n&&admiss[0]>0n))throw Error("comparison "+row.j);minF=minimum(minF,resid[0]);minA=minimum(minA,admiss[0]);maxD=maximum(maxD,D[1]);q=left;if(trace.length===0||row.j%128===0)trace.push([row.y0,String(q[1]),String(D[1])]);}
 const low=rows.reduce((a,b)=>a.y0<b.y0?a:b),rr=rows.reduce((a,b)=>a.y1>b.y1?a:b);return {extraOverlapIntegral:String(mul(I("1.197"),outerCost)[1]),overlapLength:String(rootArea[1]),leaves:rows.length,lo:low.y0,hi:rr.y1,minF:String(minF),minA:String(minA),maxD:String(maxD),qLeft:String(q[1]),dLeft:String(mul(add(X(low.rh),pad),q)[1]),dRightLower:String(mul(sub(X(rr.rl),pad),I(qrArg))[0]),trace,scale:String(S)};
}
const [dir,firstArg="1200",endArg="4119"]=process.argv.slice(2),first=Number(firstArg),end=Number(endArg);
const rows=fs.readdirSync(dir).filter(f=>f.startsWith("part-")&&f.endsWith(".jsonl.gz")).flatMap(f=>gunzipSync(fs.readFileSync(path.join(dir,f))).toString().trim().split("\n").map(x=>JSON.parse(x))).filter(r=>r.j>=first&&r.j<end);
const seen=new Set(rows.map(r=>r.j));for(let i=first;i<end;i++)if(!seen.has(i))throw Error("missing interval "+i);
console.log(JSON.stringify(innerBudget(rows)));


