'use strict';
const {checker}=require('./r940_price_every_convex_crosscut_pose_against_the_three_complete_polar_materials.js');
const {certifiedBase}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
function evaluate(){
 const p=checker(48,2),rows=[];
 for(let j=0;j<24;j++){
  let visits=0,leaves=0,upper=-Infinity;
  function visit(lo,hi,den,depth){
   visits++;let cap=Infinity;
   try{cap=p.firstAxisProjection(lo,hi,den,400)[1];}
   catch(e){if(!/division by zero|no interval unit|disjoint physical frames/.test(e.message))throw e;}
   if(cap<-.55){leaves++;upper=Math.max(upper,cap);return;}
   if(depth>=14)throw Error('clock not closed');
   visit(2*lo,lo+hi,2*den,depth+1);visit(lo+hi,2*hi,2*den,depth+1);
  }
  visit(j,j+1,1,0);rows.push({j,visits,leaves,upper});
 }
 const {base}=certifiedBase(),g=base.g,{I,Q,pi,add,sub,mul,div,root,sq,scale,trig}=g;
 const deg=(n)=>mul(pi,Q(n,180)),s57=trig(deg(57),false),cs57=trig(deg(57),true),cs27=trig(deg(27),true),s27=trig(deg(27),false);
 const r2=sq(Q(866,1000)),threshold=Q(55,100),southAngle=sub(mul(threshold,s57),mul(root(sub(I(1),sq(threshold))),cs57));
 const uS=mul(deg(170),sub(I(1),s57)),uN=scale(mul(pi,sub(I(1),cs27)),2);
 const u=[Q(-36,10),Q(2,10),Q(22,10)].map(v=>div(v,root(Q(1784,100))));
 const vv=u.map((v,j)=>sub(I(j===1?1:0),mul(v,u[1]))),norm=root(vv.map(sq).reduce(add)),v0=vv.map(v=>div(v,norm));
 const cross=(v,w)=>v.map((_,i)=>sub(mul(v[(i+1)%3],w[(i+2)%3]),mul(v[(i+2)%3],w[(i+1)%3])));
 const zz=cross(v0,u),v=v0.map((v,j)=>add(mul(v,trig(Q(14,100),true)),mul(zz[j],trig(Q(14,100),false))));
 const tx=add(mul(u[0],trig(deg(155),false)),mul(v[0],trig(deg(155),true)));
 const northAngle=add(mul(tx,cs27),mul(root(sub(I(1),sq(tx))),s27));
 const negativeNeck=Q(71719,10000),oldSouthBase=add(add(mul(negativeNeck,sub(I(1),mul(r2,Q(1,10)))),Q(60790,10000)),mul(Q(40164,10000),r2));
 const south=add(add(oldSouthBase,Q(1854,1000)),scale(mul(r2,uS),2));
 const elbowK=mul(scale(pi,.5),sub(trig(deg(224),true),trig(deg(86),true)));
 const north=add(add(Q(63271,10000),Q(120729,10000)),mul(r2,add(add(scale(pi,2),elbowK),scale(uN,2))));
 const areaCore=add(mul(Q(9,10),Q(855,100)),scale(mul(pi,sq(Q(9,10))),-1));
 const common=add(add(pi,mul(threshold,areaCore)),mul(r2,mul(pi,add(I(1),threshold))));
 const sinIntegral=sub(trig(deg(86),true),trig(deg(224),true));
 const sinSquare= sub(scale(deg(224-86),.5),scale(sub(trig(deg(448),false),trig(deg(172),false)),.25));
 const projectedElbow=add(scale(sinIntegral,-2),mul(add(I(1),r2),sinSquare));
 const northMoment=sub(sub(sub(common,projectedElbow),mul(mul(pi,add(I(1),r2)),tx)),scale(mul(mul(r2,pi),sq(s27)),2));
 const kappa=root(Q(1,10)),x=mul(kappa,Q(198,100));let H=I(1),Gterm=x,G=x,Hterm=I(1);
 for(let i=1;i<=8;i++){Hterm=div(mul(Hterm,sq(x)),I((2*i-1)*2*i));H=add(H,Hterm);Gterm=div(mul(Gterm,sq(x)),I((2*i)*(2*i+1)));G=add(G,Gterm);}
 H=add(H,[0,1e-15]);G=mul(kappa,add(G,[0,1e-15]));
 const sphericalMoment=scale(mul(deg(190),add(sq(H),mul(r2,sub(I(1),sq(G))))),.5);
 const southMoment=sub(sub(sub(common,sphericalMoment),mul(Q(1854,1000),root(sub(I(1),sq(threshold))))),mul(r2,mul(deg(170),sq(cs57))));
 const correctedSouth=add(south,southMoment),correctedNorth=add(north,northMoment);
 if(southAngle[0]<=0||northAngle[1]>=0)throw Error('uncovered directional caps');
 return {rows,areaCore,projectedElbow,northMoment,southMoment,correctedSouth,correctedNorth,correctedTotal:add(correctedSouth,correctedNorth),southCap:uS,northCap:uN,southAngle,northAngle,tx,elbowK,south,north,both:add(south,north)};
}
if(require.main===module)console.log(JSON.stringify(evaluate()));
module.exports={evaluate};
