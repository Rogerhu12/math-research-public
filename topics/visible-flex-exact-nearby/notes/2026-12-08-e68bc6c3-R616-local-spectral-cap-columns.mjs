import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {averagedRadialCells,averagedDerivativeBox} from './2026-12-07-e68bc6c3-R557-averaged-radial-envelope.mjs';
import {caps,sharpenedRadial} from './2026-12-08-e68bc6c3-R607-angular-and-radial-columns.mjs';

function pinned(name,expected){
 const text=readFileSync(new URL(name,import.meta.url),'utf8');
 if(createHash('sha1').update('blob '+Buffer.byteLength(text)+'\0').update(text).digest('hex')!==expected)throw Error('source changed: '+name);
 return text;
}
const check=x=>createHash('sha256').update(JSON.stringify(x)).digest('hex');
pinned('2026-12-07-e68bc6c3-R557-averaged-radial-envelope.mjs','a3f8251873b9f88ce72918bb1849c6a7fe46ddef');
const base=pinned('2026-12-08-e68bc6c3-R616-complete-cap-prices.mjs','34853c7c6fc1eb5c104b147835ecfd64b5083b2c');
const begin=base.indexOf('const kernels={'),end=base.indexOf('const pf=JSON.parse');
if(begin<0||end<=begin)throw Error('R616 kernel manifest');
const {kernels,assemble}=Function('pinned',base.slice(begin,end)+'\nreturn {kernels,assemble};')(pinned);
const jf=n=>JSON.parse(readFileSync(new URL(n,import.meta.url),'utf8'));
const data=jf('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),original=jf('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json');
const w=JSON.parse(readFileSync(process.argv[2],'utf8')),positive=Array.isArray(w)?w:w.sides.map(({receipt:r})=>({side:r.side,form:r.form,whole:r.whole,models:r.models}));
const text=readFileSync(process.argv[3],'utf8'),key='R607_TWO_ACTUAL_SYMBOLS ',line=text.split('\n').find(l=>l.includes(key));
const roots=line?JSON.parse(line.slice(line.indexOf(key)+key.length)):JSON.parse(text);
if(check(roots)!=='36c2e20d02a1d01e8e8a729234304976bd5a5361561f53af61d60b6d08e12642'||check(positive)!=='c8c0f97545180b18e6c059407785fff370d07c4f9c4b5bae41fc49602ab643d0')throw Error('different physical state');
const model=averagedRadialCells(data,original,{roots},{side:1,end:'.012',cells:512,subcells:16});
const boxes=[];for(let l=768;l<1792;l+=16)boxes.push(averagedDerivativeBox(model,l,l+16));
if(model.count!==8240||boxes.some(b=>b.remainder[0]<=1.01151782558))throw Error('signed positive block');
const boxDigest=createHash('sha256').update(JSON.stringify(boxes)+'\n').digest('hex');
if(boxDigest!=='aa21e896c6870e899d484327f452a15f1d7878f0d8aaccda780c3dacbf5cd2c8')throw Error('R607 signed box receipt');
function localFractionalKernel(src){
 function once(a,b){if(src.split(a).length!==2)throw Error("missing exact finite interface "+a);src=src.replace(a,b);}
 once('const gridSet=new Set','const exponents=[2,3,4,5,6,7,8,9,10,11,12];\n const gridSet=new Set');
 once('m:Array(N+1).fill(Z),frac:Z','m:Array(N+1).fill(Z),frac:Z,loc:exponents.map(()=>Z)');
 once('lower=l<2?Z:scale(pw(I(l),2,3),2)',"lower=l<2?Z:lo(pw(div(sub(scale(sq(I(l)),9),v),sq(I(c.qmax))),1,3))");
 once('seg.frac=mx(seg.frac,mul(R,pw(add(U,t),1,3)));',`seg.frac=mx(seg.frac,mul(R,pw(add(U,t),1,3)));
  const root=pw(add(U,d),1,12);let pot=sq(root);for(let k=0;k<exponents.length;k++){seg.loc[k]=mx(seg.loc[k],mul(R,pot));pot=mul(pot,root);}`);
 once('let m=Array(N+1).fill(Z),frac=Z','let m=Array(N+1).fill(Z),frac=Z,loc=exponents.map(()=>Z)');
 once('frac=mx(frac,segments[b].frac);','frac=mx(frac,segments[b].frac);loc=loc.map((x,i)=>mx(x,segments[b].loc[i]));');
 once('ds:Array.from({length:N+1},(_,n)=>dn(n,0)),frac','ds:Array.from({length:N+1},(_,n)=>dn(n,0)),frac,loc:loc.slice()');
 once('  const dp=Array(edges.length)',`  const mm=I(c.m),MM=I(c.M),T0=pw(MM,1,3),T1=pw(MM,4,3),aa=div(scale(I(c.B),5,6),pw(mm,2,3));
  const cors=edges.map(l=>{const Klo=sqrt(add(U,sq(I(l)))),E=add(T1,div(aa,Klo)),st=pw(div(E,mul(j,T0)),1,6),base=mul(pw(j,1,3),sq(T0));let t=mul(base,sq(st));return exponents.map(()=>{const old=t;t=mul(t,st);return old})});
  const dp=Array(edges.length)`);
 once('const sum=add(dp[pair.a],best);',`for(let ix=0;ix<exponents.length;ix++){const x=mul(pair.loc[ix],cors[pair.a][ix]);if(x[1]<best[1]){best=x;method='interp'+exponents[ix]+'/12';}}
   const sum=add(dp[pair.a],best);`);
 // Keep the proved scaled infinite-tail oracle at 2 K^(2/3).
 once('high=mul(sq(f),mul(mul(beta2,t),pw(add(U,div(add(U,scale(v,1,9)),sq(I(K)))),1,3)))',`high=mul(cors[b][2],mul(t,pw(add(U,div(add(U,scale(v,2,9)),sq(I(K)))),1,3)))`);
 once('method:q.method});b=q.a','method:q.method,upper:toFloat(q.priceQ160.map(BigInt))[1]});b=q.a');
 return src;
}
function enrichWindows(files,boxes){
 const patch=(s,a,b)=>{if(s.split(a).length!==2)throw Error('signed windows interface');return s.replace(a,b)};
 files.finiteAnn=patch(files.finiteAnn,'const gridSet=new Set','for(const e of [6144,9216,10240,11264,12800,13312,13824,14336,14848,15360,15872,17408,18432,19456,21504,22528,23552,26624,30720,34816,38912,45056,53248,61440])if(!edges.includes(e))edges.push(e);edges.sort((a,b)=>a-b);\n const gridSet=new Set');
 const early=files.lowMixed.indexOf('const wider=['),end=files.lowMixed.indexOf('const sharp=pars.map',early);
 let src=files.lowMixed.slice(early,end);
 const t=' return best;\n};';
 src=patch(src,t," if(c.side==='north'&&lam[0]>=I("+boxes[0].lambda[0]+")[1]&&lam[0]<I(1792)[1]){const intervals="+JSON.stringify(boxes.map(q=>[q.lambda[1],q.boundQ160[1]]))+";let u=I('1.613457084')[1];for(const [r,k] of intervals){const b=BigInt(k);if(I(r)[1]>=lam[0]&&b>u)u=b}if(!best||u<best[1])best=[u,u];}\n"+t);
 files.lowMixed=files.lowMixed.slice(0,early)+src+files.lowMixed.slice(end);
 return files;
}
function localTailColumn(x){
 const once=(a,b)=>{if(x.split(a).length!==2)throw Error('fractional high column '+a);x=x.replace(a,b)};
 once('radHigh2=mul(sq(f),mul(hiFactor,bestOf(rawCoeffs))),',`k0=sqrt(add(U,sq(k))),L0=power(M,1,3),d0=add(l1,div(a,k0)),rho=mul(power(L0,2,3),power(d0,1,3)),jl=power(j,-1,3),
     hiGeom=power(add(U,div(add(U,scale(v,2,9)),sq(k))),1,3),
     radHigh2=minI(mul(sq(f),mul(hiFactor,bestOf(rawCoeffs))),mul(jl,mul(sq(rho),mul(hiGeom,bestOf(rawCoeffs))))),`);
 once('momentHigh=mul(sq(f),mul(mul(hiFactor,bestOf(deltaCoeffs)),mult)),',`rm=mul(power(mul(L0,M0),2,3),power(add(mul(l1,M0),div(add(mul(a,M0),mul(l1,M1)),k0)),1,3)),
     momentHigh=minI(mul(sq(f),mul(mul(hiFactor,bestOf(deltaCoeffs)),mult)),mul(jl,mul(mul(rho,rm),mul(hiGeom,bestOf(deltaCoeffs))))),`);
 return x;
}
function angularTailColumn(x){
 const from='  const fH=mul(pow(H,-1,6),I(c.L)),fL=mul(pow(L,-1,6),I(c.L));';
 if(!x.includes(from))throw Error('mixed high column');
 x=x.replace(from,'');
 const k='   const k=I(K),sm=';
 if(!x.includes(k))throw Error('mixed high multiplier');
 return x.replace(k,`   const k=I(K),k0=sqrt(add(U,sq(k))),rho=mul(pow(pow(M,1,3),2,3),pow(add(l1,div(a,k0)),1,3)),
    fH=mul(pow(H,-1,6),rho),fL=mul(pow(L,-1,6),rho),sm=`);
}
kernels.finiteAnn=localFractionalKernel(kernels.finiteAnn);enrichWindows(kernels,boxes);
kernels.finite=localTailColumn(kernels.finite);kernels.mixed=angularTailColumn(kernels.mixed);
const orders=[16384,20480,24576,28672,32768,49152,65536,131072,262144,524288,1048576,2097152,4194304,8388608,16777216,67108864,2**30,2**32,2**36,2**40,2**42,2**46,2**48];
const radial=sharpenedRadial(A,kernels,caps,orders);
const result=assemble(A,positive,roots,caps,kernels,radial);
console.log(JSON.stringify({boxDigest,count:model.count,primitive:model.primitive.map(String),boxes,radial,...result}));
