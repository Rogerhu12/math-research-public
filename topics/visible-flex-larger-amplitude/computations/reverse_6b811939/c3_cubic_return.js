'use strict';
const A=require('./c3_transfer'),Q=require('./quadfast');
const add=(x,y,t=1)=>x.map((v,i)=>v+t*y[i]),sc=(x,t)=>x.map(v=>v*t);
const dot=(x,y)=>x[0]*y[0]+x[1]*y[1]+x[2]*y[2];
function mode(u,k,q,n){const [a,b,c]=u,co=Math.cos(k*q),si=Math.sin(k*q);
 if(n===0)return [a*co,b*si,c*co];
 if(n===1)return [-(k*a+b)*si,(k*b+a)*co,-k*c*si];
 return [-((k*k+1)*a+2*k*b)*co,-((k*k+1)*b+2*k*a)*si,-k*k*c*co];}
function forcing(z,j,w0){const f=[z.f,z.fs,z.fss],b=[z.B,z.bs,z.bss];let raw=Array(7).fill(0);
 for(let m=0;m<16;m++){const t=2*Math.PI*m/48,co=Math.cos(j*t)*2/16,si=Math.sin(j*t)*2/16;
 const first=(i,k)=>mode([-3*b[i],b[i],f[i]],3,t,k),second=(i,k)=>add(mode(z.Q[i],6,t,k),mode(Array.isArray(w0[i])?[w0[i][0],0,w0[i][1]]:[w0[i],0,0],0,t,k));
 const a=first(0,1),as=first(1,1),ass=first(2,1),u=first(1,0),us=first(2,0),v=second(0,1),vs=second(1,1),vss=second(2,1),h=second(1,0),hs=second(2,0);
 raw[0]+=co*dot(a,v);raw[1]+=co*(dot(as,v)+dot(a,vs));raw[2]+=co*(dot(ass,v)+2*dot(as,vs)+dot(a,vss));
 raw[3]-=si*(dot(u,v)+dot(h,a));raw[4]-=si*(dot(us,v)+dot(u,vs)+dot(hs,a)+dot(h,as));
 raw[5]+=co*dot(u,h);raw[6]+=co*(dot(us,h)+dot(u,hs));}
 if(!z.r)return {A:0,As:0,Ass:0,L:0,Ls:0,D:0,Ds:0};
 const [g,gs,gss,L,Ls,D,Ds]=raw,A=-g/z.r,As=(-gs-z.p*A)/z.r,Ass=(-gss+z.w*z.k*A-2*z.p*As)/z.r;
 return {A,As,Ass,L,Ls,D,Ds};}
function rhs(z,j,f,y){let [B,W]=y;const {r,p,w}=z,ds=(-(j*j-1)*p*B+j*w*W+f.L+j*p*f.A)/r,ws=(j*p*ds-p*f.As-f.D)/w;return [ds,ws];}
function alljets(z,j,f,y){const [B,W]=y,[b,x]=rhs(z,j,f,y),{r,p,w,k}=z,ps=-w*k,ws=p*k;
 const bb=(-(j*j-1)*(ps*B+p*b)+j*(ws*W+w*x)+f.Ls+j*(ps*f.A+p*f.As)-p*b)/r;
 const xx=(j*(ps*b+p*bb)-ps*f.As-p*f.Ass-f.Ds-ws*x)/w;
 return [[f.A-j*B,B,W],[f.As-j*b,b,x],[f.Ass-j*bb,bb,xx]];}
