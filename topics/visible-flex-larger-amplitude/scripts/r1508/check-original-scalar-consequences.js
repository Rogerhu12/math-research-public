'use strict';
function check(r){
 const Q=BigInt(r.quantum),D=BigInt(r.Dupper),L=BigInt(r.lastDlower),M=BigInt(r.markLower);
 if(Q!==(1n<<80n)||r.N!==65536||r.skip!==128||r.bits!==80)throw Error('changed original budget');
 const tests={Dlt9547:1000n*D<9547n*Q,lastGT12291:1000n*L>12291n*Q,markGT2112:1000n*M>2112n*Q,ratioGT221:1000n*M>221n*D,imageGT137:100n*(L-D)>274n*Q,reachRatioGT1047:10000n*Q>1047n*D};
 if(Object.values(tests).some(v=>!v))throw Error('scalar consequence failed');
 return tests;
}
module.exports={check};
if(require.main===module){const fs=require('node:fs'),r=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));console.log(JSON.stringify(check(r.original_return??r)));}
