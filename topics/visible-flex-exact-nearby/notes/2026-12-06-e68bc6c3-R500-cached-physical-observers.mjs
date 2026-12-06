import {readFileSync,writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {priceWholeAngularEnergy} from './2026-12-06-e68bc6c3-R500-negative-arrow-prices.mjs';
import {observeMaterialPolarTrial} from './2026-12-06-e68bc6c3-R495-material-polar-carrier-observer.mjs';

const out=resolve(process.argv[2]),prefix='2026-12-06-e68bc6c3-';
const physical=readVerifiedPhysicalCache(resolve(out,'physical-input.v8'),readFileSync(resolve(out,'physical-input.sha256'),'utf8').trim().split(/\s+/)[0]);
function save(name,data){
 const p=resolve(out,prefix+name);writeFileSync(p+'.tmp',JSON.stringify(data,null,2)+'\n');renameSync(p+'.tmp',p);
}
save('R487-final-physical-cache-artifact.json',{status:'short-lived reproducible numerical input, verified before its observers',run:process.env.GITHUB_RUN_ID,artifact:process.env.PHYSICAL_ARTIFACT_NAME??null,artifactId:process.env.PHYSICAL_ARTIFACT_ID||null,expiresAt:process.env.PHYSICAL_ARTIFACT_EXPIRES||null,retentionDays:1,fileSha256:physical.fileSha256,stateSha256:physical.stateSha256,timesSha256:physical.timesSha256,bytes:physical.bytes});
const R=physical.makeRuntime(),rr=JSON.parse(readFileSync(new URL('./'+prefix+'R487-final-physical-turning-circles-receipt.json',import.meta.url),'utf8'));
let failures=[];
try{
 const result=priceWholeAngularEnergy(R,physical.metricData,rr);
 save('R500-negative-arrow-receipt.json',result);console.log(JSON.stringify(result));
}catch(error){console.error(error);failures.push('arrow');}
try{
 observeMaterialPolarTrial(R,data=>{
  save('R495-cubic-material-polar-observation.json',data);
  console.log(JSON.stringify(data.rows.at(-1)));
 },[[18,384,true],[24,768,true]]);
}catch(error){console.error(error);failures.push('positive material carrier');}
if(failures.length)throw Error('incomplete observers: '+failures.join(', '));
