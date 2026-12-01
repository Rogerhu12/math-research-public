'use strict';

const frozen=require('./3f95_short_waist_d2_frozen_first_temporal_vertex.cjs');
const numer=3n,denom=2048n;
function proof() {
  const marker=frozen.markerGradient(),first=frozen.comparison();
  // Adjacent full-gradient bounds use 4 times the original variance penalty.
  if(213n**2n*1000000n<=4n*113n*10000n**2n ||
     124n**2n*1000000n<=4n*38n*10000n**2n)throw Error('secant step bound');
  if(253n**2n*100000n<=(100000n+2293n)*250n**2n)throw Error('frozen tangent norm');
  const b=numer*337n,t=denom*10000n;
  // e=2293/100000 and 2 sqrt(1+e)<506/250.
  const num=2293n*250n*t*t+506n*100000n*b*t+250n*100000n*b*b;
  const den=100000n*250n*t*t;
  if(num*100000n>=2303n*den)throw Error('amplitude budget');
  return {marker,first,amplitude:'3/2048',adjacentDerivativeBounds:['213/10000','124/10000'],
    upper:'2303/100000',comparison:[String(num),String(den)]};
}

// This evaluates the exact recipe with interval arithmetic. Different sums of rounded
// coefficient values do not define the certified family. The fourth term is the
// physical co-rotating static ancestor, included by the original body evaluator.
function groupAtFraction(I,rows,i,x) {
  if(rows.length!==3||(i!==0&&i!==1)||x[0]<0||x[1]>1||
    rows.some(r=>r.length!==1365))throw Error('invalid nodal group or local phase');
  const {c,add,sub,mul,scale}=I;
  const S=mul(mul(mul(x,x),x),add(c(10),mul(x,add(c(-15),scale(6,x)))));
  return rows[0].map((v,j)=>{
    const a=c(rows[i][j]),b=c(rows[i+1][j]),base=c(v);
    return add(base,scale(Number(numer)/Number(denom),sub(add(a,mul(S,sub(b,a))),base)));
  });
}

function input(dir,manifest,nodeReceipt,varianceReceipt) {
  const fs=require('node:fs'),g=JSON.parse(fs.readFileSync(manifest));
  const d=frozen.input(dir,manifest);
  frozen.verifyReceipt(nodeReceipt,frozen.nodeReceipt);
  frozen.verifyReceipt(varianceReceipt,frozen.varianceReceipt);
  // The last group of frozen.input is c0; replace this exact group with groupAtFraction.
  return {body:d,temporal:g,replaceGroup:d.physical.length-1,amplitude:[3,2048]};
}

module.exports={proof,groupAtFraction,input};
if(require.main===module) {
  const [dir,manifest,node,variance]=process.argv.slice(2);
  if(dir){if(!variance)throw Error('usage: [FIELD-DIR MANIFEST NODE0-RECEIPT VARIANCE-RECEIPT]');
    input(dir,manifest,node,variance);}
  console.log(JSON.stringify(proof()));
}
