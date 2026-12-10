// Directed subdivision of only four archived R607 metric cells.
import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {I,Z,add,sub,mul,neg,sym,abs,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {amplitudeCells} from './2026-12-07-e68bc6c3-R549-projected-finite-part.mjs';
const inputs={
 '2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 '2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs':'295ef390557a4d7339524db82c93c69926b8fbc9',
 '2026-12-07-e68bc6c3-R549-projected-finite-part.mjs':'73f1cbb219d36b6f552184e65b1f90dec0d5b9a9',
 '2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json':'b844742506799542ecd964a445608022326d098d'};
for(const [name,sha] of Object.entries(inputs)){
 const b=readFileSync(new URL(name,import.meta.url));
 const got=createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
 if(got!==sha)throw Error('changed original input '+name);
}
const data=JSON.parse(readFileSync(new URL('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url)));
const get=amplitudeCells(data,4),eta=I('8.449e-13'),rtN=6.230920331077978;
const original=[[2165,5.6748738079667,5.676300400493604],[2175,5.690281007257262,5.691992918289547],
 [2538,5.847903866274373,5.849459129049887],[2547,5.861901231253997,5.863456494029511]];
const as=([a,b])=>[I(a)[0],I(b)[1]],N=64,rows=[],summary=[];
function evaluate(l,r){
 const x=[(rtN-r)*2048-1e-8,(rtN-l)*2048+1e-8];
 if(x[0]<31&&x[1]>2)throw Error('held pulse overlaps selected cell');
 const a=get(l,r),v=[a.u,a.k,a.kp,a.kpp,a.kppp].map((w,i)=>add(as(w),sym(mul(as(a.eta[i]),eta))));
 return {l,r,u:v[0],q:neg(v[1]),qt:neg(v[2]),q2:neg(v[3]),q3:neg(v[4])};
}
for(const [index,l,r] of original){
 const old=evaluate(l,r),mass=[Z,Z,Z,Z],peak=[0n,0n,0n,0n];
 let last=l;
 for(let j=0;j<N;j++){
  const right=j+1===N?r:l+(r-l)*(j+1)/N;
  if(!(last<right&&right<=r))throw Error('disconnected closed subdivision');
  const v=evaluate(last,right),dt=sub(I(right),I(last));
  for(const [k,key] of ['q','qt','q2','q3'].entries()){
   const b=abs(v[key]);mass[k]=add(mass[k],mul(dt,[b,b]));if(b>peak[k])peak[k]=b;
  }
  rows.push({index,part:j,l:last,r:right,on:false,edge:false,...Object.fromEntries(['u','q','qt','q2','q3'].map(k=>[k,toFloat(v[k])]))});
  last=right;
 }
 if(last!==r)throw Error('lost final closed endpoint');
 summary.push({index,l,r,oldQ3:toFloat(old.q3),parts:N,integratedAbsolute:mass.map(toFloat),maximumAbsolute:peak.map(x=>toFloat([0n,x])[1])});
}
const result={inputs,etaRadius:'8.449e-13',subdivisions:N,original,summary,rows};
const body=JSON.stringify(result)+'\n';writeFileSync(process.argv[2],body);
console.log('FOUR_TRUE_METRIC_CELLS',JSON.stringify({sha256:createHash('sha256').update(body).digest('hex'),rows:rows.length,summary}));
