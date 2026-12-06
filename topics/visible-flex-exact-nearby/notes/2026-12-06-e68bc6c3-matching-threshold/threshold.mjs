// Exact scalar observer of the archived R407 binary-rational 384-mode input.
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const input=JSON.parse(readFileSync(new URL('../2026-12-05-a95a6ced-exact-384-mixed-cap-input.json',import.meta.url)));
function certify(input) {
  const d=BigInt(input.denominator);
  assert.equal(d,2n**52n);
  assert.equal(input.mixedNumerators.length,384);
  assert(input.mixedNumerators.every(Number.isSafeInteger));
  function gcd(x,y){while(y){[x,y]=[y,x%y];}return x;}
  let common=1n;
  for(let j=1n;j<=383n;j+=2n)common=common/gcd(common,j)*j;
  let angular=0n;
  for(let j=1;j<=383;j+=2)angular-=BigInt(input.mixedNumerators[j-1])*(common/BigInt(j));
  const radiusUnit=10n**14n, lowerRadius=114981193481480n, upperRadius=114981193481483n;
  const widthDen=common*d*radiusUnit**2n;
  const widthScale=10n**14n, oscPaid=1823609n;
  const widthLow=angular*lowerRadius**2n*widthScale/widthDen-oscPaid;
  const widthHigh=(angular*upperRadius**2n*widthScale+widthDen-1n)/widthDen+oscPaid;
  assert(widthLow>21533342558000n&&widthHigh<21533346205500n);
  const coeffs=Array(384).fill(0n);
  for(let j=1;j<=384;j++) {
    const b=BigInt(input.mixedNumerators[j-1]);
    for(let k=j-1;k>=0;k-=2) coeffs[k]-=(k===0?1n:2n)*b;
  }
  function sumWeights(power) {
    return coeffs.reduce((s,c,k)=>s+(c<0n?-c:c)*BigInt(k)**BigInt(power),0n);
  }
  const n=1024, N=BigInt(n), unit=10n**24n;
  const piFloor=3141592653589793238462643n, piCeil=piFloor+1n;
  const h=piFloor/N;
  const fact=k=>{let f=1n;for(let j=2;j<=k;j++) f*=BigInt(j);return f;};
  function taylor(parity) {
    let sum=0n;
    for(let j=parity;j<=9;j+=2) {
      const term=h**BigInt(j)*unit**BigInt(9-j)*fact(9)/fact(j);
      sum+=(j%4<2?term:-term);
    }
    return sum/(fact(9)*unit**8n);
  }
  assert((h+2n)*300n<unit && 100n*unit<300n**10n*fact(10));
  const cosine=taylor(0),sine=taylor(1),table=[];
  let real=unit,imag=0n;
  for(let j=0;j<2*n;j++) {
    table.push(real);
    [real,imag]=[(real*cosine-imag*sine)/unit,(imag*cosine+real*sine)/unit];
  }
  let minimum=null,at=-1;
  for(let i=0;i<=n;i++) {
    let value=0n;
    for(let k=0;k<384;k++) value+=coeffs[k]*table[k*i%(2*n)];
    if(minimum===null||value<minimum){minimum=value;at=i;}
  }
  // Node error is < 10(2N)/unit per cosine. Linear interpolation costs
  // at most the second derivative times (pi/N)^2/8 on the closed cell.
  let lowerNumerator=minimum-20n*N*sumWeights(0);
  const denominator=8n*d*unit**2n*N**2n;
  lowerNumerator=lowerNumerator*8n*unit*N**2n-piCeil**2n*sumWeights(2);
  assert(lowerNumerator*100000n>14174n*denominator);
  const scale=10n**12n;
  const trueLower=114n**2n*lowerNumerator*4n*unit*1000000n
     -piCeil*20582n*10000n*denominator;
  const trueDenominator=10000n*denominator*4n*unit*1000000n;
  assert(trueLower*1000n>168n*trueDenominator);
  const volumePrice=131n*1568n*2n*10n**12n+216149n**2n*55n*10000n;
  const volumeDenominator=2n*10n**17n;
  assert(volumePrice*1000n<2183n*volumeDenominator);
  return {primitiveWidthScaled14:[String(widthLow),String(widthHigh)],nodes:n+1,minimumNode:at,mixedRatioLower:String(lowerNumerator*scale/denominator),
    truePrimitiveSlopeRatioLower:String(trueLower*scale/trueDenominator),
    volumeErrorGainUpper:String((volumePrice*scale+volumeDenominator-1n)/volumeDenominator),scale:String(scale)};
}
console.log(JSON.stringify(certify(input)));
