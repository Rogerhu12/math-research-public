'use strict';
const E=require('./c3_true_material_distances'),K=require('./c3_modulus_physical_modes'),T=require('./c3_coherent_transport_movie'),LS=require('./c3_frozen_arc_refine');
const P=2*Math.PI/3,dot=(a,b)=>a.reduce((v,z,i)=>v+z*b[i],0);
function modes(b,both=true,centered=true){
 const z=K.modes(b.mark);if(both)for(const w of [.6,.95])for(const row of z.slice(0,7))z.push({...row,w:w*(b.L-b.mark),end:b.L,reverse:true});
 if(centered)for(const span of [.34,.64])for(const axis of ['radial','height','azimuth']){
  for(const j of [1,2])z.push({axis,j,span,mark:b.mark});
  if(axis!=='azimuth')for(const j of [0,1])z.push({axis,j,oddRadial:true,span,mark:b.mark});
 }return z;
}
function variation(Y,s,p,m){
 if(!m.span){
  if(!m.reverse)return K.variation(Y,s,p,m);
  const a=K.variation(Y.map((v,i)=>i===1||i===4?v.map(x=>-x):v),m.end-s,p,{...m,reverse:false});
  return a&&a.map((v,i)=>i===1||i===4?v.map(x=>-x):v);
 }
 const t=(s-m.mark)/m.span;if(Math.abs(t)>=1)return null;
 const g=1-t*t,env=g*g*g,es=-6*t*g*g/m.span,ess=(-6*g*g+24*t*t*g)/m.span**2;
 const [r,d,dd]=m.oddRadial?[t*env,t*es+env/m.span,t*ess+2*es/m.span]:[env,es,ess],n=3*m.j;
 let f,fp,fpp;if(m.axis==='azimuth'){f=Math.sin(n*p);fp=n*Math.cos(n*p);fpp=-n*n*f;}
 else if(m.oddRadial){f=Math.cos(n*p);fp=-n*Math.sin(n*p);fpp=-n*n*f;}
 else {const k=3*(m.j+1),l=(m.j+1)%2?3:0;f=Math.cos(k*p)-Math.cos(l*p);fp=-k*Math.sin(k*p)+l*Math.sin(l*p);fpp=-k*k*Math.cos(k*p)+l*l*Math.cos(l*p);}
 const c=[r*f,d*f,r*fp,dd*f,d*fp,r*fpp],u=m.axis==='height'?[0,0,1]:m.axis==='radial'?[1,0,0]:[0,1,0],v=[-u[1],u[0],0],z=[-v[1],v[0],0];
 return [0,1,2,3,4,5].map(i=>u.map((a,k)=>a*c[i]+(i===2?v[k]*c[0]:i===4?v[k]*c[1]:i===5?2*v[k]*c[2]+z[k]*c[0]:0)));
}
function prepare(d,both=true,centered=true){
 const ms=modes(d.a.b,both,centered);return {...d,ms,points:d.rows.map(({s,Y},i)=>({s,Y,cc:ms.map((m,j)=>[j,variation(Y,s,P*(i%d.Q)/d.Q,m)]).filter(z=>z[1])}))};
}
function witness(m,x,C,stencil,linear=true,all=false){
 const L=m.a.b.L,Q=m.Q,rows=[],jets=[];
 for(const [id,pt] of m.points.entries()){
  const Y=pt.Y.map(v=>v.slice());for(const [j,c] of pt.cc)if(x[j])for(let k=0;k<6;k++)for(let i=0;i<3;i++)Y[k][i]+=x[j]*c[k][i];
  const [e,f,g]=T.form(Y);rows.push({time:0,x:pt.s/L,y:id%Q/Q,g:[L*L*e,L*P*f,P*P*g]});jets.push(Y);
 }
 const paths=E.graph({b:m.a.b,o:{Q},rows},0,C,stencil,all?'all':true);
 for(const path of Object.values(paths)){
  const jac=Array(x.length).fill(0);
  if(linear)for(const [id,[a,b,c]] of path.grad){const [X,U,V]=jets[id];
   for(const [k,D] of m.points[id].cc)jac[k]+=2*a*dot(U,D[1])+b*(dot(U,D[2])+dot(V,D[1]))+2*c*dot(V,D[2]);
  }delete path.grad;path.jac=jac;
 }return paths;
}
function curvatureRows(m,x,threshold){
 const F=require('./c3_marked_cartesian_collocation'),out=[];
 for(const [id,pt] of m.points.entries()){
  const Y=pt.Y.map(q=>q.slice());
  for(const [j,c] of pt.cc)if(x[j])for(let k=0;k<6;k++)for(let i=0;i<3;i++)Y[k][i]+=x[j]*c[k][i];
  const g=T.form(Y),v=F.obs(Y,g),D0=m.a.actual.D0,w=D0*v.C;if(w<threshold||!pt.cc.length)continue;
  const f=F.directions(Y,v,g),j=Array(x.length).fill(0);for(const [k,c] of pt.cc)j[k]=D0*f(c)[3];
  if(dot(j,j)>1e-12)out.push({v:w,j,id});
 }return out;
}
function solve(m,ref,C,stencil,seed,n=8,emit=()=>{},options={}){
 let x=seed.slice(),history=[];
 function ev(x,linear){
  const geom=K.evaluate(m,x,linear),paths=witness(m,x,C,stencil,linear),val=[geom.area,geom.cap,paths.A.length,paths.B.length],jac=[...geom.M,paths.A.jac,paths.B.jac].map((r,j)=>r.map(v=>v/ref[j]));
  const d=val.map((v,j)=>v/ref[j]-1),loss=Math.hypot(...d);
  const gram=options.material?require('./c3_marked_material_shape').metric(m,x,options.material):null;
  return {geom,paths,d,jac,loss,gram,merit:loss*loss+(gram?options.merit*gram.rms*gram.rms:0)};
 }
 for(let it=0;it<n;it++){
  const v=ev(x,true),a=v.jac,R=v.geom.R;
  if(v.gram)for(let i=0;i<x.length;i++)for(let j=0;j<=i;j++)R[i][j]=options.regularization*R[i][j]+v.gram.H[i][j];
  const r=LS.factor(R,x.length-1,1e-6),base=v.gram?r(v.gram.rhs):x.map(()=>0),cols=a.map(q=>r(q));
  history.push({rows:v.d,CD0:v.geom.CD0,gram:v.gram&&[v.gram.rms,v.gram.top],paths:Object.values(v.paths).map(z=>[z.minS,z.maxS,z.count])});emit(history.at(-1));if(!v.gram&&v.loss<2e-7)break;
  let dx,ok=false;const y=v.d.map(z=>-z),hit=[],limits=curvatureRows(m,x,8.4);
  for(let pass=0;pass<16;pass++){
   const mat=a.map(u=>cols.map(v=>dot(u,v))),coeff=LS.factor(mat,a.length-1,1e-10)(y.map((z,k)=>z-dot(a[k],base)));
   dx=x.map((z,i)=>cols.reduce((s,c,k)=>s+c[i]*coeff[k],base[i]));
   const norm=Math.max(...dx.map(Math.abs)),trust=Math.min(1,.025/Math.max(1e-9,norm));let worst=0,bad;
   for(const h of limits){const d=h.v+trust*dot(h.j,dx)-9.955;if(d>worst&&!hit.includes(h.id)){bad=h;worst=d;}}
   if(!bad||worst<.00001)break;
   a.push(bad.j);cols.push(r(bad.j));hit.push(bad.id);y.push((9.95-bad.v)/trust);
  }
  const step=Math.min(1,.025/Math.max(1e-9,...dx.map(Math.abs)));
  for(let t=step;t>=step/512;t/=2){const y=x.map((z,i)=>z+t*dx[i]);if(Math.max(...y.map(Math.abs))>.07)continue;
   const w=ev(y,false);if(w.geom.CD0<Math.max(9.982,v.geom.CD0+.00001)&&w.merit<v.merit){x=y;ok=true;break;}}
  if(!ok)break;
 }
 const z=ev(x,false);return {x,history,rows:z.d,CD0:z.geom.CD0,support:z.geom.support,at:z.geom.at,loss:z.loss,gram:z.gram&&[z.gram.rms,z.gram.top]};
}
module.exports={modes,variation,prepare,witness,curvatureRows,solve};