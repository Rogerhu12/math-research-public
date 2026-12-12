'use strict';
const bridge=require('./r940_bend_the_whole_middle_axis_of_a_round_bridge_in_space_and_swing_both_complete_rigid_Hu_arms.js');
const geometry=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
const previous=require('./r940_compare_the_two_open_mouths_of_the_Hu_screw_patch_with_a_short_material_path.js');

function matchNonplanarMiddleWorlds(makeWorld,op={}){
 const r=.276,a=.355,w=.275,el=.000025,nc=10,axis=[0,1,0],cache=new Map();
 function phase(t){if(!cache.has(t))cache.set(t,makeWorld(t));return cache.get(t);}
 // The v variable is transverse arclength. The fitted arrays displace both longitudinal and transverse coordinates in physical length.
 function modes(s,theta){
  const u=s/a,z=Math.max(0,1-u*u),v=(a-Math.abs(s))/.005;
  const ev=Math.max(0,Math.min(1,v)),sm=ev**3*(10-15*ev+6*ev*ev),ds=ev>0&&ev<1?-Math.sign(s)*a/.005*30*ev*ev*(1-ev)**2:0;
  const p=z*sm,pu=-2*u*sm+z*ds;
  const spec=[[0,0,0],[1,0,0],[0,1,0],[0,1,1],[1,1,0],[1,1,1],[0,2,0],[0,2,1],[1,2,0],[1,2,1]];
  return spec.map(([j,k,c])=>{const b=j?u*p:p,bs=(j?p+u*pu:pu)/a,v=k*theta,co=k===0?1:c?Math.sin(v):Math.cos(v),dv=k*(c?Math.cos(v):-Math.sin(v))/r;return [b*co,bs*co,b*dv];});
 }
 function world(t,s,theta,coef){
  const B=modes(s,theta),A=[0,0,0],U=[0,0,0];
  for(let i=0;i<nc;i++)for(let j=0;j<3;j++){A[j]+=coef[i]*B[i][j]*t;U[j]+=coef[nc+i]*B[i][j]*t;}
  const sr=s+A[0],th=theta+U[0]/r,side=sr<0?-1:1;
  if(coef[2*nc]===0&&!op.coordinates){
   const d=.006,den=a-d/2,y=Math.abs(sr),e=(a-y)/d;
   const f=y<a-d?y/den:1-d*e**4*(2.5-3*e+e*e)/den,df=y<a-d?1/den:e**3*(10-15*e+6*e*e)/den;
   const al=-.10*t*f,be=.08*t*f*(1-f),bep=.08*t*(1-2*f)*df,qq=side*th+.96*t*f-be;
   const J=1-r*(-.10*t*df*Math.cos(qq)+Math.sin(al)*bep*Math.sin(qq)),hh=r*(.96*t*df+(Math.cos(al)-1)*bep);
   const ss=J*(1+A[1]),sv=J*A[2],ws=hh*(1+A[1])+U[1],wv=hh*A[2]+1+U[2];
   return {g:[ss*ss+ws*ws,ss*sv+ws*wv,sv*sv+wv*wv]};
  }
  const vals=phase(t).at(side,Math.abs(sr),th),X=vals[0],Xs=vals[1].map(x=>x*side),Xv=vals[2].map(x=>x/r);
  const m=Math.abs(X[0])/w,q=Math.max(0,1-m*m),h=el*t*coef[2*nc],der=h*q**3*(1-9*m*m),dy=h*X[0]*q**4;
  const wS=Xs.map((x,j)=>x+axis[j]*der*Xs[0]),wV=Xv.map((x,j)=>x+axis[j]*der*Xv[0]);
  const S=wS.map((x,j)=>x*(1+A[1])+wV[j]*U[1]),V=wS.map((x,j)=>x*A[2]+wV[j]*(1+U[2])),dot=(x,y)=>x.reduce((z,v,j)=>z+v*y[j],0);
  return {p:X.map((x,i)=>x+dy*axis[i]),g:[dot(S,S),dot(S,V),dot(V,V)]};
 }
 function eig(g,h){const D=h[0]*h[2]-h[1]**2,d=g[0]*g[2]-g[1]**2,tr=(h[2]*g[0]+h[0]*g[2]-2*h[1]*g[1])/D;return (Math.abs(tr-2)+Math.sqrt(Math.max(0,tr*tr-4*d/D)))/2;}
 const zero=Array(2*nc+1).fill(0);
 function sample(n,m,times,shift){
  const pp=[],k=2*Math.PI;for(let i=0;i<n;i++)for(let j=0;j<m;j++)pp.push([a*(2*(i+shift)/n-1),k*(j+shift)/m]);
  return pp;
 }
 function price(params,sites,ts){let high=0,bad=null;
  for(const [s,theta] of sites){
   const g1=world(1,s,theta,params).g,h=[(1+g1[0])/2,g1[1]/2,(1+g1[2])/2];
   for(const t of ts){const e=eig(t===0?[1,0,1]:t===1?g1:world(t,s,theta,params).g,h);
    if(e>high){high=e;bad=[s,theta,t];}}
  }
  return {high,bad};
 }
 function trust(params){const left=params.slice(0,nc),right=params.slice(nc,2*nc),row=c=>c.reduce((z,v,i)=>z+Math.abs(v)*((i===1||i===4||i===5||i===8||i===9?1:0)/a+10/a+2/r),0);return Math.max(row(left),row(right));}
 return {world,price,trust,zero,sample};
}

