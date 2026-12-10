// Original two-edge physical continuation, with the measured real switch estimates.
import {readFileSync} from 'node:fs';
const sourceText=file=>readFileSync(new URL(file,import.meta.url),'utf8');
const pr=sourceText('r634_additional_complete_exterior_arms.mjs');
const patch=sourceText('r634_two_physical_rows_at_24576.mjs');
const original=sourceText('../2026-12-10-e68bc6c3-R634-two-physical-coordinates-through-all-exterior-histories.mjs');
const start=pr.indexOf("const i=patch.indexOf"),end=pr.indexOf("const middle=JSON.parse");
if(start<0||end<=start)throw Error('base evaluator changed');
const base=Function('original','patch',pr.slice(start,end)+'return base;')(original,patch);
const i=pr.indexOf('const body=`'),j=pr.indexOf('`;\nconst rows=',i);
if(i<0||j<i)throw Error('arm evaluator changed');
let body=pr.slice(i+12,j);
const input=JSON.parse(readFileSync(process.argv[2]));
const drift=JSON.parse(readFileSync(process.argv[3]));
for(const e of [0,1])for(const [k,mode] of input.physicalOrders[e].entries()){
 const pos=drift.physicalOrders[e].indexOf(mode);
 if(pos<0)throw Error('unmeasured incident');
 for(const key of ['nearForcing','literalMiddle']){
  if(input[key][e].some((v,c)=>v[k]!==drift[key][e][c][pos]))throw Error('different literal input');
 }
 if(input.sourceCosts[e][0][k]!==drift.sourceCosts[e][0][pos])throw Error('different zero-height projection');
 input.sourceCosts[e][1][k]=Math.min(input.sourceCosts[e][1][k],drift.sourceCosts[e][1][pos]);
}
const insert=String.raw`
const finish=[0,1,2,3,4,7,...Array.from({length:20},(_,i)=>2**(i+4)-1)];
const begin=finish.map((_,i)=>i?1+finish[i-1]:0);
if(finish.at(-1)!==2**23-1)throw Error('frequency endpoints');
function action(e){
 const p=physical(e),bounds=drift.truePressureSwitchPrices[e].map(a=>a.map(decimal));
 const axes=drift.trueEnergyMajorants[e].map(row=>row.map(decimal));
 if(axes.length!==4||axes.some((v,i)=>v.length!==(i<2?7:9))||bounds.some(a=>a.length!==26))throw Error('energy and switch groups');
 const tents=finish.map(j=>tentK(p,j));
 const norm=x=>rt(add(...x.map(sq)));
 function energy(x){
  const all=rt(add(...x.map((v,i)=>mul(sq(v),tents[i]))));
  return min(all,...axes.map(axis=>{
   const retained=rt(add(...axis.map((v,i)=>mul(v,sq(x[i])))));
   const exterior=rt(add(...x.slice(axis.length).map((v,i)=>mul(sq(v),tents[i+axis.length]))));
   return add(retained,exterior);
  }));
 }
 const lift=mul('1.69',rt(min(...axes.map(axis=>{
  const low=max(...axis.map((v,i)=>div(v,pow(add(1,sq(begin[i])),div(1,3)))));
  const n=1+finish[axis.length-1];
  const high=add(div(add(p.R,mul(p.J,add(div(p.D,p.l),mul(100,p.l)))),pow(add(1,sq(n)),div(1,3))),
    mul('1.5',p.J,pow(p.D,div(2,3)),pow(div(mul(9,p.c),6),div(1,3))));
  return add(low,high);
 }))));
 // The exact unrestricted high-dyad sum in universal(e) was checked on the same
 // test geometry. Since every tent weight exceeds 1, it also buys the L2 tail.
 const beyond=e?'.67':'1.47';
 const weak=add(mul(lift,add(energy(bounds[0]),beyond)),
    mul('1.42',p.R,add(norm(bounds[0]),beyond)),mul('5.4',p.g0));
 return {weak,impulse:(r,b,ph,tail)=>{
  const S=bounds[1],big=2**16;
  const candidates=[2**14,2**15,big].map(k=>{
   const leg=S.map((v,i)=>begin[i]<k?v:Q(0));
   const remainder=add(tail,...S.flatMap((v,i)=>begin[i]>=k&&begin[i]<big?
      [mul(v,ph,exp(neg(mul('.0004',begin[i]))))]:[]));
   return add(mul(r,energy(leg)),mul(b,norm(leg)),remainder);
  });
  return min(...candidates);
 }};
}
const measuredActions=[action(0),action(1)];
lt(measuredActions[0].weak,'1500.821','whole southern weak test');
lt(measuredActions[1].weak,'883.884','whole northern weak test');
`;
function change(a,b){if(body.split(a).length!==2)throw Error('arm source changed: '+a);body=body.replace(a,b)}
change('const strongAll=[];',insert+'\nconst strongAll=[];');
change('op=realNorm(e).weak','op=min(realNorm(e).weak,measuredActions[1-e].weak)');
change('const strongCap=add(rt(add(...sig)),tail);','const strongCap=min(add(rt(add(...sig)),tail),measuredActions[e].impulse(r,b,ph,tail));');
const rows=Function('middle','source','drift',base+body)(input,input,drift);
console.log(JSON.stringify(rows));
