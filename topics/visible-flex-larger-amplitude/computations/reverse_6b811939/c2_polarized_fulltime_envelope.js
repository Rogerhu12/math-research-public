'use strict';
const F=require('./c2_polarized_cubic_fit'),V=require('./c2_polarized_continuation'),R=require('./c2_polarized_radius'),B=require('./c2_polarized_cubic_radial'),P=require('./c2_polarized_cubic_guard'),A=require('./c2_polarized_signed_axis');
const pi=Math.PI,dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
function audit(w,n,j,each,nr=120,nq=54,levels=12,observer=null,opts={}){
 const mesh=V.frozen(w,w.b,nr),D0=opts.D0??A.scan(V.frozen(w,w.b,240).w,w.b,72,true,8).D,tag=o=>[o.k,o.m,o.l].join('/'),full=B.modes(n,j,false),keys=full.map(tag);let lowG=0,upG=0,Cmax=0,minDet=Infinity,minOff=Infinity,atG,atC,count=0;
 function probe(zs,target,s,q){
 const U0=target[1],V0=target[2],E=dot(U0,U0),F=dot(U0,V0),G=dot(V0,V0),D=E*G-F*F,ie=1/Math.sqrt(E),ig=Math.sqrt(E/D),ff=F/E,co=Math.cos(q),si=Math.sin(q);
 const vec=zs.map((r,i)=>{const z=r.map(t=>t.slice());z[1]=r[1].map(v=>v*ie);z[2]=r[2].map((v,k)=>(v-ff*r[1][k])*ig);return z;});
 if(observer)observer(zs,target,s,q);
 const cp=(a,b,t)=>a+(b-a)*t;
 for(let i=1;i<zs.length;i++){const A=vec[i-1],B=vec[i],v=zs[i-1],w=zs[i],dA=B[1].map((x,k)=>x-A[1][k]),dB=B[2].map((x,k)=>x-A[2][k]),L=dot(dA,dA),N=dot(dB,dB),M=dot(dA,dB),delta=((L+N)/2+Math.hypot((L-N)/2,M))/(4*levels*levels);
 let before;for(let k=0;k<=levels;k++){const t=k/levels,du=A[1].map((x,h)=>cp(x,B[1][h],t)),dv=A[2].map((x,h)=>cp(x,B[2][h],t)),ea=dot(du,du),ga=dot(dv,dv),fa=dot(du,dv),mid=(ea+ga)/2-1,an=Math.hypot((ea-ga)/2,fa),plus=mid+an,minus=an-mid,g=Math.max(plus,minus);
 if(g>lowG){lowG=g;atG=[s,q,i-1,t];}if(k)upG=Math.max(upG,plus,before.plus,Math.max(minus,before.minus)+delta);before={plus,minus};
 const d=ea*ga-fa*fa;if(!(d>0&&Number.isFinite(g)))throw Error('singular shape');minDet=Math.min(minDet,d);
 const J=v.map((a,h)=>a.map((x,l)=>cp(x,w[h][l],t))),[X,U,V,SS,SQ,QQ]=J,c=cross(U,V),di=dot(c,c),no=c.map(z=>-z/Math.sqrt(di)),e=dot(U,U),f=dot(U,V),g1=dot(V,V),ell=dot(no,SS),m=dot(no,SQ),nn=dot(no,QQ),h=(ell*g1-2*m*f+nn*e)/(2*di),kk=(ell*nn-m*m)/di,C=Math.abs(h)+Math.sqrt(Math.max(0,h*h-kk));
 const u=cp(each[i-1][0],each[i][0],t),WW=opts.weights?opts.weights(u):[1.15+.8*u,1.15-.8*u,1],xx=[co*X[0]-si*X[1],si*X[0]+co*X[1],X[2]-(opts.z??1.75)],nu=[co*no[0]-si*no[1],si*no[0]+co*no[1],no[2]];
 if(C>Cmax){Cmax=C;atC=[s,q,i-1,t];}minOff=Math.min(minOff,nu.reduce((a,x,i)=>a+x*WW[i]*(xx[i]-D0*x/10),0));
 }}
 }
 F.data(w,w.b,n,j,nr,nq,0,false,false,(p,e)=>{
 const s=mesh.s[1+Math.floor(count++/nq)],goal=R.geom({...s,zbias:s.dir>0?0:mesh.w.H},w.b,p.q,1),base=[e.x,e.U,e.V,e.L,e.T,e.Q],plus=[goal.X,goal.U,goal.W,goal.A,goal.M,goal.N];plus[0][2]+=1.75;
 const nodes=each.map(([u,x])=>{let a=base.map((t,i)=>t.map((v,k)=>v+u*(plus[i][k]-v)));p.ids.forEach((id,i)=>{const v=x[id];if(v)for(let h=0;h<6;h++)for(let l=0;l<3;l++)a[h][l]+=v*e.basis[i][h][l];});return a;});
 probe(nodes,plus,p.s,p.q);
 });
 for(let h=0;h<2;h++){const zs=each.map(([u,x])=>{let zz=P.poles(w,n,j,u)[h],small=B.modes(n,j,u===0),J=zz.jets.map(v=>v.slice());J[0][2]=h?mesh.w.H:0;
 const rv=B.radial(n,h*pi,small);rv.ids.forEach((id,k)=>{if(small[id].k&&small[id].m===0)J[0][2]+=rv.y[k]*x[keys.indexOf(tag(small[id]))];});
 for(let i=0;i<zz.ids.length;i++){const y=x[keys.indexOf(tag(small[zz.ids[i]]))];for(let k=1;k<6;k++)for(let l=0;l<3;l++)J[k][l]+=y*zz.basis[i][k][l];}if(h){J[2]=J[2].map(x=>-x);J[4]=J[4].map(x=>-x);}return J;});probe(zs,zs.at(-1),h?mesh.L:0,0);}
 return {D0,n,j,nr,nq,levels,radialNodes:mesh.s.length,halfSegments:each.length-1,lowG,upG,atG,sampledC:Cmax,sampledCD:Cmax*D0,atC,minDet,minOff};
}
module.exports={audit};