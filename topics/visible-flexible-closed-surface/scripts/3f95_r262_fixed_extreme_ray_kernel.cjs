'use strict';

// For a normalized material direction (p,q), the row vector is the
// outer product of time coefficients, 2*sign*R_h^T*(p*V+q*U), and
// the sum p*q_x*B'_r*F_k + q*B_r*F'_k. Here row.world already
// contains the leading scalar, sign, and actual inverse rotation.
// This kernel is an optional proposal metric, independent of whitening
// by the immutable physical g. All input rays must already use that g.
// Input rows are full signed Cartesian Rayleigh differentials.
// row.rad[j][b] times row.az[k][b], summed over b=0,1, represents both
// derivative terms, even when a particular evaluation has a zero factor.
const dot=(a,b,w)=>a.reduce((s,x,i)=>s+x*b[i]*(w?w[i]:1),0);
function gram(rows, weights) {
  const {time,angular,radial} = weights, n=radial.length;
  if (!rows.length || !n || !angular.length || !time.length ||
      [...angular,...time].some(x=>!(x>0) || !Number.isFinite(x))) throw Error('invalid diagonal kernel');
  let mass=0;
  for(let j=0;j<n;j++){
    if (!Number.isFinite(radial[j]) || radial[j]!==radial[(n-j)%n]) throw Error('radial kernel must be even');
    mass+=Math.abs(radial[j]);
  }
  // This is a floating-point check of caller-supplied PSD smoothing data,
  // not a directed certificate for the nonlinear geometry.
  for(let k=0;k<=Math.floor(n/2);k++){
    let eig=0;
    for(let j=0;j<n;j++)eig+=radial[j]*Math.cos(2*Math.PI*j*k/n);
    if(eig<-(16*n*Number.EPSILON)*mass)throw Error('negative radial multiplier');
  }
  for(const a of rows){
    if(a.time.length!==time.length||a.az.length!==angular.length||
      a.world.length!==3||!Number.isFinite(a.value)||a.index.length!==a.rad.length||
      a.index.some(x=>!Number.isInteger(x)||x<0||x>=n)||
      [...a.az,...a.rad].some(x=>x.length!==2)) throw Error('incompatible Rayleigh coordinates');
  }
  const matrix=Array.from(rows,()=>new Float64Array(rows.length));
  for(let i=0;i<rows.length;i++) {
    const a=rows[i];
    for(let j=0;j<=i;j++) {
      const b=rows[j], rt=[[0,0],[0,0]], at=[[0,0],[0,0]];
      for(let x=0;x<a.index.length;x++) for(let y=0;y<b.index.length;y++) {
        const h=radial[(a.index[x]-b.index[y]+n)%n];
        for(let p=0;p<2;p++) for(let q=0;q<2;q++)
          rt[p][q]+=a.rad[x][p]*h*b.rad[y][q];
      }
      for(let k=0;k<angular.length;k++) for(let p=0;p<2;p++) for(let q=0;q<2;q++)
        at[p][q]+=angular[k]*a.az[k][p]*b.az[k][q];
      let c=0;for(let p=0;p<2;p++)for(let q=0;q<2;q++)c+=rt[p][q]*at[p][q];
      const z=dot(a.world,b.world)*dot(a.time,b.time,time)*c;
      if (!Number.isFinite(z)) throw Error('nonfinite table');
      matrix[i][j]=z; matrix[j][i]=z;
    }
  }
  return matrix;
}
// For K=J*C*J^T, the affine model at a tentative update d minimizes
// ||d||_{C^-1}^2/(2*trust) + max_i (value_i + J_i*d). Its simplex
// dual maximizes w*value - trust*w*K*w/2. Reconstruct the physical
// coefficient update as -trust*C*J^T*w. The measured gap below belongs
// only to the supplied finite set of affine rows and this numerical kernel.
function solve(rows, matrix, trust, steps=10000, tolerance=1e-13) {
  if (!rows.length || !(trust>0) || !Number.isInteger(steps) || steps<1) throw Error('invalid dual parameters');
  const m=rows.length, r=rows.map(x=>x.value), w=new Float64Array(m);
  let begin=0;for(let i=1;i<m;i++)if(r[i]>r[begin])begin=i;
  w[begin]=1;
  let kx=Float64Array.from(matrix[begin],x=>trust*x), it=0;
  for(;it<steps;it++) {
    // Periodic reconstruction prevents accumulated rank-one update drift.
    if(it%128===0)kx=Float64Array.from(matrix, row=>trust*dot(row,w));
    let high=0,low=begin,minimum=Infinity,avg=0;
    for(let i=0;i<m;i++){
      const g=r[i]-kx[i];avg+=w[i]*g;
      if(g>r[high]-kx[high])high=i;
      if(w[i]>0 && g<minimum){minimum=g;low=i;}
    }
    const gap=r[high]-kx[high]-avg;
    if(gap<=tolerance)break;
    const variation=r[high]-kx[high]-minimum;
    const curvature=trust*(matrix[high][high]+matrix[low][low]-2*matrix[high][low]);
    const amount=curvature>0?Math.min(w[low],variation/curvature):w[low];
    if(!(amount>0) || high===low)break;
    w[low]-=amount;w[high]+=amount;
    for(let i=0;i<m;i++)kx[i]+=amount*trust*(matrix[i][high]-matrix[i][low]);
  }
  const sum=w.reduce((s,z)=>s+z,0);
  for(let i=0;i<m;i++) w[i]/=sum;
  kx=Float64Array.from(matrix, row=>trust*dot(row,w));
  const e=dot(w,kx)/2;
  const pred=r.map((x,i)=>x-kx[i]);
  const primal=e+pred.reduce((a,b)=>Math.max(a,b),-Infinity),dual=dot(w,r)-e;
  return {weights:Array.from(w),steps:it,predicted_peak:pred.reduce((a,b)=>Math.max(a,b),-Infinity),
    affine_primal:primal,affine_dual:dual,numerical_affine_gap:primal-dual};
}

