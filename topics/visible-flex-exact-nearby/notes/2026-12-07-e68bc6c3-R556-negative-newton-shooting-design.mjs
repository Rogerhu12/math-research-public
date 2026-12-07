import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {join} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {selectPhysicalDirections} from './2026-12-06-e68bc6c3-R487-low-schur-select-directions.mjs';
import {materialRaysFromScalar} from './2026-12-06-e68bc6c3-amplitude-same-scalar-characteristic-callback.mjs';
import {sameScalarStage} from './2026-12-06-e68bc6c3-amplitude-C4-seventh-odd-label-observation.mjs';
import {translatedOddLabel} from './2026-12-06-e68bc6c3-amplitude-physical-scalar-and-odd-label-fit.mjs';
const [action,path,directory]=process.argv.slice(2);
const packet=readVerifiedPhysicalCache(path,'089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb');
const sha=b=>createHash('sha256').update(b).digest('hex');
if(action==='sample'){
 selectPhysicalDirections(packet,directory,{angles:192,capModes:24,m:3,collectMaterialLoad:true});
}else if(action==='rays'){
 const meta=JSON.parse(readFileSync(join(directory,'negative-newton-design.json'),'utf8'));
 const bytes=readFileSync(join(directory,'negative-newton-quintic.bin'));
 if(sha(bytes)!==meta.quinticHash)throw Error('new quintic identity');
 const cf=new Float64Array(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength));
 const runtime=packet.makeRuntime(),{state,times}=runtime,base=runtime.makeTrial(),baseStage=sameScalarStage(base,state.warp);
 const grid=meta.grid,e=meta.m+1;
 const locate=(clock,t)=>{let l=0,r=clock.length-1;while(r-l>1){const m=(l+r)>>1;if(clock[m]<=t)l=m;else r=m;}return l;};
 function correction(t){
  const k=locate(grid,t),h=grid[k+1]-grid[k],s=Math.max(0,Math.min(1,(t-grid[k])/h)),out=[];
  for(let j=0;j<e;j++){
   const q=(k*e+j)*6;let v=cf[q+5],p=5*cf[q+5];
   for(let a=4;a>=0;a--)v=v*s+cf[q+a];
   for(let a=4;a>=1;a--)p=p*s+a*cf[q+a];
   out.push([v,p/h]);
  }return out;
 }
 const clock=[...new Set([...times,...grid])].sort((a,b)=>a-b);
 const alpha=(-1114+3*Math.sqrt(3))/1693,records=[],feets=[];
 for(const substeps of [2,4]){
  const pair=[];
  for(const corrected of [false,true]){
   const metric=runtime.K.mesh(state.gamma+(corrected?meta.eta:0),state.cfg).metric;
   const prepareStage=({time})=>{
    const i=locate(times,time),f=Math.max(0,Math.min(1,(time-times[i])/(times[i+1]-times[i])));
    const baseAt=baseStage({panel:i,fraction:f}),delta=corrected?correction(time):null;
    return theta=>{
     const z=baseAt(theta);if(!delta)return z;
     for(let j=0;j<e;j++){const n=3*j,c=Math.cos(n*theta),s=Math.sin(n*theta),[v,p]=delta[j];
      z.v+=v*c;z.p+=p*c;z.va-=n*v*s;z.vaa-=n*n*v*c;
      z.pa-=n*p*s;z.vaaa+=n*n*n*v*s;z.paa-=n*n*p*c;
     }return z;
    };
   };
   const brackets=[[.0395512,.0397515],[1.599059,1.599263]].map(a=>a.map(t=>t+metric.southJoin));
   const rays=materialRaysFromScalar({times:clock,metric:t=>metric.at(t),prepareStage,brackets,angles:256,substeps,derivativeStep:0});
   const fit=translatedOddLabel(rays,alpha,{harmonics:76});
   const report={corrected,substeps,roots:rays.roots,beta:fit.beta,sampledDefect:fit.sampledDefect,
    sampledAngularDerivative:fit.sampledAngularDerivative,labelDerivativeLower:fit.oneMinusAbsoluteDerivativeSum,
    feetSha256:sha(JSON.stringify(rays.footRadians)),labelSha256:sha(JSON.stringify(fit.coefficients)),speedCalls:rays.speedCalls};
   records.push(report);pair.push(rays.footRadians);console.log('NEW_SCALAR_PHASE_DESIGN '+JSON.stringify(report));
  }
  const difference=pair[1].map((x,i)=>x-pair[0][i]);feets.push(difference);
  console.log('NEW_SCALAR_PAIRED_FEET '+JSON.stringify({substeps,min:Math.min(...difference),max:Math.max(...difference),
   maxAbs:Math.max(...difference.map(Math.abs)),hash:sha(JSON.stringify(difference))}));
 }
 const convergence=Math.max(...feets[0].map((x,i)=>Math.abs(x-feets[1][i])));
 const result={status:'new paired numerical physical scalar observations only; not a proof of the exact P3 phase',
  run:process.env.GITHUB_RUN_ID??null,input:packet.fileSha256,quinticHash:meta.quinticHash,
  negativeNewton:{eta:meta.eta,kappa:meta.kappa,normH1Product:meta.normH1Product,nodalHash:meta.nodalHash},
  angles:256,harmonics:76,pairedFootRefinement:convergence,records};
 writeFileSync(join(directory,'negative-newton-phase-design.json'),JSON.stringify(result)+'\n');
 console.log('NEGATIVE_NEWTON_PHASE_SHORT '+JSON.stringify(result));
}else throw Error('expected sample or rays');
