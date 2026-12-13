'use strict';

const {checker}=require('./r940_price_every_convex_crosscut_pose_against_the_three_complete_polar_materials.js');
const {certifiedBase}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');

function evaluate(){
 const {base}=certifiedBase(),g=base.g;
 const {I,Q,pi,add,sub,mul,scale,sq,root,trig}=g;
 const radians=d=>mul(pi,Q(d,180)),sin=t=>trig(t,false),cos=t=>trig(t,true);
 const bands=[[0,5,Q(25,900)],[5,10,radians(5)],[10,20,radians(10)],[20,30,radians(20)],
  [30,35,radians(30)],[35,45,radians(35)],[45,60,radians(42)],[60,89.5,radians(50)],[89.5,90,pi]];
 let area=I(0),axial=I(0),equatorial=I(0);
 for(const [lo,hi,width] of bands){
  const a=mul(pi,Q(2*lo,360)),b=mul(pi,Q(2*hi,360));
  area=add(area,scale(mul(width,sub(sin(b),sin(a))),2));
  axial=add(axial,mul(width,sub(sq(sin(b)),sq(sin(a)))));
  const c2=add(scale(sub(b,a),.5),scale(sub(sin(scale(b,2)),sin(scale(a,2))),.25));
  equatorial=add(equatorial,scale(mul(sin(width),c2),2));
 }
 const axes=checker(48,2),r2=sq(Q(866,1000)),a2=Q(81,100);
 const limits={axis:Q(-632,1000),normal:Q(19,100),weight:Q(635,1000)};
 const kept=[];
 function price(lo,hi,den){
  const n=axes.fourthMarkerProjection(lo,hi,den);
  const weighted=add(area,add(mul(axial,n.axis),mul(equatorial,n.centerNormal)));
  return {...n,weighted};
 }
 let visits=0;
 function split(lo,hi,den,depth){
  visits++;let z;
  try{z=price(lo,hi,den);}catch(err){
   if(!/division by zero|no interval unit|disjoint physical frames/.test(err.message))throw err;
  }
  if(z&&z.axis[0]>limits.axis[1]&&z.centerNormal[0]>limits.normal[1]&&z.weighted[0]>limits.weight[1]){
   kept.push(z);return;
  }
  if(depth>=16)throw Error('unresolved fourth normal '+JSON.stringify({lo,hi,den,z}));
  split(2*lo,lo+hi,2*den,depth+1);split(lo+hi,2*hi,2*den,depth+1);
 }
 for(let j=0;j<24;j++)split(j,j+1,1,0);
 const side=root(sub(sub(I(1),sq(Q(55,100))),sq(limits.normal)));
 const lateral=sub(mul(side,sin(radians(50))),mul(limits.normal,cos(radians(50))));
 const maxAbs=root(add(sq(lateral),sq(limits.axis)));
 const polarAbs=add(Q(632,1000),sin(mul(pi,Q(1,360))));
 if(Math.max(maxAbs[1],polarAbs[1])>=sin(radians(57))[0])throw Error('overlap with old missing directions');
 const initial=price(0,0,1),baseCos=Q(55,100),strongCos=Q(61,100);
 if(initial.axis[1]>=-strongCos[1]||initial.weighted[0]<=.6437)throw Error('initial strengthened projection');
 const parallelArea=sub(mul(Q(9,10),Q(855,100)),mul(pi,Q(81,100)));
 const common=mul(sub(strongCos,baseCos),add(parallelArea,mul(r2,pi)));
 const panel=mul(Q(1854,1000),sub(root(sub(I(1),sq(baseCos))),root(sub(I(1),sq(strongCos)))));
 const generalGain=mul(add(a2,r2),limits.weight);
 const initialSouth=add(Q(2212921816,100000000),add(common,add(panel,mul(add(a2,r2),Q(6437,10000)))));
 const initialNorth=add(Q(3425395745,100000000),common);
 return {visits,leaves:kept.length,lowestWeight:Math.min(...kept.map(z=>z.weighted[0])),area,axial,equatorial,
  maxAbs,polarAbs,initial,generalGain,initialSouth,initialNorth,initialTotal:add(initialSouth,initialNorth)};
}
if(require.main===module)console.log(JSON.stringify(evaluate()));
module.exports={evaluate};
