'use strict';
const {relativeTongueTable,localTongueFrame}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {controls}=require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');

function remote(b,t){
 const F=t.world.length,k=121*F/192,{I,Q,pi,one,zero,scale,mul,add,neg,sub,div,sq,root}=b.g,
  minus=(x,y)=>x.map((v,i)=>sub(v,y[i])),dot=(x,y)=>x.map((v,i)=>mul(v,y[i])).reduce(add),
  norm2=x=>x.map(sq).reduce(add),scl=(x,c)=>x.map(v=>mul(v,c)),
  cross=(x,y)=>x.map((v,i)=>{const j=(i+1)%3,l=(i+2)%3;return sub(mul(x[j],y[l]),mul(x[l],y[j]))}),
  N=t.anchor.N,T=t.anchor.T,A=t.anchor.Np,R=one,center=minus(t.anchor.v[0],scl(N,R)),
  tangent=T,E=scl(tangent,div(one,root(norm2(tangent)))),J=cross(E,N),
  dt=div(scale(pi,4),I(F)),gap=Math.floor(.2/dt[1]);
 if(!Number.isSafeInteger(k)||scale(dt,gap)[1]>.19999999)throw Error('chart overlap');
 const goal=sq(Q(1741,1000))[1];
 let worst=[Infinity,Infinity],where=[0,0],bad=0;
 for(let i=0;i<F;i++){
  if(i>=k-gap&&i<k+gap)continue;
  for(let d=0;d<2;d++){
   const v=minus(t.world[i].v[2-d],center),r=d?Q(13,100):Q(187,100),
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
function near(b,cfg,lo,hi,M){
 const {I,Q,one,zero,pi,scale,add,mul,div,neg,sub,sq,root,trig}=b.g,
  dot=(x,y)=>x.map((v,i)=>mul(v,y[i])).reduce(add),scl=(x,z)=>x.map(v=>mul(v,z)),
  cross=(x,y)=>x.map((v,i)=>{let j=(i+1)%3,k=(i+2)%3;return sub(mul(x[j],y[k]),mul(x[k],y[j]))}),
  plus=(x,y)=>x.map((v,i)=>add(v,y[i])),hull=(...x)=>[Math.min(...x.map(z=>z[0])),Math.max(...x.map(z=>z[1]))],
  L=b.analytic.extrema(I(Math.max(0,lo,-hi))),U=b.analytic.extrema(I(Math.max(-lo,hi))),
  ph={h:[lo,hi],h2:sq([lo,hi]),peak:[U.peak[0],L.peak[1]],om:[L.omega[0],U.omega[1]]},
  w=div(scale(pi,121),I(48)),base=localTongueFrame(b,cfg,ph,w),R=Q(87,100),E=scl(base.T,div(one,root(dot(base.T,base.T)))),J=cross(E,base.n),
  dt=Q(1,5*M);
 let minima=[Infinity,Infinity],where=[];
 for(let side of [-1,1]){
  let az=zero,Dv=[zero,zero,zero],ax=[zero,zero],jt=[zero,zero],zz=[zero,zero];
  for(let i=0;i<M;i++){
    let u=scale(dt,i*side),v=scale(dt,(i+1)*side),f=localTongueFrame(b,cfg,ph,add(w,hull(u,v)));
    let z=add(az,mul(scale(dt,side),f.up)),angle=mul(ph.om,add(sub(f.L,base.L),hull(z,az)));az=z;
    let cs=trig(angle,true),sn=trig(angle,false),rot=a=>[sub(mul(cs,a[0]),mul(sn,a[1])),add(mul(cs,a[1]),mul(sn,a[0])),a[2]],
      T=rot(f.T),Dp=rot(f.Np);
    for(let d=0;d<2;d++){
     let r=d?R:neg(R),c=add(one,r),b0=sub(one,r),A=plus(T,scl(Dp,r)),
       x=dot(E,A),y=dot(J,A),B=neg(dot(Dv,A)),D=scale(neg(dot(Dp,A)),.5),
       nextZ=add(zz[d],add(B,D)),nextA=add(ax[d],x),nextY=add(jt[d],y),
       dx=i?hull(div(ax[d],I(i)),div(nextA,I(i+1))):x,
       dy=i?hull(div(jt[d],I(i)),div(nextY,I(i+1))):y,
       dz=i?hull(div(zz[d],I(i*i)),div(add(zz[d],scale(B,.5)),I(i*(i+1))),div(nextZ,I((i+1)**2))):D;
     ax[d]=nextA;jt[d]=nextY;zz[d]=nextZ;
     let l2=sq(hull(u,v)),zv=add(c,mul(l2,dz)),p=root(add(sq(zv),mul(l2,sq(dy))));
     if(add(zv,p)[0]<=0)throw Error("branch");
     let val=add(sq(dx),mul(sub(add(p,c),scale(b0,2)),add(dz,div(sq(dy),add(zv,p)))));
     if(minima[d]>val[0]){minima[d]=val[0];where[d]=[side,i]}
    }
    Dv=plus(Dv,Dp)
  }
 }
 return {minima,where}
}
function small(n=72,M=64){
 const {base,cfg}=certifiedBase(),{Q}=base.g;
 let a=[Infinity,Infinity],where=[];
 for(let [l,h,m] of [[-245,0,Math.ceil(n/6)],[0,1557,n]]){
  let q=i=>Q(l*(m-i)+h*i,m*1000);
  for(let i=0;i<m;i++){
   let r=near(base,cfg,q(i)[0],q(i+1)[1],M);
   for(let d=0;d<2;d++)if(a[d]>r.minima[d]){a[d]=r.minima[d];where[d]=[l,i,...r.where[d]]}
  }
 }
 return {a,where}
}
function jets(){
 const {base,cfg}=certifiedBase(),{I,Q,one,zero,pi,scale,add,mul,div,neg,sub,sq,root}=base.g,
  dot=(x,y)=>x.map((v,i)=>mul(v,y[i])).reduce(add),scl=(x,z)=>x.map(v=>mul(v,z)),
  cross=(x,y)=>x.map((v,i)=>{let j=(i+1)%3,k=(i+2)%3;return sub(mul(x[j],y[k]),mul(x[k],y[j]))}),
  w=div(scale(pi,121),I(48)),j=base.analytic.evaluate(w),
  K=neg(div(sub(j.jpp,div(mul(j.jp,j.Kp),scale(j.K,2))),mul(j.j,j.K))),
  R=Q(87,100),H=Q(-1,10),all={};
 function save(tag,x){
  if(!all[tag])all[tag]=x.slice();
  else all[tag]=[Math.min(all[tag][0],x[0]),Math.max(all[tag][1],x[1])];
 }
 save('K',K);
 for(let i=0;i<384;i++){
  let t=i=>Q(-245*384+1802*i,384000),lo=t(i)[0],hi=t(i+1)[1],
   L=base.analytic.extrema(I(Math.max(0,lo,-hi))),U=base.analytic.extrema(I(Math.max(-lo,hi))),
   ph={h:[lo,hi],h2:sq([lo,hi]),peak:[U.peak[0],L.peak[1]],om:[L.omega[0],U.omega[1]]},
   f=localTongueFrame(base,cfg,ph,w),speed=root(dot(f.T,f.T)),E=scl(f.T,div(one,speed)),J=cross(E,f.n),
   q=neg(div(mul(mul(ph.om,root(sub(sq(j.j),ph.h2))),f.n[0]),sq(j.j))),m=div(mul(ph.om,ph.h),sq(j.j)),
   l=div(add(K,sq(m)),q),dn=scl(f.Np,div(one,speed)),A=dot(E,dn),B=dot(J,dn),C=sub(neg(add(q,l)),A),
   D=div(sub(K,H),q),p=div(root(j.K),speed),r=root(sub(one,sq(p))),
   At=add(A,mul(D,sq(p))),Bt=add(B,mul(D,mul(p,r))),Ct=add(C,mul(D,sq(r)));
  for(let [tag,y] of Object.entries({q,A,B,C,At,Bt,Ct,p,r}))save(tag,y);
  if(dot(E,[zero,div(root(sub(sq(j.j),ph.h2)),j.j),div(ph.h,j.j)])[1]>=0)throw Error('transverse sign');
  const diag=(x,y)=>sub(one,mul(sq(R),add(sq(x),sq(y))));
  for(let [x,y] of [[A,B],[At,Bt]])for(let [u,v] of [[Bt,Ct],[zero,one]]){
    let a=diag(x,y),c=diag(u,v);
    save('oldDiag',a);save('loopDiag',c);
    for(let sign of [-1,1]){
      let b=add(mul(sq(R),add(mul(x,u),mul(y,v))),scale(mul(R,sub(y,u)),sign));
      save('det',sub(mul(a,c),sq(b)))
    }
  }
 }
 return all
}

function verify(){
 const d=jets(),local=small(),far=walkAll();
 if(!(d.K[0]>.25256&&d.K[1]<.25258&&d.q[0]>.2719&&d.q[1]<.3112&&
    d.At[0]>-.248&&d.At[1]<-.209&&d.Bt[0]>.126&&d.Bt[1]<.261&&
    d.Ct[0]>.1508&&d.Ct[1]<.341&&d.oldDiag[0]>.903&&d.loopDiag[0]>.243&&d.det[0]>.0425&&
    local.a[0]>9.47&&local.a[1]>15.83&&far.length===12&&far.every(z=>!z.bad)))throw Error("orthogonal mixed test");
 return {d,local,far}
}
if(require.main===module)console.log(JSON.stringify(verify(),null,2));
module.exports={verify,walkAll,jets,small};
