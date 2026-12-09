'use strict';
// Exact rational marker and metric checks for the new mirror-paired R1475 word.
const scale=1n<<96n;
function isqrt(n){if(n<0n)throw Error('negative');if(n<2n)return n;let x=1n<<BigInt((n.toString(2).length+1)>>1);for(;;){const y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const den=10000000000n,plus=62463n**2n+4243489n,minus=31537n**2n+4243489n;
const floorRoot=n=>isqrt(n*scale*scale/den);
const largeLower=floorRoot(plus),smallUpper=floorRoot(minus)+1n,mark=largeLower-smallUpper;
if(mark*100000n<=30892n*scale)throw Error('marker threshold failed');
if(mark*1000000n<=2019n*153n*scale)throw Error('normalized material threshold failed');
if(1921n*1000000n<=959n*2001921n)throw Error('common metric gap threshold failed');
console.log(JSON.stringify({scale:scale.toString(),squaredDenominator:den.toString(),largeSquaredNumerator:plus.toString(),smallSquaredNumerator:minus.toString(),largeRootLower:largeLower.toString(),smallRootUpper:smallUpper.toString(),markLower:mark.toString(),fixedInitialMetricGap:'1921/1001921',anyCommonMetricOperatorGap:'1921/2001921',claims:{absoluteMaterialGreaterThan:'0.30892',materialOverDiameterGreaterThan:'0.2019',affineCommonMetricOperatorErrorPPMGreaterThan:959}}));
