'use strict';
// Whole annulus with a true radial type change. Run Node with no arguments for
// scalar checks, or with theta cells, step divisor and terminal phase fraction
// for an independent spectral integration and a material mesh.
// Example: node SCRIPT 256 4 .995 128 31 4 end.obj
// R here is the two-sided comparison radius before accounting for edge conormals.
const constants={n:14,b:.34,R:.292,lo:.300,ramp:.004,high:.310,last:.325};
function input(t,theta){
 const {n,b}=constants;let mean=1;
 for(let j=1;j<=n;j++)mean*=(2*j-1)/(2*j);
 return b+(1-b)*((1-t)*Math.cos(theta)**(2*n)+t*Math.sin(theta)**(2*n))/mean;
}
function warpK(l){
 const s=x=>x*x*x*(10+x*(-15+6*x));
 l=Math.abs(l);
 if(l<=.300)return -(3+(1-(l/.3)**2)**3)/1600;
 if(l<=.304)return -.001875+.251875*s((l-.300)/.004);
 if(l<=.310)return .25;
 if(l<=.311)return .25*(1-s((l-.310)/.001));
 return 0;
}
function bounds(){
 const {n,b,R}=constants;
 let m=1,c=1,f=1,W=[1,0,0];
 for(let k=1;k<=n;k++){
  m*=(2*k-1)/(2*k);c*=2*k/(2*k+1);f*=(n-k+1)/(n+k);
  W=W.map((z,i)=>z+2*(1-b)*f*(2*k)**i*Math.exp(.032*2*k));
 }
 const max0=b+(1-b)/m,x=b+(1-b)*c/m,y=b+(1-b)/((2*n+1)*m),witness=.99*(x-y),intK=.300*.0025+.004*(.25+.001875)/2+.006*.25+.001*.125,hh=intK+.325*.003**2,hi=.300*.00076+.025*.0029;
 const minWidth=.032-(.300*.05+.025*.50)/.999-9*.00031;
 // Tighter mass period uses the different sizes of D on the two intervals.
 const mlog=.3*.00076*.05**2*36+.025*.0029*.5**2*36;
 const amp=[W[0]+60*.00031,W[1]+962*.00031,W[2]+16852*.00031];
 const q=.00288*26/.999*Math.exp(10*.00031),qx=(.00288*190/.999+.00031*.076*78)*Math.exp(19*.00031),loss=(.48*.09/2+.56*.025)/.999;
 const pmin=b*Math.exp(-.0031)-loss,pmax=(max0+loss)*Math.exp(.0031);
 const cmax=1/.303,mmax=.076/.303,nmax=.25*4.82+.076**2/.303,eig=(cmax+nmax+Math.hypot(cmax-nmax,2*mmax))/2;
 const im=(.3*.020+.025*.076)/.303,inn=4.82*.00288+(.3*.020**2+.025*.076**2)/.303;
 const nz=inn/(1-im**2),tz=nz*im,vz=Math.sqrt(1-nz**2-tz**2);
 const xmax=x+.325*Math.sqrt(1-vz**2),diameter=2*Math.hypot(xmax,.31),commonHeight=.325*vz-R*nz,upperHeight=.31+R*nz;
 const zder=vz*(1-R*nmax)-R*mmax*tz,minCurv=(1/4.82*vz**2-2*mmax*tz-nmax*tz**2)-R*.25;
 const ok=amp[0]<6&&amp[1]<26&&amp[2]<190&&hh<.0029&&hi<.00031&&Math.exp(-mlog)>.999&&Math.exp(mlog)<1.001&&minWidth>.0016&&q<.076&&qx<.56&&pmin>.303&&pmax<4.82&&eig<3.35&&nz<.016&&tz<.00045&&vz>.99987&&diameter<2.8&&commonHeight>.32&&upperHeight<.315&&zder>.64&&minCurv>.13&&witness>.858;
 if(!ok)throw Error(JSON.stringify({m,max0,x,y,witness,intK,hh,hi,mlog,W,amp,q,qx,pmin,pmax,eig,nz,tz,vz,xmax,diameter,commonHeight,upperHeight,zder,minCurv}));
 return {m,max0,x,y,witness,intK,hh,hi,mlog,W,minWidth,amp,q,qx,pmin,pmax,eig,nz,tz,vz,xmax,diameter,commonHeight,upperHeight,zder,minCurv};
}
function fft(r,i,back=false){
 const n=r.length;
 if((n&(n-1))||n<2)throw Error('radix');
 for(let a=1,b=0;a<n;a++){
  let bit=n>>1;while(b&bit){b^=bit;bit>>=1;}b|=bit;
  if(a<b){let u=r[a],v=i[a];r[a]=r[b];i[a]=i[b];r[b]=u;i[b]=v;}
 }
 for(let size=2;size<=n;size*=2)for(let j=0;j<size/2;j++){
  const u=(back?2:-2)*Math.PI*j/size,a=Math.cos(u),b=Math.sin(u);
  for(let k=j;k<n;k+=size){
   let l=k+size/2,x=a*r[l]-b*i[l],y=b*r[l]+a*i[l];
   r[l]=r[k]-x;i[l]=i[k]-y;r[k]+=x;i[k]+=y;
  }
 }
 if(back)for(let j=0;j<n;j++){r[j]/=n;i[j]/=n;}
}
function spectral(v,op){
 const n=v.length,r=v.slice(),i=new Float64Array(n);fft(r,i);
 for(let j=0;j<n;j++){let k=j<n/2?j:j>n/2?j-n:0,w=!k?0:op===1?k:-1/k,x=r[j];r[j]=-w*i[j];i[j]=w*x;}
 fft(r,i,true);return r;
}
function prolong(v,n){
 const m=v.length,r=v.slice(),i=new Float64Array(m),a=new Float64Array(n),b=new Float64Array(n);fft(r,i);
 for(let j=0;j<m;j++)if(j!==m/2){let k=j<m/2?j:n+j-m;a[k]=r[j]*n/m;b[k]=i[j]*n/m;}
 fft(a,b,true);return a;
}
// State [J, h, A, tilt, X2, X3, p[0..M), q[0..M)] with h=J'/J.
function radial(l,state){
 const n=(state.length-6)/2,K=warpK(l),F=new Float64Array(state.length),[J,h,A,w]=state,p=state.slice(6,6+n),q=state.slice(6+n),z=new Float64Array(n);
 let avg=0;for(let j=0;j<n;j++){z[j]=q[j]**2+K*p[j]**2;avg+=z[j]/n;}
 const B=spectral(z,-1),px=spectral(p,1),qx=spectral(q,1);
 F[0]=h*J;F[1]=-K-h*h;F[2]=h*avg*A;F[3]=K*p[0];F[4]=Math.sin(w);F[5]=Math.cos(w);
 for(let j=0;j<n;j++){
  F[6+j]=-h*B[j]*px[j]-qx[j]/A+h*p[j]*(1-z[j]);
  F[6+n+j]=-h*B[j]*qx[j]+K*px[j]/A-h*q[j]*(1+z[j]);
 }
 return F;
}
function rk4(step,y,f){
 const u=(x,s)=>{let a=y.slice();for(let i=0;i<a.length;i++)a[i]+=x[i]*s;return a;};
 const a=f(0,y),b=f(.5,u(a,step/2)),c=f(.5,u(b,step/2)),d=f(1,u(c,step));
 for(let j=0;j<y.length;j++)y[j]+=step*(a[j]+2*b[j]+2*c[j]+d[j])/6;
}
function circle(state,nu,refine){
 const [J,h,A,w,x2,x3]=state,C=Math.cos(w),S=Math.sin(w),n=(state.length-6)/2,N=n*refine,d=2*Math.PI/N,p=prolong(state.slice(6,6+n),2*N),q=prolong(state.slice(6+n),2*N);
 const y=new Float64Array([0,0,x2,x3,1,0,0,0,S,C,0,-C,S]),y0=y.slice(),points=[],uv=[];
 function fn(j,y){
  const P=p[j%(2*N)],Q=q[j%(2*N)],f=new Float64Array(13);
  f[0]=A*P/J;
  for(let k=0;k<3;k++){
   let T=y[k+4],V=y[k+7],B=y[k+10];
   f[k+1]=A*P*T;f[k+4]=-A*(h*P*V+B);f[k+7]=A*(h*P*T-Q*B);f[k+10]=A*(T+Q*V);
  }
  return f;
 }
 function herm(a,b,f,g,t){return (1-t)**2*((1+2*t)*a+t*d*f)+t*t*((3-2*t)*b+(t-1)*d*g);}
 let next=0;
 for(let j=0;j<N;j++){
  const left=y.slice();rk4(d,y,(u,v)=>fn(2*j+2*u,v));
  while(next<nu&&2*Math.PI*next/nu<y[0]){
   const a=fn(2*j,left),b=fn(2*j+2,y),target=2*Math.PI*next/nu;
   let lo=0,hi=1;for(let k=0;k<50;k++){let t=(lo+hi)*.5;if(herm(left[0],y[0],a[0],b[0],t)<target)lo=t;else hi=t;}
   const xx=[1,2,3].map(i=>herm(left[i],y[i],a[i],b[i],lo));
   points.push(xx);uv.push((j+lo)*d);next++;
  }
 }
 if(next!==nu)throw Error('unresolved inverse arclength');
 return {points,uv,closure:Math.max(...Array.from(y,(x,j)=>Math.abs(x-(j===0?2*Math.PI:y0[j]))))};
}
function movie(n,divisor,phase,nu=128,rows=31,refine=4){
 if(n<64||(n&(n-1))||!Number.isSafeInteger(divisor)||divisor<1||phase<0||phase>1||310*divisor%rows||nu<4)throw Error('mesh parameters');
 const {x,y}=bounds(),s=new Float64Array(2*n+6),dt=.001/divisor,L=310*divisor,z=[];s[0]=s[2]=1;s[4]=-y*(1-phase)-x*phase;
 for(let j=0;j<n;j++)s[6+j]=input(phase,2*Math.PI*j/n);
 for(let i=0;i<=L;i++){
  if((i*rows)%L===0)z.push(circle(s,nu,refine));
  if(i===L)break;
  rk4(dt,s,(u,v)=>radial((i+u)*dt,v));
 }
 const points=z.slice(1).reverse().map(r=>r.points.map(([x,y,t])=>[x,y,-t])).concat(z.map(r=>r.points));
 const closure=Math.max(...z.map(r=>r.closure));
 const meta={n,divisor,phase,nu,rows,refine,closure,J:s[0],slope:s[0]*s[1],A:s[2],test:points[points.length-1][Math.floor(.117*nu)]};
 return {meta,points};
}
function obj(z){
 const {meta,points}=z,{nu}=meta,a=['# Exact moving annulus sample '+JSON.stringify(meta)];
 for(let row of points)for(let p of row)a.push('v '+p.map(x=>x.toPrecision(14)).join(' '));
 for(let j=0;j<points.length-1;j++)for(let i=0;i<nu;i++){
  let b=1+j*nu+i,c=1+j*nu+(i+1)%nu;
  a.push('f '+[b,c,c+nu].join(' '),'f '+[b,c+nu,b+nu].join(' '));
 }
 return a.join('\n')+'\n';
}
if(require.main===module){
 console.log(JSON.stringify(bounds()));
 if(process.argv[2]){
  const z=movie(...process.argv.slice(2,8).map(Number));
  console.log(JSON.stringify(z.meta));
  if(process.argv[8])require('fs').writeFileSync(process.argv[8],obj(z));
 }
}
module.exports={bounds,movie,obj};
