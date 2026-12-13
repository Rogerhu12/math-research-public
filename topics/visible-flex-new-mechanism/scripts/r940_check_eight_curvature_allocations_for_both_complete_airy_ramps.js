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

// Bounds on the small southern ellipsoid angle, with rational decimal inputs.
const mulDown = (a, c) => a * c / unit;
const combos = [[478n,128n],[458n,188n],[424n,257n],[370n,329n],
                [297n,396n],[211n,448n],[120n,481n],[37n,494n]];
function buildSouthBelt() {
  const sinLo=154370000n, sinHi=154390000n, cosLo=988000000n, cosHi=988020000n;
  const Llo=1215000000n,Lhi=1216000000n,Mlo=995000000n,Mhi=996000000n;
  const r=1003000000n,S=1720000000n,Z=6005000000n;
  const zaLo=1778500000n,zaHi=1779500000n;
  const qLo=rootFloor((sqDown(mulDown(Mlo,cosLo))+sqDown(mulDown(Llo,sinLo)))*unit);
  const qHi=rootUp(sqUp(productUp(Mhi,cosHi))+sqUp(productUp(Lhi,sinHi)));
  const radLo=mulDown(cosLo,mulDown(S,Llo)-up(r*Mhi,qLo));
  const radHi=productUp(cosHi,productUp(S,Lhi)-divideDown(mulDown(r,Mlo),qHi));
  const slopeHi=up(productUp(Lhi,sinHi)*unit,mulDown(Mlo,cosLo));
  const Ulo=Z-zaHi-productUp(S,1035000000n+productUp(Mhi,sinHi))+divideDown(mulDown(r,mulDown(Llo,sinLo)),qHi);
  const Uhi=Z-zaLo-mulDown(S,1034000000n+mulDown(Mlo,sinLo))+up(productUp(r,productUp(Lhi,sinHi))*unit,qLo);
  let sumF=0n,sumL=0n,sumLp=0n,sumFp=0n,maxNormSq=0n;
  combos.forEach(([f,l],i)=>{
    sumF+=f*BigInt(15-2*i);sumL+=l*BigInt(2*i+1);sumLp+=l;sumFp+=f;
    if(f*f+l*l>maxNormSq)maxNormSq=f*f+l*l;
  });
  const fAtCut=14500000n+sqDown(Ulo)*sumF/128000n;
  const fSlope=Ulo*sumFp/8000n;
  const radAtTip=radLo-productUp(slopeHi,Uhi)+sqDown(Ulo)*sumL/128000n;
  const downSlope=Ulo*sumLp/8000n-slopeHi;
  const radBelowTip=v=>radAtTip+mulDown(downSlope,v)+sqDown(v)*248n/1000n;
  const arcRadius=radBelowTip(zaLo-1021000000n);
  let legSlack=24n*unit;
  for(let i=0n;i<21000n;i++) {
    const lo=i*100000n,hi=lo+100000n;
    const v=sqDown(radBelowTip(lo))-sqUp(17000000n)-productUp(4720000000n,hi)+sqDown(lo);
    if(v<legSlack)legSlack=v;
  }
  if(maxNormSq>496n**2n||fAtCut<=radHi||fSlope<=slopeHi||
     arcRadius<=2370000000n||legSlack<=unit)throw Error("horizontal support or leg failed");
  let maxMixed=0n;
  for(let i=0n;i<1000n;i++) {
    const lo=i*1000000n,hi=lo+1000000n;
    const cosUpper=rootUp(unit-sqDown(lo));
    const speedUpper=rootUp(sqUp(Mhi)+productUp(sqUp(Lhi)-sqDown(Mlo),sqUp(hi)));
    const capR=productUp(cosUpper,productUp(S,Lhi)-divideDown(mulDown(r,Mlo),speedUpper));
    const capZ=Z+productUp(S,1035000000n)+productUp(hi,productUp(S,Mhi)-divideDown(mulDown(r,Llo),speedUpper));
    const d=rootUp(sqUp(2370000000n+capR)+sqUp(capZ-r));
    if(d>maxMixed)maxMixed=d;
  }
  if(maxMixed>=7947000000n)throw Error("mixed initial diameter");
  return Object.fromEntries(Object.entries({qLo,qHi,radLo,radHi,Ulo,Uhi,slopeHi,maxNormSq,
       fAtCut,fSlope,radAtTip,downSlope,arcRadius,legSlack,maxMixed}).map(([k,v])=>[k,v.toString()]));
}
if(require.main===module) console.log(JSON.stringify(buildSouthBelt()));
module.exports={buildSouthBelt};