const zero={A:0,As:0,Ass:0,L:0,Ls:0,D:0,Ds:0};
function ab(a,b,c,y){const p=a(y),q=b(add(y,p,.5)),r=b(add(y,q,.5)),s=c(add(y,r));return y.map((n,j)=>n+(p[j]+2*q[j]+2*r[j]+s[j])/6);}
function bump(s,W){const t=s/W;if(s<0||s>W)return [0,0,0];const w=t*(1-t),p=1-2*t;return [64*w**3,192*w*w*p/W,384*w*(p*p-w)/W**2];}
function setup(N=240,o={}){const w=Q.assemble({...o,N:2*N}),wc=w.ps[1],so=w.ps[2],no=w.ps[0],width=w.shape[1]+w.shape[2],sSouth=wc.map((z,i)=>i<=2*N?i*w.shape[1]/(2*N):w.shape[1]+(i-2*N)*w.shape[2]/(2*N));return {w,N,wc,so,no,width,sSouth};}
function polar(rows,C,T,lam,j,N,mean,supplied){const step=T/N,hom=[],S=[],F=supplied||rows.map((z,i)=>forcing(z,j,mean?mean[i]:[0,0,0]));
 const law=(i,y)=>{const t=T*i/(2*N),p=Math.cos(t),v=Math.sin(t),g=Math.sqrt(1+C*v*v),tilt=(2/(g+p))**j*v**(j-2);
 return [tilt*step,lam*v*y[0]*step/(j*g**3),lam*p*y[0]*step/g**3];};
 let st=[0,0,0];hom[0]=st;for(let i=0;i<2*N;i++){const a=law(i,st),b=law(i+.5,add(st,a,.25)),c=law(i+.5,add(st,b,.25)),d=law(i+1,add(st,c,.5));
 st=st.map((v,k)=>v+(a[k]+2*b[k]+2*c[k]+d[k])/12);hom[i+1]=st;}
 const ds=i=>lam/((1+C*Math.sin(T*i/(2*N))**2)**1.5),det=(a,b)=>a[0]*b[1]-a[1]*b[0];
 const jf=i=>{if(i===0)return 0;const h=hom[i].slice(1),b=rhs(rows[i],j,F[i],[0,0]);return ds(i)*det(h,b)/rows[i].r;};
 let g=0;S[0]=0;for(let i=0;i<2*N;i+=2){let a=jf(i),b=jf(i+1),c=jf(i+2);S[i+1]=g+step*(5*a+8*b-c)/24;g+=step*(a+4*b+c)/6;S[i+2]=g;}
 const ufun=i=>{if(!i)return 0;const z=rows[i],B=hom[i][1],f=rhs(z,j,F[i],[0,0]);return ds(i)*(j*z.w*S[i]/(B*B)+f[0]/B);};
 const u=Array(2*N+1);u[2*N]=0;for(let i=2*N;i>0;i-=2){const a=ufun(i),b=ufun(i-1),c=ufun(i-2);u[i-1]=u[i]-step*(5*a+8*b-c)/24;u[i-2]=u[i]-step*(a+4*b+c)/6;}
 const pair=rows.map((z,i)=>i?[hom[i][1]*u[i],hom[i][2]*u[i]+z.r*S[i]/hom[i][1]]:[0,0]);
 return {part:pair,hom:hom.map(x=>x.slice(1)),F};}
function segment(rows,s,j,F,y0){let trans=[],y=y0;trans[0]=y;for(let i=0;i<rows.length-1;i+=2){const h=s[i+2]-s[i],a=sc(rhs(rows[i],j,F[i],y),h),b=sc(rhs(rows[i+1],j,F[i+1],add(y,a,.5)),h),c=sc(rhs(rows[i+1],j,F[i+1],add(y,b,.5)),h),d=sc(rhs(rows[i+2],j,F[i+2],add(y,c)),h);
 trans[i+1]=add(y,b,.5);y=y.map((v,k)=>v+(a[k]+2*b[k]+2*c[k]+d[k])/6);trans[i+2]=y;}return trans;}
function one(M,j,mean){const {w,N,wc,so,no,width,sSouth}=M,extra=Array.isArray(mean),n=polar(no,A.north.C,Math.acos(A.north.p),1,j,N,extra?mean[0]:null),s=polar(so,w.C,w.th,w.lambda,j,N,extra?mean[2]:null),m0=extra?mean[1]:sSouth.map(t=>sc(bump(t,width),mean)),f=wc.map((z,i)=>forcing(z,j,m0[i]));
 const part=segment(wc,sSouth,j,f,s.part.at(-1)),hom=segment(wc,sSouth,j,f.map(()=>zero),s.hom.at(-1));
 const a=part.at(-1),u=hom.at(-1),b=n.part.at(-1),v0=n.hom.at(-1),v=[v0[0],-v0[1]],gap=[b[0]-a[0],-b[1]-a[1]],det=u[0]*v[1]-u[1]*v[0],price=(u[0]*gap[1]-u[1]*gap[0])/Math.hypot(...u);
 return {j,M,n,s,part,hom,f,m0,allMean:extra?mean:null,gap,u,v,det,price};}
function solve(N=160,o={}){const M=setup(N,o),a=one(M,3,0),b=one(M,3,1),mid=-a.price/(b.price-a.price);const x=one(M,3,mid),y=one(M,9,mid);
 const make=(d,cN)=>{const {u,v,gap}=d,cS=(gap[0]*u[0]+gap[1]*u[1]+cN*(u[0]*v[0]+u[1]*v[1]))/(u[0]**2+u[1]**2);
 return {cN,cS,gap:d.gap,post:[u[0]*cS-v[0]*cN-gap[0],u[1]*cS-v[1]*cN-gap[1]]};};
 return {M,mid,resonance:a.det,transverse:b.price-a.price,unpaid:a.price,paid:x.price,det9:y.det,x,y,fit3:make(x,0),fit9:make(y,-(y.u[0]*y.gap[1]-y.u[1]*y.gap[0])/y.det)};}
module.exports={setup,solve,alljets,one,zero,sc,add,polar,segment};
if(require.main===module){const r=solve(Number(process.argv[2]||160));console.log(JSON.stringify({mean:r.mid,det3:r.resonance,transverse:r.transverse,unpaid:r.unpaid,paid:r.paid,det9:r.det9,fit3:r.fit3,fit9:r.fit9}));}
