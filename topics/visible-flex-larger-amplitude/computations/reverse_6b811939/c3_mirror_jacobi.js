'use strict';
const N=require('./threefold_receiver_north'),C=require('./c3_cap_height_band');
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
// Along each mirror the physical meridian is a geodesic of the actual world.
// Propagate the genuine polar Jacobi field and the length, independently of a fitted g.
function setup(M,cut,initial){
 const Q=M.rows[0].e.length,n=M.model.n,d=M.model.d;
 const aa=[M.model.angular(0),M.model.angular(Math.PI)],polar=(g,S)=>N.scalar({C:g[0],b0:g[1],S,radial:2048}).rows.at(-1),south=polar(C.input.S,C.input.S[2]),north=polar(C.input.N,cut);
 function data(row,sgn,z,jac){
 const t=row.e[sgn?Q/2:0],a=aa[sgn],arr=t.base.map(v=>v.slice()),[u,q,ss,sq,qq]=arr;let la=0;
 for(const [st,v,ds,dd] of row.rad){la+=v*z[st+d-2];for(let i=0;i<d-2;i++){const c=z[st+i],p=a[i];for(let k=0;k<3;k++){u[k]+=c*ds*p[k];q[k]+=c*v*p[k+3];ss[k]+=c*dd*p[k];sq[k]+=c*ds*p[k+3];qq[k]+=c*v*p[k+6];}}}
 const E=dot(u,u),F=dot(u,q),G=dot(q,q),nu=cross(u,q),det=dot(nu,nu),v=Math.sqrt(E),h=Math.sqrt(row.g0.A)*Math.exp(la/2);
 for(let k=0;k<3;k++)nu[k]/=Math.sqrt(det);const l=dot(ss,nu),m=dot(sq,nu),b=dot(qq,nu),K=(l*b-m*m)/det;
 const t0={v,K,h};if(!jac)return t0;
 const W=ss.map((x,k)=>b*x-2*m*sq[k]+l*qq[k]),iu=(G*dot(u,W)-F*dot(q,W))/det,iv=(E*dot(q,W)-F*dot(u,W))/det;
 const grad=Array.from({length:3},()=>new Float64Array(n));
 for(const [st,f,ds,dd] of row.rad){
 grad[2][st+d-2]=h*f/2;
 for(let i=0;i<d-2;i++){const p=a[i];let gk=0,gv=0;
 for(let k=0;k<3;k++){const ux=ds*p[k],qx=f*p[k+3];gv+=u[k]*ux/v;
 gk+=nu[k]*((b*dd-iu*ds)*p[k]+(-2*m*ds-iv*f)*p[k+3]+l*f*p[k+6])-2*K*((G*u[k]-F*q[k])*ux+(E*q[k]-F*u[k])*qx);}
 grad[0][st+i]=gv;grad[1][st+i]=gk/det;}}
 return {...t0,grad};
 }
 function evaluate(z,jac=false){
 const terms=[],states=[];
 for(let a=0;a<2;a++){let l=0,J=initial?initial[0]:C.input.lambda*south.r,V=initial?initial[1]:south.p,minJ=J,lo=data(M.rows[0],a,z,jac);
 const D=jac?Array.from({length:3},()=>new Float64Array(n)):null;
 for(let i=1;i<M.rows.length;i++){
 const ds=M.rows[i].s-M.rows[i-1].s,hi=data(M.rows[i],a,z,jac),w=lo.v+hi.v,dt=.5*ds*w,K=(lo.v*lo.K+hi.v*hi.K)/w,sign=K>=0,root=Math.sqrt(Math.abs(K)),at=dt*root;
 let c,b,bk;if(Math.abs(at)<.001){const x=K*dt*dt;c=1-x*(.5-x*(1/24-x/720));b=dt*(1-x*(1/6-x*(1/120-x/5040)));bk=dt**3*(-1/6+x*(1/60-x/1680));}else{c=sign?Math.cos(at):Math.cosh(at);b=(sign?Math.sin(at):Math.sinh(at))/root;bk=(dt*c-b)/(2*K);}
 const ck=-.5*dt*b,x=c*J+b*V,y=-K*b*J+c*V;
 if(jac)for(let k=0;k<n;k++){
 const da=lo.grad[0][k],db=hi.grad[0][k],dl=.5*ds*(da+db),dk=((lo.K-K)*da+(hi.K-K)*db+lo.v*lo.grad[1][k]+hi.v*hi.grad[1][k])/w;
 const xx=c*D[1][k]+b*D[2][k]+y*dl+(ck*J+bk*V)*dk;
 const yy=-K*b*D[1][k]+c*D[2][k]-K*x*dl+(-(b+K*bk)*J+ck*V)*dk;
 D[0][k]+=dl-.5*ds*(lo.grad[2][k]+hi.grad[2][k]);D[1][k]=xx;D[2][k]=yy;}
 l+=dt-.5*ds*(lo.h+hi.h);J=x;V=y;minJ=Math.min(minJ,J);lo=hi;
 }
 states.push({mirror:a?'pi/3':'0',lengthMismatch:l,J,V,minJ,r:north.r,p:-north.p});
 for(const [k,value] of [l,J-north.r,V+north.p].entries())terms.push({value,a:D?.[k],scale:[3,1,.8][k],kind:['length','J','slope'][k],mirror:a});
 }
 return {terms,states,max:Math.max(...terms.map(r=>Math.abs(r.value))),sq:terms.reduce((s,r)=>s+(r.value*r.scale)**2,0)};
 }
 return {evaluate};
}
module.exports={setup};