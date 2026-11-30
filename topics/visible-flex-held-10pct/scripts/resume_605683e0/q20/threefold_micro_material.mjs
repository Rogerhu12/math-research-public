// Exact native original-cell geometry and canonical zero-branch graphs in physical height variables.
import fs from 'node:fs';
import path from 'node:path';
import readline from 'node:readline';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';
import {scaledMicroTail} from './threefold_micro_scale.mjs';

const [src, cfgPath, graphPath, sourceJSON] = process.argv.slice(2);
const sha=p=>createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const cfgSha='fcee905733016eff919ff6ca42bd3b345aefb2fd547435332ee8ef5b679ddd51';
if(sha(cfgPath)!==cfgSha || sha(graphPath)!=='add009831fb96c3f388a755eaf3c00f60c3330b3dd5cccf5f5d84b3c6e4944f1')throw Error('Wrong complete physical template');
const input=JSON.parse(fs.readFileSync(sourceJSON)),cfg=JSON.parse(fs.readFileSync(cfgPath)),graph=JSON.parse(fs.readFileSync(graphPath));
const dir=path.join(src,'scripts'),root=path.join(src,'repro/source-root');
process.env.VISIBLE_FLEX_SOURCE_ROOT=root;
process.env.CLOSING_TAIL_CACHE=path.join(root,'topics/large-amplitude-twist-flex/scripts');
const {createRecalibrationFactory}=await import(pathToFileURL(path.join(dir,'closing_weighted_tail.mjs')));
const {subdividePhysical}=await import(pathToFileURL(path.join(dir,'950f-tail-subdivision.mjs')));
const physical=scaledMicroTail(createRecalibrationFactory(cfg).assemble(),input.h,input.gamma,cfgSha);
const c=subdividePhysical(physical,8,16).cells,N=c.length,M=24;
if(N!==1152 || graph.graphs.length!==N+1 || graph.gains.length!==N)throw Error('Wrong physical graph');
const smooth=u=>u**3*(10-15*u+6*u*u);
function inverse(x){
  if(x===0 || x===1)return x;
  let lo=0,hi=1;
  for(let k=0;k<56;k++){const v=(lo+hi)/2;if(smooth(v)<x)lo=v;else hi=v;}
  return (lo+hi)/2;
}
const modes=Array.from({length:M},(_,j)=>3*(j+1));
const {createFastSplitFluxMomentumTailEngine}=await import(pathToFileURL(path.join(process.env.CLOSING_TAIL_CACHE,'f6tail_fast_split_flux_engine.mjs')));
const {withCuspAwareRK}=await import(pathToFileURL(path.join(process.env.CLOSING_TAIL_CACHE,'f6tail_cusp_grid.mjs')));
const probes=[],selected=new Set(input.probeStages??[]);
const outer=c[0].profiles[0](1),inner=c.at(-1).profiles[0](0);
const q=input.H.map(v=>v/outer.r**4),nodes=[];let linearA=Infinity,where=null;
const ntheta=512,cos=Array.from({length:ntheta},(_,k)=>modes.map(m=>Math.cos(2*Math.PI*k*m/ntheta)));
for(let i=0;i<=N;i++){
  const stage=c[Math.min(i,N-1)],x=i<N?1:0,g=stage.profiles[0](x),w=Math.exp(g.logw);
  const gg=graph.graphs[i],port=i<N?stage.portRatio:1,rawx=i<N?stage.rawRight:stage.rawLeft;
  const t=(7-stage.rawCell)*9+stage.rawSegment+inverse(rawx);
  const scale=Math.sqrt(12)*stage.mu*port*Math.exp(-7*Math.log(g.r)-g.logw);
  const U=q.map(v=>g.r**3*v/w),Z=U.map((v,j)=>scale*gg[j]*v);
  const P=Z.map((v,j)=>v+modes[j]**2*U[j]),E=1+w*w;
  for(let k=0;k<ntheta;k++){
    let A=1;for(let j=0;j<M;j++)A+=(Z[j]-w*w*modes[j]**2*U[j])*cos[k][j];
    if(A<linearA){linearA=A;where={stage:i,theta:2*Math.PI*k/ntheta,r:g.r,w};}
  }
  nodes.push({t,r:g.r,w,U,P:[0,...P]});
  if(i>0 && selected.has(i-1)){
    const past=c[i-1],profile=past.profiles[0];
    const eng=withCuspAwareRK(createFastSplitFluxMomentumTailEngine({modes:M,spacing:3,quadrature:cfg.quadrature,
      mu:past.mu,orientation:1,projectionFloor:cfg.projectionFloor}));
    let state=new Float64Array(2*M+2);state.set(q);state.set(q.map((v,j)=>v*gg[j]),M);let step=0;
    let minA=Infinity,minD=Infinity,worstRelative=0;
    try{
      for(;step<=cfg.steps;step++){
        const rt=eng.root(state,profile,step/cfg.steps);minA=Math.min(minA,rt.e.minA);minD=Math.min(minD,rt.e.minD);
        worstRelative=Math.max(worstRelative,rt.err/rt.scale);
        if(step<cfg.steps)state=eng.rk4(state,profile,step/cfg.steps,1/cfg.steps);
      }
      probes.push({stage:i-1,passed:true,minA,minD,worstRelative});
    }catch(e){probes.push({stage:i-1,passed:false,step,error:String(e),minA:Number.isFinite(minA)?minA:null,minD:Number.isFinite(minD)?minD:null});}
  }
  if(i<N)for(let j=0;j<M;j++)q[j]/=graph.gains[i][j];
}
const farScale=Math.sqrt(12)*c.at(-1).mu*Math.exp(-7*Math.log(inner.r)-inner.logw);
const far=graph.graphs.at(-1).map(v=>farScale*v);
console.log(JSON.stringify({ready:true,innerRadius:inner.r,innerW:Math.exp(inner.logw),outerRadius:outer.r,outerW:Math.exp(outer.logw),far,
  linearA,where,probes,nodes:nodes.reverse(),linearProbe:physical.linearScaleProbe}));
for await(const line of readline.createInterface({input:process.stdin,terminal:false})){
 const {t,stop}=JSON.parse(line);if(stop)break;
 const rows=t.map(y=>{
  if(!(y>=0&&y<=72))throw Error('Invalid numerical meridian');
  const segment=Math.min(71,Math.floor(y)),u=y-segment,x=smooth(u),xp=30*u*u*(1-u)**2;
  const cell=7-Math.floor(segment/9),j=segment%9,g=physical.cells[cell].profiles[j](x);
  const rx=g.drdx/g.r;
  return [g.r,Math.exp(g.logw),rx*xp,g.dlogwdx*xp,g.dlogwdx/rx];
 });
 console.log(JSON.stringify(rows));
}
