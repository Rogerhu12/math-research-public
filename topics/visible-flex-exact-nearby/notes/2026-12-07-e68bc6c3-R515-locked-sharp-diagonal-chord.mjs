/** Exact rational postprocessing of the R515 derivative and R516 physical radius. */
export function lockedFirstChord(){
 const q=10n**30n,A=1693n, rat=s=>{const [a,b='']=s.split('.');return BigInt(a||0)*q+BigInt((b+'0'.repeat(30)).slice(0,30));};
 let rt=q*2n;
 for(;;){const n=(rt+3n*q*q/rt)/2n;if(n>=rt)break;rt=n;}
 if(!(rt*rt<=3n*q*q&&(rt+1n)**2n>3n*q*q))throw Error('sqrt3');
 const oldC=rat('.0000000239490'),newC=rat('.00000000008959390');
 const sensitivity=rat('.001706737230916'),fee=(sensitivity*newC+oldC-1n)/oldC;
 const blo=rat('.69887212277'),bhi=rat('.70084146260'),d=rat('.09746558');
 if(rat('.6988785077340')-fee<=blo||rat('.7008350776317')+fee>=bhi)throw Error('material price');
 const den=2n*A, aa=-1114n*q+3n*rt, ab=aa+3n;
 let smallest=null,index, tIndex;
 for(let j=1n;j<200n;j++)for(let t=-2n*j-3n;t<=2n*j+3n;t+=2n){
  const h0=2n*j*j*aa-A*q*j*t+den*blo,h1=2n*j*j*ab-A*q*j*t+den*bhi;
  const g=h0>0n?h0:h1<0n?-h1:0n;
  if(smallest===null||g<smallest){smallest=g;index=Number(j);tIndex=Number(t);}
 }
 if(smallest<=den*rat('.10708'))throw Error('finite signed minimum');
 // sqrt(108)=6 sqrt(3). In a failing interval h<0 and 25<N<37.
 if(24n*rt*(blo-d)<=25n*q*q)throw Error('lower quadratic threshold');
 const upper=bhi+d,J=200n;
 if(24n*(rt+1n)*upper*J*J+4n*A*upper*upper>=37n*q*q*J*J)throw Error('upper quadratic threshold');
 for(let N=26;N<=36;N++)if(N%4===1&&[0,1,4,7].includes(N%9))throw Error('missed square class');
 function chordLower(j){
  const B=q*q*j, C=rat('3.14159265358979')*d;
  // 2j(s-s^3/6+s^5/120-s^7/5040), expressed as an exact rational, C/B=s.
  const top=2n*j*C*(5040n*B**6n-840n*C**2n*B**4n+42n*C**4n*B**2n-C**6n);
  return top*q/(5040n*B**7n);
 }
 if(chordLower(1n)<=rat('.6028697')||chordLower(200n)<=rat('.6123940'))throw Error('trigonometric lower');
 return {lockedB:['.69887212277','.70084146260'],shiftUpper:'.000006384954',signedAllJ:'.09746558',finiteJ:index,oddT:tIndex,finiteSignedLower:'.10708',weightedAllJChord:'.6028697',weightedHighChordFrom200:'.6123940'};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('R515-locked-sharp-diagonal-chord.mjs'))console.log(JSON.stringify(lockedFirstChord()));
