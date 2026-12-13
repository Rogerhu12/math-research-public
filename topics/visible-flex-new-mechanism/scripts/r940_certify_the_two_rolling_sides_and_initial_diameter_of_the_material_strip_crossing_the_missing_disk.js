'use strict';
const {phaseCells,makeSharedLatitudeTable,certifiedBase}=require('./r940_check_the_complete_nonlocal_ordinary_and_opposite_rolling_balls_of_the_revised_screw_meridian.js');
const {controls}=require('./r940_keep_a_straight_exterior_channel_through_a_real_compact_inner_rolling_body_over_every_revised_screw_pitch.js');

function checkStrip(b,table,nb,keep,diameter=false,region=[321,335,620]){
 const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root,trig}=b.g;
 const {cells,midpoints,om,h,dt}=table,F=cells.length,R=Q(87,100),S=Q(region[2],1000);
 const first=region[0]*F/384,last=region[1]*F/384;
 if(!Number.isInteger(first)||!Number.isInteger(last))throw Error('invalid strip grid');
 const near=sq(Q(92,100))[0],stationaryNear=sq(mul(pi,Q(92,100)))[0],wall=sq(scale(R,2))[1],D2=sq(Q(690,100))[0];
 const absv=a=>Math.max(Math.abs(a[0]),Math.abs(a[1])),dot=(p,q)=>add(add(mul(p[0],q[0]),mul(p[1],q[1])),mul(p[2],q[2]));
 const distance=(a,b)=>{let v=0;for(let i=0;i<3;i++){let x=Math.max(0,a[i][0]-b[i][1],b[i][0]-a[i][1]);v+=x*x;}return v*(1-1e-12);};
 const upper=(a,b)=>{let v=0;for(let i=0;i<3;i++){let x=Math.max(Math.abs(a[i][0]-b[i][1]),Math.abs(b[i][0]-a[i][1]));v+=x*x;}return (v+1e-24)*(1+1e-12);};
 const excludes=x=>x[0]>0||x[1]<0;
 function transform(c,s,mid=false){
   const phase=add(c.phase,mul(om,s)),cs=trig(phase,true),sn=trig(phase,false);
   const rotate=v=>[sub(mul(v[0],cs),mul(v[1],sn)),add(mul(v[0],sn),mul(v[1],cs)),v[2]];
   const signed=[1,2].map(k=>{const p=rotate(c.centers[k]);p[2]=add(p[2],mul(h,s));return p;});
   if(mid)return signed;
   return {signed,slope:[1,2].map(k=>rotate(c.tangents[k])),along:signed.map(p=>[neg(mul(om,p[1])),mul(om,p[0]),h])};
 }
 const X=cells.map(c=>transform(c,zero)),Xm=midpoints.map(c=>transform(c,zero,true));
 const tasks=Array.from({length:nb+1},()=>[]);
 if(keep)for(const v of keep)tasks[v[2]].push(v);
 let visits=0,close=0,far=0,slopes=0,bad=[];
 for(let k=0;k<=nb;k++){
   if(keep&&!tasks[k].length)continue;
   const s=k===nb?S:[scale(S,k/nb)[0],scale(S,(k+1)/nb)[1]],sm=I((s[0]+s[1])/2),rad=absv(sub(s,sm));
   const Y=cells.slice(first,last).map(c=>transform(c,s)),Ym=midpoints.slice(first,last).map(c=>transform(c,sm,true));
   function pair(i,j,mask){
     visits++;
     const a=X[i],b=Y[j-first];let limit2=Infinity;
     if(!diameter){
       const n=Math.min(Math.abs(i-j),F-Math.abs(i-j)),dw=dt[1]*(n+1)*(1+1e-12);
       if(dw<3.5){
         let vmax=0,jmax=0,step=(j-i+F)%F<=F/2?1:-1;
         for(let x=i;;x=(x+step+F)%F){vmax=Math.max(vmax,cells[x].speed);jmax=Math.max(jmax,cells[x].j);if(x===j)break;}
         const dv=absv(add(sub(cells[j].L,cells[i].L),s));
         limit2=(jmax*jmax*dv*dv+vmax*vmax*dw*dw)*(1+1e-12);
       }
       if(limit2<near){close++;return;}
     }
     const jInterior=j!==first&&j!==last-1,kInterior=k!==nb;
     let remaining=0;
     for(let d=0;d<2;d++){
       if(!(mask&(1<<d)))continue;
       const p=diameter?1:d,q=diameter?1:1-d;
       const v=a.signed[p],w=b.signed[q];
       if(diameter?upper(v,w)<D2:distance(v,w)>wall){far++;continue;}
       // At an interior positive-distance critical pair both normals are parallel
       // to the center chord, because the signed parallel maps are immersions.
       // The original chord would be normal at each foot, impossible on a
       // shortest geodesic shorter than pi times the focal radius.
       if(!diameter&&jInterior&&kInterior&&limit2<stationaryNear&&distance(v,w)>0){slopes++;continue;}
       const delta=v.map((z,i)=>sub(z,w[i])),di=dot(delta,a.slope[p]),dj=dot(delta,b.slope[q]),ds=dot(delta,b.along[q]);
       // The old latitude is periodic. A new latitude on an edge may be fixed.
       if(excludes(di)||(jInterior&&excludes(dj))||(kInterior&&excludes(ds))){slopes++;continue;}
       const vm=Xm[i][p],wm=Ym[j-first][q];
       const correction=((absv(di)+absv(dj))*dt[1]+2*rad*absv(ds))*(1+1e-12)+1e-11;
       if(diameter?upper(vm,wm)+correction<D2:distance(vm,wm)-correction>wall){far++;continue;}
       remaining|=1<<d;
     }
     if(remaining)bad.push([i,j,k,remaining]);
   }
   if(keep){for(const v of tasks[k])pair(v[0],v[1],v[3]);}
   else{for(let j=first;j<last;j++)for(let i=0;i<F;i++)pair(i,j,diameter?1:3);}
 }
 return {visits,close,far,slopes,bad};
}

