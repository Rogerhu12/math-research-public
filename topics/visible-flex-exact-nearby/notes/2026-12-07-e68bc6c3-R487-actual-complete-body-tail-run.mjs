#!/usr/bin/env node
import {mkdirSync,writeFileSync,renameSync,readFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {execFileSync} from 'node:child_process';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {visitFinalPhysicalTimeModels} from './2026-12-06-e68bc6c3-R487-green-field-models.mjs';
import {makeActualCompleteBodyTail} from './2026-12-07-e68bc6c3-R487-actual-complete-body-tail-observer.mjs';
const cache=resolve(process.argv[2]),out=resolve(process.argv[3]),
 file=resolve(out,'2026-12-07-e68bc6c3-R487-actual-complete-body-tail-receipt.json'),
 start=Date.now(),rawDigest='089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb';
mkdirSync(out,{recursive:true});
const report={status:'running new complete high-angular physical source observation',
 run:process.env.GITHUB_RUN_ID,sourceHead:execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim(),
 sourceArtifact:{run:'47685692130',id:'16005690625',fileSha256:rawDigest},parts:{}};
const write=()=>{report.seconds=(Date.now()-start)/1000;writeFileSync(file+'.tmp',JSON.stringify(report,null,2)+'\n');renameSync(file+'.tmp',file);};
write();
try{
 const P=readVerifiedPhysicalCache(resolve(cache,'physical-input.v8'),rawDigest);
 report.identity={stateSha256:P.stateSha256,timesSha256:P.timesSha256,fileSha256:P.fileSha256};
 write();
 const tail=makeActualCompleteBodyTail(P.currentTimes.at(-1));
 report.parts.fieldModels=visitFinalPhysicalTimeModels(P.makeRuntime(),P.metricData,{
  timeOrder:6,primitiveTolerance:'1e-18',withResidual:true,visit:tail.observe,
  onProgress:p=>{report.progress=p;write();console.log(JSON.stringify({stage:'new complete high-angular forcing',...p,seconds:(Date.now()-start)/1000}));}});
 report.parts.completeBodyTail=tail.finish();
 report.status='complete actual high-angular body source certified; polar, KW and Schur terms remain separate';
}catch(error){
 report.status='new high-source observation interrupted; no complete source certificate';
 report.error=String(error);report.stack=error.stack?.split('\n').slice(0,6);process.exitCode=1;
}
delete report.progress;write();console.log(JSON.stringify(report));
