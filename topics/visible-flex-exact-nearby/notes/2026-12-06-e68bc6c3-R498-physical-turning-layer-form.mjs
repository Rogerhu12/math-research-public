import {readFileSync} from 'node:fs';
import {resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
import {capFormEnvelope,priceWholePositiveForm} from './2026-12-06-e68bc6c3-R498-positive-cap-form-envelope.mjs';
export function priceMeasuredPortLayers(data,coverage,mean,cells=32768){
 const qState='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203';
 if(mean.identity!==qState||coverage.ports.id!==qState)throw Error('wrong physical port');
 const nU=1n<<128n,sideRows=[];
 for(let side=0;side<2;side++){
  const model=capFormEnvelope(data,side,cells,coverage.ports.turnLayers),row=[];
  // Floats in the source are the directed outward decimal values of the Q128 result. Enlarge them before division.
  const q0=side?[91952407n,91953090n]:[100700399n,100700450n],den=100000000n,
    delta=side?205n:290n;
  for(const j of [978,1120,1575,1717]){
   const a=3n*BigInt(j)*den*nU/q0[1]-(delta*nU+99n)/100n,
    b=(3n*BigInt(j)*den*nU+q0[0]-1n)/q0[0]+(delta*nU+99n)/100n,
    p=priceWholePositiveForm(model,[a,b]);
   row.push({j,nuQ128:[String(a),String(b)],formQ128:p,display:p.map(k=>Number(k)/Number(nU))});
  }
  sideRows.push({side:side?'north':'south',reserveQ128:String(model.zeroTraceReserve),row});
 }
 return {status:'Directed full-cap variational form at actual ordered angular frequencies using all ten physical turning layers.',state:qState,cells,sideRows};
}
if(process.argv[1]&&resolve(process.argv[1])===fileURLToPath(import.meta.url)){
 const read=name=>JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-'+name+'.json',import.meta.url),'utf8'));
 const out=priceMeasuredPortLayers(read('amplitude-frozen-conformal-metric-data'),read('R487-low-schur-complete-material-receipt'),read('R487-low-schur-optical-row-prices-receipt'));
 console.log(JSON.stringify(out,null,2));
}
