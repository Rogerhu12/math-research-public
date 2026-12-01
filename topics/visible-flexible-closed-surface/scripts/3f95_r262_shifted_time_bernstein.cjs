'use strict';

const I = require('./3f95_r262_binary_interval.cjs');
const trig = require('./3f95_root_complete_correction_interval.cjs');
const one = I.rat(1), zero = I.rat(0), half = I.rat(1,2);
const maxAbs = x => -x[0]>x[1] ? -x[0] : x[1];

function choose(n,k) {
  if(k<0||k>n)return 0n;
  let z=1n;
  for(let j=1;j<=Math.min(k,n-k);j++)z=z*BigInt(n+1-j)/BigInt(j);
  return z;
}

// In degree m, these are the controls of (2s-1)^k. The degree-k
// controls alternate -1 and +1. Elevation uses positive hypergeometric
// weights. All cancellations in the numerator below are exact integers.
function signedElevation(m,k,i) {
  let a=0n;
  for(let j=Math.max(0,i-m+k);j<=Math.min(k,i);j++) {
    const v=choose(k,j)*choose(m-k,i-j);
    a+=(k-j)%2?-v:v;
  }
  return I.rat(a,choose(m,i));
}

// s runs from zero to one. For phase=a+width*s, enclose exp(i*phase)
// by a complex Bernstein polynomial and an explicit absolute remainder.
// Angles and width are signed dyadic intervals, so reversed phase motion
// is allowed. No bound here assumes a polynomial time phase for the full
// initial tensor or identifies evaluation angles belonging to two labels.
function phaseControls(a,width,degree) {
  if(!Number.isSafeInteger(degree)||degree<0||degree>80)throw Error('unsupported degree');
  const halfWidth=I.mul(half,width);
  const [sn,cs]=trig.sincos(I.add(a,halfWidth));
  const powers=[one];
  for(let k=1;k<=degree+1;k++)powers.push(I.div(I.mul(halfWidth,powers[k-1]),I.rat(k)));
  const real=[],imag=[];
  for(let i=0;i<=degree;i++){
    let x=zero,y=zero;
    for(let k=0;k<=degree;k++){
      const value=I.mul(powers[k],signedElevation(degree,k,i));
      switch(k%4){
      case 0:x=I.add(x,value);break;
      case 1:y=I.add(y,value);break;
      case 2:x=I.sub(x,value);break;
      case 3:y=I.sub(y,value);break;
      }
    }
    real.push(I.sub(I.mul(cs,x),I.mul(sn,y)));
    imag.push(I.add(I.mul(sn,x),I.mul(cs,y)));
  }
  // Integral remainder of exp(i*x) on the REAL segment. Every derivative
  // has modulus one, so there is no exp(abs(x)) multiplier.
  return {real,imag,remainder:maxAbs(powers[degree+1])};
}

function evaluate(row,t){
  let q=row.slice();
  const v=I.sub(one,t);
  while(q.length>1)q=q.slice(0,-1).map((z,k)=>I.add(I.mul(v,z),I.mul(t,q[k+1])));
  return q[0];
}
function fixture(){
  let pairs=0;
  const overlap=(a,b,r)=>a[0]-r<=b[1]&&b[0]<=a[1]+r;
  let worst=0n;
  for(const frequency of [-33,-8,0,7,32])for(const cell of [0,3,7]){
    const w=I.mul(trig.PI,I.rat(frequency,24)),a=I.mul(w,I.rat(cell));
    const d=32,p=phaseControls(a,w,d);
    if(p.remainder>worst)worst=p.remainder;
    for(let i=0;i<=16;i++){
      const t=I.rat(i,16),[sn,cs]=trig.sincos(I.add(a,I.mul(w,t)));
      if(!overlap(evaluate(p.real,t),cs,p.remainder)||!overlap(evaluate(p.imag,t),sn,p.remainder))
        throw Error('independent trigonometric value escaped');
      pairs+=2;
    }
  }
  if(worst>I.rat(2,10000000000000000000000000n)[1])throw Error('unexpected eighth-cell tail');
  return {comparisons:pairs,degree:32,max_angular_frequency:33,
    maximum_tail_numerator_2neg128:String(worst),approximate_tail:Number(worst)/Number(I.S)};
}
module.exports={phaseControls,signedElevation,evaluate,fixture};
if(require.main===module)console.log(JSON.stringify(fixture()));
