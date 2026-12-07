import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {I,U,Z,add,mul,div,exp,log,scale,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {currentConformalModel,currentConformalPrice} from './2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs';
const hsum=(...a)=>a.reduce(add,Z),hpow=(x,n,d)=>exp(scale(log(x),n,d));
export function largerCurrentCapCuts(old,Js=[536870912,1073741824]){
 const J0=268435456,from=q=>q.map(BigInt),rows=[];
 const caps=[{side:'south',par:['.79296','1.56354','20.365','7224.063']},
 {side:'north',par:['.88214','1.16503','9.846','4010.974']}];
 if(old.physicalState!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203')throw Error('base identity');
 for(const c of caps){
  const f=old.form.rows.find(x=>x.side===c.side&&x.J===J0),r=old.radial.rows.find(x=>x.side===c.side&&x.J===J0);
  const a=old.angular.constants.find(x=>x.side===c.side);
  if(!f||!r||!a)throw Error('missing complete cap component');
  const form=hsum(...[f.positiveForm,f.exactMoment,f.angularRemainder].map(x=>from(x.priceQ160)));
  const radial=from(r.priceQ160),models=[];
  for(let d=1;d<=60;d++){const m=currentConformalModel(c.par,(d/2000).toFixed(4));if(m)models.push(m);}
  for(const J of Js){
   if(!Number.isSafeInteger(J)||J<J0)throw Error('cut below base');
   const fac=hpow(div(I(J0),I(J)),1,3),fnew=mul(form,fac),rnew=mul(radial,fac);
   let best=null;for(const m of models){const price=currentConformalPrice(m,J);if(!best||price[1]<best.price[1])best={delta:m.delta,price};}
   const pot=div(from(a.potentialCoefficientQ160),I(J)),gamma=div(from(a.gammaCoefficientQ160),I(J));
   const principal=hsum(best.price,pot,gamma),complete=hsum(fnew,rnew,principal);
   rows.push({side:c.side,J,formUpper:toFloat(fnew)[1],radialUpper:toFloat(rnew)[1],
    principalUpper:toFloat(principal)[1],conformalDelta:best.delta,completeQ160:complete.map(String),completeUpper:toFloat(complete)[1]});
  }
 }
 return {status:'Same true R556 P3/alpha complete cap graphs at larger Fourier cuts, all intermediate cap modes retained',
  baseJ:J0,physicalState:old.physicalState,normalization:old.normalization,
  reused:'The J0 winners are kept. Positive-form/moment/radial terms scale as J^-5/3 and J^-1/3; angular remainder also has J^-1. The full principal is priced at each new J.',
  rows};
}
if(process.argv[1]===fileURLToPath(import.meta.url)){
 const old=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R557-nonlinear-complete-frobenius-receipt.json',import.meta.url),'utf8'));
 console.log(JSON.stringify(largerCurrentCapCuts(old)));
}
