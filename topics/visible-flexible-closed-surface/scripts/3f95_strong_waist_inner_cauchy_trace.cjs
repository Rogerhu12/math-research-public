'use strict';
// Numerical fixed-metric application of the ruled linearized Gauss equation.
// The three closure parameters are true R449 numerical roots logged with their physical six-jet fixture.
const R=1.02, L=.1, end=1.12, ep=1/320000;
const N=4096, arc=new Float64Array(N+1),a0=Math.PI/3;
const {sin,cos,sqrt,hypot}=Math;
function speed(x){return hypot(cos(sin(3*x)/64),3*cos(3*x)/64);}
for(let i=1;i<=N;i++){const d=a0/N,x=(i-1)*d;arc[i]=arc[i-1]+d/6*(speed(x)+4*speed(x+d/2)+speed(x+d));}
const K=arc[N]/a0,lam0=sqrt(K*K-1);for(let i=0;i<=N;i++)arc[i]/=K;
function beta0(alpha){
 let l=0,r=N;while(r-l>1){const i=(l+r)>>1;if(arc[i]<alpha)l=i;else r=i;}
 const x=a0*(l+(alpha-arc[l])/(arc[r]-arc[l]))/N;
 const v=sin(3*x)/64,d=3*cos(3*x)/64,cv=cos(v),w=speed(x);
 return -K*((cv*cv+2*d*d)*sin(v)-9*v*cv)/(lam0*w**3);
}
function coefficients(alpha,f,b){alpha=(alpha%(2*a0)+2*a0)%(2*a0);let side=1;if(alpha>a0){alpha=2*a0-alpha;side=-1;}
 const z=Math.max(0,Math.min(1,(alpha-.04)/.11)),g=z**5*(126+z*(-420+z*(540+z*(-315+70*z))));
 const dens=1+(f-1)*g;
 return [side*((1-g)*beta0(alpha)+g*b*sin(3*alpha))/dens,lam0*dens];}
function param(alpha,f,b){const [beta,lam]=coefficients(alpha,f,b),d=1e-5;
 const bp=(coefficients(alpha+d,f,b)[0]-coefficients(alpha-d,f,b)[0])/(2*d);
 const w=hypot(1,beta);return {beta,lam,bp,w};}

function metric(v){
 const width=.045,w=sqrt(2-v*v),y=-v*w,y1=-2*(1-v*v)/w,y2=4*v/w-2*v*(1-v*v)/w**3;
 const rr=1+.75*y+.2*y**6,ry=.75+1.2*y**5,rv=ry*y1,rvv=ry*y2+6*y**4*y1*y1;
 const x=v/width;let fp,fpp;
 if(x<1){fp=2*width*(2.5*x**4-3*x**5+x**6);fpp=2*x**3*(10-15*x+6*x*x);}
 else{fp=2*v-width;fpp=2;}
 const z=-1.25*fp,zz=-1.25*fpp,rate=hypot(rv,z),fs=rv/rate;
 const K=-(rvv*z-rv*zz)*z/(rr*rate**4);
 return {r:rr,rate,fs,K};}
function start(n,f,b,t){let init=new Float64Array(2*n);const rr=1;
 for(let i=0;i<n;i++){const u=2*Math.PI*i/n;let a=u;for(let it=0;it<15;it++){const {beta,bp,w}=param(a,f,b);const v=(rr*rr-R*R)/(R+sqrt(R*R+(1+beta**2)*(rr*rr-R*R))),J=R+v*(1-bp+beta**2),D=a+Math.atan2(-beta*v,R+v)-u;
 if(Math.abs(D)<1e-14)break;a-=D*(R+v*w*w)/J;}
 const {beta,bp,lam}=param(a,f,b),p=(rr*rr-R*R)/(R+sqrt(R*R+(1+beta**2)*(rr*rr-R*R))),
 J=R+p*(1-bp+beta**2),r1=beta*R/rr,t1=(R+p*(1+beta**2))/rr;
 init[i]=-lam*r1*t1/J;init[n+i]=lam*t1*t1/J;}return init;}
function run(n,f,b,maxv){
 let y=start(n,f,b),v=0,steps=0;const du=2*Math.PI/n,du12=12*du;
 function rhs(y,v){const {r,rate,fs,K}=metric(v);let a=new Float64Array(n),out=new Float64Array(2*n),max=0,min=1,cur=0;
 for(let i=0;i<n;i++){const B=y[i],C=y[n+i];a[i]=(K+B*B)/C;
 max=Math.max(max,Math.abs(B/C)+sqrt(Math.abs(K))/Math.abs(C));min=Math.min(min,C);
 cur=Math.max(cur,(Math.abs(a[i]+C)+hypot(a[i]-C,2*B))/2);}
 for(let i=0;i<n;i++){const i1=(i+1)%n,i2=(i+2)%n,im=(i+n-1)%n,imm=(i+n-2)%n;
 const der=z=>(8*(z[i1]-z[im])-(z[i2]-z[imm]))/du12;
 out[i]=rate/r*(der(a)-2*fs*y[i]);out[n+i]=rate/r*(der(y)+fs*(a[i]-y[n+i]));}
 return {out,max:max*rate/r,min,cur};}
 const plus=(y,x,a)=>y.map((v,i)=>v+a*x[i]);let peak=0,receipt=[];
 for(const stop of [.006,.015,.03,.045,.06,.085,.11,.15,.20,.30,.45,.65,.85,1].filter(x=>x<=maxv)){
 while(v<stop-1e-14&&steps<120000){const z=rhs(y,v);peak=Math.max(peak,z.cur);
 if(z.min<.001||z.cur>50||!Number.isFinite(z.max))return {n,f,steps,v,last:z.min,peak,receipt};
 const dt=Math.min(.0008,.19*du/(.1+z.max),stop-v),k2=rhs(plus(y,z.out,dt/2),v+dt/2),k3=rhs(plus(y,k2.out,dt/2),v+dt/2),k4=rhs(plus(y,k3.out,dt),v+dt);
 y=y.map((q,i)=>q+(z.out[i]+2*k2.out[i]+2*k3.out[i]+k4.out[i])*dt/6);v+=dt;steps++;}
 const z=rhs(y,v);receipt.push([stop,z.min,z.cur,metric(v).K]);}return {n,f,steps,v,peak,receipt};}
module.exports={run,metric};
if(require.main===module){for(const [f,b] of [[.1,.30984782263663774],[.15,.49633637974759665],[.2,.690250605365835]])console.log(JSON.stringify(run(Number(process.argv[2]||384),f,b,1)));}
