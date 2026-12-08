'use strict';
const U=require('./c2_exact_caps_r1436_unit_bridge'),D=require('./c2_exact_caps_r1436_donor'),Cap=require('./circle_front/explicit_flexible_cap');
const pi=Math.PI,dot=(a,b)=>a.reduce((x,v,i)=>x+v*b[i],0),norm=v=>Math.hypot(...v),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],mean=a=>a.reduce((s,v)=>s+v,0)/a.length,vec=()=>[0,0,0];
function ops(Q){
 const d1=[],d2=[],prim=[];for(let i=0;i<Q;i++){const t=pi*i/Q,z=i%2?-1:1;
  d1.push(i?.5*z/Math.tan(t):0);d2.push(i?-.5*z/Math.sin(t)**2:-(Q*Q+2)/12);
  let p=0;for(let j=1;j<Q/2;j++)p+=2*Math.sin(2*j*t)/(Q*j);prim.push(p);}
 return {d1,d2,prim};}
function geom(obs,x,nu,H,K,at,tau=.9,lam=.55){const h=dot(x,nu),s=lam*nu[0]*(x[0]-tau*nu[0])+nu[1]*(x[1]-tau*nu[1])+nu[2]*(x[2]-tau*nu[2]),c=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K)),r=norm(x);
 if(![c,r,h,s].every(Number.isFinite))throw Error('nonfinite geometry');if(c>obs.C){obs.C=c;obs.whereC=at;}if(r>obs.R){obs.R=r;obs.whereR=at;}obs.support=Math.min(obs.support,h);obs.offset=Math.min(obs.offset,s);}
function sample(y,item,spec,o,Q,N,controls){const jets=[];
 for(let i=0;i<Q;i++){const q=2*pi*i/Q,t=item.phase,b=U.ray(y,item.rows[i],t,q,o,controls?controls(t):[]).grid(U.coeffAt(spec.all,t,q),N);jets.push(b.jet);}return jets;}
function rawSlice(jets,n,op){const Q=jets.length;
 const p=Array.from({length:Q},(_,i)=>{const [x,u,b]=jets[i][n],v=vec(),t=vec(),c=vec();for(let j=0;j<Q;j++){
  const z=jets[j][n],k=(i-j+Q)%Q;for(let l=0;l<3;l++){v[l]+=op.d1[k]*z[0][l];t[l]+=op.d1[k]*z[1][l];c[l]+=op.d2[k]*z[0][l];}}
  const speed=norm(v);if(!(speed>1e-7))throw Error('regular circumferential velocity required');const tx=v.map(z=>z/speed),vs=dot(t,tx),tc=dot(tx,c),tq=c.map((z,k)=>(z-tc*tx[k])/speed);
  return {x,u,b,v,t,c,speed,vs,acc:(dot(t,t)-vs*vs)/speed-dot(tq,b)};});
 return {p,r:mean(p.map(v=>v.speed)),rp:mean(p.map(v=>v.vs)),rpp:mean(p.map(v=>v.acc)),mx:mean(p.map(v=>v.x[0])),mp:mean(p.map(v=>v.u[0])),mpp:mean(p.map(v=>v.b[0]))};}
function align(axis,vals,Q){const period=2*pi,out=[];let k=0;
 function node(j){return axis[(j+Q)%Q]+(j<0?-period:j>=Q?period:0);}
 for(let i=0;i<Q;i++){const t=period*i/Q;while(k+1<Q&&axis[k+1]<t)k++;let a=[0,0,0];for(let j=k-1;j<=k+2;j++){let l=1;for(let h=k-1;h<=k+2;h++)if(h!==j)l*=(t-node(h))/(node(j)-node(h));for(let z=0;z<3;z++)a[z]+=l*vals[(j+Q)%Q][z];}out.push(a);}return out;}
