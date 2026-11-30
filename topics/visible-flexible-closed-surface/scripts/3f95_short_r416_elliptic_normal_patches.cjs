"use strict";
const H=require("./3f95_short_frozen_elliptic_height_rows.cjs");
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0), cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],norm=v=>Math.sqrt(dot(v,v));
function dataset() {
 const wing=require("./3f95_r262_spatial_wing_ring_rotations.cjs");
 const F=require("./3f95_strong_unequal_packet_cooriented_first_moment.cjs");
 const atlas=require("./3f95_strong_unequal_packet_cooriented_gauss_atlas.cjs");
 const xt=[.114,.12238,.15,.17,.20,.22,.23864,.252,.276,.30,.333,.35,.358865,.38,.395,.415];
 const xv=[.11743,.13097,.159,.181,.211,.227,.246,.262,.286,.315,.342,.354,.369,.389,.406,.417];
 const yt=[.0002,.00357,.00714,.015,.03,.238,.39,.46886,.476,.5,.524,.53114,.66,.762,.98969,.99286,.99643,.9998];
 const yv=[.0013,.00467,.00887,.019,.10,.17,.265,.41,.4705,.479,.514,.528,.549,.722,.81,.98729,.99479,.99843];
 const xs=[...new Set(xt.concat(xv))].sort((a,b)=>a-b);
 const ys=[...new Set(yt.concat(yv).flatMap(v=>Array.from({length:8},(_,i)=>(i-4+v)*.0097)))].sort((a,b)=>a-b);
 const ts=Array.from({length:5},(_,k)=>k*Math.PI/4),source=F.source(),p=wing.create({ys,phases:ts,ng:5,held:false});
 const native=Array.from({length:48},(_,i)=>atlas.nativePhase(source,i*Math.PI/48,ys,4,5));
 const it=new Set(xt),jt=new Set(yt.flatMap(v=>Array.from({length:8},(_,i)=>(i-4+v)*.0097)));
 const data=[[],[]];
 for(const x of xs){
  const base=p.ring(x),initial=native.map(n=>n.sample(x));
  for(let i=0;i<ys.length;i++){
   if(it.has(x)!==jt.has(ys[i]))continue;
   const m=H.metric(initial.map(a=>a[i]));
   const js=base.jets.map(v=>v[i]),sigma=H.covariant(m,js[0].map(z=>z[2]))[2]<0?-1:1;
   data[it.has(x)?0:1].push({x,y:ys[i],m,sigma,js});
  }
 }
 return {ts,data};
}
function bump(t,l,r){
 const w=(r-l)/2,q=(t-(l+r)/2)/w,p=1-q*q;
 if(p<=0)return [0,0,0];
 return [p**3,-6*q*p*p/w,6*p*(5*q*q-1)/(w*w)];
}
function windows(lo,hi,n){
 const dx=(hi-lo)/n;
 return Array.from({length:n+1},(_,i)=>[Math.max(lo,lo+(i-1.5)*dx),Math.min(hi,lo+(i+1.5)*dx)]);
}
function space(){
 const result=[];
 for(const [nx,ny] of [[3,3],[6,8],[9,20],[12,40]]){
   for(const x of windows(.111,.42,nx))for(const y of windows(-.0388,.0388,ny))result.push({x,y});
 }
 return result;
}
function basis(axes,s) {
 let z=[];
 for(let i=0;i<axes.length;i++){
  let a=axes[i];if(s.x<=a.x[0]||s.x>=a.x[1]||s.y<=a.y[0]||s.y>=a.y[1])continue;
  const x=bump(s.x,...a.x),y=bump(s.y,...a.y);
  z.push([i,[x[0]*y[0],x[1]*y[0],x[0]*y[1],x[2]*y[0],x[1]*y[1],x[0]*y[2]].map(v=>v*1e-6)]);
 }
 return z;
}
function prepare(data,k) {
 const axes=space(),rows=data.map(group=>group.map(s=>({...s,j:s.js[k],phi:basis(axes,s)})));
 const normals=axes.map(a=>{
  let d=Infinity,near=null,xc=(a.x[0]+a.x[1])/2,yc=(a.y[0]+a.y[1])/2;
  for(const s of rows[0]){const dd=((s.x-xc)/(a.x[1]-a.x[0]))**2+((s.y-yc)/(a.y[1]-a.y[0]))**2;if(dd<d){d=dd;near=s;}}
  const n=cross(near.j[1],near.j[2]);return n.map(v=>v/n[2]);
 });
 for(const group of rows)for(const s of group)s.cols=s.phi.map(([i,p])=>({i,p,n:normals[i]}));
 return {rows,normals,n:axes.length};
}
function evaluate(s,c){
 let j=s.j.map(v=>v.slice());
 for(const {i,p,n} of s.cols){const k=c[i];if(k===0)continue;for(let r=0;r<6;r++)for(let a=0;a<3;a++)j[r][a]+=k*p[r]*n[a];}
 const [,v,u,A,B,C]=j,N=cross(v,u),area=norm(N),nz=N.map(x=>x/area);const e=dot(v,v),f=dot(v,u),g=dot(u,u);
 const ii=[dot(nz,A),dot(nz,B),dot(nz,C)],mean=(ii[0]*g-2*ii[1]*f+ii[2]*e)/(2*area*area);
 const K=Math.abs(mean)+Math.sqrt(Math.max(0,mean*mean-(ii[0]*ii[2]-ii[1]**2)/(area*area)));
 const k=s.m.F/s.m.E,d=s.m.G-k*s.m.F,a=(e-s.m.E)/s.m.E,b=(f-s.m.F-k*(e-s.m.E))/Math.sqrt(s.m.E*d),z=(g-s.m.G-2*k*(f-s.m.F)+k*k*(e-s.m.E))/d;
 const gram=(Math.abs(a+z)+Math.hypot(a-z,2*b))/2,hr=s.m.K>.001?H.price(s.m,j.map(a=>a[2]),s.sigma,9.033):null;
 return {j,gram,hr,K};
}
function watch(rows,c) {
 let gram=0,curv=0,worst=0,rms=0,count=0,bad=0,site=null;
 for(const s of rows){const v=evaluate(s,c);gram=Math.max(gram,v.gram);curv=Math.max(curv,v.K);
  if(v.hr){const p=Math.max(0,v.hr.deficiency);if(p>worst){worst=p;site=[s.x,s.y];}rms+=p*p;count++;if(p>0)bad++;}}
 return {gram,curv,worst,site,rms:Math.sqrt(rms/count),bad,count};
}
function directions(set,c,scale){
 const rows=[];
 for(const s of set.rows.flat()){
  const v=evaluate(s,c),jj=v.j,u=jj[2],x=jj[1];
  const ids=s.cols.map(q=>q.i),q1=s.cols.map(q=>dot(q.n,x)),q2=s.cols.map(q=>dot(q.n,u));
  for(const [coef,r] of [[s.cols.map((q,i)=>2*q.p[1]*q1[i]),dot(x,x)-s.m.E],
                        [s.cols.map((q,i)=>(q.p[1]*q2[i]+q.p[2]*q1[i])*Math.SQRT2),(dot(x,u)-s.m.F)*Math.SQRT2],
                        [s.cols.map((q,i)=>2*q.p[2]*q2[i]),dot(u,u)-s.m.G]])
   rows.push([ids,coef.map(v=>v*1e6),r*1e6]);
  const m=s.m,k=m.F/m.E,d=m.G-k*m.F,sg=s.sigma;
  const white=h=>[sg*h[0]/m.E,sg*Math.SQRT2*(h[1]-k*h[0])/Math.sqrt(m.E*d),sg*(h[2]-2*k*h[1]+k*k*h[0])/d];
  const ww=v.hr?scale:.12*scale;
  let deficit=[0,0,0];
  if(v.hr){
   const a=white(v.hr.H),lo=v.hr.lambda,hi=a[0]+a[2]-lo;
   const z=Math.min(0,lo-v.hr.lower),y=Math.min(0,hi-v.hr.lower);
   const phi=.5*Math.atan2(-Math.SQRT2*a[1],a[2]-a[0]),ac=Math.cos(phi),as=Math.sin(phi);
   deficit=[z*ac*ac+y*as*as,Math.SQRT2*(z-y)*ac*as,z*as*as+y*ac*ac];
  }
  const zdir=s.cols.map(q=>white(H.covariant(m,q.p)));
  for(let i=0;i<3;i++)rows.push([ids,zdir.map(z=>ww*z[i]),ww*deficit[i]]);
 }
 const n=c.length,h=Array(n).fill(.10),b=Array(n).fill(0);
 for(const [ids,v,r] of rows)for(let i=0;i<ids.length;i++){b[ids[i]]-=r*v[i];h[ids[i]]+=v[i]*v[i];}
 function mul(y){const z=y.map(v=>.10*v);for(const [ids,v] of rows){let a=0;for(let i=0;i<ids.length;i++)a+=v[i]*y[ids[i]];for(let i=0;i<ids.length;i++)z[ids[i]]+=a*v[i];}return z;}
 let y=Array(n).fill(0),r=b.slice(),pre=r.map((v,i)=>v/h[i]),p=pre.slice(),rz=dot(r,pre);
 for(let it=0;it<55&&rz>1e-15;it++){
  const Ap=mul(p),a=rz/dot(p,Ap);for(let i=0;i<n;i++){y[i]+=a*p[i];r[i]-=a*Ap[i];}
  pre=r.map((v,i)=>v/h[i]);const next=dot(r,pre);p=pre.map((v,i)=>v+(next/rz)*p[i]);rz=next;
 }
 return y;
}
function solve(data,k){
 const set=prepare(data,k);let c=Array(set.n).fill(0);
 const initial=set.rows.map(v=>watch(v,c));let before=initial;const steps=[];
 for(let i=0;i<3;i++){
  let best=null;
  for(const w of [30,120,480]){
   const d=directions(set,c,w);
   for(const a of [1,.5,.25,.125,.0625,.025,.008]){
    const h=c.map((v,i)=>v+a*d[i]),tr=watch(set.rows[0],h);
    if(tr.curv>9.033||tr.gram>Math.max(initial[0].gram*1.005,initial[0].gram+1e-8)||tr.rms>=before[0].rms)continue;
    const tq=watch(set.rows[1],h);if(tq.curv>9.033||tq.gram>Math.max(initial[1].gram*1.005,initial[1].gram+1e-8)||tq.rms>=before[1].rms)continue;
    const val=Math.max(tr.rms/initial[0].rms,tq.rms/initial[1].rms)+.25*Math.max(tr.worst/initial[0].worst,tq.worst/initial[1].worst);
    if(!best||val<best.val)best={val,w,a,h,v:[tr,tq]};
   }
  }
  if(!best)break;
  c=best.h;before=best.v;steps.push([best.w,best.a,...before]);
 }
 return {initial,steps,last:before,coefficients:c,directions:set.normals};
}


