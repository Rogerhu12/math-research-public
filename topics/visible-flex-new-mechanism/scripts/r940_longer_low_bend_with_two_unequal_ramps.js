"use strict";
const P=1.5707963267948966,U=.5916886424265441,A=.83,R=.272,L=.077,C=U-L,
 w=1.19,r=.22,rr=.17,J=1-.5*(r+rr);
function sinc(x){
 let x2=-x*x,y=1,t=1;
 for(let i=1;i<=9;i++){t*=x2/((2*i)*(2*i+1));y+=t}return y
}
function sn(x){return x*sinc(x)}
function cs(x){let q=sn(x/2);return 1-2*q*q}
function F(s){
 const z=(s-P+.354+w)/w;
 return z<=0?0:z<r?z*z/(2*r*J):z<=1-rr?(z-r/2)/J:z<1?1-(1-z)*(1-z)/(2*rr*J):1
}
function D(s,B){return B-(B+C)*F(s)}
function kbar(s,t,B){let e=D(s,B),m=t*e/2;return e*sinc(m)*sn(U+m)/sn(U+2*m)}
function path(t,B,N,M=0){
 let h=P/N,y=t*t,xi=1,yi=0,zi=0,g=0,v=0,q=0,a=0,b=0,n=1,S=0,T=1,X=0,Z=[],hs=sn(h),hc=cs(h),sl=0;
 for(let i=0;i<=N;i++){
   if(M && i%(N/M)===0){
      let s=i*h,p=U+t*D(s,B),u=sn(p),c=cs(p),
      x0=(1+R*u)*xi+R*c*zi,x1=(1+R*u)*(S+y*g)+R*c*t*q,x2=(1+R*u)*t*a+R*c*n;
      Z.push([xi,a,x0,x1,x2,sl]);
      let k=(1-A*c)/u,z=(s-P+.354+w)/w,j=t*(B+C)*Math.max(0,Math.min(1,z/r,(1-z)/rr))/(w*J);
      let V=Math.sqrt((1+R*k)**2+R**2*j**2);
      if(!(V>1&&V<2&&Math.abs(V*V-((1+R*k)**2+R**2*j**2))<1e-12))throw Error("speed");
      if(M===1024){let n1=(c*xi-u*zi)*(1+R*k)+R*j*yi,n2=(c*(S+y*g)-u*t*q)*(1+R*k)+R*j*(T+y*v),n3=(c*t*a-u*n)*(1+R*k)+R*j*t*b;Z[Z.length-1].push(n1/V,n2/V,n3/V)}
      if(i<N)sl+=P/M*V;
   }
   if(i===N)break;
   let f=kbar((i+.5)*h,t,B),l=t*f,k=1+l*l,u=h*(1-k*h*h/6),e=h*h/2*(1-k*h*h/12);
   X+=Math.abs(f)*h;
   let dv=-xi+l*zi,dx=u*yi+e*dv;
   xi+=dx;yi+=u*dv-e*k*yi;zi-=l*dx;
   let db=-a+f*n,da=u*b+e*db;
   a+=da;b+=u*db-e*k*b;n-=y*f*da;
   let w1=-g+f*q,w2=-k*v-f*f*T,w3=-k*w1+f*f*S,w4=-k*w2+f*f*T;
   let dg=h*(v+h/2*(w1+h/3*(w2+h/4*w3)));
   g+=dg;v+=h*(w1+h/2*(w2+h/3*(w3+h/4*w4)));
   let ds=hs*T+(hc-1)*S;
   q-=f*(ds+y*dg);
   T=hc*T-hs*S;S+=ds;
 }
 return {v,X,Z,yi,b,sl};
}
function guess(t){
 let l=.15,r=.72;
 for(let i=0;i<19;i++){
   let m=(l+r)/2;
   if(path(t,m,96).v<0)l=m;else r=m;
 }
 let B=(l+r)/2;
 let o=path(t,B,512),p=path(t,B+.0002,512);
 let value=B-.0002*o.v/(p.v-o.v);
 return Math.round(1e7*value)/1e7;
}

