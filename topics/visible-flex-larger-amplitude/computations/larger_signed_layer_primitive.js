'use strict';
/** Angular primitive of the unit, D2-symmetric Darboux tangent.
 * For the continuous reconstruction average the given meridional IVP position z
 * over the same material clock as the hoop integral. Its first two derivatives
 * are the averages of S_z and ell N_z by that IVP. Thus there is a single center
 * function. The arrays below use angular quadrature, meridional RK evaluation,
 * a Fourier primitive with zero mean, and derivatives of the same cubic state.
 * Q and radial station counts are numerical sampling parameters.
 */
function primitiveReconstruct(z,m,base,px,qq,mesh,frames,interpolateState){
 if(!m.reciprocal)throw Error("angular primitive expects reciprocal or curvature-mass shoulder variables");
 const g=m.g,Q=qq.length,H=4*(Q-1),j=z.j,sgn=[[1,1,1],[-1,1,1],[-1,-1,1],[1,-1,1]];
 const sinInt=Array.from({length:H},(_,l)=>{let v=0;for(let n=1;n<H/2;n++)v+=2*Math.sin(2*Math.PI*n*l/H)/(H*n);return v;});
 const T=Array.from({length:Q},(_,i)=>Array.from({length:3},(_,k)=>{let a=new Float64Array(Q);for(let l=0;l<H;l++){let q=Math.floor(l/(Q-1)),s=l%(Q-1),d=q%2?Q-1-s:s;a[d]+=sinInt[(i-l+H)%H]*sgn[q][k]*(q%2?-1:1);}return a;}));
 function deriv(t){let lo=0,hi=base.x.length-1;while(hi-lo>1){let k=(lo+hi)>>1;if(base.x[k]>t)hi=k;else lo=k;}let h=base.x[hi]-base.x[lo],u=(t-base.x[lo])/h;return base.Y[lo].map((v,k)=>6*u*(1-u)*(base.Y[hi][k]-v)/h+(1-4*u+3*u*u)*base.rate[lo][k]+(-2*u+3*u*u)*base.rate[hi][k]);}
 const second=new Map(),cc=px.map(a=>Array.from({length:j},(_,k)=>Math.cos((2*k+2)*a))),ss=px.map(a=>Array.from({length:j},(_,k)=>Math.sin((2*k+2)*a)));
 let out=[];
 for(let z0=0;z0<mesh.length;z0++){
  let s=mesh[z0],x=s/g.E,[r,p,K]=g.val(x),Y=interpolateState(base,x),dy=deriv(x),F=frames[z0],A=Float64Array.from(F),D2=new Float64Array(3*Q),d0=new Float64Array(Q*3),d1=new Float64Array(Q*3),d2=new Float64Array(Q*3),center=[0,0,0];
  if(m.recover){const info=m.recover(x,Y,z.p),A=new Float64Array(j+1);for(let u=0;u<m.Z.length;u++){let a=info.w.rho[u]/(m.Z.length*g.rs*info.R[u]**2);A[0]+=a;for(let k=0;k<j;k++)A[k+1]+=a*m.Z[u][k];}let h=-dy[0]/r-Y[0]*p*g.E/(r*r);for(let k=1;k<=j;k++)h-=A[k]*dy[k];dy[0]=h/A[0];Y[0]=info.R0;}
  for(let i=0;i<Q;i++){let R=Y[0],V=0,Rx=dy[0],Vx=0;for(let k=0;k<j;k++){R+=cc[i][k]*Y[k+1];V+=ss[i][k]*Y[j+k+1];Rx+=cc[i][k]*dy[k+1];Vx+=ss[i][k]*dy[j+k+1];}
   let m=-V/R,l=-K*R-V*V/R,ms=-(Vx*R-V*Rx)/(g.E*R*R),v=12*i,wt=(i===0||i===Q-1?.5:1)/(Q-1);
   center[0]+=wt*F[v+2];center[1]+=wt*F[v+5];center[2]+=wt*l*F[v+11];
   for(let k=0;k<3;k++){let h=3*i+k,S=F[v+k+3],Et=F[v+k+6],N=F[v+k+9];d0[h]=Et;d1[h]=m*N;d2[h]=ms*N-m*l*S-m*m*Et;}
  }
  for(let i=0;i<Q;i++)for(let k=0;k<3;k++){let a=0,b=0,c=0,tr=T[i][k];for(let q=0;q<Q;q++){let ix=3*q+k;a+=tr[q]*d0[ix];b+=tr[q]*d1[ix];c+=tr[q]*d2[ix];}
   A[12*i+k]=r*a+(k===2?center[0]:0);A[12*i+3+k]=-p*a+r*b+(k===2?center[1]:0);
   D2[3*i+k]=-K*r*a-2*p*b+r*c+(k===2?center[2]:0);}
  out.push(A);second.set(s,D2);
 }
 return {frames:out,second};
}
module.exports={primitiveReconstruct};
