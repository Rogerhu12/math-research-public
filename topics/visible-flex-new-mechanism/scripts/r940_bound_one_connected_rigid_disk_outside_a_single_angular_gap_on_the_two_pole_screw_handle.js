'use strict';
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {controls}=require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');

// Two sectors of the same rigid reference surface in the moving anchor frame.
// Quaternion-free orthonormal projection and sharp angular extrema follow the two pole checkers.
function positiveSector(b){
 const {I,Q,one,zero,pi,scale,add,sub,neg,div,mul,root,sq,trig}=b.g,R=Q(87,100),two=I(2),
    minus=(x,y)=>x.map((a,i)=>sub(a,y[i])),scl=(x,t)=>x.map(a=>mul(a,t)),
    dot=(x,y)=>x.map((v,i)=>mul(v,y[i])).reduce(add),
    cross=(x,y)=>x.map((v,i)=>{let j=(i+1)%3,k=(i+2)%3;return sub(mul(x[j],y[k]),mul(x[k],y[j]))}),
    half=t=>I((t[0]+t[1])/2),
    vec=n=>{let a=div(scale(pi,n),I(180));return [trig(a,true),trig(a,false)]},
    quad=[[one,zero],[zero,one]],arc=[vec(80),vec(230)],capArc=[vec(84),vec(254)],polar=[vec(84),[zero,one]],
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
      B=sub(two,a),k=proj(n,B,capArc),sphere=add(add(sq(n),sq(B)),add(sq(D0),sq(r))),
      val=(x,g)=>sub(sphere,scale(mul(r,proj(x,neg(D0),g)),2)),
      v=[elbow,val(k,quad),val(initial?neg(len(n,B)):len(n,B),polar)];
     for(let l=0;l<3;l++){
       count++;
       let x=root(v[l]),y=initial?add(x,eps)[1]:sub(x,eps)[0];
       if(initial)worstD=Math.max(worstD,y);else worst[d]=Math.min(worst[d],y);
       if(!(initial?y<6.958:y>1.742)){bad++;if(problem.length<4)problem.push([i,d,l,y,eps])}
     }
   }
   return {count,bad,worst,worstD,problem}
 }
 return {test}
}

const panels=[[29,129,-199,-1],[29,129,0,13],[29,129,13,91],[29,129,91,103],[0,180,100,103]];
function negativeSector(b,allAzimuths=false){
 const {I,Q,one,zero,pi,scale,add,sub,neg,div,mul,root,sq,trig}=b.g,
    R=Q(87,100),min=sq(Q(1742,1000))[1],max=sq(Q(6958,1000))[0],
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
   let {H,G,Z,p}=basepoint(j+1);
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
         if(outside&&!allAzimuths&&k!==grid.length-1){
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

function check() {
 const {base,cfg}=certifiedBase(),{Q}=base.g,positive=positiveSector(base).test,negative=negativeSector(base).test;
 const used=new Map();
 function cell(low,high,subdivision,initial){
   const F=initial?3072:1152,k=F+'x'+subdivision;
   if(!used.has(k))used.set(k,makeSharedLatitudeTable(base,F,subdivision));
   const tab=relativeTongueTable(used.get(k),cfg,low,high,F,subdivision,121,192);
   return [positive(tab,initial),negative(tab,initial)];
 }
 const first=cell(...Q(-245,1000),16,true);
 if(first.some(x=>x.bad))throw Error(JSON.stringify(first));
 const rows=[];
 for(let i=0;i<controls.length-1;i++){
   const a=controls[i].h,b=controls[i+1].h,limit=b<1250?47:b<1460?20:10;
   let count=1;
   while(b-a>count*limit)count*=2;
   const mins=[Infinity,Infinity],visits=[0,0];
   for(let j=0;j<count;j++){
     const lo=Q(a*count+(b-a)*j,1000*count)[0],hi=Q(a*count+(b-a)*(j+1),1000*count)[1];
     const q=cell(lo,hi,16,false);
     for(let t=0;t<2;t++){
       if(q[t].bad)throw Error(JSON.stringify({i,j,part:t,first:q[t].problem.slice(0,2)}));
       visits[t]+=q[t].count;mins[t]=Math.min(mins[t],...q[t].worst);
     }
   }
   rows.push({a,b,count,visits,mins});
 }
 return {initialPositiveDiameter:first[0].worstD,initialNegativeDiameterSquared:first[1].worstD,rows};
}
if(require.main===module)console.log(JSON.stringify(check(),null,2));
module.exports={check,positiveSector,negativeSector};
