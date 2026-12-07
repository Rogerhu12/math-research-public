import {readFileSync} from 'node:fs';
import {join} from 'node:path';
import {endianness} from 'node:os';
import {createHash} from 'node:crypto';

const digest=bytes=>createHash('sha256').update(bytes).digest('hex');
const clockDigest='86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8';
const stateDigest='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203';

// These two files were emitted directly from the verified full state by
// physical-time-input.mjs in run 47753928083. The state hash identifies that
// source, while the two independent hashes below verify the exported subset.
export function readBalancedMeridianInput(directory){
 const meta=readFileSync(join(directory,'meta.json')),raw=readFileSync(join(directory,'jets.bin'));
 if(digest(meta)!=='ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b'||
    digest(raw)!=='55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5')throw Error('balanced input digest mismatch');
 const p=JSON.parse(meta);
 if(p.e!==97||p.times.length!==7232||p.start.length<194||p.end.length<194||
    p.eta!==4.061398403453756e-6||p.lambdaMetric!==6.581255954053919e-7||
    digest(JSON.stringify(p.times))!==clockDigest||endianness()!=='LE'||
    raw.byteLength!==8*3*p.e*p.times.length)throw Error('unexpected frozen scalar input');
 p.jets=new Float64Array(raw.buffer,raw.byteOffset,raw.byteLength/8);
 const file=readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url));
 const obj=createHash('sha1').update('blob '+file.length+'\0').update(file).digest('hex');
 if(obj!=='b844742506799542ecd964a445608022326d098d')throw Error('changed R487 metric declaration');
 return {jets:p,stateSha256:stateDigest,timesSha256:clockDigest,metricData:JSON.parse(file),
  cutState:{degree:96,warp:.43,gamma:p.eta,lambda_metric:p.lambdaMetric,Z:[p.start,p.end]}};
}
