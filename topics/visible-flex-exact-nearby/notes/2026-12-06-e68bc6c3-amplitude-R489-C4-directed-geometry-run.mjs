import {writeFileSync,renameSync} from 'node:fs';
import {resolve} from 'node:path';
import {createHash} from 'node:crypto';
import {current,currentTimes,metricData,makePhysicalRuntime} from './2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs';
import {priceFinalPolarTraces} from './2026-12-06-e68bc6c3-R487-low-port-complete-trace.mjs';
import {certifyR489Transfer} from './2026-12-06-e68bc6c3-amplitude-R489-C4-directed-geometry-transfer.mjs';
const hash=createHash('sha256');for(const row of current.Z){const b=Buffer.alloc(8*row.length);for(let j=0;j<row.length;j++)b.writeDoubleLE(row[j],8*j);hash.update(b);}
const state=hash.digest('hex'),times=createHash('sha256').update(JSON.stringify(currentTimes)).digest('hex');
if(state!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'||times!=='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8')throw Error('physical input differs from the selected refit');
const polarTraces=priceFinalPolarTraces(current),started=Date.now(),result=certifyR489Transfer(makePhysicalRuntime(),metricData),r={status:'128-bit outward enclosure on complete annulus and all angular modes; R489 cap and exact global solution hypotheses remain separate',state,times,run:process.env.GITHUB_RUN_ID,nodeVersion:process.version,arithmeticSeconds:(Date.now()-started)/1000,polarTraces,...result};
const path=resolve(process.argv[2],'2026-12-06-e68bc6c3-amplitude-R489-C4-directed-geometry-receipt.json');writeFileSync(path+'.tmp',JSON.stringify(r,null,2)+'\n');renameSync(path+'.tmp',path);console.log(JSON.stringify(r));
