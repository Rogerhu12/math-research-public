import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {directedR487Metric,MetricSplit} from '../2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {I,U,sub,fromFloat} from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

function read(name,hash,parse=true){
 const raw=readFileSync(new URL('../'+name,import.meta.url));
 const h=createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
 if(h!==hash)throw Error('unexpected '+name);
 return parse?JSON.parse(raw):null;
}
const pre='2026-12-06-e68bc6c3-';
read(pre+'R487-directed-metric-time-model.mjs','295ef390557a4d7339524db82c93c69926b8fbc9',false);
read(pre+'R487-directed-time-algebra.mjs','7f6bc48900087f2fd2fe174210849a15fe3d9ab9',false);
const original=read(pre+'R487-final-physical-turning-circles-receipt.json','d593df4b9ce3130ca00fc10c3c2facbc354ae243');
const data=read(pre+'amplitude-frozen-conformal-metric-data.json','b844742506799542ecd964a445608022326d098d');
function middle(){

const originalEta=original.eta,lo=originalEta-1.336e-10,hi=originalEta+1.336e-10;
if(sub(fromFloat(originalEta),fromFloat(lo))[0]<I('.0000000001335')[1]||sub(fromFloat(hi),fromFloat(originalEta))[0]<I('.0000000001335')[1])throw Error('eta gate');
const answer=[];
for(const [a,b] of [['-.342','-.0227'],['1.6615','2.479']])for(const eta of [lo,hi]){
 const model=directedR487Metric(data,{eta,lambda:0,order:0}),start=I(a)[0],end=I(b)[1],stack=[[start,end]],floor=I('.000001')[1];let loK=null,count=0,visited=0;
 while(stack.length){const [u,v]=stack.pop();if(++visited>200000)throw Error('budget');let lower=null;try{const z=model.evaluate([u,v],U,[u,v]);lower=z.k[0][0]-z.kError[1];}catch(err){if(!(err instanceof MetricSplit)&&!String(err).includes('exp')&&!String(err).includes('zero divisor'))throw err;}
  if(lower!==null&&lower>=floor){if(loK===null||lower<loK)loK=lower;count++;continue;}const m=(u+v)>>1n;if(m===u||m===v)throw Error('empty interval or unproved positive curvature '+[u,v,lower].join());stack.push([u,m],[m,v]);}
 answer.push([a,b,eta,count,String(loK)]);
}return answer;
}
const middleClock=middle();
const prefixMinimaQ128=[38051155339693069515303803879344218n,214481258795975312950340593138474272799n];
for(const n of prefixMinimaQ128)if(n*10000n<=1n<<128n)throw Error('original whole collar minimum');
const SCALE=10n**60n;
function R(x){if(typeof x==='bigint')return x;const [a,b='']=String(x).split('.');if(!/^[0-9]*$/.test(a+b)||b.length>60)throw Error('decimal');return BigInt((a||'0')+b.padEnd(60,'0'));}
const sum=(...x)=>x.map(R).reduce((a,b)=>a+b,0n);
const ceil=(a,b)=>(a+b-1n)/b;
const mul=(...x)=>x.map(R).reduce((a,b)=>ceil(a*b,SCALE),SCALE);
const div=(a,b)=>ceil(R(a)*SCALE,R(b));
function sqrt(x){let n=R(x)*SCALE;if(!n)return 0n;let h=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const t=(h+n/h)/2n;if(t>=h)return h*h===n?h:h+1n;h=t;}}
const lt=(a,b)=>{if(R(a)>=R(b))throw Error('strict price');};

const lat0=R('.0097'),slip=R('0.00000000000000000001'),wscale=div(1,mul(lat0,lat0));
lt(wscale,11000);
lt(div(mul('.79',1),mul('.898','.898','.242')),5);
lt(div(1,'.4723'),div(1,'.47'));
lt(sum(mul(2,180000),div(mul(3,170000),'.612')),1300000);
const d0=R('.023'),el0=R('.00000000005'),c0=R('3.13'),H1c=R('520000000000');
lt(div(1,d0),44);lt(div('1.477','.4723'),c0);
lt(mul(el0,20,'12.252',4),mul('.0000001','.6443'));
const grad=sum(div(1,d0),div(sum(1,mul(c0,c0)),el0));
lt(sum(mul(2,grad),mul(sum(1,mul(2,'3.043','3.043')),'646.515','646.515'),4000000),H1c);
lt(mul('10000000',slip,H1c),'.06');
lt(div('1.02','.999975'),2);lt(div('1.601','.0097'),166);lt(div('.75','.0097'),78);
lt(div(mul('.79',20),mul('.0097','.0097')),170000);
lt(div(16,mul('.0097','.0097')),180000);
lt(div(20,mul('.0097','.0097')),220000);lt(div(3,'.47'),7);
const b=sqrt(sum(1,div(4,mul(3,slip)))),out=[];
for(let i=0;i<3;i++){
 const [G,F,H]=Array.from({length:3},(_,j)=>R(i===j?1:0)),l0=R('.0005'),s0=R('.0000005');
 const lift=mul(G,sum(sqrt(sum(div(1,l0),div(l0,3))),div(sqrt(div(mul(60,l0,l0),12)),s0)));
 const rhs=sum(mul('646.515',sqrt('5.75'),F),mul(sqrt('486375.402'),H),mul('30.639',sqrt('10.23'),lift));
 const U2=mul(sqrt(2),sqrt(H1c),div(rhs,'.94'));
 const h=mul(4,b,U2),p=sum(mul(200,b,U2),mul(sqrt(6),sum(div(mul(800,b,U2),slip),mul(100,b,U2))),mul(6,F));
 const th=div(mul(4,h),slip),thh=div(mul(32,h),mul(slip,slip)),ht=mul(45,sum(p,mul(100,th))),htth=div(mul(4,ht),slip);
 const st=mul(wscale,sum(htth,mul('1.002',th))),tt=mul(wscale,sum(thh,mul('1.002',ht)));
 const ss=div(sum(mul('8.22',tt),mul(3,st),mul('1300000',sum(h,mul(166,ht),mul(78,th))),mul(220000,5,sum(thh,mul(1000,th))),mul(220000,F)),'.47');
 out.push([h,div(ht,lat0),div(th,lat0),ss,st,tt,mul(wscale,ht),mul(wscale,th)].map(v=>String(ceil(v,SCALE))));
}
console.log(JSON.stringify({middleClock,inputStrip:'.000021',outputStrip:'0.0000000000000000000025',order:['turnHeight','annularDensity','cutDensity'],weights:out}));
