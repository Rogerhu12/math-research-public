'use strict';
const K=require('./3f95_root_paired_full_normal.cjs');
function fixture(){
 const g={b:[],y:[],label:[0,1,2,3],time:[],pos:[]},us=[.13,.47,1.31,2.43];
 for(let j=0;j<4;j++){
  const x=.23+.06*j,u=us[j],B=new Float64Array(18);
  B.set([1,x*x,Math.cos(u)],0);B.set([0,2*x,0],3);B.set([0,0,-Math.sin(u)],6);
  B.set([0,2,0],9);B.set([0,0,0],12);B.set([0,0,-Math.cos(u)],15);
  g.b.push(B);g.pos.push([0,x,u]);
 }
 for(let k=0;k<4;k++){const t=k/3,z=1-2*t;g.time.push([1,z,2*z*z-1]);const rows=[];
  for(let j=0;j<4;j++){const x=g.pos[j][1],u=g.pos[j][2],y=new Float64Array(18);
   y.set([(1+.07*t)*x+.02*t*u,u+.015*t*x,.02*x*x+.01*u*u+.03*t*x*u],0);
   y.set([1+.07*t,.015*t,.04*x+.03*t*u],3);y.set([.02*t,1,.02*u+.03*t*x],6);
   y.set([0,0,.04],9);y.set([0,0,.03*t],12);y.set([0,0,.02],15);rows.push(y);
  }g.y.push(rows);
 }return g;
}
function run(){
 const g=fixture(),P={getB:(g,j)=>g.b[j]},op=K.make([g],P,{field:'analytic-operator-fixture',ridgeRelative:.003});
 const n=op.unknowns,d=Float64Array.from({length:n},(_,i)=>Math.sin(1.34+i*.71)*.07);
 const v=Float64Array.from({length:op.residual.length},(_,i)=>Math.cos(.31+i*.37));
 const a=K.dot(op.apply(d),v),b=K.dot(d,op.adjoint(v));
 const adjoint=Math.abs(a-b)/(1+Math.abs(a)+Math.abs(b));
 function perturbed(alpha){
  const h=fixture();
  for(let k=0;k<h.y.length;k++)for(let j=0;j<h.b.length;j++)for(let jet=0;jet<6;jet++)for(let w=0;w<3;w++){
   let value=0;for(let t=0;t<3;t++)for(let f=0;f<3;f++)value+=h.time[k][t]*h.b[j][3*jet+f]*d[(3*t+f)*3+w];
   h.y[k][j][3*jet+w]+=alpha*value;
  }return K.make([h],P,{ridgeRelative:.003}).residual;
 }
 const eps=2e-6,plus=perturbed(eps),minus=perturbed(-eps),linear=op.apply(d);
 const diff=Float64Array.from(linear,(v,i)=>(plus[i]-minus[i])/(2*eps)-v);
 const fd=K.norm(diff)/(1+K.norm(linear));
 let diagonal=0;
 for(let i=0;i<n;i++){const e=new Float64Array(n);e[i]=1;const v=op.normal(e);
  diagonal=Math.max(diagonal,Math.abs(v[i]-op.diagonal[i])/(1+Math.abs(v[i])));}
 const solved=K.solve(op,{tolerance:2e-10,maxIterations:160});
 const extra=Float64Array.from({length:n},(_,i)=>Math.cos(.71*i)/Math.sqrt(n));
 const op2=K.make([g],P,{field:'analytic-extra-row-fixture',ridgeRelative:.003,
  rows:[{a:extra,residual:.17,weight:2.3}]});
 const v2=Float64Array.from({length:op2.residual.length},(_,i)=>Math.sin(.19+i*.23));
 const a2=K.dot(op2.apply(d),v2),b2=K.dot(d,op2.adjoint(v2));
 const extraAdjoint=Math.abs(a2-b2)/(1+Math.abs(a2)+Math.abs(b2));
 const solved2=K.solve(op2,{tolerance:2e-10,maxIterations:160});
 const report={unknowns:n,rows:op.residual.length,adjoint,finite_difference:fd,diagonal,
  extra_row_adjoint:extraAdjoint,solve:solved.report,extra_row_solve:solved2.report};
 if(adjoint>1e-12||fd>2e-8||diagonal>1e-12||extraAdjoint>1e-12||
    !solved.report.linear_converged||!solved2.report.linear_converged)throw Error(JSON.stringify(report));
 return report;
}
if(require.main===module)console.log(JSON.stringify(run()));
module.exports={run,fixture};
