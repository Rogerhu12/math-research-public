import fs from 'node:fs';
import {createFrozenMetric} from '../2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric.mjs';
import {makeR487TimeJets} from '../2026-12-06-e68bc6c3-R487-metric-time-jets.mjs';
import {logBump,logBumpJet} from '../2026-12-06-e68bc6c3-R487-physical-log-bump-time-jets.mjs';

const meta=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const data=JSON.parse(fs.readFileSync(new URL('../2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)));
const opts={eta:meta.eta,lambda:meta.lambdaMetric,logBump,logBumpJet};
const metric=createFrozenMetric(data,opts),jets=makeR487TimeJets(data,opts);
const roots=[4.671418214845624,6.230920331077978],end=meta.times.at(-1);
const times=[0,end,...roots,...meta.times.filter(t=>t<roots[0]||t>roots[1])];
for(const t of metric.pieceBreaks??[]){
  const x=t+metric.southJoin;
  if(x>0&&x<end&&(x<roots[0]||x>roots[1]))times.push(x);
}
for(const [side,root] of roots.entries())for(const dt of [1e-7,1e-6,1e-5,1e-4,.001,.01,.03,.1])
  times.push(root+(side?1:-1)*dt);
const rows=[...new Set(times)].sort((a,b)=>a-b).map(t=>{
  const v=jets.at(t);return [t,metric.at(t).w,v.u,v.k,v.kp,v.kpp];
});
fs.writeFileSync(process.argv[3],JSON.stringify(rows));

