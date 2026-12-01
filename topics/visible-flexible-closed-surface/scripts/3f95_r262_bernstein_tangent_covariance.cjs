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
function binomial(n,k) {
  let a=1n;
  for(let i=1;i<=k;i++)a=a*BigInt(n-i+1)/BigInt(i);
  return a;
}
// For centered independent Bernoulli bits, expand J in their orthonormal
// product basis. If V_m is the PSD covariance contribution of degree m,
// T_r = choose(d,r) [t(1-t)]^r E[Gram(delta^r J_Bin(d-r,t))]
// equals sum_{m>=r} choose(m,r) V_m: taking a mixed difference of r
// specified bits kills terms missing any of them, and its squared norm
// times [t(1-t)]^r preserves every remaining squared coefficient.
// Thus T1-T2+T3 = Cov + sum_{m>=4} choose(m-1,3) V_m.
// Either this or T1 may give the tighter gate. Degrees below 3 are exact.
function thirdOrderControls(adjacent) {
  const d=adjacent.length, top=Math.min(d,3), degree=d+top;
  let differences=adjacent;
  let out=B.elevate(covarianceControls(adjacent),degree);
  for(let order=2;order<=top;order++) {
    differences=differences.slice(1).map((a,i)=>a.map((x,j)=>I.sub(x,differences[i][j])));
    const term=Array.from({length:d+order+1},()=>[zero,zero,zero]);
    for(let k=0;k<differences.length;k++) {
      const j=k+order, w=I.rat(binomial(d,order)*binomial(d-order,k),binomial(d+order,j));
      term[j]=gram(differences[k]).map(x=>I.mul(w,x));
    }
    const rows=B.elevate(term,degree);
    out=out.map((m,j)=>m.map((x,k)=>order===2?I.sub(x,rows[j][k]):I.add(x,rows[j][k])));
  }
  return out;
}
// Compare the complete gates separately. Matrix upper bounds here are
// in Loewner order. The triples enclose the coefficients of the chosen
// comparison polynomial.
function compareLower(margin,upper) {
  const up=B.elevate(margin,upper.length-1);
  return up.map((m,j)=>m.map((v,k)=>I.sub(v,upper[j][k])));
}

// margin[i] encloses J_i^T J_i minus the requested lower target,
// including its actual value at the same material point and time.
function lowerControls(margin,adjacent,order=1) {
  if(margin.length!==adjacent.length+1) throw Error('time degree mismatch');
  if(order!==1&&order!==3)throw Error('choose first or third order');
  return compareLower(margin,order===1?covarianceControls(adjacent):thirdOrderControls(adjacent));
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
module.exports={covarianceControls,thirdOrderControls,lowerControls,wholeScalarBound};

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

function thirdFixture() {
  const dot=(v,w)=>v.reduce((s,x,j)=>s+x*w[j],0n);
  const gram=v=>[dot(v.slice(0,3),v.slice(0,3)),dot(v.slice(0,3),v.slice(3)),dot(v.slice(3),v.slice(3))];
  const diff=xs=>xs.slice(1).map((v,i)=>v.map((x,j)=>x-xs[i][j]));
  const w=(samples,d,k,m)=>samples[0].map((_,j)=>samples.reduce((sum,v,i)=>
    sum+binomial(d,i)*k**BigInt(i)*(m-k)**BigInt(d-i)*v[j],0n));
  const at=(a,t)=>{const mt=I.sub(I.rat(1),t);while(a.length>1)a=a.slice(1).map((v,i)=>v.map((x,j)=>I.add(I.mul(mt,a[i][j]),I.mul(t,x))));return a[0];};
  const psd=a=>a[0]>=0n&&a[2]>=0n&&a[0]*a[2]>=a[1]*a[1];
  let checked=0,exact=0,entries=0,strictImprovement=0;
  for(const d of [1,2,3,6,14,16,32])for(const cubic of [true,false]){
    const data=Array.from({length:d+1},(_,i)=>Array.from({length:6},(_,j)=>BigInt(cubic?
      (j-2)*i**3+(3-j)*i**2-i+j:(i**3*(j+2)+i*j*7+19)%29-14)));
    const rows=thirdOrderControls(diff(data).map(v=>v.map(x=>I.rat(x))));
    for(let k=0n;k<=8n;k++){
      const m=8n,mass=m**BigInt(d),scale=mass*mass,L=gram(w(data,d,k,m));
      const V=w(data.map(gram),d,k,m).map((v,j)=>mass*v-L[j]);
      let ds=data,q=[0n,0n,0n],first;
      for(let r=1;r<=Math.min(3,d);r++){
        ds=diff(ds);
        const f=binomial(d,r)*(k*(m-k))**BigInt(r)*m**BigInt(d-r);
        const T=w(ds.map(gram),d-r,k,m).map(v=>v*f);
        q=q.map((v,j)=>r===2?v-T[j]:v+T[j]);
        if(r===1)first=q;
      }
      const excess=q.map((v,j)=>v-V[j]);
      if(!psd(excess)||cubic&&excess.some(x=>x!==0n))throw Error('third order PSD');
      if(excess.every(x=>x===0n))exact++;
      const gain=first.map((v,j)=>v-q[j]);if(psd(gain)&&(gain[0]+gain[2])>0n)strictImprovement++;
      const box=at(rows,I.rat(k,m));
      for(let j=0;j<3;j++){
        if(box[j][0]*scale>q[j]*I.S||box[j][1]*scale<q[j]*I.S)throw Error('third comparison polynomial');
        entries++;
      }
      checked++;
    }
  }
  return {checked,exact,entries,strictImprovement};
}
if(require.main===module)console.log(JSON.stringify({first:fixture(),third:thirdFixture()}));

