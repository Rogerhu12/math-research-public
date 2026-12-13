'use strict';
const {records,hull}=require('./r940_six_explicit_equal_perimeter_convex_profiles_for_the_second_closed_meridian_on_the_three_pole_handle.js');
const {certifiedBase}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {localTongueFrame}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
const {tree}=require('./r940_turn_the_actual_circular_throat_outward_through_negative_curvature_to_two_flat_material_wings.js');
const {prepare:makeRibbon}=require('./r940_join_the_positive_elbow_to_a_relocated_pole_by_a_normal_ribbon_on_a_half_ellipse.js');
const {prepare:makeHemisphere}=require('./r940_close_every_meridian_angle_of_the_stationary_return_into_a_complete_unit_geodesic_circle_and_hemisphere.js');
const {spec}=require('./r940_certify_the_original_north_pole_its_meridian_and_the_relocated_pole_on_the_connected_return_ribbon.js');

function certifyPair(A,B,upper,cut,allowUpwardMotion=false){
 let val=upper?0:Infinity,visits=0,pending=0,example=null;const cut2=cut*cut;
 function quantity(a,b){let d=0;for(let i=0;i<3;i++){let t;
  if(upper)t=Math.max(Math.abs(a[i]-b[i+3]),Math.abs(a[i+3]-b[i]));
  else t=allowUpwardMotion&&i===2?Math.max(0,b[i]-a[i+3]):Math.max(0,b[i]-a[i+3],a[i]-b[i+3]);
  d+=t*t;}return d;}
 function positive(d){return upper?d<cut2:d>cut2;}
 function keep(d){val=upper?Math.max(val,d):Math.min(val,d);}
 function go(a,b){if(pending)return;visits++;const d=quantity(a.b,b.b);if(positive(d)){keep(d);return;}
  if(a.rows&&b.rows){for(let x of a.rows)for(let y of b.rows){const z=quantity(x,y);keep(z);if(!positive(z)){pending++;if(example===null)example=[Math.sqrt(z)*1e-6,x[6],y[6]];return;}}return;}
  if(!a.rows&&(b.rows||a.size>=b.size)){go(a.left,b);go(a.right,b);}else{go(a,b.left);go(a,b.right);}
 }
 go(A,B);return {visits,pending,bound:Math.sqrt(val)*1e-6,example};
}


