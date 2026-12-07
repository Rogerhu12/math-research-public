'use strict';
const A=require('./c3_transfer');
const add=(x,y,t)=>x.map((v,i)=>v+t*y[i]);
function step(F,t,x,h){
 const a=F(t,x),b=F(t+h/2,add(x,a,h/2)),c=F(t+h/2,add(x,b,h/2)),d=F(t+h,add(x,c,h));
 return x.map((v,i)=>v+h*(a[i]+2*b[i]+2*c[i]+d[i])/6);}
function polar(C,T,N){
 const rays=[0,Math.PI/6,Math.PI/12],rows=[];
 function rhs(t,y){const p=Math.cos(t),w=Math.sin(t),g=Math.sqrt(1+C*w*w),k=g**3,den=g+p,a=8*w*g/den**3,a6=64*w**4*g/den**6;
 const d=new Float64Array(75),U=[p,0,w],E=[0,1,0],F=[-w,0,p];
 rays.forEach((q,j)=>{const l=a*Math.cos(3*q)/g,m=-a*Math.sin(3*q)/(g*g);
 for(let h=0;h<2;h++){const i=24*j+12*h;for(let u=0;u<3;u++){
 const oldU=h?y[i-9+u]:U[u],oldT=h?y[i-6+u]:E[u],oldN=h?y[i-3+u]:F[u];
 d[i+u]=y[i+3+u]/k;d[i+3+u]=y[i+9+u]+l*oldN;d[i+6+u]=m*oldN;d[i+9+u]=-y[i+3+u]-l*oldU-m*oldT;
 }}});
 d[72]=a6/g;d[73]=w*y[72]/(6*k);d[74]=p*y[72]/k;return d;}
 let y=new Float64Array(75);for(let i=0;i<=N;i++){const t=i*T/N,p=Math.cos(t),w=Math.sin(t),g=Math.sqrt(1+C*w*w),k=g**3,d=rhs(t,y);
 const six=(a,o,c)=>[(a[12+o]-a[36+o])/2,a[61+o],(a[14+o]-a[38+o])/2].map(s=>s*c);
 const tilt=y[72],lt=k*d[72],hb2=(p*k*tilt+w*lt)/6;
 rows.push({r:w/g,z:(1-p/g)/(1+C),p,w,k,B:y[25],f:y[2],bs:y[28],fs:y[5],bss:k*d[28],fss:k*d[5],q:[six(y,0,1),six(y,3,1),six(d,3,k)],h:[[-6*y[73],y[73],y[74]],[-w*tilt,w*tilt/6,p*tilt],[-6*hb2,hb2,-w*k*tilt+p*lt]]});if(i<N)y=step(rhs,t,y,T/N);}
 return rows;}
function assemble(o={}){
 const N=o.N||120,C=o.Cs??3.5,shape=o.shape||[2.22,.81,.7];
 const calc=t=>A.solve(A.polar(C,t,N),shape,N),br=o.bracket||[.6,2.13];let l=br[0],h=br[1],z=calc(l),right=calc(h);
 if(!z||!right||z.cross*right.cross>=0)throw Error('unbracketed trace');for(let i=0;i<35;i++){const t=(l+h)/2,zn=calc(t);if(!zn)throw Error('invalid meridian');if(z.cross*zn.cross>0)l=t;else h=t;}
 const w=calc((l+h)/2),lambda=w.lambda,mu=w.mu,so=polar(C,w.th,N),no=polar(A.north.C,Math.acos(A.north.p),N),S=so.at(-1),K=[S.k/lambda,0,A.north.g**3],ts=[w.th,shape[0],A.thR],coll=[];
 let state=[lambda*S.r,lambda*S.z,lambda*mu*S.B,lambda*mu*S.f,lambda*mu*mu*S.q[0][1],lambda*mu*mu*S.q[0][2],lambda*S.h[0][1],lambda*S.h[0][2]];
 function field(j,u,x,ret){const L=shape[j+1],[th,k]=A.data(ts[j],ts[j+1],K[j],K[j+1],L,u),p=Math.cos(th),v=Math.sin(th),[r,z,B,f,b,he,bh,hh]=x;
 const bs=(-8*p*B+3*v*f)/r,fs=3*p*bs/v,bss=(8*k*v*B-9*p*bs+3*k*p*f+3*v*fs)/r,fss=3*p*bss/v-3*k*bs/(v*v),J=(64*B*B+9*f*f)/(4*r),Js=((128*B*bs+18*f*fs)/4-p*J)/r,Jss=((128*(bs**2+B*bss)+18*(fs**2+f*fss))/4+k*v*J-2*p*Js)/r,H=-(8*bs**2+fs**2)/4,Hs=-(16*bs*bss+2*fs*fss)/4,T=(24*B*bs+3*f*fs)/2,D=(24*(bs**2+B*bss)+3*(fs**2+f*fss))/2;
 function mode(U,V,t){const u1=(-35*p*U+6*v*V+t*(T+6*p*J))/r,v1=(t*(H-p*Js)+6*p*u1)/v,u2=(35*k*v*U-36*p*u1+6*k*p*V+6*v*v1+t*(D-6*k*v*J+6*p*Js))/r,v2=(t*(Hs+k*v*Js-p*Jss)-6*k*v*u1+6*p*u2-k*p*v1)/v;return [[t*J-6*U,U,V],[t*Js-6*u1,u1,v1],[t*Jss-6*u2,u2,v2]];}
 const q=mode(b,he,1),h=mode(bh,hh,0);return ret?{r,z,B,f,p,w:v,k,bs,fs,bss,fss,q,h}:[p,v,bs,fs,q[1][1],q[1][2],h[1][1],h[1][2]].map(t=>L*t);}
 for(let j=0;j<2;j++)for(let i=0;i<N;i++){const t=i/N;coll.push(field(j,t,state,true));state=step((u,x)=>field(j,u,x,false),t,state,1/N);}
 coll.push(field(1,1,state,true));const last=coll.at(-1),n=no.at(-1),bv=last.h[0],qp=last.q[0],nb=n.h[0],dx=n.q[0][1]-qp[1],dy=-n.q[0][2]-qp[2],det=bv[1]*nb[2]+bv[2]*nb[1],etaS=(dx*nb[2]+dy*nb[1])/det,etaN=(bv[1]*dy-bv[2]*dx)/det;
 function scale(z,L,m,a){return {...z,r:L*z.r,z:L*z.z,k:z.k/L,B:z.B*L*m,f:z.f*L*m,bs:m*z.bs,fs:m*z.fs,bss:m*z.bss/L,fss:m*z.fss/L,Q:z.q.map((v,i)=>v.map((x,j)=>L**(1-i)*(m*m*x+a*z.h[i][j])))};}
 return {N,C,shape,th:w.th,lambda,mu,H:w.z+A.north.z,det,etaN,etaS,ps:[no.map(z=>scale(z,1,1,etaN)),coll.map(z=>scale(z,1,1,etaS)),so.map(z=>scale(z,lambda,mu,etaS))]};}
module.exports={assemble};
