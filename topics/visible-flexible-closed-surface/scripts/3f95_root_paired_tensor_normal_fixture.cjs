'use strict';
function compactFixture(nr=1,na=2){
 const radial=x=>{const a=[[1,0,0]];for(let k=1;k<=nr;k++)a.push([Math.cos(k*x),-k*Math.sin(k*x),-k*k*Math.cos(k*x)],[Math.sin(k*x),k*Math.cos(k*x),-k*k*Math.sin(k*x)]);return a;};
 const angular=u=>{const a=[[1,0,0]];for(let k=1;k<=na;k++)a.push([Math.cos(k*u),-k*Math.sin(k*u),-k*k*Math.cos(k*u)],[Math.sin(k*u),k*Math.cos(k*u),-k*k*Math.sin(k*u)]);return a;};
 const us=[.13,.47,1.31,2.43],xs=[.23,.41,.67],n=(2*nr+1)*(2*na+1);
 const g={compact:true,b:[],pos:[],y:[],time:[],label:[0,1,2,3]},angulars=us.map(angular);
 for(const x of xs){const r=radial(x+.05*x*x);for(let j=0;j<us.length;j++){
  g.b.push({r,a:angulars[j],v:1+.1*x,w:.1,length:6*n});g.pos.push([0,x,us[j]]);
 }}
 for(let k=0;k<4;k++){const t=k/3,z=1-2*t;g.time.push([1,z,2*z*z-1]);
  g.y.push(g.pos.map(([,x,u])=>{const y=new Float64Array(18);
   y.set([(1+.07*t)*x+.02*t*u,u+.015*t*x,.02*x*x+.01*u*u+.03*t*x*u],0);
   y.set([1+.07*t,.015*t,.04*x+.03*t*u],3);y.set([.02*t,1,.02*u+.03*t*x],6);
   y.set([0,0,.04],9);y.set([0,0,.03*t],12);y.set([0,0,.02],15);return y;}));
 }return g;
}
function getB(g,j){const q=g.b[j],n=q.r.length*q.a.length,b=new Float64Array(6*n);
 for(let r=0,k=0;r<q.r.length;r++)for(const a of q.a){const v=q.r[r],d=v[1]*q.v;
  b[k]=v[0]*a[0];b[n+k]=d*a[0];b[2*n+k]=v[0]*a[1];
  b[3*n+k]=(v[2]*q.v*q.v+v[1]*q.w)*a[0];b[4*n+k]=d*a[1];b[5*n+k++]=v[0]*a[2];
 }return b;}
function check(K,T){
 const g=compactFixture(),P={getB},dense=K.make([g],P,{field:'tensor-fixture',ridgeRelative:.003});
 const fast=K.make([g],P,{field:'tensor-fixture',ridgeRelative:.003,spatialKernel:T});
 const x=Float64Array.from({length:dense.unknowns},(_,i)=>Math.sin(.81*i+.2)*.03);
 const y=Float64Array.from({length:dense.residual.length},(_,i)=>Math.cos(.31*i+.7));
 const relative=(a,b)=>K.norm(Float64Array.from(a,(x,i)=>x-b[i]))/(1+K.norm(b));
 const tangent=relative(fast.apply(x),dense.apply(x)),adjoint=relative(fast.adjoint(y),dense.adjoint(y));
 const normal=relative(fast.normal(x),dense.normal(x));
 const l=K.dot(fast.apply(x),y),r=K.dot(x,fast.adjoint(y)),transpose=Math.abs(l-r)/(1+Math.abs(l)+Math.abs(r));
 const solved=K.solve(fast,{tolerance:2e-10,maxIterations:700});
 const refs=K.referenceSamples([g],'tensor-fixed-target');
 const fixed=K.make([g],P,{field:'fixed-tensor-fixture',metricIdentity:'tensor-fixed-target',references:refs,ridgeRelative:.003,spatialKernel:T});
 const fixedDense=K.make([g],P,{field:'fixed-tensor-fixture',metricIdentity:'tensor-fixed-target',references:refs,ridgeRelative:.003});
 const fixedNormal=relative(fixed.normal(x),fixedDense.normal(x)),solvedFixed=K.solve(fixed,{tolerance:2e-10,maxIterations:700});
 const report={unknowns:fast.unknowns,rows:fast.residual.length,tangent,adjoint,normal,transpose,
  fixed_normal:fixedNormal,solve:solved.report,fixed_solve:solvedFixed.report};
 if(Math.max(tangent,adjoint,normal,transpose,fixedNormal)>2e-12||
  !solved.report.linear_converged||!solvedFixed.report.linear_converged)throw Error(JSON.stringify({tangent,adjoint,normal,transpose,fixedNormal,stationarity:solved.report.projected_stationarity,fixedStationarity:solvedFixed.report.projected_stationarity}));
 return report;
}
module.exports={compactFixture,getB,check};

if(require.main===module){const K=require('./3f95_root_paired_full_normal.cjs'),T=require('./3f95_root_paired_tensor_spatial.cjs');console.log(JSON.stringify(check(K,T)));}
