import fs from "node:fs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const [file,side]=process.argv.slice(2),s=Number(side),a=JSON.parse("["+fs.readFileSync(file,"utf8").trim().split("\n").join(",")+"]").sort((a,b)=>a.t-b.t),{S,interval:I,rational:R,add,sub,mul,div,maximum,minimum}=fixed;
if(a.length!==17||a.some((z,i)=>z.t!==i/16||z.s!==s||!z.moment||z.moment.length!==2))throw Error("material anchor cover");
const mom=a.map(z=>z.moment.map(BigInt)),fee=I(".000199322264027"),bridge=I(".00001004677628"),neg=s===-1?I("-.04726533032148238"):I("-.04726647973123653"),rows=[];
for(let j=0;j<8;j++){const q=mom.slice(j*2,j*2+3),p=[q[0],sub(mul(2,q[1]),div(add(q[0],q[2]),2)),q[2]],lo=p.reduce((n,v)=>minimum(n,v[0]),100n*S),hi=p.reduce((n,v)=>maximum(n,v[1]),-100n*S),pos=s===-1?sub(sub(sub([lo,hi],fee),bridge),neg):sub(neg,add(add([lo,hi],fee),bridge));rows.push(pos[0]);}
const least=rows.reduce((a,b)=>minimum(a,b),S);console.log(JSON.stringify({s,anchors:a,controlsPaid:rows.map(String),endpointPrice:String(least),width:".00036",scale:String(S)}));if(least<=0n)throw Error("rim price");
