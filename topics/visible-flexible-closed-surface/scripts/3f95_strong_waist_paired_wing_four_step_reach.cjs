'use strict';
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs');
const R=require('./3f95_strong_waist_paired_wing_geometry_replay.cjs');
const K=require('./3f95_strong_waist_paired_wing_point_reach.cjs');
const crypto=require('node:crypto');
const digest=a=>crypto.createHash('sha256').update(Buffer.from(a.buffer,a.byteOffset,a.byteLength)).digest('hex');
function main(){
 const {b,temporal}=R.replay(4),donors=temporal.sourcesForIdentity(),actual=[digest(b.c),...donors.map(q=>digest(q.coefficients))];
 const expected=['061c92e8d4c76e2b232286ef8358998d5b382b025ede4a300d65b41cd1c73058',
  'fdbe7f3dfdc3b486253ee0dc127f5e5f565a9cc8716a90b9941eaa0aced23d7f','45da82cfa1b36c28a231f6a8e95d334228fe28d108a271f9c0d0a1dd002e0e29'];
 if(actual.length!==3||actual.some((v,i)=>v!==expected[i]))throw Error('different physical coefficient digest: '+JSON.stringify(actual));
 const out=K.test(b.c,donors[0].coefficients,donors[1].coefficients,C.shooting().beta,2048);
 if(10000n*BigInt(out.reach_upper)>=834n*BigInt(out.diameter_lower))throw Error('ratio 0.0834 unresolved');
 return {actual,...out,reach_diameter_strict_upper:'417/5000'};
}
module.exports={main};
if(require.main===module)console.log(JSON.stringify(main()));