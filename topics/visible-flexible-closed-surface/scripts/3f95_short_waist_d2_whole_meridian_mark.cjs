'use strict';

// Material coordinates on the entire three-chart meridian complement.
// x=q/L is increasing bare-reference arclength, and u is the corotating angle.
// The two ends stay fixed through order two, including the inverse map.
function cubic(t) {
  const a=Math.abs(t), z=2-a;
  if (a<1) return [2/3-a*a+a**3/2,-2*t+1.5*t*a,-2+3*a];
  if (a<2) return [z**3/6,-Math.sign(t)*z*z/2,z];
  return [0,0,0];
}

function mark(R,M,coefficients,length) {
  if (!Number.isInteger(R)||!Number.isInteger(M)||R<4||M<1||length<1||!Number.isFinite(length))
    throw Error('invalid waist chart dimensions or reference length');
  const channels=2*M+1;
  if (coefficients.length!==(R-3)*channels||!Array.from(coefficients).every(Number.isFinite))
    throw Error('incorrect finite waist coefficient vector');

  // Both image components in the order value, x, u, xx, xu, uu.
  function evaluate(x,u) {
    const a=[x,1,0,0,0,0], b=[u,0,1,0,0,0];
    if (x<=0||x>=1) return [a,b];
    const q=R*x, floor=Math.floor(q);
    for (let i=Math.max(0,floor-3);i<=Math.min(R-4,floor);i++) {
      const [c,d,dd]=cubic(q-(i+2));
      for (let k=0;k<=M;k++) {
        const co=Math.cos(k*u), si=Math.sin(k*u);
        const v=coefficients[i*channels+k]/length;
        a[0]+=v*c*co;
        a[1]+=v*R*d*co;
        a[2]-=v*k*c*si;
        a[3]+=v*R*R*dd*co;
        a[4]-=v*R*k*d*si;
        a[5]-=v*k*k*c*co;
        if (!k) continue;
        const w=coefficients[i*channels+M+k];
        b[0]+=w*c*si;
        b[1]+=w*R*d*si;
        b[2]+=w*k*c*co;
        b[3]+=w*R*R*dd*si;
        b[4]+=w*R*k*d*co;
        b[5]-=w*k*k*c*si;
      }
    }
    return [a,b];
  }

  function inverse(X,U) {
    let x=X,u=U;
    for(let i=0;i<80;i++) {
      const [a,b]=evaluate(x,u);
      const dx=X-a[0],du=U-b[0];
      x+=dx;u+=du;
      if(Math.max(Math.abs(dx),Math.abs(du))<4e-15) return [x,u];
    }
    throw Error('inverse iteration failed to converge');
  }

  // Exact upward dyadic bound from each literal binary64 coefficient.
  // The R395 inner-wall height alone gives the closed complement length L>1.
  function dyadicMagnitude(x) {
    if (!x) return 0n;
    const data=new DataView(new ArrayBuffer(8));
    data.setFloat64(0,Math.abs(x));
    const bits=data.getBigUint64(0), exponent=Number((bits>>52n)&2047n);
    const mantissa=(bits&((1n<<52n)-1n))+(exponent?1n<<52n:0n);
    const shift=(exponent||1)-1023-52+80;
    if(shift>=0) return mantissa<<BigInt(shift);
    const denominator=1n<<BigInt(-shift);
    return (mantissa+denominator-1n)/denominator;
  }
  const maxima=[0n,0n];
  for(let span=0;span<R;span++) {
    const local=[0n,0n];
    for(let i=Math.max(0,span-3);i<=Math.min(R-4,span);i++) {
      for(let k=0;k<=M;k++) {
        const multiplier=BigInt(2*(R+k));
        local[0]+=multiplier*dyadicMagnitude(coefficients[i*channels+k]);
        if(k) local[1]+=multiplier*dyadicMagnitude(coefficients[i*channels+M+k]);
      }
    }
    for(let a=0;a<2;a++)if(local[a]>maxima[a])maxima[a]=local[a];
  }
  const den=3n*(1n<<80n);
  if(maxima.some(x=>x>=den)) throw Error('global inverse Lipschitz test unpaid');
  return {evaluate,inverse,numerators:maxima.map(String),denominator:String(den)};
}
module.exports={cubic,mark};
