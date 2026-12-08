'use strict';
const TAU=2*Math.PI,per=(v,n)=>((v%n)+n)%n,step=x=>x<=0?0:x>=1?1:1/(1+Math.exp(1/x-1/(1-x)));
const {supportTrace}=require('./polar_full_support');
function boundary(pre,J=24,M=1024){
 const info=supportTrace(pre),raw=info.rows,n=raw.length,ub=-pre.tip.p,span=1-ub,h=TAU/n;
 const phi=[],z=[],phq=[],zq=[];
 for(let i=0;i<n;i++){const row=raw[i],v=row.N,t=row.t,w=pre.tip.r*Math.hypot(pre.field.n[i],pre.field.m[i]);let f=Math.atan2(v[1],v[0]);if(i){const d=Math.atan2(Math.sin(f-phi[i-1]),Math.cos(f-phi[i-1]));if(!(d>0&&d<Math.PI))throw Error('normal longitude must advance in every resolved angular cell');while(f<phi[i-1]-1e-12)f+=TAU;}
 phi.push(f);z.push(v[2]);phq.push(w*(v[0]*t[1]-v[1]*t[0])/(v[0]**2+v[1]**2));zq.push(w*t[2]);}
 const final=Math.atan2(Math.sin(phi[0]-phi[n-1]),Math.cos(phi[0]-phi[n-1]));
 if(!(final>0&&Math.abs(phi[n-1]+final-phi[0]-TAU)<1e-10))throw Error('normal graph is not one positive full turn');
 let minPhi=Infinity;
 for(let i=0;i<n;i++){const j=(i+1)%n,sec=((j?phi[j]:phi[0]+TAU)-phi[i])/h,
  a=phq[i],b=6*sec-4*a-2*phq[j],c=3*(a+phq[j]-2*sec);let lower=Math.min(a,phq[j]);
  if(c>0){const t=-b/(2*c);if(t>0&&t<1)lower=Math.min(lower,a+t*(b+t*c));}
  if(!(lower>0))throw Error('longitude Hermite interpolant folds inside a cell');minPhi=Math.min(minPhi,lower);}
 const herm=(a,b,c,d,u)=>a*(1+2*u)*(1-u)**2+b*u*u*(3-2*u)+h*u*(1-u)*((1-u)*c-u*d);
 const ib=Array(J).fill(0),qb=Array(J).fill(0),data=[];let zmean=0;
 for(let j=0;j<M;j++){const f=TAU*j/M;let x=f;if(x<phi[0]-1e-12)x+=TAU;let lo=0,hi=n;
 while(hi-lo>1){const m=lo+hi>>1;if(x<phi[m])hi=m;else lo=m;}const v=hi%n,g=hi<n?phi[hi]:phi[0]+TAU;let a=0,b=1;
 for(let l=0;l<44;l++){const u=(a+b)/2;if(herm(phi[lo],g,phq[lo],phq[v],u)<x)a=u;else b=u;}
 const u=(a+b)/2,q=h*(lo+u),zz=herm(z[lo],z[v],zq[lo],zq[v],u),dq=q-x;zmean+=zz/M;data.push([dq,zz]);
 for(let k=0;k<J;k++){const m=2*k+2;qb[k]+=2*dq*Math.sin(m*f)/M;ib[k]-=2*zz*Math.cos(m*f)/(m*M);}}
 let zTail=0,qTail=0;for(let j=0;j<M;j++){let zz=ub,dq=0;for(let k=0;k<J;k++){const m=2*k+2,angle=m*TAU*j/M;zz-=m*ib[k]*Math.cos(angle);dq+=qb[k]*Math.sin(angle);}zTail=Math.max(zTail,Math.abs(zz-data[j][1]));qTail=Math.max(qTail,Math.abs(dq-data[j][0]));}
 return {ub,span,ib,qb,zmean,zTail,qTail,minPhi,rimR:pre.tip.r,rimK:pre.tip.K};
}
const jet=(v,d=0,dd=0)=>[v,d,dd],mul=(a,b)=>[a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]],sub=(a,b)=>a.map((v,j)=>v-b[j]),sc=(a,c)=>a.map(v=>c*v);
function basis(x,n){
 const a=jet(x,1),b=jet(1-x,-1),env=mul(mul(a,a),mul(b,b)),s=jet(2*x-1,2),D=[jet(1),s];
 for(let j=2;j<n;j++)D[j]=sub(sc(mul(s,D[j-1]),2),D[j-2]);return D.slice(0,n).map(z=>mul(env,z));}