function refine(rows,Ffactor,nb){
 const ans=[];
 for(const [i,j,k,m] of rows)for(let l=0;l<Ffactor;l++)for(let z=0;z<Ffactor;z++)
   for(const K of k===nb?[2*k]:[2*k,2*k+1])ans.push([Ffactor*i+l,Ffactor*j+z,K,m]);
 return ans;
}

function stripCells(b,cfg,lo,hi,F,subdivision){
 const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
 const {I,Q,zero,add,sub,mul,sq,scale,root}=b.g,R=Q(87,100);
 const t=relativeTongueTable(b,cfg,lo,hi,F,subdivision,328,384);
 return {om:t.H.om,h:t.H.h,dt:t.dt,
   midpoints:t.midpoints.map(c=>({phase:zero,centers:c.v})),
   cells:t.world.map((c,i)=>{
     const a=scale(t.dt,i),z=scale(t.dt,i+1),g=b.analytic.evaluate([a[0],z[1]]);
     return {phase:zero,centers:c.v,tangents:[c.T,c.T.map((x,j)=>add(x,mul(R,c.Np[j]))),c.T.map((x,j)=>sub(x,mul(R,c.Np[j])))],
       L:g.L,j:g.j[1],speed:root(g.K)[1]};
   })};
}


function projectedStrip(t,g,F,nb,region=[321,335,620]){
 const {I,Q,add,sub,mul,trig}=g;
 const w0=region[0]*F/384,w1=region[1]*F/384,S=Q(region[2],1000);
 const world=[],midpoints=[];
 for(let k=0;k<nb;k++){
   const s=[mul(S,Q(k,nb))[0],mul(S,Q(k+1,nb))[1]],arg=mul(t.H.om,s),c=trig(arg,true),n=trig(arg,false),dz=mul(t.H.h,s);
   const rot=v=>[sub(mul(c,v[0]),mul(n,v[1])),add(mul(n,v[0]),mul(c,v[1])),v[2]];
   for(let i=w0;i<w1;i++){
     const a=t.world[i];
     world.push({T:rot(a.T),Np:rot(a.Np)});
     midpoints.push({v:t.midpoints[i].v.map(v=>{const u=rot(v);u[2]=add(u[2],dz);return u;})});
   }
 }
 return {world,midpoints,anchor:t.anchor,dt:t.dt};
}

