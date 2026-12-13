'use strict';
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {projectedStrip}=require('./r940_certify_the_two_rolling_sides_and_initial_diameter_of_the_material_strip_crossing_the_missing_disk.js');
const cuts=[-245,-100,0,150,300,450,600,750,900,1050,1150,1250,1350,1420,1480,1520,1557];
const vertices=[[0,0,0],[70,7,10],[145,26,25],[286,66,40],[380,88,40],[700,88,40]];
function setup(g,points=vertices,ray=true){
 const {I,Q,zero,one,pi,add,sub,mul,div,root,sq,scale,trig}=g;
 const dot=(v,w)=>v.map((x,i)=>mul(x,w[i])).reduce(add),diff=(v,w)=>v.map((x,i)=>sub(x,w[i])),norm=v=>root(dot(v,v));
 const v=points.map(q=>q.map(x=>Q(x,100))),segs=v.slice(0,-1).map((a,i)=>{const V=diff(v[i+1],a);return {a,V,L:dot(V,V)};});
 function dist(p){
  let m=100;
  for(let i=0;i<segs.length;i++){const {a,V,L}=segs[i],w=diff(p,a),c=div(dot(w,V),L);
   const t=[Math.max(0,Math.min(1,c[0])),Math.max(0,Math.min(1,c[1]))],D=w.map((x,j)=>sub(x,mul(t,V[j])));
   m=Math.min(m,root(D.map(sq).reduce(add))[0]);
  }
  if(!ray)return m;
  const tail=diff(p,v[v.length-1]);tail[0]=[Math.min(tail[0][0],0),Math.min(tail[0][1],0)];
  return Math.min(m,root(tail.map(sq).reduce(add))[0]);
 }
 function centerDistance(p){const c=p.map(x=>I((x[0]+x[1])/2)),eps=root(diff(p,c).map(sq).reduce(add));return sub(I(dist(c)),eps)[0];}
 const cross=(x,y)=>x.map((_,i)=>sub(mul(x[(i+1)%3],y[(i+2)%3]),mul(x[(i+2)%3],y[(i+1)%3])));
 const R=Q(87,100);
 function moving(t){
  const N=t.anchor.N,E=t.anchor.T.map(q=>div(q,norm(t.anchor.T))),J=cross(E,N),O=diff(t.anchor.v[0],N);
  let min=100,bad=0;
  for(let i=0;i<t.world.length;i++){
   const A=diff(t.midpoints[i].v[1],O),T=t.world[i].T,Np=t.world[i].Np,nr=div(norm(T),Q(92,100))[1];
   const coords=[E,N,J].map(q=>{const D=dot(q,Np),nd=[Math.max(-nr,D[0]),Math.min(nr,D[1])];
    return add(dot(q,A),mul(add(dot(q,T),mul(R,nd)),scale([-t.dt[1],t.dt[1]],.5)));});
   const d=centerDistance(coords);min=Math.min(min,d);if(d<=1.75)bad++;
  }return {min,bad,count:t.world.length};
 }
 function fixed(){
  const range=(lo,hi)=>div(mul(pi,[I(lo)[0],I(hi)[1]]),I(180)),cs=(lo,hi)=>{const q=range(lo,hi);return [trig(q,true),trig(q,false)]};
  const rad=Q(187,100),two=I(2);
  let min=100,count=0,active=null;
  function take(v,index){const b=centerDistance(v);if(b<min){min=b;active=index;}count++;}
  // Full starting circle and the enlarged rigid bend, hemisphere and polar sectors.
  for(let x=0;x<360;x++){let [ca,sa]=cs(x,x+1);
   take([zero,mul(rad,ca),mul(rad,sa)],['waist',x]);
   if(x>=80&&x<230)for(let t=0;t<90;t++){let [ct,st]=cs(t,t+1),k=sub(two,mul(rad,sa));
    take([mul(k,st),mul(rad,ca),sub(two,mul(k,ct))],['bend',x,t]);}
   const table=[[0,48,82],[48,65,78],[65,82,73],[82,262,0],[262,268,12],[268,277,46],[277,289,69],[289,302,78],[302,360,82]];
   const tilt=table.find(q=>q[0]<=x&&x<q[1])[2];
   for(let b=tilt;b<90;b++){const [cb,sb]=cs(b,b+1);
    take([sub(two,mul(rad,mul(sa,cb))),mul(rad,mul(ca,cb)),add(two,mul(rad,sb))],['sphere',x,b]);}
  }
  // The whole negative-neck radial range starts at 1.87, its axial coordinate is nonpositive.
  // Its closed outward sphere has axial coordinate < -1.74; split its tilt at -3 degrees.
  for(let a=0;a<segs.length;a++){
   for(let k=0;k<300;k++){const {a:P,V}=segs[a],s=[Q(k,300)[0],Q(k+1,300)[1]],v=P.map((x,j)=>add(x,mul(s,V[j])));
    const p=root(add(sq(v[1]),sq(v[2]))),axis=v[0],low=q=>[Math.max(0,q[0]),Math.max(0,q[1])];
    const neck=root(add(sq(low(axis)),sq(low(sub(rad,p)))));
    const sphNeg=root(add(sq(add(axis,Q(174,100))),sq(low(sub(I(2),p)))));
    const zTilt=add(Q(22255,10000),mul(I(2.101),trig(range(-3,-3),false)));
    const m=Math.min(neck[0],sphNeg[0],add(axis,zTilt)[0]);
    if(m<min){min=m;active=['south',a,k];}count++;
   }
  }
  // The terminal ray x>=7 is clear on the negative side by axial projection.
  return {min,count,active};
 }
 return {moving,fixed,centerDistance};
}
function runRange(lo=0,hi=16,F=768,subdivision=16,nb=48,maxStep=null){
 const {base,cfg}=certifiedBase(),{Q}=base.g,shared=makeSharedLatitudeTable(base,F,subdivision),{moving}=setup(base.g),rows=[];
 for(let i=lo;i<hi;i++){
  let min=100,bad=0,count=0;const a=cuts[i],b=cuts[i+1],n=Math.ceil((b-a)/(maxStep??(i<10?19:9)));let failed=[];
  for(let k=0;k<n;k++){const low=Q(a*n+(b-a)*k,1000*n)[0],high=Q(a*n+(b-a)*(k+1),1000*n)[1];
   const t=relativeTongueTable(shared,cfg,low,high,F,subdivision,121,192);
   for(const [j,x] of [t,projectedStrip(t,base.g,F,nb,[311,348,805])].entries()){
    const p=moving(x);min=Math.min(min,p.min);bad+=p.bad;count+=p.count;if(p.bad)failed.push([k,n,j,p.min,p.bad]);
   }
  }rows.push({i,min,bad,count,failed});
 }return rows;
}
function fixed(){const {base}=certifiedBase();return setup(base.g).fixed();}
if(require.main===module){const f=fixed(),rows=runRange();console.log(JSON.stringify({f,rows},null,2));if(f.min<=1.75||rows.some(q=>q.bad))throw Error('unresolved center corridor');}
module.exports={runRange,fixed,vertices,cuts,setup};
