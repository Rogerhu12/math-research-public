// q151 • H150, h=0.6 mm, 24 radial orders. Run: node <this file>.
// Registered q151_ritz.py 9d46ca76... : Grid nr=16, nt=128, width=.05D,
// two real columns Re(Y_lm(theta,0)) cos(mu), sin(mu) without sqrt(2).
// Only spherical-harmonic geometry. No material field or contact trials.
function requireThat(ok) {
  if (!ok) throw new Error('Inconsistent derivative envelope');
}

function rings() {
  const pi=Math.PI, R=.295, L=1.9162102857354486, D=(2.9798748+2.98005629)/2;
  const W=.06395095586840946;
  const z=[-.8611363115940526,-.3399810435848563,.3399810435848563,.8611363115940526];
  const w=[.3478548451374538,.6521451548625461,.6521451548625461,.3478548451374538];
  function cap(t) {
    // Composite Gauss integration of the same cap arclength used by Grid.
    let a=0;
    for(let k=0;k<24;k++) for(let j=0;j<4;j++) {
      let x=t*(k+.5+.5*z[j])/(24*R);
      let slope=W*(30*x-20*x**3+6*x**5)/16;
      a+=w[j]*Math.hypot(1,slope);
    }
    return t*a/48;
  }
  const half=cap(R)+L;
  function rule(b,n,extra) {
    const knots=[...Array.from({length:n+1},(_,i)=>b*i/n),...extra].sort((a,b)=>a-b);
    const a=[];
    for(let k=1;k<knots.length;k++) for(let u of z)
      a.push(.5*(knots[k]+knots[k-1]+u*(knots[k]-knots[k-1])));
    return a;
  }
  const shoulder=rule(L,16,[half-.1*D,half-.15*D].filter(e=>e>0&&e<L)).map(q=>half-q);
  const angles=[];
  for(let side of [1,-1]) for(let d of [...shoulder,...rule(R,3,[]).map(cap)])
    angles.push(pi/2+side*pi/(2*half)*(d-half));
  requireThat(angles.length===168);
  return angles;
}

// At longitude zero the azimuthally even and odd real jets decouple.
// The entries are (gradient, spherical covariant Hessian), in an
// orthonormal meridian/latitude basis; off-diagonal is stored once.
function sectors(t, ladder, valuesOnly=false) {
  const x=Math.cos(t), s=Math.sin(t), cot=x/s;
  const rows=Array.from({length:52},()=>Array(53));
  let y=[1/Math.sqrt(4*Math.PI),0,0];
  for(let m=0;m<=51;m++) {
    if(m) {
      const a=-Math.sqrt((2*m+1)/(2*m));
      y=[a*s*y[0],a*(x*y[0]+s*y[1]),a*(-s*y[0]+2*x*y[1]+s*y[2])];
    }
    let f=y, u=[0,0,0];
    for(let l=m;l<=51;l++) {
      if(l>m) {
        const a=Math.sqrt((4*l*l-1)/(l*l-m*m));
        const b=Math.sqrt((2*l+1)*((l-1)**2-m*m)/((2*l-3)*(l*l-m*m)));
        const v=[x*f[0],-s*f[0]+x*f[1],-x*f[0]-2*s*f[1]+x*f[2]];
        const g=v.map((el,i)=>a*el-b*u[i]);
        u=f;
        f=g;
      }
      rows[l][m]=f;
    }
  }
  return Array.from({length:29},(_,m)=>Array.from({length:24},(_,j)=>{
    const l=m+j;
    let [h,d,dd]=rows[l][m];
    if(valuesOnly) return h;
    if(ladder) {
      // Independent derivative via ladder identity, then spherical Laplacian.
      const above=l===m ? 0 : rows[l][m+1][0];
      d=m*cot*h+Math.sqrt((l-m)*(l+m+1))*above;
      dd=-cot*d+(m*m/(s*s)-l*(l+1))*h;
    }
    return [[d,dd,cot*d-m*m*h/(s*s)],[m*h/s,m*(d-cot*h)/s]];
  }));
}

const square=(n,f)=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>f(i,j)));
function moment(v,part,lo,hi) {
  const n=3-part;
  const a=square(n,()=>0);
  for(let m=lo;m<=hi;m++) for(let y of v[m])
    for(let i=0;i<n;i++) for(let j=0;j<n;j++) a[i][j]+=y[part][i]*y[part][j];
  return a;
}

