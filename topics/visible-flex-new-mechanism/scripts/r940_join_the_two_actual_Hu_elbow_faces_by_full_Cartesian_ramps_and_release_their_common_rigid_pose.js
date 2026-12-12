'use strict';
// A closed transverse section across both ramps, with fixed pitch only in the far band.
function buildClosedHuScrewTransition(base, balanced, openScrew, time, options) {
  const {pitch, yaw, shift, cut, bias=0}=options;
  const old=balanced.make(0,22), screw=openScrew(base,balanced,pitch,0);
  const K=base.elbow*(1-time), ca=Math.cos(yaw),sa=Math.sin(yaw);
  const rotate=(v)=>[ca*v[0]+sa*v[2],v[1],-sa*v[0]+ca*v[2]];
  function at(v){
    if(v<0||v>base.period)throw Error('invalid meridian');
    const p=old.ring(v), J=1-base.elbow*p.x, j=1-K*p.x;
    const nearSign=v<=base.straight+base.bend+base.straight/2?1:-1;
    const distance=nearSign===1?v-base.straight:base.period-v;
    const width=cut*base.bend;
    let h=0,dh=0,ddh=0;
    if(distance>=width){h=1;}
    else if(distance>0){
      const z=distance/width,f=z*(1-z),df=1-2*z;
      h=z**3*(10-15*z+6*z*z)+bias*f**3;
      dh=nearSign*(30*f*f+3*bias*f*f*df)/width;
      ddh=(60*f*df+bias*(6*f*df*df-6*f*f))/(width*width);
    }
    const far=distance<=0?null:screw.at(v);
    return {J,at(s){
      const a=K*s,cc=Math.cos(a),ss=Math.sin(a),x2=-p.s*p.curvature[0],z2=p.c*p.curvature[0];
      const start=[[(K===0?s:Math.sin(a)/K)-ss*p.x,(K===0?0:2*Math.sin(a/2)**2/K)+cc*p.x,p.z],
        [j*cc,j*ss,0],[-ss*p.c,cc*p.c,p.s],[-K*j*ss,K*j*cc,0],[-K*p.c*cc,-K*p.c*ss,0],[-ss*x2,cc*x2,z2]];
      if(!far)return start;
      const target=far.at(s).map(rotate);target[0][1]+=shift;
      if(distance>=width)return target;
      const del=target.map((row,i)=>row.map((z,k)=>z-start[i][k]));
      const jet=start.map((row,i)=>row.map((z,k)=>z+h*del[i][k]));
      for(let k=0;k<3;k++){
        jet[2][k]+=dh*del[0][k];jet[4][k]+=dh*del[1][k];
        jet[5][k]+=2*dh*del[2][k]+ddh*del[0][k];
      }
      return jet;
    }};
  }
  return {at,screw};
}

