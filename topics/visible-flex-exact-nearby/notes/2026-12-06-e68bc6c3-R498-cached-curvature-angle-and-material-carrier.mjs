import {readFileSync,writeFileSync,renameSync} from 'node:fs';
import {join} from 'node:path';
import {readVerifiedPhysicalCache} from './2026-12-06-e68bc6c3-R487-verified-physical-artifact.mjs';
import {priceTurningLiouville} from './2026-12-06-e68bc6c3-R498-turning-liouville-potential.mjs';
import {prepareMaterialPolarInputs} from './2026-12-06-e68bc6c3-R495-material-polar-carrier-observer.mjs';
import {nativePolarResidual} from './2026-12-06-e68bc6c3-R495-original-angle-polynomial-carrier.mjs';

const prefix='2026-12-06-e68bc6c3-',cacheFolder=process.argv[2],output=process.argv[3],mode=process.argv[4];
const readNote=name=>JSON.parse(readFileSync(new URL('./'+prefix+name+'.json',import.meta.url),'utf8'));
const receipt=readNote('R487-final-physical-cache-artifact'),cache=readVerifiedPhysicalCache(join(cacheFolder,'physical-input.v8'),receipt.fileSha256);
const runtime=cache.makeRuntime();
function emit(name,body){
 const target=join(output,prefix+name+'.json');
 writeFileSync(target+'.tmp',JSON.stringify(body,null,2)+'\n');
 renameSync(target+'.tmp',target);
}
if(mode==='liouville'){
 const roots=readNote('R487-final-physical-turning-circles-receipt');
 const means=readNote('R487-low-schur-optical-row-prices-receipt');
 const observation=priceTurningLiouville(runtime,cache.metricData,roots,means);
 observation.timeIdentity=cache.timesSha256;
 emit('R498-turning-liouville-potential-receipt',observation);
 console.log(JSON.stringify(observation.bounds));
}else if(mode==='carrier'){
 const {T,r,labels}=prepareMaterialPolarInputs(runtime);
 const outputData={status:'Evaluation of the full finite angular numerator of an explicit original-angle trial, with radial sampling and floating arithmetic.',state:cache.stateSha256,timeIdentity:cache.timesSha256,rows:[]};
 for(const [width,cells] of [[18,384],[24,768]])for(const side of [0,1]){
  const opt={harmonic:1120,width,cells,length:.04,mapModes:70,angles:512,cubicFaces:true,phaseModes:96,envelopeModes:96,fitAngles:512,residualAngles:2048};
  const row=nativePolarResidual(runtime,T.base,r.roots[side],side,labels[side],opt);
  outputData.rows.push(row);
  emit('R495-original-angle-polynomial-carrier-observation',outputData);
  console.log(JSON.stringify(row));
 }
}else throw new Error('Specify liouville or carrier.');
