import {readFileSync} from 'node:fs';
import {join} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {signedPhysicalDensity} from './2026-12-07-e68bc6c3-R487-signed-material-density.mjs';
import {signedPhaseObservation} from './2026-12-07-e68bc6c3-R487-true-phase-metric-and-scalar-action.mjs';
import {selectedResponseFields} from './2026-12-07-e68bc6c3-R487-selected-phase-response-fields.mjs';
const [file,sha,dir,lab]=process.argv.slice(2),P=readVerifiedPhysicalCache(file,sha),R=P.makeRuntime(),
 H=JSON.parse(readFileSync(lab,'utf8')).phase.physicalOutputLabel;
let ob=null,fail=null;
try{ob=signedPhaseObservation(R,P.metricData,{takeResponse:selectedResponseFields(dir)});}catch(e){fail=e;console.error(String(e.stack));}
const info=signedPhysicalDensity(R,P.metricData,H,join(dir,'phase-density-fields'),{
 onCell:o=>{if(ob&&!fail)try{ob.onCell(o);}catch(e){fail=e;console.error(String(e.stack));}},
 onProgress:q=>{if(q.parents)console.log('DENSITY_PROGRESS '+JSON.stringify(q));}});
console.log('DENSITY_CERTIFICATE '+JSON.stringify({state:P.stateSha256,clock:P.timesSha256,raw:P.fileSha256,...info}));
if(fail)throw fail;
console.log('SIGNED_LOCKED_RESPONSE_PHASE '+JSON.stringify(ob.finish(info,P.stateSha256)));