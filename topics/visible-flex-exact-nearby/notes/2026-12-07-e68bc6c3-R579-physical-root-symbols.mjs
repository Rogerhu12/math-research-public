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
const toI=([a,b])=>[as(a)[0],as(b)[1]];
function additions(row,radius,slope){
 const [v,p,a,X,M,C]=row.map(decimal),w=toI(radius),u=I(slope);
 const qp=zero,qa=zero,qh=zero,angularDegree=72n;
 const P=mul(w,add(p,qp)),E=mul(w,add(a,qa));
 const S=add(mul(sq(w),add(X,qh)),mul(u,P)),H=add(mul(sq(w),add(C,qh)),mul(u,P)),L=add(mul(sq(w),add(M,qh)),mul(u,E));
 return (key,k)=>{
   if(key==='q')return S[1]*angularDegree**BigInt(k);
   if(key==='p')return k===0?P[1]:L[1]*angularDegree**BigInt(k-1);
   if(key==='v')return k===0?v[1]:k===1?E[1]:H[1]*angularDegree**BigInt(k-2);
   throw Error(key);
 };
}

export function evaluateNonlinearTurningCoefficients(data,base,closed,rootHalf=1024,liouvilleHalf=2048,physical={}){
  const currentEta=physical.eta,currentJets=physical.jets;
  const roots=projectedMovingRoots(data,base,{eta:currentEta,jets:currentJets});
  const ptab=cosineTable(rootHalf),ltab=cosineTable(liouvilleHalf);
  const sides=roots.map((r,s)=>{
    const v=closed[s],bracket=r.intervalQ160.map(BigInt);
    if((as(v.span[0])[1]<<32n)>bracket[0]||(as(v.span[1])[0]<<32n)<bracket[1])throw Error('true root escaped the scalar slice');
    const coeff=Object.fromEntries(['v','p','q'].map(k=>[k,v[k].map(z=>[toI(z)])]));
    const g={w:toI(r.radius),u:toI(r.rootUTaylor[0])},q=toI(r.meanQ);
    const pad=[r.radius[0]*.99999999,r.radius[1]*1.00000001],bound=additions(currentJets[s],pad,s?'.391':'.046');
    const out={a:Array(5),d:Array(5),mean:Array(5),difference:Array(5)};
    closeRoot(coeff,g,q,s,out,rootHalf,ptab,bound);
    const liou=priceCircle(coeff,g,q,liouvilleHalf,ltab,bound);
    return {side:s,interval:r.interval,intervalQ160:r.intervalQ160,radius:r.radius,q0:r.meanQ,scalarPanel:v.panel,
      principalQ128:Object.fromEntries(Object.entries(out).map(([k,ys])=>[k,ys.map(q=>q.map(String))])),
      liouvilleQ128:Object.fromEntries(Object.entries(liou).map(([k,x])=>[k,String(x)]))};
  });
  return {baseState:base.stateSha256,eta:currentEta,jets:currentJets,rootHalf,liouvilleHalf,roots:sides};
}
const read=n=>JSON.parse(readFileSync(new URL(n,import.meta.url),'utf8'));
const metric=read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json');
const base=read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json');
const slices=JSON.parse(readFileSync(process.argv[2],'utf8'));
const cases=[
 ['unshelled','1.56e-12',['2.185e-10','6.070e-9','9.359e-10','9.709e-7','2.388e-7','4.896e-8']],
 ['moderate','6.88e-12',['9.010e-10','2.393e-8','3.862e-9','3.660e-6','9.266e-7','2.020e-7']]];
cases.push(['locked','2.82e-12',
 ['3.266e-10','8.029e-9','1.400e-9','1.37955e-6','3.4063e-7','7.3185e-8'],
 ['3.266e-10','4.557e-9','8.8970e-10','2.84563e-7','1.23115e-7','3.0521e-8']]);
for(const [scope,eta,south,north] of cases){
 if(process.argv[3]&&scope!==process.argv[3])continue;
 const result=evaluateNonlinearTurningCoefficients(metric,base,slices,1024,2048,{eta,jets:[south,north??south]});
 console.log('P24_TWO_TURN_SYMBOL '+scope+' '+JSON.stringify(result.roots));
}
