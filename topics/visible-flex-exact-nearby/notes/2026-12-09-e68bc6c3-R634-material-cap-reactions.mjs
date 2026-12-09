// Material end-to-end Wronskians with the actual optical angle as launch parameter.
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync,writeFileSync} from 'node:fs';
import {spawnSync} from 'node:child_process';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {averagedRadialCells,averagedDerivativeBox} from './2026-12-07-e68bc6c3-R557-averaged-radial-envelope.mjs';
import {capLift,capData} from './2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.mjs';
const {I,U,Z,sq,sqrt,add,mul,div,sub,scale,exp,toFloat}=A;
const T=U[0], sum=(...a)=>a.map(I).reduce(add), prod=(...a)=>a.map(I).reduce(mul);
const min=(x,y)=>x[1]<y[1]?x:y, upper=x=>toFloat(I(x))[1];
const qdiv=(x,y)=>div(I(x),I(y));
const data=[
 {m:'.81038798',M:'1.52922261',bL:'2.65',bU:'2.75',qL:'1.007003',qU:'1.007005',
  wL:'.995',wU:'1.010',WL:'.644',WU:'1.671',mu:'20',gs:'6.092',gw:'6.651'},
 {m:'.90156110',M:'1.13941657',bL:'1.34',bU:'1.41',qL:'.919527',qU:'.919528',
  wL:'1.58',wU:'1.61',WL:'1.124',WU:'1.745',mu:'2.19',gs:'1.926',gw:'2.183'}
];
function powerRoot(x,n){
 function lo(y){
  if(y<=1n)return y;
  let a=1n<<BigInt(Math.ceil(y.toString(2).length/n)),q=BigInt(n);
  while(true){const b=((q-1n)*a+y/a**(q-1n))/q;if(b>=a)return a;a=b;}
 }
 const v=I(x),s=T**(BigInt(n)-1n);
 return [lo(v[0]*s),lo(v[1]*s)+1n];
}
const cbr=x=>powerRoot(x,3),six=x=>powerRoot(x,6);
const positiveExp=new Map();
function decay(gap){
 if(!positiveExp.has(gap)){
  // Increase a positive input and invert after binary scaling.
  if(gap>=200000)return [0n,1n];
  let d=I('0.0007'),t=prod(d,gap),z=upper(t);
  const k=Math.max(0,Math.ceil(Math.log2(Math.max(1,z))));
  let y=exp(scale(t,1n,1n<<BigInt(k)));
  for(let q=0;q<k;q++)y=sq(y);
  positiveExp.set(gap,qdiv(1,y));
 }return positiveExp.get(gap);
}
const normPart=new Map();
function uniformPrimitive(j,sm,sc){
 const key=j+'/'+sm[1]+'/'+sc[1];if(normPart.has(key))return normPart.get(key);
 const p=Math.max(1,Math.floor(19*j/20)),two=sqrt(I(2));
 let square=Z;
 for(let l=1;l<p;){
  const h=Math.min(p,Math.max(l+1,Math.ceil(5*l/4)));
  const a=min(sm,prod(two,sc,decay(j-h+1)));
  square=add(square,sq(scale(a,1,3*l))); l=h;
 }
 const prim=min(scale(sm,1,3),sqrt(add(square,sq(scale(sm,1,3*p)))));
 const mean=min(sm,prod(two,sc,decay(j)));
 const out=[prim,mean];normPart.set(key,out);return out;
}
function switchPrice(v,p,mu){
 if(p[1]===0n)return Z;
 const chosen=Math.min(.0003,Math.pow(upper(p)/(2*upper(v)*Math.sqrt(Number(mu))),2/3));
 const h=min(I('.0003'),scale(U,BigInt(Math.max(1,Math.floor(chosen*2**44))),1n<<44n));
 return sum(prod(h,v),qdiv(p,sqrt(prod(mu,h))));
}
const endData=data.map(d=>{
 const b=sqrt(I(d.bU)), m13=cbr(d.m),M13=cbr(d.M);
 return {...d,b0:qdiv(prod('1.002',b),m13),b1:qdiv(prod('1.002',b),prod(d.qL,d.m,m13)),
  weight:prod(six(d.M),sqrt(qdiv(prod(d.qU,d.bU),prod(d.wL,d.WL)))),
  prim:prod('1.002',sqrt(prod(d.wU,d.WU,d.qU,d.M))),
  h0:qdiv(M13,sqrt(I(d.bL))),h1:qdiv(1,prod(d.qL,sqrt(I(d.bL)),sq(m13))),
  shift:qdiv(prod(6,sq(M13)),d.bL)};
});
const states=new Map();
export function materialLaunch(side,j,k,reference=false){
 if(![0,1].includes(side)||!Number.isSafeInteger(j)||!Number.isSafeInteger(k)||j<0||k<j||k>2**32)throw Error('closed finite band');
 const key=[side,j,k,reference].join('/');if(states.has(key))return states.get(key);
 const d=endData[side];
 const dm=j?min(I(2),qdiv(prod(cbr(qdiv(2,3)),sqrt(I('.956')),cbr(3*j+1)),sqrt(I(j)))):I(2);
 function impulse(a,w,analytic,derivative,relative){
  const [primitive,mean]=uniformPrimitive(j,w,analytic);
  const sw=sum(prod(d.prim,primitive),prod(sum(1,prod('2.1',d.prim)),mean));
  return [prod(d.gs,a,switchPrice(sum(prod(d.b1,sum(prod(relative,3*k+900),derivative)),prod(2,d.b0,relative)),
      prod(d.b0,relative),d.mu)),prod(d.gw,a,switchPrice(prod(d.b0,relative),sw,d.mu))];
 }
 let out;
 if(!reference){out=impulse(dm,d.weight,I(3),Z,U);}
 else{
  const di=k>=16?prod('.83',six(k)):prod('2.28',six(1+k));
  const slow=[prod(d.gs,di,sum(prod(d.h1,3*k+900),prod(2,d.h0))),prod(d.gw,di,d.h0)];
  const fast=impulse(k?prod('1.236',six(BigInt(k+1)**5n)):I(2),d.weight,I(3),Z,U);
  const shift=impulse(di,prod(d.weight,d.shift),I(45000),I('180000000'),d.shift);
  out=slow.map((a,i)=>sum(a,fast[i],shift[i]));
 }
 states.set(key,out);return out;
}
export function rayPair(x,y){return prod(qdiv('.3951',sqrt(I(3))),min(mul(x[0],y[1]),mul(x[1],y[0])));}

