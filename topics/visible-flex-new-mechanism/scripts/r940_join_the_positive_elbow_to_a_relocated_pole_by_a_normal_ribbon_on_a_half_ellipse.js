'use strict';
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {projectedStrip}=require('./r940_certify_the_two_rolling_sides_and_initial_diameter_of_the_material_strip_crossing_the_missing_disk.js');
const {tree,test}=require('./r940_turn_the_actual_circular_throat_outward_through_negative_curvature_to_two_flat_material_wings.js');
function prepare(g,spec=undefined){
 const polarBins=spec?spec.polarBins:360;
 const {I,Q,zero,one,pi,add,sub,neg,mul,div,root,sq,scale,trig}=g,R=Q(87,100);
 const P=[Q(-16,10),Q(2,10),Q(42,10)],O=[I(2),zero,I(2)];
 const dot=(v,w)=>v.map((x,i)=>mul(x,w[i])).reduce(add),diff=(v,w)=>v.map((x,i)=>sub(x,w[i])),norm=v=>root(v.map(sq).reduce(add));
 const cross=(v,w)=>v.map((_,i)=>sub(mul(v[(i+1)%3],w[(i+2)%3]),mul(v[(i+2)%3],w[(i+1)%3])));
 const unit=v=>v.map(q=>div(q,norm(v))),u=unit(diff(P,O)),a=scale(norm(diff(P,O)),.5),b=spec?mul(Q(spec.aspect,100),a):mul(Q(4,5),a),mid=P.map((q,i)=>scale(add(q,O[i]),.5)),Y=[zero,one,zero];
 const v0=unit(diff(Y,u.map(q=>mul(q,u[1])))),v1=cross(v0,u),v=v0.map((q,i)=>add(mul(q,trig(Q(spec?spec.tilt:23,100),true)),mul(v1[i],trig(Q(spec?spec.tilt:23,100),false)))),B=cross(v,u);
 const y=[Q(277,1000),Q(4017,1000),Q(278,100)];
 const enclose=(v,label=null)=>{const a=[...v.map(q=>Math.floor(q[0]*1e6)-1),...v.map(q=>Math.ceil(q[1]*1e6)+1),label];
 if(a.slice(0,6).some(x=>!Number.isSafeInteger(x)||Math.abs(x)>25e6))throw Error('unsafe integer distance');return a;};
 const CS=new Map();function cs(a,b){const key=a+','+b;if(!CS.has(key)){const t=div(mul(pi,[a,b]),I(180));CS.set(key,[trig(t,true),trig(t,false)]);}return CS.get(key);}
 const rib=[[],[]];let probe=100;
 for(let i=0;i<polarBins;i++){const t=mul(pi,[Q(i,polarBins)[0],Q(i+1,polarBins)[1]]),ct=trig(t,true),st=trig(t,false);
 const c=mid.map((q,j)=>add(q,sub(mul(mul(b,v[j]),st),mul(mul(a,u[j]),ct))));
 const speed=root(add(sq(mul(a,st)),sq(mul(b,ct))));
 const T=u.map((q,j)=>div(add(mul(mul(a,q),st),mul(mul(b,v[j]),ct)),speed)),W=cross(T,B);
 let from=339,to=341;
 if(spec){const steps=polarBins/72;if(!Number.isInteger(steps)||spec.angles.length!==73)throw Error("ribbon subdivision");const j=Math.floor(i/steps),k=i%steps,p=spec.angles[j],d=spec.angles[j+1]-p;
  const n0=p*steps+d*k,n1=n0+d;
  if(spec.lastStationDegree!==undefined&&180*i>=polarBins*spec.lastStationDegree)continue;
  const lower=spec.lowerAngles||spec.angles,lo=lower[j],dl=lower[j+1]-lo,low0=lo*steps+dl*k;
  from=(Math.floor(8*Math.min(low0,low0+dl)/steps)-1)/8;
  to=(Math.ceil(8*Math.max(n0,n1)/steps)+1)/8;}
 for(let j=from;j<to;j+=.5){const [ca,sa]=cs(j,Math.min(j+.5,to)),N=B.map((q,k)=>add(mul(q,ca),mul(W[k],sa)));
 probe=Math.min(probe,norm(diff(c.map((q,k)=>add(q,N[k])),y))[0]);
 for(let d=0;d<2;d++){const r=add(one,d?R:neg(R));rib[d].push(enclose(c.map((q,k)=>add(q,mul(r,N[k]))),[i,j]));}}}
 const trees=rib.map(v=>tree(v));
 function price(rows,initial=false){return initial?test(tree(rows[0]),trees[0],true,6917000,false):
   [test(tree(rows[0]),trees[1],false,1742000,false),test(tree(rows[1]),trees[0],false,1742000,false)];}
 function moving(t,initial=false){const E=t.anchor.T.map(q=>div(q,norm(t.anchor.T))),N=t.anchor.N,J=cross(E,N),O=diff(t.anchor.v[0],N),rows=[[],[]];
  for(let i=0;i<t.world.length;i++)for(let d=0;d<(initial?1:2);d++){
   const point=diff(t.midpoints[i].v[2-d],O),T=t.world[i].T,Np=t.world[i].Np,nr=div(norm(T),Q(92,100))[1];
   const w=[E,N,J].map(q=>{const D=dot(q,Np),clip=[Math.max(-nr,D[0]),Math.min(nr,D[1])];return add(dot(q,point),mul(add(dot(q,T),mul(d?R:neg(R),clip)),scale([-t.dt[1],t.dt[1]],.5)));});
   rows[d].push(enclose(w,i));}
  return {size:rows[0].length,check:price(rows,initial)};}
 function classify(t,F,nb,labels,cut=1740100){
  const E=t.anchor.T.map(q=>div(q,norm(t.anchor.T))),N=t.anchor.N,J=cross(E,N),origin=diff(t.anchor.v[0],N);
  const q0=311*F/384,q1=348*F/384,nw=q1-q0,rot=[],unresolved=[];let visits=0,passed=0,minimum=Infinity;
  for(let k=0;k<nb;k++){const s=[Q(805*k,1000*nb)[0],Q(805*(k+1),1000*nb)[1]],arg=mul(t.H.om,s);rot.push([trig(arg,true),trig(arg,false),mul(t.H.h,s)]);}
  function check(id){
   const d=id%2,idx=Math.floor(id/2),wide=idx>=F,k=wide?Math.floor((idx-F)/nw):-1,i=wide?q0+(idx-F)%nw:idx;
   const rotate=v=>wide?[sub(mul(rot[k][0],v[0]),mul(rot[k][1],v[1])),add(mul(rot[k][1],v[0]),mul(rot[k][0],v[1])),v[2]]:v;
   const point=rotate(t.midpoints[i].v[2-d]).slice();if(wide)point[2]=add(point[2],rot[k][2]);
   const p=diff(point,origin),T=rotate(t.world[i].T),Np=rotate(t.world[i].Np),nr=div(norm(T),Q(92,100))[1];
   const w=[E,N,J].map(e=>{const G=dot(e,Np),clip=[Math.max(-nr,G[0]),Math.min(nr,G[1])];
    return add(dot(e,p),mul(add(dot(e,T),mul(d?R:neg(R),clip)),scale([-t.dt[1],t.dt[1]],.5)));});
   const row=enclose(w);let bound=Infinity;
   function separated(b){let ds=0;for(let j=0;j<3;j++){const dx=Math.max(0,b[j]-row[j+3],row[j]-b[j+3]);ds+=dx*dx;}if(ds>cut*cut){bound=Math.min(bound,ds);return true;}return false;}
   function go(node){visits++;return separated(node.b)||(node.rows?node.rows.every(separated):go(node.left)&&go(node.right));}
   if(go(trees[1-d])){passed++;minimum=Math.min(minimum,bound);}else unresolved.push(id);
  }
  if(labels)labels.forEach(check);else for(let i=0;i<2*(F+nw*nb);i++)check(i);
  return {unresolved,visits,passed,minimum:Math.sqrt(minimum)*1e-6};
 }
 function rigid(angular=1,rowsOnly=false){
 const old=[[],[]],coord=v=>v;
 const negative=[[0,30,86],[30,48,83],[48,53,77],[53,58,-10],[58,260,-13],[260,265,-10],[265,273,77],[273,292,83],[292,360,86]];
 const two=I(2),negCenter=[Q(-2225913,1000000)[0],Q(-2225563,1000000)[1]],negativeRadius=[Q(123025,100000)[0],Q(123027,100000)[1]];
 for(let x=0;x<360;x+=angular){const [ca,sa]=cs(x,x+angular);
  for(let d=0;d<2;d++){
   const sign=d?R:neg(R),r=add(one,sign),south=add(negativeRadius,sign);
   const addOld=(w,l)=>old[d].push(enclose(coord(w),l));
   addOld([zero,mul(r,ca),mul(r,sa)],['waist',x]);
   if(spec){const lo=x>=171&&x<177?73:89.375;
    for(let a=lo;a<90;a+=.125){const [cb,sb]=cs(a,Math.min(90,a+.125));addOld([sub(two,mul(r,mul(sa,cb))),mul(r,mul(ca,cb)),add(two,mul(r,sb))],['original north pole or collar',x,a]);}}
   if(x>=(spec?86:80)&&x<(spec?224:230))for(let t=0;t<90;t+=angular){
    const step=spec&&x<120&&t>=78?angular/8:angular;
    for(let f=x;f<x+angular;f+=step)for(let h=t;h<t+angular;h+=step){
     const [cz,sz]=cs(f,f+step),[ct,st]=cs(h,h+step),k=sub(two,mul(r,sz));addOld([mul(k,st),mul(r,cz),sub(two,mul(k,ct))],['bend',f,h]);}}
   {const table=negative;
    const low=table.find(k=>k[0]<=x&&x<k[1])[2];
    for(let a=low;a<90;a+=angular){const [c,s]=cs(a,Math.min(90,a+angular));
     addOld([sub(negCenter,mul(south,s)),mul(south,mul(ca,c)),mul(south,mul(sa,c))],['negative',x,a]);}
   }
   const max=x>=58&&x<260?198:x>=260&&x<274?32:0;
   for(let i=0;i<max;i+=2){const z=[Q(i,100)[0],Q(i+2,100)[1]],zz=mul(z,d?[Q(-913,1000)[0],Q(-88,100)[1]]:[Q(-1093,1000)[0],Q(-99,100)[1]]);
    const sr=add(r,mul(d?[Q(45,1000)[0],Q(57,1000)[1]]:[Q(5,100)[0],Q(57,1000)[1]],sq(z)));
    addOld([zz,mul(sr,ca),mul(sr,sa)],['neck',x,i]);}
  }
 }

 if(rowsOnly)return old;
 return {size:old.map(x=>x.length),check:price(old),initial:price(old,true),probe,ribbon:rib[0].length,inwardSelf:test(trees[0],trees[0],true,6917000,false)};}
 return {moving,rigid,classify,ribbonCenters:rib};
}
function movingRange(first=0,last=16,F=768,subdivision=16,nb=48,maxStep=20,spec=undefined){
 const {base,cfg}=certifiedBase(),{Q}=base.g,shared=makeSharedLatitudeTable(base,F,subdivision),p=prepare(base.g,spec),cuts=[-245,-100,0,150,300,450,600,750,900,1050,1150,1250,1350,1420,1480,1520,1557],out=[];
 for(let i=first;i<last;i++){const a=cuts[i],b=cuts[i+1],n=Math.ceil((b-a)/maxStep);let pending=0,minima=[100,100],count=0,visited=0,example=null;
 for(let j=0;j<n;j++){const lo=Q(a*n+(b-a)*j,1000*n)[0],hi=Q(a*n+(b-a)*(j+1),1000*n)[1],t=relativeTongueTable(shared,cfg,lo,hi,F,subdivision,121,192);
 for(const tab of [t,projectedStrip(t,base.g,F,nb,[311,348,805])]){const res=p.moving(tab);count+=2*res.size;
 res.check.forEach((w,d)=>{pending+=w.pending;visited+=w.visits;minima[d]=Math.min(minima[d],w.bound);if(w.pending&&!example)example={i,j,d,feet:w.example};});}}
 out.push({i,count,visited,minima,pending,example});}return out;}
function fixed(spec=undefined){
 const {base,cfg}=certifiedBase(),{Q}=base.g,F=1536,subdivision=20,nb=48,sh=makeSharedLatitudeTable(base,F,subdivision),p=prepare(base.g,spec),h=Q(-245,1000),t=relativeTongueTable(sh,cfg,...h,F,subdivision,121,192);
 return {rigid:p.rigid(),initial:[t,projectedStrip(t,base.g,F,nb,[311,348,805])].map(x=>p.moving(x,true))};}
if(require.main===module){const v=fixed(),w=movingRange();console.log(JSON.stringify({v,w},null,2));if(v.rigid.check.some(q=>q.pending)||v.rigid.initial.pending||v.rigid.inwardSelf.pending||v.rigid.probe<=.5||v.initial.some(q=>q.check.pending)||w.some(q=>q.pending))throw Error('open ribbon boxes');}
module.exports={prepare,fixed,movingRange};