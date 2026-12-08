/* Wider exact reference charts and finite-angle energy prices; no old physical observer or finite KAM head is replayed. */
import{readFileSync,writeFileSync}from'node:fs';
import{createHash}from'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const pins={
  "2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs": "7f6bc48900087f2fd2fe174210849a15fe3d9ab9",
  "2026-12-08-e68bc6c3-R605-common-nonlinear-foot-domain-receipt.json": "14145822e1fb1cff22c7d24a94509a10cf0839a4",
  "../results/R561-analytic-characteristic-coordinates-at-the-nonlinear-meridional-rotation-root.md": "c4f47ae11a71642e03d50b6138b0fc01d4d1ccd6",
  "../results/R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md": "e2c7337cb434eb5a4ce1a734ba5993fca8170bc9"
};
for(const[p,sha]of Object.entries(pins)){const b=readFileSync(new URL(p,import.meta.url));
 if(createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==sha)throw Error(p);}
function curvatureLabelRecoveryPrices(A,flow,certifiedInverseQ="2"){
 const{I,U,Z,add,sub,mul,div,sq,exp,toFloat}=A;
 const q=x=>x.q160.map(BigInt),dual=x=>({decimal:toFloat(x),q160:x.map(String)});
 const M=mul(I("1.042496"),I("1.138")),qN=I(".919527625130"),psi=I("1.671"),
 Hminus=I(".255926759"),iQ=I(certifiedInverseQ),iQN=I("1.349099582"),
 inversePhysical=mul(mul(qN,psi),mul(exp(Hminus),iQ)),
 inverseNorth=mul(mul(qN,psi),iQN),
 R=I(".00067"),D=I(".00001"),r1=I(".00063"),r0=I(".00059"),rho=I(".00056"),
 baseX=mul(inversePhysical,R),northX=mul(inverseNorth,R),
 rootWeights=flow.rootWeight.map(x=>mul(q(x),M)),
 snFee=mul(I(".01"),inverseNorth),snLower=I(".979"),snUpper=I("1.021"),
 reserve=sub(sub(R,D),r1),future=add(U,div(D,reserve)),terminal=mul(snUpper,future),
 pullback=add(div(rho,snLower),D),delta=sub(r1,r0),
 sigma=div(rho,I(4)),epsilon=I("1e-11"),C=I("11.56"),c0=I("6.68"),
 Q=div(mul(I(8),mul(C,epsilon)),sq(sigma)),
 ds=div(Q,mul(I(8),sub(U,Q))),derivative=exp(ds),
 cost=add(mul(I(2),sigma),add(div(mul(I(2),mul(sq(sigma),Q)),mul(I(8),C)),mul(I(2),mul(div(c0,mul(I(8),C)),mul(Q,sigma))))),
 remaining=sub(rho,cost),labelRadius=div(remaining,derivative),
 shiftSum=mul(I(2),mul(div(c0,mul(I(8),C)),mul(Q,sigma))),normalizedShift=mul(I(2),shiftSum),
 newIncrement=add(I(".0025"),mul(sub(derivative,U),add(M,I(".0025")))),
 northPhysicalRadius=I(".00023"),southReferenceRadius=I(".00025"),southPhysicalRadius=I(".000069"),
 northInput=mul(add(M,I(".01")),northPhysicalRadius),
 southInput=mul(snUpper,add(southReferenceRadius,D)),
 southReferenceInput=mul(mul(M,q(flow.geometry.baseSouthNorthDerivative)),southPhysicalRadius);
 const gates=[
 [R[1]<I(".00384893")[0],"original actual north curvature inverse"],
 [northX[1]<I(".0035")[0],"original northern label derivative domain"],
 [baseX[1]<I(".0027")[0],"whole physical base field"],
 [mul(I(3),baseX)[1]<I(".03")[0],"original Mobius continuation tube"],
 [rootWeights.every(x=>x[1]<I(22)[0]),"unchanged root weights"],
 [snFee[1]<I(".021")[0],"candidate northern coordinate fee"],
 [terminal[1]<I("1.37")[0],"terminal derivative"],
 [pullback[1]<r0[0],"return inverse domain"],
 [Q[1]<I(".5")[0]&&epsilon[1]<div(sigma,I(16))[0],"uniform infinite KAM"],
 [labelRadius[0]>I(".000276")[1],"recovered strip"],
 [newIncrement[1]<I(".01")[0],"north derivative returns to ball"],
 [northInput[1]<I(".000276")[0]&&southInput[1]<I(".000276")[0]&&southReferenceInput[1]<southReferenceRadius[0],"two label domains"]
 ];
 for(const [ok,name]of gates)if(!ok)throw Error(name);
 const values={inversePhysical,inverseNorth,baseX,northX,candidateNorthernFee:snFee,
 futureReserve:reserve,futureDerivative:future,terminalDerivative:terminal,
 returnPullback:pullback,linearizationLoss:delta,tailScalar:Q,derivativeSum:ds,
 maximumDerivative:derivative,minimumRealDerivative:sub(U,ds),widthCost:cost,
 recoveredRadius:labelRadius,normalizedValue:normalizedShift,
 newNorthPhysicalDerivativeIncrement:newIncrement,northInput,southInput,southReferenceInput};
 return{radii:{reference:".00067",displacement:".00001",largerResponse:".00063",response:".00059",return:".00056",loss:".00014",newNorthPhysical:".00023",newSouthReference:".00025",newSouthPhysical:".000069"},returnError:"1e-11",inverseQGate:certifiedInverseQ,
 prices:Object.fromEntries(Object.entries(values).map(([k,v])=>[k,dual(v)])),
 response:"V_i<=K_i+1.37 A_i; H_ij<=1.37 A_ij+(A_i V_j+A_j V_i)/.00004",
 gates:gates.map(x=>x[1]),assumptions:["all original true field seven-jet and metric gates","actual root and middle max |1/Q| below the specified cap","candidate northern physical derivative increment <=.01; <=.0025 for returning to .01","exact prescribed rotation after control","complete complex two-foot difference <=1e-11"]};
}
function finiteAngleFootEnergy(A){
 const{I,U,Z,add,sub,mul,div,sq,sqrt,exp,toFloat}=A;
 const out=x=>({decimal:toFloat(x),q160:x.map(String)}),cosh=x=>div(add(exp(x),exp(sub(Z,x))),I(2));
 const one=(N,Y,eta)=>{
  let C0=U,C1=Z;
  for(let j=1;j<=N;j++){const h=cosh(mul(I(3*j),I(".0009")));
   C0=add(C0,mul(I(2),sq(h)));C1=add(C1,mul(I(2*(3*j)**2),sq(h)));}
  const L=sqrt(mul(sq(sq(I("1.112"))),add(C1,mul(sq(I("4.42")),C0))));
  const scalar=mul(mul(add(I("132.117959"),I("3.030051")),L),mul(I(Y),I("1.000001")));
  const metric=mul(I("9959.481693"),I(eta)),total=add(scalar,metric);
  return{degree:N,Y,eta,C0:out(sqrt(C0)),C1:out(sqrt(C1)),sevenL2:out(L),scalar:out(scalar),metric:out(metric),total:out(total)};
 };
 const trial=one(354,"1.345964e-13","8.17148e-18"),
 low=one(46,"3.265e-12",".0000000000002040625"),
 total=add(trial.total.q160.map(BigInt),low.total.q160.map(BigInt));
 if(total[1]>=I(".000000906")[0])throw Error("joint energy domain");
 return{thetaStrip:".0009",trial,low,total:out(total),
 scope:"same actual C2 Bernstein trial family plus original finite-47 low correction; all scalar signs permitted by triangle inequality",
 rootGates:"unchanged proved seven-slot maxima below 8.251001e-7 and 4.714845e-7",
 exclusions:["remaining full-source correction","post-control two-foot residual","uniform full inverse and nonlinear zero"]};
}
const inputs={
  "inverseDensity": {
    "kind": "readout of saved complete complex physical density upper endpoints",
    "sourceRun": 47949691154,
    "artifact": 16116823595,
    "hashes": {
      "variation-0.03.npy": "a4ee609b17a7a9870f7559f09bcd243ae632c77df704f3665c0078dc16dd8107",
      "tube-0.03.npy": "d43cdeef9e01916049b944fa0ae307293ddbe7785f6a71242a41f9ceaf63c571"
    },
    "rows": 2952,
    "maxInverseQ": 1.9751327110344759,
    "maxQ": 5.224933390675163,
    "minimumMinusRealC": 0.4570192650092313,
    "minimumRealW": 0.6476401828184135,
    "arithmetic": "maxima and minima select exact saved binary64 endpoints; no new physical observer",
    "scope": "R592 original complete complex material strip .030 with R596 common-anchor inclusion"
  },
  "densityReadout": {
    "run": 48041894214,
    "job": 147393064158,
    "artifact": 16159751181,
    "archiveSHA256": "2be52585e67bc04fbe998121a0d016b4738fddc742d63fc10766eca5a81d6043"
  },
  "actualTrial": {
    "run": 48025282499,
    "artifact": 16150559781,
    "summarySHA256": "d2a49fa7a01348e4b3ccb9b1e079f5473b249e4c043640051d072e086b6f5f26",
    "c2FullH1": [
      1.3446936856060547e-13,
      1.3449555230458599e-13,
      1.3459631736304755e-13
    ],
    "maxAbsEta": 8.171479018282532e-18
  },
  "velocityDensity": {
    "run": 48012385875,
    "artifact": 16144769178,
    "sha256": "d42426828b55685aa7fd0c0d905265fd3b704e97b2a7e2d5835622cd26d7a915",
    "L2ReadoutRun": 48035759445,
    "artifactReadout": 16155894872
  }
};
if(inputs.inverseDensity.maxInverseQ>=2||inputs.inverseDensity.rows!==2952||Math.max(...inputs.actualTrial.c2FullH1)>=1.345964e-13)throw Error("input readout gate");
const flow=JSON.parse(readFileSync(new URL("2026-12-08-e68bc6c3-R605-common-nonlinear-foot-domain-receipt.json",import.meta.url),"utf8"));
const output={session:"Astra-exact-e68bc6c3-20261206",pins,inputs,chart:curvatureLabelRecoveryPrices(A,flow),energy:finiteAngleFootEnergy(A)};
const text=JSON.stringify(output,null,2)+"\n";
if(process.argv[2])writeFileSync(process.argv[2],text);else console.log(text);
