'use strict';
const {relativeTongueTable,localTongueFrame}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {controls}=require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');

// Orthogonal return. x units pi/90. Negative y entries are in hundredths, nonnegative entries are sphere tilt in degrees plus 13.
const panels=[[35,130,-198,-155],[35,130,0,13],[35,130,13,91],[35,130,91,103],[0,180,101,103]];
function tester(b){
 const {I,Q,one,zero,pi,scale,add,sub,neg,div,mul,root,sq,trig}=b.g,
    R=Q(87,100),min=sq(Q(1742,1000))[1],max=sq(Q(6914,1000))[0],
    hull=(a,b)=>[Math.min(a[0],b[0]),Math.max(a[1],b[1])],
    minus=(x,y)=>x.map((a,i)=>sub(a,y[i])),scl=(x,t)=>x.map(a=>mul(a,t)),
    dot=(x,y)=>x.map((v,i)=>mul(v,y[i])).reduce(add),
    cross=(x,y)=>x.map((v,i)=>{let j=(i+1)%3,k=(i+2)%3;return sub(mul(x[j],y[k]),mul(x[k],y[j]))});
 function basepoint(j){
   const y=Q(Math.abs(j),100),t=mul(sq(y),Q(1,10)),rem=I(0,1.e-12);
   let H=one,u=one,G=mul(y,Q(1,10)),v=G;
   for(let i=1;i<=6;i++){
     u=div(mul(u,t),I(2*i*(2*i-1)));v=div(mul(v,t),I(2*i*(2*i+1)));
     H=add(H,u);G=add(G,v)
   }
   H=add(H,rem);G=add(G,rem);
   const Z=sub(y,mul(mul(y,sq(y)),hull(Q(1,600),Q(194,100000)))),p=root(sub(one,sq(G)));
   return {H,G,Z,p}
 }
 const t=basepoint(198),a=div(t.H,t.p),center=add(t.Z,mul(a,t.G));
 if(t.G[1]>=trig(div(scale(pi,13),I(180)),false)[0])throw Error('sphere cutoff');
 function profile(j){
   if(j>=0){
    let beta=div(scale(pi,j-13),I(180)),c=trig(beta,true),n=trig(beta,false);
    return [-1,1].map(d=>{let r=add(a,scale(R,d));return [mul(r,c),neg(add(center,mul(r,n)))]})
   }
   let {H,G,Z,p}=basepoint(j);
   return [-1,1].map(d=>[add(H,scale(mul(R,p),d)),scale(sub(Z,scale(mul(R,G),d)),j<0?-1:1)])
 }
 function direction(j){
   const a=div(scale(pi,j),I(90));return [trig(a,true),trig(a,false)]
 }
 const grid=panels.map(([L,H,low,high])=>{
   function piece(i,j){
     const a=profile(i),b=profile(j),split=Math.floor((i+j)/2);
     if((i<0&&j>=0)||(i<13&&j>13))throw Error("sign");
     return {data:a.map(([R,z],d)=>[hull(R,b[d][0]),hull(z,b[d][1])]),children:j-i<=1?[]:[piece(i,split),piece(split,j)]}
   }
   return {major:H-L>=90,U:direction(L),V:direction(H),root:piece(low,high)}
 });
 function test(t,initial=false){
   let N=t.anchor.N,T=t.anchor.T,E=scl(T,div(one,root(dot(T,T)))),J=cross(E,N),O=minus(t.anchor.v[0],N),
       count=0,bad=0,worst=[100,100],worstD=0,problem=[];
   for(let i=0;i<t.world.length;i++)for(let d=0;d<2;d++){
     if(initial&&d)continue;
     let A=minus(t.midpoints[i].v[2-d],O),C=t.world[i],D=minus(C.T,scl(C.Np,d?neg(R):R)),piece=q=>add(dot(q,A),mul(dot(q,D),scale([-t.dt[1],t.dt[1]],.5))),a=piece(E),n=piece(N),j=piece(J),p=root(add(sq(n),sq(j)));
     let r=initial?0:1-d;
     for(let k=0;k<grid.length;k++){
       let q=grid[k],f=initial?neg(n):n,g=initial?neg(j):j;
       let cw=sub(mul(q.U[0],g),mul(q.U[1],f))[1]<0,ccw=sub(mul(q.V[1],f),mul(q.V[0],g))[1]<0;
       let outside=q.major?cw&&ccw:cw||ccw;
       function walk(s){
         count++;
         const [R,z]=s.data[r],Z=sq(sub(a,z)),
           dist=W=>add(sq(sub(n,mul(R,W[0]))),sq(sub(j,mul(R,W[1])))),
           radial=initial?add(p,R):sub(p,R);
         let y=sq(radial);
         if(outside&&k!==grid.length-1){
           let u=dist(q.U),v=dist(q.V);
           y=initial?[0,Math.min(y[1],Math.max(u[1],v[1]))]:[Math.max(y[0],Math.min(u[0],v[0])),10000]
         }
         let x=add(Z,y);
         if(initial?x[1]<max:x[0]>min){
            if(initial)worstD=Math.max(worstD,x[1]);else worst[d]=Math.min(worst[d],x[0]);return
         }
         if(s.children.length){for(let c of s.children)walk(c);return}
         bad++;if(problem.length<4)problem.push([i,d,k,R,z,x[initial?1:0]])
       }
       walk(q.root)
     }
   }
   return {count,bad,worst,worstD,problem}
 }
 return {test}
}
function driver(){
 const {base,cfg}=certifiedBase(),cache=new Map(),{test}=tester(base);
 function cell(lo,hi,F,s,initial=false){
  let v=F+'x'+s;
  if(!cache.has(v))cache.set(v,makeSharedLatitudeTable(base,F,s));
  const B=cache.get(v),t=relativeTongueTable(B,cfg,lo,hi,F,s,121,192);
  return test(t,initial)
 }
 return {base,cell}
}
function walkAll(first=0,last=11){
 const {base,cell}=driver(),{Q}=base.g,rows=[];
 for(let i=first;i<=last;i++){
  const a=controls[i].h,b=controls[i+1].h,lim=b<1250?47:b<1460?20:10;
  let count=0,leaves=0,bad=0,worst=[Infinity,Infinity],marks=0,mass=0;
  function walk(k,d){
   if((b-a)>lim*2**d){walk(2*k,d+1);walk(2*k+1,d+1);return}
   const n=2**d,lo=Q(a*n+(b-a)*k,1000*n)[0],hi=Q(a*n+(b-a)*(k+1),1000*n)[1],
     F=d<=4?1152:d<=6?1536:1920,s=d<=4?16:d<=6?20:32,
     x=cell(lo,hi,F,s);count++;
   if(x.bad&&d<9){walk(2*k,d+1);walk(2*k+1,d+1);return}
   marks+=x.count;mass+=1/n;leaves++;bad+=x.bad;
   for(let j=0;j<2;j++)if(worst[j]>x.worst[j]){worst[j]=x.worst[j];}
  }
  walk(0,0);
  if(mass!==1)throw Error("incomplete pitch subdivision");
  rows.push({i,a,b,count,leaves,bad,worst,marks})
 }
 return rows
}
function initial(){
 const {cell,base}=driver();return cell(...base.g.Q(-245,1000),1536,16,true)
}
function verify(){
 const d=initial(),rows=walkAll();
 if(d.bad||rows.length!==12||rows.some(z=>z.bad))throw Error("panels");
 return {d,rows}
}
if(require.main===module)console.log(JSON.stringify(verify(),null,2));
module.exports={driver,walkAll,initial,verify};
