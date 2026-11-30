"use strict";
// Numerical whole-width positions. Input y is in the original material coordinates.
const grip=require("./3f95_strong_unequal_packet_shifted_nonruled_grip.cjs");
const atlas=require("./3f95_strong_unequal_packet_cooriented_gauss_atlas.cjs");
const ref=require("./3f95_strong_unequal_packet_cooriented_first_moment.cjs");
const {ajet4}=require("./3f95_strong_unequal_packet_cooriented_polynomial.cjs");
const dot=(u,v)=>u.reduce((s,x,k)=>s+x*v[k],0),scale=(u,v)=>u.map(x=>x*v),add=(u,v)=>u.map((x,k)=>x+v[k]);
const split=[.0046172,.0050828],rim=[-.0388,.0388];
function make(n=64,nFit=200){
 const model=grip.make(nFit,n),S=ref.source(),a=model.x.map(x=>ajet4(x)[0]);
 const cuts=[...new Set([...Array.from({length:129},(_,j)=>-.0388+.0776*j/128),...Array.from({length:8},(_,j)=>[0,.00714,.46886,.476,.524,.53114,.99286,1].map(v=>.0097*(j-4+v))).flat(),...split,...split.flatMap((v,k)=>[v+(k?1:-1)*.0006])].map(v=>+v.toFixed(14)))].sort((a,b)=>a-b),target=model.x.map(()=>cuts.map(()=>[0,0]));
 for(let t=0;t<48;t++){const phase=atlas.nativePhase(S,Math.PI*t/48,cuts,4,5);for(let i=0;i<n;i++){
  phase.sample(model.x[i]).forEach((b,j)=>{target[i][j][0]+=dot(b[2],b[2])/48;target[i][j][1]+=dot(b[2],b[5])/48;});}}
 for(const row of target)for(const l of row){l[0]=Math.sqrt(l[0]);l[1]/=l[0];}
 const [gn,gw]=S.P.gauss(8);
 function L(i,y){let low=0,hi=cuts.length-1;while(hi-low>1){let j=(low+hi)>>1;if(y<cuts[j])hi=j;else low=j;}
 const [m,v]=target[i][low],[p,q]=target[i][hi],h=cuts[hi]-cuts[low],u=(y-cuts[low])/h,u2=u*u,
 H=u2*(3-2*u),dH=6*u*(1-u)/h,A=u*(1-u)**2,B=u2*(u-1);
 return [(1-H)*m+H*p+h*(A*v+B*q),dH*(p-m)+(1-u)*(1-3*u)*v+u*(3*u-2)*q];}
 function frame(t,query,options={}){
 const Y=Array.from(new Set([...split,...query.filter(y=>y>=split[0]&&y<=split[1])])).sort((a,b)=>a-b),
 G=model.section(t,Y,options.polish||0),c=Math.cos(t),P=Array.from({length:n},()=>Array(query.length)),stats=[];
 for(let i=0;i<n;i++)for(let side=0;side<2;side++){
 const d=side?1:-1,y0=split[side],ye=rim[side],span=Math.abs(ye-y0),mid=G.jets[Y.indexOf(y0)][i],pt=mid[0],U=mid[2],C=mid[5],l0=Math.hypot(...U),T=scale(U,1/l0),Td=scale(add(C,scale(T,-dot(C,T))),1/l0),ed=[model.x[i],ye,0],
 ylist=cuts.filter(y=>d*(y-y0)>=-1e-15&&d*(ye-y)>=-1e-15).sort((l,r)=>d*(l-r));
 function intPart(f,y,v){const h=(v-y)/2,p=(v+y)/2;let r=null;for(let j=0;j<gn.length;j++){const z=f(p+h*gn[j]);if(!r)r=z.map(()=>0);z.forEach((v,k)=>r[k]+=v*gw[j]*h*d);}return r;}
 function integral(f,y=ye){let total=null;for(let j=1;j<ylist.length&&d*(y-ylist[j-1])>1e-17;j++){const end=d*(ylist[j]-y)>0?y:ylist[j],q=intPart(f,ylist[j-1],end);total=total?add(total,q):q;}return total;}
 const mu=[0,0],eta=(u)=>16*u*u*(1-u)**2;
 function rates(y){const u=d*(y-y0)/span,s=u*span,r=Math.min(1,s/(options.ramp||.022)),r0=1-r*r*(3-2*r),r1=-6*r*(1-r)/(options.ramp||.022),
 h=.0006,j=Math.min(1,s/h),jet=s*(1-j)**3,jet1=(1-j)**2*(1-4*j),e=eta(u),ep=32*u*(1-u)*(1-2*u)/span,
 g=L(i,y),inner=L(i,y0),outer=L(i,ye),outerDistance=span-s,off=(distance,delta,derivative,sign)=>{const z=Math.max(0,Math.min(1,distance/.001)),v=z**3*(10-15*z+6*z*z),vp=30*z*z*(1-z)**2/.001,k=distance*sign;return [(delta+derivative*k)*(1-v),derivative*(1-v)-(delta+derivative*k)*vp*sign];},di=off(s,l0-inner[0],dot(C,T)-inner[1],d),de=off(outerDistance,1-outer[0],-outer[1],-d),basis=e*(2*u-1),bd=ep*(2*u-1)+2*e/span,k=(options.angular===undefined?.022:options.angular)*a[i]*(.7+.3*c);
 const q=[0,2].map((id,b)=>T[id]*r0+d*Td[id]*jet+mu[b]*e+(id===2?k*basis:0)),dq=[0,2].map((id,b)=>d*T[id]*r1+Td[id]*jet1+d*mu[b]*ep+(id===2?d*k*bd:0));
 return [g[0]+di[0]+de[0],g[1]+di[1]+de[1],e,d*ep,q,dq];}
 const o=integral(y=>{const [l,,e,,q]=rates(y);return [l*e,l*q[0],l*q[1],e];});for(let k=0;k<2;k++)mu[k]=(d*(ed[2*k]-pt[2*k])-o[k+1])/o[0];
 const dy=(d*(ed[1]-pt[1])-integral(y=>{const [l,,,,q]=rates(y);return [l*Math.sqrt(1-dot(q,q))];})[0])/o[3];
 function tangent(y){const [l,ly,e,ep,q,qp]=rates(y),yy=Math.sqrt(1-dot(q,q)),v=[q[0],yy,q[1]],vy=[qp[0],-dot(q,qp)/yy,qp[1]];return [add(scale(v,l),[0,dy*e,0]),add(add(scale(v,ly),scale(vy,l)),[0,dy*ep,0])];}
 // The cumulative integral uses the same fixed subintervals for every query.
 const prefix=[pt];for(let j=1;j<ylist.length;j++)prefix.push(add(prefix[j-1],scale(intPart(y=>tangent(y)[0],ylist[j-1],ylist[j]),d)));
 for(let j=0;j<query.length;j++){const y=query[j];if(d*(y-y0)<=0||d*(ye-y)<-1e-15)continue;
 let k=0;while(k+1<ylist.length&&d*(y-ylist[k+1])>=-1e-17)k++;const T=tangent(y);
 const z=d*(y-ylist[k])>1e-17?add(prefix[k],scale(intPart(v=>tangent(v)[0],ylist[k],y),d)):prefix[k];
 P[i][j]=[z,...T];}
 stats.push({i,side,dy,join:Math.hypot(...add(prefix.at(-1),scale(ed,-1)))});}
 for(let j=0;j<query.length;j++)if(query[j]>=split[0]&&query[j]<=split[1])for(let i=0;i<n;i++){const p=G.jets[Y.indexOf(query[j])][i];P[i][j]=[p[0],p[2],p[5]];}
 if(P.some(row=>query.some((_,k)=>!row[k])))throw Error("whole packet latitude range");
 return {x:model.x,y:query,t,jets:P,grip_center_in_static_shell:G.grip_center_in_static_shell,grip_basis:G.grip_basis,stats};}
 return {frame,x:model.x};
}
module.exports={make};
if(require.main===module){const p=make(+(process.argv[2]||32));for(const t of [0,Math.PI/2,Math.PI]){
 const r=p.frame(t,[-.0388,-.024,-.012,0,.0046172,.005,.0050828,.017,.031,.0388]);
 console.log(JSON.stringify({t,x:r.x.length,actual_grip:r.grip_center_in_static_shell,max_join:Math.max(...r.stats.map(s=>s.join)),max_speed_adjustment:Math.max(...r.stats.map(s=>Math.abs(s.dy)))}));}}
