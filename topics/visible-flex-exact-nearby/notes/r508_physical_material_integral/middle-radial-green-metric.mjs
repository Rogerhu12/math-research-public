/* Temporary true metric enclosures for the part between the two priced collars. */
import {readFileSync, writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {physicalRadiusOracle} from '../2026-12-06-e68bc6c3-R487-low-schur-physical-radius-oracle.mjs';
import {pairedFieldPrimitives} from '../2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const dir=process.argv[2],data=JSON.parse(readFileSync(new URL('../2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url),'utf8')),
 meta=JSON.parse(readFileSync(join(dir,'meta.json'),'utf8'));
if(meta.eta!==4.061398403453756e-6||meta.lambdaMetric!==6.581255954053919e-7)throw Error('changed physical metric');
const O=physicalRadiusOracle(data,meta.eta,meta.lambdaMetric,{averageLogWidth:'.00002'}),{ONE}=pairedFieldPrimitives();
function bounds(q){const l=Number(q[0])/Number(ONE),r=Number(q[1])/Number(ONE);
 return [l-Math.abs(l)*2e-15-1e-30,r+Math.abs(r)*2e-15+1e-30];}
const T=meta.times.at(-1),l=2.39,r=T-3.05,J=96;
const groups=Array.from({length:J+1},(_,i)=>l+(r-l)*i/J);groups[0]=l;groups[J]=r;
const mesh=Array.from(new Set([l,r,5.05,6,...groups,...meta.times.filter(t=>l<t&&t<r),...Array.from({length:Math.ceil((r-l)*800)+1},(_,i)=>l+(r-l)*i/Math.ceil((r-l)*800))])).filter(t=>t>=l&&t<=r).sort((a,b)=>a-b);
const rows=[];let k=0;
for(let i=0;i<mesh.length-1;i++){
 const a=mesh[i],b=mesh[i+1];while(k+1<J&&a>=groups[k+1])k++;
 const c=O.atMaterial(a,b);const z=[a,b,k,...['w','u','k','c','dc','amplitudeLogDerivative'].map(n=>bounds(c[n]))];
 if(z[3][0]<=.18||z[3][1]>1.8)throw Error('bad middle metric');rows.push(z);
}
writeFileSync(join(dir,'middle-metric.json'),JSON.stringify({T,groups,rows}));
console.log(JSON.stringify({task:'two physical locks, middle coefficient source',cells:rows.length,clock:T,radiusSummary:O.receipt}));