function minimiseTrueMiddlePeak(F){
 const vec=Array(21).fill(0),mix=(x,y,g)=>x.map((v,i)=>v+g*y[i]),sites=F.sample(41,64,null,.382),fine=F.sample(55,82,null,.549),hist=[];
 const a=.355;for(const s of [-.3525,-.350,-.349,-.348,-.347,-.34,-.325,-.3,-.28,-.26,0,.28,.3,.325,.34,.347,.348,.349,.350,.3525])for(let j=0;j<66;j++)sites.push([s,j*2*Math.PI/66]);
 function pressures(z,pg){const u=[];
  for(const [s,t] of pg){
   const p=F.world(1,s,t,z).g,tr=p[0]+p[2],dt=p[0]*p[2]-p[1]**2,ds=Math.sqrt(Math.max(0,tr*tr-4*dt)),hi=(tr+ds)/2,lo=dt/hi;
   u.push((hi-1)/(hi+1),(1-lo)/(1+lo));
  }
  return u;
 }
 const p0=pressures(vec,sites),h0=Math.max(...p0);let best=h0;
 for(const step of [.0015,.001,.0005,.00025]){
  const v=pressures(vec,sites),high=Math.max(...v),thr=high-.010;
  const ix=v.map((x,i)=>x>=thr?i:-1).filter(i=>i>=0),nodes=[...new Set(ix.map(i=>i>>1))],sub=nodes.map(i=>sites[i]),ix2=ix.map(i=>2*nodes.indexOf(i>>1)+i%2),crit=ix.map(i=>v[i]);
  const grad=ix.map(()=>new Float64Array(20));
  for(let j=0;j<20;j++){const delta=Array(21).fill(0);delta[j]=1e-6;const v1=pressures(mix(vec,delta,1),sub),v2=pressures(mix(vec,delta,-1),sub);for(let i=0;i<ix.length;i++)grad[i][j]=step*(v1[ix2[i]]-v2[ix2[i]])/2e-6;}
  const w=new Float64Array(ix.length).fill(1/ix.length),mean=new Float64Array(20),sums=new Float64Array(20);
  for(let it=0;it<1800;it++){
   const ava=1/(it+1);mean.fill(0);
   for(let i=0;i<w.length;i++)for(let j=0;j<20;j++)mean[j]+=w[i]*grad[i][j];
   const x=Array.from(mean,m=>Math.max(-1,Math.min(1,-m/.00035)));
   for(let j=0;j<20;j++)sums[j]+=ava*(x[j]-sums[j]);
   let total=0;
   for(let i=0;i<w.length;i++){let val=crit[i]-high;for(let j=0;j<20;j++)val+=grad[i][j]*x[j];w[i]*=Math.exp(Math.max(-20,Math.min(20,60*val)));total+=w[i];}
   for(let i=0;i<w.length;i++)w[i]/=total;
  }
  let chosen=null;
  for(const gain of [1,.5,.25,.125]){const y=vec.map((v,j)=>j<20?Math.round((v+gain*step*sums[j])*1e8)/1e8:0);if(F.trust(y)>.91)continue;const h=Math.max(...pressures(y,sites));if(h<best){best=h;chosen=y;}}
  if(chosen)chosen.forEach((v,j)=>vec[j]=v);const validation=F.price(vec,fine,[0,.25,.5,.75,1]);sites.push(validation.bad.slice(0,2));hist.push([step,high,crit.length,best,validation.high]);
 }
 const dense=F.sample(72,96,null,.703),all=[0,.125,.25,.375,.5,.625,.75,.875,1],results=[];
 for(const h of [-1,0,1]){const v=vec.slice();v[20]=h;results.push({h,price:F.price(v,dense,all),active:F.price(v,sites,all)});}
 return {coefficients:vec,chartDerivativeBound:F.trust(vec),history:hist,coarseOriginal:h0,denseOriginal:F.price(F.zero,dense,all),results};
}

