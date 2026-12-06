import {createHash} from 'node:crypto';
import {writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {current,currentTimes,metricData,makePhysicalRuntime} from './2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs';
import {latestTargetLabel} from './2026-12-06-e68bc6c3-amplitude-C4-seventh-odd-label-observation.mjs';
import {completeTimeLaurentModel} from './2026-12-06-e68bc6c3-amplitude-fixed-point-time-laurent-model.mjs';
import {directedMaterialFlow} from './2026-12-06-e68bc6c3-amplitude-physical-parameter-material-sweep.mjs';
import {bracketTrueScalarConstant} from './2026-12-06-e68bc6c3-amplitude-physical-constant-phase-bracket.mjs';
const expected='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',time='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8',
 hash=x=>createHash('sha256').update(JSON.stringify(x,(_,v)=>typeof v==='bigint'?v.toString():v)).digest('hex'),
 started=Date.now(),dir=resolve(process.argv[2]),path=resolve(dir,'2026-12-06-e68bc6c3-amplitude-complete-physical-column-receipt.json');
if(latestTargetLabel?.stateSha256!==expected||hash(currentTimes)!==time||current.degree!==96)throw Error('wrong full physical scalar');
const options={strip:'.004',angularModes:224,timeDegree:8,rootModes:144,tangentModes:48,tangentDegree:5,goal:'0.00000000000006',iterations:3,refine:3,nominalCFL:1.0},
 meta={run:process.env.GITHUB_RUN_ID,node:process.version,stateSha256:expected,timesSha256:time,eta:current.gamma,lambdaMetric:current.lambda_metric,options};
function save(data){writeFileSync(path+'.tmp',JSON.stringify({...meta,seconds:(Date.now()-started)/1000,...data},null,2)+'\n');renameSync(path+'.tmp',path);}
let next=600;
const T=completeTimeLaurentModel({order:10,strip:options.strip,compression:'.00000000000000000000000005'}),
 full=directedMaterialFlow(makePhysicalRuntime(),metricData,T,resolve(dir,'scalar-packets'),{...options,onProgress:q=>{
  console.log(JSON.stringify(q));if(q.parents>=next){save({status:'in-progress directed comparison on the indicated top subannulus',covered:q,complete:false});next+=900;}}}),
 base={complete:true,status:'complete directed physical material transport and its true scalar-constant variation',transport:full.summary,
  endpointDyadicBoxesSha256:hash(full.endpoint),tangentEndpointDyadicBoxesSha256:hash(full.tangentEndpoint)};
save(base);
const physicalLabel={...latestTargetLabel,coefficients:[...latestTargetLabel.coefficients,...Array(48).fill(0)]},
 bracket=bracketTrueScalarConstant(full,physicalLabel,{strip:options.strip}),labelHash=hash(bracket.finalLabel);
delete bracket.finalLabel;save({...base,phase:{...bracket,labelSha256:labelHash}});
console.log(JSON.stringify({transport:full.summary,phase:bracket}));
