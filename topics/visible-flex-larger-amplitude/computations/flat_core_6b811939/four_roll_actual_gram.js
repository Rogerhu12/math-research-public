'use strict';
/* Angular primitives for a D2 family at material midpoints. Values are the
 * exact primitives of the respective trigonometric interpolants at this grid.
 * S integrates an even pi-periodic function from zero. X integrates an odd
 * half-antiperiodic field from q to pi/2, Y a corresponding even field from
 * zero to q with a minus sign. Independent Cartesian differentiation audits
 * the resulting actual spatial Gram at finer lattices.
 */
const cache=new Map();
function matrices(n){if(cache.has(n))return cache.get(n);const q=Array.from({length:n},(_,i)=>(i+.5)*Math.PI/(2*n));
 const S=[],X=[],Y=[];for(let i=0;i<n;i++){let ss=[],xx=[],yy=[];for(let j=0;j<n;j++){
   let a=q[i]/n,b=0,c=0;for(let k=0;k<n;k++){let m=2*k+1;
     if(k)a+=2/n*Math.sin(2*k*q[i])*Math.cos(2*k*q[j])/(2*k);
     b+=2/n*Math.cos(m*q[i])*Math.sin(m*q[j])/m;c-=2/n*Math.sin(m*q[i])*Math.cos(m*q[j])/m;}
   ss.push(a);xx.push(b);yy.push(c);}S.push(ss);X.push(xx);Y.push(yy);}
 let z={q,S,X,Y};cache.set(n,z);return z;}
function mul(A,v){let out=new Float64Array(A.length);for(let i=0;i<A.length;i++)for(let j=0;j<v.length;j++)out[i]+=A[i][j]*v[j];return out;}
function fullGram(arr,U,R,S,E,T,normal,dE,dT){
 const Q=arr.length,{S:rad,X,Y}=matrices(Q),M=normal?dE.length:0;
 const angle=mul(rad,arr.map(z=>z.B/z.d/Math.sqrt(z.D))),V=mul(rad,arr.map(z=>z.w*z.L));
 const cos=angle.map(Math.cos),sin=angle.map(Math.sin),A=arr.map(z=>Math.sqrt(z.D/z.d)),B=arr.map(z=>-z.k*z.p/Math.sqrt(z.d)),C=arr.map(z=>R*Math.sqrt(z.d));
 const Lx=mul(X,C.map((c,i)=>c*cos[i]*V[i])),Ly=mul(Y,C.map((c,i)=>c*sin[i]*V[i]));
 const px=A.map((a,i)=>a*cos[i]-B[i]*sin[i]),py=A.map((a,i)=>a*sin[i]+B[i]*cos[i]);
 const ee=arr.map((z,i)=>(2*(px[i]*Lx[i]+py[i]*Ly[i])+Lx[i]**2+Ly[i]**2)/E),
 ff=arr.map((z,i)=>C[i]*(-sin[i]*Lx[i]+cos[i]*Ly[i])/(R*Math.sqrt(E)));
 const Je=normal?arr.map(()=>new Float64Array(M)):null,Jf=normal?arr.map(()=>new Float64Array(M)):null;
 for(let j=0;j<M;j++){
   const dp=arr.map(z=>S*z.row.B[j][2]/U),dk=arr.map(z=>S*z.row.B[j][1]),dd=arr.map((z,i)=>-2*z.p*dp[i]);
   const dang=mul(rad,arr.map((z,i)=>(z.dB[j]/z.d-z.B*dd[i]/z.d**2-.5*(z.B/z.d)*z.dD[j]/z.D)/Math.sqrt(z.D))),
     dv=mul(rad,arr.map(z=>z.w*(z.dF[j]-T*z.dB[j]-dT[j]*z.B-1.5*z.L*z.dD[j]/z.D)));
   const dC=C.map((c,i)=>.5*c*dd[i]/arr[i].d);
   const lx=mul(X,C.map((c,i)=>dC[i]*cos[i]*V[i]-c*sin[i]*dang[i]*V[i]+c*cos[i]*dv[i])),
     ly=mul(Y,C.map((c,i)=>dC[i]*sin[i]*V[i]+c*cos[i]*dang[i]*V[i]+c*sin[i]*dv[i]));
   for(let i=0;i<Q;i++){let z=arr[i],da=.5*A[i]*(z.dD[j]/z.D-dd[i]/z.d),
     db=-(dk[i]*z.p+z.k*dp[i])/Math.sqrt(z.d)-.5*B[i]*dd[i]/z.d,
     dpx=da*cos[i]-db*sin[i]-py[i]*dang[i],dpy=da*sin[i]+db*cos[i]+px[i]*dang[i];
     Je[i][j]=2*(dpx*Lx[i]+dpy*Ly[i]+(px[i]+Lx[i])*lx[i]+(py[i]+Ly[i])*ly[i])/E-ee[i]*dE[j]/E;
     Jf[i][j]=((dC[i]*(-sin[i]*Lx[i]+cos[i]*Ly[i])+C[i]*((-cos[i]*Lx[i]-sin[i]*Ly[i])*dang[i]-sin[i]*lx[i]+cos[i]*ly[i]))/(R*Math.sqrt(E)))-ff[i]*dE[j]/(2*E);}
 }
 return {ee,ff,Je,Jf};
}
module.exports={matrices,fullGram};
