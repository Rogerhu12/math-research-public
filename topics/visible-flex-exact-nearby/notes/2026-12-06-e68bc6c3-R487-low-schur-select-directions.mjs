import {createHash} from 'node:crypto';
import {writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {logBumpJet} from './2026-12-06-e68bc6c3-R487-physical-log-bump-time-jets.mjs';
import {angularPhysics} from './2026-12-06-e68bc6c3-R487-low-schur-field.mjs';
import {scalarPolarPort} from './2026-12-06-e68bc6c3-amplitude-full-threefold-scalar-polar-boundary.mjs';
import {mobiusCosineMatrix} from './2026-12-06-e68bc6c3-mobius-scalar-boundary-wrapper.mjs';

export function selectPhysicalDirections(packet,directory,{angles=160,capModes=14,m=7,collectMaterialLoad=false,additionalWeakControl=null}={}){
 const runtime=packet.makeRuntime(),trial=runtime.makeTrial(),{state,times,kw}=runtime, e=m+1, width=2*m+1,
  metric=runtime.K.mesh(state.gamma,state.cfg).metric,problem={state,times,kw,metric,trial,materialWeakColumns:true,collectMaterialLoad,weakPhase:logBumpJet,additionalWeakControl},
  sample=angularPhysics(problem,angles,m),anchor=times[state.anchor],T=times.at(-1),
  cuts=[...new Set([0,4.65,5.05,anchor,6,6.60,T])].sort((a,b)=>a-b),grid=[];
 for(let i=1;i<cuts.length;i++){
  const l=cuts[i-1],r=cuts[i],density=l>=4.65&&r<=6.6?2600:1450,n=Math.ceil((r-l)*density);
  for(let j=0;j<n;j++)grid.push(l+(r-l)*j/n);
 }
 grid.push(T);
 if(grid.length!==19602)throw Error('different complete-material grid');
 const raw=new Float64Array((grid.length-1)*3*9*width);
 const extra=additionalWeakControl?new Float64Array(grid.length*e):null;
 const load=collectMaterialLoad?new Float64Array(grid.length*e):null;
 const nodes=[.5-.5/Math.sqrt(3),.5+.5/Math.sqrt(3)];
 const clock=[...new Set([...times,...grid])].sort((a,b)=>a-b);let i=0,k=0;
 for(let q=1;q<clock.length;q++){
  const l=clock[q-1],r=clock[q];while(k+1<grid.length&&l>=grid[k+1])k++;while(i+1<times.length&&l>=times[i+1])i++;
  const h=grid[k+1]-grid[k],ht=times[i+1]-times[i];
  for(const xi of nodes){
   const t=l+(r-l)*xi,f=sample(i,(t-times[i])/ht),x=(t-grid[k])/h,w=(r-l)/(2*h);
   if(extra){
    for(let j=0;j<e;j++){
     const flux=(r-l)*f[9][j]/(2*h),body=(r-l)*f[10][j]/2;
     extra[k*e+j]+=body*(1-x)-flux;
     extra[(k+1)*e+j]+=body*x+flux;
    }
   }
   if(load){for(let j=0;j<e;j++){const z=(r-l)*f.materialLoad[j]/2;load[k*e+j]+=z*(1-x);load[(k+1)*e+j]+=z*x;}}
   for(let row=0;row<9;row++)for(let a=0;a<width;a++){
    const z=w*f[row][a],off=(k*3*9+row)*width+a;raw[off]+=z;raw[off+9*width]+=z*x;raw[off+18*width]+=z*x*x;
   }
  }
 }
 const V=mobiusCosineMatrix(state.degree,capModes,state.warp),ports=[0,1].map(side=>{
  const t=side?T:0,ix=side?times.length-2:0,cf=trial.coefficients(ix,side),v=V.map(row=>row.reduce((s,x,j)=>s+x*cf[j][0],0)),
  met=metric.at(t),po=scalarPolarPort(v,{w:met.w,north:!!side,pad:6,volterraSteps:160,jacobian:true}),
  fs=angularPhysics(problem,Math.max(192,angles),capModes)(ix,side);
  return {v,p:Array.from(po.p),J:po.J.map(x=>Array.from(x)),mass:met.dEta[0],radial:fs[0],mixed:fs[1],d0:po.d0,capDefect:po.normalizedDefect};
 });
 const bytes=Buffer.from(raw.buffer),hash=createHash('sha256').update(bytes).digest('hex');
 const header={state:packet.stateSha256,clock:packet.timesSha256,cache:packet.fileSha256,coefficientHash:hash,m,angles,capModes,grid,anchor:grid.indexOf(anchor),ports};
 if(extra){const b=Buffer.from(extra.buffer);header.additionalControlHash=createHash('sha256').update(b).digest('hex');writeFileSync(join(directory,'selected-control-load.bin'),b);}
 if(load){const b=Buffer.from(load.buffer);header.bodyLoadHash=createHash('sha256').update(b).digest('hex');writeFileSync(join(directory,'sampled-body-load.bin'),b);}
 writeFileSync(join(directory,'directional-head.bin'),bytes);writeFileSync(join(directory,'directional-head.json'),JSON.stringify(header));
 console.log('DIRECTIONAL_MATERIAL_INPUT '+JSON.stringify({state:header.state,clock:header.clock,cache:header.cache,coefficientHash:hash,panels:grid.length-1,angles,capModes,anchor,source:'selected direction design only'}));
}

if(process.argv[1]?.endsWith('R487-low-schur-select-directions.mjs')){
 const [path,sha,dir]=process.argv.slice(2); selectPhysicalDirections(readVerifiedPhysicalCache(path,sha),dir);
}