function polarOutletGeometry(g,interval,roundedBox=false,expanded=false){
 const {I,Q,pi,scale,add,sub,mul,div,root,sq,trig}=g;
 const {records,hull}=require('./r940_six_explicit_equal_perimeter_convex_profiles_for_the_second_closed_meridian_on_the_three_pole_handle.js');
 const vertexIndex=[0,0,0,2,4,8],width=Q(82,100),a=Q(9,10),R=Q(87,100),s0=Q(5295,1000),s1=Q(5345,1000);
 const data=records.map((r,j)=>{
  const p=hull(r.vertices),length=(u,v)=>root(I((v[0]-u[0])**2+(v[1]-u[1])**2));
  const per=p.reduce((s,u,k)=>add(s,length(u,p[(k+1)%p.length])),I(0));
  const f=div(sub(Q(855,100),mul(pi,Q(18,10))),per);
  let i=p.indexOf(p.filter(z=>z[1]===0).sort((a,b)=>b[0]-a[0])[0]),d=I(p[i][0]);
  while(i!==vertexIndex[j]){const prev=(i+p.length-1)%p.length;d=add(d,length(p[i],p[prev]));i=prev;}
  const prefix=mul(f,d);
  for(let k=0;k<96;k++){
   const sAt=m=>add(s0,mul(sub(s1,s0),Q(m,96)));
   const theta=[div(sub(sAt(k),prefix),a)[0],div(sub(sAt(k+1),prefix),a)[1]];
   const nx=trig(theta,false),ny=trig(theta,true);
   for(let j=0;j<p.length;j++)if(j!==i){
    const support=add(scale(nx,p[i][0]-p[j][0]),scale(ny,p[i][1]-p[j][1]));
    if(support[0]<=0)throw Error('fourth-pole vertex is not exposed on the material interval');
   }
  }
  return {vertex:p[i].map(x=>scale(f,x)),prefix};
 });
 const blend=(x,y,t)=>add(x,mul(t,sub(y,x)));
 return function boxes(lo,hi,den,initial=false){
  const [j,k,t]=interval(lo,hi,den),v=data[j].vertex.map((x,i)=>blend(x,data[k].vertex[i],t)),b=blend(data[j].prefix,data[k].prefix,t);
  const tlo=div(sub(s0,b),a),thi=div(sub(s1,b),a),rows=[[],[]];
  const cut=(x,y,n,q)=>add(x,div(scale(sub(y,x),q),I(n)));
  function rays(theta,lat,side,tag,z0){
   const rad=add(a,scale(R,side?1:-1)),hor=mul(rad,trig(lat,true));
   const out=[add(v[0],mul(hor,trig(theta,false))),add(v[1],mul(hor,trig(theta,true))),add(z0,mul(rad,trig(lat,false)))];
   rows[side].push(roundedBox?roundedBox(out,tag):out);
  }
  for(const d of initial?[0]:[0,1]){
   for(let ti=0;ti<6;ti++){
    const theta=[cut(tlo,thi,6,ti)[0],cut(tlo,thi,6,ti+1)[1]];
    for(let k=0;k<11;k++){
     const z=[Q(60+2*k,100)[0],Q(62+2*k,100)[1]];
     rays(theta,I(0),d,['stem',ti,k],z);
    }
    for(let k=0;k<90;k++){
     const be=[mul(pi,Q(k,180))[0],mul(pi,Q(k+1,180))[1]];
     rays(theta,be,d,['wedge',ti,k],width);
    }
   }

   if(expanded){
    const middle=div(sub(Q(532,100),b),a);
    const bands=[[5,10,5],[10,20,10],[20,30,20],[30,35,30],[35,45,35],[45,60,42],[60,90,50]];
    for(const [start,end,half] of bands){
     const n=Math.ceil(2*half/(expanded===2?.50:2));
     for(let j=0;j<n;j++){
      const l=mul(pi,Q(-half*n+2*half*j,180*n)),r=mul(pi,Q(-half*n+2*half*(j+1),180*n));
      const theta=[add(middle,l)[0],add(middle,r)[1]];
      const subdivisions=expanded===2?2:1;
      for(let k=start*subdivisions;k<end*subdivisions;k++){
       const lat=[mul(pi,Q(k,180*subdivisions))[0],mul(pi,Q(k+1,180*subdivisions))[1]];
       rays(theta,lat,d,['expanded',k,j],width);
      }
     }
    }
   }
   const cb=trig(mul(pi,Q(179,360)),true),rb=mul(add(a,scale(R,d?1:-1)),[0,cb[1]]);
   const z=add(width,mul(add(a,scale(R,d?1:-1)),[trig(mul(pi,Q(179,360)),false)[0],1]));
   const polar=[add(v[0],[-rb[1],rb[1]]),add(v[1],[-rb[1],rb[1]]),z];
   rows[d].push(roundedBox?roundedBox(polar,['pole']):polar);
  }
  return rows;
 };
}

