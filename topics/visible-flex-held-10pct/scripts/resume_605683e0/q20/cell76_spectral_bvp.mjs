// Solve the actual original spacing-two q20 cell 76 with both endpoint heights fixed.
// The added high-mode Dirichlet values at the two artificial interfaces are zero.
import fs from 'node:fs';import path from 'node:path';import {pathToFileURL} from 'node:url';
import {gunzipSync,gzipSync} from 'node:zlib';import {createHash} from 'node:crypto';import assert from 'node:assert/strict';
const [native,archive,out]=process.argv.slice(2);
const sha=b=>createHash('sha256').update(b).digest('hex'),bytes=fs.readFileSync(archive);
assert.equal(sha(bytes),'2a28cb5299c4e237f519ce28578efb36ca94dd3938641a3e8af6065fbe578241');
fs.mkdirSync(out,{recursive:false});
const packet=JSON.parse(gunzipSync(bytes)),cfg=packet.config,cp=packet.response.checkpoint;
const dir=path.join(path.resolve(native),'bundle/topics/visible-flexible-closed-surface'),root=path.join(dir,'repro/source-root'),cache=path.join(root,'topics/large-amplitude-twist-flex/scripts');
process.env.VISIBLE_FLEX_SOURCE_ROOT=root;process.env.CLOSING_TAIL_CACHE=cache;
const load=(d,f)=>import(pathToFileURL(path.join(d,f)));
const src=path.join(dir,'scripts'),{createRecalibrationFactory}=await load(src,'closing_weighted_tail.mjs'),
 {subdividePhysical}=await load(src,'950f-tail-subdivision.mjs'),
 {createFourierProductVariationalEngine}=await load(src,'78718-tail-fourier-product-flow.mjs'),
 {createFastSplitFluxMomentumTailEngine}=await load(cache,'f6tail_fast_split_flux_engine.mjs'),
 {integrationGrid}=await load(cache,'f6tail_cusp_grid.mjs'),
 {createMomentumPhysicalJetEvaluator}=await load(cache,'f6tail_momentum_physical_jets.mjs');
