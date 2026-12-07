import {readFileSync,writeFileSync} from 'node:fs';
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
import {cosineTable} from './2026-12-06-e68bc6c3-R498-turning-liouville-potential.mjs';
import {closeRoot} from './2026-12-07-e68bc6c3-R546-current-principal-cap.mjs';
import {priceCircle} from './2026-12-07-e68bc6c3-R546-current-turning-liouville.mjs';
import {projectedMovingRoots} from './2026-12-07-e68bc6c3-R549-projected-moving-roots.mjs';
const {I,as,add,sub,mul,sq,one,zero,upper,lower,hull}=pairedFieldPrimitives();
function decimal(x){
 const [stem,e='0']=String(x).split('e'), [whole,fraction='']=stem.split('.');
 const digits=whole+fraction, position=whole.length+Number(e);
 if(position<=0)return I('0.'+'0'.repeat(-position)+digits);
 if(position>=digits.length)return I(digits+'0'.repeat(position-digits.length));
 return I(digits.slice(0,position)+'.'+digits.slice(position));
}
const jets=[['1.338835e-8','1.314385e-7','2.146525e-8','4.693967e-6','7.897903e-7','1.656483e-7'],
 ['1.338835e-8','9.276409e-8','1.364750e-8','1.587656e-6','3.571917e-7','8.672370e-8']];
const eta='1.335e-10',toI=([a,b])=>[as(a)[0],as(b)[1]];
function additions(row,radius,slope){
 const [v,p,a,X,M,C]=row.map(decimal),w=toI(radius),u=I(slope);
 const qp=decimal('2.047814e-11'),qa=decimal('2.436718e-12'),qh=decimal('1.006e-9');
 const P=mul(w,add(p,qp)),E=mul(w,add(a,qa));
 const S=add(mul(sq(w),add(X,qh)),mul(u,P)),H=add(mul(sq(w),add(C,qh)),mul(u,P)),L=add(mul(sq(w),add(M,qh)),mul(u,E));
 return (key,k)=>{
   if(key==='q')return S[1]*9n**BigInt(k);
   if(key==='p')return k===0?P[1]:L[1]*9n**BigInt(k-1);
   if(key==='v')return k===0?add(v,decimal('2.849424e-12'))[1]:k===1?E[1]:H[1]*9n**BigInt(k-2);
   throw Error(key);
 };
}

export function evaluateNonlinearTurningCoefficients(data,base,closed,rootHalf=1024,liouvilleHalf=2048){
  const roots=projectedMovingRoots(data,base,{eta,jets});
  const ptab=cosineTable(rootHalf),ltab=cosineTable(liouvilleHalf);
  const sides=roots.map((r,s)=>{
    const v=closed[s],bracket=r.intervalQ160.map(BigInt);
    if((as(v.span[0])[1]<<32n)>bracket[0]||(as(v.span[1])[0]<<32n)<bracket[1])throw Error('true root escaped the scalar slice');
    const coeff=Object.fromEntries(['v','p','q'].map(k=>[k,v[k].map(z=>[toI(z)])]));
    const g={w:toI(r.radius),u:toI(r.rootUTaylor[0])},q=toI(r.meanQ);
    const pad=[r.radius[0]*.99999999,r.radius[1]*1.00000001],bound=additions(jets[s],pad,s?'.391':'.046');
    const out={a:Array(5),d:Array(5),mean:Array(5),difference:Array(5)};
    closeRoot(coeff,g,q,s,out,rootHalf,ptab,bound);
    const liou=priceCircle(coeff,g,q,liouvilleHalf,ltab,bound);
    return {side:s,interval:r.interval,intervalQ160:r.intervalQ160,radius:r.radius,q0:r.meanQ,scalarPanel:v.panel,
      principalQ128:Object.fromEntries(Object.entries(out).map(([k,ys])=>[k,ys.map(q=>q.map(String))])),
      liouvilleQ128:Object.fromEntries(Object.entries(liou).map(([k,x])=>[k,String(x)]))};
  });
  return {baseState:base.stateSha256,eta,jets,rootHalf,liouvilleHalf,roots:sides};
}
if(process.argv[1]?.endsWith('R556-current-two-turns.mjs')){
 const read=path=>JSON.parse(readFileSync(new URL(path,import.meta.url)));
 const data=read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json');
 const base=read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json');
 const result=evaluateNonlinearTurningCoefficients(data,base,JSON.parse(readFileSync(process.argv[2])));
 writeFileSync(process.argv[3],JSON.stringify(result,null,2)+'\n');
}
