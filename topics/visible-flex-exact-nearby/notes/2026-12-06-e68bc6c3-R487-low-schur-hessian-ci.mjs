import {createHash} from 'node:crypto';
import {current as low,makeCurrentRuntime} from './2026-12-06-e68bc6c3-R487-scalar-adaptive-refinement-and-step.mjs';
import {current as high,makeCurrentRuntime80} from './2026-12-06-e68bc6c3-R487-scalar-high-accuracy-continuation.mjs';
import {current as physical,currentTimes,metricData,makePhysicalRuntime} from './2026-12-06-e68bc6c3-R487-scalar-physical-microphase-refits.mjs';
import {packBalancedJets} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-elements.mjs';
import {strictPairedHessian} from './2026-12-06-e68bc6c3-R487-low-schur-bidirectional-hessian.mjs';
import {finalSignedAngularDiagonal} from './2026-12-06-e68bc6c3-R487-low-schur-final-signed-angular-diagonal.mjs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
const identities=['2da6e6e1f5c0fffd5bea07a13ac1ede9d738eed407da6aae7dd6b19bf3cdff2f','bd0fbee1201a9f3c5f1d404a164672e0834199110d39e6d10caf5866aebfe519','27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'];
function digest(s){const h=createHash('sha256');for(const row of s.Z){const b=Buffer.alloc(row.length*8);for(let j=0;j<row.length;j++)b.writeDoubleLE(row[j],j*8);h.update(b);}return h.digest('hex');}
const states=[low,high,physical],actual=states.map(digest);
if(actual.some((v,i)=>v!==identities[i]))throw Error('different scalar packet identities '+JSON.stringify(actual));
const timeSHA=createHash('sha256').update(JSON.stringify(currentTimes)).digest('hex');
const radii=supportMetricLadder(metricData,2048),B=packBalancedJets(makeCurrentRuntime80());global.gc?.();
let diagCost=0;
function compare(packetBuilder,name,backwards){const rt=packetBuilder(),packet=packBalancedJets(rt),price=backwards?strictPairedHessian(packet,B,radii):strictPairedHessian(B,packet,radii);diagCost+=price.sup.tt;
 console.log('HESSIAN_PAIR_RECEIPT '+JSON.stringify({name,identities,timeSHA,run:process.env.GITHUB_RUN_ID,commit:process.env.GITHUB_SHA,states:states.map(s=>({degree:s.degree,rows:s.Z.length,eta:s.gamma,lambda:s.lambda_metric??0,KW:s.lambda})),price}));if(!backwards&&diagCost>.15){const signed=finalSignedAngularDiagonal(packet,radii);console.log('SIGNED_FINAL_BTT '+JSON.stringify({identities,timeSHA,signed}));}}
compare(makeCurrentRuntime,'N64 to N96',true);global.gc?.();
compare(makePhysicalRuntime,'N96 to physical microrefit',false);
