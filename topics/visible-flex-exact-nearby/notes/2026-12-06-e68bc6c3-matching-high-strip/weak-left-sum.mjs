import fs from "node:fs";
const [gaugeFile,rootFile,...partFiles]=process.argv.slice(2);
const read=name=>JSON.parse(fs.readFileSync(name)),gauge=read(gaugeFile),root=read(rootFile),parts=partFiles.map(read).sort((a,b)=>a.part-b.part);
if(!parts.length||parts.length!==parts[0].parts||parts.some((v,i)=>v.part!==i||v.which!==parts[0].which||v.parts!==parts.length))throw Error("weak part cover");
const groups=parts.flatMap(v=>v.groups),trace=gauge.trace.slice().sort((a,b)=>a[0]-b[0]),ell=parts[0].ell,hi=x=>x*(1+5e-12)+1e-24;
const initial=.949e-6,rootOsc=.61e-6,a0lo=1.14981193481480,a0hi=1.14981193481483,negative=[-.04726647973123653,-.04726533032148238];
let E=initial,Lin=0,T=0,V=0,center=0,radius=0,minA=100,inv=0,prev=parts[0].from,count=0;
for(const z of groups){
 if(z.l!==prev||!(z.r>z.l)||z.inv<0)throw Error("weak radial gap");
 const i=trace.findLastIndex(p=>p[0]<=z.l);
 if(i<0)throw Error("missing prior gauge node");
 const P=hi(Number(trace[i][1])/1e30),v0=[E,1,P],v2=[E*E,E,E*P,1,P,P*P],dot=(a,b)=>hi(a.reduce((r,x,i)=>r+x*b[i],0));
 Lin=hi(Lin+dot(z.linear,v0));T=hi(T+dot(z.T,v2));V=hi(V+dot(z.V,v0));E=hi(E+z.inc[0]+P*z.inc[1]);center+=z.center;radius+=z.error+3e-15*(1+Math.abs(z.center));minA=Math.min(minA,z.minA);inv=Math.max(inv,z.inv);prev=z.r;count+=z.n;
}
if(count!==parts[0].n||prev!==parts[0].to||!(minA>0&&inv>0)||root.cells!==396||root.M!==32||root.y1!==.04000786875623167)throw Error("coverage or geometry");
const normalL=hi(Lin/a0lo),energy=hi(((Math.sqrt(T)+Math.sqrt(T+4*V))/2)**2),nonlinear=hi(2*inv*energy/(ell*a0lo)),rootFee=hi(.040008*4/1.14**2*rootOsc/a0lo),rimFee=hi(.493207*.10920409e-6/3.14159265/a0lo+1e-12),fee=normalL+nonlinear+rootFee+rimFee+4e-12;
const jl=(Number(root.J0[0])+Number(root.J[0]))/1e30-1e-14,jh=(Number(root.J0[1])+Number(root.J[1]))/1e30+1e-14,
 cl=center-radius+jl-2e-12,ch=center+radius+jh+2e-12;
if(!(ch<0&&cl<ch))throw Error("signed reference");
console.log(JSON.stringify({band:parts[0].which,cells:count,initial,epsilonMax:E,Lin,T,V,minA,inv,annulusCenter:center,annulusError:radius,rootJ:root.J,rimJ:root.J0,linear:normalL,nonlinear,rootFee,rimFee,proxy:[cl/a0lo,ch/a0hi],d1:[cl/a0lo-fee-negative[1],ch/a0hi+fee-negative[0]]}));