function checker(angles=256,oldDegrees=1,panelSpecification=null) {
 const [startAngle,endAngle,widthMilli]=panelSpecification??[70,220,600];
 if(!(0<startAngle&&startAngle<endAngle&&endAngle<360&&Number.isSafeInteger(widthMilli)&&widthMilli>=0))throw Error("invalid panel range");
 const {base,cfg}=certifiedBase(),g=base.g;
 const {I,Q,one,zero,pi,add,sub,mul,div,scale,sq,root,trig}=g;
 const R=Q(87,100),a=Q(9,10),sine=trig(div(pi,I(60)),false),cosine=trig(div(pi,I(60)),true);
 const dot=(x,y)=>x.map((v,i)=>mul(v,y[i])).reduce(add),norm=x=>root(x.map(sq).reduce(add));
 const vsub=(x,y)=>x.map((v,i)=>sub(v,y[i])),unit=x=>x.map(v=>div(v,norm(x)));
 const cross=(x,y)=>x.map((_,j)=>sub(mul(x[(j+1)%3],y[(j+2)%3]),mul(x[(j+2)%3],y[(j+1)%3])));
 function integerBox(x,tag){
  const out=[...x.map(s=>Math.floor(1e6*s[0])-1),...x.map(s=>Math.ceil(1e6*s[1])+1),tag];
  if(out.slice(0,6).some(v=>!Number.isSafeInteger(v)||Math.abs(v)>23e6))throw Error('integer coordinate range');return out;
 }
 const nc=records.map(r=>hull(r.vertices));const factors=nc.map(v=>{
  const p=v.map((x,i)=>{const q=v[(i+1)%v.length],s=(x[0]-q[0])**2+(x[1]-q[1])**2;if(!Number.isSafeInteger(s))throw Error('nonintegral squared edge');return root(I(s));}).reduce(add);
  return div(sub(Q(855,100),mul(pi,Q(18,10))),p);
 });
 const cells=[];
 for(let j=0;j<angles;j++){const t=mul(pi,[Q(2*j,angles)[0],Q(2*j+2,angles)[1]]),sn=trig(t,false),cs=trig(t,true),heads=[];
  const mid=mul(pi,Q(2*j+1,angles)),ms=trig(mid,false),mc=trig(mid,true),delta=mul(pi,[-Q(1,angles)[1],Q(1,angles)[1]]);
  for(let i=0;i<nc.length;i++){const verts=nc[i];
   const possible=verts.filter((p,k)=>{
    const tests=panelSpecification?verts:[verts[(k+1)%verts.length],verts[(k+verts.length-1)%verts.length]];
    return tests.every(q=>add(scale(sn,p[0]-q[0]),scale(cs,p[1]-q[1]))[1]>=0);
   });
   if(!possible.length)throw Error('empty exposed set');
   const coords=possible.map(p=>[sub(scale(mc,p[0]),scale(ms,p[1])),add(scale(ms,p[0]),scale(mc,p[1]))]);
   heads.push([0,1].map(k=>mul(factors[i],[Math.min(...coords.map(p=>p[k][0])),Math.max(...coords.map(p=>p[k][1]))])));
  }cells.push({sn:trig(delta,false),cs:trig(delta,true),ms,mc,heads});
 }
 const polar=makeRibbon(g,spec),old=polar.rigid(oldDegrees,true),hem=makeHemisphere(g);
 for(let x=84;x<226;x+=oldDegrees)for(let y=0;y<90;y+=oldDegrees){
  const t=mul(pi,[Q(x,180)[0],Q(Math.min(226,x+oldDegrees),180)[1]]),z=mul(pi,[Q(y,180)[0],Q(Math.min(90,y+oldDegrees),180)[1]]);
  const n=[scale(mul(trig(t,false),trig(z,true)),-1),mul(trig(t,true),trig(z,true)),trig(z,false)];
  for(const side of [0,1]){const rad=add(one,scale(R,side?1:-1));old[side].push(integerBox(n.map((v,k)=>add(I(k===1?0:2),mul(rad,v))),['north',x,y]));}
 }
 const fixed=old.map((v,i)=>tree(v.filter(x=>x[6][0]!=='waist').concat(polar.ribbonCenters[i])));
 const omegaCache=new Map();
 function tighten(f,H,w){
  const j=base.analytic.evaluate(w),A=sq(j.j),gap=sub(A,H.h2),groot=root(gap),d=div(j.jp,root(j.K));
  const dw=div(sub(j.jpp,div(mul(j.jp,j.Kp),scale(j.K,2))),root(j.K));
  const tm=I((H.h2[0]+H.h2[1])/2),mid=base.analytic.extrema(root(tm)),Dh=sub(one,div(mul(A,sq(d)),mul(sq(mid.omega),sub(A,tm))));
  const peakA=sq(base.analytic.evaluate(H.peak).j);
  const slope=mul(div(mul(A,sq(d)),mul(sq(H.om),gap)),sub(div(one,sub(peakA,H.h2)),div(one,gap)));
  const D=add(Dh,mul(slope,sub(H.h2,tm)));
  const sign=trig(scale(sub(w,H.peak),.5),false);if(D[0]<=0||sign[0]*sign[1]<=0)return f;
  const nr=scale(root(D),sign[0]>0?1:-1),nf=div(mul(H.h,d),mul(H.om,groot)),nz=scale(div(d,H.om),-1),nzp=scale(div(dw,H.om),-1);
  const nfp=div(mul(H.h,sub(dw,div(mul(d,mul(j.j,j.jp)),gap))),mul(H.om,groot)),nrp=scale(div(add(mul(nf,nfp),mul(nz,nzp)),nr),-1),rate=div(f.T[1],f.r);
  function meet(x,y){const z=[Math.max(x[0],y[0]),Math.min(x[1],y[1])];if(z[0]>z[1])throw Error('disjoint physical frames');return z;}
  const n=[nr,nf,nz],np=[sub(nrp,mul(rate,nf)),add(nfp,mul(rate,nr)),nzp];return {...f,n:f.n.map((x,j)=>meet(x,n[j])),Np:f.Np.map((x,j)=>meet(x,np[j]))};
 }
 function timeRange(lo,hi,den){const c=(j)=>Q(-245*24*den+1802*j,24000*den),h=[c(lo)[0],c(hi)[1]];
  const ab=Math.max(0,h[0],-h[1]),bb=Math.max(Math.abs(h[0]),Math.abs(h[1]));function ex(t){if(!omegaCache.has(t))omegaCache.set(t,base.analytic.extrema(I(t)));return omegaCache.get(t);}
  const A=ex(ab),B=ex(bb);return{h,h2:sq(h),om:[A.omega[0],B.omega[1]],peak:[B.peak[0],A.peak[1]]};
 }
 function relative(H,steps){
  const dw=mul(pi,Q(4*(88-121),192*steps)),originW=mul(pi,Q(121,48));let U=zero,Z=zero;const absmax=x=>Math.max(-x[0],x[1]),cap=Q(100,92);
  for(let i=0;i<steps;i++){
   const w=[add(originW,scale(dw,i+1))[0],add(originW,scale(dw,i))[1]],mid=add(originW,scale(dw,i+.5)),f=localTongueFrame(base,cfg,H,mid),wide=base.analytic.evaluate(w),rk=root(wide.K),gap=sub(sq(wide.j),H.h2);
   const B=add(div(I(absmax(wide.Kp)),scale(rk,2)),mul(wide.K,cap)),Up=mul(I(absmax(H.h)),add(div(B,gap),div(mul(scale(wide.j,2),mul(I(absmax(wide.jp)),rk)),sq(gap))));
   const zPrime=add(f.zp,mul(H.h,f.up)),errZ=scale(mul(sq(dw),B),.25)[1],errU=scale(mul(sq(dw),Up),.25)[1];
   U=add(U,add(mul(dw,f.up),[-errU,errU]));Z=add(Z,add(mul(dw,zPrime),[-errZ,errZ]));
  }
  const currentW=mul(pi,Q(11,6));
  const old=tighten(localTongueFrame(base,cfg,H,originW),H,originW),now=tighten(localTongueFrame(base,cfg,H,currentW),H,currentW);
  const clk=add(sub(now.L,old.L),U),ph=mul(H.om,clk),c=trig(ph,true),s=trig(ph,false),rot=v=>[sub(mul(c,v[0]),mul(s,v[1])),add(mul(s,v[0]),mul(c,v[1])),v[2]];
  const rawP=rot([now.r,zero,add(Z,mul(H.h,sub(now.L,old.L)))]),N=rot(now.n),C=rawP.map((v,k)=>sub(v,mul(a,N[k])));
  const V=rot(unit(now.T.map((v,k)=>sub(v,mul(R,now.Np[k]))))),W=cross(V,N),e=W.map((v,k)=>sub(mul(cosine,v),mul(sine,V[k])));
  const A=unit(old.T),axes=[A,old.n,cross(A,old.n)],origin=vsub([old.r,zero,zero],old.n);
  return {C:axes.map(v=>dot(v,vsub(C,origin))),e:axes.map(v=>dot(v,e)),N:axes.map(v=>dot(v,N))};
 }
 function active(lo,hi,den){
  for(let j=1;j<records.length;j++)if(lo>=records[j].first*den&&hi<=records[j-1].last*den){
   const k=records[j-1].last-records[j].first;return[j-1,j,[Q(lo-records[j].first*den,k*den)[0],Q(hi-records[j].first*den,k*den)[1]]];}
  const j=records.findIndex((v,i)=>lo>=(i?records[i-1].last:0)*den&&hi<=(i+1<records.length?records[i+1].first:24)*den);
  if(j<0)throw Error('split at a profile knot');return [j,j,zero];
 }
 function run(lo,hi,den,steps=700,initial=false,panel=false){
  const H=timeRange(lo,hi,den),pose=relative(H,steps),[ia,ib,t]=active(lo,hi,den),result=[[],[]],waist=[initial?0:Infinity,initial?0:Infinity],cap=[initial?0:Infinity,initial?0:Infinity];let count=0;
  if(!initial&&[...pose.C,...pose.e,...pose.N].some(v=>v[1]-v[0]>.16))return {pending:1};
  const axis=panel?cross(pose.N,pose.e):null;
  for(const d of initial?[0]:[0,1])for(const [index,cell] of cells.entries()){
   if(panel&&(index*360>=endAngle*angles||(index+1)*360<=startAngle*angles))continue;
   const rad=add(a,scale(R,d?1:-1)),vv=cell.heads[ia].map((v,j)=>ia===ib?v:add(mul(sub(one,t),v),mul(t,cell.heads[ib][j])));
   const xx=add(vv[0],mul(rad,cell.sn)),yy=add(vv[1],mul(rad,cell.cs));
   const split=(z,n)=>Array.from({length:n},(_,i)=>[z[0]+(z[1]-z[0])*i/n-1e-12,z[0]+(z[1]-z[0])*(i+1)/n+1e-12]);
   const e=pose.e.map((v,j)=>sub(mul(cell.mc,v),mul(cell.ms,pose.N[j]))),n=pose.N.map((v,j)=>add(mul(cell.mc,v),mul(cell.ms,pose.e[j])));
   for(const x of split(xx,Math.max(1,Math.ceil((xx[1]-xx[0])/.025))))for(const y of split(yy,Math.max(1,Math.ceil((yy[1]-yy[0])/.025)))){
    for(let k=0;k<(panel?12:1);k++){
    const z=panel?[Q(k*widthMilli,12000)[0],Q((k+1)*widthMilli,12000)[1]]:zero;
    const box=pose.C.map((v,j)=>add(add(v,add(mul(x,e[j]),mul(y,n[j]))),panel?mul(z,axis[j]):zero));
    const radial=root(add(sq(box[1]),sq(box[2]))),oldR=add(one,scale(R,initial||d?-1:1));
    const waistD=root(add(sq(box[0]),sq(initial?add(radial,oldR):sub(radial,oldR))));
    waist[d]=initial?Math.max(waist[d],waistD[1]):Math.min(waist[d],waistD[0]);
    result[d].push(integerBox(box,[ia,ib,count++]));const bound=hem.compare(box,d?1:-1,initial);
    cap[d]=initial?Math.max(cap[d],bound):Math.min(cap[d],bound);
    }
   }
  }
  if(initial&&!panel){cap[0]=0;for(const v of nc[0]){const p=pose.C.map((c,j)=>add(c,add(mul(pose.e[j],mul(factors[0],I(v[0]))),mul(pose.N[j],mul(factors[0],I(v[1]))))));cap[0]=Math.max(cap[0],hem.compare(p,-1,true,sub(a,R)));}}
  const stats=(initial?[0]:[0,1]).map(d=>certifyPair(tree(result[d]),fixed[initial?0:1-d],initial,initial?6917700:1740010,false));
  return {lo,hi,den,steps,initial,stats,cap,waist,pending:(initial?Number(waist[0]>=6.9177):Number(Math.min(...waist)<=1.74001))+stats.reduce((s,t)=>s+t.pending,0)+(initial?Number(cap[0]>=6.9177):Number(Math.min(...cap)<=1.74001)),count};
 }
 function fourthMarkerProjection(lo,hi,den,steps=160){
  const pose=relative(timeRange(lo,hi,den),steps),[first,second,weight]=active(lo,hi,den);
  const chosen=[0,0,0,2,4,8];
  function prefixLength(profile){
   const points=nc[profile];
   const topRight=points.filter(v=>v[1]===0).sort((a,b)=>b[0]-a[0])[0];
   let i=points.indexOf(topRight),length=I(topRight[0]);
   while(i!==chosen[profile]){
    const next=(i+points.length-1)%points.length;
    const dx=points[next][0]-points[i][0],dy=points[next][1]-points[i][1];
    length=add(length,root(I(dx*dx+dy*dy)));
    i=next;
   }
   return mul(factors[profile],length);
  }
  const start=prefixLength(first),prefix=add(start,mul(weight,sub(prefixLength(second),start)));
  const theta=div(sub(Q(532,100),prefix),a);
  const centerNormal=add(mul(trig(theta,false),pose.e[0]),mul(trig(theta,true),pose.N[0]));
  return {axis:cross(pose.N,pose.e)[0],centerNormal};
 }
 function firstAxisProjection(lo,hi,den,steps=400){
  const pose=relative(timeRange(lo,hi,den),steps);
  return cross(pose.N,pose.e)[0];
 }
 function diskSeparation(lo,hi,den,steps=300){
  const pose=relative(timeRange(lo,hi,den),steps),[ia,ib,t]=active(lo,hi,den);
  function support(i){let v=-Infinity;for(const p of nc[i]){const z=mul(factors[i],add(scale(pose.e[0],p[0]),scale(pose.N[0],p[1])));v=Math.max(v,z[1]);}return I(v);}
  const ha=support(ia),hb=support(ib);
  const val=add(add(pose.C[0],add(ha,mul(t,sub(hb,ha)))),mul(a,root(add(sq(pose.e[0]),sq(pose.N[0])))));
  return val[1];
 }
 function referenceFlux(group,steps=6000){
  if(group!==0&&group!==24)throw Error('one of the two constant endpoint profiles is required');
  const pose=relative(timeRange(group,group,1),steps),j=group===0?0:records.length-1;
  let shoelace=0;for(let i=0;i<nc[j].length;i++){const x=nc[j][i],y=nc[j][(i+1)%nc[j].length];
   const det=x[0]*y[1]-x[1]*y[0];shoelace+=det;if(!Number.isSafeInteger(det)||!Number.isSafeInteger(shoelace))throw Error('polygon signed area');}
  if(shoelace<=0)throw Error('polygon orientation');
  const P=Q(855,100),corePerimeter=sub(P,scale(mul(pi,a),2)),
   area=add(mul(scale(mul(factors[j],I(shoelace)),.5),factors[j]),add(mul(a,corePerimeter),mul(pi,sq(a)))),
   axis=cross(pose.N,pose.e),flux=root(sub(add(sq(pi),sq(area)),scale(mul(pi,mul(area,axis[0])),2)));let separation=Infinity;
  for(const cell of cells){const vv=cell.heads[j],xx=add(vv[0],mul(a,cell.sn)),yy=add(vv[1],mul(a,cell.cs));
   const split=z=>{const n=Math.max(1,Math.ceil((z[1]-z[0])/.006));return Array.from({length:n},(_,i)=>[z[0]+(z[1]-z[0])*i/n-1e-12,z[0]+(z[1]-z[0])*(i+1)/n+1e-12]);};
   const e=pose.e.map((v,k)=>sub(mul(cell.mc,v),mul(cell.ms,pose.N[k]))),n=pose.N.map((v,k)=>add(mul(cell.mc,v),mul(cell.ms,pose.e[k])));
   for(const x of split(xx))for(const y of split(yy)){
    const q=pose.C.map((v,k)=>add(v,add(mul(x,e[k]),mul(y,n[k]))));
    separation=Math.min(separation,root(add(sq(q[0]),sq(sub(root(add(sq(q[1]),sq(q[2]))),one))))[0]);
   }
  }
  const sn=trig(Q(99,100),false),gain=mul(scale(add(P,scale(pi,2)),2),sub(sn,scale(sq(sn),.5)));
  const sum=r=>add(scale(flux,2),mul(r,gain));
  return {group,area,axisDot:axis[0],flux,separation,gain,areaAt866:sum(Q(866,1000)),areaAt830:sum(Q(83,100))};
 }


 const fourth=polarOutletGeometry(g,active),wideFourth=polarOutletGeometry(g,active,false,true);
 function fourthLocal(lo,hi,den,initial=false,expanded=false){
  return (expanded?wideFourth:fourth)(lo,hi,den,initial).map(list=>list.map((row,i)=>integerBox(row,i)));
 }
 function fourthPolar(lo,hi,den,steps=700,initial=false,expanded=false){
  const pose=relative(timeRange(lo,hi,den),steps),axis=cross(pose.N,pose.e),local=(expanded?wideFourth:fourth)(lo,hi,den,initial);
  const cap=[initial?0:Infinity,initial?0:Infinity],waist=[...cap],boxes=[[],[]];
  for(const side of initial?[0]:[0,1]){
   for(const xyz of local[side]){
    const q=pose.C.map((w,i)=>add(w,add(mul(xyz[0],pose.e[i]),add(mul(xyz[1],pose.N[i]),mul(xyz[2],axis[i])))));
    const z=hem.compare(q,side?1:-1,initial),rad=root(add(sq(q[1]),sq(q[2]))),oldR=add(one,scale(R,initial||side?-1:1));
    const wd=root(add(sq(q[0]),sq(initial?add(rad,oldR):sub(rad,oldR))));
    cap[side]=initial?Math.max(cap[side],z):Math.min(cap[side],z);
    waist[side]=initial?Math.max(waist[side],wd[1]):Math.min(waist[side],wd[0]);
    boxes[side].push(integerBox(q,boxes[side].length));
   }
  }
  const stats=(initial?[0]:[0,1]).map(d=>certifyPair(tree(boxes[d]),fixed[initial?0:1-d],initial,initial?6917700:1740010));
  const worst=initial?Math.max(cap[0],waist[0]):Math.min(...cap,...waist);
  return {stats,waist,cap,pending:stats.some(v=>v.pending)||(initial?worst>=6.9177:worst<=1.74001)};
 }

 const sampledSupport=Array.from({length:128},(_,index)=>{
  const theta=mul(pi,Q(index,64)),n=[trig(theta,false),trig(theta,true)];
  const h=nc.map((p,j)=>Math.max(...p.map(v=>mul(factors[j],add(scale(n[0],v[0]),scale(n[1],v[1])))[1])));
  return {n,h};
 });
 const taggedWide=polarOutletGeometry(g,active,(q,tag)=>({q,tag}),2);
 function fourthSelf(lo,hi,den){
  const [a,b,t]=active(lo,hi,den),out=taggedWide(lo,hi,den,false)[1];
  const supports=sampledSupport.map(v=>({n:v.n,h:add(I(v.h[a]),mul(t,sub(I(v.h[b]),I(v.h[a]))))}));
  let bound=Infinity,checks=0;
  for(const {q,tag} of out){
   if(tag[0]!=='expanded')continue;
   const z=sub(q[2],Q(3,5));
   if(z[0]>1.74002){bound=Math.min(bound,z[0]);continue;}
   const mid=[(q[0][0]+q[0][1])/2,(q[1][0]+q[1][1])/2];let best=null,score=-Infinity;
   for(const v of supports){
    const value=mid[0]*v.n[0][0]+mid[1]*v.n[1][0]-v.h[1];
    if(value>score){score=value;best=v;}
   }
   const plane=sub(sub(add(mul(q[0],best.n[0]),mul(q[1],best.n[1])),best.h),Q(3,100));
   const dist=root(add(sq(z),sq(I(Math.max(0,plane[0])))))[0];checks++;
   bound=Math.min(bound,dist);
  }
  return {bound,checks,pending:bound<=1.74001};
 }

 function materialArcLimits(){
  const anglesAt=[startAngle,endAngle];
  return nc.map((points,i)=>anglesAt.map((angle,b)=>{
   const theta=mul(pi,Q(angle,180)),sn=trig(theta,false),cs=trig(theta,true);
   let arc=add(mul(a,theta),scale(factors[i],Math.max(...points.filter(p=>p[1]===0).map(p=>p[0]))));
   for(let j=0;j<points.length;j++){
    const p=points[j],q=points[(j+1)%points.length],dx=q[0]-p[0],dy=q[1]-p[1];
    // For a counterclockwise polygon (dy,-dx) is the exterior edge normal.
    if(dy===0&&dx<0)continue;
    const topHalf=dy>0||(dy===0&&dx>0);
    const before=add(scale(sn,-dx),scale(cs,-dy));
    let use;
    if(angle<180){if(!topHalf)continue;use=b===0?before[1]>=0:before[0]>0;}
    else{if(topHalf)use=true;else use=b===0?before[1]>=0:before[0]>0;}
    if(use)arc=add(arc,mul(factors[i],root(I(dx*dx+dy*dy))));
   }
   return arc;
  }));
 }

 function rigidArcLimits(){
  const edgeLists=nc.map((poly,j)=>poly.map((p,k)=>{
   const q=poly[(k+1)%poly.length],dx=q[0]-p[0],dy=q[1]-p[1];
   return {x:dy,y:-dx,length:mul(factors[j],root(I(dx*dx+dy*dy)))};
  }).filter(n=>!(n.x===0&&n.y>0)));
  function half(n){return n.x>0?0:1;}
  function cmp(a,b){
   if(half(a)!==half(b))return half(a)-half(b);
   const gap=a.x*b.y-a.y*b.x;
   if(!Number.isSafeInteger(gap))throw Error('direction order');
   return Math.sign(gap);
  }
  function angle(n){
   if(n.x===0)return pi;
   const approx=Math.atan2(n.x,n.y),positive=approx>0?approx:approx+2*Math.PI,den=10**7;
   const j=Math.round(positive*den/(2*Math.PI)),lo=mul(pi,Q(2*(j-2),den)),hi=mul(pi,Q(2*(j+2),den));
   const test=x=>sub(scale(trig(x,true),n.x),scale(trig(x,false),n.y));
   const align=x=>add(scale(trig(x,false),n.x),scale(trig(x,true),n.y));
   if(lo[0]<0||hi[1]>scale(pi,2)[0]||test(lo)[0]<=0||test(hi)[1]>=0||align(lo)[0]<=0||align(hi)[0]<=0)throw Error('angle enclosure');
   return [lo[0],hi[1]];
  }
  function range(j,n,theta){
   let a0=add(mul(a,theta),scale(factors[j],Math.max(...nc[j].filter(p=>p[1]===0).map(p=>p[0])))),extra=zero;
   for(const v of edgeLists[j]){const d=cmp(v,n);if(d<0)a0=add(a0,v.length);else if(d===0)extra=add(extra,v.length);}
   return [a0[0],add(a0,extra)[1]];
  }
  const gaps=[[2.45,3.28],[3.38,3.46],[5.295,5.345]].map(x=>({target:x,left:-Infinity,right:Infinity}));
  let count=0;
  for(let j=0;j+1<edgeLists.length;j++)for(const n of [...edgeLists[j],...edgeLists[j+1]]){
   const theta=angle(n),b=[range(j,n,theta),range(j+1,n,theta)],l=Math.min(b[0][0],b[1][0]),u=Math.max(b[0][1],b[1][1]);
   for(const o of gaps){
    if(u<o.target[0])o.left=Math.max(o.left,u);
    else if(l>o.target[1])o.right=Math.min(o.right,l);
    else throw Error('straight core edge in reserved arclength');
   }
   count++;
  }
  return {count,gaps};
 }

 function panelCenterBoxes(lo,hi,den,initial){
  const [ia,ib,t]=active(lo,hi,den),out=[[],[]];
  for(let j=0;j<cells.length;j++){
   if(j*360>=endAngle*angles||(j+1)*360<=startAngle*angles)continue;
   const cell=cells[j];
   const head=cell.heads[ia].map((v,i)=>ia===ib?v:add(v,mul(t,sub(cell.heads[ib][i],v))));
   for(const d of initial?[0]:[0,1]){
    const rad=add(a,scale(R,d?1:-1)),xx=add(head[0],mul(rad,cell.sn)),yy=add(head[1],mul(rad,cell.cs));
    const split=z=>{const n=Math.max(1,Math.ceil((z[1]-z[0])/.03));return Array.from({length:n},(_,i)=>[z[0]+(z[1]-z[0])*i/n-1e-12,z[0]+(z[1]-z[0])*(i+1)/n+1e-12]);};
    for(const x of split(xx))for(const y of split(yy)){
     out[d].push(integerBox([add(mul(cell.mc,x),mul(cell.ms,y)),sub(mul(cell.mc,y),mul(cell.ms,x)),[0,Q(widthMilli,1000)[1]]],[j,d]));
    }
   }
  }
  return out;
 }

 return {run,fourthMarkerProjection,firstAxisProjection,diskSeparation,referenceFlux,materialArcLimits,panelCenterBoxes,rigidArcLimits,fourthLocal,fourthPolar,fourthSelf};
}

