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
function price(negativeShoulder = false, wideLatitude = false) {
  const waistHeight = wideLatitude ? 5985000000n : negativeShoulder ? 5326000000n : 5311000000n;
  const gap = negativeShoulder ? 2252000000n : 2250000000n;
  const materialDiameter = wideLatitude ? 4808000000n : negativeShoulder ? 7308000000n : 7280000000n;
  const radius=1003000000n, scale=1720000000n;
  const Lmax=1216000000n, Lmin=1215000000n;
  const Mmax=996000000n, Mmin=995000000n;
  let maxCross=0n, minLeg=99n*unit;
  const lowerCap=wideLatitude ? 2420000000n : 3660000000n;
  for(let i=0n;i<1000n;i++){
    const lo=i*1000000n, hi=lo+1000000n;
    const cosUpper=rootUp(unit-sqDown(lo));
    const speedUpper=rootUp(sqUp(Mmax)+productUp(sqUp(Lmax)-sqDown(Mmin),sqUp(hi)));
    const capR=productUp(cosUpper, productUp(scale,Lmax)-divideDown(radius*Mmin/unit,speedUpper));
    const capZ=waistHeight+productUp(scale,1035000000n)+productUp(hi,productUp(scale,Mmax)-divideDown(radius*Lmin/unit,speedUpper));
    const dist=rootUp(sqUp(lowerCap+capR)+sqUp(capZ-radius));
    if(dist>maxCross) maxCross=dist;
  }
  for(let i=0n;i<21000n;i++){
    const lo=i*100000n,hi=lo+100000n;
    const l=wideLatitude ? 1065000000n+139000000n*sqDown(2334000000n+lo)/unit : 717000000n+170000000n*sqDown(gap+lo)/unit;
    const slack=sqDown(l)-sqUp(17000000n)-productUp(materialDiameter,hi)+sqDown(lo);
    if(slack<minLeg)minLeg=slack;
  }
  if(maxCross>=(wideLatitude ? 7948000000n : negativeShoulder ? 7947000000n : 7934000000n)||minLeg<=(negativeShoulder ? 10000000n : 26000000n)) throw Error("outward check failed");
  return {ellipsoidCells:1000,legCells:21000,maxCrossUnits:maxCross.toString(),minSquaredLegSlackUnits:minLeg.toString(),unit:unit.toString()};
}
if(require.main===module) console.log(JSON.stringify(price(process.argv.includes("--negative-shoulder"),process.argv.includes("--wide-latitude"))));
module.exports={price};