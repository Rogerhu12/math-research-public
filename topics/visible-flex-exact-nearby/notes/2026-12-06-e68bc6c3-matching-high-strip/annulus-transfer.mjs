import fs from "node:fs";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const {S,interval:I,rational:R,add,sub,mul,div,square,maximum,minimum}=fixed;
const [path,sa,ea]=process.argv.slice(2),first=Number(sa),end=Number(ea);
const rows=fs.readFileSync(path,"utf8").trim().split("\n").map(JSON.parse).sort((a,b)=>b.y0-a.y0);
const seen=new Set(rows.map(z=>z.j));
for(let k=first;k<end;k++)if(!seen.has(k))throw Error("missing index "+k);
if(seen.size!==end-first)throw Error("extraneous leaf");
for(let i=1;i<rows.length;i++)if(rows[i].y1!==rows[i-1].y0)throw Error("leaf gap");
function X(x){const v=new DataView(new ArrayBuffer(8));v.setFloat64(0,x);const u=v.getBigUint64(0),e=Number((u>>52n)&2047n),f=u&((1n<<52n)-1n),m=(e?f+(1n<<52n):f)*(u>>63n?-1n:1n),p=e?e-1075:-1074;return p<0?R(m,1n<<BigInt(-p)):R(m<<BigInt(p),1);}
const caps=[".000000001",".000000003",".00000001",".00000003",".0000001",".0000003",".000001",".000003",".00001",".00003",".0001",".0003"];
const hi=x=>[x[1],x[1]],fixedString=z=>z[1].toString(),C=I(".00000001"),pad=I(".0000000001"),goal=I(".000000001"),tiny=I(".000000000000001");
const bounds=rows.map(v=>({z:v,h:sub(X(v.y1),X(v.y0)),a:sub(X(v.adr),pad),l:sub(X(v.low),pad),b:[v.b1r,v.b2r,v.b3r].map(z=>add(X(z),C)),r:add(X(v.rh),pad),amin:sub(X(v.amin),pad)}));
const group=[];
for(let j=0;j<bounds.length;j+=96){const set=bounds.slice(j,j+96),cases=[];
 for(const c of caps){const P=I(c),acc=[I(1),I(0)],mass=[I(0),I(0)],cross=[I(0),I(0)];let adm=I(100)[0];let feasible=true;
  for(const v of set){const [b1,b2,b3]=v.b,B=add(b1,add(mul(b2,P),mul(b3,square(P)))),den=sub(v.a,mul(v.h,B));
   if(!(v.h[0]>0n&&v.a[0]>0n&&B[0]>=0n&&den[0]>0n)){feasible=false;break;}
   const m=hi(div(v.a,den)),f=hi(add(div(mul(v.h,[0n,maximum(0n,sub(goal,v.l)[1])]),den),tiny));
   acc[0]=hi(mul(m,acc[0]));acc[1]=hi(add(mul(m,acc[1]),f));
   if(!(m[0]>=S&&f[0]>=0n))throw Error("monotonicity");
   const hr=mul(v.h,v.r);for(let k=0;k<2;k++){mass[k]=hi(add(mass[k],mul(hr,acc[k])));if(v.z.y0<.08040&&v.z.y1>.03999)cross[k]=hi(add(cross[k],mul(hr,acc[k])));}
   adm=minimum(adm,sub(v.amin,mul(v.r,P))[0]);
  }
  if(feasible&&adm>0n)cases.push([c,...acc.map(fixedString),...mass.map(fixedString),...cross.map(fixedString),adm.toString()]);
 }
 if(!cases.length)throw Error("no admissible cap "+set[0].z.j);
 group.push({l:set.at(-1).z.y0,r:set[0].z.y1,leaves:set.length,cases});
}
console.log(JSON.stringify({first,end,leaves:rows.length,group}));
