import {readFileSync} from 'node:fs';
import {I,Z,ONE,U,add,sub,abs,fromHex,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
const name='2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json';
const data=JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
const zero=directedR487Metric(data,{eta:0,lambda:0,order:1}),one=directedR487Metric(data,{eta:1,lambda:0,order:1});
const l=I(1/64)[0],r=I(17/8)[1],points=[...new Set([l,r,...one.cuts.flat()].filter(x=>x>=l&&x<=r))].sort((a,b)=>a<b?-1:1);
const limit=I(process.argv[2]??'2500')[1];let leaves=0,split=0,worst=0n,where=[],deepest=0;
function cost(a,b,depth){
 const t=[a,b];let z;
 try{const A=one.evaluate(t,U,t),B=zero.evaluate(t,U,t);z=abs(sub(A.k[0],B.k[0]))+A.kError[1]+B.kError[1];}
 catch(e){if(depth>=35)throw e;}
 if(z!==undefined&&(z<=limit||b-a<ONE/1000000000n)){leaves++;if(z>worst){worst=z;where=toFloat(t);}return;}
 if(depth>55)throw Error('uncovered closed interval');
 const c=(a+b)>>1n;split++;deepest=Math.max(deepest,depth+1);cost(a,c,depth+1);cost(c,b,depth+1);
}
for(let j=1;j<points.length;j++)cost(points[j-1],points[j],0);
console.log(JSON.stringify({input:name,kind:'closed full support of the exact amplitude curvature column, both simple-root windows included',support:[1/64,17/8],order:1,leaves,split,deepest,absoluteSupUpper:toFloat([0n,worst])[1],worstInterval:where,conformalBridgeEndTime:toFloat(fromHex(data.knots.at(-1)[0]))}));
