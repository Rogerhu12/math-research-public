/* Separate the residual potential on the actual four-mode solution, retaining all 25 material modes in the test. */
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { I, U, Z, add, sub, mul, div, sq, sqrt, scale, toFloat } from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const prefix = './2026-12-07-e68bc6c3-';
const path = new URL(prefix + 'R562-whole-material-body-transfer.mjs', import.meta.url);
const source = readFileSync(path, 'utf8');
const blob = createHash('sha1').update('blob ' + Buffer.byteLength(source) + '\0').update(source).digest('hex');
if (blob !== '3d79a5ceea9edc4840a3dcb1b0f7d18ec1c6a809') throw Error('Use the R562 source at its recorded Git blob.');
function specificReplacement(text, from, to) {
  if (text.split(from).length !== 2) throw Error('Reference branch mismatch');
  return text.replace(from, to);
}
let adjusted = specificReplacement(source, 'potential=m===15?', 'potential=m!==7?');
adjusted = specificReplacement(adjusted, 'width,sum(m===15?', 'width,sum(m!==7?');
adjusted = adjusted.split('if(process.argv')[0].replace(/from '(\.\/[^']+)'/g, (_, name) => 'from ' + JSON.stringify(new URL(name, path).href));
const { materialBodyTransfer } = await import('data:text/javascript;base64,' + Buffer.from(adjusted).toString('base64'));
const read = n => JSON.parse(readFileSync(new URL(prefix + 'R539-' + n + '-coefficient-receipt.json',import.meta.url),'utf8'));
const mid = read('middle-radial'), polar = read('outer-polar');
const geometry = ([l,r],w) => [r<4.6473 || l>6.757 ? Z : mul(I('13.261'),w), r<4.6473 ? Z : I('1.235')];
const body = materialBodyTransfer(mid,polar,3), amplitude=materialBodyTransfer(mid,polar,3,undefined,geometry);
if (!(body.gradientCoefficient < .000017647 && body.pointwise.potential < .000011810 && amplitude.volumeEtaOver16 < .000007899)) throw Error('Local coefficient enclosure failed.');
function prices() {
const sum=(...xs)=>xs.reduce(add,Z);
let c=U;
for(let j=1;j<=24;j++)c=add(c,div(I(2),sqrt(I(1+9*j*j))));c=sqrt(mul(I('1.000000001'),c));
const W=I('.630'),w=I('1.724'),P=I('1.52'),A=I('.515'),v=I('2.213'),scaleJ=I('3.64'),nabla=div(scale(mul(mul(w,scaleJ),sqrt(add(sq(P),sq(A)))),2),sqrt(W)),R=I('3.725e-8'),cap=I('1.2e-12'),K=I('2.135727e-9'),kw=I('12.1'),T=I('11.971'),G=I('1.235'),Gp=I('22.87'),re=add(R,cap);
const C=m=>toFloat(m)[1],normProd=mul(c,add(div(I(2),W),nabla)),base=div(scale(mul(sq(w),I('1.885e-9')),3),mul(sq(W),sqrt(W))),costN=sum(scale(mul(re,normProd),3),div(scale(mul(K,kw),3),W),base),field=sum(I('0.000017647'),I('1e-8'),I('0.000003387'),mul(I('.6'),I('6.692e-8')),costN);
const av=sub(div(scale(v,6),W),U),avd=scale(add(div(mul(w,sqrt(add(sq(P),sq(A)))),W),mul(v,nabla)),6),gn=mul(G,av),Ceta=sum(gn,mul(Gp,av),mul(G,avd)),ev=div(add(mul(re,Ceta),mul(mul(K,kw),mul(sqrt(T),gn))),I(16)),eta=sum(I('0.000007899'),I('0.000007131'),I('5e-8'),ev),frozen=I('0.000000128547');
return Object.fromEntries(Object.entries({c,nabla,normProd,base,costN,field,av,avd,Ceta,ev,eta,whole:sqrt(sum(sq(field),sq(eta),sq(frozen)))}).map(([k,v])=>[k,C(v)]));
}
console.log(JSON.stringify({cells:body.cells,gradient:body.gradientCoefficient,geometric:body.pointwise.potential,amplitude:amplitude.volumeEtaOver16,...prices()}));
