import {writeFileSync} from 'node:fs';
import {join} from 'node:path';
import {readBalancedMeridianInput} from './2026-12-07-e68bc6c3-R580-balanced-meridian-input.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {prepareDirectedMetricClock} from './2026-12-06-e68bc6c3-R487-directed-metric-primitive.mjs';
import {fromFloat,sub} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

// Floating centers select new trials. The exact weak residual is verified separately.
const [input,folder]=process.argv.slice(2);
const packet=readBalancedMeridianInput(input), st=packet.cutState;
const metric=eta=>directedR487Metric(packet.metricData,{eta,lambda:st.lambda_metric,order:9});
const mb=metric(st.gamma), mp=metric(st.gamma+1/8192);
const cuts=[...new Set([...packet.jets.times,5.05,6])].sort((x,y)=>x-y);
const clock=prepareDirectedMetricClock(mb,cuts,{tolerance:'1e-18'});
if(clock.pieces.length!==11906)throw Error('physical meridian input');
const mid=v=>(Number(v[0])+Number(v[1]))/2**161;
let gLeft=0;
const rows=[];
for(const p of clock.pieces){
 const {a,b,model:m}=p,h=(b-a)/2;
 const n=mp.model(sub(fromFloat(a),mb.southJoin),sub(fromFloat(b),mb.southJoin));
 const u=m.u.map(mid),k=m.k.map(mid),aux=m.u.map((v,i)=>mid(sub(n.u[i],v))*8192);
 const auxt=m.k.map((v,i)=>-mid(sub(n.k[i],v))*8192);
 const q=aux.map((v,i)=>h*v/(i+1));
 const g=[gLeft+q.reduce((sum,v,i)=>sum+(i%2?-v:v),0),...q];
 gLeft+=2*q.reduce((sum,v,i)=>sum+(i%2?0:v),0);
 rows.push([a,b,...p.reciprocal.map(mid),...u,...k,...g,...aux,...auxt]);
}
writeFileSync(join(folder,'newton-metric.bin'),Buffer.from(new Float64Array(rows.flat()).buffer));
console.log('R596_NOMINAL_METRIC',JSON.stringify({panels:rows.length,width:rows[0].length,northernScale:gLeft}));