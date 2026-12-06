import {readFile} from 'node:fs/promises';
import {pathToFileURL} from 'node:url';
import {capFormEnvelope,priceWholePositiveForm} from './2026-12-06-e68bc6c3-R498-positive-cap-form-envelope.mjs';

export function priceActualAngularOrders(data,meanReceipt){
 const rows=[];
 if(meanReceipt.identity!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'||String(meanReceipt.run)!=='47669919167')throw Error('wrong root means');
 const q8=[[100700399n,100700450n],[91952407n,91953090n]],Q=100000000n;
 function output(x){const b=new DataView(new ArrayBuffer(8));const v=Number(x)/2**128;b.setFloat64(0,v);const c=b.getBigUint64(0);b.setBigUint64(0,c-1n);const l=b.getFloat64(0);b.setBigUint64(0,c+1n);return [l,b.getFloat64(0)];}
 for(const side of [0,1]){
  const model=capFormEnvelope(data,side,8192),[qmin,qmax]=q8[side],loss100=side?1242n:1523n;
  if(meanReceipt.q0[side][0]<=Number(qmin)/1e8||meanReceipt.q0[side][1]>=Number(qmax)/1e8)throw Error('rounded mean does not enclose published root box');
  const add=(a,b)=>[a[0]*b[1]+a[1]*b[0],a[1]*b[1]],minus=a=>[-a[0],a[1]],mul=(a,b)=>[a[0]*b[0],a[1]*b[1]],div=(a,b)=>mul(a,[b[1],b[0]]);
  const vmin=[qmin,Q],vmax=[qmax,Q],M=mul(vmax,[loss100,100n]),coef=[488n*300000n,314159n];
  const orders=[978,1120,1575,1717].map(j=>{
   const n=[3n*BigInt(j),1n],err=div(mul(M,add(coef,M)),mul(vmin,add(n,minus(M)))),lower=add(div(n,vmax),minus(err)),upper=add(div(n,vmin),err);
   const lo=Number(lower[0]/lower[1]),hi=Number((upper[0]+upper[1]-1n)/upper[1]);
   const errorCeilingMillionths=Number((1000000n*err[0]+err[1]-1n)/err[1]);
   const le=BigInt(priceWholePositiveForm(model,lo)[0]),ri=BigInt(priceWholePositiveForm(model,hi)[1]);
   return {j,errorCeilingMillionths,normalizedEigenfrequency:[lo,hi],wholeFormQ128:[String(le),String(ri)],roundedForm:[output(le)[0],output(ri)[1]]};
  });
  rows.push({side,meanQTimes1e8:q8[side].map(String),crudeOffset:side?12.42:15.23,orders});
 }
 return {state:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',rootMeanFromRun:47669919167,cells:8192,
 interpretation:'Even threefold eigenmodes of the curvature-angle operator, ordered by j. Optical-label incident modes require a change of basis.',rows};
}

if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 const get=async name=>JSON.parse(await readFile(new URL('./2026-12-06-e68bc6c3-'+name,import.meta.url),'utf8'));
 const result=priceActualAngularOrders(await get('amplitude-frozen-conformal-metric-data.json'),await get('R487-low-schur-optical-row-prices-receipt.json'));
 if(JSON.stringify(result)!==JSON.stringify(await get('R498-actual-angular-orders-receipt.json')))throw Error('actual material-order prices differ');
 console.log(JSON.stringify(result,null,2));
}
