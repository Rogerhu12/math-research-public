import fs from "node:fs";
import path from "node:path";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const [dir,firstArg="93",endArg="922",output,terminal="0"]=process.argv.slice(2);
if(!dir)throw Error("gate-budget.mjs CHECK-DIRECTORY FIRST END [WEIGHT-OUTPUT]");
const first=Number(firstArg),end=Number(endArg),rows=[];
for(let j=first;j<end;j+=8){
 const k=Math.min(end,j+8),file=path.join(dir,"gate-piece-"+j+"-"+k+".jsonl");
 const part=fs.readFileSync(file,"utf8").trim().split("\n").map(z=>JSON.parse(z));
 for(let i=j;i<k;i++)if(!part.some(r=>r.j===i))throw Error("missing base interval "+i);
 if(part.some(r=>r.j<j||r.j>=k))throw Error("part range");
 rows.push(...part);
}
rows.sort((a,b)=>a.y0-b.y0);
for(let i=0;i<rows.length;i++)if(!(rows[i].y0<rows[i].y1)||(i&&rows[i-1].y1!==rows[i].y0))throw Error("radial coverage "+i);
const {S,interval:I,rational:R,add,sub,mul,div}=fixed;
function X(x){const d=new DataView(new ArrayBuffer(8));d.setFloat64(0,x);const u=d.getBigUint64(0),e=Number((u>>52n)&2047n),v=u&((1n<<52n)-1n),sign=u>>63n?-1n:1n;
 const m=(e?v+(1n<<52n):v)*sign,k=e?e-1075:-1074;
 return k<0?R(m,1n<<BigInt(-k)):R(m<<BigInt(k),1);}
const cap=I(".01"),margin=I(".000000001"),pad=I(".0000000000001"),tiny=I(".000000000000001");
let dr=I(terminal),minF=S,minA=S,leaves=0;const weights=[[rows.at(-1).y1,String(dr[1])]];
for(let i=rows.length-1;i>=0;i--){
 const r=rows[i],h=sub(X(r.y1),X(r.y0)),ad=sub(X(r.aD),pad),low=sub(X(r.low),pad);
 const B=add(add(X(r.B1),mul(X(r.B2),cap)),add(mul(X(r.B3),mul(cap,cap)),pad));
 const den=sub(ad,mul(h,B));
 if(!(ad[0]>0n&&den[0]>0n&&h[0]>0n))throw Error("step denominator "+i);
 const force=sub(margin,low),source=[0n,force[1]>0n?force[1]:0n];
 let dl=div(add(mul(ad,dr),mul(h,source)),den)[1]+tiny[1];
 if(dl<dr[1])dl=dr[1]+tiny[1];
 const L=[dl,dl],slope=div(sub(L,dr),h),signed=sub(add(low,mul(ad,slope)),mul(B,L)),apos=sub(sub(X(r.amin),L),pad);
 if(!(dl<cap[0]&&signed[0]>0n&&apos[0]>0n))throw Error("failed corrected comparison "+r.j+" "+String(dl)+" "+String(signed[0]));
 if(signed[0]<minF)minF=signed[0];if(apos[0]<minA)minA=apos[0];
 weights.push([r.y0,String(dl)]);dr=L;leaves++;
}
if(output)fs.writeFileSync(output,JSON.stringify(weights.reverse()));
console.log(JSON.stringify({first,end,leaves,z0:rows[0].y0,z1:rows.at(-1).y1,addedAtLeft:dr[1].toString(),
 signedFractionLower:minF.toString(),admissibilityLower:minA.toString(),scale:S.toString()}));

