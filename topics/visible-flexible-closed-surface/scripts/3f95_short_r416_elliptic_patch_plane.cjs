"use strict";
const core=require("./3f95_short_r416_elliptic_normal_patches.cjs");
const {prepare,evaluate,watch,dot,space,basis}=core;
function plane(data,k,parent){
 const set=prepare(data,k),base=parent.coefficients,n=set.n;
 for(const group of set.rows)for(const s of group){
  s.j=evaluate(s,base).j;
  const src=s.cols;s.cols=[];
  for(const q of src)s.cols.push({i:q.i,p:q.p,n:[1,0,0]},{i:n+q.i,p:q.p,n:[0,1,0]});
 }
 let c=Array(2*n).fill(0),initial=set.rows.map(v=>watch(v,c)),before=initial,steps=[];
 for(let it=0;it<5;it++){
  const rows=[],pk=Math.max(...before.map(z=>z.gram)),n2=2*n;
  for(const s of set.rows.flat()){
   const v=evaluate(s,c),j=v.j,V=j[1],U=j[2],m=s.m,k0=m.F/m.E,d=m.G-k0*m.F;
   const h=dot(V,V)-m.E,b=dot(V,U)-m.F,l=dot(U,U)-m.G;
   const wt=.02+.98*(v.gram/pk)**3,ids=s.cols.map(q=>q.i);
   const J=s.cols.map(q=>{const a=2*q.p[1]*dot(q.n,V),b=q.p[1]*dot(q.n,U)+q.p[2]*dot(q.n,V),z=2*q.p[2]*dot(q.n,U);return [a/m.E,Math.SQRT2*(b-k0*a)/Math.sqrt(m.E*d),(z-2*k0*b+k0*k0*a)/d];});
   const r=[h/m.E,Math.SQRT2*(b-k0*h)/Math.sqrt(m.E*d),(l-2*k0*b+k0*k0*h)/d];
   for(let i=0;i<3;i++)rows.push([ids,J.map(z=>wt*1e6*z[i]),wt*1e6*r[i]]);
  }
  const h=Array(n2).fill(.003),b=Array(n2).fill(0);
  for(const [ids,v,r] of rows)for(let i=0;i<ids.length;i++){b[ids[i]]-=r*v[i];h[ids[i]]+=v[i]*v[i];}
  function mul(y){const z=y.map(v=>.003*v);for(const [ids,v] of rows){let a=0;for(let i=0;i<ids.length;i++)a+=v[i]*y[ids[i]];for(let i=0;i<ids.length;i++)z[ids[i]]+=a*v[i];}return z;}
  let step=Array(n2).fill(0),r=b.slice(),pre=r.map((v,i)=>v/h[i]),p=pre.slice(),rz=dot(r,pre);
  for(let it=0;it<180&&rz>1e-15;it++){const Ap=mul(p),a=rz/dot(p,Ap);for(let i=0;i<n2;i++){step[i]+=a*p[i];r[i]-=a*Ap[i];}pre=r.map((v,i)=>v/h[i]);const next=dot(r,pre);p=pre.map((v,i)=>v+(next/rz)*p[i]);rz=next;}
  let best=null;for(const a of [1,.6,.3,.15,.06,.02]){
   const h=c.map((q,i)=>q+a*step[i]),v=set.rows.map(g=>watch(g,h));const val=Math.max(...v.map((z,i)=>z.gram/before[i].gram));
   if(val<1&&v.every(z=>z.curv<9.033)&&(!best||val<best.val))best={val,a,h,v};
  }
  if(!best)break;c=best.h;before=best.v;steps.push([best.a,...before]);
 }
 return {initial,steps,last:before,c};
}
function corrected(data, solutions, xs, knot, phase) {
 const axes=space(),pos=Math.min(4,Math.max(0,4*phase/Math.PI)),i=Math.min(3,Math.floor(pos));
 const t=pos-i,blend=t**3*(10+t*(-15+6*t));
 const controls=axes.map((_,j)=>{
  function vector(k){const p=solutions[k],q=xs?xs[k].c:null;return p.directions[j].map((n,l)=>n*p.coefficients[j]+(q&&l<2?q[j+l*axes.length]:0));}
  const a=vector(i),b=vector(i+1);
  return a.map((v,j)=>(1.-blend)*v+blend*b[j]);});
 const rows=data.map(s=>({...s,j:s.js[knot],cols:basis(axes,s).map(([id,p])=>({i:id,n:controls[id],p}))}));
 return {parent:watch(rows,Array(axes.length).fill(0)),child:watch(rows,Array(axes.length).fill(1))};
}

function vectorTables(anchors,planar) {
 const n=space().length;
 return anchors.map((s,k)=>s.directions.map((v,j)=>v.map((w,a)=>
   w*s.coefficients[j]+(a<2?planar[k].c[a*n+j]:0))));
}
function physicalJets(parent, x, y, t, tables) {
 if(!(t>=0&&t<=Math.PI))throw Error("phase outside the accepted interval");
 const phase=4*t/Math.PI,k=Math.min(3,Math.floor(phase)),u=phase-k;
 const f=u**3*(10+u*(-15+6*u)),sg=x<0?-1:1,result=parent.map(z=>z.slice());
 for(const [i,phi] of basis(space(),{x:Math.abs(x),y})){
  const a=tables[k][i],b=tables[k+1][i];
  for(let coord=0;coord<3;coord++){
   const v=((1-f)*a[coord]+f*b[coord])*(coord===0?sg:1);
   for(let r=0;r<6;r++)result[r][coord]+=v*phi[r]*((r===1||r===4)?sg:1);
  }
 }
 return result;
}
function reproduce() {
 const {data,ts}=core.dataset(),selected=[],planar=[];
 const hash=values=>require("crypto").createHash("sha256").update(JSON.stringify(values)).digest("hex");
 for(let i=0;i<ts.length;i++){
  const s=core.solve(data,i),p=plane(data,i,s);
  selected.push(s);planar.push(p);
  console.log(JSON.stringify({phase:ts[i],normal_steps:s.steps.length,planar_steps:p.steps.length,
   normal:s.last,final:p.last,normal_control_sha:hash(s.coefficients),planar_control_sha:hash(p.c)}));
 }
 const tables=vectorTables(selected,planar),audit=core.auditDataset();
 for(let i=0;i<audit.ts.length;i++)console.log(JSON.stringify({phase:audit.ts[i],third:corrected(audit.data,selected,planar,i,audit.ts[i])}));
 console.log(JSON.stringify({physical_control_sha:hash(tables),basis_count:space().length,controls:"JSON.stringify of the complete five physical vector tables, in phase and basis order"}));
 return tables;
}
module.exports={plane,vectorTables,physicalJets,reproduce};
if(require.main===module)reproduce();
