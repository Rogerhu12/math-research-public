import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {signedFinalPolarSources} from './2026-12-06-e68bc6c3-R487-low-schur-signed-final-polar-sources.mjs';
const [path,hash]=process.argv.slice(2),x=readVerifiedPhysicalCache(path,hash),s=x.current,
 radius=physicalRadiusOracle(x.metricData,s.gamma,s.lambda_metric,{averageLogWidth:'.000001',amplitudeAverageWidth:'.00002',maxDepth:16}),
 times=[0,x.currentTimes.at(-1)],cuts=[7,46],obs=times.map((t,k)=>signedFinalPolarSources(s,radius.atMaterial(t),k,0,cuts).receipt.highTails);
console.log('ACTUAL_POLAR_HIGH_FORCING '+JSON.stringify({identity:x.stateSha256,clock:x.timesSha256,cache:x.fileSha256,south:obs[0],north:obs[1],
 joint:cuts.map((cut,i)=>({through:cut,normalizedWholeAnnularH1DualUpper:Math.hypot(obs[0][i].fullEndHMinusHalfUpper,obs[1][i].fullEndHMinusHalfUpper)*1.000008+1e-30}))}));