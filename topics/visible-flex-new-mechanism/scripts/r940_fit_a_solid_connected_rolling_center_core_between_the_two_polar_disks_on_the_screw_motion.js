'use strict';
const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {controls}=require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');
function cloudCoords(base,t){
 const {I,one,add,sub,neg,mul,div,sq,root,scale}=base.g,R=base.g.Q(87,100),minus=(u,v)=>u.map((x,i)=>sub(x,v[i])),scl=(u,v)=>u.map(x=>mul(x,v)),dot=(u,v)=>u.map((x,i)=>mul(x,v[i])).reduce(add),cross=(u,v)=>u.map((x,i)=>{const j=(i+1)%3,k=(i+2)%3;return sub(mul(u[j],v[k]),mul(v[j],u[k]));});
 const N=t.anchor.N,T=t.anchor.T,E=scl(T,div(one,root(dot(T,T)))),J=cross(E,N),O=minus(t.anchor.v[0],N);
 const rows=[[],[]];
 for(let i=0;i<t.world.length;i++)for(let d=0;d<2;d++){
   const A=minus(t.midpoints[i].v[2-d],O),C=t.world[i],D=minus(C.T,scl(C.Np,d?neg(R):R)),piece=q=>add(dot(q,A),mul(dot(q,D),scale([-t.dt[1],t.dt[1]],.5)));
   rows[d].push([piece(E),piece(N),piece(J)]);
 }
 return rows;
}
function checkTable(base,t,initial) {
 const {I,Q,one,zero,add,sub,mul,neg,sq,scale,root}=base.g,points=cloudCoords(base,t)[initial?0:1];
 const L=Q(222,100),two=I(2),R=Q(87,100),shaft=Q(1,10),south=Q(25,100),north=sub(one,R),min=Q(1741,1000)[1],max=Q(6958,1000)[0];
 function quarter(p,q) {
   const m=[Math.max(p[0],q[0]),Math.max(p[1],q[1])];
   if(p[1]<0||q[1]<0)return m;
   const h=root(add(sq(p),sq(q)));return p[0]>=0&&q[0]>=0?h:[m[0],h[1]];
 }
 let best=[initial?0:100,initial?0:100,initial?0:100,initial?0:100],bad=0;
 for(let i=0;i<points.length;i++){
   const P=points[i],mid=P.map(x=>I((x[0]+x[1])/2)),eps=root(P.map((z,j)=>sq(sub(z,mid[j]))).reduce(add,zero)),[a,n,j]=mid;
   const radial=add(sq(n),sq(j)),D=sub(two,j),aa=add(a,L);
   let b;
   if(initial){const l=sq(a),r=sq(aa);b=[Math.max(l[0],r[0]),Math.max(l[1],r[1])];}
   else if(a[0]>0)b=sq(a);else if(aa[1]<0)b=sq(aa);else b=zero;
   const line=root(add(radial,b)),endA=root(add(radial,sq(aa))),endB=root([sq(sub(a,two)),sq(n),sq(sub(j,two))].reduce(add,zero));
   const c=initial?neg(quarter(neg(D),neg(a))):quarter(D,a);
   const bend=root(sub([sq(n),sq(a),sq(D),I(4)].reduce(add,zero),scale(c,4)));
   for(const [k,d,r] of [[0,line,shaft],[1,bend,shaft],[2,endA,south],[3,endB,north]]){
     const x=initial?add(add(d,r),eps)[1]:sub(sub(d,r),eps)[0];
     best[k]=initial?Math.max(best[k],x):Math.min(best[k],x);
     if(!(initial?x<max:x>min))bad++;
   }
 }
 return {best,bad};
}
function verify(options={}){
 const {cfg,base}=certifiedBase(),{Q}=base.g,cache=new Map();
 function one(lo,hi,F,s,initial=false){
   const k=F+'x'+s;if(!cache.has(k))cache.set(k,makeSharedLatitudeTable(base,F,s));
   return checkTable(base,relativeTongueTable(cache.get(k),cfg,lo,hi,F,s,121,192),initial);
 }
 const initial=one(...Q(-245,1000),1536,16,true);
 if(initial.bad)throw Error(JSON.stringify(initial));
 const rows=[],first=options.first??0,last=options.last??controls.length-1;
 for(let i=first;i<last;i++){
   const a=controls[i].h,b=controls[i+1].h,lim=b<1250?47:b<1460?20:10;
   let n=1;while(b-a>n*lim)n*=2;
   let leaves=0,pending=0,visits=0,dist=[99,99,99,99];
   function go(k,n,dep){
     const lo=Q(a*n+(b-a)*k,1000*n)[0],hi=Q(a*n+(b-a)*(k+1),1000*n)[1],z=one(lo,hi,dep>1?1536:1152,16);
     visits++;
     if(z.bad&&dep<5){go(2*k,n*2,dep+1);go(2*k+1,n*2,dep+1);return;}
     pending+=z.bad;leaves++;dist=dist.map((v,j)=>Math.min(v,z.best[j]));
   }
   for(let k=0;k<n;k++)go(k,n,0);
   rows.push({a,b,leaves,pending,visits,dist});
 }
 return {initial,rows};
}
if(require.main===module){const r=verify();console.log(JSON.stringify(r,null,2));if(r.rows.some(x=>x.pending))throw Error('Unresolved core centers.');}
module.exports={checkTable,verify};
