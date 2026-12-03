'use strict';
// R286 whole-cell constants and actual curvature bounds.
// Inputs are the original finite-angle polynomial balls; r/rp/rpp contain the
// true common meridian enclosures. This module never constructs a replacement g.
const p=require('./certified_signed_polynomial.cjs');
const {physicalResidualDerivativeUpper}=require('./posterior_signed_geometry.cjs');
const S=p.SCALE,max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
const down=(a,b)=>{if(a<0n||b<0n)throw Error('Nonnegative lower product required');return p.floor(a*b,S);};
const up=p.productUp,div=p.quotientUp;
function originalConstants(z){
 const {r,rpp,M,N,Mx,Nx,J,Jx}=z;
 const rr=p.range(r),nr=p.range(N),jr=p.range(J),rmin=rr[0],nmin=-nr[1],jmin=jr[0];
 if(rmin<=0n||nmin<=0n||jmin<=0n)throw Error('Unpaid radius, negative N, or chart lower bound');
 const A=p.sub(p.mul(M,M),p.mul(r,rpp)),L=div(p.bound(A),nmin);
 const numerator=p.sub(p.mul(p.mul(p.mul(p.integer(2),M),Mx),N),p.mul(A,Nx));
 const Lu=div(p.bound(numerator),down(jmin,down(nmin,nmin))),pu=div(p.bound(Mx),down(rmin,jmin)),T=p.normUp([Lu,pu]);
 const args={Jmin:jmin,Jx:p.bound(Jx),Nmin:nmin,Nx:p.bound(Nx),frequency:z.frequency};
 return {rmin,rmax:rr[1],nmin,jmin,L,T,
  eeu:physicalResidualDerivativeUpper({...args,epsilon:z.ee}),
  evu:physicalResidualDerivativeUpper({...args,epsilon:z.ev})};
}
function minimumAbs(lo,hi){return lo<=0n&&hi>=0n?0n:min(p.abs(lo),p.abs(hi));}
function normDown(values){let x=p.normUp(values);if(x*x>values.reduce((s,a)=>s+a*a,0n))x--;return x;}
function curvatureUpper(z){
 const {r,rp,M,N,e,v,vx,A,B,Bu,constants}=z,{rmin,rmax,L,jmin}=constants;
 if([A,B,Bu].some(x=>x<0n))throw Error('Negative error bound');
 const V=p.range(p.add(r,v[1])),sr=p.range(v[2]);
 const vlo=V[0]-B,vhi=V[1]+B,slo=sr[0]-B,shi=sr[1]+B;
 const Vmax=max(p.abs(vlo),p.abs(vhi)),Smax=max(p.abs(slo),p.abs(shi)),Pmax=p.bound(v[0])+B;
 const hmin=normDown([minimumAbs(vlo,vhi),minimumAbs(slo,shi)]);
 if(hmin<=0n)throw Error('Actual transverse tangent lacks a positive lower bound');
 const h2=down(hmin,hmin),h3=down(h2,hmin);
 if(h2<=0n||h3<=0n)throw Error('Unpaid actual tangent powers');
 const mb=p.bound(p.sub(M,e[1]))+A,rc=p.bound(p.add(rp,e[2]))+A;
 const su=min(div(up(Vmax,mb)+up(Smax,rc),hmin),mb+div(up(Smax,rc),hmin));
 const nra=div(p.bound(p.add(N,p.mul(r,e[0])))+up(rmax,A),rmin);
 const Qu=div(p.bound(vx[1]),jmin)+Bu,Su=div(p.bound(vx[2]),jmin)+Bu;
 const k11=L,k12=div(su+up(Pmax,L),hmin);
 // Substitute b_uu before taking absolute values: one P*b_su cancels.
 const k22=div(nra,hmin)+div(up(Pmax,su),h2)
  +div(up(Vmax,Su)+up(Smax,Qu),h3)+div(up(up(Pmax,Pmax),L),h2);
 return {principal_curvature_upper:max(k11,k22)+k12,k11,k12,k22,hmin,
  actual_b_su_upper:su,physical_Q_u_upper:Qu,physical_S_u_upper:Su};
}
module.exports={originalConstants,curvatureUpper};
