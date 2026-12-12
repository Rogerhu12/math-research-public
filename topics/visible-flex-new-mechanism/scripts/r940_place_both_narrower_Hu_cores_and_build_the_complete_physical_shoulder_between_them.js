'use strict';
const {huMovingSectionChart,makeHuExplicitTerminalChart,priceHuSectionAt,fitHuTransitionWorld,applyHuTransitionWorld}=require('./r940_attach_the_protected_Hu_terminal_shoulders_to_the_true_exterior_with_full_world_jet_controls.js');
const world=require('./r940_fit_both_transition_profiles_around_the_complete_exact_ruled_Hu_face.js');
const {huPoseMatrix}=require('./r940_move_the_far_Hu_shell_by_true_six_parameter_relative_poses_and_reprice_the_complete_shoulder.js');
const old=require('../computations/20261212-hu-nine-physical-rigid-poses-and-direct-seventeen-time-tube-pricing.json').clock;
function makeHuVerifiedRegions(base,balanced,open,initial,seed,relativePoses,poseMatrix,options={}){
 const R=.270259,nearWidth=.0589,fraction=options.cut??.46;
 const count=options.times??17,ns=options.longitudes??17,na=options.nearRadial??17,nb=options.farRadial??109;
 const ss=Array.from({length:ns},(_,i)=>-.4+.8*i/(ns-1));
 const records=[];
 const normal=(a,b)=>{const q=[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],n=Math.hypot(...q);return q.map(x=>x/n);};
 for(const clock of (options.clocks??Array.from({length:count},(_,i)=>i/(count-1)))){
  const unused=0,t=Math.min(1,clock/.8),amp=Math.max(0,(clock-.8)/.2),sweep=huMovingSectionChart(base,initial,t);
  const near=t===1?makeHuExplicitTerminalChart(base,initial,{amplitude:amp,width:.06,steps:40}):sweep.chart;
  const shell=open(base,balanced,t*seed.options.pitch,Math.min(.46,fraction)),left=base.straight+fraction*base.bend,right=base.period-fraction*base.bend,hi=relativePoses.findIndex(q=>q.t>=t),A=relativePoses[Math.max(0,hi-1)],B=relativePoses[hi],u=B.t===A.t?0:(t-A.t)/(B.t-A.t);
  const pose=A.pose.map((x,i)=>x+u*(B.pose[i]-x)),M=poseMatrix(pose.slice(0,3));
  const yaw=t*seed.options.yaw,ca=Math.cos(yaw),sa=Math.sin(yaw),shift=t*seed.options.shift+(seed.options.shiftSine??0)*Math.sin(Math.PI*t);
  function transform(v,pos){const q=[ca*v[0]+sa*v[2],v[1]+(pos?shift:0),-sa*v[0]+ca*v[2]];return M.map((row,i)=>row[0]*q[0]+row[1]*q[1]+row[2]*q[2]+(pos?pose[3+i]:0));}
  const nearFeet=[],farFeet=[];
  for(const s of ss){
   for(const sign of [-1,1])for(let i=0;i<na;i++){
    const d=nearWidth*i/(na-1),q=near(s,d),rotate=(v,p)=>[v[0],-v[2],sign*(v[1]+(p?base.straight/2:0))];
    const x=rotate(q[0],true),n=normal(rotate(q[1],false),rotate(q[2],false));nearFeet.push([...x,...n,s,sign===1?base.straight+d:base.period-d]);
   }
   const c=sweep.curve(s);for(let i=1;i<na-1;i++){const v=base.straight*i/(na-1);nearFeet.push([c.x,c.y,v-base.straight/2,c.sn,-c.c,0,s,v]);}
  }
  for(let i=0;i<nb;i++){
   const v=left+(right-left)*i/(nb-1),S=shell.at(v);
   for(const s of ss){const jet=S.at(s),x=transform(jet[0],true),n=normal(transform(jet[1],false),transform(jet[2],false));farFeet.push([...x,...n,s,v]);}
  }
  records.push({clock,t,amplitude:amp,nearFeet,farFeet,shellEnds:[left,right],ns,na,nb});
 }
 return records;
}
function fitHuTwoRegionPose(base,initial,part,poseMatrix,previous,outerSteps=26){
 const {nearFeet:N,farFeet:F,ns,na,nb}=part,R=.270259;
 const lo=.0589,hi=part.shellEnds[0]-base.straight,gaps=new Map();
 function length(h){
  const d=Math.abs(h).toFixed(12);if(gaps.has(d))return gaps.get(d);
  let sum=0;for(let m=0;m<256;m++){const t=(m+.5)/256,p=initial(base.straight+lo+(hi-lo)*t);sum+=Math.hypot(p.H*(hi-lo),p.J*h)/256;}
  gaps.set(d,sum);return sum;
 }
 const seams=[];for(let side=0;side<2;side++)for(let i=0;i<ns;i++)for(let j=0;j<ns;j++){
  const a=i*(3*na-2)+(side===0?2*na-1:na-1),b=(side===0?0:(nb-1)*ns)+j;
  seams.push([a,b,length(N[a][6]-F[b][6])]);
 }
 const center=[0,-.45,0];
 function lift(p){const M=poseMatrix(p.slice(0,3));return F.map(z=>{
  let f=[...z];for(let i=0;i<3;i++){const a=M[i];f[i]=center[i]+p[3+i]+a[0]*(z[0]-center[0])+a[1]*(z[1]-center[1])+a[2]*(z[2]-center[2]);
   f[i+3]=a[0]*z[3]+a[1]*z[4]+a[2]*z[5];}return f;});}
 function scalar(a,b,k,L){const dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2],D=dx*dx+dy*dy+dz*dz;
  if(k===2)return Math.sqrt(D)/L;
  const n=k===0?a:b;return 2*R*Math.abs(dx*n[3]+dy*n[4]+dz*n[5])/D;
 }
 function price(coeff){
  const V=lift(coeff),banks=[[],[],[]],px=[0,0,0];
  function add(k,x,i,j,len){const b=banks[k];px[k]=Math.max(px[k],x);
   if(b.length===36&&x<=b.at(-1)[0])return;let p=b.length;while(p&&b[p-1][0]<x)p--;b.splice(p,0,[x,i,j,len,k]);if(b.length>36)b.pop();}
  for(let i=0;i<N.length;i++){const a=N[i];for(let j=0;j<V.length;j++){const b=V[j],dx=b[0]-a[0],dy=b[1]-a[1],dz=b[2]-a[2],D=dx*dx+dy*dy+dz*dz;
    const u=2*R*Math.abs(dx*a[3]+dy*a[4]+dz*a[5])/D,v=2*R*Math.abs(dx*b[3]+dy*b[4]+dz*b[5])/D;
    if(!banks[0].length||banks[0].length<36||u>banks[0].at(-1)[0])add(0,u,i,j,0);
    if(!banks[1].length||banks[1].length<36||v>banks[1].at(-1)[0])add(1,v,i,j,0);
  }}
  for(const [i,j,L] of seams)add(2,scalar(N[i],V[j],2,L),i,j,L);
  return {px,banks,objective:Math.max(...px)};
 }
 const dot=(a,b)=>a.reduce((z,x,i)=>z+x*b[i],0);
 let p=previous??[0,0,0,0,0,0],state=price(p);const init=state.px.slice(),log=[];
 for(let it=0;it<outerSteps;it++){
  const worst=state.objective,h=1e-5,rows=state.banks.flat().map(([v,i,j,L,k])=>({b:v-worst,v,i,j,L,k,d:[]}));
  for(let m=0;m<6;m++){const a=p.slice(),b=p.slice();a[m]+=h;b[m]-=h;const T=lift(a),U=lift(b);
   for(const q of rows)q.d[m]=(scalar(N[q.i],T[q.j],q.k,q.L)-scalar(N[q.i],U[q.j],q.k,q.L))/(2*h);}
  const best=rows.reduce((a,b)=>a.b>b.b?a:b);let avg=best.d.slice(),cost=best.b;
  const mu=3;
  for(let it2=0;it2<700;it2++){const v=rows.reduce((a,b)=>a.b-dot(avg,a.d)/mu>b.b-dot(avg,b.d)/mu?a:b);
   const delta=v.d.map((u,j)=>u-avg[j]),gap=v.b-cost-dot(avg,delta)/mu;if(gap<1.e-9)break;
   const step=Math.min(1,mu*gap/(dot(delta,delta)+1.e-22));avg=avg.map((v,j)=>v+step*delta[j]);cost+=step*(v.b-cost);
  }
  let win=null;const cap=Math.min(1,.18*mu/(Math.hypot(...avg)+1e-12));
  for(const a of [1,.5,.25,.125,.0625,.03125]){const q=p.map((v,j)=>v-a*cap*avg[j]/mu),trial=price(q);
   if(trial.objective<worst-1e-8&&(!win||trial.objective<win.trial.objective))win={q,trial};}
  if(!win)break;p=win.q;state=win.trial;log.push(state.px);
 }
 return {clock:part.clock,initial:init,pose:p,final:state.px,log,feet:state.banks.map(row=>row.slice(0,3).map(([x,i,j,L,k])=>[x,N[i].slice(6),F[j].slice(6),L,k])),pairs:2*N.length*F.length,seams:seams.length};
}
function huScrewAxisSchedule(phase,k){
 const stop=.20;
 if(phase<0||phase>1)throw Error('outside the two-core motion');
 if(phase<=.10)return {opening:0,amplitude:0,angle:0,centerY:(1-phase/.10)/k+(phase/.10)*.112};
 if(phase<=stop)return {opening:0,amplitude:0,angle:Math.PI/2*(phase-.10)/.10,centerY:.112};
 if(phase<=.84)return {opening:(phase-stop)/(.84-stop),amplitude:0,angle:Math.PI/2,centerY:.112};
 return {opening:1,amplitude:(phase-.84)/.16,angle:Math.PI/2,centerY:.112};
}
function huInitialTurningMap(rows,phase,k){
 const alpha0=1/k,center=.112,translate=(alpha0-center)*Math.min(1,phase/.10);
 if(phase<=0)return rows;
 const angle=Math.max(0,Math.min(1,(phase-.1)/.10))*Math.PI/2;
 const coord=[0,1,2].map(k=>rows.map(r=>r[k]));
 const K=x=>[x,0,0,0,0,0],sum=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),sc=(a,k)=>a.map(v=>v*k);
 function product(a,b){return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]];}
 function unary(a,f,d,dd){return [f,d*a[1],d*a[2],d*a[3]+dd*a[1]*a[1],d*a[4]+dd*a[1]*a[2],d*a[5]+dd*a[2]*a[2]];}
 function cutoff(square,lo,hi){if(square[0]<=lo*lo)return K(0);if(square[0]>=hi*hi)return K(1);
  const r=Math.sqrt(square[0]),z=unary(square,r,.5/r,-.25/(r**3)),u=(r-lo)/(hi-lo),f=u*(1-u);return unary(z,u*u*u*(10-15*u+6*u*u),30*f*f/(hi-lo),60*f*(1-2*u)/(hi-lo)**2);}
 const [x,y,z]=coord,oy=sub(y,K(alpha0));
 const y1=sub(y,sc(cutoff(sum(product(x,x),product(oy,oy)),.312,.875),translate));
 let xx=x,zz=z;
 if(angle){const yy=sub(y1,K(center)),sq=sum(sum(product(x,x),product(yy,yy)),product(z,z)),a=sc(cutoff(sq,.333,.875),angle),A=Math.sin(a[0]),B=Math.cos(a[0]),sn=unary(a,A,B,-A),cs=unary(a,B,-A,-B);
  xx=sum(product(cs,x),product(sn,z));zz=sub(product(cs,z),product(sn,x));}
 return rows.map((r,i)=>[xx[i],y1[i],zz[i]]);
}
function huInterpolateOpeningAxis(knots,phase,k){
 const j=knots.findIndex(r=>r[0]/100>=phase);if(j<0||phase<0)throw Error('outside synchronized clock');
 const a=knots[Math.max(0,j-1)],b=knots[j],t=a===b?0:(phase-a[0]/100)/(b[0]/100-a[0]/100);
 const params=a[1].map((x,i)=>(1-t)*(a[0]===0&&i===1?1/k:x/100000)+t*(b[0]===0&&i===1?1/k:b[1][i]/100000));
 return {opening:Math.min(1,phase/.8),amplitude:Math.max(0,(phase-.8)/.2),angle:params[0],centerY:params[1],roll:params[2],axial:params[3]};
}
function huRigidExtensionAtBothCores(rows,par,k){
 const coord=[0,1,2].map(k=>rows.map(r=>r[k]));
 const K=x=>[x,0,0,0,0,0],sum=(a,b)=>a.map((v,i)=>v+b[i]),sub=(a,b)=>a.map((v,i)=>v-b[i]),sc=(a,k)=>a.map(v=>v*k);
 function product(a,b){return [a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]];}
 function unary(a,f,d,dd){return [f,d*a[1],d*a[2],d*a[3]+dd*a[1]*a[1],d*a[4]+dd*a[1]*a[2],d*a[5]+dd*a[2]*a[2]];}
 function cutoff(square,lo,hi){if(square[0]<=lo*lo)return K(0);if(square[0]>=hi*hi)return K(1);
  const r=Math.sqrt(square[0]),z=unary(square,r,.5/r,-.25/(r**3)),u=(r-lo)/(hi-lo),f=u*(1-u);return unary(z,u*u*u*(10-15*u+6*u*u),30*f*f/(hi-lo),60*f*(1-2*u)/(hi-lo)**2);}
 
 const [x,y,z]=coord,oy=sub(y,K(1/k)),turn=par.angle,roll=par.roll,ay=par.centerY;
 const y1=sub(y,sc(cutoff(sum(product(x,x),product(oy,oy)),.312,.875),1/k-ay)),yy=sub(y1,K(ay));
 const rr=sum(sum(product(x,x),product(yy,yy)),product(z,z)),clock=cutoff(rr,.36,.875);
 function cs(v){return [unary(v,Math.cos(v[0]),-Math.sin(v[0]),-Math.cos(v[0])),unary(v,Math.sin(v[0]),Math.cos(v[0]),-Math.sin(v[0]))];}
 const [C,S]=cs(sc(clock,roll)),[A,B]=cs(sc(clock,turn)),x1=sub(product(C,x),product(S,yy)),y2=sum(product(S,x),product(C,yy));
 const x2=sum(product(A,x1),product(B,z)),z2=sub(product(A,z),product(B,x1)),co=Math.cos(turn),si=Math.sin(turn);
 const transverse=sub(sc(x2,co),sc(z2,si)),rad=sum(product(transverse,transverse),product(y2,y2)),slide=sc(cutoff(rad,.36,.875),par.axial);
 const xx=sum(x2,sc(slide,si)),zz=sum(z2,sc(slide,co)),outY=sum(y2,K(ay));
 return rows.map((r,i)=>[xx[i],outY[i],zz[i]]);
}
function buildHuSeparatedCoreFilm(base,balanced,open,initial,seed,oldPoses,newPoses,matrix,phase,cfg={}){
 const ll=base.straight,B=base.bend,P=base.period,k=base.elbow;
 const sync=cfg.synchronizedKnots?huInterpolateOpeningAxis(cfg.synchronizedKnots,phase,k):null;
 const turn=sync??(cfg.turningAxis?huScrewAxisSchedule(phase,k):null);
 const t=turn?turn.opening:Math.min(1,phase/.8),amp=turn?turn.amplitude:Math.max(0,(phase-.8)/.2), edge=(cfg.cut??.86)*B, near=cfg.nearWidth??.0589;
 const leftLimit=cfg.nearCompression??.09,rightLimit=cfg.farCompression??.19;
 if(leftLimit<=0||rightLimit<=0||rightLimit>=edge-.46*B)throw Error('invalid extension span');
 const sweep=huMovingSectionChart(base,initial,t),nchart=t===1&&!cfg.ruledNearAtTerminal?makeHuExplicitTerminalChart(base,initial,{amplitude:amp,width:near+leftLimit+.005,steps:100}):sweep.chart;
 const far=open(base,balanced,t*seed.options.pitch,.46),positive=cfg.ambientTurning&&turn;
 const oldFar=positive&&(sync?phase>0:phase>.2)?open(base,balanced,0,.46):null;
 const baseline=(s,v)=>positive?(sync?huRigidExtensionAtBothCores(start(s,v),sync,k):huInitialTurningMap(start(s,v),.2,k)):start(s,v);
 const sample=(rows,u,key)=>{const j=rows.findIndex(r=>r[key]>=u),a=rows[Math.max(0,j-1)],b=rows[j],q=a===b?0:(u-a[key])/(b[key]-a[key]);return a.pose.map((v,i)=>v+q*(b.pose[i]-v));};
 const old=sample(oldPoses,t,'t'),fresh=sample(newPoses,phase,'clock'),U=matrix(old.slice(0,3)),V=matrix(fresh.slice(0,3)),center=[0,-.45,0];
 const yaw=t*seed.options.yaw,cy=Math.cos(yaw),sy=Math.sin(yaw),shift=t*seed.options.shift+(seed.options.shiftSine??0)*Math.sin(Math.PI*t);
 function rigid(a,isPoint){const h=isPoint?1:0;
  if(turn){const c=Math.cos(turn.angle),s=Math.sin(turn.angle),r=turn.roll??0,cc=Math.cos(r),ss=Math.sin(r),u=cc*a[0]-ss*(a[1]-h/k),v=ss*a[0]+cc*(a[1]-h/k),z=a[2]+h*(turn.axial??0);return [c*u+s*z,v+h*turn.centerY,-s*u+c*z];}
  const y=[cy*a[0]+sy*a[2],a[1]+h*shift,-sy*a[0]+cy*a[2]];
  const z=U.map((r,i)=>r[0]*y[0]+r[1]*y[1]+r[2]*y[2]+h*(old[3+i]-center[i]));
  return V.map((r,i)=>r[0]*z[0]+r[1]*z[1]+r[2]*z[2]+h*(fresh[3+i]+center[i]));
 }
 function start(s,v){
  const p=initial(v),C=Math.cos(k*s),S=Math.sin(k*s),J=p.J;
  return [[S/k-S*p.x,(1-C)/k+C*p.x,p.z],[J*C,J*S,0],[-S*p.x1,C*p.x1,p.z1],[-k*J*S,k*J*C,0],[-k*p.x1*C,-k*p.x1*S,0],[-S*p.x2,C*p.x2,p.z2]];
 }
 function nearJet(s,u,side){return nchart(s,u).map((a,i)=>{
  const h=i===2||i===4?side:1;
  return [h*a[0],-h*a[2],h*side*(a[1]+(i===0?ll/2:0))];});}
 function remap(j,p,q){return [j[0],j[1],j[2].map(x=>x*p),j[3],j[4].map(x=>x*p),j[5].map((x,i)=>x*p*p+j[2][i]*q)];}
 function diff(a,b){return a.map((r,i)=>r.map((x,j)=>x-b[i][j]));}
 function coordinate(u,c,delta){const h=Math.tanh((u-c)/delta),p=1-h*h;return [c+delta*h,p,-2*h*p/delta];}
 return {at(vv){
  const v=vv===P?0:vv;
  if(positive&&!sync&&phase<=.2)return {at:s=>huInitialTurningMap(start(s,v),phase,k)};
  if((!turn&&t===0)||phase===0)return {at:s=>start(s,v)};
  if(v<=ll)return {at(s){const a=sweep.curve(s);return [[a.x,a.y,v-ll/2],[a.c,a.sn,0],[0,0,1],[-a.h*a.sn,a.h*a.c,0],[0,0,0],[0,0,0]];}};
  const side=v<=ll+B+ll/2?1:-1, u=side===1?v-ll:P-v;
  const transverse=x=>side===1?ll+x:P-x;
  if(u<=near)return {at:s=>nearJet(s,u,side)};
  if(u>=edge){const z=far.at(v);return {at:s=>z.at(s).map((a,i)=>rigid(a,i===0))};}
  const A=coordinate(u,near,leftLimit),F=coordinate(u,edge,rightLimit),vn=transverse(A[0]),vf=transverse(F[0]),f=far.at(vf),fo=oldFar?oldFar.at(vf):null;
  const x=(u-near)/(edge-near),xx=x*x,x1=1-x, chi=xx*x*(10-15*x+6*xx),
      cp=side*30*xx*x1*x1/(edge-near),cpp=60*x*x1*(1-2*x)/((edge-near)*(edge-near));
  return {at(s){const n=remap(diff(nearJet(s,A[0],side),start(s,vn)),A[1],side*A[2]);
   const before=fo?fo.at(s).map((a,i)=>sync?rigid(a,i===0):[a[2],a[1]+(i===0?.112-1/k:0),-a[0]]):start(s,vf);
   const b=remap(diff(f.at(s).map((a,i)=>rigid(a,i===0)),before),F[1],side*F[2]);
   const d=diff(b,n),z=baseline(s,v).map((r,i)=>r.map((a,j)=>a+n[i][j]+chi*d[i][j]));
   for(let j=0;j<3;j++){z[2][j]+=cp*d[0][j];z[4][j]+=cp*d[1][j];z[5][j]+=2*cp*d[2][j]+cpp*d[0][j];}
   return z;
  }};
 }};
}
function huResponseFrame(part,c) {
 const {z,cols,id,g}=part,a=z.slice();
 for(let k=0;k<id.length;k++){const x=c[id[k]];if(x)for(let j=0;j<18;j++)a[j]+=x*cols[k][j];}
 const T=a.slice(3,6),V=a.slice(6,9),dot=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2],E=dot(T,T),F=dot(T,V),G=dot(V,V),raw=[T[1]*V[2]-T[2]*V[1],T[2]*V[0]-T[0]*V[2],T[0]*V[1]-T[1]*V[0]],D=dot(raw,raw),n=raw.map(x=>x/Math.sqrt(D));
 return {a,T,V,n,E,F,G,D,g};
}
function huShapeGradient(kind,iv,jv,frames,partials,K) {
 const rho=.270259,fr=frames[iv],{a,T,V,n,E,F,G,D,g}=fr,out=new Float64Array(K),q=new Float64Array(18),qj=new Float64Array(18);
 const dot=(u,v)=>u[0]*v[0]+u[1]*v[1]+u[2]*v[2],tup=i=>a.slice(i,i+3);
 function plus(row,v,mul){for(let k=0;k<3;k++)q[3*row+k]+=mul*v[k];}
 function normal(z,w){const zT=dot(T,z),zV=dot(V,z);plus(1,n,-w*(G*zT-F*zV)/D);plus(2,n,-w*(E*zV-F*zT)/D);}
 function ker(aa,ab,bb){const large=Math.hypot(aa,ab)>=Math.hypot(ab,bb),v=large?[-ab,aa]:[-bb,ab],m=Math.hypot(...v);return m>1.e-13?v.map(x=>x/m):[1,0];}
 if(kind===0){
  const e=(E+2*g.vs*F+g.vs*g.vs*G)/g.J**2,b=(F+g.vs*G)*g.vz/g.J,h=G*g.vz*g.vz,lambda=.5*(e+h+(jv?1:-1)*Math.hypot(e-h,2*b));const v=ker(e-lambda,b,h-lambda);
  const x=v[0]/g.J,y=v[0]*g.vs/g.J+v[1]*g.vz,W=T.map((u,i)=>x*u+y*V[i]);plus(1,W,2*x);plus(2,W,2*y);
 }else if(kind===1){
  const U=tup(9),W=tup(12),Z=tup(15),l=dot(n,U),m=dot(n,W),h=dot(n,Z),tr=(G*l+E*h-2*F*m)/D,lambda=.5*(tr+(jv?1:-1)*Math.sqrt(Math.max(0,tr*tr-4*(l*h-m*m)/D)));
  const v=ker(l-lambda*E,m-lambda*F,h-lambda*G),C=Math.sqrt(E*v[0]**2+2*F*v[0]*v[1]+G*v[1]**2),x=v[0]/C,y=v[1]/C;
  const z=U.map((u,i)=>x*x*u+2*x*y*W[i]+y*y*Z[i]),w=T.map((u,i)=>x*u+y*V[i]);normal(z,rho);
  plus(3,n,rho*x*x);plus(4,n,2*rho*x*y);plus(5,n,rho*y*y);plus(1,w,-2*rho*lambda*x);plus(2,w,-2*rho*lambda*y);
 }else{
  const end=frames[jv].a,d=[end[0]-a[0],end[1]-a[1],end[2]-a[2]],dd=dot(d,d);
  if(dd<1.e-21)return out;
  const nd=dot(n,d),z=2*rho/dd;normal(d,z);
  for(let i=0;i<3;i++){qj[i]=z*(n[i]-2*nd*d[i]/dd);q[i]=-qj[i];}
 }
 function bind(p,s){const {cols,id}=partials[p];for(let k=0;k<id.length;k++){const c=cols[k];let x=0;for(let i=0;i<18;i++)x+=s[i]*c[i];out[id[k]]+=x;}}
 bind(iv,q);if(kind===2)bind(jv,qj);return out;
}
function fitHuTwoCoreWorld(t,where,partials,K,params={}){
 const ell=.270259,bankSize=55,zero=Array(K).fill(0);
 const n=where.length;function evaluateAt(i,coeff){const {z,cols,id,g}=partials[i],a=z.slice();for(let k=0;k<id.length;k++){const h=coeff[id[k]];if(!h)continue;const v=cols[k];for(let j=0;j<18;j++)a[j]+=h*v[j];}
  const x=a[4]*a[8]-a[5]*a[7],y=a[5]*a[6]-a[3]*a[8],z1=a[3]*a[7]-a[4]*a[6],D=x*x+y*y+z1*z1,r=1/Math.sqrt(D),nx=x*r,ny=y*r,nz=z1*r;
  const E=a[3]*a[3]+a[4]*a[4]+a[5]*a[5],F=a[3]*a[6]+a[4]*a[7]+a[5]*a[8],G=a[6]*a[6]+a[7]*a[7]+a[8]*a[8];
  const e=(E+2*g.vs*F+g.vs*g.vs*G)/(g.J*g.J)-1,b=(F+g.vs*G)*g.vz/g.J,h=G*g.vz*g.vz-1,dis=Math.hypot(e-h,2*b);
  const l=nx*a[9]+ny*a[10]+nz*a[11],m=nx*a[12]+ny*a[13]+nz*a[14],nn=nx*a[15]+ny*a[16]+nz*a[17],tr=(G*l+E*nn-2*F*m)/D,di=Math.sqrt(Math.max(0,tr*tr-4*(l*nn-m*m)/D));
  return [a[0],a[1],a[2],nx,ny,nz,.5*(e+h-dis),.5*(e+h+dis),.5*ell*(tr-di),.5*ell*(tr+di)];}
 const d=new Float64Array(10*n),floor=[0,1,1],mult=[.60,1,1];
 function price(c){
  const banks=[[],[],[]],max=[0,0,0];function hit(k,i,j,val){
    const a=banks[k],w=Math.abs(val);if(w>max[k])max[k]=w;
    if(a.length===bankSize&&w<=a[bankSize-1][2])return;
    let h=a.length;while(h&&a[h-1][2]<w)h--;a.splice(h,0,[i,j,w,Math.sign(val)||1]);if(a.length>bankSize)a.pop();}
  for(let i=0;i<n;i++){const p=evaluateAt(i,c);d.set(p,10*i);hit(0,i,0,p[6]);hit(0,i,1,p[7]);hit(1,i,0,p[8]);hit(1,i,1,p[9]);}
  for(let i=0;i<n;i++){const a=i*10,x=d[a],y=d[a+1],z=d[a+2],nx=d[a+3],ny=d[a+4],nz=d[a+5];
   for(let j=0;j<i;j++){const b=10*j,dx=d[b]-x,dy=d[b+1]-y,dz=d[b+2]-z,D=dx*dx+dy*dy+dz*dz;if(D<1.e-21)continue;
    const scale=2*ell/D,o=scale*(nx*dx+ny*dy+nz*dz),p=-scale*(d[b+3]*dx+d[b+4]*dy+d[b+5]*dz);
    if(banks[2].length<bankSize||Math.abs(o)>banks[2][bankSize-1][2])hit(2,i,j,o);
    if(banks[2].length<bankSize||Math.abs(p)>banks[2][bankSize-1][2])hit(2,j,i,p);}}
  const z=max.map((p,i)=>mult[i]*p-floor[i]);const value=Math.max(...z)+.12*z.reduce((s,x)=>s+Math.max(x,0),0);
  return {max,value,banks};
 }
 function signedRow(k,i,j,c){const a=evaluateAt(i,c);if(k<2)return a[6+2*k+j];const b=evaluateAt(j,c);const u=b[0]-a[0],v=b[1]-a[1],w=b[2]-a[2],D=u*u+v*v+w*w;return D<1.e-21?0:2*ell*(a[3]*u+a[4]*v+a[5]*w)/D;}

 let c=params.parent.slice(),v=price(c),init=v.max.slice(),log=[];
 const dot=(x,y)=>x.reduce((z,a,i)=>z+a*y[i],0);
 for(let iteration=0;iteration<params.steps;iteration++){
  const atom=partials.map(q=>huResponseFrame(q,c));
  const top=Math.max(...v.max.map((a,i)=>mult[i]*a-floor[i])),set=[];
  for(let k=0;k<3;k++)for(const [i,j,w,sign] of v.banks[k]){
   const b=mult[k]*w-floor[k]-top;
   if(b<-.30&&k!==0)continue;
   const d=huShapeGradient(k,i,j,atom,partials,K),factor=mult[k]*sign;for(let p=0;p<K;p++)d[p]*=factor;
   // The fixed metric is also kept below the already attained acceptance threshold.
   set.push({d,b:k===0?Math.max(b,mult[k]*(w-init[0])-.035):b});
  }
  const peak=set.reduce((u,z)=>z.b>u.b?z:u),mu=params.mu??18;
  const mean=Float64Array.from(peak.d);let value=peak.b;
  for(let z=0;z<380;z++){
   let best=null,bestVal=-Infinity;
   for(const p of set){const t=p.b-dot(mean,p.d)/mu;if(t>bestVal){bestVal=t;best=p;}}
   let sq=0,dotd=0;
   for(let k=0;k<K;k++){const x=best.d[k]-mean[k];sq+=x*x;dotd+=mean[k]*x;}
   const gap=best.b-value-dotd/mu;if(gap<=1.e-9)break;
   const l=Math.min(1,mu*gap/(1.e-22+sq));for(let k=0;k<K;k++)mean[k]+=l*(best.d[k]-mean[k]);value+=l*(best.b-value);
  }
  const norm=Math.max(...mean.map(Math.abs)),scale=Math.min(1,mu*.09/(1.e-13+norm));
  let next=null;
  for(const a of [1,.5,.25,.125,.0625,.03125,.015625]){
   const p=c.map((x,k)=>x-a*scale*mean[k]/mu),w=price(p);
   const wt=Math.max(...w.max.map((q,i)=>mult[i]*q-floor[i]));
   if(wt<top-1.e-7&&w.max[0]<init[0]+.016&&(!next||wt<next.top))next={p,w,top:wt};
  }
  if(!next)break;c=next.p;v=next.w;log.push(v.max.slice());
 }
 return {t,c,init,last:v.max,log,sites:n};
}


