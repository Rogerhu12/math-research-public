'use strict';
const I = require('./3f95_r262_binary_interval.cjs');
const B = require('./3f95_r262_common_time_gram_controls.cjs');
const zero = I.rat(0);
function gram(row) {
  if (row.length!==6) throw Error('two three-component tangent columns required');
  const v=row.slice(0,3), u=row.slice(3);
  return [I.norm(v),I.dot(v,u),I.norm(u)];
}
// Let N be the sum of d independent Bernoulli(t) variables. In any
// material Rayleigh direction v set Y_i=J_i v. Tensorization of variance
// gives Var(Y_N) <= sum_k E[Var(Y_N | all bits except k)], by summing
// the ordinary scalar inequality over the three Euclidean components.
// Given the other bits have sum j, this conditional variance is
// t(1-t)|Y_(j+1)-Y_j|². The sum of the other bits is Bin(d-1,t).
// Now d*t(1-t)*B_(d-1,j-1) = j(d+1-j)/(d+1)*B_(d+1,j).
// This proves the matrix upper bound for every real t in [0,1].
// Summing its weights instead bounds it by d/4 times the largest
// adjacent squared operator norm in the same frozen material metric.
// Fixed spatial and material arguments throughout one application. Each
// adjacent difference is formed before interval-evaluating common terms.
function covarianceControls(adjacent) {
  const d=adjacent.length;
  if(!d) throw Error('positive time degree required');
  const controls=[[zero,zero,zero]];
  for(let j=1;j<=d;j++){
    const w=I.rat(BigInt(j)*BigInt(d+1-j),BigInt(d+1));
    controls.push(gram(adjacent[j-1]).map(x=>I.mul(w,x)));
  }
  controls.push([zero,zero,zero]);
  return controls;
}
// margin[i] encloses J_i^T J_i minus the requested lower target,
// including its actual value at the same material point and time.
function lowerControls(margin,adjacent) {
  if(margin.length!==adjacent.length+1) throw Error('time degree mismatch');
  const up=B.elevate(margin,margin.length), variance=covarianceControls(adjacent);
  return up.map((m,j)=>m.map((v,k)=>I.sub(v,variance[j][k])));
}
function spectralUpper(matrix) {
  const [a,b,c]=matrix;
  const tr=I.add(a,c);
  const gap=I.sqrt(I.add(I.sq(I.sub(a,c)),I.mul(I.rat(4),I.sq(b))));
  const eig=I.mul(I.rat(1,2),I.add(tr,gap));
  return eig[1]<tr[1]?eig[1]:tr[1]; // the matrix is a true Gram
}
function wholeScalarBound(whitenedDifferences){
  if(!whitenedDifferences.length)throw Error('positive time degree required');
  const hi=whitenedDifferences.reduce((z,d)=>{const v=spectralUpper(gram(d));return z>v?z:v;},0n);
  return I.mul(I.rat(whitenedDifferences.length,4),[0n,hi])[1];
}
module.exports={covarianceControls,lowerControls,wholeScalarBound};

function fixture() {
  const choose=(n,k)=>{let a=1n;for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);return a;};
  const dot=(v,w)=>v.reduce((s,a,i)=>s+a*w[i],0n);
  const tensor=v=>[dot(v.slice(0,3),v.slice(0,3)),dot(v.slice(0,3),v.slice(3)),dot(v.slice(3),v.slice(3))];
  const weights=(d,k,m)=>Array.from({length:d+1},(_,i)=>choose(d,i)*k**BigInt(i)*(m-k)**BigInt(d-i));
  const moments=(rows,w)=>rows[0].map((_,j)=>rows.reduce((s,v,i)=>s+w[i]*v[j],0n));
  const at=(c,t)=>{const omt=I.sub(I.rat(1),t);while(c.length>1)c=c.slice(1).map((r,i)=>r.map((v,j)=>I.add(I.mul(omt,c[i][j]),I.mul(t,v))));return c[0];};
  let boxes=0,exact=0,equal=0;
  for(const d of [1,2,7,14,16,32])for(const affine of [true,false]) {
    const samples=Array.from({length:d+1},(_,i)=>Array.from({length:6},(_,j)=>BigInt(
      affine?2*i*(j-2)+j+3:((i*i*(j+1)+i*11+j*3+7)%23)-11)));
    const diffs=samples.slice(1).map((v,i)=>v.map((x,j)=>x-samples[i][j]));
    const upper=covarianceControls(diffs.map(v=>v.map(z=>I.rat(z))));
    for(let k=0n;k<=8n;k++){
      const m=8n, mass=m**BigInt(d), scale=mass*mass, w=weights(d,k,m);
      const linear=moments(samples,w), mixed=moments(samples.map(tensor),w);
      const exactVariance=tensor(linear).map((v,j)=>mass*mixed[j]-v);
      const upperNumer=moments(diffs.map(tensor),weights(d-1,k,m))
        .map(v=>v*BigInt(d)*k*(m-k)*m**BigInt(d-1));
      const err=upperNumer.map((v,j)=>v-exactVariance[j]);
      if(err[0]<0n||err[2]<0n||err[0]*err[2]<err[1]*err[1])throw Error('exact covariance order');
      if(affine&&err.some(v=>v!==0n))throw Error('affine sharpness');
      const enc=at(upper,I.rat(k,m));
      for(let j=0;j<3;j++) {
        if(enc[j][0]*scale>upperNumer[j]*I.S||enc[j][1]*scale<upperNumer[j]*I.S)throw Error('directed convolution');
        boxes++;
      }
      exact++;if(err.every(x=>x===0n))equal++;
    }
  }
  return {exact_rational_psd_cases:exact,exact_equalities:equal,directed_entries:boxes};
}
if(require.main===module)console.log(JSON.stringify(fixture()));
