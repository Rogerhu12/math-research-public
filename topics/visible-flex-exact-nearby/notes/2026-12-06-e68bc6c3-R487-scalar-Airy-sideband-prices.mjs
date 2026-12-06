import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {positiveTrial} from './2026-12-06-e68bc6c3-R487-46-positive-scalar-one-odd-label.mjs';
import {scalarOptics,phaseFromScalarOptics} from './2026-12-06-e68bc6c3-centered-scalar-two-turn-optical-observer.mjs';

function airy(y){
 const S=2*y**1.5/3;
 if(S<10){
  const c=[.35502805388781723926,.258819403792806798405,0];
  for(let j=3;j<100;j++)c[j]=-c[j-3]/(j*(j-1));
  let f=0,df=0;
  for(let j=c.length-1;j>=0;j--){df=df*y+f;f=f*y+c[j];}
  return [f,df];
 }
 let u=1,e=1,o=0,ep=0,op=0;
 for(let j=1;j<=14;j++){u*=(6*j-5)*(6*j-1)/(72*j*S);
  const signed=(Math.floor(j/2)%2?-1:1)*u;
  if(j%2){o+=signed;op-=j*signed/S;}else{e+=signed;ep-=j*signed/S;}
 }
 const sn=Math.sin(S+Math.PI/4),cs=Math.cos(S+Math.PI/4),f=sn*e-cs*o,ds=cs*e+sn*ep+sn*o-cs*op,g=1/(Math.sqrt(Math.PI)*y**.25);
 return [g*f,g*(Math.sqrt(y)*ds-f/(4*y))];
}
export function collectWeakCoefficients({side,edge,x,field,trace,angles},modes=12){
 const N=angles.length,C=[],S=[];
 for(let j=0;j<=modes;j++){C[j]=angles.map(t=>Math.cos(3*j*t)/N);S[j]=angles.map(t=>Math.sin(3*j*t)/N);}
 function row(h,r){
  const out=[];
  for(let j=0;j<=modes;j++){
   let a=0,b=0;
   for(let i=0;i<N;i++){
    const l=h[0][i],p=h[1][i];
    a+=l*C[j][i];b+=(-l*l+r*p*p+h[2][i])*C[j][i]+r*3*j*p*S[j][i];
   }out.push(a,b);
  }return out;
 }
 const root=row([trace.l1,new Float64Array(N),trace.p0],0);
 return {side,edge,x:[0,...x],rows:[root,...field.map((v,i)=>row(v,x[i]))]};
}
function basis(data,n,distorted){
 const {x,rows}=data,a=n**(2/3),v=Math.sqrt(Math.PI)*n**(1/6),f=[],df=[];
 if(!distorted){
  for(const y of x){const [A,B]=airy(a*y);f.push(v*A);df.push(v*a*B);}
  return {f,df};
 }
 const [A,B]=airy(0);f.push(v*A);df.push(v*a*B);
 let p=df[0]-rows[0][0]*f[0];
 for(let i=1;i<x.length;i++){
  const h=x[i]-x[i-1],r=(x[i]+x[i-1])/2,l=(rows[i][0]+rows[i-1][0])/2;
  const w2=n*n*r+(rows[i][1]+rows[i-1][1])/2,w=Math.sqrt(Math.abs(w2)),z=w*h;
  const sn=w?(w2>=0?Math.sin(z):Math.sinh(z))/w:h,cs=w2>=0?Math.cos(z):Math.cosh(z),prev=f[i-1];
  f.push(cs*prev+sn*(l*prev+p));
  p=cs*p+sn*(-(w2+l*l)*prev-l*p);
  df.push(p+rows[i][0]*f[i]);
 }return {f,df};
}
export function matrixRows(data,distorted=false,ns=[24,48,96,192,384,768],bands=12){
 const {x,rows,edge}=data,cache=new Map(),result=[];
 const get=n=>{if(!cache.has(n))cache.set(n,basis(data,n,distorted));return cache.get(n);};
 for(const n of ns){
  const U=get(n),last=x.length-1,xc=x[last],yu=U.f[last]*xc**.25,yp=U.df[last]/(n*xc**.25)+U.f[last]/(4*n*xc**1.25);
  let phase=Math.atan2(yu,yp)-2*n*xc**1.5/3-Math.PI/4;phase-=2*Math.PI*Math.round(phase/(2*Math.PI));
  const observed=[],cutFractions=[x[1]/edge,.015,.03,.07,.15,.35,.65,x[last]/edge],ids=cutFractions.map(t=>x.findIndex(r=>r>=t*edge));ids[0]=1;ids[ids.length-1]=last;
  const signedBands=[];
  for(let j=distorted?1:0;j<=bands;j++){
   const m=n+3*j,V=get(m),ix=2*j,root=rows[0][ix];let acc=0,h0=0,entry=0,before=0,cost=0;const part=[];
   for(let i=1;i<=last;i++){
    const t=x[i],s=2*t**1.5/3,l=m-n,c=Math.cos(l*s),d=Math.sin(l*s);
    const g=U.f[i]*V.f[i]-c/(2*Math.sqrt(t)),gp=U.df[i]*V.f[i]+U.f[i]*V.df[i]+c/(4*t**1.5)+l*d/2;
    const a=rows[i][ix]-root, h=gp*a+g*rows[i][ix+1];
    if(i===1)entry=a*g;else acc+=(x[i]-x[i-1])*(h+h0)/2;
    cost=(acc+entry-a*g)*Math.sqrt(n*m);h0=h;
    if(i>1&&ids.includes(i)){part.push(cost-before);before=cost;}
   }observed.push(cost);if(j<3)signedBands.push({j,values:part});
  }
  result.push({n,radialAmplitude:Math.hypot(yu,yp),radialPhaseShift:phase,values:observed,cutFractions,signedBands});
 }return result;
}
export async function observe({angles=256,parts=6,radialSamples=3072,firstFraction=.001,width=null}={}){
 const transform=width===null?null:(data=>{const dv=new DataView(new ArrayBuffer(8));dv.setFloat64(0,width);data.knots[27][3]=dv.getBigUint64(0).toString(16).padStart(16,'0');return data;});
 const [{K,T},rec]=await Promise.all([positiveTrial(transform),readFile(new URL('./2026-12-06-e68bc6c3-R487-46-positive-scalar-receipt.json',import.meta.url),'utf8').then(JSON.parse)]);
 const src=rec.oddLabel,L=2*Math.PI/3,H=x=>src.phase.coefficients.reduce((s,v,j)=>s+v*Math.sin(3*(j+1)*x),x);
 const opt=scalarOptics(K,T,{angles,parts,harmonics:32,tableOnly:true,timeWindow:width===null?[4.665,6.24]:[5,6.2310]});
 opt.summary={T:-src.phase.rho*L/2,omega:src.phase.rho};opt.h1=opt.angle.map(H);
 opt.h0=opt.angle.map((_,j)=>{const i=j*256/angles;return (H(src.x[i]*L)-H((i?src.x[256-i]-1:src.x[0])*L))/2;});
 const matrices=[];
 const phase=phaseFromScalarOptics(opt,[.002,.0008,.00025],{side:width===null?undefined:1,radialSamples,firstFraction,lastFraction:.998,onAirySlices:state=>{
  const d=collectWeakCoefficients(state);matrices.push({side:d.side,cut:[d.x[1],d.x.at(-1)],free:matrixRows(d),radialMean:matrixRows(d,true)});
 }});
 return {angles,parts,radialSamples,firstFraction,width,phase,matrices};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(await observe(JSON.parse(process.argv[2]||'{}'))));
