/* Full spectral half-weights transported to the actual R516 labels.
 * All decimals are exact rational certificate inputs.
 * The original physical cap and its impedance are transported together.
 */
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function priceActualLabelHalfWeights(){
 const {I,U,add,sub,mul,div,scale,sq,sqrt,log,exp,neg,toFloat}=A;
 const pack=q=>({q160:q.map(String),decimal:toFloat(q)});
 const c=I('8.959390e-11'),Wmin=I('.631575');
 const tau=scale(neg(log(sub(U,div(scale(c,2),Wmin)))),1,2);
 const er=exp(scale(tau,2)),Js=[8192,16384,65536,262144,1048576];
 const inputs=[
  {side:'south',m:'.81348742',M:'1.52339064',B:'7.414657',
   potential:'2.519494',logDensity:'1.403247',
   oldm:'.81348741',oldM:'1.52339065',oldB:'7.414658',
   cap:['.220850','.174796','.108099','.068073','.042588'],
   rounded:['.336564','.266332','.164685','.103703','.064879']},
  {side:'north',m:'.90493466',M:'1.13516476',B:'.474707',
   potential:'1.295743',logDensity:'.634198',
   oldm:'.90493465',oldM:'1.13516477',oldB:'.474708',
   cap:['.381279','.301267','.188695','.067295','.042383'],
   rounded:['.432827','.341993','.214201','.076391','.048112']}
 ];
 const sides=inputs.map(z=>{
  const ell=mul(div(c,sub(Wmin,scale(c,2))),scale(I(z.logDensity),1,3));
  const m=div(I(z.m),er),M=mul(I(z.M),er);
  const B=add(mul(er,I(z.B)),mul(mul(sq(er),ell),sq(I(z.M))));
  if(m[0]<=I(z.oldm)[1]||M[1]>=I(z.oldM)[0]||B[1]>=I(z.oldB)[0])
   throw Error('old-to-locked curvature coordinate gate: '+z.side);
  const rows=Js.map((J,i)=>{
   const j=I(J),freeDerivative=sqrt(add(U,div(scale(I(z.potential),2,9),sq(j))));
   const derivative=add(mul(I(z.oldM),freeDerivative),div(I(z.oldB),mul(scale(I(z.oldm),2),j)));
   const factor=sqrt(add(div(U,sq(j)),sq(derivative)));
   const bound=mul(factor,I(z.cap[i]));
   if(bound[1]>=I(z.rounded[i])[0])throw Error('rounded table gate');
   return {J,interpolationFactor:pack(factor),completeCapBound:pack(bound),
    strictUpper:z.rounded[i]};
  });
  return {side:z.side,inputs:z,oldCoordinate:{m:pack(m),M:pack(M),B:pack(B)},rows};
 });
 return {version:1,arithmetic:'directed Q160',tau:pack(tau),sides,
  domain:'original R508 L2(a0 dPhi), through Liouville and the exact R516 label half-density',
  target:'Bessel H^{-1/2} to H^{1/2} on the normalized true-label circle',
  complement:'the exact finite-rank difference of rank at most 2J per cap is retained',
  scope:'original cap and transported original impedance; new-parameter cap and diagonal optical impedance remain separate'};
}
