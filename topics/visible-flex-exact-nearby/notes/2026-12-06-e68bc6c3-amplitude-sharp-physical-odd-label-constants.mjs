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
function binary64Box(x){
  if(!Number.isFinite(x))throw Error('finite directed receipt required');
  const a=new ArrayBuffer(8),v=new DataView(a);v.setFloat64(0,x);
  const b=v.getBigUint64(0),n=Number((b>>52n)&2047n),m=(b&((1n<<52n)-1n))+(n?1n<<52n:0n),
    shift=BigInt((n?n-1023:-1022)-52+128),lo=shift>=0n?m<<shift:m>>(-shift),
    hi=shift>=0n?lo:ceil(m,1n<<(-shift));
  return b>>63n?[-hi,-lo]:[lo,hi];
}
export function repricePhysicalLabel(data,{labelModes=String(data.run)==='47674249261'?144:undefined}={}){
  if(!data.complete||!data.phase||!data.transport)throw Error('complete two-column physical receipt required');
  const p=data.phase,n=p.inputClock,above=x=>binary64Box(x)[1],below=x=>binary64Box(x)[0],
    m=below(p.minimalRealParameterSlope);
  if(m<=0n)throw Error('positive signed column lower bound required');
  const d=above(p.baseEndpoint.fullEvenDefect),e=above(p.remainingPhysicalRadius),realH=above(n.frozenOddLabelDerivativeNorm),
    signedRadius=ceil((d+ceil((U+realH)*e,U))*U,m),allowed=above(p.halfWidth),
    dc=signedRadius<allowed?signedRadius:allowed,range=above(p.terminalColumnReal[1])-below(p.terminalColumnReal[0]),
    modesZ=data.transport.tangentModes,t0=above(p.stripParameterNorm),centered=modesZ<=48?ceil(1212n*range,2000n):t0,
    v=centered<t0?centered:t0,F=d+ceil(117n*(e+ceil(dc*v,U)),100n);
  const gates={signedPhysicalShooting:p.completeRealOppositeSigns===true,
    modeBound:Number.isSafeInteger(labelModes)&&labelModes>0&&labelModes<=144,
    materialOrientation:25n*below(p.wholeMaterialDerivativeLower)>8n*U,
    clock:200n*below(n.realPartInputClockDerivativeLower)>53n*U,
    realOutputNorm:500n*realH<69n*U,continuousTransport:2000000000n*e<U,
    completeEvenDefect:12168000000n*F<U};
  const R=ceil(U,100000000n),P=data.transport.physicalConstant,zt=above(P.value),
    m0=below(data.transport.realDerivativeLower),M=above(data.transport.derivativeUpper),
    eR=above(P.integralConstant)+above(p.terminalFourierTail)+ceil(R*above(P.integralLinear),U)+ceil(R*R*above(P.integralQuadratic),U*U),
    // R is rounded upward in charges; the exact radius 1e-8 is used in denominators below.
    complexParameterGate=250n*(ceil(12n*U,10000n)+2n*ceil(R*zt,U)+eR)<m0;
  return {gates,all:Object.values(gates).every(Boolean),wholeEvenDefectQ128Upper:String(F),
    physicalConstantOffsetQ128Upper:String(dc),centeredTerminalColumnQ128Upper:String(v),
    complexPhysicalParameterGate:complexParameterGate,physicalParameterRadius:'1/100000000',
    maximumBaseMaterialDerivativeQ128Upper:String(M),
    physicalAnalyticErrorQ128Upper:String(eR),firstRealColumnFeeQ128Upper:String(200000000n*eR),
    secondRealColumnFeeQ128Upper:String(80000000000000000n*eR)};
}