function auditDataset(){
const W=.0097, xs=[.112,.12141,.141,.163,.171118,.192,.2076,.233,.25182,.2718,.2947,.312,.3455,.3591,.374,.3961,.4134];
const ys=Array.from({length:8},(_,i)=>[.000534,.00267,.00615,.00978,.0206,.044,.187,.244,.392,.467,.4753,.489,.511,.5284,.536,.633,.755,.782,.9863,.9913,.9959,.9977].map(t=>W*(i-4+t))).flat();
const ts=Array.from({length:9},(_,k)=>k*Math.PI/8);
const p=require('./3f95_r262_spatial_wing_ring_rotations.cjs').create({ys,phases:ts,ng:5,held:false}),S=require('./3f95_strong_unequal_packet_cooriented_first_moment.cjs').source(),atlas=require('./3f95_strong_unequal_packet_cooriented_gauss_atlas.cjs');
const native=Array.from({length:48},(_,i)=>atlas.nativePhase(S,i*Math.PI/48,ys,4,5)),data=[];
for(const x of xs){const R=p.ring(x),P=native.map(q=>q.sample(x));for(let i=0;i<ys.length;i++){const m=H.metric(P.map(q=>q[i])),js=R.jets.map(k=>k[i]),sigma=H.covariant(m,js[0].map(w=>w[2]))[2]<0?-1:1;data.push({x,y:ys[i],m,sigma,js});}}
return {ts,data};}
module.exports={dataset,auditDataset,prepare,space,basis,watch,evaluate,solve,dot};
