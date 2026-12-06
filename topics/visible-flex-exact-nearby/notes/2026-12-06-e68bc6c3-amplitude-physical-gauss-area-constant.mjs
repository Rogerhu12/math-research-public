/** Actual R497 signed area bound and two algebraic interface checks. */
export function physicalGaussAreaChecks(){
  // The directed L1 upper is 1.004316869e-9, w<1.722 and the cut slope difference exceeds 1.9994.
  const numerator=1722n**2n*1004316869n*10000n,denominator=1000n**2n*10n**18n*2n*19994n;
  if(numerator*10n**15n>=744745n*denominator)throw Error('directed signed residual area');
  // Unit sphere, axial center at d: the area body is w² B(u).
  // d/dτ Φ = -w² dΦ/du; the following compares all three coefficients
  // after multiplying by 2 to keep the entire identity in integers.
  const add=(a,b)=>Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]||0n)+(b[i]||0n));
  const scale=(a,v)=>a.map(x=>x*v);
  const multiply=(a,b)=>{const out=Array(a.length+b.length-1).fill(0n);
    for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)out[i+j]+=a[i]*b[j];return out;};
  for(const d of [0n,1n,-3n,11n]){
    const w2=[1n,0n,-1n],twiceV=[1n+d*d,-2n*d],body=add(add([2n],scale(twiceV,-2n)),scale(w2,3n*d*d)),
      flux=multiply([-2n*d,d*d],w2),fluxDerivative=flux.slice(1).map((x,i)=>BigInt(i+1)*x);
    if(body.some((x,i)=>x!==fluxDerivative[i]))throw Error('axial sphere check');
  }
  // Flat cylinder 0<=τ<=1, v=τ²cos(nθ). Direct averaging of
  // vττvθθ−vτθ² gives -3n²τ², while Φ(1)−Φ(0)=−n².
  const n=3n,detNumerator=-2n*n*n-4n*n*n;
  if(6n+detNumerator!==6n*(1n-n*n))throw Error('angular interface check');
  return {signedConstantNumerator:String(numerator),signedConstantDenominator:String(denominator),
    strictUpper:'7.44745e-10',exactAnnularMeanColumn:'-4*pi*(uSouth-uNorth)',
    evaluatedPhysicalSignedConstant:false};
}
