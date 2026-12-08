/* Direct physical contour price for the reference meridian source. */
import {readFileSync} from 'node:fs';
import {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const read=x=>JSON.parse(readFileSync(new URL(x,import.meta.url),'utf8'));
const coeff=read('2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json').parts.residual.coefficientwiseWholeRadialBounds;
const strip=read('2026-12-07-e68bc6c3-R567-balanced-angular-strip-receipt.json').rows.find(r=>r.widthY==='.18');
if(coeff.length!==195||strip.physicalPhi<.07158||strip.ReW<=.37684)throw Error('missing true contour');
const sum=coeff.reduce((a,v,j)=>add(a,mul(mul(I(v),I('1.00000000000002')),exp(scale(I('.180000000000001'),j)))),Z);
const W=I('.37684'),d=I('.07158'),M=div(sum,mul(W,sqrt(W))),e=exp(scale(d,-355));
const sup=div(mul(scale(M,2),e),sub(U,exp(scale(d,-1)))),l2=mul(mul(sqrt(I(2)),M),e);
const m=read('2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json');
let i4=mul(I('5.461'),sq(sq(I('.208'))));
for(let i=0;i<96;i++){
 const h=add(sub(I(m.groups[i+1]),I(m.groups[i])),I('5e-12'));
 const w=mul(I(Math.max(m.upper[i][7],i===56?1.594:0)),I('1.0000000000001'));
 i4=add(i4,mul(h,sq(sq(w))));
}
const H=div(mul(sqrt(i4),l2),sqrt(I(1+1065**2)));
console.log(JSON.stringify({Fstrip:toFloat(sum)[1],FJstrip:toFloat(M)[1],
 allTimeReferenceTailSup:toFloat(sup)[1],sliceL2:toFloat(l2)[1],integralW4:toFloat(i4)[1],
 bodyDualAbove354:toFloat(H)[1],bodyDualAbove46:toFloat(sqrt(add(sq(I('1.505905e-14')),sq(H))))[1]}));
