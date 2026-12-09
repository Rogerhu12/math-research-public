// A simultaneous raw physical diagonal preconditioner for the R607 shooting matrix.
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {capRectangle} from './2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.mjs';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';

function pinned(name,sha){
 const bytes=readFileSync(new URL('./'+name,import.meta.url));
 if(createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')!==sha)
  throw Error('changed dependency: '+name);
 return bytes.toString();
}
const full=pinned('2026-12-09-e68bc6c3-R617-whole-physical-cap-graphs-in-the-finite-matrix.mjs','99a49203f6ebc9a0bc460a2394529041ace85dcc');
const core=full.slice(full.indexOf('function piece('),full.indexOf('const inputs='));
if(!core.startsWith('function piece(')||!core.includes('function rectangle('))throw Error('cap implementation');
const shared=Function('A160','capRectangle','pinned',core+
 "return {original,body,rectangle};")(A,capRectangle,pinned);
const {original,body,rectangle}=shared;
const at=body.indexOf(' const frac=starts.map');
if(at<0)throw Error('raw table boundary');
const base=Function('ALG','m','rectangle','step','save',original.names+original.bounds+
 body.slice(0,at)+'return c;} return evaluate;')(A,original.middle,rectangle,1024,()=>{})(
 75000,10500,[28,34],[850,135,65],48,A.I('1.079e13'));

const {I,U,Z,ONE,fd,rat,add,sub,mul,div,scale,sq,sqrt,exp,toFloat}=A;
const sum=(...v)=>v.map(I).reduce(add),prod=(...v)=>v.map(I).reduce(mul);
const min=(x,y)=>x[1]<y[1]?x:y, max=(x,y)=>x[1]>y[1]?x:y;
const gates={};
function lt(name,x,y){if(I(x)[1]>=I(y)[0])throw Error(name);gates[name]=toFloat(I(x))[1];}
function gt(name,x,y){if(I(x)[0]<=I(y)[1])throw Error(name);gates[name]=toFloat(I(x))[0];}

// Absolute source-to-value, value and retarded-history edges; each bound
// is also valid on every subset of the stated exterior angular orders.
const X=prod('1.21582','1.21582',2150), Y=prod('1.21582',8827);
const ys=prod('1.21582',1902), yn=sub(Y,ys);
const pair=sum(sq(ys),prod('.658',ys,yn),prod('.104',sq(yn)));
const wholeEdges=[scale(sq(X),1,2),X,scale(prod('96.086',sq(Y)),1,2)];
const cachedEdges=new Map([[0,wholeEdges]]);
const options={
 46080:[1000,1750],47104:[1000,1750],48128:[1500,1750,2000],49152:[1750,2000],
 50176:[2000,3000],51200:[2000,2750,3000],52224:[2750,3000],53248:[3000,4000],
 54272:[3000,4000],55296:[4000],56320:[4000,5000],57344:[5000],58368:[5000,6000],
 59392:[5000,6000],60416:[],61440:[7000],62464:[7000],63488:[7000,8000],
 64512:[7000,8000],65536:[8000,9000],68500:[9000,9500,10000],75000:[12250]
};
function edges(j){
 if(cachedEdges.has(j))return cachedEdges.get(j);
 const leakCache=new Map();
 function leak(n){
  if(!leakCache.has(n)){
   const price=(p,low)=>{
    const e=exp(scale(sub(prod(low,n),prod('.00042',j)),1,8));
    let b=I(p);for(let i=0;i<8;i++)b=mul(b,e);return b;
   };
   const saved=mul(price('1.079e13','.00084'),sqrt(min(U,prod('.00168',n))));
   const wide=price('1.6e11','.00090');
   const small=mul(price('1.15e9','.00084'),sqrt(I(2*n-1)));
   leakCache.set(n,min(saved,min(wide,small)));
  }
  return leakCache.get(n);
 }
 const gain=n=>min(I('19.349'),sum('6.922',div(I(54000),I(n))));
 let out=wholeEdges;
 const candidates=[Math.max(1,Math.floor(j/10)),...(options[j]??(j>=35000&&j<=45056?[1000]:[]))];
 for(const k of candidates){
  const bins=[1,4,16,64,256,1024,2048].filter(n=>n<k);
  for(let n=3072;n<k;n+=1024)bins.push(n);
  bins.push(k);let x=leak(1),y=prod('96.086',x);
  for(let i=1;i<bins.length;i++){
   const n=bins[i-1],l=leak(bins[i]);
   x=sum(x,scale(l,1,3*n));
   y=sum(y,prod(l,min(I('96.086'),scale(gain(n),1,n))));
  }
  const v=[sum(scale(sq(X),1,6*k),prod(X,x)),sum(scale(X,1,3*k),x),
   sum(prod(Y,y),scale(prod(gain(k),pair),1,2*k))];
  out=out.map((a,i)=>min(a,v[i]));
 }
 cachedEdges.set(j,out);return out;
}
const capSquares=[
 [16384,'64.514','439.771'],[20480,'49.444','290.946'],[24576,'39.311','184.406'],
 [28672,'32.821','144.522'],[32768,'28.287','91.551'],[49152,'17.780','32.569'],
 [65536,'12.930','23.235'],[131072,'6.257','12.318'],[262144,'3.273','6.868']
];
function realCap(side,cut){
 const row=capSquares.filter(r=>r[0]<=cut).at(-1);
 return row===undefined?null:I(row[side+1]);
}
function cap(side,J,m,M){
 const real=realCap(side,Math.min(J,m));
 if(M===null)return real;
 const hol=rectangle(side,J,m,M);
 return real?min(real,hol):hol;
}
const cuts=[68500,75000,2**19,2**28,2**34,2**48], threshold=[6300,850,425,100,45];
const commonTail=[[45056,49152,61440],[49152,49152,53248],[61440,57344,65536]];
function remainder(J,K,tail){
 const e=edges(J),f=edges(K),rep=original.middle.repeat;
 const wave=(p,q)=>sum(6000,scale(rep(p,q),3));
 const rows=[];
 for(let m=0;m<=tail;m+=1024){
  const M=m===tail?null:m+1023,d=Math.max(1,m),t=m<1024?100:1;
  rows.push({d,t,e:edges(m),north:cap(1,J,m,M),south:cap(0,K,m,M)});
 }
 let n=Z,s=Z,free=Z,both=Z;
 for(const a of rows){
  n=sum(n,scale(prod(a.north,wave(a.e,f)),a.t,a.d));
  s=sum(s,scale(prod(a.south,wave(e,a.e)),a.t,a.d));
  free=sum(free,scale(prod(a.north,a.south),a.t*a.t,a.d));
  for(const b of rows)both=sum(both,scale(prod(a.north,b.south,wave(a.e,b.e)),a.t*b.t,a.d*b.d));
 }
 const lead=prod('1.155',sum(realCap(0,Math.min(J,K)),realCap(1,Math.min(J,K))));
 return sum(rep(e,f),lead,prod('.817',sum(n,s)),free,both);
}
const nearFirst=sum(prod(rat(2n,3n),'1.000003',X),'4.46');
lt('one entire first insertion with its removed mean',nearFirst,2126);
const eps=I('1e-8');
const prices=cuts.slice(0,5).map((_,i)=>cuts.slice(0,5).map((__,j)=>{
 if(i<3&&j<3)return remainder(cuts[i],cuts[j],commonTail[i][j]);
 const hi=Math.max(i,j),lo=Math.min(i,j);
 if(hi!==lo&&cuts[lo+1]<=cuts[hi]/64)return eps;
 const a=i<3?0:i-2,b=j<3?0:j-2;
 return sum(base[a][b],'34.2');
}));
const piLo=I('3.141592'),weights=threshold.map((v,i)=>{
 const j=cuts[i],arg=scale(piLo,v,j);
 const low=sub(scale(sub(arg,scale(prod(arg,arg,arg),1,6)),2*j),eps);
 return div(U,sqrt(low));
});
lt('surd phase cubic error throughout',div(prod(2,'2.23','2.23','2.23'),I(3*68500**2)),eps);
const far=2n**48n,K=150000000n;
const sep=div(U,sum(prod(6,sqrt(I(3)),K),'846.5'));
const dstar=sub(scale(sub(prod(far-K,sub(sep,div(I('65.708'),I(far)))),I('.708')),4),eps);
gt('reachable shifted principal modulus',dstar,835**2);
const eFar=[...weights.slice(0,4).map(w=>mul(w,eps)),
 sum(prod(weights[4],base[3][2]),div(I('34.2'),sqrt(dstar)),eps)];
const farE=[...weights.slice(0,4).map(w=>mul(w,eps)),
 sum(prod(weights[4],base[2][3]),div(I('34.2'),sqrt(dstar)),eps)];
// After multiplying by the sign of the actual free-plus-mean real diagonal.
const form=weights.map((wi,i)=>weights.map((wj,j)=>sub(i===j?U:Z,
 prod(wi,wj,sum(max(prices[i][j],prices[j][i]),i===j&&i<3?2126:0)))));
for(let i=0;i<5;i++)form[i].push(scale(sum(eFar[i],farE[i]),-1,2));
form.push([...form.map(r=>r[5]),sub(I('.57145549'),sum(base[3][3],eps))]);
function positive(matrix,name){
 const m=matrix.map(r=>r.slice());
 for(let i=0;i<m.length;i++){
  gt(name+' pivot '+i,m[i][i],0);
  for(let j=i+1;j<m.length;j++){
   const f=div(m[j][i],m[i][i]);
   for(let k=i+1;k<m.length;k++)m[j][k]=sub(m[j][k],mul(f,m[i][k]));
  }
 }
}
function shifted(q){return form.map((row,i)=>row.map((x,j)=>i===j?sub(x,q[i]):x));}
const dtest=[...weights.map(sq),U];
positive(shifted(dtest.map(x=>prod('.070',x))),'weak');
positive(shifted(dtest.map(()=>I('.005'))),'normalized');
const weak=div(U,I('.070')),old=I('51.091534');
const graph=sum(max(weak,old),prod(rat(1n,1n<<36n),old,weak));
lt('enlarged weak inverse',weak,'14.286');
lt('enlarged product graph inverse',graph,'51.091535');
lt('enlarged single shifted norm',scale(graph,16),'817.465');
const minDelta=div(U,sq(weights[4]));
gt('minimum ordinary principal modulus',minDelta,282);
gt('old finite physical block sign',prod('.005',minDelta),'1.41');
function indices(start,ends,ts){
 const out=Array.from({length:start},(_,i)=>i), counts=[];
 for(let i=0;i<ts.length;i++){
  let n=0,lo=BigInt(ends[i]),hi=BigInt(ends[i+1]),b=1n;while(b<=lo)b*=2n;
  while(lo<hi){
   const next=b<hi?b:hi;
   original.middle.enumerateDyadic(lo,next,ts[i],j=>{out.push(Number(j));n++;});lo=next;b*=2n;
  }
  counts.push(n);
 }
 out.sort((a,b)=>a-b);
 if(out.some((x,i)=>!Number.isSafeInteger(x)||(i&&x<=out[i-1])))throw Error('sieve order');
 return {out,counts};
}
const newList=indices(cuts[0],cuts,threshold);
const oldList=indices(75000,[75000,2**28,2**34,2**48],[850,135,65]);
const keep=new Set(newList.out),before=new Set(oldList.out);
if(newList.out.some(j=>!before.has(j)))throw Error('inclusion');
const removed=oldList.out.filter(j=>!keep.has(j));
if(newList.out.length!==79936||removed.length!==11377)throw Error('physical block cardinalities');
const alpha=div(sum(-1114,scale(sqrt(I(3)),3)),I(1693));
function diagonalSign(j){
 const t=sum(prod(j,alpha),rat(1n,2n)), lo=fd(t[0],ONE), hi=fd(t[1],ONE);
 if(lo!==hi)throw Error('unresolved free sign '+j);
 return (lo%2n===0n)?1:-1;
}
const signs=removed.map(diagonalSign);
const positiveCount=signs.filter(x=>x>0).length;
const negativeCount=signs.length-positiveCount;
if(positiveCount!==5693||negativeCount!==5684)throw Error('signed populations');
const jFar=2n**28n;
gt('least distant raw off-cone exponent',prod(jFar,sub(I('.000060'),scale(I('.000795'),1,64))),10000);
const prefactor=div(prod(256,'1.408e39',2n**49n,sq(I(2n**49n)),2n**25n),I(170001));
lt('all far prefactors at the fixed lower threshold',prefactor,1n<<380n);
lt('all distant raw arms',rat(1n,1n<<620n),eps);
const tail=div(exp(I('-110')),sub(U,exp(I('-.00042'))));
lt('individual analytic symbol tail coefficient',prod('8e12',tail),eps);
const originalEll=2n**48n;
lt('original arithmetic exceptional lower perturbation',div(prod(2,'2.23','2.23','2.23'),prod(3,originalEll,originalEll)),eps);

if(process.argv[2]==='--emit-retained'){
 for(const j of newList.out)process.stdout.write(j+'\n');
}else if(process.argv[2]==='--emit-eliminated'){
 for(let i=0;i<removed.length;i++)process.stdout.write(removed[i]+' '+(signs[i]>0?'+':'-')+'\n');
}else{
 console.log('R634_RAW_SCHUR '+JSON.stringify({
  gates,counts:newList.counts,positive:positiveCount,negative:negativeCount,
  originalDimension:91316,remainingDimension:79939,eliminated:removed.length,
  upperRectangles:prices.map(r=>r.map(x=>toFloat(x)[1]))
 }));
}