function bernsteinJets(degree,x,scale){
  const table=[[1]];
  for(let d=1;d<=degree;d++){const row=Array(d+1).fill(0),old=table[d-1];for(let j=0;j<=d;j++)row[j]=(1-x)*(old[j]??0)+x*(old[j-1]??0);table.push(row);}
  const val=(n,i)=>table[n][i]??0;
  return table[degree].map((a,i)=>[a,degree*(val(degree-1,i-1)-val(degree-1,i))/scale,degree*(degree-1)*(val(degree-2,i-2)-2*val(degree-2,i-1)+val(degree-2,i))/(scale*scale)]);
}
function getHuCollocationMeshes(base,geom,options,nd,md) {
  const width=options.cut*base.bend,n=(nd+1)*(md-5),len=3*n;
  function mesh(nx,ny,phase){
    let points=[];
    const sx=[-.4,.4,...Array.from({length:nx},(_,i)=>.8*(i+phase)/nx-.4)];
    const ys=[0,1,...Array.from({length:ny},(_,i)=>(i+phase)/ny)];
    for(const y of ys){
      const target=geom.at(base.straight+width*y),J=target.J,by=bernsteinJets(md,y,width);
      for(const s of sx){
        const original=target.at(s);
        const factors=[0,1/J,1,1/(J*J),1/J,1],bx=bernsteinJets(nd,(s+.4)/.8,.8),basis=[];
        for(let i=0;i<=nd;i++)for(let j=3;j<=md-3;j++){
          const [a,ap,app]=bx[i],[b,bp,bpp]=by[j];
          basis.push([i*(md-5)+j-3,ap*b/J,a*bp,app*b/(J*J),ap*bp/J,a*bpp]);
        }
        points.push({orig:original.slice(1,6).map((v,k)=>v.map(z=>z*factors[k+1])),basis});
      }
    }
    return points;
  }

return {mesh,n,len};
}
function fitMovingHuTransition(base,geom,physics,options,nd=5,md=10,nx=11,ny=23,steps=12,initial=null) {
  const {mesh,n,len}=getHuCollocationMeshes(base,geom,options,nd,md);
  let x=initial?Float64Array.from(initial):new Float64Array(len);
  if(x.length!==len)throw Error('coefficient dimension');
  const train=mesh(nx,ny,.38),test=mesh(nx+2,ny+3,.67);
  const report=z=>({gram:z.gram,focus:z.focus,area:z.area,merit:z.merit});
  const parent=[report(physics.score(train,x,n)),report(physics.score(test,x,n))],history=[];
  for(let it=0;it<steps;it++){
    const a=physics.score(train,x,n,true),b=physics.score(test,x,n),dx=physics.direction(a.rs,len,80,.000025);
    let accepted=false;
    for(const gain of [1,.5,.25,.125,.0625,.03125,.015625,.0078125]){
      const nx=x.map((v,i)=>v+gain*dx[i]),p=physics.score(train,nx,n),q=physics.score(test,nx,n);
      if(Math.min(p.area,q.area)>.20&&Math.max(p.merit,q.merit)<Math.max(a.merit,b.merit)-1e-8){history.push([gain,report(p),report(q)]);x=nx;accepted=true;break;}
    }
    if(!accepted)break;
  }
  const audit=physics.score(mesh(nx+8,ny+12,.49238),x,n);
  return {x:Array.from(x),nd,md,nx,ny,options,history,parent,audit:report(audit)};
}
function elevateHuXYZ(seed,nd,md){
  function elevate(a){
    const n=a.length-1,ans=new Array(n+2);
    for(let k=0;k<n+2;k++)ans[k]=((a[k]??0)*(n+1-k)+(a[k-1]??0)*k)/(n+1);
    return ans;
  }
  const n0=(seed.nd+1)*(seed.md-5),result=[];
  for(let c=0;c<3;c++){
    let raw=Array.from({length:seed.nd+1},(_,i)=>Array.from({length:seed.md+1},(_,j)=>j<3||j>seed.md-3?0:seed.x[c*n0+i*(seed.md-5)+j-3]));
    for(let k=seed.md;k<md;k++)raw=raw.map(elevate);
    for(let k=seed.nd;k<nd;k++){const cols=raw[0].map((_,j)=>elevate(raw.map(r=>r[j])));raw=cols[0].map((_,i)=>cols.map(z=>z[i]));}
    for(const row of raw)result.push(...row.slice(3,-3));
  }
  return result;
}
function repairActiveHuSurfaces(physics,maker,coeff,limits){
 const {n,len,mesh}=maker, {nx,ny,gramWeight,floor,rounds}=limits;
 const input=mesh(nx,ny,.417), audit=mesh(nx+6,ny+9,.7014);
 let x=Float64Array.from(coeff),history=[];
 function evaluate(points,x){
  const y=points.map((p,i)=>({...physics.quantities(p,x,n,false),idx:i}));const g=Math.max(...y.map(q=>q.gram)),k=Math.max(...y.map(q=>q.focus)),area=Math.min(...y.map(q=>q.area));
  let weight=0;for(const q of y)weight+=q.gram*q.gram*gramWeight**2+Math.max(0,q.focus-floor)**2;
  return {y,g,k,area,m:Math.max(g*gramWeight,k-floor)+.06*Math.sqrt(weight/y.length)};
 }
 function selectPoints(arr,what,nmax){
  return arr.slice().sort((u,v)=>v[what]-u[what]).slice(0,nmax);
 }
 function pack(rows,point,idx,values,spec,scale){
   const rt=values*scale,ix=new Int32Array(point.basis.length*3),grad=new Float64Array(ix.length);
   for(let c=0;c<3;c++)for(let j=0;j<point.basis.length;j++){const b=point.basis[j],k=c*point.basis.length+j;ix[k]=c*n+b[0];for(let i=0;i<spec.length;i++)grad[k]+=b[i+1]*spec[i][c]*scale;}
   rows.push({r:rt,ids:ix,grad});
 }
 function compute(points,dest,real,s){
  const top=new Set([...selectPoints(real.y,'focus',50),...selectPoints(real.y,'gram',50)]);
  const aim=real.m*.78;
  for(const q of top){
   const pt=points[q.idx],{E,F,G}=q,c=(E-G)/2,d=Math.hypot(c,F),mean=(E+G)/2;
   if(q.gram*gramWeight>aim*.60){
    const jet=pt.orig.map(r=>r.slice());for(const b of pt.basis)for(let j=0;j<3;j++){const z=x[j*n+b[0]];jet[0][j]+=z*b[1];jet[1][j]+=z*b[2];}
    const theta=Math.atan2(2*F,E-G)/2;
    for(const [a,b,v] of [[Math.cos(theta),Math.sin(theta),mean+d-1],[-Math.sin(theta),Math.cos(theta),mean-d-1]]){
     const delta=Math.max(0,Math.abs(v)-aim*.55/gramWeight);if(delta===0)continue;
     const Tv=jet[0].map((z,j)=>a*z+b*jet[1][j]),spec=[Tv.map(z=>2*a*z),Tv.map(z=>2*b*z)];
     pack(dest,pt,q.idx,Math.sign(v)*delta,spec,s*gramWeight);
    }
   }
   if(q.focus-floor>aim*.55){
    const full=physics.quantities(pt,x,n,true),rr=full.rows.slice(3);
    let nr=0;for(const k of full.rates)if(Math.abs(k)>.99){
     const row=rr[nr++],v=Math.abs(k)-floor-aim*.5;if(v<=0)continue;
     const oldW=row.weight;dest.push({r:s*Math.sign(k)*v,ids:row.ids,grad:row.grad.map(a=>s*a/oldW)});
    }
   }
  }
 }
 const report=a=>[a.g,a.k,a.area,a.m];
 for(let i=0;i<rounds;i++){
  const a=evaluate(input,x),b=evaluate(audit,x),rows=[];
  compute(input,rows,a,1);compute(audit,rows,b,.85);if(!rows.length)break;
  const dx=physics.direction(rows,len,100,.0003);let ok=false;
  for(const h of [.7,.4,.2,.1,.05,.025,.0125,.00625]){
   const z=x.map((v,j)=>v+h*dx[j]),c=evaluate(input,z),d=evaluate(audit,z);
   if(Math.min(c.area,d.area)>.2&&Math.max(c.m,d.m)<Math.max(a.m,b.m)-1e-7){
    history.push([h,report(c),report(d)]);x=z;ok=true;break;
   }
  }
  if(!ok)break;
 }
 const dense=evaluate(mesh(nx+13,ny+20,.2841),x);
 return {x:Array.from(x),history,audit:report(dense),hot:selectPoints(dense.y,'focus',1)[0],hotGram:selectPoints(dense.y,'gram',1)[0]};
}
function evaluateHuCartesianFilm(base,balanced,openScrew,build,seed,t){
 const options={...seed.options,pitch:t*seed.options.pitch,yaw:t*seed.options.yaw,shift:t*seed.options.shift+(seed.options.shiftSine??0)*Math.sin(Math.PI*t)};
 const surface=build(base,balanced,openScrew,t,options),width=options.cut*base.bend;
 const n=(seed.nd+1)*(seed.md-5);
 return {at(v){
   const descriptor=surface.at(v),sign=v<=base.straight+base.bend+base.straight/2?1:-1;
   const y=(sign===1?v-base.straight:base.period-v)/width;
   if(!(y>0&&y<1))return descriptor;
   const by=bernsteinJets(seed.md,y,width),dr=[sign,1,sign],J=descriptor.J;
   const moments=Array.from({length:3},(_,k)=>Array.from({length:seed.nd+1},(_,i)=>[0,0,0].map((_,o)=>{
     let z=0;for(let j=3;j<=seed.md-3;j++){const index=k*n+i*(seed.md-5)+j-3;z+=(t*seed.x[index]+4*t*(1-t)*((seed.mid?.[index]??0)+sign*(seed.sideMid?.[index]??0)))*by[j][o];}return z*dr[k];
   })));
   return {J,at(s){
     const jet=descriptor.at(s),bx=bernsteinJets(seed.nd,(sign*s+.4)/.8,.8);
     for(let k=0;k<3;k++)for(let i=0;i<=seed.nd;i++){
       const [a,b,c]=bx[i],[d,e,f]=moments[k][i];
       jet[0][k]+=a*d;jet[1][k]+=sign*b*d;jet[2][k]+=sign*a*e;
       jet[3][k]+=c*d;jet[4][k]+=b*e;jet[5][k]+=a*f;
     }
     return jet;
   }};
 }};
}
function checkHuRampFilm(base,balanced,openScrew,build,seed,nt=17,nv=151,ns=13,chords=true,evaluate=evaluateHuCartesianFilm){
 const rho=.270259,g=[0],f=[0],o=[0];let amin=Infinity,pc=0;
 const compare=(row,f,...coord)=>{if(row[0]<f)row.splice(0,row.length,f,...coord);};
 const ss=Array.from({length:ns},(_,i)=>.4*(2*i/(ns-1)-1));
 const vs=Array.from({length:nv},(_,j)=>base.period*(j+.30972)/nv);
 for(const q of [0,.15,.3,.46,.5,.7,.85,seed.options.cut,1])vs.push(base.straight+base.bend*q,base.period-base.bend*q);
 for(let k=0;k<nt;k++){
  const time=k/(nt-1),field=evaluate(base,balanced,openScrew,build,seed,time),pts=[];
  for(const v of vs){
    const obj=field.at(v);
    for(const s of ss){
      const jet=obj.at(s),[P,U,V]=jet,E=U.reduce((a,z,j)=>a+z*z,0),F=U.reduce((a,z,j)=>a+z*V[j],0),G=V.reduce((a,z)=>a+z*z,0),J=obj.J;
      const N=[U[1]*V[2]-U[2]*V[1],U[2]*V[0]-U[0]*V[2],U[0]*V[1]-U[1]*V[0]],area=Math.hypot(...N);
      const X=E/(J*J)-1,Z=G-1;
      const gram=(Math.abs(X+Z)+Math.hypot(X-Z,2*F/J))/2;
      const dot=(b)=>b.reduce((a,z,j)=>a+z*N[j]/area,0),b=dot(jet[3]),c=dot(jet[4]),d=dot(jet[5]),tr=(G*b+E*d-2*F*c)/(area*area);
      const focal=rho*(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*(b*d-c*c)/(area*area))))/2;
      compare(g,gram,time,s,v);compare(f,focal,time,s,v);amin=Math.min(amin,area/J);
      if(chords)pts.push([...P,...N.map(z=>z/area),s,v]);
    }
  }
  if(chords)for(let j=0;j<pts.length;j++)for(let i=0;i<j;i++){
    const a=pts[i],b=pts[j],x=b[0]-a[0],y=b[1]-a[1],z=b[2]-a[2],D=x*x+y*y+z*z;if(D<1e-22)continue;
    const ca=2*rho*Math.abs(x*a[3]+y*a[4]+z*a[5])/D,cb=2*rho*Math.abs(x*b[3]+y*b[4]+z*b[5])/D;
    if(ca>o[0])compare(o,ca,time,...a.slice(6),...b.slice(6));if(cb>o[0])compare(o,cb,time,...b.slice(6),...a.slice(6));pc+=2;
  }
 }
 return {gram:g,focal:f,ordinary:o,minimumArea:amin,orderedPairs:pc,nt,nv:nv+18,ns};
}

