'use strict';
// Exact rational point oracles for the new packed polynomial-ball arithmetic.
const p=require('./certified_signed_polynomial.cjs');
const {Q}=require('./keep_macro_variable_anisotropy.cjs');
const q=(n,d=1n)=>new Q(n,d),Z=q(0n),O=q(1n);
const cmul=(a,b)=>[a[0].mul(b[0]).sub(a[1].mul(b[1])),a[0].mul(b[1]).add(a[1].mul(b[0]))];
function value(input,t,z,center=false){
 let answer=[Z,Z];
 const {degree,order,parity}=input;
 for(let j=0;j<=degree;j++)for(let k=-order;k<=order;k++){
  let power=[O,Z];for(let n=0;n<Math.abs(k);n++)power=cmul(power,k<0?[z[0],z[1].neg()]:z);
  const index=j*(2*order+1)+k+order;
  const coefficient=center?q(input.a[index],p.SCALE):q(...input.words[index]);
  let v=coefficient;for(let n=0;n<j;n++)v=v.mul(t);
  let term=[power[0].mul(v),power[1].mul(v)];if(parity)term=[term[1].neg(),term[0]];
  answer=answer.map((a,i)=>a.add(term[i]));
 }
 if(answer[1].cmp(Z)!==0)throw Error('Independent oracle has an imaginary part');
 return answer[0];
}
let seed=19371;
function random(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;}
function input(degree,order,parity,large=false){
 const words=Array((degree+1)*(2*order+1)).fill(null);
 for(let j=0;j<=degree;j++)for(let k=0;k<=order;k++){
  const m=j*(2*order+1)+order;
  const n=(parity&&k===0)?0n:BigInt(Number(random()%23)-11)*(large?1n<<170n:1n);
  const d=BigInt(1+random()%17);
  words[m+k]=[n,d];words[m-k]=[BigInt(parity?-1:1)*n,d];
 }
 return {degree,order,parity,words};
}
const ball=a=>p.fromRationals(a.degree,a.order,a.parity,a.words);
const z=[q(3n,5n),q(4n,5n)],samples=[q(0n),q(2n,7n),q(1n)],count=64;
let checks=0;
for(let n=0;n<count;n++){
 const a=input(n%7,n%5,n%2,n===count-1),b=input((n+2)%6,(n+3)%5,(n>>1)%2,n===count-1);
 const A=ball(a),B=ball(b),C=p.mul(A,B),upper=p.bound(C);
 const d=p.differentiateInput(a.degree,a.order,a.parity,a.words,'radial'),D=ball(d);
 for(const t of samples){
  const trueProduct=value(a,t,z).mul(value(b,t,z)),centerProduct=value(C,t,z,true);
  if(trueProduct.sub(centerProduct).abs().cmp(q(C.error,p.SCALE))>0)throw Error('Packed multiplication enclosure failed');
  if(trueProduct.abs().cmp(q(upper,p.SCALE))>0)throw Error('Full Bernstein-Wiener bound failed at an exact point');
  if(value(d,t,z).sub(value(D,t,z,true)).abs().cmp(q(D.error,p.SCALE))>0)throw Error('Input derivative enclosure failed');
  checks+=3;
 }
 if(A.parity===B.parity){
  const C=p.sub(A,B),range=p.range(C);
  for(const t of samples){const v=value(a,t,z).sub(value(b,t,z));if(v.cmp(q(range[0],p.SCALE))<0||v.cmp(q(range[1],p.SCALE))>0)throw Error('Signed range failed');checks++;}
 }
 for(const end of [0,1]){
  const E=p.endpoint(A,end),v=value(a,q(BigInt(end)),z);
  if(v.sub(value(E,Z,z,true)).abs().cmp(q(E.error,p.SCALE))>0)throw Error('Endpoint enclosure failed');checks++;
 }
}
const fs=require('node:fs'),crypto=require('node:crypto');
const digest=file=>crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
const answer={arithmetic:'exact rational comparisons against integer balls',cases:count,checks,
 scale_bits:Number(p.BITS),source_sha256:digest(require.resolve('./certified_signed_polynomial.cjs')),
 verification_source_sha256:digest(__filename),whole_shoulder_certificate:false};
process.stdout.write(JSON.stringify(answer,null,2)+'\n');