function positive(a) {
  const n=a.length;
  for(let i=0;i<n;i++) {
    if(!(a[i][i]>0)) return false;
    for(let j=i+1;j<n;j++) for(let k=i+1;k<n;k++)
      a[j][k]-=a[j][i]*a[i][k]/a[i][i];
  }
  return true;
}
function bisection(A,B) {
  let lo=0, hi=512;
  const test=t=>positive(square(A.length,(i,j)=>t*A[i][j]-B[i][j]));
  requireThat(test(hi));
  for(let step=0;step<65;step++) {
    const mid=(lo+hi)/2;
    if(test(mid)) hi=mid; else lo=mid;
  }
  return hi;
}
function jacobi(A,B) {
  // Cholesky whitening, then plane rotations. No bisection or inertia test.
  const n=A.length;
  const L=square(n,()=>0);
  for(let i=0;i<n;i++) for(let j=0;j<=i;j++) {
    let x=A[i][j];
    for(let k=0;k<j;k++) x-=L[i][k]*L[j][k];
    L[i][j]=i===j ? Math.sqrt(x) : x/L[j][j];
    requireThat(Number.isFinite(L[i][j]));
  }
  function solveTranspose(M) {
    let out=square(n,()=>0);
    for(let i=0;i<n;i++) for(let j=0;j<n;j++) {
      let x=M[i][j];
      for(let k=0;k<i;k++) x-=L[i][k]*out[j][k];
      out[j][i]=x/L[i][i];
    }
    return out;
  }
  let H=solveTranspose(solveTranspose(B));
  for(let it=0;it<32;it++) {
    let p=0,q=1;
    for(let i=0;i<n;i++) for(let j=i+1;j<n;j++)
      if(Math.abs(H[i][j])>Math.abs(H[p][q])) [p,q]=[i,j];
    if(Math.abs(H[p][q])<1e-16) break;
    let a=H[p][p],b=H[p][q],d=H[q][q];
    let u=.5*Math.atan2(2*b,d-a),c=Math.cos(u),s=Math.sin(u);
    for(let i=0;i<n;i++) if(i!==p&&i!==q) {
      let z=H[i][p],w=H[i][q];
      H[p][i]=H[i][p]=c*z-s*w;
      H[q][i]=H[i][q]=s*z+c*w;
    }
    H[p][p]=a*c*c-2*b*s*c+d*s*s;
    H[q][q]=a*s*s+2*b*s*c+d*c*c;
    H[p][q]=H[q][p]=0;
  }
  return Math.max(...H.map((r,j)=>r[j]));
}

function compare() {
  const angles=rings();
  let result=[];
  for(let [lo,hi] of [[21,24],[25,28],[21,28]]) for(let part of [0,1]) {
    const values=angles.map((t,i)=>{
      const ratio=(v,method)=>method(moment(v,part,0,20),moment(v,part,lo,hi));
      return [ratio(sectors(t,false),bisection),ratio(sectors(t,true),jacobi)];
    });
    let first=Math.max(...values.map(x=>x[0]));
    let repeat=Math.max(...values.map(x=>x[1]));
    let delta=Math.max(...values.map(x=>Math.abs(x[0]-x[1])));
    requireThat(delta<1e-10);
    const maxima=values.flatMap(([v],i)=>Math.abs(v-first)<1e-10?[i]:[]);
    result.push({lo,hi,part,first,repeat,delta,maxima});
  }
  return {rings:angles.length,low_m:[0,20],radial_orders:24,result};
}

