import { moderateMaterialTransfer } from './2026-12-07-e68bc6c3-amplitude-moderate-wave-test.mjs';
import { readFileSync } from 'node:fs';

const read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
const up=x=>x>0?x*(1+16*Number.EPSILON):0;
const down=x=>x-1e-12;
const upper=x=>x+1e-12;

export function priceOrderTen(raw,geometry,arrow){
  const expected=['461332b68a8f4a54e270d755a93f0ae21a27661353653348c5428dc9849ccc98','3f280ea1474ab1146ea7c5c1903acdc7a5abf0ab67be7d0899b84704bedc6f10'];
  const sums=expected.map((hash,side)=>{
    const p=raw.parts.filter(a=>a.side===side).sort((a,b)=>a.part-b.part);
    if (p.length!==2 || geometry.waves[side].hash!==hash ||
        p.some((a,i)=>a.hash!==hash||a.part!==i||a.parts!==2||a.nodes!==2048||a.cut!==268||a.steps!==18113) ||
        p[0].indices[0]!==0 || p[0].indices[1]!==p[1].indices[0] || p[1].indices[1]!==18113 ||
        p[0].times[1]!==p[1].times[0] || p[0].subcells+p[1].subcells!==18695) throw Error('incompatible trial or coverage');
    const q={peak:Math.max(p[0].peak,p[1].peak)};
    for(const k of ['integral','southReciprocal','northSqrt','southSqrt'])q[k]=up(p[0][k]+p[1][k]);
    return q;
  });
  const [L,R]=sums,terminal=raw.endpoint.minusTerminalWronskian;
  const test=up(raw.endpoint.boundOnTestOfDisplacementAndMomentumResidual*1.000001);
  if(test>87.09)throw Error('trace price');
  const eS=up(58.236*L.southReciprocal),eN=up(138.726*(.395*eS+L.northSqrt));
  const product=up(3.89*(1.241*eS*R.southSqrt+28.575*eN*R.northSqrt+
                         1.241*L.northSqrt*R.northSqrt));
  const signed=up(test*L.integral);
  const baseFee=up(signed+product);
  const integrals={southL:L.southReciprocal,northL:L.northSqrt,southR:R.southSqrt,
                   northPlainR:R.northSqrt,plainL:L.integral};
  const medium=moderateMaterialTransfer(geometry,arrow).finalGate(L.peak,R.peak,integrals,test);
  const enclosure=fee=>[down(terminal[0]-fee),upper(terminal[1]+fee)];
  return {sums,base:{testing:test,eS,eN,signed,product,fee:baseFee,minusW:enclosure(baseFee)},
          moderate:{...medium,minusW:enclosure(medium.total)}};
}
if(process.argv[1] && import.meta.url===new URL('file:'+process.argv[1]).href){
  const prefix='./2026-12-07-e68bc6c3-amplitude-';
  console.log(JSON.stringify(priceOrderTen(read(prefix+'order-ten-material-band-input.json'),
              read(prefix+'material-wave-geometry-receipt.json'),read(prefix+'r540-arrow-transfer-receipt.json')),null,2));
}
