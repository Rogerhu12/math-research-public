import fs from "node:fs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const [file,sgArg]=process.argv.slice(2),sig=Number(sgArg),rows=JSON.parse(fs.readFileSync(file));
if(![-1,1].includes(sig)||rows.length!==596)throw Error("scalar material domain");
const {S,interval:I,rational:R,add,sub,mul,div,minimum}=fixed;
function X(x){const d=new DataView(new ArrayBuffer(8));d.setFloat64(0,x);const t=d.getBigUint64(0),e=Number((t>>52n)&2047n),v=t&((1n<<52n)-1n),n=(t>>63n?-1n:1n)*(v+(e?1n<<52n:0n)),p=e?e-1075:-1074;return p<0?R(n,1n<<BigInt(-p)):R(n<<BigInt(p),1);}
let early=I(0),late=I(0),ref=[I(0),I(0),I(0)];
for(let i=0;i<rows.length;i++){const row=rows[i];if(row[0]!==i||i&&row[1]!==rows[i-1][2])throw Error("domain");if(i<396)early=add(early,sub(X(row[3]),X(row[4])));else {late=add(late,sig===-1?X(row[3]):mul(-1,X(row[4])));ref=ref.map((q,j)=>add(q,mul(-sig,X(row[5][j]))));}}
const bern=[ref[0],sub(mul(2,ref[1]),div(add(ref[0],ref[2]),2)),ref[2]],r=bern.reduce((n,x)=>minimum(n,x[0]),S),gain=sub(add(add(early,late),[r,r]),I(".0000000000002"));
console.log(JSON.stringify({sign:sig,first:rows[396][1],end:rows.at(-1)[2],early:String(early[0]),late:String(late[0]),referenceLower:String(r),scalarGainLower:String(gain[0]),scale:String(S)}));
