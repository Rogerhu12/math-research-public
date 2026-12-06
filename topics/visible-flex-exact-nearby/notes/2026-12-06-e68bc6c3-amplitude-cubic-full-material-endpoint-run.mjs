import {createHash} from 'node:crypto';
import {writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {current,currentTimes,makePhysicalRuntime} from './2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs';
import {latestTargetLabel} from './2026-12-06-e68bc6c3-amplitude-C4-seventh-odd-label-observation.mjs';
import {galerkTransport} from './2026-12-06-e68bc6c3-amplitude-cubic-clock-direct-eulerian-transport.mjs';
import {completeTransportTrace,finalCubicKnotClock} from './2026-12-06-e68bc6c3-amplitude-continuous-material-trace-and-orientation.mjs';
import {certifyOddEndpoint,certifyInputLabelClock,correctFiniteOddLabel} from './2026-12-06-e68bc6c3-amplitude-finite-odd-map-full-contour.mjs';
const expected='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',hash=f=>createHash('sha256').update(JSON.stringify(f)).digest('hex');
if(latestTargetLabel?.stateSha256!==expected||hash(currentTimes)!=='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8')throw Error('wrong physical input or output label');
const options={modes:192,gridPoints:1024,radialOrder:8,stride:4,substeps:2,sqrtModes:192},started=Date.now(),
 trace=completeTransportTrace({...options,realGrid:192,strip:'.035',explicitModes:40});
const g=galerkTransport(current,currentTimes,makePhysicalRuntime(),{...options,onPanel:trace.element,onProgress:q=>console.log(JSON.stringify(q))});
const numericHash=hash(g.materialReturnCoefficients);delete g.materialReturnCoefficients;
const result=trace.finish(),U=result.coefficients,h=latestTargetLabel.coefficients,endpoint=certifyOddEndpoint(U,h,latestTargetLabel.beta,{strip:'.004',outer:'.04',n:2048,N:16384,m:12288}),
 refined=correctFiniteOddLabel(U,latestTargetLabel),refinedEndpoint=certifyOddEndpoint(U,refined.coefficients,refined.beta,{strip:'.004',outer:'.04',n:2048,N:16384,m:12288}),
 inputClock=certifyInputLabelClock(U,refined.coefficients,{strip:'.004',N:1024}),state=expected,times=hash(currentTimes);
const r={status:'directed whole-time orientation and full analytic endpoint for a finite cubic-clock transport trial, with separate sampled genuine optical PDE residual',
 state,times,node:process.version,run:process.env.GITHUB_RUN_ID,seconds:(Date.now()-started)/1000,
 h:{target:latestTargetLabel.target,beta:latestTargetLabel.beta,modes:h.length,sha256:hash(h)},numericHash,exactEndpointBoxHash:hash(U.map(z=>z.map(String))),
 scalarKnotClock:finalCubicKnotClock([...currentTimes,5.05,6]),completeTimeOrientation:result.summary,originalCompleteEndpoint:endpoint,refined:{beta:refined.beta,modes:refined.coefficients.length,sha256:hash(refined.coefficients),history:refined.history,completeEndpoint:refinedEndpoint,completeInputClock:inputClock},floatingResidual:g};
const path=resolve(process.argv[2],'2026-12-06-e68bc6c3-amplitude-cubic-full-material-endpoint-receipt.json');writeFileSync(path+'.tmp',JSON.stringify(r,null,2)+'\n');renameSync(path+'.tmp',path);console.log(JSON.stringify(r));
