import fs from "node:fs";
import path from "node:path";
import {fixed} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
const {S,interval:I,rational:R,add,sub,mul,div,minimum}=fixed,dir=process.argv[2],limits=JSON.parse(fs.readFileSync(process.argv[3]));
const fixedVal=x=>[BigInt(x),BigInt(x)],hi=v=>[v[1],v[1]],fi=x=>{const b=new DataView(new ArrayBuffer(8));b.setFloat64(0,x);let n=b.getBigUint64(0),e=Number(n>>52n&2047n),m=(n&((1n<<52n)-1n))+(e?1n<<52n:0n),k=e?e-1075:-1074;if(n>>63n)m=-m;return k<0?R(m,1n<<BigInt(-k)):R(m<<BigInt(k),1);};
const parts=fs.readdirSync(dir).filter(k=>k.endsWith(".json")).map(k=>JSON.parse(fs.readFileSync(path.join(dir,k)))).sort((a,b)=>a.first-b.first);
if(parts.length!==6||parts[0].first!==0||parts.at(-1).end!==parts[0].total||parts.some((q,i)=>q.trial!==limits.sha||q.geometry!=="544524763fbe56c572803e27e60ef96bb9c4e841ae6ca3cd5372133449d0fb15"||q.leftBoundary!==parts[0].leftBoundary||q.rightBoundary!==parts[0].rightBoundary||q.total!==parts[0].total||i&&q.first!==parts[i-1].end)||!(limits.B<25&&limits.lim===.15))throw Error("six qualified prior transfer parts");
const groups=parts.flatMap(p=>p.group).sort((a,b)=>b.l-a.l),caps=[".0004",".0006",".001",".002",".003",".005",".008",".012"],C2=I(45),C3=I(10),rho=I(9),extended=[],trace=[];
let p=I(0),mass=I(0),cross=I(0),adm=100n*S,right=parts[0].rightBoundary,leaves=0;
for(const g of groups){if(g.r!==right||g.r<=g.l)throw Error("radial gap");right=g.l;const h=sub(fi(g.r),fi(g.l));
 const apply=(m,d)=>hi(add(mul(fixedVal(m),p),fixedVal(d)));
 let line=g.cases.find(q=>apply(q[1],q[2])[1]<=I(q[0])[0]),F=I(1),correct=I(0),cap;
 if(line)cap=line[0];else{
  if(g.r>limits.lim)throw Error("extension needed beyond priced region "+g.r);
  line=g.cases.at(-1);const P0=I(line[0]),M=fixedVal(line[1]);
  for(const trial of caps){const P=I(trial);if(P[0]<=P0[1])continue;const D=sub(P,P0),C=add(mul(C2,D),mul(C3,mul(D,add(P,P0)))),den=sub(1,mul(C,mul(M,h)));
   if(den[0]<=0n)continue;const lift=hi(div(1,den)),charge=mul(rho,D),pl=hi(mul(lift,apply(line[1],line[2])));
   if(pl[1]<=P[0]&&BigInt(line[7])>charge[1]){cap=trial;F=lift;correct=charge;extended.push({l:g.l,r:g.r,P0:line[0],P:trial,F:String(F[1])});break;}
  }if(!cap)throw Error("extended cap exhaustion at "+g.l+" incoming "+p[1]);
 }
 const [_c,m,d,im,id,cm,cd,amin]=line,pl=hi(mul(F,apply(m,d)));
 mass=hi(add(mass,mul(F,apply(im,id))));cross=hi(add(cross,mul(F,apply(cm,cd))));adm=minimum(adm,BigInt(amin)-correct[1]);p=pl;leaves+=g.leaves;trace.push([g.l,String(p[1]),cap]);
}
if(right!==parts[0].leftBoundary||adm<=0n)throw Error("left boundary guard");console.log(JSON.stringify({trial:parts[0].trial,geometry:parts[0].geometry,from:right,to:parts[0].rightBoundary,leaves,groups:groups.length,extended,qRight:"0",qLeft:String(p[1]),minAdmissible:String(adm),integralRhoP:String(mass[1]),overlapIntegralRhoP:String(cross[1]),scale:String(S),trace}));