function checkPoles(F=768,subdivision=16,nb=32,region=[321,335,620]){
 const {relativeTongueTable}=require('./r940_attach_a_positive_width_material_arm_with_six_terminal_rigid_motion_controls_to_the_revised_screw.js');
 const {positiveSector,negativeSector}=require('./r940_bound_one_connected_rigid_disk_outside_a_single_angular_gap_on_the_two_pole_screw_handle.js');
 const {base,cfg}=certifiedBase(),b=makeSharedLatitudeTable(base,F,subdivision),{Q}=base.g,positive=positiveSector(base),negative=negativeSector(base,true);
 const {checkTable}=require('./r940_fit_a_solid_connected_rolling_center_core_between_the_two_polar_disks_on_the_screw_motion.js');
 const box=(lo,hi,initial)=>{
   const t=relativeTongueTable(b,cfg,lo,hi,F,subdivision,121,192),strip=projectedStrip(t,base.g,F,nb,region),core=checkTable(base,strip,initial);
   return [positive.test(strip,initial),negative.test(strip,initial),{bad:core.bad,worst:core.best,worstD:Math.max(...core.best),count:strip.world.length*4}];
 };
 const first=box(...Q(-245,1000),true),rows=[];
 for(let i=1;i<controls.length;i++){
   const a=controls[i-1].h,b=controls[i].h,n=Math.ceil((b-a)/(b<1250?28:12)),least=[99,99,99];let checks=0;
   for(let j=0;j<n;j++){
     const z=box(Q(n*a+(b-a)*j,n*1000)[0],Q(n*a+(b-a)*(j+1),n*1000)[1],false);
     for(const [k,y] of z.entries()){if(y.bad)throw Error(JSON.stringify([a,b,j,k,y.problem]));least[k]=Math.min(least[k],...y.worst);checks+=y.count;}
   }
   rows.push({a,b,n,least,checks});
 }
 if(first.some(r=>r.bad))throw Error('initial diameter');
 return {initial:first.map(r=>r.worstD),rows};
}

function verifyBlocks(first=0,last=16){
 const {base,cfg}=certifiedBase(),{Q}=base.g,geom=new Map(),rows=[];
 function table(F,lo,hi){if(!geom.has(F))geom.set(F,makeSharedLatitudeTable(base,F,16));return stripCells(geom.get(F),cfg,lo,hi,F,16);}
 function cover(a,b,diameter){
   const stats={visits:0,timeBoxes:0,unresolved:0,maxF:0,near:0,separated:0,stationary:0};
   function visit(k,n,level,keep){
     const F=384*2**level,nb=8*2**level,low=Q(a*n+(b-a)*k,1000*n)[0],high=Q(a*n+(b-a)*(k+1),1000*n)[1];
     const r=checkStrip(base,table(F,low,high),nb,keep,diameter);
     stats.timeBoxes++;stats.maxF=Math.max(stats.maxF,F);stats.visits+=r.visits;stats.near+=r.close;stats.separated+=r.far;stats.stationary+=r.slopes;
     if(!r.bad.length)return;
     // Refine the pitch first when its variation still dominates the angular cells.
     const width=(b-a)/n,goal=high<.65?12:high<1.26?5:high<1.46?2:1;
     if(width>goal && ((level===0&&width>goal*3)||level>=1)){
       visit(k*2,n*2,level,r.bad);visit(k*2+1,n*2,level,r.bad);return;
     }
     if(level<3){visit(k,n,level+1,refine(r.bad,2,nb));return;}
     if((b-a)>n/4){visit(k*2,n*2,level,r.bad);visit(k*2+1,n*2,level,r.bad);return;}
     stats.unresolved+=r.bad.length;
   }
   visit(0,1,0,undefined);return stats;
 }
 const initial=first===0?cover(-245,-245,true):null;
 for(let j=first;j<Math.min(last,controls.length-1);j++){
   const a=controls[j].h,b=controls[j+1].h,n=Math.ceil((b-a)/(b<650?70:b<1260?35:b<1460?15:8)),row={a,b,n,visits:0,timeBoxes:0,maxF:0,unresolved:0};
   for(let k=0;k<n;k++){
     // Clear rational endpoints by using integer thousandths for each outer group.
     const lo=a+Math.floor((b-a)*k/n),hi=a+Math.floor((b-a)*(k+1)/n),q=cover(lo,hi,false);
     row.visits+=q.visits;row.timeBoxes+=q.timeBoxes;row.maxF=Math.max(row.maxF,q.maxF);row.unresolved+=q.unresolved;
   }
   rows.push(row);
   if(typeof notify==='function')notify(row);
 }
 return {initial,rows};
}


