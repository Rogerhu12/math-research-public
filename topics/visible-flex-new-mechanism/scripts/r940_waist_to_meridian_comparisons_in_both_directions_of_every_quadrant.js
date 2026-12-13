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
      Z.push([[xi,S+y*g,t*a],[yi,T+y*v,t*b],[zi,t*q,n],p]);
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


function far(n=4608){
 let least=2;
 function dot(x,y){return x[0]*y[0]+x[1]*y[1]+x[2]*y[2]}
 for(let i=0;i<n;i++){
  let t0=1-(1-i/n)**3,t1=1-(1-(i+1)/n)**3,t=(t0+t1)/2,B=guess(t);
  let {Z}=path(t,B,4096,256);
  for(let m of [0,256]){
   const [G,T,N,p]=Z[m],a=cs(p),b=sn(p);
   for(let j=0;j<=256;j++){
    if(Math.abs(m-j)*P/256<.646)continue;
    let y=Z[j][0],x=dot(y,T),u=dot(y,G)-1,v=dot(y,N);
    let g=u*a-v*b,z=u*b+v*a-R,s=g-Math.max(-.028,Math.min(.012,g));
    let Q=s*s+z*z,d=Math.sqrt(Q);
    if(!(Math.abs(d*d-Q)<1e-13&&d>0&&d<4))throw Error();
    least=Math.min(least,x*x+Math.max(0,d-R)**2)
   }
  }
 }
 return least
}
console.log(far())
function near(){
 let ratio=0;
 for(let i=0;i<325;i++)for(let j=0;j<1000;j++){
    let a=.002*i,b=.002*(i+1),l=.003*j,h=.003*(j+1);
    let L=1-.48*b*b+l*l-.83*b*h+.38/.544*Math.max(0,a*a*l*l-.056*b*h),
    D=.40+.88*b*h+1.862/.544*h*h,y=L*a*a/.2916;
    if(!(L>.66))throw Error()
    let q=D*.2916/(L*L*(1/3+y*(8/45+y*(4/35+y*.08))));
    ratio=Math.max(ratio,q)
 }
 return ratio
}
console.log(near())