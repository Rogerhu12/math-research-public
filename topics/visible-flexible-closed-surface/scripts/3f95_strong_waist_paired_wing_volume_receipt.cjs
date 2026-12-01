'use strict';
const C=require('./3f95_strong_waist_moving_equator_physical_cauchy.cjs');
const R=require('./3f95_strong_waist_paired_wing_geometry_replay.cjs');
const V=require('./3f95_strong_waist_paired_wing_terminal_volume.cjs');
const crypto=require('node:crypto');
const digest=a=>crypto.createHash('sha256').update(Buffer.from(a.buffer,a.byteOffset,a.byteLength)).digest('hex');
function check(field,donors,beta,N=800){
 const identity=[digest(field),...donors.map(digest)],expected=[
  '061c92e8d4c76e2b232286ef8358998d5b382b025ede4a300d65b41cd1c73058',
  'fdbe7f3dfdc3b486253ee0dc127f5e5f565a9cc8716a90b9941eaa0aced23d7f',
  '45da82cfa1b36c28a231f6a8e95d334228fe28d108a271f9c0d0a1dd002e0e29'];
 if(identity.length!==3||identity.some((s,i)=>s!==expected[i]))throw Error('different finite physical coefficients: '+identity);
 const result=V.volume(field,donors,beta,N);
 const [lo,hi]=result.partial_volumes;
 if(!(lo[1]<hi[0]&&hi[1]<0))throw Error('absolute volumes do not separate: '+JSON.stringify(result.partial_volumes));
 return {identity,meridian_beta:beta,...result};
}
function actual(N=800){
 const {b,temporal}=R.replay(4);return check(b.c,temporal.sourcesForIdentity().map(z=>z.coefficients),C.shooting().beta,N);
}
module.exports={check,actual};
if(require.main===module)console.log(JSON.stringify(actual(Number(process.argv[2]||800))));