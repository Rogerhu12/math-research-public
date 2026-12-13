'use strict';
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {controls}=require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');

function remote(b,t){
 const F=t.world.length,k=121*F/192,{I,Q,pi,one,zero,scale,mul,add,neg,sub,div,sq,root}=b.g,
  minus=(x,y)=>x.map((v,i)=>sub(v,y[i])),dot=(x,y)=>x.map((v,i)=>mul(v,y[i])).reduce(add),
  norm2=x=>x.map(sq).reduce(add),scl=(x,c)=>x.map(v=>mul(v,c)),
  cross=(x,y)=>x.map((v,i)=>{const j=(i+1)%3,l=(i+2)%3;return sub(mul(x[j],y[l]),mul(x[l],y[j]))}),
  N=t.anchor.N,T=t.anchor.T,A=t.anchor.Np,R=Q(90,100),center=minus(t.anchor.v[0],scl(N,R)),
  tangent=minus(T,scl(A,R)),E=scl(tangent,div(one,root(norm2(tangent)))),J=cross(E,N),
  dt=div(scale(pi,4),I(F)),gap=Math.floor(.2/dt[1]);
 if(!Number.isSafeInteger(k)||scale(dt,gap)[1]>.19999999)throw Error('chart overlap');
 const goal=sq(Q(1788,1000))[1];
 let worst=[Infinity,Infinity],where=[0,0],bad=0;
 for(let i=0;i<F;i++){
  if(i>=k-gap&&i<k+gap)continue;
  for(let d=0;d<2;d++){
   const v=minus(t.world[i].v[2-d],center),r=d?Q(3,100):Q(177,100),
    a=dot(v,E),z=add(sq(dot(v,N)),sq(dot(v,J))),p=root([Math.max(0,z[0]),z[1]]),
    s=Math.max(add(sq(a),sq(sub(p,r)))[0],sub(add(norm2(v),sq(r)),scale(mul(r,p),2))[0]);
   if(s<worst[d]){worst[d]=s;where[d]=i}
   if(!(s>goal))bad++;
  }
 }
 return {worst,where,gap,bad}
}
function driver(){
 const {base,cfg}=certifiedBase(),cache=new Map();
 function cell(lo,hi,F,s){
  let v=F+'x'+s;
  if(!cache.has(v))cache.set(v,makeSharedLatitudeTable(base,F,s));
  const B=cache.get(v),t=relativeTongueTable(B,cfg,lo,hi,F,s,121,192);
  return remote(B,t)
 }
 return {base,cell}
}
function walkAll(first=0,last=11){
 const {base,cell}=driver(),{Q}=base.g,rows=[];
 for(let i=first;i<=last;i++){
  const a=controls[i].h,b=controls[i+1].h,lim=b<1250?47:b<1460?20:10;
  let count=0,leaves=0,bad=0,worst=[Infinity,Infinity],where=[],mass=0;
  function walk(k,d){
   if((b-a)>lim*2**d){walk(2*k,d+1);walk(2*k+1,d+1);return}
   const n=2**d,lo=Q(a*n+(b-a)*k,1000*n)[0],hi=Q(a*n+(b-a)*(k+1),1000*n)[1],
     F=d<=4?1152:d<=6?1536:1920,s=d<=4?16:d<=6?20:32,
     x=cell(lo,hi,F,s);count++;
   if(x.bad&&d<9){walk(2*k,d+1);walk(2*k+1,d+1);return}
   mass+=1/n;leaves++;bad+=x.bad;
   for(let j=0;j<2;j++)if(worst[j]>x.worst[j]){worst[j]=x.worst[j];where[j]=[k,d,x.where[j]]}
  }
  walk(0,0);
  if(mass!==1)throw Error("incomplete pitch subdivision");
  rows.push({i,a,b,count,leaves,bad,worst,where})
 }
 return rows
}

const source=require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');
const {makeSpine}=require('./r940_curvature_of_the_true_inner_center_spine_and_a_tube_through_the_return_circle.js');
function audit(){
 const cfg=source.input,b=source.certifyCurrentMetric(cfg,1024,128);
 if(!b.defined)throw Error("frequency certificate");
 const {jets,shape,phase}=makeSpine(b,cfg),{pi,Q,I,div,scale,add,neg}=b.g;
 const center=div(scale(pi,121),I(48)),R=Q(90,100);
 const hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])];
 function row(n,m,wid){
  const table={};
  const push=z=>{for(let k of ['v','K','U','V','twist','cos'])table[k]=k in table?hull(table[k],z[k]):z[k]};
  const ranges=[[-245,0,Math.ceil(n/6)],[0,1557,n]];
  let count=0;
  for(const [left,right,size] of ranges){
   const h=i=>Q(left*(size-i)+right*i,size*1000);
   let A=phase(h(0));
   for(let i=0;i<size;i++){
    const B=phase(h(i+1)),ph={h:[hull(h(i),h(i+1)),I(0),I(0)],om:[hull(A.om[0],B.om[0]),I(0),I(0)],peak:hull(A.peak,B.peak)};
    for(let j=-m;j<m;j++){
     const dx=hull(Q(wid*j,m*100000),Q(wid*(j+1),m*100000)),w=add(center,dx);
     push(shape(jets(w,ph),R));count++;
    }
    A=B;
   }
  }
  return {n,m,wid,count,table}
 }
 const sample=[];
 for(const q of [Q(-245,1000),Q(1557,1000)]){
   let z=shape(jets(center,phase(q)),R);
   sample.push({v:z.v,U:z.U,V:z.V,k:z.K,twist:z.twist})
 }
 const wide=row(72,50,20000),narrow=row(288,4,140);
 return {wide,narrow,sample}
}
function verify(){
 const {wide,narrow,sample}=audit(),A=wide.table,B=narrow.table;
 if(!(A.v[0]>5.002&&A.v[1]<5.963&&A.K[1]<.296&&B.v[0]>5.589&&B.K[1]<.260
      &&B.U[0]>.21737&&B.U[1]<.25868&&B.V[0]>-.02176&&B.V[1]<-.01761
      &&B.twist[0]>-.100&&B.twist[1]<.004&&sample[0].U[0]>.2573&&sample[1].U[1]<.221))throw Error("offset jet");
 const rows=walkAll();
 if(rows.some(x=>x.bad)||rows.length!==controls.length-1)throw Error('incomplete');
 return {wide,narrow,sample,rows}
}
if(require.main===module)console.log(JSON.stringify(verify(),null,2));
module.exports={audit,walkAll,verify};
