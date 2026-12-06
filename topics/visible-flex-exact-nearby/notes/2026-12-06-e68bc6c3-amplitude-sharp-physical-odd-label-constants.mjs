/**
 * Directed exponential small-divisor sums for the first three losses of the
 * physical A1693 odd-label equation. No field values or CI arrays are needed.
 */
const U=1n<<128n, ceil=(a,b)=>(a+b-1n)/b;
function sqrtFloor(n){
  if(n<2n)return n;
  let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));
  for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}
}
export function targetedCohomologicalCosts(){
  const rt=sqrtFloor(3n*U*U),lo=(1114n*U-3n*(rt+1n))/1693n,
    hi=ceil(1114n*U-3n*rt,1693n),piNum=314159n,piDen=100000n,rows=[];
  for(let j=0;j<3;j++){
    const N=13000n*(1n<<BigInt(j)), D=1n+N/2n, M=20n*N;
    let qpower=U,sum=0n,alphaL=0n,alphaR=0n;
    for(let m=1n;m<=M;m++){
      alphaL+=lo;alphaR+=hi;
      if(alphaL/U!==alphaR/U)throw Error('integer enclosed in finite arithmetic');
      const left=alphaL%U,right=U-alphaR%U,gap=left<right?left:right;
      qpower=ceil(qpower*N,N+2n);
      sum+=qpower+ceil(qpower*U*U*piDen*piDen,piNum*piNum*gap*gap);
    }
    const tail=qpower*(D+24n*((M+1n)**2n*D+2n*D**3n));
    const constSq=ceil(4n*(sum+tail),N*N);
    const limitHundredths=[234n,173n,158n][j];
    if(constSq*10000n>=U*limitHundredths**2n)throw Error('operator bound exceeded');
    rows.push({j,lossDenominator:Number(N),terms:Number(M),cSquaredQ128Upper:String(constSq),
      tailSquaredQ128Upper:String(ceil(4n*tail,N*N)),certifiedConstant:String(limitHundredths)+'/100'});
  }
  const Bstart=ceil(U,72n);let B=Bstart,dA=0n,previous=null,firstBounds=[];
  for(const n of [234n,173n,158n]){
    dA+=ceil(5n*n*B,300n);firstBounds.push(String(B));
    // Bnext <= 4*((32/9)C+1/10000)*B^2.
    B=ceil(4n*(3200n*n+9n)*B*B,90000n*U);
  }
  previous=B;
  const Cr=752n, cn=4n*(3200n*Cr+9n),den=90000n;
  if(cn*B>=den*U)throw Error('quadratic tail is not contracting');
  dA+=ceil(5n*Cr*B*den*U,300n*(den*U-cn*B));
  if(dA*1000n>=76n*U)throw Error('output density budget exceeded');
  return {target:'(-1114+3sqrt(3))/1693',strip:'1/1000',head:rows,
    normalizedDefectQ128Upper:firstBounds,firstGenericB_Q128Upper:String(previous),
    totalDensityIncreaseQ128Upper:String(dA),fullDefectThreshold:'1/12168000000',
    status:'arithmetic and labelled Newton constants only; the physical continuous defect is separate'};
}
export function repricePhysicalLabel(data){
  if(!data.complete||!data.phase||!data.transport)throw Error('complete two-column physical receipt required');
  const p=data.phase,n=p.inputClock;
  const gates={signedPhysicalShooting:p.completeRealOppositeSigns===true,
    modeBound:data.stateSha256==='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'&&String(data.run)==='47674249261'&&data.options?.angularModes===224,
    materialOrientation:p.wholeMaterialDerivativeLower>.32000001,clock:p.fullNeighborClockLower>.26500001,
    realOutputNorm:n?.frozenOddLabelDerivativeNorm<.13799999,continuousTransport:p.remainingPhysicalRadius<5e-10,
    completeEvenDefect:p.fullTrueEvenDefect<8.21827e-11};
  return {gates,all:Object.values(gates).every(Boolean)};
}
