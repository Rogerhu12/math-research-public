/* Original R497 material weak problem with 25 physical modes and two parameters. */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';

const prefix='./2026-12-07-e68bc6c3-R539-';
function read(name){return readFileSync(new URL(prefix+name,import.meta.url),'utf8');}
function kernel(name,sha){
 const text=read(name+'.mjs');
 if(createHash('sha1').update('blob '+Buffer.byteLength(text)+'\0').update(text).digest('hex')!==sha)throw Error('changed radial kernel');
 return text.split('\n').filter(l=>!l.startsWith('import ')).join('\n').replaceAll('export ','').split('if(process.argv')[0];
}
function once(text,from,to){if(text.split(from).length!==2)throw Error('unexpected specialization');return text.replace(from,to);}
const middle=kernel('middle-radial-jet-prices','98a32d31ce81a3b13dcc56ca8b4f22cb11bbc71f');
const polar=kernel('outer-polar-green-prices','78896dc4ff8094ec4173b304f67f00d2ae9f06c5');
const weak=kernel('true-newton-remainder','c951f67b54d49af07417d25e15f13e97b223175d');
const strong=kernel('nonlinear-radial-degree','94944f6fafa4c164b6969656bc6691db736629a5');
const middleRows=Function(once(middle,"const F=supportsShell?mx(shellFree,q(m===3?'5.59948e-9':'5.52433e-9')):shellFree;","const F=mul(j,q('1.885e-9'));")+'\nreturn middleDirectionalRows;')();
const polarRows=Function(once(once(polar,"q('1.70e-9')","q('2.941e-10')"),
 "const cut=capForcing(m,north,E,shell,restored);",
 "const para=north?div(mult(q(3),E),q(16)):0n, f=q(north?'7.38e-15':'3.42e-13'); const cut={total:add(para,f),angular:mult(q(3*m),add(para,f))};")+'\nreturn polarDirectionalRows;')();
function weakRow(radius){
 let s=once(weak,"q(m===3?'1.031':'1.073')","q('1.270')");
 s=once(s,"q('1001.1')","q('"+(radius+1)+".1')");
 s=once(s,'q(1001)','q('+(radius+1)+')');
 s=once(s,'q(1998)','q('+(2*(radius-1))+')');
 s=once(s,"q(b?'.00000722':'.0000690')","q(b?'7.38e-15':'3.42e-13')");
 s=once(s,"const primitive=mul(q(2),ps,dD),drift=mult(q('.00002'),ha);",`
 const G=tube.polar[b].jets[0].map(q);
 const dwCut=add(mul(q(2),G[0]),mul(q('2.0001'),g,q('2.56')),
   mul(q('1.0001'),add(mul(q(2),p0,G[1]),mul(q(2),a0,G[2]),sq(G[1]),sq(G[2]))));
 const ds=mul(q('1.0001'),add(mul(q('.156'),G[4]),mul(q('.0111'),
   add(mult(q('2.00002'),g),mul(q('1.5002'),q('1.588'),dwCut)))));
 const primitive=mul(q(2),ps,dD),drift=mult(ds,ha);`);
 return Function(s+'\nreturn quote;')();
}
export function price(energy,scale,radius){
 if(!Number.isInteger(radius)||radius<200||radius>20000)throw Error('polar radius');
 const mid=JSON.parse(read('middle-radial-coefficient-receipt.json'));
 const out=JSON.parse(read('outer-polar-coefficient-receipt.json'));
 const loads={energy,strong:Array(96).fill('0')},polarLoads={energy,strong:Array(240).fill('0'),cut:'0'};
 const base={middle:middleRows(mid,24,loads),polar:[false,true].map(n=>polarRows(out,24,n,polarLoads))};
 const evaluate=Function('middleDirectionalRows','polarDirectionalRows','tubeWeakRemainder',strong+`
 return function(mid,out,energy,scale,base){
   const r=estimate(24,mid,out,energy,scale,base,{reference:'0'});
   if([r.middleJetRatio,...r.polarJetRatios,...r.polarCutRatios].some(v=>q(v)>=U))throw Error('strong face escaped');
   const amount=q(energy)-mul(q('28190'),q(r.rawWeak.total));
   if(amount<=0n)throw Error('empty weak face');
   const threshold=amount/(10n**17n)*(10n**17n);
   return {energy,scale,admissibleRawFirstResponse:show(threshold),weak:r.rawWeak.total,
    middle:r.middleJetRatio,collar:r.polarJetRatios,cut:r.polarCutRatios,
    realWChange:r.rawWeak.maximumRelativeWChange,complexT:r.rawWeak.cap.map(c=>c.complexT)};
 };`)(middleRows,polarRows,weakRow(radius));
 return {radius,...evaluate(mid,out,energy,scale,base)};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 console.log(JSON.stringify(price(process.argv[2]??'2.3e-10',process.argv[3]??'1.14',Number(process.argv[4]??6500))));
}
