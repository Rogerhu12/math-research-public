'use strict';

// Directed angular enclosures. The small transcendental arguments are in [0,pi].
const pi=3.141592653589793,err=1e-10,N=2048;
function cosine(x) {
  let s=1,t=1;
  for(let j=2;j<=44;j+=2){t*=-x*x/((j-1)*j);s+=t;}
  return s;
}
function price(){
  const step=pi/N,c=new Float64Array(N+1),J=new Float64Array(N),loss=new Float64Array(N+1);
  for(let i=0;i<=N;i++) c[i]=cosine(i*step);
  for(let j=0;j<N;j++)J[j]=j<=N/2 ? 1-c[j] : 1+j*step-pi/2;
  for(let i=0;i<=N;i++){
    let sum=0;
    for(let j=0;j<N;j++){
      const cap=Math.min(1,c[Math.max(0,i-j)],c[i]+J[j]);
      sum+=Math.max(0,1-cap)+4*err;
    }
    loss[i]=sum*(step+1e-15)+err;
  }
  const tau=3.96/2.05,lowerS=4.5+pi-.05-err;
  let upper=-1e20,peakIndex=-1,peakOffset=-1,maxHorizontal=0;
  for(let b=0;b<94;b++) {
    const m=(b+1)/100+err,minM=Math.max(0,b/100-err);
    const horizontalSquared=Math.max(4+(m+2*tau)**2,(4+m*m)*(1+tau*tau));
    const horizontal=Math.sqrt(horizontalSquared)+1e-8;
    const length=Math.sqrt(lowerS**2+minM**2)-1e-8;
    if(horizontal**2<horizontalSquared+err || length**2>lowerS**2+minM**2-err)
      throw Error('directed square root');
    maxHorizontal=Math.max(maxHorizontal,horizontal);
    // atan(m/S) <= m/S, and each beta is rounded up to the next mesh point.
    const advance=Math.ceil((m/lowerS+err)/step)+1;
    for(let i=0;i<N/2;i++) {
      const near=Math.min(N,i+1+advance), far=Math.min(N,N-i+advance);
      const sinHi=c[N/2-i-1]+err,cosHi=c[i]+err;
      const v=horizontal*sinHi+.05*cosHi+loss[near]+loss[far]-length+1e-7;
      if(v>upper){upper=v;peakIndex=i;peakOffset=b;}
    }
  }
  if(upper>=-.02)throw Error('geodesic window '+upper);
  return {angleCells:N/2,offsetCells:94,lossSteps:N,maxHorizontal,upper,peakIndex,peakOffset,sourceLengthLower:lowerS};
}
if(typeof require!=='undefined' && require.main===module) console.log(JSON.stringify(price()));
if(typeof module!=='undefined')module.exports={price};
