#!/usr/bin/env node
/* New joint continuous observers on exactly one regenerated final scalar. */
import {mkdirSync,writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {execFileSync} from 'node:child_process';
import {visitFinalPhysicalTimeModels} from './2026-12-06-e68bc6c3-R487-green-field-models.mjs';
import {makeContinuousGreenObserver} from './2026-12-06-e68bc6c3-R487-continuous-green-observer.mjs';
import {makeSignedPhysicalFieldObserver} from './2026-12-06-e68bc6c3-R487-signed-physical-field-observer.mjs';
import {makeSignedForcingObserver} from './2026-12-06-e68bc6c3-R487-low-schur-signed-material-forcing.mjs';
import {signedFinalPolarSources} from './2026-12-06-e68bc6c3-R487-low-schur-signed-final-polar-sources.mjs';
import {makeCorrelatedComplexObserver} from './2026-12-06-e68bc6c3-R487-low-schur-correlated-complex-coefficients.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
const out=resolve(process.argv[2]),file=resolve(out,'2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing-receipt.json'),start=Date.now();
mkdirSync(out,{recursive:true});
const report={status:'running new continuous Green, signed forcing and correlated complex observations; no exact zero',
 run:process.env.GITHUB_RUN_ID,sourceHead:execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim(),nodeVersion:process.version,parts:{}};
const write=()=>{report.seconds=(Date.now()-start)/1000;writeFileSync(file+'.tmp',JSON.stringify(report,null,2)+'\n');renameSync(file+'.tmp',file);};
const failure=error=>({status:'failed; no completed certificate from this part',error:String(error),stack:error.stack?.split('\n').slice(0,7)});
write();
try{
 const P=await import('./2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs'),
  hash=x=>createHash('sha256').update(x).digest('hex'),bytes=Buffer.alloc(P.current.Z.length*P.current.Z[0].length*8);
 let k=0;for(const row of P.current.Z)for(const v of row){bytes.writeDoubleLE(v,k);k+=8;}
 report.identity={stateSha256:hash(bytes),timesSha256:hash(JSON.stringify(P.currentTimes)),eta:P.current.gamma,lambdaMetric:P.current.lambda_metric,lambdaKW:P.current.lambda};
 if(report.identity.stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'||report.identity.timesSha256!=='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8')throw Error('changed final physical state');
 write();globalThis.gc?.();
 const T=P.currentTimes.at(-1),oracle=physicalRadiusOracle(P.metricData,P.current.gamma,P.current.lambda_metric),ports=[];
 for(const side of [0,1])try{
  const p=signedFinalPolarSources(P.current,oracle.atMaterial(side?T:0),side,7);ports[side]=p;
  report.parts[side?'signedNorthCap':'signedSouthCap']=p.receipt;write();
 }catch(error){report.parts[side?'signedNorthCap':'signedSouthCap']=failure(error);write();}
 const signed=makeSignedPhysicalFieldObserver(T,makeSignedForcingObserver(T,7,{fractionBits:160}),{size:1024,maximumMode:7}),
  direct=makeCorrelatedComplexObserver({endTime:T,fractionBits:160}),active={signed:true,direct:true},
  green=makeContinuousGreenObserver(P.harmonic,{size:2048,keep:1023,timeOrder:4,onLeaf:(l,r,F,cache)=>{
   if(active.signed)try{signed.observe(l,r,F,cache);}catch(error){active.signed=false;report.parts.signedForcing=failure(error);write();}
   if(active.direct)try{direct.observe(l,r,F);}catch(error){active.direct=false;report.parts.correlatedComplex=failure(error);write();}
  }});
 if(P.harmonic.time.at(-1)!==T)throw Error('Green trial end clock differs');
 report.configuration={greenAngleNodes:2048,greenKeptModes:1023,meanFluxCorrection:true,greenTimeOrder:4,actualFieldTimeOrder:6,signedAngleNodes:1024,physicalAnalyticWeight:.001};
 write();
 report.parts.fieldModels=visitFinalPhysicalTimeModels(P.makePhysicalRuntime(),P.metricData,{timeOrder:6,extraTimes:green.extraTimes,primitiveTolerance:'1e-18',withResidual:true,
  visit:(l,r,F)=>green.observe(l,r,F),onProgress:p=>{report.progress=p;write();console.log(JSON.stringify({stage:'continuous joint observer',...p,seconds:(Date.now()-start)/1000}));}});
 report.parts.green=green.finish();write();
 if(active.direct){report.parts.correlatedComplex=direct.finish();write();}
 if(active.signed){
  const caps=ports[0]&&ports[1]?{south:ports[0].moments,north:ports[1].moments}:{};
  report.parts.signedForcing=signed.finish(caps);report.parts.signedForcing.actualPolarSourcesIncluded=!!(ports[0]&&ports[1]);write();
 }
 report.greenContractionPassed=report.parts.green.wholeCylinderMuUpper<1/3;
 report.status='new continuous observations complete; each part states its own proved scope; no nonlinear zero or final flex asserted';
}catch(error){report.parts.jointFailure=failure(error);report.status='joint observation interrupted; completed independent parts retained';process.exitCode=1;}
delete report.progress;write();console.log(JSON.stringify(report));
