// Physical upper-cap changes obtained by independently refilling the selected R460 disk.
import {readFileSync,writeFileSync} from 'node:fs';
import {physicalPort} from './2026-12-06-e68bc6c3-amplitude-seven-harmonic-shoulder-port.mjs';
import {labelFlow} from './2026-12-06-e68bc6c3-amplitude-curvature-label-forward.mjs';
import {parallelPort} from './2026-12-06-e68bc6c3-amplitude-variable-negative-goursat-port.mjs';
function existing(file,start,end,ret){
 const txt=readFileSync(new URL(file,import.meta.url),'utf8');
 const i=txt.indexOf(start),j=txt.indexOf(end,i);if(i<0||j<0)throw Error('missing source declaration');
 return new Function(txt.slice(i,j)+';return '+ret)();
}
const fact=existing('./2026-12-06-e68bc6c3-r460-selected-twelve-harmonic-floating-trial.mjs','function refCore','const [definition, output','fact');
const switchedMetric=existing('./2026-12-06-e68bc6c3-amplitude-early-fourfold-physical-cuts.mjs','function switchedMetric','const [prefix,','switchedMetric');
const [out,firstArg='1',lastArg='12',pairsArg='448',specific]=process.argv.slice(2);
if(!out)throw Error('output path required');
const donor={E:3.4,f:.01892,b:.10406,a:1.566911390669948371};
const nh=specific?22:18,nr=specific?300:180,filled=fact(nh,nr,donor),labels=Number(pairsArg);
function cap(h){
 const H=Array(nh+1).fill(0);for(let j=0;j<h.length;j++)H[j+1]=h[j];const sol=filled(H);
 const seed={...donor,h,dr:sol.d};const base=physicalPort(1.56,.18,seed,320,1024,56);
 const first=switchedMetric(base,-.22,.025,[]),kick=labelFlow(base,null,{n:labels,cut:.07,steps:140,damp:.08,metric:first});
 if(!kick.ok)throw Error('opening not covered');
 const [w,u,k]=first(.07),initial={q:kick.q,p:kick.p,w0:w,u0:u,k0:k,
  sTrace:kick.q.map((a,i)=>(kick.p[i]*kick.p[i]+k)/a),
  info:{ax:kick.ax,peak:Math.max(kick.peak,base.info.peak)}};
 const central=switchedMetric(initial,-.22,.02,[[.32,-.48,.046]]);
 const end=parallelPort(initial,central,.581/2,labels,1024,42);
 if(!end.ok)throw Error('upper cap did not reach physical cut 42');
 return {port:end.last,poleCorrection:sol.H[0][0],positiveUpdate:sol.err,
         fullPeak:Math.max(end.last.info.peak,initial.info.peak)};
}
if(specific){
 const h=JSON.parse(specific);const result=cap(h);
 writeFileSync(out,JSON.stringify({...result.port,positivePoleCorrection:result.poleCorrection,
                                  positiveIteration:result.positiveUpdate,fullCapPeak:result.fullPeak}));
}else{
 const columns=[];
 for(let j=Number(firstArg);j<=Number(lastArg);j++){
  const h=Array(j).fill(0);h[j-1]=.00015/(4*j)**2;
  const plus=cap(h);const minus=cap(h.map(a=>-a));
  const diff=(a,b)=>a.map((v,i)=>(v-b[i])/.30);
  columns.push({j,dq:diff(plus.port.q,minus.port.q),dp:diff(plus.port.p,minus.port.p),
   dPole:(plus.poleCorrection-minus.poleCorrection)/.30,
   peak:[plus.fullPeak,minus.fullPeak]});
  writeFileSync(out,JSON.stringify({unit:'.001/(4j)^2',columns}));
  console.log(j,Math.max(...columns.at(-1).dq.map(Math.abs)),Math.max(...columns.at(-1).dp.map(Math.abs)));
 }
}