function certifyUnplanarWorld(g,profile,coef){
 const p=profile(g,100,4,10,97,true),{I,Q,add,sub,mul,div,neg,sq,root,one,pi,scale}=g,si=x=>p.trig(x,false),co=x=>p.trig(x,true),a=Q(355,1000),d=Q(6,1000),r=Q(276,1000),den=sub(a,div(d,I(2))),s=Q(5,100),e=Q(-25,1e6),width=Q(275,1000),z=sub(one,sq(div(s,a)));
 const cfg=[[0,0,0],[1,0,0],[0,1,0],[0,1,1],[1,1,0],[1,1,1],[0,2,0],[0,2,1],[1,2,0],[1,2,1]],c=coef.map(x=>Q(Math.round(x*1e8),1e8));
 const X=(theta)=>{
  let y=s,t=theta;
  for(let i=0;i<10;i++){const [j,k,h]=cfg[i],b=mul(j?mul(div(s,a),z):z,k?(h?si:co)(scale(theta,k)):one);y=add(y,mul(c[i],b));t=add(t,div(mul(c[i+10],b),r));}
  function angles(x){const f=div(x,den),al=mul(Q(-1,10),f),be=mul(mul(Q(8,100),f),sub(one,f)),q=sub(mul(Q(96,100),f),be);return [al,be,q];}
  const mid=[I(0),I(0),I(0)],N=200,du=div(y,I(N));
  for(let i=0;i<N;i++){const u=[scale(du,i)[0],scale(du,i+1)[1]],[al,be]=angles(u),T=[co(al),mul(si(al),co(be)),mul(si(al),si(be))];for(let j=0;j<3;j++)mid[j]=add(mid[j],mul(du,T[j]));}
  const [al,be,q]=angles(y),w=add(q,t),ca=co(al),sa=si(al),cb=co(be),sb=si(be),cw=co(w),sw=si(w),V=[neg(mul(sa,cw)),sub(mul(mul(ca,cb),cw),mul(sb,sw)),add(mul(mul(ca,sb),cw),mul(cb,sw))],P=V.map((x,i)=>add(mid[i],mul(r,x)));
  const u=div(P[0],width),v=sub(one,sq(u));if(v[0]<=0)throw Error('chosen witness is outside the polynomial part of the global shear');P[1]=add(P[1],mul(mul(e,P[0]),sq(sq(v))));return P;
 };
 const X0=X(I(0)),[a1,b1,c1]=[3,6,8].map(j=>X(mul(pi,Q(2*j,9))).map((v,i)=>sub(v,X0[i]))),cr=(i,j)=>sub(mul(b1[i],c1[j]),mul(b1[j],c1[i])),volume=add(add(mul(a1[0],cr(1,2)),mul(a1[1],cr(2,0))),mul(a1[2],cr(0,1)));
 const R=Q(270259,1e6),lip=Q(25,1e6),gmax=div(add(root(add(I(4),sq(lip))),lip),I(2)),newR=div(R,mul(sq(gmax),add(gmax,div(mul(mul(R,I(48)),lip),width))));
 if(volume[0]<=0||newR[0]<=.268737)throw Error('the true jet release or its whole tube was not enclosed');
 return {sixTimesSignedTetrahedronVolume:volume,certifiedRollingRadiusLower:newR[0]};
}

