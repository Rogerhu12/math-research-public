import fs from "node:fs";
import path from "node:path";
import crypto from "node:crypto";
import {gunzipSync} from "node:zlib";
import {fixed,profileFour} from "../2026-12-06-e68bc6c3-matching-pulse-metric-jets.mjs";
import {makeLibrary,requireSHA256} from "../2026-12-06-e68bc6c3-matching-pulse-center/common.mjs";
import {library} from "./metric-library.mjs";
const [file,geom,which="outer",partArg="0",partsArg="1"]=process.argv.slice(2),part=Number(partArg),parts=Number(partsArg);
const raw=gunzipSync(fs.readFileSync(file)),G=JSON.parse(fs.readFileSync(geom)),o=JSON.parse(raw),sh=crypto.createHash("sha256").update(raw).digest("hex");
if(sh!=="423175883ba0b608921047f4f66b84a1a6423b182073dfb7e76db791f239414e"||String(G.knots)!=="-0.0625,-0.03125,0")throw Error("anchor identification");
const L0=makeLibrary(),M=library(-.0625,30000),shift=fixed.rational(-1,3200),tab=G.tables[0].map(t=>t.map(w=>w.map(BigInt)));
const L={...L0,metricLocal:(t,l,r)=>M.metricLocal(t,fixed.add(l,shift),fixed.add(r,shift))};
const y1=.04000786875623167+.0003125,lower=(which==="outer"?.08:.045)+.0003125,upper=(which==="outer"?.5:.56)+.0003125;
if(!["outer","broad"].includes(which)||!Number.isInteger(part)||!Number.isInteger(parts)||part<0||part>=parts)throw Error("weak endpoint arguments");
const nodes=o.nodes[0],curve=o.weightCurves[0],val=x=>x,inter=(a,y,fn)=>{let i=0,j=a.length-1;while(j-i>1){const k=(i+j)>>1;if(fn(a[k])<=y)i=k;else j=k;}return i;};
const weight=y=>{let i=inter(curve,y,k=>k[0]),[a,w]=curve[i],[b,z]=curve[i+1],u=fixed.div(fixed.sub(L.fi(y),L.fi(a)),fixed.sub(L.fi(b),L.fi(a))),v=fixed.add(L.fi(w),fixed.mul(u,fixed.sub(L.fi(z),L.fi(w))));return Number(v[1])/1e30+1e-13;};
const X=[...new Set([y1,lower,upper,...o.Y,...curve.map(x=>x[0])].filter(y=>y>=y1&&y<=upper))].sort((a,b)=>a-b);
const nodeFor=X.slice(0,-1).map((a,i)=>inter(o.Y,(a+X[i+1])/2,val)),weights=X.map(y=>[y,weight(y)]),v={nodes,nodeFor,weights};
for(let j=0;j<X.length-1;j++)if(X[j]<o.Y[nodeFor[j]]||X[j+1]>o.Y[nodeFor[j]+1])throw Error("leaf crosses a Hermite break");
const common="../2026-12-06-e68bc6c3-matching-weak-first/",dig={"weak-leaves":"dcf17dd78fba02b24e1bb04557219613b1d95d16cad8935f20b6bb7f2a03fcdd","weak-projection":"9cc92826a800e0e4cac1c604216e01d18c400894fd3b87c719d1eab68a5b1ed6"};
function sub(name,fun){let s=fs.readFileSync(new URL(common+name+".mjs",import.meta.url),"utf8");requireSHA256(s,dig[name]);
s=s.replace('export ','').replaceAll('y1=.04000786875623167','y1='+String(y1)).replaceAll('bandL=.08,bandR=.5','bandL='+lower+',bandR='+upper).replaceAll('lower=.08,upper=.5','lower='+lower+',upper='+upper).replaceAll('Math.floor(j/5)','v.nodeFor[j]')
.replace('weight+rho*2.75903e-7','weight').replaceAll('r,grow,g:','r,grow,growSlope:a[1]*rho*(1+1e-12)+1e-14,g:').replaceAll('r,grow,g,','r,grow,growSlope:a[1]*rho*(1+1e-12)+1e-14,g,')
.replace('profileFour(yr,fI(1),fI(0))','profileFour(fix.add(yr,fix.rational(-1,3200)),fI(1),fI("-.0625"))').replaceAll('3.513769631','3.5142').replaceAll('3.513769640','3.5144');
return Function(s+';return '+fun)();}
const a=Math.floor((X.length-1)*part/parts),b=Math.floor((X.length-1)*(part+1)/parts),ids=Array.from({length:b-a},(_,i)=>a+i);
const leaves=sub("weak-leaves","weakLeaves")(v,L,tab,ids,1024),proxy=sub("weak-projection","weakProxy")(v,L,tab,fixed,profileFour,leaves,1024,24);
const out=[];
for(let ix=0;ix<leaves.length;ix+=24){
 const ls=leaves.slice(ix,ix+24),qs=proxy.slice(ix,ix+24),inc=[0,0],lin=[0,0,0],vee=[0,0,0],tee=[0,0,0,0,0,0];let C=0,E=0,inv=0,minA=100,prev=ls[0].l;
 for(let i=0;i<ls.length;i++){const z=ls[i],q=qs[i],h=(z.r-z.l)*(1+1e-12)+1e-16;if(z.l!==q.l||z.r!==q.r||z.l!==prev||!(z.grow>=0&&z.growSlope>=0&&Number.isFinite(z.growSlope)))throw Error("invalid affine width leaf "+z.j);
  prev=z.r;inc[0]+=h*z.grow;inc[1]+=h*z.growSlope;const [A,B]=inc,pol=[1,A,B],sq=[1,2*A,2*B,A*A,2*A*B,B*B];
  for(let k=0;k<3;k++){lin[k]+=h*z.g*pol[k];vee[k]+=h*z.eta2*z.E*pol[k];}
  for(let k=0;k<6;k++)tee[k]+=h*z.q*sq[k];inv=Math.max(inv,z.inv);minA=Math.min(minA,z.minA??100);C+=q.center;E+=q.error+2e-15*(1+Math.abs(q.center));
 }
 const inflate=a=>a.map(x=>x*(1+1e-12)+1e-24);out.push({l:ls[0].l,r:ls.at(-1).r,n:ls.length,inc:inflate(inc),linear:inflate(lin),V:inflate(vee),T:inflate(tee),center:C,error:E*(1+1e-12),inv,minA});
}
console.log(JSON.stringify({part,parts,which,from:X[0],to:X.at(-1),n:X.length-1,ell:upper-lower,groups:out}));
