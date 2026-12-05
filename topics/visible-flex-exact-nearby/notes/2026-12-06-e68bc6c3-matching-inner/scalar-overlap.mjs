import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {readTrial,makeLibrary} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
const [dir,rootDir]=process.argv.slice(2);
if(!rootDir) throw Error("scalar-overlap.mjs SCALAR-PIECES RESAMPLED-ROOTS");
const fees=JSON.parse(fs.readFileSync(new URL("./overlap-fees.json",import.meta.url)));
function costAggregate(a,sig,first=0,expected=436){const F=fixed,{S,interval:I,rational:R,add,sub,mul,div,minimum,maximum}=F;
const X=x=>{const d=new DataView(new ArrayBuffer(8));d.setFloat64(0,x);const t=d.getBigUint64(0),exp=Number(t>>52n&2047n),v=t&((1n<<52n)-1n),n=(t>>63n?-1n:1n)*(v+(exp?1n<<52n:0n)),e=exp?exp-1075:-1074;return e<0?R(n,1n<<BigInt(-e)):R(n<<BigInt(e),1);};let early=I(0),late=I(0),ref=[I(0),I(0),I(0)],i=first;for(const row of a.slice().sort((a,b)=>a[0]-b[0])){if(row[0]!==i++)throw Error("sequence");if(row[0]<396){early=add(early,sub(X(row[3]),X(row[4])));}else{late=add(late,sig===-1?X(row[3]):mul(-1,X(row[4])));ref=ref.map((x,j)=>add(x,mul(-sig,X(row[5][j]))));}}if(i!==expected)throw Error("end");
const bern=[ref[0],sub(mul(2,ref[1]),div(add(ref[0],ref[2]),2)),ref[2]],r=bern.reduce((n,x)=>minimum(n,x[0]),S);let gain=add(add(early,late),[r,r]);if(first===0)gain=sub(gain,I(".0000000000002"));const fee=BigInt(sig===-1?fees.minus:fees.plus);return {sg:sig,first,end:i,early:String(early[0]),late:String(late[0]),referenceLower:String(r),gain:String(gain[0]),surplus:String(gain[0]-fee),bernstein:bern.map(x=>x.map(String)),scale:String(S)};}
const out={};
for(const sg of [-1,1]){
 const selected=fs.readdirSync(dir).filter(f=>f.match(new RegExp("^s"+sg+"-[0-9]+-[0-9]+\\.json$")));
 const all=selected.flatMap(f=>JSON.parse(fs.readFileSync(path.join(dir,f)))).sort((a,b)=>a[0]-b[0]);
 if(all.length!==436)throw Error("incomplete");
 const budget=costAggregate(all,sg);if(BigInt(budget.surplus)<=0n)throw Error("failed crossing");
 out[sg]={...budget,rowsSHA256:crypto.createHash("sha256").update(JSON.stringify(all)).digest("hex")};
}
const {interval:I,add,sub,mul,div,minimum}=fixed,L=makeLibrary(),p=["m","zero","p"].map(t=>L.fi(readTrial(path.join(rootDir,t+"-0.json.gz"))[0].P[2])),d=div(sub(p[2],p[0]),2),u=sub(div(add(p[0],p[2]),2),p[1]),slope=mul(8,[minimum(d[0],add(d,u)[0]),minimum(d[0],add(d,u)[0])]);
if(!(slope[0]>I(".0000061757")[1]))throw Error("pressure derivative");
out.rim={pressureFourth:p.map(row=>row.map(String)),derivativeLower:String(slope[0]),scale:String(fixed.S)};
console.log(JSON.stringify(out,null,2));
