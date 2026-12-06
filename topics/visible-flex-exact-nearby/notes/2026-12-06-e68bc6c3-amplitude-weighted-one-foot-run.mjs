import {readFileSync,writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {verifyWeightedCompression} from './2026-12-06-e68bc6c3-amplitude-weighted-circle-compression-test.mjs';
import {weightedCircleLaurent} from './2026-12-06-e68bc6c3-amplitude-compressed-weighted-laurent-model.mjs';
import {directedMaterialFlow} from './2026-12-06-e68bc6c3-amplitude-physical-parameter-material-sweep.mjs';
import {translatedOddLabel} from './2026-12-06-e68bc6c3-amplitude-physical-scalar-and-odd-label-fit.mjs';
import {lockedPhysicalClock} from './2026-12-06-e68bc6c3-amplitude-complete-locked-physical-clock.mjs';
import {extendedPhysicalClock} from './2026-12-06-e68bc6c3-amplitude-extended-physical-clock.mjs';
import {physicalCompleteLabelJets} from './2026-12-06-e68bc6c3-amplitude-physical-locked-label-jets.mjs';
const anchored=process.argv[3]==='anchored';
const dir=resolve(process.argv[2]),meta=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R487-final-physical-cache-artifact.json',import.meta.url),'utf8')),
 P=readVerifiedPhysicalCache(resolve(dir,'physical-input.v8'),meta.fileSha256),test=verifyWeightedCompression(),start=Date.now(),
 options=anchored?{strip:'.008',angularModes:160,timeDegree:7,rootModes:120,tangentModes:50,tangentDegree:5,goal:'0.00000000035',iterations:2,refine:1,nominalCFL:1.1,primitiveTolerance:'1e-14',anchoredScalar:true}:{strip:'.004',angularModes:128,timeDegree:6,rootModes:104,tangentModes:36,tangentDegree:4,goal:'0.00000000045',iterations:1,refine:1,nominalCFL:1.45,primitiveTolerance:'1e-14'},
 receipt=resolve(dir,'2026-12-06-e68bc6c3-amplitude-'+(anchored?'anchored':'weighted')+'-physical-foot-receipt.json'),sha=x=>createHash('sha256').update(JSON.stringify(x,(_,v)=>typeof v==='bigint'?v.toString():v)).digest('hex');
function save(data){writeFileSync(receipt+'.tmp',JSON.stringify({run:process.env.GITHUB_RUN_ID,seconds:(Date.now()-start)/1000,stateSha256:P.stateSha256,timesSha256:P.timesSha256,fileSha256:P.fileSha256,
 sourceArtifactId:meta.artifactId,options,weightedArithmeticTest:test,...data},null,2)+'\n');renameSync(receipt+'.tmp',receipt);}
let marker=0;save({status:'verified final cache; starting new weighted physical comparison',complete:false});
try{
 const T=weightedCircleLaurent({strip:options.strip,order:options.timeDegree+2,minimumProductWidth:options.angularModes,compression:'0.00000000000000000008'}),
 full=directedMaterialFlow(P.makeRuntime(),P.metricData,T,resolve(dir,'weighted-material'),{...options,onProgress:q=>{if(q.parents==null)return;if(q.parents===1||q.parents>=marker+150){marker=q.parents;save({status:'incomplete weighted physical return',complete:false,progress:q});console.log(JSON.stringify(q));}}}),
 U=full.endpoint,gridN=1024,values=new Float64Array(gridN),mid=a=>Number((a[0]+a[1])>>1n)/2**128;
 for(let i=0;i<gridN;i++){const y=2*Math.PI*i/gridN;let f=y+mid(U[0]);for(let j=1;j<U.length/2;j++)f+=2*(mid(U[2*j])*Math.cos(j*y)-mid(U[2*j+1])*Math.sin(j*y));values[i]=f/3;}
 const label=translatedOddLabel({footRadians:values,frequency:3},(-1114+3*Math.sqrt(3))/1693,{harmonics:76,iterations:3,useDerivatives:false});
 const base={status:'complete coupled physical transport, evaluating locked angular clock',complete:false,transport:full.summary,endpointSha256:sha(U),tangentSha256:sha(full.tangentEndpoint)};
 save(base);
 const z=lockedPhysicalClock(full,{...label,target:label.alpha},options);
 const finalRecord={complete:true,transport:full.summary,phase:z,stateSha256:P.stateSha256,timesSha256:P.timesSha256},
  expanded=anchored?extendedPhysicalClock(finalRecord):undefined,
  labelJets=expanded?.priced?physicalCompleteLabelJets(finalRecord,expanded):undefined;
 save({...base,expanded,labelJets,status:(expanded?.analyticLabels?.admissible||z.sufficientR509)?'genuine locked phase and full R509 analytic labels':'complete weighted comparison with explicit outstanding gates',complete:true,phase:z});
 console.log(JSON.stringify(z));
}catch(e){save({status:'weighted transport stopped before final promotion',complete:false,lastPublishedParent:marker,error:String(e)});throw e;}
