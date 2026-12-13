'use strict';

const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {projectedStrip}=require('./r940_certify_the_two_rolling_sides_and_initial_diameter_of_the_material_strip_crossing_the_missing_disk.js');

function initial(F=1536,subdivision=20,nb=48){
 const {cfg,base}=certifiedBase(),shared=makeSharedLatitudeTable(base,F,subdivision);
 const {I,Q,zero,one,add,sub,mul,div,neg,sq,scale,root}=base.g,R=Q(87,100),rr=I(1),chi=Q(-21,100);
 const p=[76,542,-154].map(x=>Q(x,100)),n=[4,7,-6].map(k=>div(I(k),root(I(101))));
 const norm=v=>root(v.map(sq).reduce(add)),dot=(a,b)=>a.map((v,i)=>mul(v,b[i])).reduce(add);
 const minus=(a,b)=>a.map((v,i)=>sub(v,b[i]));
 const cross=(v,w)=>v.map((_,i)=>sub(mul(v[(i+1)%3],w[(i+2)%3]),mul(v[(i+2)%3],w[(i+1)%3])));
 const h=Q(-245,1000),tab=relativeTongueTable(shared,cfg,h[0],h[1],F,subdivision,121,192);
 const E=tab.anchor.T.map(q=>div(q,norm(tab.anchor.T))),N=tab.anchor.N,J=cross(E,N),O=minus(tab.anchor.v[0],N);
 const bottom=add(mul(add(rr,Q(92,100)),chi),Q(-2,100)),tip=p.map((x,i)=>add(x,mul(bottom,n[i])));
 const extent=[-100,-100];let diameter=0, minTip=100,count=0;
 for(const t of [tab,projectedStrip(tab,base.g,F,nb,[311,348,805])])for(let i=0;i<t.world.length;i++)for(let d=0;d<=1;d++){
  const v=minus(t.midpoints[i].v[2-d],O),T=t.world[i].T,Np=t.world[i].Np;
  const deriv=d?R:neg(R),nr=div(norm(T),Q(92,100))[1];
  const coords=[E,N,J].map(q=>{
   const raw=dot(q,Np),normalSlope=[Math.max(-nr,raw[0]),Math.min(nr,raw[1])];
   return add(dot(q,v),mul(add(dot(q,T),mul(deriv,normalSlope)),scale([-t.dt[1],t.dt[1]],.5)));
  });
  extent[d]=Math.max(extent[d],dot(n,coords)[1]);if(!d)diameter=Math.max(diameter,norm(minus(p,coords))[1]);else minTip=Math.min(minTip,norm(minus(tip,coords))[0]);count++;
 }
 // Symmetric signed spheres about C+ on the positive side, and the complete quarter-circle elbow.
 const positive=[I(2),zero,I(2)],distance=Q(22256,10000),negCenter=[neg(distance),zero,zero];
 const pi=base.g.pi,trig=base.g.trig,rad=Q(12303,10000),sourceUncertainty=Q(1,1000);
 function supportAndDiameter(center,radii,uncertainty=zero){
  for(let d=0;d<2;d++)extent[d]=Math.max(extent[d],add(add(dot(center,n),radii[d]),uncertainty)[1]);
  diameter=Math.max(diameter,add(add(norm(minus(p,center)),radii[0]),uncertainty)[1]);
 }
 supportAndDiameter(positive,[sub(one,R),add(one,R)]);
 supportAndDiameter(negCenter,[sub(rad,R),add(rad,R)],sourceUncertainty);
 for(let i=0;i<128;i++){
   const t=mul(pi,[Q(i,256)[0],Q(i+1,256)[1]]);
   supportAndDiameter([scale(trig(t,false),2),zero,scale(sub(one,trig(t,true)),2)],[sub(one,R),add(one,R)]);
 }
 // Negative neck. Directed axial and transverse inequalities from the two-pole proof.
 const pp=root(add(sq(p[1]),sq(p[2]))),nt=root(add(sq(n[1]),sq(n[2])));
 for(let i=0;i<256;i++){
   const s=[Q(198*i,25600)[0],Q(198*(i+1),25600)[1]],ss=sq(s);
   for(let d=0;d<2;d++){
    const baseRad=d?add(one,R):sub(one,R),radial=add(baseRad,mul(Q(57,1000),ss));
    extent[d]=Math.max(extent[d],add(mul(n[0],mul(Q(-88,100),s)),mul(nt,radial))[1]);
    if(!d){
     const axial=add(p[0],mul(Q(1093,1000),s));
     diameter=Math.max(diameter,root(add(sq(axial),sq(add(pp,radial))))[1]);
    }
   }
 }
 // All established rigid outgoing centers have absolute second coordinate below 2.11.
 minTip=Math.min(minTip,sub(tip[1],Q(211,100))[0]);
 const spindleClearance=sub(sub(I(minTip),sub(rr,R)),scale(R,2))[0];
 const outerShoulderClearance=sub(sub(add(dot(n,p),bottom),I(extent[0])),scale(R,2))[0];
 const belowExterior=add(I(extent[1]),sub(scale(R,2),mul(sub(rr,R),chi)));
 const belowInterior=add(I(extent[0]),sub(scale(R,2),mul(add(rr,R),chi)));
 const centerHeight=dot(p,n),clearance=sub(centerHeight,[Math.max(belowExterior[0],belowInterior[0]),Math.max(belowExterior[1],belowInterior[1])])[0];
 const innerDiameter=add(I(diameter),sub(rr,R))[1];
 return {F,subdivision,nb,count,oldInwardProjection:extent[0],oldOutwardProjection:extent[1],centerHeight,clearance,spindleClearance,outerShoulderClearance,innerDiameter};
}
if(require.main===module){const result=initial();console.log(JSON.stringify(result,null,2));if(Math.min(result.clearance,result.spindleClearance,result.outerShoulderClearance)<=0||result.innerDiameter>=6.9177)throw Error('initial bulb window');}
module.exports={initial};
