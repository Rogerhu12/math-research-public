'use strict';

const carrier = '9b4b9f4598111ea926595237eb8dfba1568c75bc85faee5353de68fb8aba2a08';
const parent = '7b60020dd3cb66f93c9c81f8f55557f82fa4c9f1b7904a1b23ebcc98b40e6d8e';
const first = '94dc7e90453f5ccb82510b70a8eae3349d3f7e4f7580dcb326836864b24668d1';
const chart = '235212138d4118d52ebd5a16e8451cad025401c1a4245dfc244e37627de2805e';
const nodeReceipt = 'e34e6c0ba56419a98d291e68d513da603a1f535c4ff1adf70503a74dcc0f2c6c';
const varianceReceipt = 'd417c6a9133f6bf6a3f422c06671b99559cc3138cf48754bd6b732cfbf410ce4';

function input(dir, manifest) {
  const fs = require('node:fs');
  const N = require('./3f95_short_waist_d2_ninth_closed_positions.cjs');
  const T = require('./3f95_short_waist_d2_independent_phase_positions.cjs');
  const d = N.input(dir).child, g = JSON.parse(fs.readFileSync(manifest));
  T.validate(g);
  if (g.sha !== carrier || g.ids[0] !== first || g.phases[0] !== 0 ||
      g.R !== 40 || g.M !== 11 || g.controls.length !== 3 ||
      d.tags.at(-1) !== parent || N.id(d.chart.c) !== chart ||
      g.origin !== parent || g.previousStatic !== parent ||
      g.native !== d.tags[0] || g.band !== d.tags[1] ||
      JSON.stringify(g.spatial) !== JSON.stringify(d.tags)) {
    throw Error('different temporal carrier, parent, native body, or material registration');
  }
  return {...d, physical:[...d.physical,
    {R:g.R, M:g.M, c:g.controls[0], inner_equator_free:true}], tags:[...d.tags,first]};
}

// In the material disk, |db| = (1/15000) b^(p-1/2) (1-b)^5 |p-(p+6)b|.
// Compare its twelfth power to (21/200)^12 before multiplying by 1/15000.
function markerGradient() {
  const n=1024n;
  for(let i=0n;i<n;i++) for(let k=1n;k<=4n;k++) {
    const l=(12n+k)*n-(84n+k)*i, r=l-(84n+k);
    const a=l<0n?-l:l, b=r<0n?-r:r, c=a>b?a:b;
    const top=(i+1n)**(6n+k)*(n-i)**60n*c**12n;
    const bottom=n**(66n+k)*(12n*n)**12n;
    if(top*200n**12n>=bottom*21n**12n) throw Error('unpaid marker gradient');
  }
  return {cells:4096, gradient:'7/1000000'};
}

// Use units 1/49000000 for both the original and pullback derivative bounds.
// Compare with the more conservative e0=22901/1000000 (to cover the binary64
// representation of .0229), and a constant tangential norm of 253/250.
function comparison() {
  const L=49000000n, mark=343n, phys=350n, e=22901n, M=1000000n;
  // e/M=.022901 > binary64 .0229.  A=sqrt((1+e/M)(1+g^2))<253/250.
  if ((M+e)*(L*L+mark*mark)*250n**2n>=M*L*L*253n**2n) throw Error('tangent norm');
  const num=e*250n*L*L + (2n*M+e)*250n*mark**2n +
    4n*phys*253n*M*L + 4n*phys**2n*250n*M;
  const den=M*250n*L*L;
  if(100000n*num>=2293n*den)throw Error('comparison budget');
  return {upper:'2293/100000', exactComparison:[String(num),String(den)]};
}

function verifyReceipt(file, expected) {
  const fs=require('node:fs'),crypto=require('node:crypto');
  if(crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex')!==expected) {
    throw Error('different original receipt: '+file);
  }
}

module.exports={input,markerGradient,comparison,verifyReceipt,carrier,parent,first,chart,nodeReceipt,varianceReceipt};
if(require.main===module) {
  const [dir,manifest,receipt,variance]=process.argv.slice(2);
  const result={marker:markerGradient(),comparison:comparison()};
  if(dir) {
    if(!manifest||!receipt||!variance)throw Error('usage: [FIELD-DIR MANIFEST NODE0-RECEIPT VARIANCE-RECEIPT]');
    const d=input(dir,manifest);
    verifyReceipt(receipt,nodeReceipt);verifyReceipt(variance,varianceReceipt);
    result.controls=d.tags.at(-1);result.receipts=[nodeReceipt,varianceReceipt];
  }
  console.log(JSON.stringify(result));
}
