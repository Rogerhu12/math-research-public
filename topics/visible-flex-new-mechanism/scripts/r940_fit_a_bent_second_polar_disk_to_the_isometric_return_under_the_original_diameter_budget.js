'use strict';
const {relativeTongueTable,localTongueFrame}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {controls}=require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');

// Bent return. Angles in degrees.
function tester(b){
 const {I,Q,one,zero,pi,scale,add,sub,neg,div,mul,root,sq,trig}=b.g,R=Q(87,100),two=I(2),
    minus=(x,y)=>x.map((a,i)=>sub(a,y[i])),scl=(x,t)=>x.map(a=>mul(a,t)),
    dot=(x,y)=>x.map((v,i)=>mul(v,y[i])).reduce(add),
    cross=(x,y)=>x.map((v,i)=>{let j=(i+1)%3,k=(i+2)%3;return sub(mul(x[j],y[k]),mul(x[k],y[j]))}),
    half=t=>I((t[0]+t[1])/2),
    vec=n=>{let a=div(scale(pi,n),I(180));return [trig(a,true),trig(a,false)]},
    quad=[[one,zero],[zero,one]],arc=[vec(86),vec(224)],polar=[vec(86),[zero,one]],
    len=(p,q)=>root(add(sq(p),sq(q)));
 function maxProj(p,q,[U,V]){
    let a=add(mul(p,U[0]),mul(q,U[1])),b=add(mul(p,V[0]),mul(q,V[1])),
        s=sub(mul(U[0],q),mul(U[1],p)),t=sub(mul(V[1],p),mul(V[0],q)),
        m=[Math.max(a[0],b[0]),Math.max(a[1],b[1])];
    if(s[1]<0||t[1]<0)return m;
    let n=len(p,q);
    if(s[0]>=0&&t[0]>=0)return n;
    return [m[0],n[1]]
 }
 function test(t,initial=false){
   let N=t.anchor.N,T=t.anchor.T,E=scl(T,div(one,root(dot(T,T)))),J=cross(E,N),O=minus(t.anchor.v[0],N),
       count=0,bad=0,worst=[100,100],worstD=0,problem=[];
   for(let i=0;i<t.world.length;i++)for(let d=0;d<2;d++){
     if(initial&&d)continue;
     let A=minus(t.midpoints[i].v[2-d],O),C=t.world[i],D=minus(C.T,scl(C.Np,d?neg(R):R)),piece=q=>add(dot(q,A),mul(dot(q,D),scale([-t.dt[1],t.dt[1]],.5))),
      old=[piece(E),piece(N),piece(J)],[a,n,j]=old.map(half),
      eps=root(old.map((v,k)=>sq(sub(v,[a,n,j][k]))).reduce(add)),r=d||initial?sub(one,R):add(one,R),
      proj=(p,q,g)=>initial?neg(maxProj(neg(p),neg(q),g)):maxProj(p,q,g),
      D0=sub(two,j),c=proj(D0,a,quad),f=proj(n,sub(two,c),arc),
      elbow=sub(add(add(sq(n),sq(r)),add(add(sq(a),sq(D0)),sub(I(4),scale(c,4)))),scale(mul(r,f),2)),
      B=sub(two,a),k=proj(n,B,arc),sphere=add(add(sq(n),sq(B)),add(sq(D0),sq(r))),
      val=(x,g)=>sub(sphere,scale(mul(r,proj(x,neg(D0),g)),2)),
      v=[elbow,val(k,quad),val(initial?neg(len(n,B)):len(n,B),polar)];
     for(let l=0;l<3;l++){
       count++;
       let x=root(v[l]),y=initial?add(x,eps)[1]:sub(x,eps)[0];
       if(initial)worstD=Math.max(worstD,y);else worst[d]=Math.min(worst[d],y);
       if(!(initial?y<6.914:y>1.742)){bad++;if(problem.length<4)problem.push([i,d,l,y,eps])}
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
 const {cell,base}=driver();return cell(...base.g.Q(-245,1000),3072,16,true)
}
function verify(){
 const d=initial(),rows=walkAll();
 if(d.bad||rows.length!==12||rows.some(z=>z.bad))throw Error("panels");
 return {d,rows}
}
if(require.main===module)console.log(JSON.stringify(verify(),null,2));
module.exports={driver,walkAll,initial,verify};
