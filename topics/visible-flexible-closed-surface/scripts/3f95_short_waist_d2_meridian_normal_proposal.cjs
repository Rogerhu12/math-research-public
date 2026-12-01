'use strict';

// Reduced Gauss-Newton equation for all three whitened Gram entries.
// A site supplies one meridional cubic stencil and one full angular stencil.
function system(sites,positions,nc,dimension,peak,smoothing) {
 const coeffs=new Float64Array(sites.length*18);
 const rhs=new Float64Array(sites.length*3),diag=new Float64Array(dimension);
 const rt=Math.SQRT2;
 for(let p=0;p<sites.length;p++){
   const s=sites[p], X=positions[p],[a,b,c,d]=s.iv;
   const V=[],U=[];for(let axis=0;axis<3;axis++){V.push(a*X[3+axis]+c*X[6+axis]);U.push(b*X[3+axis]+d*X[6+axis]);}
   const dot=(v,w)=>v[0]*w[0]+v[1]*w[1]+v[2]*w[2];
   const e=dot(V,V)-1, f=dot(V,U), g=dot(U,U)-1;
   const q=.5*(Math.abs(e+g)+Math.hypot(e-g,2*f));
   const weight=Math.sqrt(.12+.88*(q/Math.max(1e-15,peak))**4);
   rhs[3*p]=-weight*e;rhs[3*p+1]=-weight*rt*f;rhs[3*p+2]=-weight*g;
   for(let axis=0;axis<3;axis++){
     const i=18*p+6*axis,v=V[axis],u=U[axis];
     coeffs.set([2*a*v,rt*(a*u+b*v),2*b*u,2*c*v,rt*(c*u+d*v),2*d*u].map(x=>x*weight),i);
   }
   visit(s,p,(idx,x,y,z)=>{diag[idx]+=x*x+y*y+z*z;});
 }
 function visit(s,p,fn){
   for(const [i,B,H,,angular] of s.br)for(let k=0;k<nc;k++){
     const az=(angular??s.az)[k],h=H*az[1],b=B*az[2],j=p*18+6*az[0];
     fn(i*nc+k,coeffs[j]*h+coeffs[j+3]*b,coeffs[j+1]*h+coeffs[j+4]*b,coeffs[j+2]*h+coeffs[j+5]*b);
   }
 }
 function forward(v){
   const out=new Float64Array(3*sites.length);
   for(let p=0;p<sites.length;p++){let x=0,y=0,z=0;
     visit(sites[p],p,(i,a,b,c)=>{const t=v[i];x+=t*a;y+=t*b;z+=t*c;});
     out.set([x,y,z],3*p);}
   return out;
 }
 function backward(v){
   const out=new Float64Array(dimension);
   for(let p=0;p<sites.length;p++){const x=v[3*p],y=v[3*p+1],z=v[3*p+2];
     visit(sites[p],p,(i,a,b,c)=>{out[i]+=a*x+b*y+c*z;});}
   return out;
 }
 // This diagonal is a coefficient trust penalty in the finite problem.
 let mean=0;for(const d of diag)mean+=d/dimension;
 for(let i=0;i<dimension;i++)diag[i]=Math.max(diag[i],.03*mean,1e-10);
 function normal(v){const z=backward(forward(v));for(let i=0;i<dimension;i++)z[i]+=smoothing*diag[i]*v[i];return z;}
 return {forward,backward,normal,rhs,diag};
}

