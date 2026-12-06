import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
const receipt = JSON.parse(readFileSync(new URL('./paid-sixteen-strips.json', import.meta.url)));
const unit=10n**12n;
function checkStrip({anchors,bound}) {
  assert.equal(BigInt(bound.denominator),unit);
  assert.equal(bound.trueFrozenDefects.length,16);
  for (const [j,[n,lo,hi]] of bound.trueFrozenDefects.entries()) {
    assert.equal(n,2*(j+1)); assert(Number.isSafeInteger(lo)&&Number.isSafeInteger(hi)&&lo<=hi);
  }
  for(const knot of anchors) {
    const k=bound.pressureAnchors.indexOf(knot.material);
    assert(k>=0); assert.equal(bound.pressureHashes[k],knot.allRimPressureSHA256);
    assert.equal(knot.rim.length,17);
  }
  const d4=BigInt(bound.trueFrozenDefects[3][1]), d7=BigInt(bound.trueFrozenDefects[6][2]);
  const twiceSeparator=2n*d4-3n*d7;
  assert(twiceSeparator%2n===0n);
  return twiceSeparator/2n;
}
const [low,high]=receipt.rows;
assert.deepEqual(low.bound.material,[0,.0625]); assert.deepEqual(high.bound.material,[-.0625,0]);
assert.equal(checkStrip(low),217708408n); assert.equal(checkStrip(high),236259644n);
assert(8n*217708408n**2n>13n*170784520n**2n);
assert.equal(low.bound.fullDifferenceL2Lower,819639073); assert.equal(high.bound.fullDifferenceL2Lower,1193450202);
// The previous gain minus 852, times the previously charged primitive budget.
const gain=(150352356n-85200000n)*10920409n/10000000n;
assert.equal(gain,71149037n);
const lowPsi=BigInt(low.bound.fiveRowSigned[0])+gain;
const highPsi=-BigInt(high.bound.fiveRowSigned[1])+gain;
assert.equal(lowPsi,340302996n); assert.equal(highPsi,3862159081n);
assert(highPsi*3141592653589793n>1889926880n*6420000000000000n);
process.stdout.write(JSON.stringify({lowSeparator:217708408,highSeparator:236259644,convexL2Strict:170784520,lowFiveRow:340302996,highFiveRowMagnitude:3862159081,highSupStrict:1889926880,denominator:1e12}));
