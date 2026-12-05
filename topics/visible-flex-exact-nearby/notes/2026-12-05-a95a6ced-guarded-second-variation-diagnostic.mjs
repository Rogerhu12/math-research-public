/**
 * Actual guarded Fourier field, direct characteristic variational diagnosis.
 * This program measures the finite field. It does not validate G''.
 * Use the same exact frozen initial input and radial clock as the field checker.
 */
import {calculate} from './2026-12-05-a95a6ced-frozen-waist-integer-fourier.mjs';
import {beginRun,rk,slope,hermite,metric} from './2026-12-05-a95a6ced-threecycle-clock-field.mjs';
const pi=Math.PI,c0=2/3-.0000993993685275221;
const ae=[.025787485927693726,-.01396476898176856,-.009436620122505223,-.004508596104744795,-.0004251855697270804,.002526516656604447,.0006175430231490779];
function psi(r){let x=r,d=1,e=0;for(let j=1;j<=ae.length;j++){let s=Math.sin(2*j*r),c=Math.cos(2*j*r);x+=ae[j-1]*s;d+=2*j*ae[j-1]*c;e-=(2*j)**2*ae[j-1]*s;}return [x,d,e];}
function rawClock(data,r){
 const F=data.clock.F,cos=Math.cos(2*r),sin=Math.sin(2*r);let s=0,c=1,y=F[0]*r,dy=F[0],ddy=0;
 for(let j=1;j<F.length;j++){let ss=s*cos+c*sin,cc=c*cos-s*sin;s=ss;c=cc;y+=F[j]*s/j;dy+=2*F[j]*c;ddy-=4*j*F[j]*s;}return [y,dy,ddy];
}
function fromMat(data,m){let r=m;for(let j=0;j<10;j++){let [y,f]=rawClock(data,r);r-=(y-m)/f;}return r;}
function prepare(M,J){
 const waist=calculate(17),q=beginRun(M,J,c0,waist),h=q.h;
 let state=q.state,sl=null;const poly=[];
 for(let j=0;j<J;j++){if(j===0){poly.push(state.map(x=>[x,...Array.from({length:3},()=>new Float64Array(x.length))]));continue;}
  const t=j*h,l=sl??slope(state,q.clock.grid,t,c0),right=rk(state,q.clock.grid,t,h,c0);sl=slope(right,q.clock.grid,t+h,c0);poly.push(hermite(state,right,l,sl,h));state=right;
 }
 return {M,J,h,clock:q.clock,poly};
}
function speed(data,p,z,m,branch,S){
 const [r,J,H]=S,F=data.clock.F,cos=Math.cos(2*r),sin=Math.sin(2*r),A=m[0],N=m[4]*branch;
 let co=1,si=0,UV=((p[1][3][0]*z+p[1][2][0])*z+p[1][1][0])*z+p[1][0][0],U=N*UV,U1=0,U2=0,g=F[0],g1=0,g2=0;
 for(let k=1;k<F.length;k++){
  let ns=si*cos+co*sin,nc=co*cos-si*sin;si=ns;co=nc;let v=2*k,cf=2*F[k];
  g+=cf*co;g1-=cf*v*si;g2-=cf*v*v*co;
  if(k<=data.M){
   let ua=((p[0][3][k]*z+p[0][2][k])*z+p[0][1][k])*z+p[0][0][k];
   let va=((p[1][3][k]*z+p[1][2][k])*z+p[1][1][k])*z+p[1][0][k];
   let f=-2*ua*si+2*N*va*co,fp=v*(-2*ua*co-2*N*va*si);U+=f;U1+=fp;U2-=v*v*f;
  }
 }
 const v=-A*U/g,v1=(-A*U1-v*g1)/g,v2=(-A*U2-2*v1*g1-v*g2)/g;
 return [v,v1*J,v2*J*J+v1*H];
}
function step(x,dx,h){return x.map((v,i)=>v+h*dx[i]);}
function ray(data,states,forward,branch){
 const {h,J}=data,dt=forward?h:-h,z=forward?0:1;let st=states;
 for(let k=0;k<J;k++){const j=forward?k:J-1-k,p=data.poly[j],t=j*h,mer=[metric(t+h*z,c0),metric(t+.5*h,c0),metric(t+h*(1-z),c0)];
  st=st.map(x=>{const a=speed(data,p,z,mer[0],branch,x),b=speed(data,p,.5,mer[1],branch,step(x,a,.5*dt)),c=speed(data,p,.5,mer[1],branch,step(x,b,.5*dt)),d=speed(data,p,1-z,mer[2],branch,step(x,c,dt));return x.map((u,i)=>u+dt*(a[i]+2*b[i]+2*c[i]+d[i])/6);});
 }return st;
}
function jets(data,x,coord=rawClock.bind(null,data)){
 const [r,J,H]=x,[y,d,e]=coord(r);return [y,d*J,e*J*J+d*H];
}
const M=Number(process.argv[2]??1024),J=Number(process.argv[3]??2048),data=prepare(M,J);
const braw=ray(data,[[0,1,0]],false,-1)[0][0],b=rawClock(data,braw)[0],center=pi/2;
let offsets=[-.30,-.2,-.15,-.10,-.075,-.05,-.04,-.03,-.02,-.014,-.010,-.006,-.003,0,.003,.006,.010,.014,.020,.03,.05,.075,.10];
let list=[center,0,...offsets.map(h=>b+h),...[-.2,.2,.4].map(x=>x)];
let init=list.map(m=>{const r=fromMat(data,m),[y,d,e]=rawClock(data,r);return [r,1/d,-e/d**3];});
let st=init.slice(),hop=[];
for(let j=0;j<3;j++){st=ray(data,ray(data,st,true,1),false,-1);hop.push(st.map(x=>jets(data,x)));}
const obs=hop.at(-1).map((h,i)=>[list[i],h[0]-list[i]-pi,h[1]-1,h[2]]);
const rs=st[0][0],D=rawClock(data,rs),D0=rawClock(data,init[0][0]),p0=psi(init[0][0]),pc=psi(hop[0][0]&&fromMat(data,hop[0][0][0]));
const rawF1=hop[0][0][1]*D0[1]/rawClock(data,fromMat(data,hop[0][0][0]))[1];
console.log(JSON.stringify({M,J,p:Number(process.env.GUARDED_P),b,y0:pi-hop[0][0][0]-b,dNormal:1/(rawF1*pc[1]/p0[1]),obs}));
