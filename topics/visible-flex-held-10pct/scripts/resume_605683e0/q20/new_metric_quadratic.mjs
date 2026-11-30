// Analytic second variation of the native 24-mode root, split flux and RK4 map at H=0.
// A pure first-order cos(2 theta) generates only the mean and cos(4 theta) at order two.
import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';
import {gunzipSync} from 'node:zlib';
import {PackedPointCache} from './packed_cache.mjs';

const [sourceName,cfgName,graphName,physicalName,outName]=process.argv.slice(2);
const source=path.resolve(sourceName), root=path.join(source,'repro/source-root');
process.env.VISIBLE_FLEX_SOURCE_ROOT=root;
const cache=path.join(root,'topics/large-amplitude-twist-flex/scripts');
process.env.CLOSING_TAIL_CACHE=cache;
const sha=buf=>createHash('sha256').update(buf).digest('hex');
const cfgBytes=fs.readFileSync(cfgName),graphBytes=fs.readFileSync(graphName);
if(sha(cfgBytes)!=='6d838a020a439d130010569986af80a980550bc4781219ede80044fecc94fa9b'
 || sha(graphBytes)!=='e84793443f7cb7a9f53a9da613e09cf825d9b26f40b65453ff9bb1bb73eee2e7')throw Error('Wrong physical metric or far graph');
