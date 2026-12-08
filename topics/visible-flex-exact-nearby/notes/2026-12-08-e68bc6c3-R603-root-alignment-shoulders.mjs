import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
import {rootSpeedPrices} from './2026-12-08-e68bc6c3-R603-aligned-root-speed-metric-taylor.mjs';
const identities={
 '2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 '2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs':'295ef390557a4d7339524db82c93c69926b8fbc9',
 '2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json':'b844742506799542ecd964a445608022326d098d',
 '2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json':'d593df4b9ce3130ca00fc10c3c2facbc354ae243',
 '2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json':'1b778da80d3646a1760d19a44fb8441da44198bb',
 '2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json':'ff5d8b4b6f7ce820c9cbe075c5f9d8e601a64182',
 '2026-12-08-e68bc6c3-R603-aligned-root-speed-metric-taylor.mjs':'ee5a53282bce993f9568ecd4b5e2f5f5c25e6054'};
for(const [path,sha] of Object.entries(identities)){
 const b=readFileSync(new URL(path,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(path);
}
function rawShoulderMetric(A,factory,data,old){
 const {I,U,add,sub,mul,abs,sym,hull,scale,toFloat}=A;
 const models=[old.eta,0,1].map(eta=>factory(data,{eta,lambda:old.lambdaMetric,order:6}));
 const er=I('1.000014e-7'),width=I('.00015'),result=[];
 for(let side=0;side<2;side++){
  const root=[BigInt(old.roots[side].lowerQ160),BigInt(old.roots[side].upperQ160)],box=add(root,sym(width));
  let total=null;
  for(let j=0n;j<64n;j++){
   const tau=[box[0]+(box[1]-box[0])*j/64n,box[0]+(box[1]-box[0])*(j+1n)/64n+1n];
   const rows=models.map(m=>{const x=sub(tau,m.southJoin),v=m.evaluate(x,U,x);
    if(abs(v.uError)||abs(v.kError))throw Error('flat germ');return v;});
   const du=rows[0].u.map((_,k)=>sub(rows[2].u[k],rows[1].u[k])),
    dk=rows[0].k.map((_,k)=>sub(rows[2].k[k],rows[1].k[k])),
    u=rows[0].u.map((x,k)=>add(x,mul(sym(er),du[k]))),
    k=rows[0].k.map((x,i)=>add(x,mul(sym(er),dk[i])));
   const here={u:u[0],uTau:u[1],uTauTau:scale(u[2],2),gPrime:du[0],gSecond:du[1],
    k:k[0],kTau:k[1],kTauTau:scale(k[2],2),kEta:dk[0],kTauEta:dk[1]};
   total=total?Object.fromEntries(Object.entries(here).map(([n,v])=>[n,hull(total[n],v)])):here;
  }
  result.push({side,q160:Object.fromEntries(Object.entries(total).map(([n,v])=>[n,v.map(String)])),
   decimal:Object.fromEntries(Object.entries(total).map(([n,v])=>[n,toFloat(v)]))});
 }return result;
}
function shoulderPrices(A,roots,base,raw){
 const {I,U,Z,add,sub,mul,div,sq,abs,toFloat,fromFloat}=A;
 const plus=(...a)=>a.reduce(add,Z),times=(...a)=>a.reduce(mul,U),norm=x=>[0n,abs(x)];
 const synthetic=JSON.parse(JSON.stringify(roots)),aux=[];
 for(let side=0;side<2;side++){
  const m=roots.rows[side].q160,q=n=>m[n].map(BigInt),v=n=>raw[side].q160[n].map(BigInt),n=z=>norm(v(z));
  const r1=norm(q('rootEta')),r2=norm(q('rootEtaEta')),eta=I('1e-7'),shift=times(eta,r1),
    kmin=times([q('kappa')[0],q('kappa')[0]],sub(I('.00008'),shift)),
    kmax=n('k'),k1=plus(n('kEta'),times(n('kTau'),r1)),
    k2=plus(times(n('kTauTau'),sq(r1)),times(n('kTau'),r2),times(I(2),n('kTauEta'),r1)),
    l1=plus(I('1.235'),times(n('u'),r1)),
    l2=plus(times(I(2),n('gPrime'),r1),times(n('uTau'),sq(r1)),times(n('u'),r2)),
    u1=plus(n('gPrime'),times(n('uTau'),r1)),
    u2=plus(times(n('uTauTau'),sq(r1)),times(n('uTau'),r2),times(I(2),n('gSecond'),r1)),
    b1=plus(div(k1,times(I(2),kmin)),l1),
    b2=plus(div(k2,times(I(2),kmin)),div(sq(k1),times(I(4),sq(kmin))),
       div(times(k1,l1),kmin),sq(l1),l2),
    slope=div(I('1.875'),I('.00006')),jac=plus(U,times(slope,shift)),
    jac1=times(slope,r1),jac2=times(slope,r2);
  if(sub(U,times(slope,shift))[0]<=I('.99')[1])throw Error('coordinate orientation');
  const updates={kappa:kmax,alignedLogWFirst:l1,alignedLogWSecond:l2,
   alignedUFirst:u1,alignedUSecond:u2,sqrtKappaOverWRelativeFirst:b1,sqrtKappaOverWRelativeSecond:b2};
  for(const [name,val] of Object.entries(updates))synthetic.rows[side].q160[name]=val.map(String);
  aux.push({kmin,kmax,k1,k2,l1,l2,u1,u2,jac,jac1,jac2});
 }
 const result=rootSpeedPrices(A,synthetic,base,{sqrtFactor:'1'});
 return result.map((row,side)=>{
  const q=n=>row.q160[n].map(BigInt),p=aux[side],cm=I(row.tube.minusCLower),
   c0=plus(div(plus(fromFloat(base.sides[side].M),times(I('1e-7'),q('M_eta'))),cm),q('acousticFactor')),
   first=plus(times(p.jac1,c0),times(p.jac,q('speedEta'))),
   second=plus(times(p.jac2,c0),times(I(2),p.jac1,q('speedEta')),times(p.jac,q('speedEtaEta')));
  const values={...p,speed:c0,speedEta:q('speedEta'),speedEtaEta:q('speedEtaEta'),
    transformedSpeedEta:first,transformedSpeedEtaEta:second};
  return {side,referenceDistance:['.00008','.00014'],cutoffSlopeUpper:'31250',
   decimal:Object.fromEntries(Object.entries(values).map(([k,v])=>[k,toFloat(v)])),
   q160:Object.fromEntries(Object.entries(values).map(([k,v])=>[k,v.map(String)]))};
 });
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8')),
 raw=rawShoulderMetric(A,directedR487Metric,
  read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),
  read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json')),
 rows=shoulderPrices(A,read('2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json'),
  read('2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json'),raw);
console.log(JSON.stringify({inputs:identities,scaleBits:160,etaRadius:'1e-7',raw,rows,
 scope:'pure eta on the two .00006 root-alignment shoulders; scalar fixed',
 convention:'q160 intervals enclose positive price expressions, not signed actual derivatives'}));
