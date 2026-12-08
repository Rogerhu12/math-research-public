'use strict';
// The fixed shape is the published 24-attempt physical surface, flattened by
// radial row, angular basis, Cartesian component in the local rotating frame.
function word(x){
 if(x.length!==624)throw Error('24-step shape length');
 const dv=new DataView(new ArrayBuffer(8));
 function dyadic(v){if(!Number.isFinite(v))throw Error('nonfinite shape');
  dv.setFloat64(0,v);const b=dv.getBigUint64(0),e=Number((b>>52n)&2047n),f=b&((1n<<52n)-1n);
  return [(b>>63n?-1n:1n)*(e?(1n<<52n)+f:f),e?e-1075:-1074];}
 const c=[0,1,2,3,4].map(j=>dyadic(x[3*j+2])),d=[1n,-4n,6n,-4n,1n];let e=Math.min(...c.map(a=>a[1]));
 let m=c.reduce((s,[a,p],i)=>s+d[i]*a*(1n<<BigInt(p-e)),0n);if(!m)throw Error('zero jump');
 while(m%2n===0n){m/=2n;e++;}
 if(m!==11371518267952457n||e!==-63)throw Error('unexpected fourth difference');
 return {angularIndex:2,component:'z',numerator:m.toString(),exponent:e};}
function cold(){const x=require('./weak_variable_cylinder_fit').run({steps:24}).shape;
 const hash=require('node:crypto').createHash('sha256').update(JSON.stringify(x)).digest('hex');
 if(hash!=='eb659704c8a442c240f86c7b9e2122f2b61396028794cd35584ddf5a4df0c4e2')throw Error('24-step physical word mismatch');
 return{hash,...word(x)};}
if(require.main===module)process.stdout.write(JSON.stringify(cold())+'\n');
module.exports={word,cold};