const cfg=JSON.parse(cfgBytes);
const {createRecalibrationFactory}=await import(pathToFileURL(path.resolve(physicalName)));
const {subdividePhysical}=await import(pathToFileURL(path.join(source,'scripts/950f-tail-subdivision.mjs')));
const {integrationGrid}=await import(pathToFileURL(path.join(cache,'f6tail_cusp_grid.mjs')));
const {createSplitFluxMomentumTailEngine}=await import(pathToFileURL(path.join(cache,'f6tail_momentum_split_flux.mjs')));
const touched=new Set(),originalSet=PackedPointCache.prototype.set;
PackedPointCache.prototype.set=function(x,v){touched.add(this);return originalSet.call(this,x,v);};
function release(){for(const s of touched){s.blocks.clear();s.irregular.clear();}touched.clear();}
const cells=subdividePhysical(createRecalibrationFactory(cfg).assemble(),8,16).cells;
const graph0=JSON.parse(gunzipSync(graphBytes)).graphs;
if(cells.length!==1152||graph0.length!==1153)throw Error('Incomplete high-resolution far graph');
const far=Buffer.from(graph0.at(-1),'base64'),rt2=Math.sqrt(2),rt12=Math.sqrt(12);
function background(g,mu){
 const w=Math.exp(g.logw),W=Math.exp(2*g.logw),r=g.r,rx=g.drdx;
 return {w,W,E:1+W,r,sigma:rx/r,f:rt12*mu/(rt2*r**4*W),pref:rt2*r**3*rx*W/(rt12*mu)};
}
function variation(g,q,z){
 const p=-2*g.r**3*q/(rt2*g.w),L=g.f*z,k=L-2*p,U=-2*L+3*p;
 return {moment:((1+3*g.W)*k*k/2+g.E*k*2*p-g.E*p*p/2)/rt2,flux:g.E*U*k/rt2,p,L};
}
function derivative(Y,g){
 const quadratic=variation(g,Y[0],Y[1]),out=new Float64Array(6);
 for(let j=0;j<3;j++){
  const m=j===0?2:4,q=Y[2*j],z=Y[2*j+1],p=-m*g.r**3*q/(rt2*g.w);
  const L=g.f*z-(j===2?quadratic.moment:0);
  out[2*j]=g.sigma*((m*m-4)*q+rt2*g.w*L/g.r**3);
  out[2*j+1]=4*g.sigma*z+g.pref*m*(-m*L+(m*m-1)*p+(j===2?quadratic.flux:0));
 }
 return out;
}
const add=(y,d,h)=>Float64Array.from(y,(v,j)=>v+h*d[j]);
function parityCheck(profile,x,mu,z){
 const e=createSplitFluxMomentumTailEngine({modes:24,spacing:2,quadrature:384,orientation:1,mu,projectionFloor:.01});
 const g=background(profile(x),mu),v=variation(g,1,z),expect=derivative([1,z,0,0,0,0],g);
 const size=Math.max(1,Math.abs(v.L),Math.abs(v.p)),measure=[];
 for(const eps of [1e-3,5e-4,2.5e-4]){
  const h=eps/size, pair=[];
  for(const sign of [-1,1]){
   const y=new Float64Array(e.size);y[0]=sign*h;y[24]=sign*h*z;
   const rr=e.root(y,profile,x),out=e.rhs(y,profile,x,false,rr);
   pair.push([rr.L[2],out[1],out[25]]);
  }
  const got=pair[0].map((x,i)=>(x+pair[1][i])/(2*h*h));
  const target=[-v.moment,expect[4],expect[5]];
  const relative=got.map((x,i)=>Math.abs(x-target[i])/Math.max(Math.abs(target[i]),1e-200));
  measure.push({eps,got,target,relative});
 }
 if(measure.at(-1).relative.some(x=>!Number.isFinite(x)||x>2e-4))throw Error('Native parity discrepancy: '+JSON.stringify(measure));
 return measure;
}
function solve(steps,verify){
 let G2=far.readDoubleLE(0),G4=far.readDoubleLE(8),T=0;
 let cellsDone=0;const stepsChecks=[],Grows=[];
 for(let n=cells.length-1;n>=0;n--){
  const c=cells[n],p=c.profiles[0],xs=integrationGrid(steps,p.integrationBreakpoints??[]);
  let Y=Float64Array.from([1,G2,1,G4,0,T]);
  if(verify && [0,79,799,1151].includes(n))stepsChecks.push({stage:n,values:parityCheck(p,.5,c.mu,G2)});
  for(let i=0;i<xs.length-1;i++){
   const x=xs[i],h=xs[i+1]-x,mid=background(p(x+h/2),c.mu);
   const a=derivative(Y,background(p(x),c.mu)),b=derivative(add(Y,a,h/2),mid),cc=derivative(add(Y,b,h/2),mid),d=derivative(add(Y,cc,h),background(p(x+h),c.mu));
   Y=Float64Array.from(Y,(v,j)=>v+h*(a[j]+2*b[j]+2*cc[j]+d[j])/6);
  }
  G2=Y[1]/(c.portRatio*Y[0]);G4=Y[3]/(c.portRatio*Y[2]);T=(Y[5]/c.portRatio-G4*Y[4])/(Y[0]*Y[0]);
  if(![G2,G4,T].every(Number.isFinite))throw Error('Nonfinite quadratic graph at '+n);
  Grows.push([n,G2,G4,T,Y[0],Y[2]]);cellsDone++;
  if(n%24===0)release();
 }
 const c=cells[0],g=background(c.profiles[0](1),c.mu),ratio=c.portRatio;
 const D=(m,G)=>m*m/g.r+rt12*c.mu*ratio*G/(g.r**8*g.w);
 const Q4=variation(g,1,ratio*G2).moment;
 const coefficient=rt2*g.w*(g.f*ratio*T-Q4)/g.r**8;
 const ret={steps,stages:cellsDone,D2:D(2,G2),D4:D(4,G4),coefficient,outer_graph:[G2,G4,T],cut_moment:Q4,parity_checks:stepsChecks};
 fs.writeFileSync(path.join(outName,'graph-variation-'+steps+'.json'),JSON.stringify(Grows));
 ret.field_sha256=sha(fs.readFileSync(path.join(outName,'graph-variation-'+steps+'.json')));
 return ret;
}
fs.mkdirSync(outName,{recursive:true});
const native=solve(4,true),fine=solve(128,false),finer=solve(256,false);
if(Math.abs(native.D2-13.103804572788777)>1e-7||Math.abs(native.D4-27.348052286706956)>1e-7
 ||Math.abs(fine.D2-13.103804611870254)>1e-8||Math.abs(fine.D4-27.348054054893495)>1e-8)throw Error('Native linear port mismatch '+JSON.stringify([native.D2,native.D4,fine.D2,fine.D4]));
const result={metric_sha256:sha(cfgBytes),graph_sha256:sha(graphBytes),native,fine,finer,
 normalization:'coefficient of H2^2 in physical outward H4r with all other material cut heights fixed at zero',
 far:'original finite linear stable graph for both modes; zero quadratic forcing at the fixed far condition',
 scope:'Second derivative at zero of the actual finite M24 model. The fine rows refine the fixed 1152 physical cells only.'};
fs.writeFileSync(path.join(outName,'return.json'),JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify({native:native.coefficient,fine:fine.coefficient,finer:finer.coefficient,Ds:[native.D2,native.D4],records:[native.field_sha256,fine.field_sha256,finer.field_sha256],parity:native.parity_checks.map(x=>[x.stage,x.values.at(-1).relative])}));