function dot(a,b){let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];return s;}
function solve(sites,positions,nc,ncoef,peak,passes,smoothing=.015,bendStrength=0) {
 const op=system(sites,positions,nc,ncoef,peak,smoothing);
 const bend=bendStrength>0?require('./3f95_short_waist_d2_meridian_bending_penalty.cjs').system(sites,positions,nc,ncoef,bendStrength):null;
 const diag=bend?op.diag.map((v,i)=>v+bend.diag[i]):op.diag;
 const r=op.backward(op.rhs),x=new Float64Array(ncoef),z=r.map((v,i)=>v/diag[i]);
 let p=z.slice(),rz=dot(r,z),initial=rz,iterations=0;
 for(;iterations<passes&&rz>Math.max(1e-28,initial*1e-12);iterations++){
   const np=op.normal(p);if(bend){const b=bend.normal(p);for(let i=0;i<ncoef;i++)np[i]+=b[i];}
   const den=dot(p,np);if(!(den>0))throw Error('non-positive physical normal form');
   const a=rz/den;
   for(let i=0;i<ncoef;i++){x[i]+=a*p[i];r[i]-=a*np[i];z[i]=r[i]/diag[i];}
   const next=dot(r,z),b=next/rz;for(let i=0;i<ncoef;i++)p[i]=z[i]+b*p[i];rz=next;
 }
 return {step:x,iterations,residual:initial>0?Math.sqrt(rz/initial):0};
}
module.exports={system,solve};


// Test the weighted adjoint and centered Gram differential on three physical chart points.
if(require.main===module){
 const [dir,tag]=process.argv.slice(2);
 const field=require('./3f95_short_waist_d2_whole_meridian_mark_fit.cjs').readField(dir,tag);
 const F=require('./3f95_short_waist_d2_prefix_finite.cjs'),graph=require('./3f95_short_waist_d2_cooriented_graph.cjs');
 const material=[[3,.44,.17],[4,.71,.65],[5,.297,2.31]],sites=[],positions=[],nc=8,ncoef=16;
 for(const [j,t,u] of material){
   const angular=[];
   for(let a=0;a<3;a++)for(let k=a===1?1:0;k<=2;k++){
     angular.push([a,a===1?Math.sin(k*u):Math.cos(k*u),a===1?k*Math.cos(k*u):-k*Math.sin(k*u),0]);
   }
   sites.push({br:[[0,.27,.4],[1,.36,-.58]],az:angular,iv:[1.01,.031,-.024,.89]});
   positions.push(graph.jets(F.query(field,j,t,u,0,false),j,t,.024,.54,.55,1.196).flat());
 }
 const peak=3,sys=system(sites,positions,nc,ncoef,peak,.015);
 const h=Array.from({length:ncoef},(_,i)=>.03*Math.cos(.47*i)),y=Array.from({length:9},(_,i)=>Math.cos(.37*i));
 const jh=sys.forward(h),adjoint=Math.abs(dot(jh,y)-dot(h,sys.backward(y)));
 let error=0;
 for(let p=0;p<3;p++){
   const s=sites[p],base=positions[p],dx=[0,0,0],dy=[0,0,0];
   for(const [i,B,H,,angular] of s.br)for(let k=0;k<nc;k++){const [ax,v,w]=(angular??s.az)[k];dx[ax]+=h[i*nc+k]*H*v;dy[ax]+=h[i*nc+k]*B*w;}
   function gram(eps){
     const v=dx.map((a,i)=>base[3+i]+eps*a),u=dy.map((b,i)=>base[6+i]+eps*b);
     const [a,b,c,d]=s.iv,V=v.map((z,i)=>a*z+c*u[i]),U=v.map((z,i)=>b*z+d*u[i]);
     return [dot(V,V)-1,Math.SQRT2*dot(V,U),dot(U,U)-1];
   }
   const g=gram(0),q=.5*(Math.abs(g[0]+g[2])+Math.hypot(g[0]-g[2],Math.SQRT2*g[1]));
   const weight=Math.sqrt(.12+.88*(q/peak)**4),delta=2**-13,L=gram(-delta),R=gram(delta);
   for(let i=0;i<3;i++)error=Math.max(error,Math.abs(weight*(R[i]-L[i])/(2*delta)-jh[3*p+i]));
 }
 if(!(adjoint<3e-14&&error<3e-10))throw Error('weighted Cartesian matrix fixture');
 console.log(JSON.stringify({native:tag,physical_sites:3,adjoint,maximum_centered_difference:error}));
}
