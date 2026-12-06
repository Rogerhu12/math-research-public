import {readFileSync} from 'node:fs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {materialRootGerm} from './2026-12-06-e68bc6c3-amplitude-physical-cubic-cell-models.mjs';
const {I,absTop}=pairedFieldPrimitives();
export function priceTrueDividedTurns(data,root){
 if(root.stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'||root.metricInputBlob!=='b844742506799542ecd964a445608022326d098d')throw Error('unexpected metric');
 const D=directedR487Metric(data,{eta:root.eta,lambda:root.lambdaMetric,order:9}),cover=[];
 for(let j=0;j<2;j++){const g=materialRootGerm(D,j),tail=g.p.slice(1).reduce((s,x)=>s+absTop(x),g.fee),mn=g.p[0][0]-tail,mx=g.p[0][1]+tail;
  if(mn<=I(j?'2.27346':'20.53727')[1]||mx>=I(j?'2.27357':'20.53752')[0])throw Error('curvature window failed');
  cover.push({side:j,constantQ128:g.p[0].map(String),wholeQ128:[mn,mx].map(String),lastNormalizedRemainderQ128:g.fee.toString()});}
 return {status:'directed complete divided-curvature windows on the actual two simple turns',state:root.stateSha256,
  rootReceipt:'cd9918c06efd9b8f2147b98520dbbd31b6d8a17c',metricInputBlob:root.metricInputBlob,eta:root.eta,lambdaMetric:root.lambdaMetric,
  physicalWindow:'0.000001',metricOrder:9,sourceArithmetic:'Q160 original model to Q128 one-sided divided polynomial',cover};
}
if(process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href){
 const data=JSON.parse(readFileSync(process.argv[2],'utf8')),root=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json',import.meta.url),'utf8'));
 console.log(JSON.stringify(priceTrueDividedTurns(data,root),null,2));
}
