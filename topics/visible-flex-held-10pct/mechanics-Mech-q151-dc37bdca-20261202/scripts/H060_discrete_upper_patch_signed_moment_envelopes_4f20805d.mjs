import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
// Conditional high-m estimates on the 16 actual K24 polar rings.
// Usage and SHA-256 identities are in the accompanying note.
function assess(grid, doc) {
  function ok(v, s="unexpected signed input") { if (!v) throw new Error(s); }
  const {pose} = doc, rows = grid.upper_patch.rows, N = rows.length;
  ok(N===16 && pose.moments.length===7 && !pose.original_weights_recovered);
  const edge = Math.sin(grid.cap_angle_upper/2);
  const x = rows.map(v => (Math.sin(v.theta/2)/edge)**2);
  ok(x.every(t=>t>0 && t<1) && new Set(x).size===N);
  const P = x.map(t=>Array.from({length:7},(_,k)=>t**k));
  const bounds=pose.moments.map((m,k)=>{
    ok(m.k===k && m.average.length===3 && m.sensitivity.length===3);
    const a = m.average, w = m.sensitivity;
    ok(w.every(v=>v>=0 && Number.isFinite(v)));
    const lo = Math.max(0,...a.map((v,i)=>v-w[i]-2e-13));
    const hi = Math.min(1,...a.map((v,i)=>v+w[i]+2e-13));
    ok(lo<=hi && hi<=1 && (k || hi===1), "incompatible moment budgets");
    return k ? [lo,hi] : [1,1];
  });
  // Search small-dimensional signed monomial majorants. A candidate is
  // evaluated on ALL rings regardless of its interpolation residual.
  function* combinations(n,k,start=0,a=[]) {
    if (!k) { yield a; return; }
    for(let i=start;i<=n-k;i++) yield* combinations(n,k-1,i+1,[...a,i]);
  }
  const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
  const l1=a=>a.reduce((s,v)=>s+Math.abs(v),0);
  function solve(A,y) {
    const n=A.length, a=A.map((r,i)=>[...r,y[i]]);
    for(let j=0;j<n;j++) {
      let h=j;
      for(let k=j+1;k<n;k++) if(Math.abs(a[k][j])>Math.abs(a[h][j])) h=k;
      if(Math.abs(a[h][j])<1e-11) return null;
      [a[h],a[j]]=[a[j],a[h]];
      for(let i=j+1;i<n;i++) {
        const f=a[i][j]/a[j][j];
        for(let k=j+1;k<=n;k++) a[i][k]-=f*a[j][k];
      }
    }
    const z=Array(n).fill(0);
    for(let i=n-1;i>=0;i--) {
      let q=a[i][n];
      for(let k=i+1;k<n;k++) q-=z[k]*a[i][k];
      z[i]=q/a[i][i];
    }
    return z;
  }
  function envelope(key) {
    const b=rows.map(r=>r[key]), peak=Math.max(...b);
    ok(peak>0 && b.every(v=>v>=0));
    const y=b.map(v=>v/peak);
    let best=null;
    const history=[];
    for(let degree=0;degree<=6;degree++) {
      for(let k=0;k<=degree;k++) {
        if(k===0 && degree) continue;
        for(let indices of combinations(degree?degree-1:0,k?k-1:0)) {
          const terms=degree?[0,...indices.map(j=>j+1),degree]:[0];
          for(let active of combinations(N,terms.length)) {
            const A=active.map(i=>terms.map(j=>P[i][j]));
            const values=solve(A,active.map(i=>y[i]));
            if(!values || l1(values)>2e5) continue;
            let c=Array(7).fill(0);
            terms.forEach((j,i)=>c[j]=values[i]);
            // Correct for negative interpolation slack and numerical sensitivity.
            const error=2e-12*(1+l1(c));
            const miss=Math.max(0,...P.map((v,i)=>y[i]-dot(c,v)));
            c[0]+=miss+2*error;
            const upper=dot(c,bounds.map((r,i)=>r[+(c[i]>=0)]))+error;
            if(best && upper>=best.upper) continue;
            best={upper,c,active,terms,miss,error};
          }
        }
      }
      history.push(peak*best.upper*(1+1e-10));
    }
    const {c,error}=best;
    const slack=x.map((t,i)=>c.reduceRight((acc,v)=>acc*t+v,0)-y[i]);
    const cross=slack.map((v,i)=>Math.abs(v-(dot(c,P[i])-y[i])));
    const mid=c.map((v,i)=>v*(bounds[i][1]+bounds[i][0])/2);
    const radius=c.map((v,i)=>Math.abs(v)*(bounds[i][1]-bounds[i][0])/2);
    const upperFromCenter=[...mid,...radius].sort((a,b)=>Math.abs(a)-Math.abs(b)).reduce((s,v)=>s+v,0);
    ok(Math.min(...slack)>0 && Math.max(...cross)<error && best.upper>0 &&
       upperFromCenter<=best.upper && Math.abs(best.upper-upperFromCenter)<2*error,
       "row or moment recheck failed");
    return {peak,normalized_majorant:c,normalized_slack_by_ring:slack,
            dot_vs_Horner_max:Math.max(...cross),scaled_budget_from_center:upperFromCenter,
            search:best,by_degree:history,old_single_power:pose.best[key].norm,
            bound:history.at(-1)};
  }
  const groups=Object.fromEntries(["m21_24","m25_28","m21_28"].map(k=>[k,envelope(k)]));
  const a=grid.pose.saved;
  const rowsByGroup={};
  for(let [key,item] of Object.entries(groups)) {
    const rows=a.norm.map((n,i)=>{
      const d=a.low[i]+a.high[i]+a.lever[i]*item.bound;
      ok(d<n);
      // A chord bounds the difference between normalized rows. Here the
      // full low/current discrepancy is charged even for a single high band.
      return 2*Math.sin(Math.asin(d/n)/2);
    });
    rowsByGroup[key]={rows,norm:Math.hypot(...rows)};
  }
  return {schema:"q151-discrete-polar-upper-estimates-v1",support:x,
          signed_moment_ranges:bounds,groups,rowsByGroup,
          previous_discrete:grid.pose.normalized_operator_envelope,
          previous_power:pose.norm,original_high_columns_recovered:false,
          original_4113_column_force_upper:null,stationarity_decision:null,
          new_material_integrations:0};
}
function witness(result,grid){const {support:x,signed_moment_ranges:r,groups}=result;
 const rows=grid.upper_patch.rows;
 let data={};
 for(let [key,u] of Object.entries(groups)){
 const ix=u.search.active,c=u.search.c,high=c.map((z,i)=>r[i][+(z>=0)]),s=ix.map(i=>x[i]);
 // Inverse Vandermonde by Lagrange polynomials in moment space.
 const w=s.map((t,k)=>{
 let poly=[1];s.forEach((v,i)=>{if(i!==k)poly=[...poly,0].map((a,j)=>((poly[j-1]||0)-v*a)/(t-v))});
 return poly.reduce((a,b,i)=>a+b*high[i],0)});
 const m=r.map((_,i)=>w.reduce((a,b,k)=>a+b*s[k]**i,0));
 const violation=Math.max(0,...m.map((v,k)=>Math.max(r[k][0]-v,v-r[k][1])));
 const q=w.reduce((a,b,k)=>a+b*rows[ix[k]][key],0);
 if(Math.min(...w)<=0||violation>1e-12||u.bound<q)throw Error("inconsistent primal")
 data[key]={ix,w,m,violation,q,gap:(u.bound-q)/u.bound};
 }
 return data}
const files=[
  [
    "results/source_receipts/H060_nested_harmonic_derivative_and_cap_row_envelopes_4f20805d.json",
    "ee3f26878b9de6cbbc383847d74343018c3d5499f6b39d5609e6220f1b0c0379"
  ],
  [
    "results/runs/48516460140/extension-1-inspect-H060-M28-H080-M20-common-matrix-and-low-patch-moments/output/H060_low_moments_on_original_M20.json",
    "73a1c2359e990c476f21c20987bf863dc86128c0050c110889845679793a2606"
  ]
];
const data=files.map(([path,digest])=>{
  const b=readFileSync(path);
  if(createHash("sha256").update(b).digest("hex")!==digest) throw new Error(path);
  return JSON.parse(b);
});
const report=assess(...data);
console.log(JSON.stringify({...report,files,witness:witness(report,data[0])},null,2));
