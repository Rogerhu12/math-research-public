'use strict';
function reference(C,S,N=800){
 const h=S/N;let y=[0,0,0,0];
 function f(y){let [t,d]=y,p=Math.cos(t),w=Math.sin(t),g=Math.sqrt(1+C*w*w);return [g**3,8*w*g**3/(g+p)**3,w*d/3,p*d];}
 for(let i=0;i<N;i++){let a=f(y),b=f(y.map((v,k)=>v+h*a[k]/2)),c=f(y.map((v,k)=>v+h*b[k]/2)),d=f(y.map((v,k)=>v+h*c[k]));y=y.map((v,k)=>v+h*(a[k]+2*b[k]+2*c[k]+d[k])/6);}
 const [theta,_,B,fz]=y,p=Math.cos(theta),g=Math.sqrt(1+C*Math.sin(theta)**2);
 return {r:Math.sin(theta)/g,p,z:(1-p/g)/(1+C),g,arc:S,C,B,f:-fz};}
const north=reference(-.55,2.475),Rtar=north.r,pR=-north.p,thR=Math.acos(pR),knR=north.g**3,target=[north.B,north.f],q=3;
function sstep(u){return u*u*u*(10+u*(-15+6*u));}function integ(u){return u**4*(2.5-3*u+u*u);}
function polar(C,T,N=60){
 let v=[0,0,0],h=T/N,peak=[0,0,0],maxR=0,seq=[];
 function law(t,y){const p=Math.cos(t),w=Math.sin(t),g=Math.sqrt(1+C*w*w),D=8*w/(g+p)**3;
 return [D,w*y[0]/(3*g**3),p*y[0]/g**3];}
 for(let i=0;i<=N;i++){let t=i*h,p=Math.cos(t),w=Math.sin(t),g=Math.sqrt(1+C*w*w),a=8*w*g/(g+p)**3;
 const dr=[Math.abs(g*g*a),Math.abs(g*a),Math.abs(a)];peak=peak.map((x,k)=>Math.max(x,dr[k]));maxR=Math.max(maxR,w/g);
 seq.push([w/g,(1-p/g)/(1+C),v[1],v[2],g**3,g,a]);if(i===N)break;
 const a1=law(t,v),a2=law(t+h/2,v.map((x,j)=>x+h*a1[j]/2)),a3=law(t+h/2,v.map((x,j)=>x+h*a2[j]/2)),a4=law(t+h,v.map((x,j)=>x+h*a3[j]));v=v.map((x,j)=>x+h*(a1[j]+2*a2[j]+2*a3[j]+a4[j])/6);}
 const [r,z,B,f,k,n]=seq.at(-1);return {r,z,B,f,k,n,peak,maxR,seq,T,C};}
function data(th0,th1,k0,k1,L,u){const delta=.12,k=((th1-th0)/L-delta*(k0+k1)/2)/(1-delta);if(u<=delta){let v=u/delta;return [th0+L*delta*(k0*v+(k-k0)*integ(v)),k0+(k-k0)*sstep(v)];}
 if(u>=1-delta){let v=(1-u)/delta;return [th1-L*delta*(k1*v+(k-k1)*integ(v)),k1+(k-k1)*sstep(v)];}
 return [th0+L*(delta*(k0+k)/2+(u-delta)*k),k];}
function solve(P,shape,N=40,full=false){const [theta,L0,L1]=shape;
 let lambda=Rtar/P.r,ls=[L0,L1],ts=[P.T,theta,thR],rads;
 for(let it=0;it<5;it++){let rad=0,ks=[P.k/lambda,0,knR];rads=[];for(let j=0;j<2;j++){let sum=0;for(let i=0;i<=2*N;i++){const [th,k]=data(ts[j],ts[j+1],ks[j],ks[j+1],ls[j],i/(2*N));if(!(th>.045&&th<3.10))return null;sum+=(i===0||i===2*N?1:(i%2===1?4:2))*Math.cos(th);}rad+=sum*ls[j]/(6*N);rads.push(rad);}
 let next=(Rtar-rad)/P.r;if(next<.25||next>15)return null;if(Math.abs(lambda-next)<1e-10){lambda=next;break;}lambda=next;}
 const ks=[P.k/lambda,0,knR],calc=[],seq=[];let y=[lambda*P.r,lambda*P.z,lambda*P.B,lambda*P.f],maxR=P.maxR*lambda,cmax=0;
 for(let [r,z,B,f,k,n,a]of P.seq){cmax=Math.max(cmax,Math.abs(k/lambda),Math.abs(n/lambda));calc.push([k/lambda,n/lambda,n*n*a/lambda,-a/lambda,-n*a/lambda,lambda*B,lambda*f]);}
 function rhs(j,u,x,want=false){const [th,k]=data(ts[j],ts[j+1],ks[j],ks[j+1],ls[j],u),p=Math.cos(th),w=Math.sin(th),[r,z,B,f]=x,dB=(-8*p*B+3*w*f)/r,df=3*p*dB/w;if(want)return [k,w/r,24*k*B/(r*w*w),-24*B/(r*r*w),24*(3*p*B/w-f)/(r*r),B,f];return [p,w,dB,df];}
 for(let j=0;j<2;j++)for(let i=0;i<N;i++){let u=i/N,h=ls[j]/N,qq=rhs(j,u,y,true);calc.push(qq);maxR=Math.max(maxR,y[0]);cmax=Math.max(cmax,Math.abs(qq[0]),qq[1]);let a=rhs(j,u,y),b=rhs(j,u+.5/N,y.map((v,k)=>v+h*a[k]/2)),c=rhs(j,u+.5/N,y.map((v,k)=>v+h*b[k]/2)),d=rhs(j,u+1/N,y.map((v,k)=>v+h*c[k]));y=y.map((v,k)=>v+h*(a[k]+2*b[k]+2*c[k]+d[k])/6);}
 calc.push(rhs(1,1,y,true));let [r,z,B,f]=y;if(r<.1)return null;
 const norm=Math.hypot(B,f),mu=(B*target[0]+f*target[1])/(norm*norm),cross=(B*target[1]-f*target[0])/norm,top=[0,0,0,0],evalC={};for(let [k,n,dl,dn,dm,bb,ff] of calc){for(let i=0;i<4;i++){let v=[dl,dn,dm,Math.max(3*Math.abs(bb),Math.abs(ff))][i];top[i]=Math.max(top[i],Math.abs(mu*v));}if(full)for(let e of [.02,.05,.08,.10,.15]){let cmax=0;for(let j=0;j<=32;j++){let co=Math.cos(j*Math.PI/32),si=Math.sin(j*Math.PI/32),A=k+e*mu*dl*co,D=n+e*mu*dn*co,M=e*mu*dm*si;cmax=Math.max(cmax,Math.abs((A+D)/2)+Math.hypot((A-D)/2,M));}evalC[e]=Math.max(evalC[e]||0,cmax);}}
 return {th:P.T,Cs:P.C,shape,lambda,cross,mu,port:[mu*B,mu*f],r,z,maxR,cmax,dl:top[0],dn:top[1],dm:top[2],disp:top[3],evalC};}
module.exports={polar,solve,thR,Rtar,north,data,target,reference};
