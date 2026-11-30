// Restore the saved M32 iterate using independent local height controls at the measured residuals.
// Every proposal uses the native 384-angle split flux, the original four RK steps and its original normalization.
import fs from 'node:fs';import path from 'node:path';import assert from 'node:assert/strict';import {pathToFileURL} from 'node:url';
import {createHash} from 'node:crypto';import {gzipSync,gunzipSync} from 'node:zlib';
const [recovered,run,replay,out]=process.argv.slice(2),sha=b=>createHash('sha256').update(b).digest('hex');
const cfg=JSON.parse(fs.readFileSync(path.join(run,'config.json'))),rb=fs.readFileSync(path.join(run,'last-iteration.json.gz'));
assert.equal(sha(rb),'96dd1d1336f87eca41301eb384a91536e66ab1fd42e9599f93497383e592054f');
const rec=JSON.parse(gunzipSync(rb)),cp=rec.checkpoint,old=cp.states.map(s=>s.slice());
const F=JSON.parse(gunzipSync(fs.readFileSync(path.join(replay,'F-and-stages.json.gz'))));
const src=path.resolve(recovered,'bundle/topics/visible-flexible-closed-surface/scripts'),root=path.join(src,'../repro/source-root'),cache=path.join(root,'topics/large-amplitude-twist-flex/scripts');
process.env.VISIBLE_FLEX_SOURCE_ROOT=root;process.env.CLOSING_TAIL_CACHE=cache;
const load=(p,f)=>import(pathToFileURL(path.join(p,f)));
const {createRecalibrationFactory}=await load(src,'closing_weighted_tail.mjs');
const {subdividePhysical}=await load(src,'950f-tail-subdivision.mjs');
const {createFastSplitFluxMomentumTailEngine}=await load(cache,'f6tail_fast_split_flux_engine.mjs');
const {createFourierProductVariationalEngine}=await load(src,'78718-tail-fourier-product-flow.mjs');
const {integrationGrid}=await load(cache,'f6tail_cusp_grid.mjs');
const stages=subdividePhysical(createRecalibrationFactory(cfg).assemble(),cfg.depth,16).cells;

