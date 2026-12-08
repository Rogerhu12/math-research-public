import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {capJets} from './2026-12-08-e68bc6c3-R616-composed-real-label-jets.mjs';
function pinned(name,expected){
 const text=readFileSync(new URL(name,import.meta.url),'utf8');
 const actual=createHash('sha1').update('blob '+Buffer.byteLength(text)+'\0').update(text).digest('hex');
 if(actual!==expected)throw Error('kernel checksum '+name);
 return text;
}
const sha=x=>createHash('sha256').update(JSON.stringify(x)).digest('hex');

function part(s,a,b){const i=s.indexOf(a),j=s.indexOf(b,i);if(i<0||j<=i)throw Error('missing section '+a);return s.slice(i,j)}
function once(s,a,b){if(s.split(a).length!==2)throw Error('missing slot '+a);return s.replace(a,b)}
const base=pinned('2026-12-08-e68bc6c3-R616-complete-cap-prices.mjs','34853c7c6fc1eb5c104b147835ecfd64b5083b2c');
const child=pinned('2026-12-08-e68bc6c3-R616-local-spectral-cap-columns.mjs','b80e4f20c4e50264c93b35995b345a1fffb94011');
const cols=pinned('2026-12-08-e68bc6c3-R607-angular-and-radial-columns.mjs','ddbef1cfe0a18b697d12a21c79c7ed07451869cf');
function improvedConformal(A,source,caps,orders){
 const names=['I','U','Z','add','sub','mul','div','sq','sqrt','exp','log','scale','toFloat'];
 let s=source.replace(/^import .*;\n/gm,'').replace(/^export /gm,'');
 const old=" L=sum(div(C,scale(m,12)),div(sq(B),scale(sq(m),8)),scale(add(U,sq(M)),1,12)),\n H=sum(div(C,scale(m,6)),div(sq(B),scale(sq(m),4)),scale(add(U,sq(M)),1,4)),\n ex1=mul(q,mul(L,sq(d))),ex2=scale(mul(L,sq(d)),2);";
 if(s.split(old).length!==2)throw Error('annular conformal shape');
 s=s.replace(old,` mid=scale(d,1,4),lr=log(div(M,m)),mn=(a,b)=>a[1]<=b[1]?a:b,sinc=scale(add(U,sq(M)),1,12),
 L=mn(sum(div(C,scale(m,12)),div(sq(B),scale(sq(m),8)),sinc),mn(add(div(B,mul(scale(m,2),mid)),sinc),div(lr,sq(mid)))),
 H=mn(sum(div(C,scale(m,6)),div(sq(B),scale(sq(m),4)),scale(add(U,sq(M)),1,4)),add(div(B,mul(m,mid)),scale(add(U,sq(M)),1,4))),
 logmax=mn(lr,mul(L,sq(d))),ex1=mul(q,logmax),ex2=scale(logmax,2);`);
 // Below 1e-15 all local minima choose the constants L,H. Keep a geometric remainder from this radius.
 const body=`
 const out=[];
 for(const c of caps){
  const par=[c.m,c.M,c.B,c.C],choices=['.04','.1','.2','.4','.6'];
  const all=choices.map(delta=>{
   const d=I(delta);let outer=d;const models=[];
   for(let i=0;i<42;i++){const mod=currentConformalModel(par,outer);if(!mod)throw Error('local gate');models.push(mod);outer=scale(outer,1,2);}
   return {delta,models};
  });
  for(const J of orders){
   let best=null;
   for(const ch of all){
    const q=pow(I(J),-5,3);let total=mul(ch.models[0].far,q);
    for(const m of ch.models){const a=mul(m.A,m.lo),b=mul(m.t2,mul(pow(m.lo,-2,3),q));total=add(total,[0n,a[1]<b[1]?a[1]:b[1]]);}
    const end=ch.models.at(-1);total=add(total,mul(end.A,end.lo));
    if(!best||total[1]<best[1])best=total;
   }
   out.push({side:c.side,J,Q160:best.map(String),upper:toFloat(best)[1]});
  }
 }
 return out;
 `;
 return Function(...names,'caps','orders',s+body)(...names.map(k=>A[k]),caps,orders);
}
let body=part(base,'const kernels={','const pf=JSON.parse');
body=once(body," const sides=positive.map(s=>({...s,prefix:Object.fromEntries(dist.map(([a,b],i)=>['p'+i,{...s.whole,L:String(two*a/b),cmin:s.models[i].cQ128}]))}));"," const sides=positive.map(s=>({...s,prefix:{...s.prefix,...Object.fromEntries(dist.map(([a,b],i)=>['p'+i,{...s.whole,L:String(two*a/b),cmin:s.models[i].cQ128}]))}}));");
body=once(body," w=once(w,\"const orders=[978,1120,1575,2048,4096,8192,16384,65536,262144,1048576,4194304,16777216]\",\"const orders=[1024,2048,4096,8192,16384,32768,65536,131072,262144,1048576,4194304,16777216]\");"," w=once(w,\"const orders=[978,1120,1575,2048,4096,8192,16384,65536,262144,1048576,4194304,16777216]\",\"const orders=[1024,2048,4096,8192,16384,32768,65536,131072,262144,524288,1048576,2097152,4194304,8388608,16777216].flatMap((n,i,a)=>i+1<a.length?[n,n*5/4,n*3/2,n*7/4]:[n])\");");
const modelLoop='const models=[];for(let d=1;d<=60;d++){const model=currentConformalModel(c.par,(d/2000).toFixed(4));if(model)models.push(model);}';
body=once(body,'const cf=Function(...names,strip(inputs.conformal)',"const prices=improvedConformal(A,inputs.conformal,caps,Js);const cf=Function(...names,strip(inputs.conformal)");
body=once(body,'let principal=body.slice(from,to);',"let principal=body.slice(from,to).replace(modelLoop,'const models=[{delta:0}];');cf.currentConformalPrice=(model,J)=>prices.find(r=>r.side===model.side&&r.J===J).Q160.map(BigInt);principal=principal.replace('models=[{delta:0}]','models=[{delta:0,side:c.side}]');");
const {kernels,assemble}=Function('pinned','improvedConformal','modelLoop',body+'\nreturn {kernels,assemble};')(pinned,improvedConformal,modelLoop);
const adjust=part(child,'function localFractionalKernel','kernels.finiteAnn=localFractionalKernel');
const transforms=Function(adjust+'\nreturn {localFractionalKernel,enrichWindows,localTailColumn,angularTailColumn}')();
const radialBody=once(part(cols,'function relativeJets','const extraFiles=')," const old=c.side==='south'?['1.53483727','16.012093','8447.420631']:['1.14360110','6.790900','5030.869329'];"," const old=c.side==='south'?['1.527263026','8.248126865','2354.760596']:['1.137957557','1.057008376','586.471367'];");
const sharpened=Function(radialBody+'\nreturn sharpenedRadial;')();
const caps=Function(part(cols,'const caps=','// Each absolute')+'\nreturn caps;')();
caps.forEach((c,i)=>[c.m,c.M,c.B,c.C]=capJets[i]);
const json=path=>JSON.parse(readFileSync(path,'utf8')),whole=json(process.argv[2]);
const positive=whole.sides.map(({receipt:r})=>({side:r.side,form:r.form,whole:r.whole,models:r.models}));
const file=readFileSync(process.argv[3],'utf8'),tag='R607_TWO_ACTUAL_SYMBOLS ',line=file.split('\n').find(s=>s.includes(tag));
const roots=line?JSON.parse(line.slice(line.indexOf(tag)+tag.length)):JSON.parse(file);
const prior=json(process.argv[4]),boxes=prior.boxes??prior;
if(sha(positive)!=='c8c0f97545180b18e6c059407785fff370d07c4f9c4b5bae41fc49602ab643d0'||sha(roots)!=='36c2e20d02a1d01e8e8a729234304976bd5a5361561f53af61d60b6d08e12642')throw Error('wrong meridian');
const hash=x=>createHash('sha256').update(JSON.stringify(x)+'\n').digest('hex');
if(hash(boxes)!=='aa21e896c6870e899d484327f452a15f1d7878f0d8aaccda780c3dacbf5cd2c8')throw Error('signed radial boxes');
const prefix=whole.sides.map(({receipt:r})=>r.prefix);
if(sha(prefix)!=='343bbf7689f3a77cfff8bf99b77c0dd4fa2cc2c842673ab62561c57726b9b7c1'&&hash(prefix)!=='343bbf7689f3a77cfff8bf99b77c0dd4fa2cc2c842673ab62561c57726b9b7c1')throw Error('proper prefixes');
positive.forEach((v,i)=>v.prefix=prefix[i]);
kernels.finiteAnn=transforms.localFractionalKernel(kernels.finiteAnn);
transforms.enrichWindows(kernels,boxes);
kernels.finite=transforms.localTailColumn(kernels.finite);
kernels.mixed=transforms.angularTailColumn(kernels.mixed);
const orders=[16384,20480,24576,28672,32768,49152,65536,131072,262144,524288,1048576,2097152,4194304,8388608,16777216,67108864,1073741824,4294967296,68719476736,1099511627776,4398046511104,70368744177664,281474976710656];
const radial=sharpened(A,kernels,caps,orders);
const result=assemble(A,positive,roots,caps,kernels,radial);
console.log(JSON.stringify({orders,radial,...result}));