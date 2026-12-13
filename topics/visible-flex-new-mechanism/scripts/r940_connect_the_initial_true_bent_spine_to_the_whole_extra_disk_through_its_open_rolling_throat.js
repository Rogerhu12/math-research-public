'use strict';
const {setup}=require('./r940_open_an_inward_center_corridor_from_the_bent_polar_spine_to_infinity_on_the_widened_screw.js');
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {projectedStrip}=require('./r940_certify_the_two_rolling_sides_and_initial_diameter_of_the_material_strip_crossing_the_missing_disk.js');
const points=[[0,0,0],[-91,11,-5],[-164,38,-22],[-217,85,-57],[-226,150,-114],[-198,227,-150],[-143,291,-154],[-77,336,-126],[-19,386,-96],[27,455,-97],[63,520,-135],[76,542,-154]];
function verify(F=1536,subdivision=20,nb=48){
 const {cfg,base}=certifiedBase(),{I,Q,zero,one,pi,add,sub,neg,mul,div,root,sq,scale,trig}=base.g;
 const {centerDistance,moving}=setup(base.g,points,false);
 const dot=(v,w)=>v.map((q,i)=>mul(q,w[i])).reduce(add),norm=v=>root(v.map(sq).reduce(add));
 const diff=(v,w)=>v.map((x,i)=>sub(x,w[i])),cross=(v,w)=>v.map((_,i)=>sub(mul(v[(i+1)%3],w[(i+2)%3]),mul(v[(i+2)%3],w[(i+1)%3])));
 const v=points.map(p=>p.map(x=>Q(x,100))),P=v[v.length-1],axis=[4,7,-6].map(z=>div(I(z),root(I(101))));
 const rad=Q(187,100),R=Q(87,100),range=(lo,hi)=>div(mul(pi,[I(lo)[0],I(hi)[1]]),I(180)),cs=(lo,hi)=>{const q=range(lo,hi);return [trig(q,true),trig(q,false)]};
 let low=100,high=0,limiting=null,count=0;
 function take(p,label){const q=centerDistance(p);if(q<low){low=q;limiting=label;}count++;}
 function diameter(p,extra=zero){for(let x of v)high=Math.max(high,add(norm(diff(x,p)),extra)[1]);}
 const shared=makeSharedLatitudeTable(base,F,subdivision),h=Q(-245,1000),tab=relativeTongueTable(shared,cfg,...h,F,subdivision,121,192);
 const E=tab.anchor.T.map(q=>div(q,norm(tab.anchor.T))),N=tab.anchor.N,J=cross(E,N),O=diff(tab.anchor.v[0],N);
 for(const t of [tab,projectedStrip(tab,base.g,F,nb,[311,348,805])]){
   const m=moving(t);if(m.min<low){low=m.min;limiting='moving screw';}count+=m.count;
   for(let i=0;i<t.world.length;i++){
    const A=diff(t.midpoints[i].v[2],O),T=t.world[i].T,Np=t.world[i].Np,nr=div(norm(T),Q(92,100))[1];
    const c=[E,N,J].map(q=>{const D=dot(q,Np),nd=[Math.max(-nr,D[0]),Math.min(nr,D[1])];
       return add(dot(q,A),mul(sub(dot(q,T),mul(R,nd)),scale([-t.dt[1],t.dt[1]],.5)));});
    diameter(c);
   }
 }
 const two=I(2),negSphereCenter=I(-2.225913,-2.225563),nRad=add(I(1.23025,1.23027),R);
 for(let x=0;x<360;x++){
  const [ca,sa]=cs(x,x+1);
  take([zero,mul(rad,ca),mul(rad,sa)],['waist',x]);
  if(x>=80&&x<230)for(let t=0;t<90;t++){const [ct,st]=cs(t,t+1),k=sub(two,mul(rad,sa));take([mul(k,st),mul(rad,ca),sub(two,mul(k,ct))],['bend',x,t]);}
  const pTable=[[0,48,82],[48,65,78],[65,82,73],[82,262,0],[262,268,12],[268,277,46],[277,289,69],[289,302,78],[302,360,82]];
  const nTable=[[0,30,86],[30,48,83],[48,53,77],[53,58,-10],[58,260,-13],[260,265,-10],[265,273,77],[273,292,83],[292,360,86]];
  for(const [pos,table] of [[true,pTable],[false,nTable]]){
   for(let b=table.find(k=>k[0]<=x&&x<k[1])[2];b<90;b++){
    const [cb,sb]=cs(b,b+1);
    take(pos?[sub(two,mul(rad,mul(sa,cb))),mul(rad,mul(ca,cb)),add(two,mul(rad,sb))]:
     [sub(negSphereCenter,mul(nRad,sb)),mul(nRad,mul(ca,cb)),mul(nRad,mul(sa,cb))],[pos?'positive cap':'negative cap',x,b]);}
  }
  const maxS=x>=58&&x<260?198:x>=260&&x<274?32:0;
  for(let i=0;i<maxS;i++){
    const z=[Q(i,100)[0],Q(i+1,100)[1]],rr=add(rad,mul([Q(45,1000)[0],Q(57,1000)[1]],sq(z)));
    // Safe axial enclosure on each meridian interval follows from the original Z bounds and G series.
    const oldZ=mul(z,[Q(-913,1000)[0],Q(-88,100)[1]]);
    take([oldZ,mul(rr,ca),mul(rr,sa)],['negative neck',x,i]);
  }
 }
 // All rigid inward centers, including the old spine, and the donor's short spindle.
 diameter([negSphereCenter,zero,zero],I(.367));diameter([two,zero,two],I(.13));diameter([zero,zero,zero],Q(13,100));
 for(let i=0;i<120;i++){const q=mul(pi,[Q(i,240)[0],Q(i+1,240)[1]]);
  diameter([scale(trig(q,false),2),zero,scale(sub(one,trig(q,true)),2)],I(.13));}
 // Negative inner radii <=.13+.057s², and their axial position ranges between -1.093s and -.99s.
 for(let i=0;i<198;i++){const z=[Q(i,100)[0],Q(i+1,100)[1]],rr=add(Q(13,100),mul(Q(57,1000),sq(z)));
   for(const p of v){const dz=sub(p[0],mul(z,[Q(-1093,1000)[0],Q(-99,100)[1]])),radial=add(root(add(sq(p[1]),sq(p[2]))),rr);high=Math.max(high,root(add(sq(dz),sq(radial)))[1]);}}
 const q=Q(92,100),chi=Q(-21,100),c=root(sub(one,sq(chi))),b=add(mul(add(one,q),chi),Q(-2,100));
 for(const v0 of [P,P.map((x,i)=>add(x,mul(b,axis[i])))])diameter(v0,I(.13));
 for(const a of v)diameter(a);
 // Minimize over the full azimuth and all future translations by a nonnegative amount on its axis.
 const mer=[];
 for(let j=-13;j<90;j+=.5){const [cc,ss]=cs(j,j+.5);mer.push([mul(rad,cc),mul(rad,ss)]);}
 for(let j=-13;j<0;j+=.5){const [cc,ss]=cs(j,j+.5);mer.push([sub(mul(add(one,q),c),mul(sub(q,R),cc)),sub(mul(add(one,q),chi),mul(sub(q,R),ss))]);}
 mer.push([add(sub(mul(add(one,q),c),q),R),[b[0],mul(add(one,q),chi)[1]]]);
 for(let i=0;i+1<v.length;i++)for(let j=0;j<80;j++){
   const w=v[i].map((p,k)=>add(sub(p,P[k]),mul([Q(j,80)[0],Q(j+1,80)[1]],sub(v[i+1][k],p))));
   const z=dot(w,axis),rho=norm(cross(w,axis));
   for(const [r,h] of mer){const zz=sub(h,z),axial=[Math.max(0,zz[0]),Math.max(0,zz[1])];
    const d=root(add(sq(sub(rho,r)),sq(axial)))[0];
    if(d<low){low=d;limiting=['returned disk',i,j];}count++;}
 }
 return {count,low,high,limiting};
}
if(require.main===module){const q=verify();console.log(JSON.stringify(q));if(q.low<=1.74||q.high>=6.91771)throw Error('initial core connection not enclosed');}
module.exports={verify,points};