const stats=[],M=32,K=64,eps=1e-9;
const engines=new Map();
function engine(c){
 if(!engines.has(c.mu)){const opt={modes:M,spacing:2,quadrature:384,mu:c.mu,orientation:1,projectionFloor:cfg.projectionFloor};
  engines.set(c.mu,createFourierProductVariationalEngine(opt,createFastSplitFluxMomentumTailEngine(opt)));}
 return engines.get(c.mu);
}
function inf(a){return Math.max(...a.map(Math.abs));}
// Equilibrate each row, then use pivoting. Only the high angular modes need feedback.
function solve(A,b){
 const n=b.length,V=A.map((row,i)=>{const d=inf(row);if(!(d>0))throw Error('singular feedback');return [...row,b[i]].map(z=>z/d);});
 for(let i=0;i<n;i++){
  let k=i;for(let j=i+1;j<n;j++)if(Math.abs(V[j][i])>Math.abs(V[k][i]))k=j;
  if(Math.abs(V[k][i])<1e-15)throw Error('singular feedback');
  [V[i],V[k]]=[V[k],V[i]];
  for(let j=i+1;j<n;j++){const t=V[j][i]/V[i][i];for(let l=i+1;l<=n;l++)V[j][l]-=t*V[i][l];}
 }
 const x=Array(n);for(let i=n-1;i>=0;i--){let v=V[i][n];for(let j=i+1;j<n;j++)v-=V[i][j]*x[j];x[i]=v/V[i][i];}return x;
}
fs.mkdirSync(out,{recursive:true});
let priorQ=null,priorScale=null;
const deepest=F.stages.reduce((d,s)=>s.norm>eps?Math.max(d,s.n):d,0);
function save(){
 cp.rawStates=cp.rawNode.map(i=>cp.states[i]);
 const complete=gzipSync(JSON.stringify({checkpoint:cp})+'\n');fs.writeFileSync(path.join(out,'candidate.json.gz'),complete);
 fs.writeFileSync(path.join(out,'updates.json'),JSON.stringify({source:sha(rb),candidate:sha(complete),stages:stats},null,1)+'\n');
}
for(let n=deepest;n>=0;n--){
 const c=stages[n],p=c.profiles[0],e=engine(c),scale=F.scales[n],target=old[n],previousScale=F.scales[n+1];
 const grid=(p.integrationBreakpoints??[]).length?integrationGrid(4,p.integrationBreakpoints):[0,.25,.5,.75,1];
 function flow(v){let s=Float64Array.from([...v,0,0]);for(let k=0;k<grid.length-1;k++)s=e.rk4(s,p,grid[k],grid[k+1]-grid[k]);
  return Array.from(s.slice(0,K),(x,j)=>j<M?x:x/c.portRatio);}
 function piErr(y){return y.slice(M).map((v,j)=>(v-target[M+j])/scale);}
 let start=cp.states[n+1].slice(),steps=0;
 const originalQ=old[n+1].slice(0,M);
 if(!priorQ)priorQ=originalQ.map((v,j)=>v+F.rows[n+1][j]);
 priorScale=previousScale;
 function clampQ(v,j){const d=.85*eps*priorScale;return Math.max(priorQ[j]-d,Math.min(priorQ[j]+d,v));}
 for(let j=0;j<M;j++)start[j]=clampQ(start[j],j);
 let y=flow(start),r=piErr(y),before=inf(r),best=start.slice();
 if(before>.65*eps){
  const vari=e.flowStateWithJacobian(Float64Array.from([...start,0,0]),[p],{stepsPerSegment:4}),J=vari.tangent;
  const sel=Array.from({length:32},(_,j)=>j);
  const A=sel.map(i=>sel.map(j=>J[(M+i)*K+j]/c.portRatio));
  function loss(r){return r.reduce((v,x)=>v+Math.max(0,Math.abs(x)/eps-.5)**1.5,0);}
  for(let it=0;it<3&&inf(r)>.65*eps;it++){
   const delta=solve(A,sel.map(i=>-r[i]*scale)),base=best.slice();let cost=loss(r),improved=false;
   for(const a of [1,.5,.25]){
    const q=base.slice();for(let k=0;k<sel.length;k++){const j=sel[k];q[j]=clampQ(base[j]+a*delta[k],j);}
    const qy=flow(q),qr=piErr(qy),v=loss(qr);steps++;
    if(v<cost){best=q;y=qy;r=qr;cost=v;improved=true;}
   }
   if(!improved)break;
  }
 }
 cp.states[n+1]=best;
 const qPrev=inf(best.slice(0,M).map((v,j)=>(v-priorQ[j])/priorScale));
 const fixed=target.slice();
 for(let j=0;j<M;j++){
  if(Math.abs(r[j])>.65*eps)fixed[M+j]=y[M+j];
  if(n>0)fixed[j]=target[j]; // next local Q feedback uses the complete allowed joining interval.
 }
 // All joining rows in the outward direction will be rechecked after the next Q update.
 cp.states[n]=fixed;priorQ=y.slice(0,M);
 const qOrig=inf(priorQ.map((v,j)=>(v-target[j])/scale)),piOut=inf(fixed.slice(M).map((v,j)=>(v-target[M+j])/scale));
 const item={n,before,afterControl:inf(r),piOut,previousQ:qPrev,outerHeightDeviation:qOrig,steps};
 stats.push(item);
 if(n%8===0||n===deepest||n===0)console.log(JSON.stringify(item));
 if(qPrev>=eps||(!Number.isFinite(qOrig+piOut))||qOrig>.02){save();throw Error('Q control exited available interface tolerance at '+n);}
 if(n===0||n%8===0)save();
 if(n<85 && fixed.every((v,j)=>v===old[n][j]) && qOrig<.8*eps){save();console.log('Recovered original complete exterior field beyond stage '+n);break;}
}
