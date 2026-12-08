import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
const stem='./2026-12-07-e68bc6c3-',read=n=>readFileSync(new URL(stem+n,import.meta.url),'utf8');
const once=(s,a,b)=>{if(s.split(a).length!==2)throw Error(a);return s.replace(a,b);};
export function price(Q,mid,outer,rows,template,polar){
 let s=template.slice(template.indexOf('const sum='),template.indexOf('export function'));
 s=once(s,"I('1.681389e-9')","I('2.824e-11')");
 s=once(s,"mul(I('1.25'),I(x))","I(x)");
 s=once(s,"i===56,I('1.235')","false,I('1.235')");
 // The actual nonnegative compact-control support is wholly on the negative side.
 const natural=Function(...Object.keys(Q),s+'\nreturn natural;')(...Object.values(Q))(mid,outer,{jets:rows.middle,s:rows.polar[0].jets,n:rows.polar[1].jets});
 const maxF=Math.max(...natural.summary.map(p=>p.F));
 s=polar.split('\n').filter(l=>!l.startsWith('import ')).join('\n').replaceAll('export ','').split('if(typeof process')[0];
 s=once(s,"I('.000064895')","I('"+String(Math.ceil((maxF+1e-16)*1e12)/1e12)+"')");
 s=once(s,"const q=I('2.849424e-12'),qp=I('2.047814e-11'),qa=I('2.436718e-12');","const q=Z,qp=Z,qa=Z;");
 s=once(s,"prod(I('1.01'),I('1.01'),I('1.01'))","Array(46).fill(I('1.01')).reduce(mul,U)");
 s=once(s,'sqrt(I(7))','sqrt(I(93))');s=once(s,'sqrt(I(6))','sqrt(I(92))');
 s=once(s,"I('2.135727e-9')","I('2.824e-11')");
 s=s.replace(/const jet=\(side===[^;]+;/,"const idx=side==='south'?0:1,jet=rows.polar[idx].cut.map(I);");
 s=once(s,'prod(I(2),sq(wh),c)','mul(sq(wh),c)');s=s.replaceAll('prod(I(9),','prod(I(138),');
 s=once(s,'const Delta0=sum(I(base0),div(add(annularP,polarNormal),sq(wl)));',"const Delta0=I(idx?'9.401416e-11':'7.138424e-11');");
 s=once(s,'const Delta1=sum(I(base1),div(add(annularAngular,polarAngular),sq(wl)));',"const Delta1=I(idx?'1.326e-8':'1.010e-8');");
 // p1 is known at exp(.005); pay the entire H^(-1/2) multiplier on this narrower algebra.
 s=once(s,'const raw=mul(I(8),','const raw=mul(I(11),');
 const raw=Function(...Object.keys(Q),'rows',s+'\nreturn priceR559()')(...Object.values(Q),rows);
 const {I,add,mul,div,sub,exp,U,toFloat}=Q,top=x=>toFloat(x)[1];
 const caps=raw.caps.map(c=>{
  const a=I(c.relativeRaw),grip=add(a,mul(I('1e-8'),add(I(c.zeroTurnL2Squared),I(c.nonmeanTraceSquared))));
  return {side:c.side,zeroTurnL2Squared:c.zeroTurnL2Squared,nonmeanTraceSquared:c.nonmeanTraceSquared,Qbridge:c.Qbridge,relativeRaw:c.relativeRaw,rawExcess:c.rawVersusNaturalPoissonExcess,gripRelative:top(grip),gripExcess:top(div(grip,sub(U,grip)))};
 });
 return {natural,caps};
}
const rows=JSON.parse(readFileSync(process.argv[2]));
console.log(JSON.stringify(price(Q,JSON.parse(read('R539-middle-radial-coefficient-receipt.json')),JSON.parse(read('R539-outer-polar-coefficient-receipt.json')),rows,read('R568-complete-positive-graphs.mjs'),read('R556-raw-polar-response.mjs'))));