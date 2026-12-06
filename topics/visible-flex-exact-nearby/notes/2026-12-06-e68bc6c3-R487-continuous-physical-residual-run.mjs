#!/usr/bin/env node
/* New continuous certificates on the final physical state; large inputs stay temporary. */
import {mkdirSync,writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {certifyContinuousPhysicalResidual} from './2026-12-06-e68bc6c3-R487-continuous-physical-residual.mjs';
import {certifyPolarSupersolutions} from './2026-12-06-e68bc6c3-R487-positive-cap-comparison-check.mjs';
const out=resolve(process.argv[2]),path=resolve(out,'2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json'),start=Date.now();
mkdirSync(out,{recursive:true});
const report={status:'running; no completed continuous residual certificate',run:process.env.GITHUB_RUN_ID,nodeVersion:process.version,parts:{}};
const write=()=>{report.seconds=(Date.now()-start)/1000;writeFileSync(path+'.tmp',JSON.stringify(report,null,2)+'\n');renameSync(path+'.tmp',path);};
write();
const P=await import('./2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs');
const bytes=Buffer.alloc(P.current.Z.length*P.current.Z[0].length*8);let offset=0;for(const row of P.current.Z)for(const x of row){bytes.writeDoubleLE(x,offset);offset+=8;}
const hash=x=>createHash('sha256').update(x).digest('hex');
report.identity={stateSha256:hash(bytes),timesSha256:hash(JSON.stringify(P.currentTimes)),eta:P.current.gamma,lambdaMetric:P.current.lambda_metric,lambdaKW:P.current.lambda};
if(report.identity.stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'||report.identity.timesSha256!=='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8')throw Error('final physical input identity changed');
write();
const runtime=P.makePhysicalRuntime();let failed=false;
try{report.parts.residual=certifyContinuousPhysicalResidual(runtime,P.metricData,{timeOrder:6,goal:1e-6,primitiveTolerance:'1e-18',onProgress:p=>{report.progress=p;console.log(JSON.stringify(p));write();}});}
catch(error){failed=true;report.parts.residual={status:'failed, no bound certified',error:String(error),stack:error.stack?.split('\n').slice(0,7)};}
write();globalThis.gc?.();
try{report.parts.polarSupersolutions=certifyPolarSupersolutions(runtime,P.metricData);}
catch(error){report.parts.polarSupersolutions={status:'failed, no new cap bound',error:String(error),stack:error.stack?.split('\n').slice(0,7)};}
report.status=failed?'residual certification failed; inspect independent cap result':'continuous residual certificate complete; polar result separately stated';delete report.progress;write();console.log(JSON.stringify(report));if(failed)process.exitCode=1;
