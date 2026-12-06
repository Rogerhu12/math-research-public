import fs from "node:fs";
import crypto from "node:crypto";
const source=fs.readFileSync(new URL("../2026-12-05-a95a6ced-root-moment/gauss-design.mjs",import.meta.url),"utf8");
if(crypto.createHash("sha256").update(source).digest("hex")!=="a2563b1539504d88bc71d49fa9be9fcd3e49c47fa0d7e9492c9708e25a6aa8c3")throw Error("Gauss selection changed");
const high=source.slice(source.indexOf("function highCap"),source.indexOf("const o=JSON.parse"));
const data=JSON.parse(fs.readFileSync(new URL("../2026-12-05-a95a6ced-exact-384-mixed-cap-input.json",import.meta.url))).mixedNumerators.map(x=>x*2**-52);
function selectedMetric(atoms,cellCount,length){
 const om=5.65,c=.03734375,A=3.2235272023;const step=length/cellCount;
 const positive=x=>{if(x<=-.05)return 0;if(x>=.05)return x;const t=(x+.05)/.1;return .1*t**4*(2.5+t*(t-3));};
 const pulse=z=>z<-.07||z>3.3?0:positive(Math.sin(z));
 function K(y){const yy=Math.max(0,Math.min(1,(y-.005)/.395)),z=om*y;return .025*yy**3*(10+yy*(-15+6*yy))+(2/om)*(z<=1.6?Math.sin(z):pulse(z))+A*pulse(om*(y-c));}
 function control(z){
  if(z<=.002||z>=.310)return [0,0,0];
  let f=0,d=0,dd=0;for(const [r,w] of atoms){const v=Math.max(0,z-r);f+=w*v**3;d+=3*w*v*v;dd+=6*w*v;}
  if(z<=.185)return [f,d,dd];
  const t=(z-.185)/.125,x=1-t,cut=t>.5?x**5*(126+x*(-420+x*(540+x*(-315+70*x)))):1-t**5*(126+t*(-420+t*(540+t*(-315+70*t))));
  const dcut=-630*(t*x)**4/.125,ddcut=-2520*(t*x)**3*(1-2*t)/.125**2;
  return [f*cut,d*cut+f*dcut,dd*cut+2*d*dcut+f*ddcut];
 }
 function material(q){
  const [a,v,y,z,Y]=q,[f,df,ddf]=control(z),H=1/a+f,H1=-v+df,H2=a**3*K(y)+ddf;
  return {baseK:K(y),H,H1,H2,an:1/H,vn:-H1,Kn:H**3*H2,y:Y};
 }
 function velocity(q){const x=material(q),[a,v]=q,dy=x.H*a*a;return [v*dy,-x.baseK*a*dy,dy,x.H,1/x.H];}
 const plus=(v,d,x)=>v.map((p,j)=>p+x*d[j]);
 let q=[1.1498119348148124,.5670942281424102,0,0,0];const samples=[];
 for(let i=0;i<=cellCount;i++){
  const x=material(q),d0=q[2]>.65?Math.sqrt(.025):Math.sqrt(1-x.vn**2)/x.an;
  const d=x.Kn/d0**2;samples.push({a:x.an,v:x.vn,y:x.y,d0,d});
  const j1=velocity(q),j2=velocity(plus(q,j1,step/2)),j3=velocity(plus(q,j2,step/2)),j4=velocity(plus(q,j3,step));
  q=q.map((p,j)=>p+step*(j1[j]+2*j2[j]+2*j3[j]+j4[j])/6);
 }
 return {amplitude:A,samples};
}
const coarse=process.argv[2]==="coarse",resolution=coarse?[64,170,33]:[96,280,40];
for(const r of (coarse?[null,.002,.04,.09,.14,.17]:[null,.002,.09])){
 const sample=(a,v,n,x)=>selectedMetric(r===null?[]:[[r,.002]],n,x);
 const solve=Function("sampleR395Metric",high+";return highCap;")(sample);
 const z=solve(data,...resolution,0,5.5,.55,.035,0);
 console.log(JSON.stringify({r,rows:z.V.slice(1,17).map(n=>n/2),lastChange:z.err.at(-1)[0]}));
}