function fixedMarksAndArea(){
 const {testNewClouds,enclosureOfNewPhase,materialWeights}=require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');
 const {base}=certifiedBase(),{I,Q,pi,zero,add,sub,mul,div,neg,scale,root}=base.g,indices=materialWeights.flatMap(row=>row.entries.map(x=>x[0]));
 const end=[-245,1557].map((h,k)=>enclosureOfNewPhase(base,Q(h,1000),{N:k?98304:196608,F:96,latitudes:2048,width:zero,R:Q(87,100),normalSign:-1,indices,checkHull:false}));
 const marks=testNewClouds(base,end[0].points,end[1].points,materialWeights);
 let area=zero,negative=zero;const d=Q(603,1000),dw=mul(pi,Q(4,384*256));
 for(let i=0;i<12*256;i++){
   const lo=mul(pi,Q(4*(322*256+i),384*256)),hi=add(lo,dw),j=base.analytic.evaluate([lo[0],hi[1]]);
   const element=mul(dw,mul(j.j,root(j.K)));
   const k=neg(div(sub(j.jpp,div(mul(j.jp,j.Kp),scale(j.K,2))),mul(j.j,j.K)));
   if(k[1]>=0)throw Error('curvature sign');
   area=add(area,element);negative=add(negative,mul(element,neg(k)));
 }
 return {marks,area:mul(area,d),negative:mul(negative,d)};
}