function studyWidenedHuFaces(base,balanced,openScrew,kernels){
 const assemble=(opt,t=1)=>buildClosedHuScrewTransition(base,balanced,openScrew,t,opt);
 function refine(seed,nd,md,nx,ny,num,costs){
   const physical=kernels(base,balanced,null,costs);
   return fitMovingHuTransition(base,assemble(seed.options),physical,seed.options,nd,md,nx,ny,num,elevateHuXYZ(seed,nd,md));
 }
 function active(seed,nd,md,nx,ny,rounds,gramWeight,floor){
   const physical=kernels(base,balanced,null),maker=getHuCollocationMeshes(base,assemble(seed.options),seed.options,nd,md);
   return {...repairActiveHuSurfaces(physical,maker,elevateHuXYZ(seed,nd,md),{nx,ny,rounds,gramWeight,floor}),nd,md,options:seed.options};
 }
 const oldOptions={cut:.91,pitch:.12,yaw:.12,shift:0,bias:0};
 const newOptions={cut:.97,pitch:.55,yaw:-.3,shift:-.27,shiftSine:-.09,bias:0};
 const physical=kernels(base,balanced,null);
 const one=fitMovingHuTransition(base,assemble(oldOptions),physical,oldOptions,5,10,9,17,12);
 const two=refine(one,7,13,13,23,15,{focalPenalty:1.5,nonlinearPenalty:.3,focalMerit:.85});
 const three=active(two,7,13,10,23,8,.65,.98);
 const four=active(three,8,15,13,27,15,.28,.966);
 const newOne=fitMovingHuTransition(base,assemble(newOptions),physical,newOptions,7,13,12,24,11);
 const audit=seed=>checkHuRampFilm(base,balanced,openScrew,buildClosedHuScrewTransition,seed,11,111,13);
 return {four,auditFour:audit(four),newOne,auditNew:audit(newOne)};
}
module.exports={buildClosedHuScrewTransition,bernsteinJets,getHuCollocationMeshes,fitMovingHuTransition,elevateHuXYZ,repairActiveHuSurfaces,evaluateHuCartesianFilm,checkHuRampFilm,studyWidenedHuFaces};
if(require.main===module){
 const base=require('./r940_bend_a_complete_closed_section_of_the_Hu_groove_through_its_true_material_axial_sliding_and_price_every_spatial_jet.js');
 const balanced=require('./r940_balance_each_Hu_groove_curvature_birth_inside_its_own_ramp_and_keep_two_complete_width_sectors_exact.js')(base);
 const screw=require('./r940_continue_the_positive_side_of_the_Hu_elbow_through_two_moving_parabolic_stations_as_an_exact_open_screw_patch.js'),kernels=require('./r940_correct_both_principal_curvatures_and_the_complete_metric_in_the_moving_Cartesian_Hu_ramps.js');
 const result=studyWidenedHuFaces(base,balanced,screw,kernels);
 if(process.argv[2])require('fs').writeFileSync(process.argv[2],JSON.stringify(result));
 console.log(JSON.stringify({old:result.auditFour,moved:result.auditNew}));
}