function openHuTwoCoreMovie(data,turningAxis=false,ambientTurning=false,synchronized=false){
 const {base,bal,open,initial,seed,J}=world.loadHuTransitionWorld(),cfg={cut:data.cut,turningAxis,ambientTurning,synchronizedKnots:synchronized?data.synchronizedKnots:null};
 const gauge=(s,v)=>{const p=initial(v);return {J:p.J,vs:0,vz:1/p.H,w:v,ws:0,wv:1,wss:0,wsv:0,wvv:0};};
 const field=t=>buildHuSeparatedCoreFilm(base,bal,open,initial,seed,old,data.poses,huPoseMatrix,t,cfg);
 const select=(t,radial=173,longitude=19)=>priceHuSectionAt(base,seed,field(t),gauge,t,radial,longitude);
 const cross=(t,ns=19,na=11,nb=53)=>{const parts=makeHuVerifiedRegions(base,bal,open,initial,seed,old,huPoseMatrix,{clocks:[t],cut:cfg.cut,longitudes:ns,nearRadial:na,farRadial:nb});
  const j=data.poses.findIndex(p=>p.clock>=t),a=data.poses[Math.max(0,j-1)],b=data.poses[j],u=a===b?0:(t-a.clock)/(b.clock-a.clock),q=a.pose.map((v,i)=>v+u*(b.pose[i]-v));
  return fitHuTwoRegionPose(base,initial,parts[0],huPoseMatrix,q,0);};
 return {world:{base,bal,open,initial,seed,J},gauge,field,select,cross};
}
module.exports={makeHuVerifiedRegions,fitHuTwoRegionPose,buildHuSeparatedCoreFilm,openHuTwoCoreMovie,huResponseFrame,huShapeGradient,fitHuTwoCoreWorld};
if(require.main===module){
 const cfg=require('../computations/20261212-hu-narrow-screw-poses-cross-feet-and-physical-annuli.json'),model=openHuTwoCoreMovie(cfg,process.argv.includes("--turning-axis"),process.argv.includes("--ambient-turning"),process.argv.includes("--synchronized")),t=Number(process.argv[2]||1);
 if(process.argv[3]==='cross'){const r=model.cross(t);console.log(JSON.stringify({t,ratios:r.final,pairs:r.pairs,paths:r.seams}));}
 else {const F=model.field(t),{base,seed,J}=model.world,g=model.gauge,layer=process.argv.includes("--turning-axis")||process.argv.includes("--synchronized")?null:cfg.terminalXYZ;
  let fitted=t===1&&layer?applyHuTransitionWorld(base,F,g,J.bernsteinJets,layer.options,layer.result.c):F;
  if(layer&&t===1&&cfg.secondWorld)fitted=applyHuTransitionWorld(base,fitted,g,J.bernsteinJets,cfg.secondWorld.options,cfg.secondWorld.result.c);
  console.log(JSON.stringify(priceHuSectionAt(base,seed,fitted,g,t,173,19)));}
}
