'use strict';
const {checker:polar,certifyPair}=require('./r940_price_every_convex_crosscut_pose_against_the_three_complete_polar_materials.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {tree}=require('./r940_turn_the_actual_circular_throat_outward_through_negative_curvature_to_two_flat_material_wings.js');

function screwChecker(F=768,steps=10,angles=180,specification=[70,220,600],outlet=false){
 const {base,cfg}=certifiedBase(),g=base.g,{I,Q,pi,add,sub,mul,div,scale,sq,root,trig}=g;
 const b=makeSharedLatitudeTable(base,F,steps),panels=polar(angles,1,specification),rad=Q(87,100),a=Q(9,10);
 const sn=trig(div(pi,I(60)),false),cs=trig(div(pi,I(60)),true);
 const dot=(v,w)=>v.map((x,i)=>mul(x,w[i])).reduce(add);
 const unit=z=>{const len=root(z.map(sq).reduce(add));return z.map(x=>div(x,len));};
 const cross=(v,w)=>v.map((_,i)=>sub(mul(v[(i+1)%3],w[(i+2)%3]),mul(v[(i+2)%3],w[(i+1)%3])));
 function integerBox(q,tag){
  const box=[...q.map(x=>Math.floor(x[0]*1e6)-1),...q.map(x=>Math.ceil(x[1]*1e6)+1),tag];
  if(box.slice(0,6).some(v=>!Number.isSafeInteger(v)||Math.abs(v)>23e6))throw Error('coordinate budget');
  return box;
 }
 function run(lo,hi,den,initial=false){
  const clock=j=>Q(-245*24*den+1802*j,24000*den);
  const t=relativeTongueTable(b,cfg,clock(lo)[0],clock(hi)[1],F,steps,88,192),N=t.anchor.N;
  const A=unit(t.anchor.T.map((x,j)=>sub(x,mul(rad,t.anchor.Np[j])))),U=cross(A,N);
  const E=A.map((v,j)=>add(mul(cs,v),mul(sn,U[j]))),e=A.map((v,j)=>sub(mul(cs,U[j]),mul(sn,v)));
  const C=t.anchor.v[0].map((v,j)=>sub(v,mul(a,N[j])));
  const boxes=[[],[]],newBoxes=outlet?panels.fourthLocal(lo,hi,den,initial,outlet===2):panels.panelCenterBoxes(lo,hi,den,initial);
  function project(v){const q=v.map((x,j)=>sub(x,C[j]));return [dot(e,q),dot(N,q),dot(E,q)];}
  function put(v,side,tag){boxes[side].push(integerBox(project(v),tag));}
  for(const side of initial?[0]:[0,1]){
   for(let i=0;i<F;i++){
    const old=t.world[i],mid=t.midpoints[i],sign=side?1:-1;
    if(!outlet){put(old.v[side?1:2],side,[i,-1]);continue;}
    const q=project(old.v[side?1:2]),qm=project(mid.v[side?1:2]);
    const cap=div(root(old.T.map(sq).reduce(add)),Q(92,100))[1];
    const dn=old.Np.map(x=>[Math.max(-cap,x[0]),Math.min(cap,x[1])]);
    if(dn.some(x=>x[0]>x[1]))throw Error('normal-derivative range');
    const derivative=old.T.map((x,j)=>add(x,mul(scale(rad,sign),dn[j])));
    const deriv=[e,N,E].map(a=>dot(a,derivative)),ds=mul(t.dt,[-.5,.5]);
    const centered=qm.map((x,j)=>add(x,mul(ds,deriv[j])));
    const bound=q.map((x,j)=>[Math.max(x[0],centered[j][0]),Math.min(x[1],centered[j][1])]);
    if(bound.some(x=>x[0]>x[1]))throw Error('inconsistent centered projection');
    boxes[side].push(integerBox(bound,[i,-1]));
   }
   for(let k=0;k<24;k++){
    const s=mul(Q(805,1000),[Q(k,24)[0],Q(k+1,24)[1]]),ph=mul(t.H.om,s),co=trig(ph,true),si=trig(ph,false);
    for(let i=311*F/384;i<348*F/384;i++){
     const v=t.world[i].v[side?1:2];
     put([sub(mul(co,v[0]),mul(si,v[1])),add(mul(si,v[0]),mul(co,v[1])),add(v[2],mul(t.H.h,s))],side,[i,k]);
    }
   }
  }
  const stats=(initial?[0]:[0,1]).map(d=>certifyPair(tree(newBoxes[d]),tree(boxes[initial?0:1-d]),initial,initial?6917700:1740010));
  return {stats,pending:stats.some(x=>x.pending),oldBoxes:boxes[0].length,newBoxes:newBoxes[0].length};
 }
 return {run};
}

function cover(group,mode,check){
 if(!Number.isInteger(group)||group<0||group>=24)throw Error('invalid clock group');
 const summary={visits:0,leaves:0,depth:0,lower:[Infinity,Infinity],initial:null};
 const evaluate=(lo,hi,den,initial)=>mode==='fixed'?check.run(lo,hi,den,550,initial,true):check.run(lo,hi,den,initial);
 function visit(lo,hi,den,depth){
  summary.visits++;let s;
  try{s=evaluate(lo,hi,den,false);}
  catch(e){if(!/division by zero|no interval unit|disjoint physical frames|coordinate budget/.test(e.message))throw e;}
  if(s&&!s.pending){summary.leaves++;summary.depth=Math.max(summary.depth,depth);
   for(let d=0;d<2;d++)summary.lower[d]=Math.min(summary.lower[d],s.stats[d].bound,s.waist?.[d]??Infinity,s.cap?.[d]??Infinity);return;}
  if(depth>=12)throw Error('unresolved panel clock '+JSON.stringify([lo,hi,den,s?.stats]));
  visit(2*lo,lo+hi,2*den,depth+1);visit(lo+hi,2*hi,2*den,depth+1);
 }
 visit(group,group+1,1,0);
 if(group===0){const v=evaluate(0,0,1,true);if(v.pending)throw Error('unresolved initial panel '+JSON.stringify(v.stats));
  summary.initial=Math.max(v.stats[0].bound,v.waist?.[0]??0,v.cap?.[0]??0);}
 return {group,mode,...summary};
}
if(require.main===module){
 const mode=process.argv[2];
 if(mode==='arc'){
  const p=polar(180,1,[70,220,600]);
  console.log(JSON.stringify({arc:p.materialArcLimits(),circular:p.rigidArcLimits()}));
 }
 else if(['fixed','screw','outlet-fixed','outlet-screw','wide-fixed','wide-screw','wide-self'].includes(mode)){
  const j=Number(process.argv[3]),wide=mode.startsWith('wide-'),outlet=wide?2:mode.startsWith('outlet-')?1:0;
  const kind=wide?mode.slice(5):outlet?mode.slice(7):mode;
  if(!Number.isInteger(j)||j<0||j>=24)throw Error('invalid clock group');
  if(kind==='self'){
   const p=polar(90,1,[70,220,600]);let visits=0,leaves=0,bound=Infinity;
   function visit(lo,hi,den,depth){
    visits++;const z=p.fourthSelf(lo,hi,den);
    if(!z.pending){leaves++;bound=Math.min(bound,z.bound);return;}
    if(depth>=15)throw Error('unresolved polar versus cylinder supports');
    visit(2*lo,lo+hi,den*2,depth+1);visit(lo+hi,2*hi,den*2,depth+1);
   }
   visit(j,j+1,1,0);console.log(JSON.stringify({group:j,visits,leaves,bound}));
  }else{
   let test;
   if(kind==='fixed'){
    const p=polar(outlet?90:180,1,[70,220,600]);
    test=outlet?{run:(lo,hi,den,steps,init)=>p.fourthPolar(lo,hi,den,steps,init,wide)}:p;
   }else if(wide)test=screwChecker(3072,16,90,[70,220,600],2);
   else if(outlet)test=screwChecker(j<21?1536:3072,j<12?10:j<21?12:16,90,[70,220,600],1);
   else test=screwChecker(j<17?768:1536,j<17?10:12);
   console.log(JSON.stringify(cover(j,kind,test)));
  }
 }else throw Error('choose arc or a fixed, screw or self check for the appropriate panel');
}
module.exports={screwChecker,cover};
