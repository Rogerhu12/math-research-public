import {moderateMaterialTransfer} from './2026-12-07-e68bc6c3-amplitude-moderate-wave-test.mjs';
import {firstCross} from './2026-12-07-e68bc6c3-R547-opposite-wave-pairs.mjs';

export function bodyPair(source,first,arrow) {
  const plus=(x,y)=>(x+y)*(1+16*Number.EPSILON);
  const up=x=>Math.ceil((x+1e-12)*1e9)/1e9;
  const dn=x=>-up(-x);
  const all=source.body.map(([geometry,...p])=>{
    p.sort((a,b)=>a.part-b.part);
    if(p.length!==2||p.some((x,i)=>x.hash!==geometry.hash||x.side!==geometry.side||x.nodes!==2048||x.cut!==268||x.parts!==2||x.part!==i||x.steps!==18113)||
       p[0].indices[0]!==0||p[0].indices[1]!==p[1].indices[0]||p[1].indices[1]!==18113||p[0].times[1]!==p[1].times[0])throw Error('incomplete central waves');
    const from=source.starts[geometry.side].find(x=>x.order===geometry.order);
    const different=from.full!==geometry.hash;
    const g=JSON.parse(JSON.stringify(geometry));
    let peak=plus(Math.max(...p.map(x=>x.peak)),different?4e-6:0);
    const B={peak};
    for(const key of ['integral','southReciprocal','southSqrt','northReciprocal','northSqrt'])
      B[key]=plus(plus(p[0][key],p[1][key]),different?(key.endsWith('Reciprocal')?1e-7:1e-9):0);
    if(different) {
      for(const port of ['own','opposite']){
        const [height,num]=source.turnDeltas[[g.side,g.order,port].join('-')];
        if(height[0]>1.75e-14||height[1]>1.56e-11||height[2]>2.18e-8||num[0]>2.14e-12||num[1]>2.66e-9)throw Error('root patch exceeds the proved bounds');
      }
      for(const k of Object.keys(g.sets.all))g.sets.all[k]=plus(g.sets.all[k],1e-7);
      g.dualTest=plus(g.dualTest,1e-8);
    }
    return [g,B];
  });
  const z=firstCross(...first.caps),prices=[],selected=[],baseline=[];
  for(const i of [10,13])for(const j of [10,13]){
    const [g,L]=all.find(([v])=>v.side===0&&v.order===i),[h,R]=all.find(([v])=>v.side===1&&v.order===j);
    const fee=moderateMaterialTransfer({bounds:source.geometry,waves:[g,h]},arrow).finalGate(L.peak,R.peak,
      {southL:L.southReciprocal,northL:L.northSqrt,southR:R.southSqrt,northPlainR:R.northSqrt,northR:R.northReciprocal,plainL:L.integral},h.dualTest*1.000001);
    const id=prices.length,[a,b]=z.pairedButNotYetPropagated[id],[l,r]=first.caps[1].endpoint.minusTrialW[id];
    prices.push(fee);selected.push([dn(a-fee.total),up(b+fee.total)]);baseline.push([dn(l-fee.total),up(r+fee.total)]);
  }
  function det(m){
    const p=(a,b)=>a.flatMap(x=>b.map(y=>x*y));
    const d=p(m[0],m[3]),c=p(m[1],m[2]);
    return [dn(Math.min(...d)-Math.max(...c)),up(Math.max(...d)-Math.min(...c))];
  }
  return {centralWithPrescribedCorrectedMomenta:baseline,centralDet:det(baseline),
          centralPlusSignedCapTests:selected,intermediateDet:det(selected),prices};
}

if (typeof process!=='undefined'&&process.argv[1]&&import.meta.url===new URL('file:'+process.argv[1]).href) {
 const {readFileSync}=await import('node:fs');const get=s=>JSON.parse(readFileSync(new URL(s,import.meta.url),'utf8'));
 const r=get('./2026-12-07-e68bc6c3-R547-corrected-central-wave-receipt.json');
 const z=bodyPair(r.input,get('./2026-12-07-e68bc6c3-R547-opposite-wave-pairs-receipt.json'),get('./2026-12-07-e68bc6c3-amplitude-r540-arrow-transfer-receipt.json'));
 if(JSON.stringify(z)!==JSON.stringify(r.output))throw Error('central wave price changed');console.log(z);
}