const c=subdividePhysical(createRecalibrationFactory(cfg).assemble(),cfg.depth,cfg.shootingParts).cells[76],p=c.profiles[0];
assert.equal(c.profiles.length,1);assert.equal(c.rawCell,0);assert.equal(c.rawSegment,4);
function engine(M,N){const opt={modes:M,quadrature:N,spacing:2,mu:c.mu,orientation:cfg.orientation,projectionFloor:cfg.projectionFloor},e=createFastSplitFluxMomentumTailEngine(opt);return createFourierProductVariationalEngine(opt,e);}
const original=engine(24,384),start=Float64Array.from([...cp.states[77],0,0]),raw=original.toRaw(start,p,0).raw;
function direction(mat,err){
 const M=err.length;const d=Array.from({length:M},(_,i)=>Float64Array.from(mat[i])),b=Float64Array.from(err,x=>-x);
 const scale=Float64Array.from({length:M},(_,j)=>Math.max(...d.map(r=>Math.abs(r[j]))));
 for(let i=0;i<M;i++){for(let j=0;j<M;j++)d[i][j]/=scale[j];const s=Math.max(...d[i].map(Math.abs));b[i]/=s;for(let j=0;j<M;j++)d[i][j]/=s;}
 let min=Infinity,max=0;
 for(let k=0;k<M;k++){let a=k;for(let i=k+1;i<M;i++)if(Math.abs(d[i][k])>Math.abs(d[a][k]))a=i;
  [d[a],d[k]]=[d[k],d[a]];[b[a],b[k]]=[b[k],b[a]];const piv=d[k][k];assert.ok(Math.abs(piv)>1e-15);
  min=Math.min(min,Math.abs(piv));max=Math.max(max,Math.abs(piv));
  for(let i=k+1;i<M;i++){const mul=d[i][k]/piv;for(let j=k+1;j<M;j++)d[i][j]-=mul*d[k][j];b[i]-=mul*b[k];}
 }
 for(let i=M-1;i>=0;i--){for(let j=i+1;j<M;j++)b[i]-=d[i][j]*b[j];b[i]/=d[i][i];}
 return {delta:b.map((v,j)=>v/scale[j]),pivotRatio:max/min};
}
function moments(values,maxM){
 const N=values.length;let acc=0,high=0,lo=0;
 for(let m=0;m<=N/2;m++){let c=0,s=0;for(let k=0;k<N;k++){const t=2*Math.PI*k*m/N;c+=values[k]*Math.cos(t);s+=values[k]*Math.sin(t);}
  const u=(m===0||m===N/2?1:2)*(c*c+s*s)/(N*N);acc+=u;if(m>maxM)high+=u;else lo+=u;}
 return {rms:Math.sqrt(acc),unresolved_rms:Math.sqrt(high),resolved_rms:Math.sqrt(lo)};
}
function audit(e,seed,steps){
 const evaluate=createMomentumPhysicalJetEvaluator(e,{spacing:2}),cuts=p.integrationBreakpoints??[],grid=cuts.length?integrationGrid(steps,cuts):Array.from({length:steps+1},(_,j)=>j/steps);
 let state=seed.slice(),maxD=0,mn=Infinity,worst,lowest;const fields=[];
 function field(y,x,rk){
  const d=evaluate(y,p,x),D=d.perAngle.map(v=>v.darboux),ab=Math.max(...D.map(Math.abs));
  const ent={x,r:p(x).r,rk,minA:d.minA,minD:d.minD,maxD:ab,states:Array.from(y),perAngleD:D};
  fields.push(ent);if(d.minA<mn){mn=d.minA;lowest=ent;}if(ab>maxD){maxD=ab;worst=ent;}
  return e.rhs(y,p,x);
 }
 const add=(a,b,h)=>Float64Array.from(a,(v,j)=>v+h*b[j]);
 for(let k=0;k<grid.length-1;k++){const x=grid[k],h=grid[k+1]-x,a=field(state,x,1),b=field(add(state,a,h/2),x+h/2,2),c1=field(add(state,b,h/2),x+h/2,3),d=field(add(state,c1,h),x+h,4);
  for(let j=0;j<state.length;j++)state[j]+=h*(a[j]+2*b[j]+2*c1[j]+d[j])/6;
 }
 const summarize=v=>({x:v.x,r:v.r,rk:v.rk,minA:v.minA,minD:v.minD,maxD:v.maxD,spectrum:moments(v.perAngleD,2*e.M)});
 return {fields,final:Array.from(state),summary:{minAcrossOriginalRK:mn,maxPointwiseAcrossOriginalRK:maxD,lowest:summarize(lowest),worst:summarize(worst)}};
}
const output=[];for(const [M,N] of [[24,384],[32,384],[48,512]]){
 const e=engine(M,N),ray=new Float64Array(2*M);for(let j=0;j<24;j++){ray[j]=raw[j];ray[M+j]=raw[24+j];}
 let y=M===24?start.slice():e.initializeFromRaw(ray,p,0).state,eta;
 const boundary=Float64Array.from({length:M},(_,j)=>j<24?cp.states[76][j]:0),normscale=Math.max(...boundary.map(Math.abs));
 for(const steps of [4,8,16]){
  const history=[];let solved=false,last;
  try{
   for(let k=0;k<14;k++){
    const f=e.flowStateWithJacobian(y,[p],{stepsPerSegment:steps}),err=Float64Array.from(boundary,(v,j)=>f.state[j]-v),norm=Math.max(...err.map(Math.abs))/normscale;
    history.push({iter:k,norm,minA:f.minA,minD:f.minD});last=f;
    if(norm<1e-10){solved=true;break;}
    const mat=Array.from({length:M},(_,i)=>f.tangent.slice(i*2*M+M,(i+1)*2*M)),d=direction(mat,err);
    let pass=false;for(let ls=0;ls<15;ls++){const a=2**-ls,test=y.slice();for(let j=0;j<M;j++)test[M+j]+=a*d.delta[j];
     try{const trial=e.flowStateWithJacobian(test,[p],{stepsPerSegment:steps}),n=Math.max(...boundary.map((v,j)=>Math.abs(trial.state[j]-v)))/normscale;
      if(n<norm){y=test;history.at(-1).alpha=a;history.at(-1).pivotRatio=d.pivotRatio;pass=true;break;}}catch{}
    }
    if(!pass)throw Error('No admissible decreasing physical trial');
   }
   if(!solved)throw Error('Cell Newton budget exhausted');
   const a=audit(e,y,steps);assert.ok(a.final.every((v,j)=>Object.is(v,last.state[j])));
   const full={modes:M,angles:N,steps,stage:76,innerRadius:p(0).r,outerRadius:p(1).r,innerState:Array.from(y),outerState:a.final,outerTarget:Array.from(boundary),fields:a.fields};
   const b=gzipSync(JSON.stringify(full)+'\n'),fname='cell76-M'+M+'-N'+N+'-steps'+steps+'.json.gz';fs.writeFileSync(path.join(out,fname),b);
   const row={modes:M,angles:N,steps,solved,history,...a.summary,field:fname,sha256:sha(b)};
   output.push(row);console.log(JSON.stringify(row));eta=y;
  }catch(error){const row={modes:M,angles:N,steps,solved:false,history,error:String(error)};output.push(row);console.log(JSON.stringify(row));if(eta)y=eta.slice();}
  fs.writeFileSync(path.join(out,'return.json'),JSON.stringify(output,null,2)+'\n');
 }
}