function makeModel(bd,{J=8,N=6,lambdaWidth=.012,lambdaCount=0,collar=null,localize=2,freeRim=false}={}){
 const {ib,qb,ub,span,rimK,rimR}=bd,JL=ib.length,rim=(1-ub*ub)/(rimK*rimR**2),count=1+J*N+lambdaCount+(freeRim?J:0);
 function bands(x,p){const o=basis(x,N),bs=[],bu=[],buu=[],s=.76*Math.tanh(p[0]);
 for(let j=0;j<JL;j++){const m=2+localize*j,edge=ib[j],qval=qb[j]+(freeRim&&j<J?p[1+J*N+lambdaCount+j]:0),B=span*qval-m*edge,
  f=edge+(x-1)*B,xp=x**m,x1=m*x**(m-1),x2=m*(m-1)*x**(m-2);let v=xp*f,dx=x1*f+xp*B,d2=x2*f+2*x1*B;
  if(j<J)for(let l=0;l<N;l++){const a=p[1+j*N+l];v+=o[l][0]*a;dx+=o[l][1]*a;d2+=o[l][2]*a;}
  bs.push(v);bu.push(-dx/span);buu.push(d2/(span*span));
 }
 return [bs,bu,buu];}
 function lambda(u,p){const d=u-ub,norm=1-u*u,x=(1-u)/span,near=step((lambdaWidth-d)/lambdaWidth),pin=collar?collar(u):null;
 let v=1+(rim-1)*near;
 if(pin)v=pin.weight*norm*pin.lambda+(1-pin.weight)*v;
 let rate=0;for(let i=0;i<lambdaCount;i++)rate+=p[1+J*N+i]*Math.cos(Math.PI*i*x);
 return v*Math.exp(step((d-lambdaWidth)/.03)*step((1-u)/.12)*rate)/norm;}
 function coord(x,ph,p,b0){const [bs,du,dd]=b0||bands(x,p),u=1-span*x;let b=0,bu=0,bp=0,bpp=0,buq=0,buu=0;
  for(let i=0;i<JL;i++){const k=2*i+2,t=k*ph,s=Math.sin(t),c=Math.cos(t);b+=bs[i]*s;bu+=du[i]*s;bp+=k*bs[i]*c;bpp-=k*k*bs[i]*s;buq+=k*du[i]*c;buu+=dd[i]*s;}
  const e=.76*Math.tanh(p[0]),theta=2*ph,cc=Math.cos(theta),ss=Math.sin(theta),den=1-2*e*cc+e*e,
 f=Math.atan2(e*ss,1-e*cc),fp=2*(e*cc-e*e)/den,fpp=-4*e*(1-e*e)*ss/(den*den),
 a=span*x*(1-x)**2,au=-(1-x)*(1-3*x),auu=(6*x-4)/span;
 b+=a*f;bp+=a*fp;bpp+=a*fpp;bu+=au*f;buq+=au*fp;buu+=auu*f;
 const z=u-bp,w=1-buq,S=1-z*z,alpha=b-u*bu,c=Math.cos(alpha),s=Math.sin(alpha),lam=lambda(u,p),A=c*S-s*bpp,
  B=-s*w,C=lam*c-s*buu,parts=[c*(S*buu+lam*bpp),s*(w*w-buu*bpp+lam*S)],P=parts[0]+parts[1],ell=A*C-B*B;
  return {P,u,b,bu,buu,bpp,w,z,S,alpha,A,C,ell,lam,normalized:P/Math.max(.02,Math.abs(lam*S)+Math.abs(S)+1),twist:qwrap(ph-bu),q:ph-bu};
 }
 function qwrap(t){return per(t,TAU);}
 return {bd,J,N,count,bands,coord,lambda,lambdaWidth,lambdaCount,localize,freeRim};}
function scan(m,p,R=64,Q=128,offset=.371){
 let lowest=[Infinity,Infinity,Infinity,Infinity],Pmax=0,RMS=0,pL=0,cnt=0,corner=0,range=[Infinity,-Infinity],worst=[];
 for(let i=0;i<R;i++){const x=.5*(1-Math.cos(Math.PI*(i+offset)/R)),bands=m.bands(x,p);
  for(let j=0;j<Q;j++){const ph=(j+offset)*TAU/Q,v=m.coord(x,ph,p,bands),P=Math.abs(v.normalized);if(P>Pmax){Pmax=P;worst=[x,ph,v.P,v.u];}RMS+=P*P;cnt++;pL=Math.max(pL,Math.abs(v.P));lowest=[Math.min(lowest[0],v.w),Math.min(lowest[1],v.S/(1-v.u*v.u)),Math.min(lowest[2],v.A/(1-v.u*v.u)),Math.min(lowest[3],v.ell/(v.lam*(1-v.u*v.u)))];}
 }
 return {R,Q,offset,Pmax,RMS:Math.sqrt(RMS/cnt),pL,worst,lowest};}
module.exports={boundary,makeModel,basis,scan};
