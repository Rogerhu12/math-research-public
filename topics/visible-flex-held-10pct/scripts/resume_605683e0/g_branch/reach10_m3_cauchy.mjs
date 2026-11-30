// Periodic Gauss-Codazzi evolution on the first analytic segment of the physical shoulder.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
import {createHash} from 'node:crypto';
const here=path.dirname(fileURLToPath(import.meta.url));
const [designFile,destination]=process.argv.slice(2);
if (!destination) throw Error('Usage: node reach10_m3_cauchy.mjs compact-shoulder.json NEW_OUTPUT_JSON');
const cfg=JSON.parse(fs.readFileSync(path.join(here,'reach10-m3-profile.json')));
const delta=JSON.parse(fs.readFileSync(designFile)).levels.at(-1).delta;
const rational=word=>{const [a,b=1]=word.split('/').map(Number);return a/b;};
const [start,v,referenceLength]=cfg.multistage_flat.up[0].map(rational);
assert.equal(start,0);
const length=referenceLength*delta/.06,eta=rational(cfg.multistage_flat.eta);
function geometry(s) {
  const t=s/length, x=t/eta;
  assert(t>=0 && x<=1);
  const velocity=v*(t**3/eta**2-t**4/(2*eta**3))/(1-eta);
  const radius=1+length*v*(t**4/(4*eta**2)-t**5/(10*eta**3))/(1-eta);
  const acceleration=v*(3*x*x-2*x*x*x)/(length*(1-eta));
  return [radius,velocity,-acceleration/radius];
}
function initial(coeff,N) {
  const period=2*Math.PI/3,field=new Float64Array(2*N);
  function at(phi) {
    let rho=1,u=phi;
    for(let j=0;j<coeff.length;j++){
      const m=3*(j+1),c=(1-m*m)*coeff[j];
      rho+=c*Math.cos(m*phi);
      u+=c*Math.sin(m*phi)/m;
    }
    return [u,rho];
  }
  for(let i=0;i<N;i++){
    let lo=0,hi=period;
    for(let j=0;j<50;j++){
      const mid=(lo+hi)/2;
      if(at(mid)[0]<i*period/N)lo=mid;else hi=mid;
    }
    field[i]=1/at((lo+hi)/2)[1];
  }
  return field;
}
function evolve(coeff,N,step) {
  const h=2*Math.PI/(3*N), through=.0035;
  const count=Math.round(through/step),ds=through/count;
  const field=initial(coeff,N);
  const [P,A,B,C,D,T]=Array.from({length:6},()=>new Float64Array(2*N));
  const diff=(u,i,off)=>(u[(i-2+N)%N+off]-8*u[(i-1+N)%N+off]+
    8*u[(i+1)%N+off]-u[(i+2)%N+off])/(12*h);
  function rhs(s,y,out) {
    const [r,vr,K]=geometry(s);
    for(let i=0;i<N;i++){
      if(!(y[i]>0 && Number.isFinite(y[i]+y[N+i])))throw Error('Angular curvature chart lost');
      P[i]=(K+y[N+i]*y[N+i])/y[i];
    }
    for(let i=0;i<N;i++){
      out[i]=(diff(y,i,N)+vr*(P[i]-y[i]))/r;
      out[N+i]=(diff(P,i,0)-2*vr*y[N+i])/r;
    }
  }
  const rows=[];
  for(let j=0;j<=count;j++){
    const s=j*ds;
    if(j%Math.round(.00025/ds)===0){
      const [,,K]=geometry(s),k=field[N/2],q=field[N+N/2];
      rows.push({s,K,k,q,p:(K+q*q)/k});
    }
    if(j===count)break;
    rhs(s,field,A);
    for(let i=0;i<T.length;i++)T[i]=field[i]+ds*A[i]/2;
    rhs(s+ds/2,T,B);
    for(let i=0;i<T.length;i++)T[i]=field[i]+ds*B[i]/2;
    rhs(s+ds/2,T,C);
    for(let i=0;i<T.length;i++)T[i]=field[i]+ds*C[i];
    rhs(s+ds,T,D);
    for(let i=0;i<T.length;i++)field[i]+=ds*(A[i]+2*B[i]+2*C[i]+D[i])/6;
  }
  return {N,step:ds,rows};
}
const coreSource=fs.readFileSync(path.join(here,'reach10_cores.mjs'),'utf8');
const a=coreSource.indexOf('const candidates='),b=coreSource.indexOf('];',a);
assert(a>=0 && b>a);
const candidate=JSON.parse(coreSource.slice(a+'const candidates='.length,b+1)).find(c=>c.g==='145000000000');
const cores={R134_G145:candidate.numerators.map(c=>Number(c)/1e12),
  quintic:[7/48,-2/105,1/320,-1/2574,1/40320]};
const data={scope:'Finite periodic Cauchy evolution at the actual prescribed core',delta,levels:{}};
for(const [name,coeff] of Object.entries(cores)){
  data.levels[name]=[[128,1e-5],[256,1e-5],[512,5e-6],[1024,2.5e-6]].map(([n,ds])=>evolve(coeff,n,ds));
}
const bytes=JSON.stringify(data,null,2)+'\n';
fs.writeFileSync(destination,bytes,{flag:'wx'});
console.log(createHash('sha256').update(bytes).digest('hex'));