// Positive unit patch weights give an upper estimate without assuming
// cancellation between different longitudes or within an angular row.
function patch(angle) {
  const theta=rings().slice(0,84).filter(t=>t<=angle);
  requireThat(theta.length===16);
  const rows=theta.map(t=>{
    const values=sectors(t,false,true);
    const norm=(lo,hi)=>Math.hypot(...values.slice(lo,hi+1).flat());
    return {theta:t,m21_24:norm(21,24),m25_28:norm(25,28),m21_28:norm(21,28)};
  });
  // For the independent check P_l^m is evaluated by the hypergeometric
  // polynomial in (1-cos(t))/2. The sums are short near this pole.
  function independent(t,l,m) {
    let c=Math.sqrt((2*l+1)/(4*Math.PI));
    for(let j=1;j<=m;j++) c*=Math.sqrt((l+j)*(l+1-j))/(2*j);
    let term=1,sum=1;
    for(let j=1;j<=l-m;j++) {
      term*=(m-l+j-1)*(m+l+j)*Math.sin(t/2)**2/((m+j)*j);
      sum+=term;
    }
    return (-Math.sin(t))**m*c*sum;
  }
  let discrepancy=0;
  for(let t of theta) {
    const values=sectors(t,false,true);
    for(let m=21;m<=28;m++) for(let j=0;j<24;j++) {
      const y=independent(t,m+j,m), y0=values[m][j];
      discrepancy=Math.max(discrepancy,Math.abs(y-y0)/Math.max(Math.abs(y0),1e-300));
    }
  }
  requireThat(discrepancy<1e-10);
  const peaks=Object.fromEntries(['m21_24','m25_28','m21_28'].map(k=>[k,Math.max(...rows.map(x=>x[k]))]));
  return {max_relative_difference:discrepancy,peaks,rows};
}

// Scalar observations copied from the signed angular_pose_evidence.observed
// field of the source below. They refer to the same six control rows.
function normalize(patchResult,angle) {
  const saved={
    "source": [
      "results/runs/48506522938/extension-1-read-H060-F51-615-committed-paired-work-and-spline-observations/output/actual_H060_mobile_F51_accepted_fields_and_compensated_material_work.json",
      "5162be1947c4e136f9b5fc3b5f352d9431eaa285a8d0e96da162b0e28c52e2cf"
    ],
    "angle": 0.21169035628397856,
    "low": [
      3.3180197749053338e-15,
      3.3180197749053338e-15,
      3.3180197749053338e-15,
      3.3180197762929224e-15,
      3.3180197850327664e-15,
      3.3180197851724902e-15
    ],
    "norm": [
      2.543102123723992,
      2.5388704597011738,
      2.4851224137948345,
      14.858708131233852,
      14.867100188377128,
      21.018223471578743
    ],
    "high": [
      1.4357924714678716e-22,
      1.4357924714678716e-22,
      1.4357924714678716e-22,
      2.3208548816718955e-18,
      2.0130811798041414e-18,
      1.2620303004741643e-18
    ],
    "lever": [
      1,
      1,
      1,
      307.90230041329596,
      310.78534791408464,
      110.55079140573825
    ],
    "previous": 0.00020371313103097392
  };
  requireThat(Math.abs(angle-saved.angle)<1e-14);
  const peak=patchResult.peaks.m21_28*(1+1e-10);
  const rows=saved.norm.map((n,i)=>{
    const d=saved.low[i]+saved.high[i]+saved.lever[i]*peak;
    const r=d/n;
    requireThat(r>=0 && r<1);
    return {i,d,previous_formula:2*r,angle_estimate:2*Math.sin(.5*Math.asin(r))};
  });
  return {saved,rows,peak_with_numerical_margin:peak,
          original_formula_with_discrete_rings:Math.hypot(...rows.map(x=>x.previous_formula)),
          normalized_operator_envelope:Math.hypot(...rows.map(x=>x.angle_estimate))};
}

function fullDegreeRatios(lo,hi) {
  function sums(a,b) {
    const v=[0,0,0];
    for(let l=a;l<=b;l++) {
      let mu=l*(l+1);
      [mu,mu*mu,mu*(mu-2)].forEach((x,i)=>v[i]+=(2*l+1)*x);
    }
    return v;
  }
  const base=sums(1,20);
  return sums(lo,hi).map((c,i)=>c/base[i]);
}

function evaluate() {
  const angle=Math.PI*.1*(2.9798748+2.98005629)/(4*(1.9162102857354486+.295));
  const upper_patch=patch(angle);
  return {schema:"q151-H060-harmonic-jets-and-patch-values-v1",
          jets:compare(),unrestricted_degrees_21_to_51:fullDegreeRatios(21,51),
          cap_angle_upper:angle,upper_patch,pose:normalize(upper_patch,angle),
          old_pose_weights_recovered:false,old_stiffness_recovered:false,
          actual_original_bulk_force_bound:null,new_physical_integrations:0};
}

console.log(JSON.stringify(evaluate(),null,2));
