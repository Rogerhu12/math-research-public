'use strict';
// Exact scalar gates for the entire copied R351 turning function and all intermediate shapes.
function q(n,d=1){return [BigInt(n),BigInt(d)]}
const A=q(90295047326479n,100000000000000n),G=q(110340656690n,100000000000n),k=q(3620163,1000000);
const b=q(9,20),R=q(16,25),r=q(23,200),one=q(1);
const mul=(a,b)=>[a[0]*b[0],a[1]*b[1]],add=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]],
 sub=(a,b)=>add(a,[-b[0],b[1]]),div=(a,b)=>[a[0]*b[1],a[1]*b[0]],sq=a=>mul(a,a),
 lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
const lo=mul(b,A),hi=mul(b,G);
const jr=sub(sq(hi),sq(lo)),gap=sub(hi,r);
const raw=mul(sub(R,hi),div(A,G)),central=sub(A,q(20985,1000000));
const ck={inner_curvature:lt(div(k,b),q(8046,1000)),all_exact_offsets_below_core:lt(add(hi,r),R),
 support_at_zero:lt(q(117,1000),raw),positive_support_plane_after_all_offsets:lt(r,lo),
 all_inner_points_below_497:lt(hi,q(497,1000)),
 central:lt(q(148,1000),mul(q(54252,100000),sub(one,div(R,central)))),
 donor_support:lt(q(144,1000),sub(q(7841799623n,10000000000n),R)),
 donor_axis:lt(add(div(R,q(2)),r),q(52817,100000)),
 // g(x)=(x²-lo²)/(x-r)^3 has derivative (3lo²-x²-2xr)/(x-r)^4.
 near_seam_monotone:lt(add(sq(hi),mul(q(2),mul(hi,r))),mul(q(3),sq(lo))),
 near_seam_raw_derivative:lt(div(mul(R,jr),mul(sq(gap),gap)),q(944,1000)),
 original_arm_clearance:lt(mul(q(2),r),sub(q(88278647,100000000),hi))};
if(Object.values(ck).some(x=>!x))throw Error(JSON.stringify(ck));
// Independent actual R351 test of the full tau column. Read the same source as its donor.
const arc=require('./3f95_short_arc_donor.cjs'),src=arc.source('arc'),U=arc.U;
const cuts=z=>[0,src.u0,src.u0+src.aw,U].filter(y=>y<z).concat([z]);
const integ=(f,z)=>arc.gridMoment(f,cuts(z))[0];
function jet(t,u,j,n){
 const v=x=>src.alpha(x)-x, a=x=>x+t*v(x),factor=(x,k)=>v(x)**k, d=src.kappa(u)-1;
 const cs=(x,phase,k)=>Math.cos(phase+k*Math.PI/2)*factor(x,k);
 if(j===0){
  const axis=integ(x=>Math.cos(U-a(x)-n*Math.PI/2)*factor(x,n)/Math.sin(U),U);
  return [.45*(axis+integ(x=>cs(x,a(x)+Math.PI/2,n),u)),
    .45*integ(x=>cs(x,a(x),n),u)]}
 const theta=a(u),dk=n?n*d*v(u)**(n-1):0,c=n*Math.PI/2;
 if(j===1)return [.45*cs(u,theta+Math.PI/2,n),.45*cs(u,theta,n)];
 return [-.45*((1+t*d)*Math.cos(theta+c)*v(u)**n+dk*Math.cos(theta+c-Math.PI/2)),
         -.45*((1+t*d)*Math.sin(theta+c)*v(u)**n+dk*Math.sin(theta+c-Math.PI/2))];
}
let error=0,gram=0;const dt=2**-15;
for(const t of [.19,.57,.83])for(let i=0;i<=28;i++){let u=Math.PI/3*(i+.25)/29;
 const tangent=jet(t,u,1,0);gram=Math.max(gram,Math.abs(tangent[0]**2+tangent[1]**2-.45**2));
 for(let j=0;j<=2;j++)for(let n=1;n<=2;n++){let a=jet(t+dt,u,j,n-1),b=jet(t-dt,u,j,n-1),c=jet(t,u,j,n);
 for(let k=0;k<2;k++)error=Math.max(error,Math.abs((a[k]-b[k])/(2*dt)-c[k]));}}
if(error>2e-8||gram>1e-14)throw Error(JSON.stringify({error,gram}));
console.log(JSON.stringify({all:ck,actual_r351_ramp:src.aw,finite_tau_columns_relative_to_absolute_norm_one:error,
 sampled_cylinder_gram_error:gram,case:'b=9/20 R=16/25 original true R351 angle and its full homotopy'}));