function fixture(){
  let state=42;
  const rand=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/2**31-1;};
  const n=7,L=3,K=4,weights={time:[.5,.2,.8],angular:[.3,1,.4,.1],radial:[1,.2,.05,0,0,.05,.2]};
  const rows=Array.from({length:10},(_,i)=>({index:[i%n,(i+1)%n,(i+2)%n],
    time:Array.from({length:L},rand),world:Array.from({length:3},rand),
    rad:Array.from({length:3},()=>[rand(),rand()]),
    az:Array.from({length:K},()=>[rand(),rand()]),value:rand()/3+1}));
  const mat=gram(rows,weights);
  const factor=(a,r,k)=>{const j=a.index.indexOf(r);
    return j<0?0:a.rad[j][0]*a.az[k][0]+a.rad[j][1]*a.az[k][1];};
  let error=0;
  for(let i=0;i<rows.length;i++)for(let j=0;j<rows.length;j++){
    let v=0;
    for(let l=0;l<L;l++)for(let a=0;a<n;a++)for(let b=0;b<n;b++)
      for(let k=0;k<K;k++)for(let c=0;c<3;c++)
        v+=weights.radial[(a-b+n)%n]*weights.time[l]*weights.angular[k]*
          rows[i].time[l]*rows[j].time[l]*factor(rows[i],a,k)*factor(rows[j],b,k)*
          rows[i].world[c]*rows[j].world[c];
    error=Math.max(error,Math.abs(v-mat[i][j]));
  }
  const out=solve(rows,mat,3,40000,5e-14);
  if(error>2e-14 || out.numerical_affine_gap>1e-12 ||
     out.predicted_peak>=Math.max(...rows.map(x=>x.value)))throw Error('factorization or affine dual fixture');
  const co=Float64Array.from({length:L*n*K*3},rand);
  let fdError=0;
  for(const sign of [-1,1])for(const a of rows){
    const p=rand(),q=rand(), h=.2+rand(),cs=Math.cos(h),sn=Math.sin(h);
    const rotate=v=>[cs*v[0]-sn*v[1],sn*v[0]+cs*v[1],v[2]];
    const v=Array.from({length:3},rand),u=Array.from({length:3},rand);
    const base=rotate(v.map((x,c)=>p*x+q*u[c]));
    const deltaV=[0,0,0],deltaU=[0,0,0];
    let contraction=0;
    for(let l=0;l<L;l++)for(let j=0;j<a.index.length;j++)
      for(let k=0;k<K;k++)for(let c=0;c<3;c++){
        const z=co[((l*n+a.index[j])*K+k)*3+c]*a.time[l];
        const dv=a.rad[j][0]*a.az[k][0]*z,du=a.rad[j][1]*a.az[k][1]*z;
        deltaV[c]+=dv;deltaU[c]+=du;
        contraction+=2*sign*(p*v[c]+q*u[c])*(p*dv+q*du);
      }
    const dv=rotate(deltaV),du=rotate(deltaU),s=1/256;
    const energy=t=>sign*base.reduce((v0,x,i)=>v0+(x+t*(p*dv[i]+q*du[i]))**2,0);
    fdError=Math.max(fdError,Math.abs((energy(s)-energy(-s))/(2*s)-contraction));
  }
  if(fdError>1e-12)throw Error('signed physical differential');
  return {dense_coordinates:L*n*K*3,rows:rows.length,full_kernel_error:error,
    signed_physical_fd_error:fdError,numerical_affine_gap:out.numerical_affine_gap,
    initial_affine_peak:Math.max(...rows.map(x=>x.value)),predicted_peak:out.predicted_peak,
    nonlinear_scientific_accepts:0};
}
module.exports={gram,solve,fixture};
if(require.main===module){
  if(process.argv.length===2)console.log(JSON.stringify(fixture()));
  else{
    const {rows,weights,trust,steps,tolerance}=JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'));
    console.log(JSON.stringify(solve(rows,gram(rows,weights),trust,steps,tolerance)));
  }
}

