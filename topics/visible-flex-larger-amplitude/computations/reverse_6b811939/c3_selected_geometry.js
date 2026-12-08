'use strict';
const {FFT}=require('./r389_receiver_core'),S=require('./c3_frozen_arc_design'),D=require('./c3_active_cold'),Pol=require('./threefold_receiver_north'),Caps=require('./c3_cap_height_band');
const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2],cross=(x,y)=>[x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]],zeros=n=>new Float64Array(n),diag=(w,E,F,G)=>E*w[0]**2+2*F*w[0]*w[1]+G*w[1]**2;
function eig(E,F,G,e,f,g){
 const det=e*g-f*f,m=(E*g+G*e-2*F*f)/(2*det),w=Math.sqrt(Math.max(0,m*m-(E*G-F*F)/det));return [m+w,m-w];
}
function vector(x,E,F,G,e,f,g){
 const a=E-x*e,b=F-x*f,c=G-x*g,w=Math.abs(a)>Math.abs(c)?[b,-a]:[c,-b];
 if(Math.max(Math.abs(w[0]),Math.abs(w[1]))<1e-13)return [1/Math.sqrt(e),0];const d=Math.sqrt(diag(w,e,f,g));return [w[0]/d,w[1]/d];
}
function prepare(M,shape,chart,chartOpts,metric,o){
 const Q=M.rows[0].e.length,L=M.rows.at(-1).s,ft=new FFT(Q),basis=S.controls(L,o.k,o.j),chartB=S.controls(L,chartOpts.k,1),nc=basis.d,ctrl=basis.n;
 const phi=Array.from({length:Q},(_,j)=>2*Math.PI*j/Q),ang=phi.map(t=>basis.angular(t)),past=phi.map(t=>M.model.angular(t)),sn=phi.map(Math.sin),cs=phi.map(Math.cos);
 const chip=(s,p)=>{let v=s,vs=1,vp=0,hs=0,hp=1;
 for(const [ii,f,df] of chartB.radial(s))for(let j=1;j<=chartOpts.j;j++){const n=3*j,c=Math.cos(n*p),b=Math.sin(n*p),i=ii/chartB.d*(2*chartOpts.j)+2*j-2,ev=chart.z[i],hv=chart.z[i+1];
 v+=f*c*ev;vs+=df*c*ev;vp-=n*f*b*ev;hs+=df*b*hv;hp+=n*f*c*hv;}return [v,vs,vp,hs,hp];};
 const rid=new Set(Array.from({length:o.cloudRings+1},(_,i)=>M.rows.reduce((b,r,j)=>Math.abs(r.s-L*i/o.cloudRings)<Math.abs(M.rows[b].s-L*i/o.cloudRings)?j:b,0)));
 const rr=M.rows.map((r,i)=>{const integr=ft.op(r.e.map(k=>Q*k.w-1),-1),rad=basis.radial(r.s),base=M.model.apply(shape),points=r.y.map(y=>y.map(x=>x.slice()));base(r.s,L,phi,points);
 const a=r.e.map((m,j)=>{const p=phi[j]+integr[j]-integr[0],t=chip(r.s,p),[A,B,,,K]=metric(t[0]),
 ps=m.ds/m.dq,pq=1/m.dq,v1=t[1]+t[2]*ps,v2=t[2]*pq,q1=t[3]+t[4]*ps,q2=t[4]*pq,
 E=A*v1*v1+B*q1*q1,F=A*v1*v2+B*q1*q2,G=A*v2*v2+B*q2*q2,I=[E,F,G,E*G-F*F];
 const jets=m.base.map(v=>v.slice());
 for(const [ix,f,df,dd] of r.rad)for(let k=0;k<M.model.d-2;k++){const w=shape[ix+k],v=past[j][k];
  for(let u=0;u<3;u++){jets[0][u]+=w*df*v[u];jets[1][u]+=w*f*v[3+u];jets[2][u]+=w*dd*v[u];jets[3][u]+=w*df*v[3+u];jets[4][u]+=w*f*v[6+u];}}
 const par=((p%(2*Math.PI/3))+2*Math.PI/3)%(2*Math.PI/3),fq=Math.min(par,2*Math.PI/3-par),bin=Math.min(o.rb-1,Math.floor(r.s/L*o.rb))*o.qb+Math.min(o.qb-1,Math.floor(3*fq/Math.PI*o.qb));
 return {p,I,K,jets,bin};});
 return {s:r.s,a,rad,i,cloud:rid.has(i),point:points.map(v=>v[0])};});
 const c=Caps.input,cap=[];let capC=0;
 for(const [p,sc,l,sign,h] of [[c.N,o.north,1,1,0],[c.S,o.south,c.lambda,-1,c.H]]){
  const g=Pol.run({C:p[0],b0:p[1],S:sc,Q,steps:o.steps,cloud:true,meshRings:o.cloudRings});
  capC=Math.max(capC,g.actualC/l);for(const a of g.cloud)for(const x of a)cap.push([l*x[0],l*x[1],h+sign*l*x[2]]);
 }
 const anchor=[];for(const j of [0,Q/2])for(const comp of [0,2]){const v=zeros(ctrl);for(const [st,b] of basis.radial(chart.mark[0]))for(let i=0;i<nc;i++)v[st+i]=b*ang[j][i][comp];anchor.push(v);}
 function pos(r,j,v){const a=ang[j],X=r.point[j],p=[0,0,0];for(let i=0;i<nc;i++)for(let k=0;k<3;k++)p[k]+=v[i]*a[i][k];return [X[0]+cs[j]*p[0]-sn[j]*p[1],X[1]+sn[j]*p[0]+cs[j]*p[1],X[2]+p[2]];}
 function jets(r,j,V){const a=ang[j],z=r.a[j].jets.map(v=>v.slice());
 for(let i=0;i<nc;i++){const y=a[i],f=V[0][i],d=V[1][i],dd=V[2][i];for(let k=0;k<3;k++){z[0][k]+=d*y[k];z[1][k]+=f*y[3+k];z[2][k]+=dd*y[k];z[3][k]+=d*y[3+k];z[4][k]+=f*y[6+k];}}
 return z;}
 function geometry(r,j,V){
 const [u,q,ss,sq,qq]=jets(r,j,V),E=dot(u,u),F=dot(u,q),G=dot(q,q),c=cross(u,q),d=dot(c,c),normal=c.map(v=>v/Math.sqrt(d)),
 l=dot(normal,ss),m=dot(normal,sq),n=dot(normal,qq),a=r.a[j],I=a.I,lambda=eig(E,F,G,...I),kap=eig(l,m,n,E,F,G);
 return {u,q,ss,sq,qq,E,F,G,d,normal,l,m,n,I,lambda,kap,ga:(l*n-m*m)/I[3]-a.K};
 }
 const bins=o.rb*o.qb;
 function evaluate(x,linear=false){
 const rows=[],all=cap.slice(),tags=[],Vs=[],active=Array.from({length:3},()=>Array(bins)),max=[0,0,0],where=[],keep=(k,b,t)=>{const prev=active[k][b];if(!prev||prev.val<t.val)active[k][b]=t;
 if(t.val>max[k]){max[k]=t.val;where[k]=[rr[t.i].s,t.j,Q];}};
 for(const r of rr){const V=[zeros(nc),zeros(nc),zeros(nc)];for(const [st,b,d,dd] of r.rad)for(let i=0;i<nc;i++){V[0][i]+=x[st+i]*b;V[1][i]+=x[st+i]*d;V[2][i]+=x[st+i]*dd;}Vs.push(V);
  if(r.cloud)for(let j=0;j<Q;j++){all.push(pos(r,j,V[0]));tags.push([r,j]);}
  for(let j=0;j<=Q/2;j++){const u=geometry(r,j,V),b=r.a[j].bin;
   for(let k=0;k<2;k++){const g=u.lambda[k]-1,c=u.kap[k];keep(0,b,{i:r.i,j,k,sign:Math.sign(g),val:Math.abs(g)});keep(1,b,{i:r.i,j,k,sign:Math.sign(c),val:Math.abs(c)});}
   keep(2,b,{i:r.i,j,sign:Math.sign(u.ga),val:Math.abs(u.ga)});}
 }
 const box=D.diameter(all),sites=box.witness.map(x=>tags[all.indexOf(x)-cap.length]),dir=box.witness[0].map((v,i)=>(v-box.witness[1][i])/box.D);let loss=0;
 const row=(v,w,a,label)=>{loss+=w*v*v;if(linear)rows.push({v,w,a,label});};
 for(const [kind,block] of active.entries())for(const rec of block){if(!rec)continue;const {i,j,k,sign,val}=rec,target=[o.gram,o.curv,o.gauss][kind],exc=Math.max(0,val-target);
  if(!exc)continue;const w=[o.gw,o.cw,o.kw][kind]/bins+(val===max[kind]?[o.gmax,o.cmax,o.kmax][kind]:0);
  let g;if(linear){
   const r=rr[i],u=geometry(r,j,Vs[i]),{E,F,G,d,normal,l,m,n,I,ss,sq,qq}=u;
   g=zeros(ctrl);
   const wv=kind===0?vector(u.lambda[k],E,F,G,...I):kind===1?vector(u.kap[k],l,m,n,E,F,G):null;
   let c1=0,c2=0,ax,ay,az;
   if(kind===0){[c1,c2]=wv;ax=u.u.map((x,j)=>2*(c1*x+c2*u.q[j]));}
   else if(kind===1){[c1,c2]=wv;const T=u.u.map((x,j)=>c1*x+c2*u.q[j]),D=ss.map((x,j)=>c1*c1*x+2*c1*c2*sq[j]+c2*c2*qq[j]),
    f=dot(D,u.u),h=dot(D,u.q),a=(G*f-F*h)/d,b=(E*h-F*f)/d;
    ax=normal.map((x,j)=>-a*x-2*u.kap[k]*c1*T[j]);ay=normal.map((x,j)=>-b*x-2*u.kap[k]*c2*T[j]);}
   else {const Z=ss.map((x,j)=>n*x-2*m*sq[j]+l*qq[j]),e=dot(Z,u.u),f=dot(Z,u.q);ax=(G*e-F*f)/d;ay=(E*f-F*e)/d;}
   for(const [st,b,db,ddb] of r.rad)for(let i=0;i<nc;i++){const a=ang[j][i];let z=0;for(let v=0;v<3;v++){
    if(kind===0)z+=ax[v]*(c1*db*a[v]+c2*b*a[v+3]);
    else if(kind===1)z+=ax[v]*db*a[v]+ay[v]*b*a[v+3]+normal[v]*(c1*c1*ddb*a[v]+2*c1*c2*db*a[v+3]+c2*c2*b*a[v+6]);
    else z+=normal[v]*((n*ddb-ax*db)*a[v]+(-2*m*db-ay*b)*a[v+3]+l*b*a[v+6])/I[3];
   }g[st+i]=sign*z;}
  }row(exc,w,g,['gram','curvature','gauss'][kind]);
 }
 const excess=Math.max(0,box.D-o.diam);if(excess){let g;if(linear){g=zeros(ctrl);for(let j=0;j<2;j++){if(!sites[j])continue;const [r,k]=sites[j];for(const [st,b] of r.rad)for(let i=0;i<nc;i++){const a=ang[k][i],v=[cs[k]*a[0]-sn[k]*a[1],sn[k]*a[0]+cs[k]*a[1],a[2]];g[st+i]+=(j?-1:1)*b*dot(dir,v);}}}row(excess,o.dw,g,'diameter');}
 return {rows,loss,max,where,D:box.D,sites:sites.map(s=>s?[s[0].s,s[1],Q]:null),C:Math.max(capC,max[1]),capC,CD:Math.max(capC,max[1])*box.D,cloud:all.length};
 }
 return {evaluate,basis,anchor,n:ctrl};
}
module.exports={prepare};