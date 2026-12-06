import {readFileSync,writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {verifyRealCompression} from './2026-12-06-e68bc6c3-amplitude-real-circle-compression-test.mjs';
import {realFootShooting} from './2026-12-06-e68bc6c3-amplitude-real-one-foot-certificate.mjs';
const out=resolve(process.argv[2]),checks=verifyRealCompression(),meta=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R487-final-physical-cache-artifact.json',import.meta.url),'utf8')),
 P=readVerifiedPhysicalCache(resolve(out,'physical-input.v8'),meta.fileSha256),began=Date.now(),receipt=resolve(out,'2026-12-06-e68bc6c3-amplitude-real-one-foot-receipt.json');
if(String(meta.run)!=='47685692130')throw Error('unexpected cache producer');
let progress=0;function save(record){writeFileSync(receipt+'.tmp',JSON.stringify({run:process.env.GITHUB_RUN_ID,stateSha256:P.stateSha256,timesSha256:P.timesSha256,
 fileSha256:P.fileSha256,sourceArtifactId:meta.artifactId,seconds:(Date.now()-began)/1000,arithmeticTest:checks,...record},null,2)+'\n');renameSync(receipt+'.tmp',receipt);}
save({status:'verified physical cache; starting new real one-foot calculation',complete:false});
try{const R=realFootShooting(P.makeRuntime(),P.metricData,resolve(out,'material'),{onProgress:q=>{
 if(q.parents==null)return;console.log(JSON.stringify(q));
 if(q.parents===0||q.parents===1||q.parents>=progress+150){save({status:'incomplete new real physical one-foot certificate',complete:false,progress:q});progress=q.parents;}}});
 save({status:R.physicalAlpha1693Bracket?'complete exact irrational physical scalar-constant shooting bracket':'complete directed comparison; real phase bracket still open',result:R,complete:true});
 console.log(JSON.stringify(R));}catch(e){save({status:'real optical observer stopped before covering the band',complete:false,stoppedAtPublishedParent:progress,error:String(e)});throw e;}