function movie(y,item,spec,o,Q,N,op,base=null,controls=null){const jets=sample(y,item,spec,o,Q,N,controls),report={t:item.phase,G:0,E:0,F:0,hoop:0,C:0,R:0,support:Infinity,offset:Infinity,minDet:Infinity,minClock:Infinity,maxScale:0,edgeScaleJet:0,rawArcSeam:0},data=[];
 const pi2=2*pi,t=item.phase,[A,u,rB,W,o0,o2,o4]=y,d=1-2*t,k=1-u*u,k0=(2*u*k/rB)**2;
 for(let n=0;n<=N;n++){const z=rawSlice(jets,n,op),b=base?base[n]:z,l=b.r/z.r,ls=(b.rp-l*z.rp)/z.r,lss=(b.rpp-l*z.rpp-2*ls*z.rp)/z.r;
  const phi=Array.from({length:Q},(_,i)=>2*pi*i/Q),f=z.p.map(s=>s.speed/z.r-1),fs=z.p.map(s=>s.vs/z.r-s.speed*z.rp/(z.r*z.r));
  function int(a){let x=Array.from({length:Q},(_,i)=>a.reduce((v,w,j)=>v+w*op.prim[(i-j+Q)%Q],0)),at=x[0];return x.map(v=>v-at);}
  let P=int(f),Ps=int(fs),coords=phi.map((q,i)=>q+P[i]),values=[];for(let i=0;i<Q;i++){if(!((i?coords[i]-coords[i-1]:2*pi+coords[0]-coords.at(-1))>0))throw Error('folded sampled arc');}
  report.maxScale=Math.max(report.maxScale,Math.abs(l-1));if(n===0||n===N){report.edgeScaleJet=Math.max(report.edgeScaleJet,Math.abs(l-1),Math.abs(ls),Math.abs(lss));report.rawArcSeam=Math.max(report.rawArcSeam,...P.map(Math.abs),...Ps.map(Math.abs));}
  let V=vec();
  for(let i=0;i<Q;i++){const s=z.p[i],Y=vec(),Ys=vec(),Yss=vec(),Yq=s.v.map(v=>v*l),Yqq=s.c.map(v=>v*l),Ysq=s.t.map((v,j)=>v*l+ls*s.v[j]),aq=s.speed/z.r;
   for(let j=0;j<3;j++){const m=j?0:z.mx,mp=j?0:z.mp,mpp=j?0:z.mpp;
    Y[j]=m+l*(s.x[j]-m);Ys[j]=mp+l*(s.u[j]-mp)+ls*(s.x[j]-m);Yss[j]=mpp+l*(s.b[j]-mpp)+2*ls*(s.u[j]-mp)+lss*(s.x[j]-m);}
   const E=dot(Ys,Ys),F=dot(Ys,Yq),G=dot(Yq,Yq),nv=cross(Ys,Yq),det=dot(nv,nv);if(!(det>1e-9))throw Error('degenerate true surface');const nn=nv.map(x=>-x/Math.sqrt(det)),L=dot(nn,Yss),M=dot(nn,Ysq),T=dot(nn,Yqq),H=(G*L+E*T-2*F*M)/(2*det),K=(L*T-M*M)/det;
   geom(report,Y,nn,H,K,['shoulder',n/N,phi[i]],o.tau,o.lambda);
   const qs=-Ps[i]/aq,uq=Ys.map((v,j)=>v+qs*Yq[j]),vp=Yq.map(v=>v/aq);values.push([dot(uq,uq),dot(uq,vp),dot(vp,vp)]);
   report.minClock=Math.min(report.minClock,aq);report.minDet=Math.min(report.minDet,det/G);}
  const rows=align(coords,values,Q);
  if(base)for(let i=0;i<Q;i++){const [e,f,g]=rows[i],[E,F,G]=b.rows[i],a=e-E,b1=f-F,c=g-G,d=E*G-F*F,tt=(a*G+c*E-2*b1*F)/d,dd=(a*c-b1*b1)/d,v=Math.abs(tt/2)+Math.sqrt(Math.max(0,tt*tt/4-dd));
   if(v>report.G){report.G=v;report.whereG=[n/N,phi[i]];}report.E=Math.max(report.E,Math.abs(a)/E);report.F=Math.max(report.F,Math.abs(b1)/Math.sqrt(E*G));report.hoop=Math.max(report.hoop,Math.abs(c)/G);}
  data.push({r:z.r,rp:z.rp,rpp:z.rpp,rows});}
 for(let j=0;j<=N;j++)for(let i=0;i<Q/2;i++){const h=u*j/N,q=pi2*i/Q,p=Cap.point(A**d,h*Math.sin(q),h*Math.cos(q),k0),x=[o0+o2*d*d+o4*d**4+p.F[2],p.F[1],p.F[0]],no=[p.N[2],p.N[1],p.N[0]],c=p.principal;geom(report,x,no,(c[0]+c[1])/2,c[0]*c[1],['cap',j/N,q],o.tau,o.lambda);}
 for(let i=0;i<Q;i++){const r=item.rows[i];geom(report,r.X,r.N.map(x=>-x),r.n/2,0,['cylinder',0,phiSafe(i,Q)],o.tau,o.lambda);}
 return {data,report};}
function phiSafe(i,Q){return 2*pi*i/Q;}
function run(y,o,spec,{Q=96,N=56,nt=17}={},controls=null,emit=()=>{}){const hard=D.central({Q,times:Array.from({length:nt},(_,i)=>i/(nt-1))}),op=ops(Q),rows=[];let initial=null,D0=0;
 for(const item of hard.result){const a=movie(y,item,spec,o,Q,N,op,initial,controls);if(!initial){initial=a.data;D0=2*a.report.R;}rows.push({...a.report,CD0:a.report.C*D0});emit(rows.at(-1));}
 return {Q,N,nt,D0,mark:2.10375/D0,rows};}
module.exports={ops,geom,sample,rawSlice,align,movie,run};