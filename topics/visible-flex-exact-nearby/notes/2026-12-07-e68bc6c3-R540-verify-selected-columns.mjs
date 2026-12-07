import {writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {materialRitzCoefficients} from './2026-12-06-e68bc6c3-R487-low-schur-ritz-coefficients.mjs';
import {physicalRadiusOracle} from './2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const [file,sha,dir]=process.argv.slice(2);
const P=readVerifiedPhysicalCache(file,sha),R=P.makeRuntime(),T=R.times.at(-1);
// These are the exact binary64 parameters of the verified 27cddce packet.
const O=physicalRadiusOracle(P.metricData,4.061398403453756e-6,6.581255954053919e-7,{averageLogWidth:'.00002'});
const {ONE,upper}=pairedFieldPrimitives();
const grid=Array.from({length:513},(_,i)=>T*i/512);
grid[0]=0;grid[512]=T;
const rows=[];
for(let i=0;i<512;i++){
 const r=O.atMaterial(grid[i],grid[i+1]),w=Number(r.w[0])/Number(ONE)*(1-2e-10);
 const u=Math.max(upper(r.u[1]),upper(-r.u[0]))*(1+2e-12)+3e-8;
 if(!(w>.009 && u<2.5 && ONE>0n))throw Error('unpaid radial interval');
 rows.push([grid[i],grid[i+1],w,u]);
}
writeFileSync(join(dir,'physical-radius-blocks.json'),JSON.stringify(rows));
console.log('ACTUAL_RADIUS_BLOCKS',rows.length,Math.min(...rows.map(r=>r[2])));
materialRitzCoefficients(P,dir);
