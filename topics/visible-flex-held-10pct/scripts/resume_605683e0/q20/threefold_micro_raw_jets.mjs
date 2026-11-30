// Evaluate the saved nonlinear canonical states at the actual physical stages on the fixed tail.
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import {createHash} from 'node:crypto';
import {pathToFileURL} from 'node:url';
import {scaledMicroTail} from './threefold_micro_scale.mjs';

const [restored, cfgFile, packetFile, out, expected] = process.argv.slice(2);
const sha=b=>createHash('sha256').update(b).digest('hex');
const configBytes=fs.readFileSync(cfgFile), packetBytes=fs.readFileSync(packetFile);
if(sha(configBytes)!=='fcee905733016eff919ff6ca42bd3b345aefb2fd547435332ee8ef5b679ddd51'||sha(packetBytes)!==expected)
  throw Error('Different fixed source or actual physical field');
const cfg=JSON.parse(configBytes),pk=JSON.parse(zlib.gunzipSync(packetBytes)),cp=pk.response.checkpoint,source=pk.source;
const declaredModes=cp.parameters.modes;
if(!pk.response.converged || !(pk.response.residual<1e-9) || ![24,32].includes(declaredModes) || pk.response.heightJetJacobian.length!==declaredModes*(3*declaredModes+2))
  throw Error('The nonlinear trajectory must be complete');
const scripts=path.join(restored,'scripts'),repro=path.join(restored,'repro/source-root');
process.env.VISIBLE_FLEX_SOURCE_ROOT=repro;
const deps=path.join(repro,'topics/large-amplitude-twist-flex/scripts');
process.env.CLOSING_TAIL_CACHE=deps;
const mod=(dir,file)=>import(pathToFileURL(path.join(dir,file)));
const {createRecalibrationFactory}=await mod(scripts,'closing_weighted_tail.mjs');
const {subdividePhysical}=await mod(scripts,'950f-tail-subdivision.mjs');
const {createFastSplitFluxMomentumTailEngine}=await mod(deps,'f6tail_fast_split_flux_engine.mjs');
const {createMomentumPhysicalJetEvaluator}=await mod(deps,'f6tail_momentum_physical_jets.mjs');
const phys=scaledMicroTail(createRecalibrationFactory(cfg).assemble(),source.h,source.gamma,source.template_config);
const stages=subdividePhysical(phys,cp.parameters.physicalDepth,cp.parameters.shootingParts),N=stages.cells.length,M=cp.parameters.modes;
if(N+1!==cp.states.length||JSON.stringify(cp.rawNode)!==JSON.stringify(stages.rawNode)||M!==declaredModes)throw Error('Different material grid');
const gaps=[],rCuff=phys.parameters.rCuff,all=[],ms=Array.from({length:M},(_,j)=>3*(j+1));
let eng=null,ev=null,lastMu=null;
for(let n=0;n<=N;n++){
 const stage=stages.cells[Math.min(n,N-1)],x=n<N?1:0,port=n<N?stage.portRatio:1;
 if(stage.mu!==lastMu){
  eng=createFastSplitFluxMomentumTailEngine({modes:M,spacing:3,quadrature:cp.parameters.quadrature,mu:stage.mu,orientation:1,projectionFloor:cp.parameters.projectionFloor});
  ev=createMomentumPhysicalJetEvaluator(eng,{spacing:3});lastMu=stage.mu;
 }
 const profile=stage.profiles[0],y=new Float64Array(2*M+2);y.set(cp.states[n]);
 for(let j=0;j<M;j++)y[M+j]*=port;
 const root=eng.root(y,profile,x),g=root.g,jets=ev(y,profile,x),rhs=eng.rhs(y,profile,x,false,root);
 const sigma=g.drdx/g.r,k=g.dlogwdx,wp=g.w*k/g.drdx,dist=g.r-rCuff;
 if(!(dist>0))throw Error('Finite cell did not remain outside the open flat core');
 const H=ms.map((m,j)=>g.r**4*y[j]),hr=ms.map((m,j)=>m*m*g.r**3*y[j]+Math.SQRT2*g.w*root.L[j+1]);
 const hrr=ms.map((m,j)=>(m*m*g.r**3*(rhs[j]+3*sigma*y[j])+Math.SQRT2*g.w*(jets.Ldot[j+1]+k*root.L[j+1]))/g.drdx);
 const meanR=g.w*root.L[0],meanRR=g.w*(k*root.L[0]+jets.Ldot[0])/g.drdx;
 all.push({n,r:g.r,w:g.w,wprime:wp,rGap:dist,H,Hr:hr,Hrr:hrr,meanR,meanRR,A:jets.minA,D:jets.minD});
 if(stages.rawNode.includes(n)){
  const sum=a=>a.reduce((x,v)=>x+Math.abs(v),0);
  gaps.push({raw:stages.rawNode.indexOf(n),r:g.r,rGap:dist,w:g.w,wp,H3:H[0],Hr3:hr[0],Hrr3:hrr[0],
    modesHeight:sum(H),modesSlope:sum(hr),modesSecond:sum(hrr),meanR,meanRR,
    normalizedHeight:sum(H)/dist**2,normalizedSlope:sum(hr)/dist,
    angularHessian:sum(H.map((v,j)=>ms[j]**2*v/g.r**2)),mixedHessian:sum(hr.map((v,j)=>ms[j]*(v-H[j]/g.r)/g.r))});
 }
}
const cut=all[0],reported=pk.response.jets;
const err=(a,b)=>Math.max(...a.map((x,i)=>Math.abs(x-b[i])))/Math.max(1e-290,...b.map(Math.abs));
if(err(cut.H,reported.height)>2e-12||err(cut.Hr,reported.slope)>2e-10||err(cut.Hrr,reported.second)>2e-8)throw Error('Cut physical conversion differs');
fs.mkdirSync(out,{recursive:true});
const bytes=zlib.gzipSync(JSON.stringify(all));fs.writeFileSync(path.join(out,'all-physical-nodes.json.gz'),bytes);
const result={source_packet:expected,source_connector:source.fixed_connector,rCuff,original_native_residual:pk.response.residual,
 finiteStages:N,realFrozenCells:gaps,full_file_sha:sha(bytes),cut_readback:[err(cut.H,reported.height),err(cut.Hr,reported.slope),err(cut.Hrr,reported.second)],
 caveat:'The innermost finite circle and its Robin condition alone supply no exact rotational open collar.'};
fs.writeFileSync(path.join(out,'all-raw-layers.json'),JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify(result));
