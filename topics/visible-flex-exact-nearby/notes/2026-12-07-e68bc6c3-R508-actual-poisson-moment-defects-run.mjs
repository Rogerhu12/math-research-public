#!/usr/bin/env node
/* Reproduce the new finite-frequency positive-cap moments only.
 * Usage: node THIS_FILE CACHE_DIRECTORY OUTPUT_DIRECTORY
 * CACHE_DIRECTORY contains the verified physical-input.v8 artifact.
 */
import {readFileSync,mkdirSync,writeFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {execFileSync} from 'node:child_process';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {makePositiveReferenceMesh} from './2026-12-06-e68bc6c3-R498-common-radial-sturm-certificate.mjs';
import {pricePoissonMomentDefect} from './2026-12-07-e68bc6c3-R508-actual-poisson-moment-defects.mjs';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const start=Date.now(),out=resolve(process.argv[3]);
mkdirSync(out,{recursive:true});
const P=readVerifiedPhysicalCache(resolve(process.argv[2],'physical-input.v8'),
 '089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb');
const means=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json',import.meta.url))).result.bounds;
const rows=[];
for(let side=0;side<2;side++){
 const mesh=makePositiveReferenceMesh(P.metricData,side,32768),q=means[side].q0Integer.map(BigInt),
  M=A.I(side?'1.295743':'2.519494');
 for(const j of [978,1120,1575,1717,4096,16384]){
  const base=A.I(9*j*j),ell=[A.sub(base,M)[0],A.add(base,M)[1]],nu160=A.div(A.sqrt(ell),q),
   nu=[nu160[0]>>32n,(nu160[1]+(1n<<32n)-1n)>>32n];
  const result=pricePoissonMomentDefect(mesh,nu);
  rows.push({side:side?'north':'south',j,liouvillePotentialBound:side?'1.295743':'2.519494',q0Q160:means[side].q0Integer,...result});
  console.log(JSON.stringify({side,j,delta:result.delta,rawDN:result.rawDN}));
 }
}
const receipt={status:'directed actual positive-cap Poisson moments, true Liouville spectral intervals',
 run:process.env.GITHUB_RUN_ID,sourceHead:execFileSync('git',['rev-parse','HEAD'],{encoding:'utf8'}).trim(),
 identity:{stateSha256:P.stateSha256,timesSha256:P.timesSha256,fileSha256:P.fileSha256},
 cellsPerSide:32768,seconds:(Date.now()-start)/1000,rows};
writeFileSync(resolve(out,'2026-12-07-e68bc6c3-R508-actual-poisson-moment-defects-receipt.json'),JSON.stringify(receipt,null,2)+'\n');
