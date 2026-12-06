import {I,U,Z,add,sub,mul,div,sq,sqrt,scale,toFloat,fromFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function ritzGap(ritz,polars) {
 const sum=(...q)=>q.reduce(add),prod=(...q)=>q.reduce(mul),Q=fromFloat,ceil=t=>toFloat(t)[1],floor=t=>toFloat(t)[0],hyp=(...q)=>sqrt(q.map(sq).reduce(add)),safe=I('.000000000001'),perturb=I('.00000004282'),
 h=div(U,I(1449)),d=I('.1005324265'),sm=mul(I('1.780000544'),I('.435415165')),zeta=div(h,I('3.14'));
 const rows=ritz.map(q=>{
  const m=q.m,tang=scale(zeta,3*m),dz=sub(d,sum(prod(I(2),sm,tang),mul(I(20),sq(tang)),mul(I(45),sq(zeta)))),zH=hyp(U,zeta,tang),
   b=I(m===3?'.065167':'.085861'),fac=div(sqrt(mul(b,I('.01348'))),dz),bz=div(add(hyp(...q.completeZeroNodalParameterSourceUpper.map(Q)),mul(zeta,perturb)),dz),tot=[];
  for(let i=0;i<4;i++){
    const zero=Q(q.zeroNodalDerivativeDualUpper[i]),field=sum(Q(q.physicalBulkUpper[i]),Q(q.twoPrincipalEndpointResidualUpper[i]),Q(q.additionalTruePolarUpper[i]),mul(fac,zero),safe),
     scal=hyp(...q.nominalScalarRows.map((v,k)=>add(Q(Math.abs(v[i])),Q(q.scalarRowsError[k][i])))),
     herr=sum(scal,i>=2?mul(bz,zero):Z,safe);
    tot.push(add(hyp(field,herr),safe));
  }
  const gra=Q(Math.max(...q.gramDeviation)),g=sub(I(m===3?'.00295925':'.00167385'),perturb),
   errs=q.sig.map((s,i)=>sum(div(hyp(tot[i],tot[i+2]),sqrt(scale(sub(U,gra),2))),perturb,safe)),
   bands=q.sig.map((s,i)=>[floor(sub(Q(s),errs[i])),ceil(add(Q(s),errs[i]))]);
  if(!(bands[0][0]>0&&bands[0][1]<bands[1][0]&&bands[1][1]<floor(g)))throw Error('unclosed singular intervals');
  const nodeInv=div(U,sub(Q(q.sig[0]),errs[0])),
   F=I(m===3?'.00000000006940697':'.00000000007485998'),f0=prod(zeta,I('.000000007608')),
   x=mul(nodeInv,F),Hrec=add(U,mul(zH,hyp(fac,bz))),
   fullNewton=sum(mul(Hrec,x),div(mul(zH,f0),dz)),
   op=sum(prod(Hrec,nodeInv,add(U,mul(fac,zH))),div(sq(zH),dz));
  return {m,meshWidthUpper:ceil(h),zeroNodalCoercivityLower:floor(dz),zeroNodalToH1:ceil(zH),closureFactor:ceil(fac),leftParameterClosureFactor:ceil(bz),directionalErrors:errs.map(ceil),bands,
    thirdThreshold:floor(g),nodalInverseUpper:ceil(nodeInv),wholeMaterialH1InverseUpper:ceil(op),actualNodalNewtonUpper:ceil(x),actualWholeH1NewtonUpper:ceil(fullNewton)};
 });
 const tails=polars.joint.map((row,i)=>add(Q(row.normalizedWholeAnnularH1DualUpper),I(i?'.0000000000008440183761193832':'.0000000000008558236730916943')));
 return {rows,fullPhysicalWeakBodyAndBothCaps:ceil(hyp(I('.00000000006661697565234176'),tails[0])),highSevenBodyAndCaps:ceil(tails[0]),highFortySixBodyAndCaps:ceil(tails[1])};
}

if(typeof process!=='undefined'&&process.argv[1]?.endsWith('certified-low-material-inverses.mjs')){
 const {readFile}=await import('node:fs/promises');
 const runs=JSON.parse(await readFile(new URL('./2026-12-07-e68bc6c3-R487-low-material-two-observer-receipt.json',import.meta.url),'utf8'));
 console.log(JSON.stringify(ritzGap(runs.ritz.o.RITZ_PHYSICAL_TWO_DIRECTION_RESIDUALS,runs.polar.o.ACTUAL_POLAR_HIGH_FORCING[0]),null,2));
}
