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
const p=end**4,v=p*end/3,d=3*p*L,dd=19.2*p/end*L**2,c3=10*v-4*d+dd/2,c4=-15*v+7*d-dd,c5=6*v-3*d+dd/2;
function target(r){const t=(r-R)/L,c=t**3*(c3+t*(c4+t*c5)),cr=t*t*(3*c3+t*(4*c4+5*t*c5))/L,
 crr=t*(6*c3+t*(12*c4+20*t*c5))/(L*L),A=4.5*ep*(c/r)**2,B=.5*ep*cr**2-A;
 const eta=ep*(.5*cr**2/r-9*c*cr/r**2+4.5*c*c/r**3),curl=ep*(cr*crr/r-9*(cr*cr+c*crr)/r**2+18*c*cr/r**3-9*c*c/r**4);
 return {A,B,eta,curl};}
const gg=[.1834346424956498,.525532409916329,.7966664774136267,.9602898564975362],
ww=[.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
function data(alpha,l,f,b){const {beta,lam,bp,w}=param(alpha,f,b);
 let ul=0,un=0,om=0,h=0,h1=0;for(let j=0;j<4;j++)for(let side of [-1,1]){
   const lv=l*(1+side*gg[j])/2,wt=l*ww[j]/2,r=hypot(R/w+lv,R*beta/w);
   const cl=(R/w+lv)/r,cw=R*beta/(w*r),tau=target(r);
   const kap=lam*w*w/(R+lv/w*(w*w-bp)),hh=tau.curl/kap,oo=tau.eta*cw;
   h+=wt*(l-lv)*hh;h1+=wt*hh;om+=wt*oo;
   ul+=wt*(tau.A+tau.B*cl**2);un+=wt*(tau.B*cl*cw+(l-lv)*oo);
 }
 return {ul,un,om,h,h1,beta,lam,bp,w};}
function evaluate(alpha,r,f,b){
 const {beta,w}=param(alpha,f,b),dr=(r-R)*(r+R),l=dr/(R/w+sqrt(R*R/(w*w)+dr));
 const p=data(alpha,l,f,b),dd=5e-6,ha=(data(alpha+dd,l,f,b).h-data(alpha-dd,l,f,b).h)/(2*dd);
 const h2=(ha+R*beta*p.h1/w)/(R/w+l*(1-p.bp/(w*w))),kap=p.lam*w*w/(R+l/w*(w*w-p.bp));
 const cl=(R/w+l)/r,cw=R*beta/(w*r),{A,B}=target(r);
 const tt=A+B*cl*cl,uu=A+B*cw*cw,tu=B*cl*cw,S=p.h1,V=h2+kap*p.un;
 const x=tt*tt+(tu+p.om)**2+S*S,y=tt*(tu-p.om)+(tu+p.om)*uu+S*V,z=(tu-p.om)**2+uu**2+V*V;
 const e=1+2*(A+B),g=1+2*A,xx=(x*cl**2+2*y*cl*cw+z*cw**2)/e,
  yy=(cl*cw*(z-x)+(cl**2-cw**2)*y)/sqrt(e*g),zz=(x*cw**2-2*y*cl*cw+z*cl**2)/g;
 return {relative:(xx+zz+hypot(xx-zz,2*yy))/2,h:p.h,slope:hypot(S,h2),normalSlope:hypot(S,V),alpha,r,f};}
function run(){const rows=[];for(const stop of [.003,.006,.012,.018,.025,.033]){
 let worst={relative:0};for(const [f,b] of [[.1,.30984782263663774],[.15,.49633637974759665],[.2,.690250605365835]])
 for(let i=0;i<257;i++)for(let j=1;j<=7;j++){const v=evaluate(a0*(i+.213)/257,R+stop*j/7,f,b);if(v.relative>worst.relative)worst=v;}
 rows.push({stop,...worst});}return rows;}
module.exports={run,param,data,target,evaluate};
if(require.main===module)console.log(JSON.stringify(run()));
