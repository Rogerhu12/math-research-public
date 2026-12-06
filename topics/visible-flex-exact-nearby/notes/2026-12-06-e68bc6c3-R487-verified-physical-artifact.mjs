import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {deserialize} from 'node:v8';
import {createR487SixthReplay} from './2026-12-06-e68bc6c3-R487-sixth-order-replay.mjs';
import {logBump,logBumpJet} from './2026-12-06-e68bc6c3-R487-physical-log-bump-time-jets.mjs';

const stateDigest='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203';
const clockDigest='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8';
const digest=input=>createHash('sha256').update(input).digest('hex');

export function readVerifiedPhysicalCache(path,expectedFileDigest){
 const bytes=readFileSync(path),fileSha256=digest(bytes);
 if(!expectedFileDigest||fileSha256!==expectedFileDigest)throw Error('whole physical cache SHA256 does not match its separate receipt');
 const packet=deserialize(bytes),{current,currentTimes,metricData,harmonic,checkpoint}=packet;
 if(current.degree!==96||current.Z.length!==7232||currentTimes.length!==7232||
    current.gamma!==4.061398403453756e-6||current.lambda_metric!==6.581255954053919e-7)
   throw Error('unexpected physical scalar dimensions or metric');
 const H=createHash('sha256');
 for(const row of current.Z)H.update(Buffer.from(new Float64Array(row).buffer));
 const stateSha256=H.digest('hex'),timesSha256=digest(JSON.stringify(currentTimes));
 if(stateSha256!==stateDigest||timesSha256!==clockDigest||packet.stateSha256!==stateDigest||packet.timesSha256!==clockDigest)
   throw Error('state or physical clock SHA256 failed after deserialization');
 return {current,currentTimes,metricData,harmonic,checkpoint,fileSha256,stateSha256,timesSha256,bytes:bytes.length,
   makeRuntime(options={}){return createR487SixthReplay(metricData,currentTimes,current,harmonic,checkpoint.normalization,
     {angles:4*current.degree+17,metric:{lambdaMetric:current.lambda_metric,logBump},logBumpJet,...options});}
 };
}
