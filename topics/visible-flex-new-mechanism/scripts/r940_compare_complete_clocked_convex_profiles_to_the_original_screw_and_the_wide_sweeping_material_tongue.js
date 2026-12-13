'use strict';
const {records,hull}=require('./r940_six_explicit_equal_perimeter_convex_profiles_for_the_second_closed_meridian_on_the_three_pole_handle.js');
const {certifiedBase,makeSharedLatitudeTable}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {deflatedCenterJet}=require('./r940_certify_two_disjoint_complete_material_meridians_and_two_compression_disks_on_the_same_rolling_screw.js');
const {relativeTongueTable,localTongueFrame}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
function checker(F=384,subdivision=8,spans=16){
 const {base,cfg}=certifiedBase(),g=base.g,{I,Q,pi,zero,one,add,sub,mul,div,sq,scale,root,trig}=g,
  b=makeSharedLatitudeTable(base,F,subdivision),R=Q(866,1000),Rold=Q(87,100),a=Q(9,10),cs=trig(div(pi,I(60)),true),sn=trig(div(pi,I(60)),false),
  parts=records.map(z=>hull(z.vertices)),S=2**18;
 const factors=parts.map(z=>div(sub(Q(855,100),scale(mul(pi,a),2)),z.map((p,i)=>{const q=z[(i+1)%z.length];const n=(p[0]-q[0])**2+(p[1]-q[1])**2;if(!Number.isSafeInteger(n))throw Error('edge');return root(I(n));}).reduce(add)));
 const vert=parts.map((z,j)=>z.map(p=>p.map(v=>scale(factors[j],v))));
 const dot=(v,w)=>v.map((x,i)=>mul(x,w[i])).reduce(add),norm=x=>root(x.map(sq).reduce(add)),unit=x=>x.map(v=>div(v,norm(x))),
  cross=(v,w)=>v.map((_,k)=>sub(mul(v[(k+1)%3],w[(k+2)%3]),mul(v[(k+2)%3],w[(k+1)%3]))),
  maxAbs=x=>Math.max(-x[0],x[1]),mid=x=>(x[0]+x[1])/2;
 function active(lo,hi,den){
  for(let j=1;j<records.length;j++)if(lo>=records[j].first*den&&hi<=records[j-1].last*den){
   const k=records[j-1].last-records[j].first;return[j-1,j,[Q(lo-records[j].first*den,k*den)[0],Q(hi-records[j].first*den,k*den)[1]]];}
  const j=records.findIndex((v,i)=>lo>=(i?records[i-1].last:0)*den&&hi<=(i+1<records.length?records[i+1].first:24)*den);
  if(j<0)throw Error('split at a profile knot');return[j,j,zero];
 }
 function polygon(lo,hi,den){
  const [j,k,t]=active(lo,hi,den),points=[],m=I(mid(t)),dt=sub(t,m);let err=0;
  const center=(p,q)=>{const v=p.map((x,i)=>j===k?x:add(x,mul(m,sub(q[i],x))));
   const z=v.map(x=>Math.round(S*mid(x)));points.push(z);const dif=v.map((u,i)=>sub(u,I(z[i]/S)));err=Math.max(err,norm(dif)[1]);};
  if(j===k)for(const p of vert[j])center(p,p);
  else for(const p of vert[j])for(const q of vert[k])center(p,q);
  const p=hull(points);
  for(const z of p)if(z.some(x=>Math.abs(x)>2*S))throw Error('polygon coordinates');
  // Both endpoint hulls contain the origin and lie in a disk of radius 1.3.
  // Hence a time interpolation with coefficient error u costs at most 1.3|u| in Hausdorff distance.
  for(const i of [j,k])for(const x of vert[i])if(norm(x)[1]>1.3)throw Error('support-radius budget');
  const dH=add(I(err),mul(Q(13,10),I(maxAbs(dt))));
  return {p,dH};
 }
 function planar(p,x){
  // All dot products and signs below are exact integers.
  if(x.some(v=>!Number.isSafeInteger(v)||Math.abs(v)>16*S))throw Error('query coordinate');
  let positive=false,bestLo=Infinity,bestHi=Infinity;
  for(let i=0,j=p.length-1;i<p.length;j=i++){
   const ex=p[i][0]-p[j][0],ey=p[i][1]-p[j][1],vx=x[0]-p[j][0],vy=x[1]-p[j][1],
    n=ex*ex+ey*ey,t=vx*ex+vy*ey,d=ex*vy-ey*vx;
   if(!Number.isSafeInteger(d)||!Number.isSafeInteger(t)||!Number.isSafeInteger(n)||n<=0)throw Error('integer geometry');
   if(d<0)positive=true;const dx=t>=n?vx-ex:vx,dy=t>=n?vy-ey:vy,corner=dx*dx+dy*dy;
   if(!Number.isSafeInteger(corner))throw Error('integer corner');
   const v=t<=0||t>=n?root(I(corner)):div(I(Math.abs(d)),root(I(n)));
   bestLo=Math.min(bestLo,v[0]);bestHi=Math.min(bestHi,v[1]);
  }
  return scale(positive?[bestLo,bestHi]:[-bestHi,-bestLo],1/S);
 }
 function run(lo,hi,den,initial=false,wide=true,bare=false,selection=null,effort=1){
  const wanted=(i,side)=>!selection||selection.has(2*i+side);
  const c=j=>Q(-245*24*den+1802*j,24000*den),t=relativeTongueTable(b,cfg,c(lo)[0],c(hi)[1],F,subdivision,88,192),{p,dH}=polygon(lo,hi,den);
  const N=t.anchor.N,T=t.anchor.T,np=t.anchor.Np,V=unit(T.map((x,i)=>sub(x,mul(Rold,np[i])))),U=cross(V,N),
   E=V.map((x,i)=>add(mul(cs,x),mul(sn,U[i]))),e=U.map((x,i)=>sub(mul(cs,x),mul(sn,V[i]))),center=t.anchor.v[0].map((x,i)=>sub(x,mul(a,N[i])));
  const coords=v=>{const d=v.map((x,i)=>sub(x,center[i]));return [dot(e,d),dot(N,d),dot(E,d)];};
  const indices=active(lo,hi,den);
  function topFlat(x,j){const pp=vert[indices[j]].filter((p,k)=>parts[indices[j]][k][1]===0);
   return x<0?Math.max(...pp.map(v=>-v[0][1])):Math.max(...pp.map(v=>v[0][0]));}
  const move=indices[2];
  const flat=[-1,1].map(sign=>add(I(topFlat(sign,0)),mul(move,sub(I(topFlat(sign,1)),I(topFlat(sign,0)))))[0]);
  const sharper=new Map();
  function accurateCenters(orientation,quarter){
   const w0=88*F/192,dx=scale(t.dt,orientation/quarter),anchor=t.anchor,af=localTongueFrame(base,cfg,t.H,scale(t.dt,w0)),limit=Q(100,92);
   let U=zero,Z=zero;
   let last=Math.min(F/2,Math.ceil(F*.20))-1;
   while(last>=0){const i=(w0+(orientation>0?last:-1-last)+F)%F;if(wanted(i,0)||wanted(i,1))break;last--;}
   for(let k=0;k<=last;k++){
    const i=(w0+(orientation>0?k:-1-k)+F)%F;
    const edges=[scale(t.dt,i)[0],scale(t.dt,i+1)[1]],whole=base.analytic.evaluate(edges),rk=root(whole.K),gap=sub(sq(whole.j),t.H.h2);
    const gammaBound=add(div(I(maxAbs(whole.Kp)),scale(rk,2)),mul(whole.K,limit));
    const azimuthBound=mul(I(maxAbs(t.H.h)),add(div(gammaBound,gap),div(mul(scale(whole.j,2),mul(I(maxAbs(whole.jp)),rk)),sq(gap))));
    for(let q=0;q<quarter;q++){
     const j=orientation>0?q:quarter-1-q,w=scale(t.dt,i+(j+.5)/quarter),f=localTongueFrame(base,cfg,t.H,w);
     const gamma=add(f.zp,mul(t.H.h,f.up));
     const du=scale(mul(sq(dx),azimuthBound),.25)[1],dz=scale(mul(sq(dx),gammaBound),.25)[1];
     U=add(U,add(mul(dx,f.up),[-du,du]));Z=add(Z,add(mul(dx,gamma),[-dz,dz]));
     if(q+1===quarter/2&&(wanted(i,0)||wanted(i,1))){
      const mid=localTongueFrame(base,cfg,t.H,scale(t.dt,i+.5)),dl=sub(mid.L,af.L),phi=mul(t.H.om,add(U,dl)),co=trig(phi,true),si=trig(phi,false),
       rad=add(sub(mid.r,af.r),scale(mul(mid.r,sq(trig(scale(phi,.5),false))),-2)),
       dp=[rad,mul(mid.r,si),add(Z,mul(t.H.h,dl))],
       n=[sub(mul(co,mid.n[0]),mul(si,mid.n[1])),add(mul(si,mid.n[0]),mul(co,mid.n[1])),mid.n[2]],
       dn=n.map((v,j)=>sub(v,N[j])),nz=scale(dn.map(sq).reduce(add),-.5);
      sharper.set(i,[0,1].map(side=>{const lam=scale(R,side?1:-1),v=dp.map((x,j)=>add(x,mul(lam,dn[j])));
       return[dot(e,v),add(add(a,lam),add(dot(N,dp),mul(lam,nz))),dot(E,v)];}));
     }
    }
   }
  }
  if(bare&&!initial&&effort>0)for(const side of [-1,1])accurateCenters(side,4);
  const nprime=new Map();
  function derivativeNormal(i){
   if(!nprime.has(i)){const f=t.world[i],wi=[scale(t.dt,i)[0],scale(t.dt,i+1)[1]],dj=effort>0&&deflatedCenterJet(base,wi,t.H,f.phase,1);
    const m=dj?f.Np.map((x,j)=>[Math.max(x[0],dj.firstNormal[j][0]),Math.min(x[1],dj.firstNormal[j][1])]):f.Np;
    if(m.some(a=>a[0]>a[1]))throw Error('disjoint center derivative');nprime.set(i,m);}
   return nprime.get(i);
  }
  const near=new Map(),normals=new Map(),observe={near:0,far:0,stationary:0};
  function advance(sign,side){
   const j=88*F/192,lambda=scale(R,sign),b0=add(a,lambda);
   const slices=[]; let sumE=zero,sumX=zero,sumM=[zero,zero,zero],sumY=zero;
   let last=Math.ceil(F*.09)-1;
   while(last>=0&&!wanted((j+(side>0?last:-1-last)+F)%F,Number(sign>0)))last--;
   for(let k=0;k<=last;k++){
    const i=(j+(side>0?k:-1-k)+F)%F,f=t.world[i];
    const m=derivativeNormal(i),v=f.T.map((x,k)=>add(x,mul(lambda,m[k]))),mstep=sumM.map((x,k)=>mul(t.dt,m[k])),qstep=mul(t.dt,dot(v,E)),xstep=mul(t.dt,dot(v,e));
    slices.push({T:f.T,M:m});const K=dot(v,m),err=dot(v,sumM);
    // Parameter s is the unsigned latitude distance; q' and N' both pick up side.
    // The normal displacement -double integral has the same sign for either orientation.
    const derivative=add(err,mul(mul(t.dt,[0,1]),K));
    const minWidth=scale(t.dt,k),maxWidth=scale(t.dt,k+1),u=[minWidth[0],maxWidth[1]],u2=sq(u);
    if(k===0&&wanted(i,Number(sign>0))){
     const x=scale(mul([0,t.dt[1]],dot(e,v)),side),yb=add(b0,scale(mul(sq([0,t.dt[1]]),K),-.5));
     const dm=dot(f.T,m),c=sub(sub(sub(f.T.map(sq).reduce(add),mul(sq(R),m.map(sq).reduce(add))),sq(dot(e,v))),mul(R,sub(I(dm[1]),I(dm[0]))));
     if(c[0]>0&&((sign>0&&yb[0]>sub(a,R)[1])||(sign<0&&yb[0]>0&&x[0]>=-flat[0]&&x[1]<=flat[1])))near.set(i+':'+(sign>0?1:0),c[0]);
    }
    if(k>=1&&wanted(i,Number(sign>0))){
     // Numerators divided by u are stabilised by intersecting the current last partial step with [0,dt].
     const frac=mul(t.dt,[0,1]),Eav=div(add(sumE,mul(frac,dot(v,E))),u),Xav=scale(div(add(sumX,mul(frac,dot(v,e))),u),side),
      Y=scale(div(add(sumY,mul(frac,derivative)),u2),-1);
     const Ypos=add(b0,mul(u2,Y)),XX=mul(u,Xav);normals.set(i+':'+(sign>0?1:0),[XX,Ypos,scale(mul(u,Eav),side)]);let gap=-Infinity;
     if(sign>0 && Ypos[0]>sub(a,R)[1]){gap=add(add(sq(Eav),mul(scale(R,4),Y)),mul(u2,sq(Y)))[0];}
     if(sign<0){
      const dx=Math.max(0,sub(I(Xav[1]),div(I(flat[1]),u))[1],sub(I(-Xav[0]),div(I(flat[0]),u))[1]);
      const excess=add(add(mul(scale(b0,2),Y),mul(u2,sq(Y))),sq(I(dx)));
      const plane=norm([I(Math.max(0,-flat[0]-XX[0],XX[1]-flat[1])+1e-12),Ypos]);
      const den=[add(b0,I(Math.max(0,Ypos[0])))[0],add(b0,plane)[1]];
      if(plane[1]<add(a,R)[0]&&den[0]>0)
       gap=sub(sq(Eav),mul(scale(R,4),div(excess,den)))[0];
     }
     if(Ypos[0]>=0&&XX[0]>=-flat[0]&&XX[1]<=flat[1]){
       gap=Math.max(gap,add(add(sq(Eav),mul(scale(R,4*sign),Y)),mul(u2,sq(Y)))[0]);}
     if((sign>0&&Ypos[0]>sub(a,R)[1])||(sign<0&&Ypos[0]>0&&XX[0]>=-flat[0]&&XX[1]<=flat[1])){
      const n=12,ww=Q(1,n),subsp=[];
      const hull=(a,b)=>a.map((x,j)=>[Math.min(x[0],b[j][0]),Math.max(x[1],b[j][1])]);
      for(let n0=0;n0<n;n0++){
       const l=Math.floor(k*n0/n),u=Math.min(k,Math.floor((k+1)*(n0+1)/n));
       let T=slices[l].T,M=slices[l].M;for(let j=l+1;j<=u;j++){T=hull(T,slices[j].T);M=hull(M,slices[j].M);}subsp.push({T,M});
      }
      const avg=k=>subsp.reduce((v,x)=>v.map((t,j)=>add(t,mul(ww,x[k][j]))),[zero,zero,zero]);
      const av=avg('T'),am=avg('M'),w=av.map((x,j)=>add(x,mul(lambda,am[j])));
      const A=sub(av.map(sq).reduce(add),mul(sq(R),am.map(sq).reduce(add)));
      let error=zero;
      for(let j=0;j<n;j++){
       const x=subsp[j],mm=dot(x.T,x.M);error=add(error,scale(sub(I(mm[1]),I(mm[0])),.5));
       for(let k=j+1;k<n;k++){const y=subsp[k],d=sub(dot(x.T,y.M),dot(y.T,x.M));error=add(error,I(Math.max(Math.abs(d[0]),Math.abs(d[1]))));}
      }
      gap=Math.max(gap,sub(sub(A,sq(dot(e,w))),mul(scale(R,2),mul(error,sq(ww))))[0]);
     }
     if(gap>0)near.set(i+':'+(sign>0?1:0),gap);
    }
    sumY=add(sumY,add(mul(t.dt,err),mul(scale(sq(t.dt),.5),K)));
    sumE=add(sumE,qstep);sumX=add(sumX,xstep);sumM=sumM.map((v,k)=>add(v,mstep[k]));
   }
  }
  if(bare&&!initial&&effort>0)for(const sign of [-1,1])for(const side of [-1,1])advance(sign,side);
  function support(n){
    const [a,b,t]=indices;
    function val(i){let hi=-Infinity;for(const v of vert[i])hi=Math.max(hi,dot(v,n)[1]);return I(hi);}
    const aa=val(a);return a===b?aa:add(aa,mul(t,sub(val(b),aa)));
  }
  function distanceWitness(q,poly,l){
   const x=q.slice(0,2).map(mid),qg=x.map(t=>t*S);let d=Infinity,ref=null;
   for(let j=0,i=poly.length-1;j<poly.length;i=j++){
    const p=poly[i],v=poly[j],dx=v[0]-p[0],dy=v[1]-p[1],b=Math.max(0,Math.min(1,((qg[0]-p[0])*dx+(qg[1]-p[1])*dy)/(dx*dx+dy*dy))),
     nx=qg[0]-p[0]-b*dx,ny=qg[1]-p[1]-b*dy;
    if(nx*nx+ny*ny<d){d=nx*nx+ny*ny;ref=[nx,ny];}
   }
   const vectors=[[0,1],ref];let lower=-Infinity;
   for(const v of vectors){if(!v||Math.hypot(...v)<1e-7)continue;
    const n=unit(v.map(x=>I(x))),s=sub(sub(dot(q.slice(0,2),n),support(n)),l);
    if(s[0]>0)lower=Math.max(lower,norm([s,q[2]])[0]);
   }
   return lower;
  }
  const bins=[];
  if(bare&&effort>0)for(let j=0;j<96;j++){
   const a=mul(pi,[Q(j,48)[0],Q(j+1,48)[1]]),n=[trig(a,true),trig(a,false)];
   const av=n.map(mid);let ix=p[0],best=-Infinity;for(const v of p){const x=v[0]*av[0]+v[1]*av[1];if(x>best){best=x;ix=v;}}
   bins.push({n,k:ix.map(v=>I(v/S))});
  }
  const intersect=(x,y)=>x.map((v,i)=>{const a=[Math.max(v[0],y[i][0]),Math.min(v[1],y[i][1])];if(a[0]>a[1])throw Error('empty projection intersection');return a;});
  const bad=[],least=[Infinity,Infinity];let visited=0,diameter=0;
  function look(i,side,s,range){
   if(!initial&&!range&&(i===88*F/192||i===88*F/192-1)&&t.dt[1]<1/256){visited++;observe.near++;return;}
   if(!initial&&!range&&near.has(i+':'+side)){visited++;observe.near++;return;}
   const f=t.world[i],d=side?1:-1,dr=mul(I(d),sub(R,Rold)),pos=f.v[side?1:2].map((v,k)=>add(v,mul(dr,f.N[k])));
   let dst=pos,derivative=null,centerPos=null;if(effort>=0&&!range&&!initial){
    const m=derivativeNormal(i),
     v=f.T.map((a,k)=>add(a,mul(scale(R,d),m[k]))),fm=t.midpoints[i];
    derivative=[dot(e,v),dot(N,v),dot(E,v)];centerPos=fm.v[side?1:2].map((x,k)=>add(x,mul(dr,fm.N[k])));
   }if(range){const angle=mul(t.H.om,range),co=trig(angle,true),si=trig(angle,false);
    dst=[sub(mul(co,pos[0]),mul(si,pos[1])),add(mul(si,pos[0]),mul(co,pos[1])),add(pos[2],mul(t.H.h,range))];}
   let q=coords(dst);const normalBounds=!range&&normals.get(i+':'+side);if(normalBounds)q=intersect(q,normalBounds);if(derivative){const alt=sharper.get(i),midQ=alt?intersect(coords(centerPos),alt[side]):coords(centerPos);q=intersect(q,midQ.map((x,k)=>add(x,mul(mul(t.dt,[-.5,.5]),derivative[k]))));}if(initial){
    for(const v of p){const l=norm([sub(q[0],I(v[0]/S)),sub(q[1],I(v[1]/S))]);
     diameter=Math.max(diameter,norm([add(add(l,dH),sub(a,R)),q[2]])[1]);}
   }else{
    const cc=q.slice(0,2).map(x=>Math.round(mid(x)*S)),err=add(dH,norm(q.slice(0,2).map((x,j)=>sub(x,I(cc[j]/S)))));
    const dm=planar(p,cc),sd=add(dm,[-err[1],err[1]]),rad=add(a,scale(R,-d)),low=norm([sub(sd,rad),q[2]])[0];
    const lower=(effort>=0&&!range&&side&&low<=2*R[1])?Math.max(low,distanceWitness(q,p,rad)):low;least[side]=Math.min(least[side],lower);
    if(lower<=2*R[1]){
     let stationary=true;
     if(derivative&&bins.length){stationary=false;
      for(const {n,k} of bins){
       const ub=add(dH,dot(n,q.slice(0,2).map((v,j)=>sub(v,k[j]))));
       if(ub[1]<sd[0])continue;
       const slope=add(mul(q[2],derivative[2]),mul(sub(sd,rad),dot(n,derivative.slice(0,2))));
       if(slope[0]<=0&&slope[1]>=0){stationary=true;break;}
      }
     }
     if(stationary)bad.push([i,side,s,low]);else observe.stationary++;
    } else observe.far++;
   }
   visited++;
  }
  if(wide)for(let k=0;k<spans;k++){const range=mul(Q(805,1000),[Q(k,spans)[0],Q(k+1,spans)[1]]);
   for(let i=311*F/384;i<348*F/384;i++)for(let side=0;side<=(initial?0:1);side++)look(i,side,k,range);}
  if(bare)for(let i=0;i<F;i++)for(let side=0;side<=(initial?0:1);side++)if(wanted(i,side))look(i,side,-1,null);
  return{lo,hi,den,initial,visited,minimum:least,diameter,bad:bad.length,example:bad,observe};
 }
 return{run};
}
function cover(group,check=checker()){
 const s={checked:0,poses:0,leaves:0,depth:0,minimum:[Infinity,Infinity]}; 
 function visit(lo,hi,den,level){s.poses++;let r;
  try{r=check.run(lo,hi,den);}catch(e){if(!/division by zero|no interval unit/.test(e.message))throw e;}
  if(r&&!r.bad){s.leaves++;s.depth=Math.max(s.depth,level);s.checked+=r.visited;
   for(const j of [0,1])s.minimum[j]=Math.min(s.minimum[j],r.minimum[j]);return;}
  if(level>=14)throw Error('unclosed sweeping material '+JSON.stringify(r));
  visit(2*lo,lo+hi,2*den,level+1);visit(lo+hi,2*hi,2*den,level+1);
 }
 visit(group,group+1,1,0);return {group,...s};
}
function endpoint(which){
 const initial=which==='initial';if(!initial&&which!=='terminal')throw Error('choose an endpoint window');
 const F=initial?6144:12288,den=initial?32:8192,lo=initial?0:24*den-1,hi=initial?1:24*den;
 const result=checker(F,8).run(lo,hi,den,false,false,true);
 if(result.bad)throw Error('unclosed endpoint window '+JSON.stringify(result.example.slice(0,6)));
 return {which,F,lo,hi,den,checked:result.visited,classified:result.observe};
}
if(require.main===module&&['initial','terminal'].includes(process.argv[2])){
 console.log(JSON.stringify(endpoint(process.argv[2])));
}else if(require.main===module){const check=checker(),group=Number(process.argv[2]);
 if(!Number.isInteger(group)||group<0||group>=24)throw Error('clock group required');
 console.log(JSON.stringify({group,wide:cover(group,check),initial:group===0?check.run(0,0,1,true,true,true):null}));
}
module.exports={checker,cover,endpoint};
