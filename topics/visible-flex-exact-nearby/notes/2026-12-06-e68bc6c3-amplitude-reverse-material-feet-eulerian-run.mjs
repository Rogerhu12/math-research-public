import {createHash} from 'node:crypto';
import {writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {current,currentTimes,makePhysicalRuntime} from './2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs';
import {latestTargetLabel} from './2026-12-06-e68bc6c3-amplitude-C4-seventh-odd-label-observation.mjs';
import {reverseTransportDesign,testFrozenLabel} from './2026-12-06-e68bc6c3-amplitude-reverse-material-feet-eulerian-transport.mjs';
const expected='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203';
const hash=f=>createHash('sha256').update(JSON.stringify(f)).digest('hex');
if(latestTargetLabel?.stateSha256!==expected||hash(currentTimes)!=='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8')throw Error('wrong phase-corrected scalar or return label');
const started=Date.now(),r=reverseTransportDesign(current,currentTimes,makePhysicalRuntime(),{
 particles:1536,modes:160,radialOrder:8,stride:6,substeps:6,angularGrid:1024,sqrtModes:112
}),U=r.materialReturnCoefficients;delete r.materialReturnCoefficients;
const labelCheck=testFrozenLabel(U,latestTargetLabel),receipt={status:'floating backward characteristic construction and full finite Fourier polynomial checks at interior radial samples',state:expected,times:hash(currentTimes),run:process.env.GITHUB_RUN_ID,node:process.version,seconds:(Date.now()-started)/1000,
 label:{target:latestTargetLabel.target,beta:latestTargetLabel.beta,degree:latestTargetLabel.coefficients.length,sha256:hash(latestTargetLabel.coefficients)},materialCoefficientSha256:hash(U),returnFirstCoefficients:U.slice(0,14),labelCheck,...r};
const path=resolve(process.argv[2],'2026-12-06-e68bc6c3-amplitude-reverse-material-feet-eulerian-receipt.json');
writeFileSync(path+'.tmp',JSON.stringify(receipt,null,2)+'\n');renameSync(path+'.tmp',path);console.log(JSON.stringify(receipt));