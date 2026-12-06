#!/usr/bin/env node
/* New genuine Green-coordinate and true-cap-to-trial flux observations. */
import {mkdirSync,writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {conductivityDiagnostic} from './2026-12-06-e68bc6c3-R487-true-green-conductivity-diagnostic.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {completeCapInterface} from './2026-12-06-e68bc6c3-R487-low-schur-cap-trial-flux-interface.mjs';
const out=resolve(process.argv[2]),file=resolve(out,'2026-12-06-e68bc6c3-R487-true-green-and-cap-interface-receipt.json'),start=Date.now();
mkdirSync(out,{recursive:true});
const report={status:'running new Green and cap-interface observations; no whole inverse',run:process.env.GITHUB_RUN_ID,parts:{}};
const write=()=>{report.seconds=(Date.now()-start)/1000;writeFileSync(file+'.tmp',JSON.stringify(report,null,2)+'\n');renameSync(file+'.tmp',file);};
write();
const P=await import('./2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs'),
 hash=x=>createHash('sha256').update(x).digest('hex'),bytes=Buffer.alloc(P.current.Z.length*P.current.Z[0].length*8);
let k=0;for(const r of P.current.Z)for(const v of r){bytes.writeDoubleLE(v,k);k+=8;}
report.identity={stateSha256:hash(bytes),timesSha256:hash(JSON.stringify(P.currentTimes)),eta:P.current.gamma,lambdaMetric:P.current.lambda_metric,lambdaKW:P.current.lambda};
if(report.identity.stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'||report.identity.timesSha256!=='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8')throw Error('final field identity changed');
write();
try{
 const oracle=physicalRadiusOracle(P.metricData,P.current.gamma,P.current.lambda_metric);
 report.parts.completeCapInterfaces=[0,1].map(i=>completeCapInterface(P.current,oracle.atMaterial(i?P.currentTimes.at(-1):P.currentTimes[0]),i));
}catch(error){report.parts.completeCapInterfaces={status:'failed; no new bound',error:String(error),stack:error.stack?.split('\n').slice(0,5)};}
write();console.log(JSON.stringify({stage:'true-cap-to-trial interfaces',result:report.parts.completeCapInterfaces}));
try{report.parts.greenDesign=conductivityDiagnostic(P.makePhysicalRuntime());}
catch(error){report.parts.greenDesign={status:'failed; no design bound',error:String(error),stack:error.stack?.split('\n').slice(0,5)};}
report.status='new observations finished; each part retains its certified or floating scope';
write();console.log(JSON.stringify(report));
