import {createHash} from 'node:crypto';
import {readFileSync} from 'node:fs';
import {current,currentTimes,metricData,makePhysicalRuntime} from './2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs';
import {packBalancedJets} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {priceFinalOpticalRows} from './2026-12-06-e68bc6c3-R487-low-schur-optical-row-prices.mjs';
import {I,sub} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
const hash=createHash('sha256');for(const row of current.Z){const b=Buffer.alloc(8*row.length);for(let j=0;j<row.length;j++)b.writeDoubleLE(row[j],8*j);hash.update(b);}
const identity=hash.digest('hex'),timeIdentity=createHash('sha256').update(JSON.stringify(currentTimes)).digest('hex'),turns=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json',import.meta.url),'utf8'));
if(identity!==turns.stateSha256||timeIdentity!=='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8')throw Error('unexpected physical scalar or clock');
const high=directedR487Metric(metricData,{eta:current.gamma,lambda:current.lambda_metric,order:7}),h=I('.0004')[1],slopeBoxes=[];
for(let i=0;i<2;i++){
 const u=turns.roots[i],z=sub([BigInt(u.lowerQ160)-h,BigInt(u.upperQ160)+h],high.southJoin),v=high.evaluate(z,I(1),z);
 if(v.kError[0]!==0n||v.kError[1]!==0n||(i?v.k[1][0]<=I('2.23')[1]:v.k[1][1]>=I('-20.08')[0]))throw Error('new neighboring curvature derivative bound failed');
 slopeBoxes.push(v.k[1].map(String));
}
const oracle=physicalRadiusOracle(metricData,current.gamma,current.lambda_metric),packet=packBalancedJets(makePhysicalRuntime());global.gc?.();
const report=priceFinalOpticalRows(packet,oracle,turns,{halfNodes:128});
console.log('OPTICAL_ROW_PRICES '+JSON.stringify({run:process.env.GITHUB_RUN_ID,head:process.env.GITHUB_SHA,identity,timeIdentity,rootDerivativeQ160:slopeBoxes,neighborRadius:'.0004',...report}));
