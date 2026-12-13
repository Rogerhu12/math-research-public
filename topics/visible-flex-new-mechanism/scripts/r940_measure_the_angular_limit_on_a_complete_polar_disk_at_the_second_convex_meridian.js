'use strict';
const {records,hull}=require('./r940_six_explicit_equal_perimeter_convex_profiles_for_the_second_closed_meridian_on_the_three_pole_handle.js');
const {certifiedBase}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {localTongueFrame}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');

function terminal(){
 const {base,cfg}=certifiedBase(),g=base.g,{I,Q,pi,add,sub,mul,div,scale,sq,root,trig}=g;
 const F=3072,steps=48,group=24,h=Q(1557,1000),h2=sq(h),ex0=base.analytic.extrema(I(h[0])),ex1=base.analytic.extrema(I(h[1]));
 const H={h,h2,om:[ex0.omega[0],ex1.omega[1]],peak:[ex1.peak[0],ex0.peak[1]]};
 const k0=88*F/192,delta=div(scale(pi,4),I(F*steps)),start=scale(delta,k0*steps);
 const foot=localTongueFrame(base,cfg,H,start),anchor={N:foot.n,T:foot.T,Np:foot.Np,v:[[foot.r,I(0),I(0)]]};
 const midpoints={},cap=Q(100,92),absmax=x=>Math.max(-x[0],x[1]);let phaseIntegral=I(0),Z=I(0);
 for(let k=k0*steps;k<(1661*steps);k++){
  const dw=delta,lo=scale(dw,k),hi=scale(dw,k+1),wide=base.analytic.evaluate([lo[0],hi[1]]),mid=scale(dw,k+.5);
  const j=base.analytic.evaluate(mid),m=localTongueFrame(base,cfg,H,mid),gap=sub(sq(wide.j),h2);
  const B=add(div(I(absmax(wide.Kp)),scale(root(wide.K),2)),mul(wide.K,cap));
  const upDerivative=mul(I(absmax(h)),add(div(B,gap),div(mul(scale(wide.j,2),mul(I(absmax(wide.jp)),root(wide.K))),sq(gap))));
  const Zp=mul(m.zp,sub(I(1),div(h2,sq(j.j))));
  const eZ=scale(mul(sq(dw),B),.25)[1],eU=scale(mul(sq(dw),upDerivative),.25)[1];
  phaseIntegral=add(phaseIntegral,add(mul(m.up,dw),[-eU,eU]));Z=add(Z,add(mul(Zp,dw),[-eZ,eZ]));
  if((k+1)%steps!==steps/2)continue;
  const i=Math.floor((k+1)/steps),f=localTongueFrame(base,cfg,H,hi),L=sub(f.L,foot.L);
  const phi=mul(H.om,add(L,phaseIntegral)),height=add(Z,mul(h,L)),co=trig(phi,true),si=trig(phi,false);
  midpoints[i]={X:[mul(co,f.r),mul(si,f.r),height],N:[sub(mul(co,f.n[0]),mul(si,f.n[1])),add(mul(si,f.n[0]),mul(co,f.n[1])),f.n[2]]};
 }
 const t={anchor,midpoints};
 const dot=(v,w)=>v.map((x,j)=>mul(x,w[j])).reduce(add),unit=v=>v.map(x=>div(x,root(dot(v,v))));
 const cross=(v,w)=>v.map((_,i)=>sub(mul(v[(i+1)%3],w[(i+2)%3]),mul(v[(i+2)%3],w[(i+1)%3])));
 const R0=Q(87,100),a=Q(9,10),N=t.anchor.N,A=unit(t.anchor.T.map((x,j)=>sub(x,mul(R0,t.anchor.Np[j]))));
 const U=cross(A,N),co=trig(div(pi,I(60)),true),si=trig(div(pi,I(60)),false);
 const E=A.map((x,j)=>add(mul(co,x),mul(si,U[j]))),e=A.map((x,j)=>sub(mul(co,U[j]),mul(si,x)));
 const C=t.anchor.v[0].map((x,j)=>sub(x,mul(a,N[j])));
 const vertices=hull(records[5].vertices),p=vertices[8],perimeter=vertices.reduce((v,u,i)=>{
  const z=vertices[(i+1)%vertices.length];return add(v,root(I((z[0]-u[0])**2+(z[1]-u[1])**2)));
 },I(0));
 const factor=div(sub(Q(855,100),mul(pi,Q(18,10))),perimeter),center=[scale(factor,p[0]),scale(factor,p[1]),Q(82,100)];

 const observations=[];
 for(const [rn,rd] of [[87,100],[866,1000],[83,100]]){
  const R=Q(rn,rd),row={r:rn/rd,angles:[]};
  for(const am of [2900,2950,2990,3000,3010,3050,3100,3400,3450,3500,7000,7100,7150,7200,7250,7300,8000]){
   const alpha=am/1000,angle=mul(pi,Q(am,180000)),l=add(a,R),horizontal=mul(l,trig(angle,false)),vertical=mul(l,trig(angle,true));
   let bound=Infinity,witness=null,low=-Infinity;
   for(let i=1580;i<=1660;i++){
    const mid=t.midpoints[i];
    const old=mid.X.map((x,j)=>sub(sub(x,mul(R,mid.N[j])),C[j]));
    const v=[e,N,E].map((v,k)=>sub(dot(v,old),center[k]));
    const rho=root(add(sq(v[0]),sq(v[1]))),distance=root(add(sq(sub(rho,horizontal)),sq(sub(v[2],vertical))));
    if(distance[1]<bound){bound=distance[1];low=distance[0];witness=i;}
   }
   row.angles.push({alpha,witness,bound,lower:low,fails:bound<2*R[0]});
  }
  observations.push(row);
 }
 return {F,steps,group,observations};
}
if(require.main===module)console.log(JSON.stringify(terminal()));
module.exports={terminal};
