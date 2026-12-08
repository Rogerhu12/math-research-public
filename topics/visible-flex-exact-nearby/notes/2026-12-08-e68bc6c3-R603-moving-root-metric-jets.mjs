import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
const identities={
 '2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs':'7f6bc48900087f2fd2fe174210849a15fe3d9ab9',
 '2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs':'295ef390557a4d7339524db82c93c69926b8fbc9',
 '2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json':'b844742506799542ecd964a445608022326d098d',
 '2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json':'d593df4b9ce3130ca00fc10c3c2facbc354ae243'};
for(const [path,sha] of Object.entries(identities)){
 const b=readFileSync(new URL(path,import.meta.url));
 const got=createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
 if(got!==sha)throw Error('changed physical metric input: '+path);
}
function compute(data,old,A,directedR487Metric){
 const {I,U,Z,add,sub,mul,div,neg,scale,abs,sq,toFloat,sym,hull}=A;
 const models=[old.eta,0,1].map(eta=>directedR487Metric(data,{eta,lambda:old.lambdaMetric,order:8}));
 const eta=I("1.000014e-7"),width=I(".00015"),gmax=I("1.235");
 const norm=a=>[0n,abs(a)];
 const out=old.roots.map((rr,side)=>{
  const t=[BigInt(rr.lowerQ160),BigInt(rr.upperQ160)],box=add(t,sym(width)),eps=side?-1:1;
  function direct(tau){
   const rows=models.map(model=>{const x=sub(tau,model.southJoin),v=model.evaluate(x,U,x);
    if(abs(v.kError)||abs(v.uError))throw Error("nonzero flat-germ error");return v;});
   const b=rows[0],dk=b.k.map((_,i)=>sub(rows[2].k[i],rows[1].k[i])),
     du=b.u.map((_,i)=>sub(rows[2].u[i],rows[1].u[i]));
   return {dk,du,k:b.k.map((v,i)=>add(v,mul(sym(eta),dk[i]))),
       u:b.u.map((v,i)=>add(v,mul(sym(eta),du[i])))};
  }
  function val(tau){
   if(tau[1]-tau[0]<I(".0000048")[0])return direct(tau);
   let result=null;const n=64n;
   for(let j=0n;j<n;j++){
    const x=[tau[0]+(tau[1]-tau[0])*j/n,tau[0]+(tau[1]-tau[0])*(j+1n)/n+1n];
    const v=direct(x);
    result=result?Object.fromEntries(Object.keys(v).map(k=>[k,v[k].map((z,i)=>hull(result[k][i],z))])):v;
   }
   return result;
  }
  const v=val(box),left=val(sub(t,width)).k[0],right=val(add(t,width)).k[0];
  if(scale(left,rr.orientation)[1]>=0n||scale(right,rr.orientation)[0]<=0n)throw Error("root bracket");
  const kp=v.k[1],kpp=scale(v.k[2],2),kppp=scale(v.k[3],6),kpe=v.dk[1],kppe=scale(v.dk[2],2);
  if(scale(kp,rr.orientation)[0]<=0n)throw Error("transverse root");
  const rp=div(neg(v.dk[0]),kp),
    rpp=div(neg(add(scale(mul(kpe,rp),2),mul(kpp,sq(rp)))),kp);
  const shift=mul(norm(rp),eta);
  if(shift[1]>=I(".000001")[0])throw Error("root leaves plateau");
  const aval=scale(kp,-eps),
    ap=scale(add(mul(kpp,rp),kpe),-eps),
    app=scale(add(add(mul(kppp,sq(rp)),mul(kpp,rpp)),scale(mul(kppe,rp),2)),-eps);
  const u0=v.u[0],ut=v.u[1],utt=scale(v.u[2],2);
  const logw1=add(gmax,mul(norm(u0),norm(rp)));
  const logw2=add(add(scale(mul(norm(v.du[0]),norm(rp)),2),mul(norm(ut),norm(sq(rp)))),mul(norm(u0),norm(rpp)));
  const ua1=add(mul(ut,rp),v.du[0]),
    ua2=add(add(mul(utt,sq(rp)),mul(ut,rpp)),scale(mul(v.du[1],rp),2));
  const amin=[aval[0],aval[0]],apn=norm(ap),appn=norm(app);
  const factor1=add(div(apn,scale(amin,2)),logw1);
  const factor2=add(add(div(appn,scale(amin,2)),div(sq(apn),scale(sq(amin),4))),
     add(div(mul(apn,logw1),amin),add(sq(logw1),logw2)));
  const items={root: t,window:box,kappa:aval,rootEta:rp,rootEtaEta:rpp,
     rootMotion:shift,alignedKappaEta:ap,alignedKappaEtaEta:app,
     alignedLogWFirst:norm(logw1),alignedLogWSecond:norm(logw2),
     alignedUFirst:ua1,alignedUSecond:ua2,
     sqrtKappaOverWRelativeFirst:norm(factor1),sqrtKappaOverWRelativeSecond:norm(factor2),
     leftK:left,rightK:right};
  return {side,orientation:eps,decimal:Object.fromEntries(Object.entries(items).map(([k,x])=>[k,toFloat(x)])),
     q160:Object.fromEntries(Object.entries(items).map(([k,x])=>[k,x.map(String)]))};
 });
 return {metricEtaRadius:"1.000014e-7",perturbationAboutR596Eta:"1e-7",
  halfWindow:".00015",plateauHalfWidth:".00008",scaleBits:160,rows:out};
}
const read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
const result=compute(read('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),
 read('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json'),A,directedR487Metric);
console.log(JSON.stringify({inputs:identities,...result}));
