'use strict';
function prepareHuTimeSlabs(base,balanced,screw,build,bernstein,seed,times,nx,ny,phase){
 const nd=seed.nd,md=seed.md,n=(nd+1)*(md-5),opt=seed.options;
 const S=Array.from({length:nx},(_,i)=>.8*(i+phase)/nx-.4); S.push(-.4,0,.4);
 const V=Array.from({length:ny},(_,i)=>base.period*(i+phase)/ny);
 for(const u of [0,.15,.3,.46,.5,.7,.85,opt.cut,1])V.push(base.straight+base.bend*u,base.period-base.bend*u);
 V.push(base.straight/2,base.straight+base.bend+base.straight/2);
 const mats=[];
 for(const v of V){
  const side=v<=base.straight+base.bend+base.straight/2?1:-1,y=(side===1?v-base.straight:base.period-v)/(opt.cut*base.bend);
  const by=y>0&&y<1?bernstein(md,y,opt.cut*base.bend):null;
  for(const s of S){
   const b=by?new Float64Array(n*6):null;
   if(b){const bx=bernstein(nd,(side*s+.4)/.8,.8);
    for(let i=0;i<=nd;i++)for(let j=3;j<=md-3;j++){
     const u=6*(i*(md-5)+j-3),[a,as,ass]=bx[i],[c,cv,cvv]=by[j];
     b.set([a*c,side*as*c,side*a*cv,ass*c,as*cv,a*cvv],u);
    }
   }
   mats.push({s,v,side,b});
  }
 }
 const sheets=times.map(t=>{
  const o={...opt,pitch:t*opt.pitch,yaw:t*opt.yaw,shift:t*opt.shift+(opt.shiftSine??0)*Math.sin(Math.PI*t)};
  const field=build(base,balanced,screw,t,o),frames=V.map(v=>field.at(v));
  return {t,alpha:[t,4*t*(1-t)],pts:mats.map((m,i)=>{const q=frames[Math.floor(i/S.length)];return {...m,J:q.J,orig:q.at(m.s)};})};
 });
 return {sheets,n,nd,md};
}
function advanceHuPhysicalMovie(physics,train,check,seed,iterations,limits,midSeed=null){
 const R=.270259,n=train.n,split=Array.isArray(seed.sideMid),len=(split?9:6)*n, {gScale,floor,top=12}=limits;
 const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2], multiply=(x,a)=>x.map(z=>z*a);
 function geometry(site,alpha,x){
  const jet=site.orig.map(v=>v.slice()),b=site.b;
  if(b)for(let k=0;k<3;k++){const d=k===1?1:site.side;
   for(let i=0;i<n;i++){
    const end=site.bEnd||b,mid=x[(k+3)*n+i]+(split?site.side*x[(k+6)*n+i]:0);
    for(let j=0;j<6;j++)jet[j][k]+=d*(alpha[0]*x[k*n+i]*end[i*6+j]+alpha[1]*mid*b[i*6+j]);
   }
  }
  const [p,u,v,xx,xy,yy]=jet, E=dot(u,u),F=dot(u,v),G=dot(v,v),C=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]],area=Math.hypot(...C),nn=multiply(C,1/area);
  const e=E/(site.J*site.J),f=F/site.J,angle=.5*Math.atan2(2*f,e-G),c=Math.cos(angle),s=Math.sin(angle),m=(e+G)/2,d=Math.hypot((e-G)/2,f);
  const vv=[{q:m+d-1,w:[c/site.J,s]},{q:m-d-1,w:[-s/site.J,c]}];
  const b2=[dot(xx,nn),dot(xy,nn),dot(yy,nn)],r=Math.sqrt(E),i1=[1/r,0],i2=[-F/(r*area),r/area];
  const bil=(x,y)=>x[0]*y[0]*b2[0]+(x[0]*y[1]+x[1]*y[0])*b2[1]+x[1]*y[1]*b2[2];
  const th=.5*Math.atan2(2*bil(i1,i2),bil(i1,i1)-bil(i2,i2)),a=Math.cos(th),z=Math.sin(th);
  const rates=[[a*i1[0]+z*i2[0],a*i1[1]+z*i2[1]],[-z*i1[0]+a*i2[0],-z*i1[1]+a*i2[1]]].map(w=>({q:R*bil(w,w),w}));
  return {p,u,v,xx,xy,yy,E,F,G,area,nn,vv,rates,site};
 }
 function keeper(){
  const entries=[];return {entries,add(val,ix,iy,which){if(entries.length===top&&val<=entries.at(-1).val)return;
   let i=entries.length;while(i>0&&entries[i-1].val<val)i--;entries.splice(i,0,{val,ix,iy,which});if(entries.length>top)entries.pop();}};
 }
 function evalMovie(bundle,x){
  const peak=[{v:-1},{v:-1},{v:-1}],active=[];let minArea=Infinity,acc=0;
  for(const slab of bundle.sheets){
   const surf=slab.pts.map(p=>geometry(p,slab.alpha,x)),gg=keeper(),ff=keeper(),oo=keeper();
   for(let i=0;i<surf.length;i++){
    const a=surf[i];minArea=Math.min(minArea,a.area/a.site.J);
    for(let k=0;k<2;k++){gg.add(Math.abs(a.vv[k].q),i,-1,k);ff.add(Math.abs(a.rates[k].q),i,-1,k);}
    for(let j=0;j<i;j++){
     const b=surf[j],d0=b.p[0]-a.p[0],d1=b.p[1]-a.p[1],d2=b.p[2]-a.p[2],d=d0*d0+d1*d1+d2*d2;if(d<1e-21)continue;
     const f=2*R/d,qa=f*Math.abs(a.nn[0]*d0+a.nn[1]*d1+a.nn[2]*d2),qb=f*Math.abs(b.nn[0]*d0+b.nn[1]*d1+b.nn[2]*d2);
     oo.add(qa,i,j,0);oo.add(qb,j,i,0);
    }
   }
   for(const [typ,k] of [[0,gg],[1,ff],[2,oo]]){const e=k.entries[0];if(e.val>peak[typ].v){const a=surf[e.ix].site,b=e.iy>=0?surf[e.iy].site:null;peak[typ]={v:e.val,t:slab.t,s:a.s,u:a.v,s2:b?.s,u2:b?.v};}
    for(const entry of k.entries){active.push({entry,typ,surf,alpha:slab.alpha});const q=typ===0?gScale*entry.val:Math.max(0,entry.val-floor);acc+=q*q;}
   }
  }
  const max=Math.max(gScale*peak[0].v,peak[1].v-floor,peak[2].v-floor);
  return {peak,minArea,m:max+.04*Math.sqrt(acc/active.length),active};
 }
 function addGrad(buf,site,alpha,parts){
  if(!site.b)return;
  for(let c=0;c<3;c++){const sg=c===1?1:site.side;
   for(let i=0;i<n;i++){let v=0;for(const [j,z] of parts)v+=site.b[i*6+j]*z[c];
    let v0=v;if(site.bEnd){v0=0;for(const [j,z] of parts)v0+=site.bEnd[i*6+j]*z[c];}
    buf[c*n+i]+=sg*alpha[0]*v0;buf[(3+c)*n+i]+=sg*alpha[1]*v;
    if(split)buf[(6+c)*n+i]+=site.side*sg*alpha[1]*v;}
  }
 }
 const fullIndices=Int32Array.from({length:len},(_,i)=>i);
 function buildRows(out,ev){
  const aim=ev.m*.50;
  for(const {entry:q,typ,surf,alpha} of ev.active){
   const a=surf[q.ix],error=(typ===0?gScale*q.val:q.val-floor)-aim;if(error<=0&&typ!==0)continue;
   const grad=new Float64Array(len);let sign;
   if(typ===0){
    const {q:val,w:[b,c]}=a.vv[q.which],z=a.u.map((x,i)=>b*x+c*a.v[i]);sign=Math.sign(val);
    addGrad(grad,a.site,alpha,[[1,multiply(z,2*b*gScale)],[2,multiply(z,2*c*gScale)]]);
   }else if(typ===1){
    const {q:val,w:[b,c]}=a.rates[q.which];sign=Math.sign(val);
    const h=a.xx.map((x,i)=>b*b*x+2*b*c*a.xy[i]+c*c*a.yy[i]),W=a.u.map((z,i)=>b*z+c*a.v[i]);
    const l=dot(a.u,h),m=dot(a.v,h),I=(a.G*l-a.F*m)/(a.area*a.area),J=(a.E*m-a.F*l)/(a.area*a.area);
    addGrad(grad,a.site,alpha,[[1,a.nn.map((z,i)=>-R*I*z-2*val*b*W[i])],[2,a.nn.map((z,i)=>-R*J*z-2*val*c*W[i])],[3,multiply(a.nn,R*b*b)],[4,multiply(a.nn,2*R*b*c)],[5,multiply(a.nn,R*c*c)]]);
   }else{
    const b=surf[q.iy],d=b.p.map((x,i)=>x-a.p[i]),D=dot(d,d),rate=2*R*dot(a.nn,d)/D;sign=Math.sign(rate);
    const l=dot(a.u,d),m=dot(a.v,d),I=(a.G*l-a.F*m)/(a.area*a.area),J=(a.E*m-a.F*l)/(a.area*a.area),W=a.nn.map((z,i)=>(2*R*z-2*rate*d[i])/D);
    addGrad(grad,a.site,alpha,[[0,multiply(W,-1)],[1,multiply(a.nn,-2*R*I/D)],[2,multiply(a.nn,-2*R*J/D)]]);
    addGrad(grad,b.site,alpha,[[0,W]]);
   }
   out.push({r:sign*Math.max(0,error),ids:fullIndices,grad,entry:q,typ,alpha});
  }
 }
 let x=Float64Array.from([...seed.x,...(midSeed??Array(3*n).fill(0)),...(split?seed.sideMid:[])]);const history=[];

 const audit=[];
 if(limits.audit){
  const rows=[];buildRows(rows,evalMovie(train,x));const trial=Float64Array.from(x,(_,i)=>.009*Math.sin(i*1.731+.4));
  const sample=(row,z)=>{
    const slab=train.sheets.find(S=>S.alpha===row.alpha),p=geometry(slab.pts[row.entry.ix],slab.alpha,z),idx=row.entry.which;
    if(row.typ===0)return gScale*p.vv[idx].q;if(row.typ===1)return p.rates[idx].q;
    const q=geometry(slab.pts[row.entry.iy],slab.alpha,z),d=q.p.map((v,j)=>v-p.p[j]);return 2*R*dot(p.nn,d)/dot(d,d);
  };
  for(const typ of [0,1,2]){
    const ranked=rows.filter(row=>row.typ===typ).sort((a,b)=>Math.abs(b.grad.reduce((v,w,i)=>v+w*trial[i],0))-Math.abs(a.grad.reduce((v,w,i)=>v+w*trial[i],0)));
    if(!ranked.length){audit.push([typ,'inactive']);continue;}
    for(const row of ranked.slice(0,3)){
     const eps=2e-5,der=row.grad.reduce((v,w,i)=>v+w*trial[i],0),fd=(sample(row,x.map((z,i)=>z+eps*trial[i]))-sample(row,x.map((z,i)=>z-eps*trial[i])))/(2*eps);
     const err=Math.abs(fd-der)/(1+Math.abs(fd));if(!(err<2e-6))throw Error('physical operator derivative '+JSON.stringify([typ,der,fd,err]));
     audit.push([typ,der,fd,err]);
    }
  }
 }
 for(let it=0;it<iterations;it++){
  const a=evalMovie(train,x),b=evalMovie(check,x),rows=[];buildRows(rows,a);buildRows(rows,b);
  const dx=physics.direction(rows,len,100,.018),cap=Math.max(...dx.map(Math.abs)),start=Math.min(.55,.55/Math.max(.001,cap));let ok=false;
  for(const f of [1,.5,.25,.125,.0625,.03125,.015625,.0078125]){
   const h=f*start,z=x.map((w,i)=>w+h*dx[i]),c=evalMovie(train,z),d=evalMovie(check,z);
   if(Math.min(c.minArea,d.minArea)>.18&&Math.max(c.m,d.m)<Math.max(a.m,b.m)-1e-7){
    history.push([h,c.peak.map(z=>z.v),d.peak.map(z=>z.v),d.m]);x=z;ok=true;break;
   }
  }
  if(!ok)break;
 }
 const a=evalMovie(train,x),b=evalMovie(check,x);
 return {x:Array.from(x.slice(0,3*n)),mid:Array.from(x.slice(3*n,6*n)),...(split?{sideMid:Array.from(x.slice(6*n))}:{}),history,check:b.peak,train:a.peak,limits,audit};
}
module.exports={prepareHuTimeSlabs,advanceHuPhysicalMovie};
if(require.main===module){
 const fs=require('fs'),base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const balanced=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
 const screw=require('./r940_continue_the_positive_side_of_the_Hu_elbow_through_two_moving_parabolic_stations_as_an_exact_open_screw_patch.js'),kernel=require('./r940_correct_both_principal_curvatures_and_the_complete_metric_in_the_moving_Cartesian_Hu_ramps.js');
 const J=require('./r940_join_the_two_actual_Hu_elbow_faces_by_full_Cartesian_ramps_and_release_their_common_rigid_pose.js'), build=J.buildClosedHuScrewTransition;
 const cfg={trainTimes:[.25,.5,.75,1],checkTimes:[.375,.625,.875,1],nx:5,ny:34,gScale:.9,floor:.98,top:12,audit:true},restore=process.argv[3];
 let seed;
 if(restore){seed=JSON.parse(fs.readFileSync(restore,'utf8'));}
 else{
  const options={cut:.97,pitch:.55,yaw:-.3,shift:-.27,shiftSine:-.09,bias:0};
  const geom=build(base,balanced,screw,1,options),px=kernel(base,balanced,null);
  const first=J.fitMovingHuTransition(base,geom,px,options,7,13,12,24,11);
  const m=J.getHuCollocationMeshes(base,geom,options,8,15);
  const endpoint=J.repairActiveHuSurfaces(px,m,J.elevateHuXYZ(first,8,15),{nx:13,ny:31,rounds:13,gramWeight:.5,floor:.95});
  seed={...endpoint,options,nd:8,md:15};
 }
 const make=(times,nx,ny,phase)=>prepareHuTimeSlabs(base,balanced,screw,build,J.bernsteinJets,seed,times,nx,ny,phase);
 const tr=make(cfg.trainTimes,cfg.nx,cfg.ny,.374),check=make(cfg.checkTimes,cfg.nx+2,cfg.ny+4,.698);
 const result={...advanceHuPhysicalMovie(kernel(base,balanced,null,{diagonalFloor:.02}),tr,check,seed,12,cfg,seed.mid??null),nd:seed.nd,md:seed.md,options:seed.options};
 result.complete=J.checkHuRampFilm(base,balanced,screw,build,result,13,127,15);
 if(process.argv[2])fs.writeFileSync(process.argv[2],JSON.stringify(result));
 console.log(JSON.stringify({physicalDifferential:result.audit,accepted:result.history.length,complete:result.complete}));
}