function boundReleasedBridgeE(coef,error=.42,maxBoxes=300000,part=0,parts=8){
 const a=.355,r=.276,den=a-.003,scaleI=(u,x)=>x>=0?pad(u[0]*x,u[1]*x):pad(u[1]*x,u[0]*x),K=x=>pad(x,x),pad=(lo,hi)=>{const e=1e-14*(1+Math.max(Math.abs(lo),Math.abs(hi)));return [lo-e,hi+e]},add=(u,v)=>pad(u[0]+v[0],u[1]+v[1]),sub=(u,v)=>pad(u[0]-v[1],u[1]-v[0]),mul=(a,b)=>{const p=a[0]*b[0],q=a[0]*b[1],r=a[1]*b[0],s=a[1]*b[1];return pad(Math.min(p,q,r,s),Math.max(p,q,r,s));},sq=u=>pad(u[0]*u[1]<=0?0:Math.min(u[0]*u[0],u[1]*u[1]),Math.max(u[0]*u[0],u[1]*u[1])),abs=u=>u[0]>=0?u:u[1]<=0?[-u[1],-u[0]]:[0,Math.max(-u[0],u[1])],sg=u=>u[0]>=0?K(1):u[1]<=0?K(-1):[-1,1],clip=(w,a,b)=>[Math.min(b,Math.max(a,w[0])),Math.min(b,Math.max(a,w[1]))],I=K(1),Z=K(0),PI=3.141592653589793;
 function trig(q,c=false){
  const m=(q[0]+q[1])/2,k=Math.round(m/(PI/2)),y=m-k*(PI/2),flip=((k+(c?1:0))%4+4)%4;
  let term=(flip&1)?1:y,value=term;const y2=y*y;
  for(let j=1;j<=9;j++){const d=2*j+((flip&1)?0:1);term*=-y2/(d*(d-1));value+=term;}
  if(flip>1)value=-value;const rad=(q[1]-q[0])/2+1e-12;
  return [Math.max(-1,value-rad),Math.min(1,value+rad)];
 }
 const spec=[[0,0,0],[1,0,0],[0,1,0],[0,1,1],[1,1,0],[1,1,1],[0,2,0],[0,2,1],[1,2,0],[1,2,1]];
 const sm=x=>x*x*x*(10-15*x+6*x*x),smD=x=>30*x*x*(1-x)*(1-x),prim=x=>x**4*(2.5-3*x+x*x);
 function ramp(x){return pad(sm(x[0]),sm(x[1]));}
 function chart(s,theta){
  const u=scaleI(s,1/a),z=clip(sub(I,sq(u)),0,1),e=clip(scaleI(sub(K(a),abs(s)),200),0,1),smooth=ramp(e),de=pad(Math.min(smD(e[0]),smD(e[1])),e[0]<=.5&&e[1]>=.5?1.875:Math.max(smD(e[0]),smD(e[1]))),p=mul(z,smooth),pu=add(scaleI(mul(u,smooth),-2),scaleI(mul(mul(sg(s),de),z),-a*200));
  const A=[Z,Z,Z],U=[Z,Z,Z];for(let i=0;i<10;i++){const [j,k,h]=spec[i],v=scaleI(theta,k),co=k?trig(v,!h):I,dv=k?scaleI(trig(v,!!h),k*(h?1:-1)/r):Z;
   const b=j?mul(u,p):p,bs=scaleI(j?add(p,mul(u,pu)):pu,1/a),q=[mul(b,co),mul(bs,co),mul(b,dv)];
   for(let u=0;u<3;u++){A[u]=add(A[u],mul(K(coef[i]),q[u]));U[u]=add(U[u],mul(K(coef[i+10]),q[u]));}
  }return {s,theta,A,U};
 }
 function frame(z,t){
  if(t[0]===0&&t[1]===0)return [I,Z,I];
  const {s,theta,A,U}=z,y=add(s,mul(t,A[0])),th=add(theta,scaleI(mul(t,U[0]),1/r)),ab=clip(abs(y),0,a);
  const f0=x=>x<a-.006?x/den:1-.006*prim((a-x)/.006)/den;
  const f=pad(f0(ab[0]),f0(ab[1])),df=scaleI(ramp(clip(scaleI(sub(K(a),ab),1/.006),0,1)),1/den),al=scaleI(mul(t,f),-.1),be=scaleI(mul(mul(t,f),sub(I,f)),.08),bep=scaleI(mul(mul(t,sub(I,scaleI(f,2))),df),.08);
  const psi=sub(scaleI(mul(t,f),.96),be),ct=trig(th,true),st=trig(th),sgn=sg(y),cp=trig(psi,true),sp=trig(psi),cqq=sub(mul(ct,cp),mul(mul(sgn,st),sp)),sqq=add(mul(mul(sgn,st),cp),mul(ct,sp));
  const J=sub(I,scaleI(add(scaleI(mul(mul(t,df),cqq),-.1),mul(mul(trig(al),bep),sqq)),r));
  const h=scaleI(add(scaleI(mul(t,df),.96),mul(sub(trig(al,true),I),bep)),r);
  const J11=add(I,mul(t,A[1])),J12=mul(t,A[2]),J21=mul(t,U[1]),J22=add(I,mul(t,U[2]));
  const ux=mul(J,J11),uy=add(mul(h,J11),J21),vx=mul(J,J12),vy=add(mul(h,J12),J22);
  return [add(sq(ux),sq(uy)),add(mul(ux,vx),mul(uy,vy)),add(sq(vx),sq(vy))];
 }
 const gapLo=(1-error)*1.000051,gapHi=(1+error)/1.000051;
 const pos=(q)=>q[0][0]>0&&q[2][0]>0&&sub(mul(q[0],q[2]),sq(q[1]))[0]>0;
 function pass(box){const z=chart(box[0],box[1]),g=frame(z,box[2]),end=frame(z,[1,1]),b=end.map((x,i)=>scaleI(i===1?x:add(I,x),.5));
  return pos(g.map((x,i)=>sub(x,scaleI(b[i],gapLo))))&&pos(g.map((x,i)=>sub(scaleI(b[i],gapHi),x)));
 }
 const pending=[];
 for(const side of [-1,1])for(const u of [[0,a-.006],[a-.006,a-.005],[a-.005,a]])for(let j=0;j<4;j++){const y=[side*u[0],side*u[1]].sort((p,q)=>p-q);pending.push([pad(...y),pad(2*PI*(part+j/4)/parts,2*PI*(part+(j+1)/4)/parts),[0,1],0]);}
 let visited=0,leaves=0,maxDepth=0;while(pending.length&&visited<maxBoxes){const x=pending.pop();visited++;if(pass(x)){leaves++;continue;}const dims=[(x[0][1]-x[0][0])/.17,(x[1][1]-x[1][0])/1.7,(x[2][1]-x[2][0])/.45];let k=dims.indexOf(Math.max(...dims));if(x[3]>59)throw Error('unresolved interior at '+JSON.stringify(x));const mid=(x[k][0]+x[k][1])/2,b1=x.slice(),b2=x.slice();b1[k]=[x[k][0],mid];b2[k]=[mid,x[k][1]];b1[3]=b2[3]=x[3]+1;maxDepth=Math.max(maxDepth,b1[3]);pending.push(b1,b2);}
 return {part,parts,error,visited,leaves,maxDepth,remaining:pending.length};
}

