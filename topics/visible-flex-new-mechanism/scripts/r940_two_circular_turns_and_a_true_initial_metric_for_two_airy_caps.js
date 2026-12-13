// Directed checks for the two exact material disks on the closed carrier.
// Integers use units of 10^-9. All quantities below are nonnegative.
"use strict";
const unit = 1000000000n;
function rootFloor(n) {
  if (n < 2n) return n;
  let x = 1n << BigInt(Math.ceil(n.toString(2).length / 2));
  for (;;) {
    const y = (x + n / x) / 2n;
    if (y >= x) return x;
    x = y;
  }
}
const up = (n, d) => (n + d - 1n) / d;
const sqUp = n => up(n * n, unit);
const sqDown = n => n * n / unit;
const productUp = (a, b) => up(a * b, unit);
const rootUp = n => rootFloor(n * unit) + 1n;
const divideDown = (a,b) => a * unit / b;
const mulLo=(a,b)=>a*b/unit,divHi=(a,b)=>up(a*unit,b);
function priceCap(deep) {
  const sLo=deep?452880000n:361610000n,sHi=sLo+10000n;
  const cLo=deep?891560000n:932320000n,cHi=cLo+10000n;
  const L0=1215000000n,L1=1216000000n,M0=995000000n,M1=996000000n;
  const a=2210000000n,r=1003000000n,B=1010000000n,S=1720000000n;
  const radius=deep?2220000000n:2720000000n,Z=deep?6070000000n:5870000000n;
  const rootLo=n=>rootFloor(n*unit);
  const Qlo=rootLo(sqDown(mulLo(M0,cLo))+sqDown(mulLo(L0,sLo)));
  const Qhi=rootUp(sqUp(productUp(M1,cHi))+sqUp(productUp(L1,sHi)));
  const cpLo=divideDown(mulLo(L0,sLo),Qhi),cpHi=divHi(productUp(L1,sHi),Qlo);
  const spLo=divideDown(mulLo(M0,cLo),Qhi),spHi=divHi(productUp(M1,cHi),Qlo);
  const pLo=mulLo(mulLo(S,L0),cLo),pHi=productUp(productUp(S,L1),cHi);
  const zLo=Z-productUp(S,1035000000n+productUp(M1,sHi));
  const zHi=Z-mulLo(S,1034000000n+mulLo(M0,sLo));
  const stLo=divideDown(pLo+mulLo(B,spLo)-radius,2n*B);
  const stHi=divHi(pHi+productUp(B,spHi)-radius,2n*B);
  const ctAbsLo=rootLo(unit-sqUp(stHi)),ctAbsHi=rootUp(unit-sqDown(stLo));
  const hlo=zLo-productUp(B,unit+cpHi+2n*ctAbsHi);
  const hhi=zHi-mulLo(B,unit+cpLo+2n*ctAbsLo);
  // Monotonic sine/cosine on the indicated angle ranges, certified in the text.
  const tauLo=deep?2887000000n:3068000000n,tauHi=deep?2894000000n:3075000000n;
  const alphaLo=deep?1012000000n:1125000000n,alphaHi=deep?1020000000n:1132000000n;
  const lengthLo=radius-a+mulLo(B,2n*tauLo-alphaHi)+hlo;
  const lengthHi=radius-a+productUp(B,2n*tauHi-alphaLo)+hhi;
  const chordLo=rootLo(sqDown(a+pLo)+sqDown(zLo));
  const chordHi=rootUp(sqUp(a+pHi)+sqUp(zHi));
  let diam=0n;
  for(let i=0n;i<1000n;i++) {
    const l=i*1000000n,h=l+1000000n;
    const c=rootUp(unit-sqDown(l));
    const q=rootUp(sqUp(M1)+productUp(sqUp(L1)-sqDown(M0),sqUp(h)));
    const radial=productUp(c,productUp(S,L1)-divideDown(mulLo(r,M0),q));
    const height=Z+productUp(S,1035000000n)+productUp(h,productUp(S,M1)-divideDown(mulLo(r,L0),q));
    const d=rootUp(sqUp(radius+B-r+radial)+sqUp(height-r))+2n*r;
    if(d>diam)diam=d;
  }
  if(hlo<=0n||diam>=9980000000n||(!deep&&lengthLo<=chordHi+145000000n)||
       (deep&&lengthHi>=chordLo-510000000n))throw Error("cap certificate failed");
  return Object.fromEntries(Object.entries({stLo,stHi,cpLo,cpHi,hlo,hhi,lengthLo,lengthHi,
         chordLo,chordHi,diam}).map(([k,v])=>[k,v.toString()]));
}
if(require.main===module)console.log(JSON.stringify({long:priceCap(false),deep:priceCap(true)}));
module.exports={priceCap};
