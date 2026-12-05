import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {makeLibrary} from "./common.mjs";
const [gaugeDir,outerDir,angularFile]=process.argv.slice(2);
const {S,interval:I,add,sub,mul,div,minimum,maximum}=fixed,{fi}=makeLibrary();
const point=x=>[x,x],upper=x=>point(x[1]),zero=I(0);
function readRows(dir){
 const rows=fs.readdirSync(dir).filter(f=>f.endsWith(".jsonl")).flatMap(f=>
  fs.readFileSync(path.join(dir,f),"utf8").trim().split("\n").map(s=>JSON.parse(s))).sort((a,b)=>a.l-b.l);
 if(!rows.length)throw Error("empty table");
 for(let i=0;i<rows.length;i++){const row=rows[i],old=rows[i-1];
  if(!(row.l<row.r&&Number.isFinite(row.A)&&Number.isFinite(row.low)&&(!old||(old.r===row.l&&(row.j===old.j||row.j===old.j+1)))))throw Error("incomplete sorted coverage at "+row.j);
 }
 return rows;
}
const B=JSON.parse(fs.readFileSync(angularFile,"utf8"));if(B.first!==34||B.last!==604||B.scale!==String(S))throw Error("angular envelope");
const Bs=point(BigInt(B.upperB));
const gauge=readRows(gaugeDir),outer=readRows(outerDir),first=.04000786875623167,last=.08006859925326625;
if(!(gauge[0].j===172&&gauge.at(-1).j===3019&&outer[0].j===3020&&outer.at(-1).j===4124&&gauge.at(-1).r===outer[0].l&&gauge[0].l<=first&&last<gauge.at(-1).r&&outer.at(-1).r===1.4885973205985712))throw Error("coverage");
const outerA=Math.min(...outer.map(z=>z.A)),outerResidual=Math.min(...outer.map(z=>z.low));if(!(outerA>0&&outerResidual>0))throw Error("outer signed comparison");
const goal=I(".000000000001"),pad=I(".0000000000000001"),cap=I(".00001");
let right=zero,fee=zero,peak=0n,minRes=S,minAdm=S,raw=1,trace=[];
for(let j=gauge.length-1;j>=0;j--){
 const z=gauge[j],h=sub(fi(z.r),fi(z.l)),a=point(BigInt(z.adr)),q1=point(BigInt(z.b1)),q2=point(BigInt(z.b2)),q3=point(BigInt(z.b3)),b=upper(add(q1,mul(cap,add(q2,mul(cap,q3))))),L=fi(z.low),A=fi(z.A),rho=point(BigInt(z.rh));
 const den=sub(a,mul(h,b));
 if(!(den[0]>0n&&h[0]>0n&&a[0]>0n))throw Error("singular propagation "+z.j);
 const already=sub(L,mul(b,right));
 const highDerivative=upper(add(mul(rho,rho),mul(point(BigInt(z.ah)),mul(rho,mul(Bs,Bs)))));
 if(!(highDerivative[0]>=a[1]&&z.i>=B.first&&z.i<=B.last))throw Error("derivative weight at "+z.j);
 let left=right;
 if(already[0]<goal[1])left=upper(add(div(add(mul(a,right),mul(h,point(sub(goal,L)[1]))),den),pad));
 else if(right[0]>0n){const decrease=div(mul(h,sub(already,goal)),highDerivative)[0]-pad[1];if(decrease>0n)left=point(maximum(0n,right[0]-decrease));}
 if(left[0]<0n||left[1]>cap[0])throw Error("normalized range "+z.j+" "+left);
 const magnitude=point(maximum(left[1],right[1])),derivative=left[0]>=right[1]?a:highDerivative;
 const residual=sub(add(L,mul(derivative,div(sub(left,right),h))),mul(b,magnitude)),adm=sub(A,mul(rho,magnitude));
 if(!(residual[0]>0n&&adm[0]>0n))throw Error("signed comparison at "+z.j);
 const l=Math.max(z.l,first),r=Math.min(z.r,last);
 if(r>l)fee=add(fee,mul(sub(fi(r),fi(l)),mul(point(BigInt(z.ah)),mul(rho,magnitude))));
 if(z.j%150===0||j===0)trace.push([z.j,z.l,String(left[1]),String(fee[1])]);
 minRes=minimum(minRes,residual[0]);minAdm=minimum(minAdm,adm[0]);peak=maximum(peak,left[1]);raw=Math.min(raw,z.low);right=left;
}
function digest(rows){return crypto.createHash("sha256").update(rows.map(r=>JSON.stringify(r)+"\n").join("")).digest("hex");}
console.log(JSON.stringify({gaugeLeaves:gauge.length,outerLeaves:outer.length,start:gauge[0].l,switch:outer[0].l,end:outer.at(-1).r,first,last,
 outerA,outerResidual,rawMinimum:raw,normalizedMaximum:String(peak),adjustedMinimumResidual:String(minRes),adjustedMinimumA:String(minAdm),
 overlapFeeUpper:String(fee[1]),scale:String(S),gaugeSHA256:digest(gauge),outerSHA256:digest(outer),trace},null,2));
