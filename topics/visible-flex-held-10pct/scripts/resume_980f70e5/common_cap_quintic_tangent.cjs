/* Full matrix-free derivative of all original quintic collocation rows. */
"use strict";
const fs=require("node:fs"),crypto=require("node:crypto"),kernel=require("./raw100_inward_height.cjs");
let expose;
function original(v,raw,geo,angles){
 if(!expose){
  const source=fs.readFileSync(require.resolve("./joint_quintic_equation.cjs"),"utf8");
  if(crypto.createHash("sha256").update(source).digest("hex")!=="5366e9bdb6c45ae4b0344a5e3a05e12904ad1fdb1e50256d666a4802438c0fb0")throw Error("Changed original quintic equation");
  const marker=" const history=[];",cut=source.indexOf(marker);if(cut<0||source.indexOf(marker,cut+1)>=0)throw Error("Missing original collocation observation point");
  expose=new Function("require","module",source.slice(0,cut)+"\nreturn {J,points,jacobi,inv,evaluate,scale,scale2,r,Nt,M,N,wave,lat};\n}\nreturn collocationTrial;")(require,{});
 }
 return expose(v,raw,geo,kernel,{angles});
}
const dot=(a,b)=>{let s=0;for(let i=0;i<a.length;i++)s+=a[i]*b[i];return s;};
const peak=a=>{let z=0;for(const x of a)z=Math.max(z,Math.abs(x));return z;};
function prepare(v,raw,geo,{angles=256}={}){
 const o=original(v,raw,geo,angles),{J,points,jacobi,inv,evaluate,scale,scale2,r,Nt,M,N,wave,lat}=o,Q=M+1,size=3*(N+1)*Q,base=evaluate(J,true),coeff=[];
 for(const P of points){
  if(P.cell<0){coeff.push(null);continue;}
  const [z,sf,af]=jacobi(J[P.cell],J[P.cell+1],P.h,P.x),s=inv(sf),a=inv(af),t=inv(z.map((v,k)=>-wave[k]*v),true),tt=inv(z.map((v,k)=>-(wave[k]**2)*v)),mm=inv(sf.map((v,k)=>-wave[k]*v),true);
  const c=Array.from({length:5},()=>new Float64Array(Nt)),rp=P.r,r2=rp*rp,r3=r2*rp,r4=r2*r2,E=P.E,p=P.p;
  for(let j=0;j<Nt;j++){const V=rp*mm[j]-t[j];c[0][j]=(E*tt[j]+rp*s[j])/r2;c[1][j]=a[j]/rp-p*tt[j]/r3;c[2][j]=(E*a[j]-p*s[j]/rp)/r2;c[3][j]=-2*E*V/r3;c[4][j]=(2*E*V+2*p*t[j])/r4;}
  coeff.push(c);
 }
 function decode(x){return Array.from({length:N+1},(_,i)=>Array.from({length:3},(_,d)=>Float64Array.from(x.subarray((3*i+d)*Q,(3*i+d+1)*Q),v=>v/(d===0?1:d===1?scale:scale2))));}
 function encode(U){const x=new Float64Array(size);for(let i=0;i<=N;i++)for(let d=0;d<3;d++)for(let k=0;k<Q;k++)x[(3*i+d)*Q+k]=U[i][d][k]*(d===0?1:d===1?scale:scale2);return x;}
 function apply(x){
  const U=decode(x),out=new Float64Array(size);let fullAngularMax=0;
  for(let pidx=0;pidx<points.length;pidx++){
   const P=points[pidx];if(P.cell<0){for(let k=0;k<Q;k++)out[pidx*Q+k]=x[3*P.i*Q+k];continue;}
   const [z,sf,af]=jacobi(U[P.cell],U[P.cell+1],P.h,P.x),s=inv(sf),a=inv(af),t=inv(z.map((v,k)=>-wave[k]*v),true),tt=inv(z.map((v,k)=>-(wave[k]**2)*v)),mm=inv(sf.map((v,k)=>-wave[k]*v),true),c=coeff[pidx],F=new Float64Array(Nt),im=new Float64Array(Nt);
   for(let j=0;j<Nt;j++){F[j]=c[0][j]*a[j]+c[1][j]*s[j]+c[2][j]*tt[j]+c[3][j]*mm[j]+c[4][j]*t[j];fullAngularMax=Math.max(fullAngularMax,Math.abs(F[j]));}
   lat.fft(F,im,false);for(let k=0;k<Q;k++)out[pidx*Q+k]=F[k]*(k?2:1)/Nt*scale2;
  }
  return {vector:out,fullAngularMax};
 }
 // The angular means enter only this block preconditioner. apply() retains all coefficients.
 const factors=new Float64Array(Q*(N+1)*27);
 for(let k=0;k<Q;k++)for(let i=0;i<=N;i++){
  const L=Array(9).fill(0),A=Array(9).fill(0),H=Array(9).fill(0),kk=wave[k]*wave[k];
  for(let e=0;e<3;e++){
   const pidx=3*i+e,P=points[pidx],row=base.rows[pidx];if(P.cell<0){A[3*e]=1;continue;}
   for(let col=0;col<6;col++){const node=P.cell+(col>=3?1:0),[b,s,a]=P.phi[col],block=node<i?L:node>i?H:A;block[3*e+col%3]+=scale2*(row.B*a+row.S*s-row.H*kk*b);}
  }
  const off=(k*(N+1)+i)*27;
  if(i){const prev=off-27+18;for(let u=0;u<3;u++)for(let g=0;g<3;g++)for(let j=0;j<3;j++)A[3*u+j]-=L[3*u+g]*factors[prev+3*g+j];}
  const mat=Array.from({length:3},(_,u)=>[...A.slice(3*u,3*u+3),...Array.from({length:3},(_,j)=>u===j?1:0)]);
  for(let col=0;col<3;col++){
   let pivot=col;for(let j=col+1;j<3;j++)if(Math.abs(mat[j][col])>Math.abs(mat[pivot][col]))pivot=j;
   [mat[col],mat[pivot]]=[mat[pivot],mat[col]];const p=mat[col][col];if(Math.abs(p)<1e-16)throw Error("Original mean-block pivot");
   for(let j=col;j<6;j++)mat[col][j]/=p;
   for(let j=0;j<3;j++)if(j!==col){const t=mat[j][col];for(let q=col;q<6;q++)mat[j][q]-=t*mat[col][q];}
  }
  const inverse=mat.flatMap(row=>row.slice(3)),C=Array(9).fill(0);for(let u=0;u<3;u++)for(let j=0;j<3;j++)for(let g=0;g<3;g++)C[3*u+j]+=inverse[3*u+g]*H[3*g+j];
  factors.set(L,off);factors.set(inverse,off+9);factors.set(C,off+18);
 }
 function precondition(rhs){
  const out=new Float64Array(size),d=new Float64Array(3*(N+1));
  for(let k=0;k<Q;k++){
   for(let i=0;i<=N;i++){
    const off=(k*(N+1)+i)*27,b=[rhs[3*i*Q+k],rhs[(3*i+1)*Q+k],rhs[(3*i+2)*Q+k]];
    if(i)for(let u=0;u<3;u++)for(let g=0;g<3;g++)b[u]-=factors[off+3*u+g]*d[3*(i-1)+g];
    for(let u=0;u<3;u++){let v=0;for(let g=0;g<3;g++)v+=factors[off+9+3*u+g]*b[g];d[3*i+u]=v;}
   }
   for(let i=N-1;i>=0;i--){const off=(k*(N+1)+i)*27+18;for(let u=0;u<3;u++)for(let g=0;g<3;g++)d[3*i+u]-=factors[off+3*u+g]*d[3*(i+1)+g];}
   for(let i=0;i<=N;i++)for(let d0=0;d0<3;d0++)out[(3*i+d0)*Q+k]=d[3*i+d0];
  }
  return out;
 }
 function boundary(lo,hi){
  const x=new Float64Array(size),shift=lo[0]||0,span=r[N]-r[0];
  for(let i=0;i<=N;i++)for(let k=0;k<Q;k++){
   const a=-(lo[k]||0)+(k?0:shift),b=-(hi[k]||0)+(k?0:shift),t=(r[i]-r[0])/span;
   x[3*i*Q+k]=i===0?a:i===N?b:(1-t)*a+t*b;x[(3*i+1)*Q+k]=(b-a)/span*scale;
  }
  return x;
 }
 function solve(lo,hi,{tolerance=2e-10,restart=18,cycles=3,onIteration=null}={}){
  const particular=boundary(lo,hi),forcing=apply(particular).vector.map(x=>-x);for(let k=0;k<Q;k++){forcing[k]=0;forcing[(3*N+2)*Q+k]=0;}
  const correction=new Float64Array(size),initial=Math.sqrt(dot(forcing,forcing)),history=[];let residual=forcing.slice(),relative=1;
  if(initial===0)return {jets:decode(particular).map(n=>n.map(row=>Array.from(row,x=>-x))),base_shift:lo[0]||0,history,relative:0,max_projected_linear_residual:0,full_angular_linear_residual:0};
  for(let cycle=0;cycle<cycles&&relative>tolerance;cycle++){
   const beta=Math.sqrt(dot(residual,residual)),basis=[residual.map(x=>x/beta)],P=[],H=Array.from({length:restart+1},()=>new Float64Array(restart)),G=new Float64Array(restart+1),cs=[],sn=[];G[0]=beta;let m=0;
   for(let k=0;k<restart;k++){
    const p=precondition(basis[k]),v=apply(p).vector;P.push(p);
    for(let pass=0;pass<2;pass++)for(let j=0;j<=k;j++){const h=dot(v,basis[j]);H[j][k]+=h;for(let i=0;i<size;i++)v[i]-=h*basis[j][i];}
    H[k+1][k]=Math.sqrt(dot(v,v));if(H[k+1][k])basis.push(v.map(x=>x/H[k+1][k]));
    for(let j=0;j<k;j++){const a=H[j][k],b=H[j+1][k];H[j][k]=cs[j]*a+sn[j]*b;H[j+1][k]=-sn[j]*a+cs[j]*b;}
    const a=H[k][k],b=H[k+1][k],norm=Math.hypot(a,b);cs[k]=a/norm;sn[k]=b/norm;H[k][k]=norm;H[k+1][k]=0;G[k+1]=-sn[k]*G[k];G[k]*=cs[k];m=k+1;
    if(onIteration)onIteration({cycle,iteration:k+1,estimated_relative:Math.abs(G[k+1])/initial});
    if(Math.abs(G[k+1])<tolerance*initial||basis.length<=k+1)break;
   }
   const y=new Float64Array(m);for(let j=m-1;j>=0;j--){let z=G[j];for(let k=j+1;k<m;k++)z-=H[j][k]*y[k];y[j]=z/H[j][j];for(let i=0;i<size;i++)correction[i]+=y[j]*P[j][i];}
   const actual=apply(correction).vector;residual=forcing.map((x,i)=>x-actual[i]);relative=Math.sqrt(dot(residual,residual))/initial;history.push({cycle,steps:m,relative});
  }
  const total=particular.map((x,i)=>x+correction[i]);for(let k=0;k<Q;k++){total[k]=particular[k];total[3*N*Q+k]=particular[3*N*Q+k];}
  const check=apply(total);let projected=0;for(let p=0;p<points.length;p++)if(points[p].cell>=0)for(let k=0;k<Q;k++)projected=Math.max(projected,Math.abs(check.vector[p*Q+k])/scale2);
  return {jets:decode(total).map(n=>n.map(row=>Array.from(row,x=>-x))),base_shift:lo[0]||0,history,relative,max_projected_linear_residual:projected,full_angular_linear_residual:check.fullAngularMax};
 }
 function centeredCheck(direction,factor=1024){
  const U=decode(direction),plus=J.map((n,i)=>n.map((row,d)=>row.map((x,k)=>x+factor*U[i][d][k]))),minus=J.map((n,i)=>n.map((row,d)=>row.map((x,k)=>x-factor*U[i][d][k]))),a=evaluate(plus,false),b=evaluate(minus,false),linear=apply(direction).vector;let error=0,norm=0;
  for(let p=0;p<points.length;p++)if(points[p].cell>=0)for(let k=0;k<Q;k++){const fd=-(a.rows[p].rhs[k]-b.rows[p].rhs[k])/(2*factor);error=Math.max(error,Math.abs(fd-linear[p*Q+k])/scale2);norm=Math.max(norm,Math.abs(linear[p*Q+k])/scale2);}
  return {factor,max_error:error,linear_max:norm,relative:error/Math.max(norm,1e-300)};
 }
 return {base_residual:base.max,minimum_B:base.minden,angles:Nt,modes:M,cells:N,scale,apply,decode,encode,boundary,solve,centeredCheck};
}
module.exports={prepare};