const regions=[[311,314,664],[314,315,683],[315,316,701],[316,317,718],[317,318,734],[318,319,754],[319,320,772],[320,321,789],[321,348,805]];
function verifyWide(first,last,single=null){
 const {base,cfg}=certifiedBase(),{Q}=base.g,geom=new Map(),rows=[];
 function table(F,lo,hi){if(!geom.has(F))geom.set(F,makeSharedLatitudeTable(base,F,16));return stripCells(geom.get(F),cfg,lo,hi,F,16);}
 function cover(a,b,diameter){
   const row={a,b,diameter,unresolved:0,visits:0,n:0,maxF:0,examples:[]};
   function visit(k,n,level,keep){
     const lo=Q(a*n+(b-a)*k,1000*n)[0],hi=Q(a*n+(b-a)*(k+1),1000*n)[1],F=384*2**level,nb=8*2**level,t=table(F,lo,hi);
     row.n++;row.maxF=Math.max(row.maxF,F);
     const bad=regions.map((region,j)=>{if(keep&&!keep[j].length)return [];
       const q=checkStrip(base,t,nb,keep?keep[j]:undefined,diameter,region);row.visits+=q.visits;return q.bad;});
     if(bad.every(q=>q.length===0))return;
     const width=(b-a)/n,goal=hi<.65?12:hi<1.26?5:hi<1.46?2:1;
     if(width>goal&&((level===0&&width>goal*3)||level>=1)){visit(2*k,2*n,level,bad);visit(2*k+1,2*n,level,bad);return;}
     if(level<3){visit(k,n,level+1,bad.map(q=>refine(q,2,nb)));return;}
     if(b>a&&width>.25){visit(2*k,2*n,level,bad);visit(2*k+1,2*n,level,bad);return;}
     for(let j=0;j<bad.length;j++){row.unresolved+=bad[j].length;if(bad[j].length&&row.examples.length<6)row.examples.push([lo,hi,F,nb,j,bad[j][0]]);}
   }
   visit(0,1,0,null);return row;
 }
 if(single!==null)return cover(single,single,false);
 const initial=first===0?cover(-245,-245,true):null;
 for(let i=first;i<Math.min(last,controls.length-1);i++){
   const a=controls[i].h,b=controls[i+1].h,n=Math.ceil((b-a)/(b<650?70:b<1260?35:b<1460?15:8));
   let block={a,b,n:0,visits:0,unresolved:0,maxF:0,examples:[]};for(let k=0;k<n;k++){
     const q=cover(a+Math.floor((b-a)*k/n),a+Math.floor((b-a)*(k+1)/n),false);
     for(const key of ['n','visits','unresolved'])block[key]+=q[key];
     block.maxF=Math.max(block.maxF,q.maxF);block.examples.push(...q.examples.slice(0,2));
   }
   rows.push(block);if(typeof notify==='function')notify(block);
 }
 return {initial,rows};
}

module.exports={regions,checkStrip,refine,stripCells,projectedStrip,checkPoles,verifyBlocks,verifyWide,fixedMarksAndArea};


function profileArea(){
 const {base}=certifiedBase(),{Q,pi,zero,add,sub,mul,div,neg,scale,root}=base.g,n=256,knots=[[312,645],[314,660],[316,697],[318,730],[320,768],[322,800],[345,800],[347,790]];
 const dw=mul(pi,Q(4,384*n));let area=zero,negative=zero,positive=zero,minK=Infinity,maxK=-Infinity;
 for(let j=1;j<knots.length;j++){
  const [a,lo]=knots[j-1],[b,hi]=knots[j],nt=(b-a)*n,den=1000*nt;
  for(let i=0;i<nt;i++){
   const w=mul(pi,Q(4*(a*n+i),384*n)),v=base.analytic.evaluate([w[0],add(w,dw)[1]]);
   const h0=Q((lo-2)*nt+(hi-lo)*i,den),h1=Q((lo-2)*nt+(hi-lo)*(i+1),den),height=[Math.min(h0[0],h1[0]),Math.max(h0[1],h1[1])];
   const dA=mul(height,mul(dw,mul(v.j,root(v.K))));
   const K=neg(div(sub(v.jpp,div(mul(v.jp,v.Kp),scale(v.K,2))),mul(v.j,v.K)));
   area=add(area,dA);negative=add(negative,mul(dA,[Math.max(0,-K[1]),Math.max(0,-K[0])]));positive=add(positive,mul(dA,[Math.max(0,K[0]),Math.max(0,K[1])]));minK=Math.min(minK,K[0]);maxK=Math.max(maxK,K[1]);
  }
 }
 return {area,negative,positive,minK,maxK};
}
if(require.main===module){
 const broad=process.argv[2]==='profile';
 const proof=broad?verifyWide(0,controls.length-1):verifyBlocks();
 const poles=broad?checkPoles(768,16,32,[311,348,805]):checkPoles();
 const area=broad?profileArea():fixedMarksAndArea();
 console.log(JSON.stringify({proof,poles,area}));
 if(proof.initial.unresolved||proof.rows.some(row=>row.unresolved))throw Error('unresolved material pairs');
}
module.exports.profileArea=profileArea;