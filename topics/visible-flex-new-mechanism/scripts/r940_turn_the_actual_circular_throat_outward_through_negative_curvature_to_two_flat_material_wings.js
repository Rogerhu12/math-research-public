'use strict';
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {projectedStrip}=require('./r940_certify_the_two_rolling_sides_and_initial_diameter_of_the_material_strip_crossing_the_missing_disk.js');
const {points}=require('./r940_connect_the_initial_true_bent_spine_to_the_whole_extra_disk_through_its_open_rolling_throat.js');
const sectors=[[0,15,35,0],[15,33,39,0],[33,51,44,0],[51,70,50,0],[70,80,54,0],[80,88,58,0],[88,93,63,0],[93,96,69,0],[96,100,90,0.45],[100,112,90,0.65],[112,121,90,0.83],[121,132,90,0.55],[132,136,90,0.43],[136,151,62,0],[151,210,56,0],[210,229,62,0],[229,240,69,0],[240,245,90,0.1],[245,255,90,0.6],[255,267,51,0],[267,279,46,0],[279,291,40,0],[291,315,36,0],[315,360,35,0]];
function bounds(boxes,lo,hi){
 let a=[Infinity,Infinity,Infinity,-Infinity,-Infinity,-Infinity];for(let i=lo;i<hi;i++)for(let j=0;j<3;j++){a[j]=Math.min(a[j],boxes[i][j]);a[j+3]=Math.max(a[j+3],boxes[i][j+3]);}return a;
}
function tree(rows,depth=0){
 const b=bounds(rows,0,rows.length);if(rows.length<=6)return {b,rows,size:rows.length};
 const k=[0,1,2].sort((i,j)=>(b[j+3]-b[j])-(b[i+3]-b[i]))[0];rows.sort((a,b)=>(a[k]+a[k+3])-(b[k]+b[k+3]));
 const m=rows.length>>1;return {b,size:rows.length,left:tree(rows.slice(0,m),depth+1),right:tree(rows.slice(m),depth+1)};
}
function test(A,B,upper,cut,allowUpwardMotion=true){
 let val=upper?0:Infinity,visits=0,pending=0,example=null;const cut2=cut*cut;
 function quantity(a,b){let d=0;for(let i=0;i<3;i++){let t;
  if(upper)t=Math.max(Math.abs(a[i]-b[i+3]),Math.abs(a[i+3]-b[i]));
  else t=allowUpwardMotion&&i===2?Math.max(0,b[i]-a[i+3]):Math.max(0,b[i]-a[i+3],a[i]-b[i+3]);
  d+=t*t;}return d;}
 function positive(d){return upper?d<cut2:d>cut2;}
 function keep(d){val=upper?Math.max(val,d):Math.min(val,d);}
 function go(a,b){visits++;const d=quantity(a.b,b.b);if(positive(d)){keep(d);return;}
  if(a.rows&&b.rows){for(let x of a.rows)for(let y of b.rows){const z=quantity(x,y);keep(z);if(!positive(z)){pending++;if(example===null)example=[Math.sqrt(z)*1e-6,x[6],y[6]];}}return;}
  if(!a.rows&&(b.rows||a.size>=b.size)){go(a.left,b);go(a.right,b);}else{go(a,b.left);go(a,b.right);}
 }
 go(A,B);return {visits,pending,bound:Math.sqrt(val)*1e-6,example};
}
function verify(F=1536,subdivision=20,nb=48,angular=1){
 const {base,cfg}=certifiedBase(),{I,Q,zero,one,pi,add,sub,neg,mul,div,root,sq,scale,trig}=base.g,R=Q(87,100),P=[76,542,-154].map(x=>Q(x,100));
 const n=[4,7,-6].map(x=>div(I(x),root(I(101)))),e=[7,-4,0].map(x=>div(I(x),root(I(65))));
 const dot=(v,w)=>v.map((q,i)=>mul(q,w[i])).reduce(add),norm=v=>root(v.map(sq).reduce(add)),diff=(v,w)=>v.map((x,i)=>sub(x,w[i]));
 const cross=(v,w)=>v.map((_,i)=>sub(mul(v[(i+1)%3],w[(i+2)%3]),mul(v[(i+2)%3],w[(i+1)%3]))),f=cross(n,e);
 const coord=v=>[e,f,n].map(q=>dot(q,diff(v,P)));
 const old=[[],[]],shelf=[[],[]],spine=[];
 function enclose(v,extra=0,label=null){
  const row=[...v.map(q=>Math.floor(q[0]*1e6)-1-extra),...v.map(q=>Math.ceil(q[1]*1e6)+1+extra),label];
  if(row.slice(0,6).some(z=>!Number.isSafeInteger(z)||Math.abs(z)>25000000))throw Error('integer distance range');return row;
 }
 const CS=new Map();function cs(a,b){const name=a+','+b;if(!CS.has(name)){const t=div(mul(pi,[a,b]),I(180));CS.set(name,[trig(t,true),trig(t,false)]);}return CS.get(name);}
 const shared=makeSharedLatitudeTable(base,F,subdivision),h=Q(-245,1000),tab=relativeTongueTable(shared,cfg,...h,F,subdivision,121,192);
 const E=tab.anchor.T.map(q=>div(q,norm(tab.anchor.T))),N=tab.anchor.N,J=cross(E,N),O=diff(tab.anchor.v[0],N);
 for(const t of [tab,projectedStrip(tab,base.g,F,nb,[311,348,805])]){
  for(let i=0;i<t.world.length;i++)for(let d=0;d<2;d++){
   const v=diff(t.midpoints[i].v[2-d],O),T=t.world[i].T,Np=t.world[i].Np,nr=div(norm(T),Q(92,100))[1];
   const point=[E,N,J].map(q=>{const D=dot(q,Np),nd=[Math.max(-nr,D[0]),Math.min(nr,D[1])];
    return add(dot(q,v),mul(add(dot(q,T),mul(d?R:neg(R),nd)),scale([-t.dt[1],t.dt[1]],.5)));});
   old[d].push(enclose(coord(point),0,['screw',i]));
  }
 }
 const positive=[[0,48,82],[48,65,78],[65,82,73],[82,262,0],[262,268,12],[268,277,46],[277,289,69],[289,302,78],[302,360,82]];
 const negative=[[0,30,86],[30,48,83],[48,53,77],[53,58,-10],[58,260,-13],[260,265,-10],[265,273,77],[273,292,83],[292,360,86]];
 const two=I(2),negCenter=[Q(-2225913,1000000)[0],Q(-2225563,1000000)[1]],negativeRadius=[Q(123025,100000)[0],Q(123027,100000)[1]];
 for(let x=0;x<360;x+=angular){const [ca,sa]=cs(x,x+angular);
  for(let d=0;d<2;d++){
   const sign=d?R:neg(R),r=add(one,sign),south=add(negativeRadius,sign);
   const addOld=(w,l)=>old[d].push(enclose(coord(w),0,l));
   addOld([zero,mul(r,ca),mul(r,sa)],['waist',x]);
   if(x>=80&&x<230)for(let t=0;t<90;t+=angular){const [ct,st]=cs(t,t+angular),k=sub(two,mul(r,sa));addOld([mul(k,st),mul(r,ca),sub(two,mul(k,ct))],['bend',x,t]);}
   for(const [north,table] of [[true,positive],[false,negative]]){
    const low=table.find(k=>k[0]<=x&&x<k[1])[2];
    for(let a=low;a<90;a+=angular){const [c,s]=cs(a,Math.min(90,a+angular));
     addOld(north?[sub(two,mul(r,mul(sa,c))),mul(r,mul(ca,c)),add(two,mul(r,s))]:
     [sub(negCenter,mul(south,s)),mul(south,mul(ca,c)),mul(south,mul(sa,c))],[north?'positive':'negative',x,a]);}
   }
   const max=x>=58&&x<260?198:x>=260&&x<274?32:0;
   for(let i=0;i<max;i+=2){const z=[Q(i,100)[0],Q(i+2,100)[1]],zz=mul(z,d?[Q(-913,1000)[0],Q(-88,100)[1]]:[Q(-1093,1000)[0],Q(-99,100)[1]]);
    const sr=add(r,mul(d?[Q(45,1000)[0],Q(57,1000)[1]]:[Q(5,100)[0],Q(57,1000)[1]],sq(z)));
    addOld([zz,mul(sr,ca),mul(sr,sa)],['neck',x,i]);}
  }
 }
 // Include the actually prescribed initial inner-center path, north/south balls and thick old spine.
 for(let i=0;i+1<points.length;i++)for(let j=0;j<80;j++){const t=[Q(j,80)[0],Q(j+1,80)[1]];
  const v=points[i].map((x,k)=>add(Q(x,100),mul(t,Q(points[i+1][k]-x,100))));
  spine.push(enclose(coord(v),5000,['path',i,j]));}
 for(let i=0;i<120;i++){const t=mul(pi,[Q(i,240)[0],Q(i+1,240)[1]]);
  spine.push(enclose(coord([scale(trig(t,false),2),zero,scale(sub(one,trig(t,true)),2)]),100000,['spine',i]));}
 for(let i=0;i<100;i++){spine.push(enclose(coord([[Q(-222*(i+1),10000)[0],Q(-222*i,10000)[1]],zero,zero]),100000,['axis',i]));}
 spine.push(enclose(coord([Q(-222,100),zero,zero]),250000,['south ball']));
 spine.push(enclose(coord([two,zero,two]),130000,['north ball']));
 const q=Q(92,100),chi=Q(-21,100),C=mul(add(one,q),root(sub(one,sq(chi)))),B=add(mul(add(one,q),chi),Q(-2,100));
 let area=zero,negMass=zero;
 for(const [s0,s1,max,extra] of sectors){
  const angle=div(scale(pi,max),I(180)),az=div(scale(pi,s1-s0),I(180)),sin=trig(angle,false);
  const u=Q(Math.round(100*extra),100);negMass=add(negMass,mul(az,sin));
  area=add(area,mul(az,add(mul(q,sub(mul(C,angle),mul(q,sin))),add(mul(C,u),scale(sq(u),.5)))));
  for(let x=s0;x<s1;x+=angular){const [cx,sx]=cs(x,Math.min(s1,x+angular));
   for(let d=0;d<2;d++){const D=sub(q,d?R:neg(R));
    for(let j=0;j<max;j+=angular){const [ca,sa]=cs(j,Math.min(max,j+angular)),rho=sub(C,mul(D,ca)),z=sub(B,mul(D,sa));
     shelf[d].push(enclose([mul(rho,cx),mul(rho,sx),z],0,['flare',x,j]));}
    for(let j=0;j<Math.round(extra*100);j+=2){const rho=add(C,[Q(j,100)[0],Q(Math.min(j+2,Math.round(extra*100)),100)[1]]);
     shelf[d].push(enclose([mul(rho,cx),mul(rho,sx),sub(B,D)],0,['plane',x,j]));}
   }
  }
 }
 const inner=tree([...old[0],...spine]),outer=tree(old[1]),inside=tree(shelf[0]),outside=tree(shelf[1]);
 return {area,negativeMass:negMass,oldCounts:old.map(v=>v.length),shelfCounts:shelf.map(v=>v.length),spineCount:spine.length,
  newInnerOldOuter:test(outer,inside,false,1745000),newOuterOldInner:test(inner,outside,false,1745000),initialDiameter:test(inner,inside,true,6917000)};
}
if(require.main===module){const v=verify();console.log(JSON.stringify(v,null,2));if(v.newInnerOldOuter.pending||v.newOuterOldInner.pending||v.initialDiameter.pending)throw Error('unresolved flare');}
module.exports={verify,sectors,tree,test};