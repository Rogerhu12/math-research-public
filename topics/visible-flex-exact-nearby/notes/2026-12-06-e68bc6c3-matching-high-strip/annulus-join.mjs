import fs from "node:fs";
import path from "node:path";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const {S,interval:I,add,mul,minimum}=fixed,dir=process.argv[2],raw=fs.readdirSync(dir).filter(f=>f.endsWith(".json")).map(n=>JSON.parse(fs.readFileSync(path.join(dir,n)))),ordered=raw.sort((a,b)=>a.first-b.first);
if(!ordered.length||ordered[0].first!==0||ordered.at(-1).end!==ordered[0].total||ordered.some(r=>r.trial!==ordered[0].trial||r.geometry!==ordered[0].geometry||r.total!==ordered[0].total)||ordered.some((p,i)=>i&&p.first!==ordered[i-1].end))throw Error("index gap");
const groups=ordered.flatMap(v=>v.group).sort((a,b)=>b.l-a.l),val=n=>[BigInt(n),BigInt(n)],upper=x=>[x[1],x[1]];
let p=I(0),mass=I(0),cross=I(0),adm=I(100)[1],right=1.4868254106783447,total=0;const trace=[];
for(const g of groups){if(g.r!==right)throw Error("radial gap");right=g.l;
 const apply=(m,d)=>upper(add(mul(val(m),p),val(d)));
 const c=g.cases.find(([cap,m,d])=>apply(m,d)[1]<=I(cap)[0]);if(!c)throw Error("cap exhaustion near "+g.l+" incoming "+p[1]+" group "+JSON.stringify(g.cases.at(-1)));
 const [cap,m,d,im,id,cm,cd,amin]=c,pl=apply(m,d);
 mass=upper(add(mass,apply(im,id)));cross=upper(add(cross,apply(cm,cd)));adm=minimum(adm,BigInt(amin));trace.push([g.l,String(pl[1]),cap]);p=pl;total+=g.leaves;
}
if(right!==.03523841480773983||!(p[1]<I(".001")[0]&&adm>0n))throw Error("range");
console.log(JSON.stringify({trial:ordered[0].trial,geometry:ordered[0].geometry,from:right,to:groups[0].r,groups:groups.length,leaves:total,qRight:"0",qLeft:String(p[1]),integralRhoP:String(mass[1]),overlapIntegralRhoP:String(cross[1]),minAdmissible:String(adm),numeratorFloor:"0.000000001",scale:String(S),trace}));
