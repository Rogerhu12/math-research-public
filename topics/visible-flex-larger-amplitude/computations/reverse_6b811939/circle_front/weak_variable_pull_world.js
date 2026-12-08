'use strict';
const Chart=require('./weak_variable_chart'),W=require('./weak_variable_cold_world'),Fit=require('./local_cartesian_fit'),R=require('./local_cartesian_rows');
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
function pullJets(a,g,z){const r=g.r,nr=z.g.r,u=z.u,v=z.v,J=u[1]*v[2]-u[2]*v[1],f=[v[2]/J,-v[1]/J],p=[-u[2]/J,u[1]/J];
 function d1(e){return a[1].map((x,k)=>x*e[0]+r*a[2][k]*e[1]);}
 function d2(i,j){const C=[i[0]*j[0],i[0]*j[1]+i[1]*j[0],i[1]*j[1]],h=dot(C,u.slice(3)),k=dot(C,v.slice(3)),dt=-f[0]*h-p[0]*k,dq=-f[1]*h-p[1]*k;return a[3].map((x,l)=>C[0]*x+C[1]*r*a[4][l]+C[2]*r*r*a[5][l]+dt*a[1][l]+dq*r*a[2][l]);}
 return[a[0],d1(f),d1(p).map(x=>x/nr),d2(f,f),d2(f,p).map(x=>x/nr),d2(p,p).map(x=>x/(nr*nr))];}
function transform(v,m,x){const z=m.pos(v.t,v.q,x,m.basis(v.t,v.q),true);return{...v,t:z.u[0],q:z.v[0],g:z.g,a:pullJets(v.a,v.g,z),sup:v.sup.map(w=>({id:w.id,jets:pullJets(w.jets,v.g,z)}))};}
function fitFrom(prior,c,o={}){const {z,g}=Chart.recover(o,prior),m=Chart.gauge(z,g,o),nr=o.nr??16,na=o.na??12,mesh=W.mesh(z,g,{N:o.N??106,Q:o.Q??144,nr,na});mesh.points=mesh.points.map(v=>transform(v,m,c.x));
 const f=Fit.fit(mesh,{initial:prior.x,iter:o.steps??18,kw:o.kw??.0004,cw:o.cw??.8,damp:.018,scale:.046,peakwt:.8,connection:o.connection??.001,targetC:o.targetC??6.10,minMark:.201,minSupport:0});const fine={G:z.prefixGram,C:z.hardC,Dbar:z.hardD,K:0,grms:0,krms:0},x=f.x;let mass=0,minJ=1;
 W.mesh(z,g,{N:o.fineN??199,Q:o.fineQ??176,nr,na,write(pt){const A=pt.a.map(r=>r.slice());for(const s of pt.sup){const h=x[s.id];if(h)for(let k=0;k<6;k++)for(let j=0;j<3;j++)A[k][j]+=h*s.jets[k][j];}
 const s=m.pos(pt.t,pt.q,c.x,m.basis(pt.t,pt.q),true),B=pullJets(A,pt.g,s),z=R.invariants(B,s.g),gap=Math.abs(z.K-s.g.K);minJ=Math.min(minJ,s.u[1]*s.v[2]-s.u[2]*s.v[1]);if(z.gram>fine.G){fine.G=z.gram;fine.peak=[s.u[0],s.v[0]];}if(z.C>fine.C){fine.C=z.C;fine.peakC=[s.u[0],s.v[0]];}if(gap>fine.K){fine.K=gap;fine.peakK=[s.u[0],s.v[0],z.K,s.g.K];}fine.Dbar=Math.max(fine.Dbar,2*Math.hypot(...A[0]));mass+=pt.wt;fine.grms+=pt.wt*z.gram**2;fine.krms+=pt.wt*gap*gap;}});
 fine.grms=Math.sqrt(fine.grms/mass);fine.krms=Math.sqrt(fine.krms/mass);fine.CDbar=fine.C*fine.Dbar;fine.markRatio=z.mark/fine.Dbar;fine.Jmin=minJ;return{x,accept:f.accept,attempt:f.history.length-1,train:f.history.at(-1),fine};}
module.exports={pullJets,transform,fitFrom};