function coverGroup(group,maxDepth=12,steps=900,check=checker()){
 if(!Number.isInteger(group)||group<0||group>=24)throw Error('group is an integer from 0 through 23');
 const leaves=[],stats={visited:0,leafCount:0,maxDepth:0,compared:0,worstRigid:[Infinity,Infinity],worstCap:[Infinity,Infinity]};
 function visit(lo,hi,den,depth){
  stats.visited++;
  let q;
  try{q=check.run(lo,hi,den,steps);}
  catch(err){if(!/division by zero|no interval unit|disjoint physical frames/.test(err.message))throw err;}
  if(q&&!q.pending){
   stats.leafCount++;stats.maxDepth=Math.max(stats.maxDepth,depth);stats.compared+=q.count;
   for(const d of [0,1]){stats.worstRigid[d]=Math.min(stats.worstRigid[d],q.stats[d].bound,q.waist[d]);
    stats.worstCap[d]=Math.min(stats.worstCap[d],q.cap[d]);}
   leaves.push([lo,hi,den]);return;
  }
  if(depth>=maxDepth)throw Error('unresolved physical cell '+JSON.stringify({lo,hi,den,stats:q?.stats,cap:q?.cap}));
  visit(2*lo,lo+hi,2*den,depth+1);visit(lo+hi,2*hi,2*den,depth+1);
 }
 visit(group,group+1,1,0);
 const initial=group===0?check.run(0,0,1,steps,true):null;
 if(initial?.pending)throw Error('initial diameter');
 return {group,stats,initial,leaves};
}
function allCompressionDisks(){
 const c=checker(64,1),rows=[];
 for(let group=0;group<24;group++){
  let visited=0,leaves=0,maxDepth=0,bound=-Infinity;
  function visit(lo,hi,den,depth){
   visited++;let value=Infinity;
   try{value=c.diskSeparation(lo,hi,den,320);}catch(e){if(!/division by zero|no interval unit|disjoint physical frames/.test(e.message))throw e;}
   if(value<-.15){leaves++;maxDepth=Math.max(maxDepth,depth);bound=Math.max(bound,value);return;}
   if(depth>12)throw Error('unresolved disk plane');
   visit(2*lo,lo+hi,2*den,depth+1);visit(lo+hi,2*hi,2*den,depth+1);
  }
  visit(group,group+1,1,0);rows.push({group,visited,leaves,maxDepth,bound});
 }
 return rows;
}
if(require.main===module){
 const input=process.argv[2],out=input==='disks'?allCompressionDisks():input==='flux'?[0,24].map(x=>checker(512,1).referenceFlux(x)):coverGroup(Number(input));
 console.log(JSON.stringify(out));
}
module.exports={checker,coverGroup,allCompressionDisks,certifyPair};