const realCoefficients=[0.00000108,-0.00082348,3.7e-7,0.00046024,0.00083302,-0.00000256,-0.00000293,-0.00053241,-0.00013308,-7.8e-7,-0.00000233,0.00074631,8.8e-7,-0.00038886,-0.00079309,0.00000367,0.00000287,0.0003905,0.00017897,-4.9e-7,0];
realCoefficients[20]=-1;
function directed(){return certifyUnplanarWorld(geometry(100,0,true),previous,realCoefficients);}
module.exports={realCoefficients,directed,matchNonplanarMiddleWorlds,boundReleasedBridgeE};
if(require.main===module){
 const op=process.argv[2];
 const p=matchNonplanarMiddleWorlds(bridge.makeSpatialHuBridge);
 if(op==='--fit')console.log(JSON.stringify(minimiseTrueMiddlePeak(p),null,2));
 else if(op==='--cover')console.log(JSON.stringify(boundReleasedBridgeE(realCoefficients,Number(process.argv[3]||.412),Number(process.argv[4]||800000),Number(process.argv[5]||0),Number(process.argv[6]||8)),null,2));
 else if(op==='--phase')console.log(JSON.stringify(matchNonplanarMiddleWorlds(bridge.makeSpatialHuBridge,{coordinates:true}).world(Number(process.argv[3]),Number(process.argv[4]),Number(process.argv[5]),realCoefficients),null,2));
 else console.log(JSON.stringify(directed(),null,2));
}
