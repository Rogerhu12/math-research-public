'use strict';
// Full moving-initial Gram differential. This module returns a direction only.
// Every nonlinear metric, curvature, reach and material guard remains external.
const dot=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];return s;};
const norm=a=>Math.sqrt(dot(a,a));
function local(y,z,freeInitial=true){
 const V=y.subarray(3,6),U=y.subarray(6,9),v=z.subarray(3,6),u=z.subarray(6,9);
 const A=dot(V,V),B=dot(V,U),C=dot(U,U),E=dot(v,v),F=dot(v,u),G=dot(u,u);
 const f=F/E,S=G-F*f,H=B-A*f,K=C-2*B*f+A*f*f;
 if(!(E>0&&S>0))throw Error('nonimmersed actual initial metric');
 const a=Math.SQRT2/Math.sqrt(E*S);
 const residual=new Float64Array([A/E-1,a*H,K/S-1]);
 const J=[
  [1/E,0,0,-A/(E*E),0,0],
  [-a*f,a,0,a*(A*f/E-.5*H*(1/E+f*f/S)),a*(-A/E+H*f/S),-.5*a*H/S],
  [f*f/S,-2*f/S,1/S,(2*H*f/E-K*f*f/S)/S,(-2*H/E+2*K*f/S)/S,-K/(S*S)]
 ];
 const cov=new Float64Array(36);
 for(let r=0;r<3;r++)for(let w=0;w<3;w++){
  const q=J[r],i=12*r;
  cov[i+w]=2*q[0]*V[w]+q[1]*U[w];
  cov[i+3+w]=q[1]*V[w]+2*q[2]*U[w];
  cov[i+6+w]=freeInitial?2*q[3]*v[w]+q[4]*u[w]:0;
  cov[i+9+w]=freeInitial?q[4]*v[w]+2*q[5]*u[w]:0;
 }
 return {residual,cov};
}
function markRows(g,P){
 const n=g.b[0].length/6,h=g.time[0].length,N=3*n*h,alt=new Float64Array(n);
 if(!g.label||g.label.length!==4)throw Error('four actual material labels required');
 for(let j=0;j<4;j++){const B=P.getB(g,g.label[j]);for(let f=0;f<n;f++)alt[f]+=(j%2?-1:1)*B[f]/4;}
 const out=[];
 for(const t of [0,g.time.length-1])for(let w=0;w<3;w++){
  const row=new Float64Array(N);
  for(let k=0;k<h;k++)for(let f=0;f<n;f++)row[3*(k*n+f)+w]=g.time[t][k]*alt[f];
  out.push(row);
 }return out;
}
function euclideanRows(rows){
 const out=[];
 for(const raw of rows){
  const q=Float64Array.from(raw),before=norm(q);
  for(let pass=0;pass<2;pass++)for(const r of out){const a=dot(q,r);for(let i=0;i<q.length;i++)q[i]-=a*r[i];}
  const size=norm(q);if(!(size>1e-12*before&&before>0))throw Error('singular original material equality');
  for(let i=0;i<q.length;i++)q[i]/=size;out.push(q);
 }return out;
}
function referenceSamples(grids,metricIdentity){
 if(typeof metricIdentity!=='string'||!metricIdentity.length)throw Error('explicit immutable metric definition required');
 return grids.map(g=>({metric:metricIdentity,time:0,positions:g.pos.map(p=>Array.from(p)),
  jets:g.y[0].map(y=>Float64Array.from(y))}));
}
function make(grids,P,options={}){
 if(!grids.length)throw Error('complete original grids required');
 const n=grids[0].b[0].length/6,nt=grids[0].time[0].length,N=3*n*nt;
 let records=0;const parts=[],extras=options.rows||[],fixed=options.references!==undefined;
 if(fixed&&(!Array.isArray(options.references)||options.references.length!==grids.length||
    typeof options.metricIdentity!=='string'||!options.metricIdentity.length))
  throw Error('one immutable reference per complete material grid is required');
 for(let ig=0;ig<grids.length;ig++){const g=grids[ig],reference=fixed?options.references[ig]:null;
  if(fixed){
   if(reference.metric!==options.metricIdentity||reference.time!==0||
      reference.positions.length!==g.pos.length||reference.jets.length!==g.b.length)
    throw Error('foreign immutable metric reference');
   for(let j=0;j<g.pos.length;j++){
    if(reference.jets[j].length!==18||reference.positions[j].length!==g.pos[j].length||
       g.pos[j].some((x,k)=>x!==reference.positions[j][k]))
     throw Error('reference uses different actual material coordinates');
   }
  }
  if(g.b[0].length/6!==n||g.time[0].length!==nt||g.y.length!==g.time.length)throw Error('different coefficient coordinates');
  const count=g.b.length,times=g.time.length,start=fixed?0:1,part={g,count,times,start,offset:records};
  part.basis=new Float64Array(2*n*count);
  for(let j=0;j<count;j++){const B=P.getB(g,j);for(let f=0;f<n;f++){
   part.basis[2*n*j+f]=B[n+f];part.basis[2*n*j+n+f]=B[2*n+f];}}
  if(options.spatialKernel)part.plan=options.spatialKernel.prepare(part,n);
  part.cov=new Float64Array(36*count*(times-start));
  part.residual=new Float64Array(3*count*(times-start));
  for(let k=start;k<times;k++)for(let j=0;j<count;j++){
   const q=local(g.y[k][j],fixed?reference.jets[j]:g.y[0][j],!fixed),at=(k-start)*count+j;
   part.cov.set(q.cov,36*at);part.residual.set(q.residual,3*at);
  }
  records+=count*(times-start);parts.push(part);
 }
 if(!records)throw Error('positive time samples required');
 let peak=0;for(const p of parts)for(let j=0;j<p.residual.length;j+=3)
  peak=Math.max(peak,Math.hypot(p.residual[j],p.residual[j+1],p.residual[j+2]));
 const residual=new Float64Array(3*records+extras.length),hot=options.hot??0;
 for(const p of parts)for(let at=0;at<p.residual.length/3;at++){
  const size=Math.hypot(p.residual[3*at],p.residual[3*at+1],p.residual[3*at+2]);
  const w=Math.sqrt((1+hot*(peak?size/peak:0)**4)/records);
  for(let r=0;r<3;r++){p.residual[3*at+r]*=w;residual[3*(p.offset+at)+r]=p.residual[3*at+r];}
  for(let z=0;z<36;z++)p.cov[36*at+z]*=w;
 }
 const extraRows=extras.map((r,k)=>{
  if(r.a.length!==N||!Number.isFinite(r.residual)||!(r.weight>0))throw Error('invalid extra original differential');
  const w=Math.sqrt(r.weight),a=Float64Array.from(r.a,x=>w*x);
  residual[3*records+k]=w*r.residual;return a;
 });
 function actions(direction,p){
  const c=new Float64Array(p.times*3*n);
  for(let k=0;k<p.times;k++)for(let h=0;h<nt;h++){
   const w=p.g.time[k][h];for(let f=0;f<3*n;f++)c[k*3*n+f]+=w*direction[h*3*n+f];
  }return c;
 }
 function evaluateJet(c,p,j,k,out,at=0){
  const off=2*n*j,co=k*3*n;out.fill(0,at,at+6);
  for(let f=0;f<n;f++){const x=p.basis[off+f],u=p.basis[off+n+f];
   for(let w=0;w<3;w++){out[at+w]+=x*c[co+3*f+w];out[at+3+w]+=u*c[co+3*f+w];}}
 }
 function apply(direction,usePlan=true){
  if(direction.length!==N)throw Error('different complete direction');
  const out=new Float64Array(residual.length);
  for(const p of parts){const c=actions(direction,p),q=new Float64Array(12),jets=usePlan&&p.plan?p.plan.forward(c):null;
   for(let j=0;j<p.count;j++){
    if(jets)q.set(jets.subarray(6*j,6*j+6),6);else evaluateJet(c,p,j,0,q,6);
    for(let k=p.start;k<p.times;k++){
     if(jets){const at=6*(k*p.count+j);q.set(jets.subarray(at,at+6),0);}else evaluateJet(c,p,j,k,q,0);
     const at=(k-p.start)*p.count+j;
     for(let r=0;r<3;r++){let s=0;for(let z=0;z<12;z++)s+=p.cov[36*at+12*r+z]*q[z];
      out[3*(p.offset+at)+r]=s;}
   }}
  }for(let k=0;k<extraRows.length;k++)out[3*records+k]=dot(extraRows[k],direction);
  return out;
 }
 function adjoint(value,usePlan=true){
  if(value.length!==residual.length)throw Error('different complete residual rows');
  const out=new Float64Array(N);
  for(const p of parts){let c=new Float64Array(p.times*3*n);const q=new Float64Array(p.times*6),jets=usePlan&&p.plan?new Float64Array(p.times*p.count*6):null;
   for(let j=0;j<p.count;j++){q.fill(0);
    for(let k=p.start;k<p.times;k++){const at=(k-p.start)*p.count+j;
     for(let r=0;r<3;r++){const a=value[3*(p.offset+at)+r],off=36*at+12*r;
      for(let z=0;z<6;z++){q[6*k+z]+=a*p.cov[off+z];q[z]+=a*p.cov[off+6+z];}
    }}
    if(jets){for(let k=0;k<p.times;k++)for(let z=0;z<6;z++)jets[6*(k*p.count+j)+z]=q[6*k+z];}
    else{
     const off=2*n*j;
     for(let k=0;k<p.times;k++)for(let f=0;f<n;f++){
      const x=p.basis[off+f],u=p.basis[off+n+f];
      for(let w=0;w<3;w++)c[k*3*n+3*f+w]+=x*q[6*k+w]+u*q[6*k+3+w];
     }
    }
   }
   if(jets)c=p.plan.reverse(jets);
   for(let h=0;h<nt;h++)for(let k=0;k<p.times;k++){const w=p.g.time[k][h];
    for(let f=0;f<3*n;f++)out[h*3*n+f]+=w*c[k*3*n+f];}
  }
  for(let k=0;k<extraRows.length;k++){const z=value[3*records+k],row=extraRows[k];
   for(let i=0;i<N;i++)out[i]+=z*row[i];}
  return out;
 }
 const diagonal=new Float64Array(N);
 for(const p of parts)for(let j=0;j<p.count;j++)for(let k=p.start;k<p.times;k++){
  const at=(k-p.start)*p.count+j,off=2*n*j,tw=p.g.time[k],t0=p.g.time[0];
  for(let h=0;h<nt;h++)for(let w=0;w<3;w++){
   let aa=0,ab=0,bb=0;
   for(let r=0;r<3;r++){const z=36*at+12*r;
    const a=tw[h]*p.cov[z+w]+t0[h]*p.cov[z+6+w];
    const b=tw[h]*p.cov[z+3+w]+t0[h]*p.cov[z+9+w];
    aa+=a*a;ab+=a*b;bb+=b*b;}
   for(let f=0;f<n;f++){const x=p.basis[off+f],u=p.basis[off+n+f];
    diagonal[3*(h*n+f)+w]+=aa*x*x+2*ab*x*u+bb*u*u;}
  }
 }
 for(const row of extraRows)for(let i=0;i<N;i++)diagonal[i]+=row[i]*row[i];
 const average=diagonal.reduce((a,b)=>a+b,0)/N;
 const ridge=(options.ridgeRelative??.001)*average;
 if(!(ridge>0&&Number.isFinite(ridge)))throw Error('explicit positive full-normal damping required');
 const rhs=adjoint(residual,false);for(let i=0;i<N;i++){rhs[i]=-rhs[i];diagonal[i]+=ridge;}
 function normal(x){const y=adjoint(apply(x));for(let i=0;i<N;i++)y[i]+=ridge*x[i];return y;}
 function normalDense(x){const y=adjoint(apply(x,false),false);for(let i=0;i<N;i++)y[i]+=ridge*x[i];return y;}
 const originalEqualities=options.equalities??markRows(grids[0],P),eq=euclideanRows(originalEqualities);
 function project(x){const y=Float64Array.from(x);
  for(let pass=0;pass<2;pass++)for(const q of eq){const a=dot(q,y);for(let i=0;i<N;i++)y[i]-=a*q[i];}return y;}
 const inv=Float64Array.from(diagonal,x=>1/x),weighted=[];
 for(const raw of originalEqualities){
  const dual=Float64Array.from(raw),primal=Float64Array.from(raw,(v,i)=>inv[i]*v);
  const before=Math.sqrt(dot(dual,primal));
  for(let pass=0;pass<2;pass++)for(const q of weighted){const a=dot(dual,q.primal);
   for(let i=0;i<N;i++){dual[i]-=a*q.dual[i];primal[i]-=a*q.primal[i];}}
  const size=Math.sqrt(dot(dual,primal));
  if(!(size>1e-12*before&&before>0))throw Error('singular original weighted material equality');
  for(let i=0;i<N;i++){dual[i]/=size;primal[i]/=size;}weighted.push({dual,primal});
 }
 function precondition(x){const y=Float64Array.from(x,(v,i)=>v*inv[i]);
  for(const q of weighted){const a=dot(q.primal,x);for(let i=0;i<N;i++)y[i]-=a*q.primal[i];}
  return project(y);
 }
 return {unknowns:N,residual,apply,adjoint,normal,normalDense,rhs,diagonal,project,precondition,
  equalities:originalEqualities,metadata:{field:options.field??null,
   metric_points:records,metric_rows:3*records,extra_rows:extraRows.length,
   grids:parts.map(p=>({space:p.count,times:p.times,positive_phases:p.times-1,active_phases:p.times-p.start})),
   moving_initial_denominator:!fixed,fixed_metric_identity:fixed?options.metricIdentity:null,
   initial_phase_included:fixed,all_submitted_metric_rows:true,
   weights_frozen_only_within_linear_step:true,hot,ridge,material_equalities:eq.length,
   spatial_tensor_acceleration:parts.map(p=>p.plan?p.plan.metadata:null),
   nonlinear_accepted:false,fixed_metric_convergence:false}};
}
function solve(op,options={}){
 const tolerance=options.tolerance??1e-8,maxIterations=options.maxIterations??240;
 if(!(tolerance>0&&tolerance<1e-4&&maxIterations>=1))throw Error('invalid full-normal tolerance');
 const n=op.unknowns,x=options.initialDirection?Float64Array.from(options.initialDirection):new Float64Array(n),b=op.project(op.rhs),bn=norm(b);
 if(x.length!==n||!x.every(Number.isFinite))throw Error('invalid complete warm direction');
 const warmEquality=Math.max(0,...op.equalities.map(q=>Math.abs(dot(q,x))/Math.max(norm(q)*norm(x),1e-300)));
 if(warmEquality>tolerance)throw Error('warm direction violates an original material equality');
 let r;
 if(options.initialDirection){const a=op.project(op.normalDense?op.normalDense(x):op.normal(x));r=Float64Array.from(b,(v,i)=>v-a[i]);}
 else r=Float64Array.from(b);
 const initialRelative=norm(r)/Math.max(bn,1e-300);
 let z=op.precondition(r),p=Float64Array.from(z),rz=dot(r,z),iterations=0,reason='iteration-limit';
 const history=[bn?norm(r)/bn:0];let minPAP=Infinity,maxPAP=-Infinity;
 if(bn===0)reason='zero-projected-right-hand-side';
 else if(initialRelative<=tolerance)reason='initial-actual-residual-reached';
 else for(let k=0;k<maxIterations;k++){
  const Ap=op.project(op.normal(p)),pap=dot(p,Ap);
  minPAP=Math.min(minPAP,pap);maxPAP=Math.max(maxPAP,pap);
  if(!(pap>0&&Number.isFinite(pap)&&rz>0)){reason='unresolved-positive-definiteness';break;}
  const alpha=rz/pap;for(let i=0;i<n;i++){x[i]+=alpha*p[i];r[i]-=alpha*Ap[i];}
  iterations=k+1;
  if(iterations%20===0){const exact=op.project(op.normal(x));for(let i=0;i<n;i++)r[i]=b[i]-exact[i];}
  const relative=norm(r)/bn;history.push(relative);
  if(relative<=tolerance){reason='recursive-residual-reached';break;}
  z=op.precondition(r);const next=dot(r,z),beta=next/rz;
  for(let i=0;i<n;i++)p[i]=z[i]+beta*p[i];rz=next;
 }
 const actual=op.normalDense?op.normalDense(x):op.normal(x);for(let i=0;i<n;i++)actual[i]-=op.rhs[i];
 const stationarity=norm(op.project(actual))/Math.max(bn,1e-300);
 const equality=Math.max(0,...op.equalities.map(q=>Math.abs(dot(q,x))/Math.max(norm(q)*norm(x),1e-300)));
 const jd=op.apply(x),predicted=Float64Array.from(op.residual,(v,i)=>v+jd[i]);
 return {direction:x,report:{...op.metadata,method:op.metadata.moving_initial_denominator?'complete-moving-initial-Gram-PCG':'complete-fixed-metric-Gram-PCG',
  unknowns:n,iterations,requested_tolerance:tolerance,projected_stationarity:stationarity,
  warm_start:!!options.initialDirection,warm_source_field:options.initialField??null,
  initial_projected_stationarity:initialRelative,
  original_dense_stationarity_checked:!!op.normalDense,min_observed_pNp:Number.isFinite(minPAP)?minPAP:null,
  max_observed_pNp:Number.isFinite(maxPAP)?maxPAP:null,
  original_material_equalities_relative:equality,termination:reason,
  linear_converged:stationarity<=tolerance&&equality<=tolerance,
  original_linear_objective:.5*dot(op.residual,op.residual),
  predicted_linear_objective:.5*dot(predicted,predicted)+.5*op.metadata.ridge*dot(x,x),
  direction_norm:norm(x),history,nonlinear_accepted:false}};
}
module.exports={local,make,solve,markRows,referenceSamples,dot,norm};
