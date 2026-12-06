import {I,U,Z,abs,add,sub,mul,div,sq,scale,fromFloat,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const mag=x=>[abs(x),abs(x)],lower=x=>toFloat(x)[0],upper=x=>toFloat(x)[1];

export function truePhysicalConstantDerivatives(record, real = null) {
  if(record.run!=='47694706878'||!record.complete||record.transport.materialCells!==7185||
    record.stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203')
    throw Error('whole original physical material comparison required');
  const t=record.transport,q=record.phase, a=fromFloat(q.finalPhysicalC), ca=mag(a);
  const dev=q.physicalOutputLabel.reduce((sum,x,j)=>add(sum,scale(mag(fromFloat(x)),3*(j+1))),Z);
  const hmin=sub(U,dev),hmax=add(U,dev),e=fromFloat(q.realE0);
  const meanLoss=add(div(e,mul(ca,hmin)),I('1e-14'));
  const mean=sub(fromFloat(-q.cDerivativeMeanRemoved),meanLoss);
  const osc=div(sub(fromFloat(q.realNonconstantE1),mul(dev,mean)),hmax);
  const zmin=sub(mean,osc),g=mul(hmin,zmin);
  if(zmin[0]<=0n)throw Error('finite tangent sign');
  const e0=fromFloat(q.baseResidual),e1=fromFloat(q.linearParameterResidual),e2=fromFloat(q.quadraticParameterResidual);
  const material=radius=>add(e0,add(mul(radius,e1),mul(sq(radius),mul(add(U,sub(radius,I('1e-8'))),e2))));
  const fixedHalf=I('3.9119440e-8'), absolute=add(ca,fixedHalf);
  const faceFee=add(e,mul(hmax,material(absolute)));
  const signedMargin=sub(mul(fixedHalf,g),faceFee);
  if(signedMargin[0]<=0n)throw Error('the two independent circle enclosures do not have strict opposite signs');
  const sharp=add(ca,div(faceFee,g));

  const r=I('.000033'),R=add(r,I('1e-7')),b=I(t.radius),m=fromFloat(t.realDerivativeLower),
    M=fromFloat(t.derivativeUpper),z=fromFloat(t.physicalConstant.value),E=material(R);
  const gap=sub(mul(m,b),add(scale(mul(R,z),2),E)),bIn=scale(div(gap,M),999,1000);
  if(bIn[0]<=0n)throw Error('no common parameter and material complex neighborhood');
  const d1=div(E,r),d2=scale(div(d1,r),2),d3=scale(div(d2,r),3);
  let secondReal;
  if(real){
    if(!real.complete||real.run!=='47688920586'||real.stateSha256!==record.stateSha256||real.timesSha256!==record.timesSha256||real.result.cells!==14359)
      throw Error('different or incomplete independent whole real comparison');
    const realSlope=sub(fromFloat(real.result.lowerLabelDerivative),I('2e-14'));
    const realGap=fromFloat(real.result.uniformTrueEvenDefect),trueSlope=mul(realSlope,sub(zmin,d1));
    secondReal={run:real.run,cells:real.result.cells,fullEvenErrorAtZero:upper(realGap),
      signedMagnitudeLower:lower(trueSlope),absolutePhysicalRootUpper:upper(div(realGap,trueSlope))};
  }
  return {sourceRun:record.run,sourceState:record.stateSha256,secondReal,
    materialMeanCoefficientHalfWidth:upper(meanLoss),negativeMeanLower:lower(mean),
    zeroMeanTangentMagnitude:upper(osc),finiteNegativeTangentPointwiseLower:lower(zmin),
    finiteEvenSlopeMagnitudeLower:lower(g),independentFaceMargin:lower(signedMargin),
    rootAbsoluteUpper:upper(sharp),parameterDiskRadius:'.000033',uniformRealCenterExtent:'1e-7',
    sqrtRemainderMultiplier:upper(add(U,sub(R,I('1e-8')))),complexMaterialDefect:upper(E),
    imaginaryBoundaryMargin:lower(gap),initialMaterialStrip:lower(bIn),
    firstTangentDiscrepancy:upper(d1),trueFirstDerivativeMagnitude:[lower(sub(zmin,d1)),upper(add(z,d1))],
    trueSecondDerivativeMagnitudeUpper:upper(d2),trueThirdDerivativeMagnitudeUpper:upper(d3)};
}

if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-verified-physical-constant-derivatives.mjs')){
  const {readFileSync}=await import('node:fs');
  const input=new URL('./2026-12-06-e68bc6c3-amplitude-weighted-physical-foot-receipt.json',import.meta.url);
  const other=new URL('./2026-12-06-e68bc6c3-amplitude-real-one-foot-receipt.json',import.meta.url);
  console.log(JSON.stringify(truePhysicalConstantDerivatives(JSON.parse(readFileSync(input,'utf8')),JSON.parse(readFileSync(other,'utf8'))),null,2));
}
