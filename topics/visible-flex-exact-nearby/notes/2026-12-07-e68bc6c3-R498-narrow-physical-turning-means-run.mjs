#!/usr/bin/env node
import {readFileSync,mkdirSync,writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {execFileSync} from 'node:child_process';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {priceNarrowTurningMeans} from './2026-12-07-e68bc6c3-R498-narrow-physical-turning-means.mjs';
const out=resolve(process.argv[3]),file=resolve(out,'2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json'),start=Date.now();
mkdirSync(out,{recursive:true});
const report={status:'running new physical turning means with narrow true metric radii',run:process.env.GITHUB_RUN_ID,
 sourceHead:execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim()};
const write=()=>{report.seconds=(Date.now()-start)/1000;writeFileSync(file+'.tmp',JSON.stringify(report,null,2)+'\n');renameSync(file+'.tmp',file);};
write();
try{
 const P=readVerifiedPhysicalCache(resolve(process.argv[2],'physical-input.v8'),'089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb'),
  roots=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json',import.meta.url)));
 report.identity={stateSha256:P.stateSha256,timesSha256:P.timesSha256,fileSha256:P.fileSha256};write();
 report.result=priceNarrowTurningMeans(P.makeRuntime(),P.metricData,roots,{nodes:4096,onProgress:p=>{report.progress=p;write();console.log(JSON.stringify(p));}});
 report.status='new complete physical turning means certified on the unchanged final field';
}catch(error){report.status='new turning-mean price interrupted; no completed certificate';report.error=String(error);report.stack=error.stack?.split('\n').slice(0,7);process.exitCode=1;}
delete report.progress;write();console.log(JSON.stringify(report));