const sha=buf=>createHash('sha256').update(buf).digest('hex');
const folder=name=>new URL('./'+name,import.meta.url);
function restore(positive,rootPath,dst){
 const get=(name,pin)=>{
  const b=readFileSync(folder(name));const blob=createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
  if(pin&&blob!==pin)throw Error('changed comparison source: '+name);
  return b;
 };
 const prior='2026-12-08-e68bc6c3-R616-complete-local-conformal-caps.mjs';
 get(prior,'7d4ad7c49f18ea4a3cd7e75c9d3812da4829745c');
 get('2026-12-08-e68bc6c3-R616-local-spectral-cap-columns.mjs','b80e4f20c4e50264c93b35995b345a1fffb94011');
 get('2026-12-07-e68bc6c3-R557-averaged-radial-envelope.mjs','a3f8251873b9f88ce72918bb1849c6a7fe46ddef');
 const orig=JSON.parse(get('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'));
 const met=JSON.parse(get('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'));
 const rt=readFileSync(rootPath,'utf8'),line=rt.split('\n').find(l=>l.includes('R607_TWO_ACTUAL_SYMBOLS '));
 const roots=line?JSON.parse(line.slice(line.indexOf('R607_TWO_ACTUAL_SYMBOLS ')+'R607_TWO_ACTUAL_SYMBOLS '.length)):JSON.parse(rt);
 if(sha(JSON.stringify(roots))!=='36c2e20d02a1d01e8e8a729234304976bd5a5361561f53af61d60b6d08e12642')throw Error('physical root symbols');
 const rd=averagedRadialCells(met,orig,{roots},{side:1,end:'.012',cells:512,subcells:16});
 const boxes=[];for(let j=768;j<1792;j+=16)boxes.push(averagedDerivativeBox(rd,j,j+16));
 const boxfile=dst+'/signed-radial-boxes.json',body=JSON.stringify(boxes)+'\n';
 if(rd.count!==8240||sha(body)!=='aa21e896c6870e899d484327f452a15f1d7878f0d8aaccda780c3dacbf5cd2c8')throw Error('signed radial receipt');
 writeFileSync(boxfile,body);
 const child=spawnSync(process.execPath,[fileURLToPath(folder(prior)),positive,rootPath,boxfile],
  {encoding:'utf8',maxBuffer:128*1024*1024});
 if(child.status!==0)throw Error(child.stderr||'cap comparison did not finish');
 const raw=JSON.parse(child.stdout);
 if(raw.orders.length!==23||raw.single.length!==46)throw Error('both complete caps at 23 thresholds');
 writeFileSync(dst+'/two-complete-cap-price-tables.json',JSON.stringify(raw)+'\n');
 return raw;
}
const translated=new Map(),capArms=new Map();
function legData(side,j){
 const key=side+'/'+j;if(!translated.has(key))translated.set(key,capLift(side,j));return translated.get(key);
}
function sep(side,j,m,M){
 const q=capData(side),h=legData(side,j),l=legData(side,m),ll=m||l.c[1]>=legData(side,1).c[1]?l.c:legData(side,1).c;
 const cx=prod(cbr(qdiv(9,4)),sum(prod(q.MU,h.c,ll),prod(36000,sq(q.me),h.r,l.r)));
 const exponent=prod('-.00075',j-M);
 return prod(cx,sqrt(I(2*j*Math.max(1,M))),exp(exponent));
}
function prices(raw){
 const table=raw.single.map(r=>({...r,interval:r.totalQ160.map(BigInt)}));
 function square(side,j){
  const rows=table.filter(r=>r.side===['south','north'][side]&&r.h===r.l&&r.h<=j);
  return rows.length?rows.map(r=>r.interval).reduce(min):null;
 }
 function cap(side,J,K,l,h){
  const key=[side,J,K,l,h].join('/');if(capArms.has(key))return capArms.get(key);
  const candidates=[];
  const real=square(side,Math.min(J,l));if(real)candidates.push(real);
  if(h<J)candidates.push(sep(side,J,l,h));
  if(l>K)candidates.push(sep(side,l,J,K));
  const bound=candidates.length?candidates.reduce(min):null;capArms.set(key,bound);return bound;
 }
 return cap;
}
// Short radial and full-wave certificates can be chosen per cap output band.
function oldOpticalEdges(){
 const raw=readFileSync(folder('2026-12-09-e68bc6c3-R634-simultaneous-physical-signed-block.mjs'));
 const blob=createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
 if(blob!=='23e7ee88516f4e1acd95faa61594a511e7368a61')throw Error('different prior whole optical edges');
 const src=raw.toString(),part=src.slice(src.indexOf('const X=prod('),src.indexOf('const capSquares='));
 if(!part.includes('function edges(j)'))throw Error('optical edge section');
 return Function('I','U','Z','scale','sq','sqrt','sum','sub','prod','min','div','exp','mul',part+'\nreturn edges;')(
  I,U,Z,scale,sq,sqrt,sum,sub,prod,min,div,exp,mul);
}
function oldWave(p,q){
 return sum(6000,prod(2,'1.000003',sum(min(p[0],q[0]),min(mul(p[1],q[2]),mul(q[1],p[2])))));
}
function capState(side,J,K,cap){
 if(J<20000||K>=750000||K<J)throw Error('finite optical launch band');
 const end=K+180000;
 const base=[0,1,8,256,1024,2048,4096,8192,12288,16384,20480,24576,28672,32768,
   36864,40960,45056,49152,53248,57344,61440,65536,69632,73728,81920,98304,114688,
   ...Array.from({length:87},(_,i)=>(i+1)*1024),131072,163840,196608,229376,262144,327680,393216,524288,655360,J,K+1,end];
 const bins=[...new Set(base.filter(v=>v<=end))].sort((a,b)=>a-b);
 const cost=Array.from({length:bins.length},()=>[null,null]),parents=cost.map(()=>[null,null]);
 cost[0]=[Z,Z];
 for(let b=1;b<bins.length;b++)for(let a=0;a<b;a++){
  const l=bins[a],h=bins[b]-1,arm=cap(side,J,K,l,h);
  if(!arm)continue;
  const p=materialLaunch(side,l,h);
  for(let e=0;e<2;e++){
   if(cost[a][e]===null)continue;
   const v=sum(cost[a][e],prod(arm,p[e]));
   if(!cost[b][e]||v[1]<cost[b][e][1]){cost[b][e]=v;parents[b][e]=a;}
  }
 }
 const cuts=[[],[]];for(let e=0;e<2;e++){let b=bins.length-1;while(b>0){const a=parents[b][e];if(a===null)throw Error('uncovered cap band');cuts[e].unshift(bins[a]);b=a;}}
 const state=cost.at(-1).map(x=>sum(x,'1e-25'));
 return {state,cuts,end,bins};
}
function single(side,J,K,V,T,cap,edges,capStateData,ref){
 const {end,bins}=capStateData,cost=Array(bins.length).fill(null),path=Array(bins.length).fill(null);
 cost[0]=Z;
 for(let b=1;b<bins.length;b++)for(let a=0;a<b;a++){
  if(!cost[a])continue;
  const lo=bins[a],hi=bins[b]-1,arm=cap(side,J,K,lo,hi);if(!arm)continue;
  const wave=scale(prod('.817',oldWave(edges(lo),edges(V))),lo<1024?100:1,Math.max(1,lo));
  const optical=sum(wave,hi>=V&&lo<=T?'1.155':0);
  const material=rayPair(materialLaunch(side,lo,hi),ref),best=min(optical,material);
  const price=sum(cost[a],prod(arm,best));
  if(!cost[b]||price[1]<cost[b][1]){cost[b]=price;path[b]=[a,best===optical?'optical':'material'];}
 }
 const tails=rayPair([I('1e-25'),I('1e-25')],ref);
 const parts=[];let b=bins.length-1;while(b){const [a,k]=path[b];parts.unshift([bins[a],k]);b=a;}
 return {value:sum(cost.at(-1),tails),parts,end};
}
function main(){
 const dst=process.argv[2];if(!dst)throw Error('output directory and both physical inputs required');
 const raw=process.argv[3]==='--use-saved'?JSON.parse(readFileSync(dst+'/two-complete-cap-price-tables.json')):restore(process.argv[3],process.argv[4],dst);
 // For the unbounded cap output use dyads starting at end=K+180000.
 // The two E-normalized launch prices grow at most 2m and 1e5 on [m,2m).
 // 2m*C exp[-.00075(m-K)] times either price is a summable geometric envelope.
 for(const side of [0,1]){
  const q=capData(side),high=legData(side,20000),low=legData(side,16384);
  const c=prod(cbr(qdiv(9,4)),sum(prod(q.MU,high.c,low.c),prod(36000,sq(q.me),high.r,low.r)));
  if(c[1]>=I('1e8')[0]||prod(2,'2e14','2e6',exp(I(-135)))[1]>=I('1e-25')[0])throw Error('unbounded cap output');
 }
 const cap=prices(raw),out=[],oldEdges=oldOpticalEdges();
 const edges=[[48000,54999],[55000,57999],[58000,59999],[60000,63999],[64000,65999],[66000,68499],[68500,74999],[75000,89999]];
 const fields=edges.map(([j,k])=>[0,1].map(i=>{
  const {state,cuts,end,bins}=capState(i,j,k,cap);
  return {j,k,state,cuts,end,bins,reference:materialLaunch(i,j,k,true)};
 }));
 for(const p of fields)for(const q of fields){
  const n=p[1],s=q[0],dg=x=>x.map(String);
  const nh=single(1,n.j,n.k,s.j,s.k,cap,oldEdges,n,s.reference);
  const sh=single(0,s.j,s.k,n.j,n.k,cap,oldEdges,s,n.reference);
  out.push({northChoices:nh.parts,southChoices:sh.parts,northHybrid:dg(nh.value),southHybrid:dg(sh.value),northBand:[n.j,n.k],southBand:[s.j,s.k],
   northSingle:dg(rayPair(n.state,s.reference)),southSingle:dg(rayPair(n.reference,s.state)),
   double:dg(rayPair(n.state,s.state))});
 }
 const result={normalization:'physical Wronskian divided by sqrt(3); both cap graphs and unsheared negative wave',
  caps:raw.single.map(r=>[r.side,r.h,r.totalQ160]),fields:fields.map(p=>p.map(x=>({...x,state:x.state.map(y=>y.map(String)),
   reference:x.reference.map(y=>y.map(String))}))),rectangles:out};
 const body=JSON.stringify(result)+'\n';writeFileSync(dst+'/actual-three-cap-reactions.json',body);
 console.log('R634_THREE_MATERIAL_REACTIONS',sha(body),out.length);
 for(const r of out.filter(x=>x.northBand[0]===x.southBand[0]))console.log('DIAGONAL',r.northBand,[r.northHybrid,r.southHybrid,r.double].map(x=>upper(x.map(BigInt))));
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('R634-material-cap-reactions.mjs'))main();
