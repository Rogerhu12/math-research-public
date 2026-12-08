/* New complex-root continuation from finite original angles and Harnack.
 * Reuses the exact already published scalar/metric derivative algebra. */
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {alignedScalarRootPrices} from './2026-12-08-e68bc6c3-R603-aligned-scalar-root-prices.mjs';
const pins={
 '2026-12-08-e68bc6c3-R603-aligned-scalar-root-prices.mjs':'9f1d3793d5eb1d443408a3c80dab2aef8fb7bdeb',
 '2026-12-08-e68bc6c3-R596-central-fourier-band.md':'cf59257b2f782ffb2bb5a1a86a927782c0c81eed',
 'r508_physical_material_integral/material_terminal_full.py':'1a2e73737e8e80dc8efbaf8739199080d348713a',
 'r508_physical_material_integral/r603_two_sided_base_jets.py':'e457b5a1f362b1dd8610bba2f4842a16ce5ad597'};
for(const [p,sha] of Object.entries(pins)){const b=readFileSync(new URL(p,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(p);}
function complexRootPrices(A,compute,roots,base,shoulders){
 const {I,U,add,sub,mul,div,sq,exp,toFloat,fromFloat}=A;
 const radius=I('.0027'),wide=I('.07158'),q=div(radius,wide),
  harnack=div(sub(U,q),add(U,q)),bernstein=exp(mul(I(300),radius)),
  data=JSON.parse(JSON.stringify(base));
 const names=['v','v_tau','v_tau_tau','p','p_tau','p_tau_tau','a','a_tau','a_tau_tau',
  'aa','aa_tau','aa_tau_tau','pa','pa_tau','pa_tau_tau','fullThird','fullThirdTheta','lowThird'];
 for(let side=0;side<2;side++){
  const s=data.sides[side],old=base.sides[side],wmin=I(side?'1.59269':'1.00195');
  for(const n of names)s[n]=toFloat(mul(fromFloat(old[n]),bernstein))[1];
  s.WLower=toFloat(mul(fromFloat(old.WLower),harnack))[0];
  s.minusCLower=toFloat(mul(fromFloat(old.minusCLower),harnack))[0];
  s.W=toFloat(div(fromFloat(old.W),harnack))[1];
  s.M=toFloat(div(add(fromFloat(s.pa),mul(fromFloat(s.u),fromFloat(s.a))),sq(wmin)))[1];
 }
 return {physicalXHalfWidth:'.0027',widePositiveHalfPlaneStrip:'.07158',
  originalMobiusDegree:96,largestUsedLinearDegree:98,lowMaterialDegree:46,
  inverseMobiusDerivativeUpper:'3',bernsteinFactor:toFloat(bernstein),
  harnackFactor:toFloat(harnack),complexBase:data.sides,
  rows:compute(A,roots,data,shoulders,{wFloor:['.59','1.05'],cFloor:['.50','.45']})};
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const out=complexRootPrices(A,alignedScalarRootPrices,
 read('2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json'),
 read('2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json'),
 read('2026-12-08-e68bc6c3-R603-root-alignment-shoulders-receipt.json').rows);
const text=JSON.stringify({pins,...out},null,2)+'\n';
if(process.argv[2])writeFileSync(process.argv[2],text);else console.log(text);