function test(t0,t1,B,rad,N,M){
 let t=(t0+t1)/2,e=(t1-t0)/2+1e-13;
 if(!(t0>=-1e-14&&t1<=1+1e-14&&B-rad>.15&&B+rad<.71))throw Error("input")
 let {v,X,Z,yi,b,sl}=path(t,B,N,M),h=P/N,d=P/M;
 let JT=0,JB=0,JA=0,JD=0,wmin=5,unc=0;
 for(let i=0;i<M;i++){
  let l=i*d,r=(i+1)*d,f=F(l),u=F(r),dm=D(r,B-rad),dp=D(l,B+rad),m=Math.max(Math.abs(dm),Math.abs(dp));
  let p=U+Math.min(t0*dm,t1*dm),z=U+Math.max(t0*dp,t1*dp);
  let dc=.17/sn(p)**2+A/(1+cs(z)),dc0=.17/sn(z)**2+A/(1+cs(p));
  JA+=d*dc*m;
  JB+=d*dc*(1-f);
  JT+=d*m*m*(.065*sn((U+z)/2)/sn(p)+(.25*t1*m+.5*sn((U+z)/2))/sn(p)**2);
  let [x,a]=Z[i],[y,c]=Z[i+1];
  let wt=Math.min(a*yi-x*b,c*yi-y*b)-d*(X+.001);
  wmin=Math.min(wmin,wt);
  JD+=d*wt*dc0*(1-u);
 }
 JA+=1e-7;JB+=1e-7;JT+=1e-7;JD-=1e-7;
 // The two errors are first for kappa, second for kappa/t.
 let H=185*h*h+3e-7,EA=e*JA+H,ET=e*JT+H;
 X+=1e-7;
 let ER=(ET+X*EA)*(X+ET+1e-3)+X*ET+1e-7;
 let G=EA+t1*rad*JB,H1=ET+rad*JB;
 let Werr=2*H1+4*X*G+1e-6,der=JD-Werr*JB;
 let shot=der*rad-Math.abs(v)-ER,
     wm=wmin-Werr;
 return {t,B,X,EA,ET,G,H1,Werr,wm,der,shot,d,sl,Z,yi,b};
}

function reach(box){
 let {Z,sl,b,yi,t}=box,M=Z.length-1,min2=100;
 for(let i=0;i<=M;i++){
   let u=Z[i],x=u[2],v=u[3],z=u[4];
   u[2]=v;u[3]=yi*x+t*b*z;u[4]=-t*b*x+yi*z;
 }
 for(let i=0;i<=M;i++){
  let u=Z[i],x=u[2],y=u[3],z=u[4],p=u[5];
  for(let j=i;j<=M;j++){
   let v=Z[j],q=v[5],Z2=(v[4]-z)**2;
   let X1=(v[2]-x)**2+Z2,X2=(v[2]+x)**2+Z2,Y1=(v[3]-y)**2,Y2=(v[3]+y)**2;
   if(q-p>=1.715)min2=Math.min(min2,X1+Y1);
   if(q+p>=1.715)min2=Math.min(min2,X2+Y1);
   if(2*sl-q-p>=1.715)min2=Math.min(min2,X1+Y2);
   if(2*sl-q+p>=1.715)min2=Math.min(min2,X2+Y2);
  }
 }
 return min2;
}

function check(count,N,M){
 let prev=0,rad=.0025,m={minW:1,minD:2,minShot:2,maxX:0,maxB:0,maxG:0,min2:9,step:0,first:0,last:0};
 for(let i=0;i<count;i++){
  let t0=1-(1-i/count)**3,t1=1-(1-(i+1)/count)**3,t=(t0+t1)/2,B=guess(t);
  
  m.maxB=Math.max(m.maxB,B+rad);
  let box=test(t0,t1,B,rad,N,M),{X,G,der,shot,wm}=box;
  m.minW=Math.min(m.minW,wm);m.minD=Math.min(m.minD,der);
  m.minShot=Math.min(m.minShot,shot);
  m.maxX=Math.max(m.maxX,X);m.maxG=Math.max(m.maxG,G);
  m.min2=Math.min(m.min2,reach(box));
  if(i)m.step=Math.max(m.step,Math.abs(prev-B));else m.first=B;
  prev=B;
 }
 m.last=prev;return m;
}
function endpoint(){
 let t=1,B=guess(t),q=test(t,t,B,.00005,16384,1024);
 let m=-q.yi,C=-q.b*t,H=U+t*B,l=U-t*windowC;
 let {wm,der,shot,G}=q;
 reach(q);
 let last=q.Z.at(-1),xEnd=last[2],zEnd=last[4],a=1+R*sn(l),b=R*cs(l);
 let x=(xEnd*a-zEnd*b)/(a*a+b*b),Z=(zEnd*a+xEnd*b)/(a*a+b*b);
 let ny=m*sn(H)+C*cs(H),u=m*cs(H)-C*sn(H),nx=x*sn(l)+Z*cs(l),v=x*cs(l)-Z*sn(l);
 let max2=0,tips=[];
 for(let p of q.Z){let Q=[p[7],q.yi*p[6]+t*q.b*p[8],-t*q.b*p[6]+q.yi*p[8]];for(let d of [-.032,.0125])tips.push([Math.abs(p[2]+Q[0]*d),Math.abs(p[3]+Q[1]*d),p[4]+Q[2]*d]);}
 let dia2=0;for(let p of tips)for(let z of tips)dia2=Math.max(dia2,(p[0]+z[0])**2+(p[1]+z[1])**2+(p[2]-z[2])**2);
 for(let p of q.Z)for(let z of q.Z)max2=Math.max(max2,(Math.abs(p[2])+Math.abs(z[2]))**2+(Math.abs(p[3])+Math.abs(z[3]))**2+(p[4]-z[4])**2);
 return {B,wm,der,shot,G,m,C,x,Z,ny,u,nx,v,max2,dia2}
}
const windowC=C;
console.log(endpoint());console.log(check(4608,4096,256));
