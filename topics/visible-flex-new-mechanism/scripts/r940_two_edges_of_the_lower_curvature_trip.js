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

function root(x){let y=Math.sqrt(x);if(!(y>.2&&y<5&&Math.abs(y*y-x)<1e-13))throw Error('norm');return y}
function check(n,groups){
 let m={S:1,g:0,X:0,cur:0,curMinus:0,chiMinus:0,chi:0,high:0,low:0,cg:0};
 const ds=P/n;
 for(let i=0;i<groups;i++){
  let t0=1-(1-i/groups)**3,t1=1-(1-(i+1)/groups)**3,bl=1,bh=0;
  {
   for(let j=i*4608/groups;j<(i+1)*4608/groups;j++){
    let a=1-(1-j/4608)**3,b=1-(1-(j+1)/4608)**3,c=guess(.5*(a+b));
    bl=Math.min(bl,c-.002501);bh=Math.max(bh,c+.002501)
   }
  }
  let R1=t0*(bl+C)/(w*J),R2=t1*(bh+C)/(w*J),Z=[],front=0,back=0;
  for(let j=0;j<n;j++){
    let a=j*ds,b=(j+1)*ds,x=(a-P+.354+w)/w,y=(b-P+.354+w)/w,
    p0=D(b,bl),q0=D(a,bh),p=U+Math.min(t0*p0,t1*p0),q=U+Math.max(t0*q0,t1*q0);
    function pulse(z){return Math.max(0,Math.min(1,z/r,(1-z)/rr))}
    let l=R1*Math.min(pulse(x),pulse(y)),h=R2*Math.max(pulse(x),pulse(y)),
        m1=(x<=r+1e-9&&y>=-1e-9)?R2/(r*w):0,
        m2=(x<=1+1e-9&&y>=1-rr-1e-9)?R2/(rr*w):0;
    function K(t){return (1-A*cs(t))/sn(t)}
    let k=K(p),kq=K(q),u=p<=U&&q>=U?.55776:Math.min(k,kq),v=Math.max(k,kq),
     f=root((1+R*u)**2+(R*l)**2),F=root((1+R*v)**2+(R*h)**2),
     P1=Math.max(0,(A-cs(q))/sn(q))/sn(p),P2=Math.max(0,(cs(p)-A)/sn(p))/sn(p),
     ep=R*h*h*P1,em=R*h*h*P2,
     g=(A+R*((1+R*v)*m1+ep)/(f*f))/f,G=Math.max(0,(R*((1+R*v)*m2+em)/(f*f)-A)/f),
     a1=l/v,a2=h/u,H1=root(1+a1*a1),H2=root(1+a2*a2),
     C2=a2/(H2*f),C1=a1/(H1*F),S=root(1-C2*C2),S2=root(1-C1*C1),
     Y=Math.max(v+h*h/v,u+h*h/u),Jp=A*(1+a2*a2)+(m1+a2*h*P1)/u,
     Jn=Math.max(0,-A*(1+a1*a1)+(m2+a2*h*P2)/u);
    Z.push({g,G,f,F,C2,S,S2,Y,H1,Jp,Jn,front,x,y})
    front+=f*ds
  }
  for(let j=n-1;j>=0;j--){
    let z=Z[j];z.dist=Math.min(z.front,back);back+=ds*z.f
  }
  for(let j=0;j<n;j++){
   let {g,G,f,F,C2,S,S2,Y,H1,Jp,Jn,dist,x,y}=Z[j];
   let len=.052,xi=.058*C2,d=.028,base=.018,top=.408,end=.684;
   for(let t=0;t<5;t++){
    let s=dist-xi,u=s<=base?0:s<top?(s-base)**2/(.39*.666):s<end?1-(s-end)**2/(.276*.666):1;
    d=Math.min(d,.028-.025*.937*u+.00001)
    len=Math.min(len,d/(S-.92*len))
    xi=Math.min(xi,len*C2*1.11)
   }
   let L=.022,XF=1.11*L*C2;
   for(let t=0;t<5;t++)L=Math.min(L,.012/(S-.92*L))
   XF=1.11*L*C2;
   let ch=Y/(1+R*Y-Jp*len/H1),cp=Y/(1+R*Y-Jn*L/H1)
   if(!(1-Jp*len/H1>.6&&1-Jn*L/H1>.6))throw Error('jacobian');
   let cur=0,high=0,low=0,cm=0;
   function bound(dx,sg){
    let lim=Math.ceil(dx/(1.15*ds)+.00001)+1;
    for(let a=0;a<=lim;a++){
     let j0=Math.min(n-1,Math.max(0,j+a*sg)),{g:b,G:h}=Z[j0];
     if(sg===1){
      let t=Math.min(1,S2+C2*1.62*XF);
      cur=Math.max(cur,root((Math.max(.38,b,h/(1-.012*h)))**2+(cp*t*t)**2))
     }else{
      let t=Math.min(1,S2+C2*(1.62*xi+.080));
      let L=Math.max(.25,h+.207,b-.184);
      if(b>1.0){if(Z[j0].x<-.004||Z[j0].x>.223)throw Error('ramp')
       high=Math.max(high,root((L/(1-d*b))**2+(ch*t*t)**2));
      }else{
       L=Math.max(.25,h+.207,b+.29);
       low=Math.max(low,root((L/(1-d*b))**2+(ch*t*t)**2))
      }
     }
    }
   }
   bound(XF,1);bound(xi,-1);
   cm=Math.max(high,low);
   let o={S,g,G,X:Y,cur,curMinus:cm,chiMinus:ch,chi:cp,high,low,cg:C2};
   for(let key in o){let a=o[key];if(key==='S'?m[key]>a:!(a<=m[key])){m[key]=a}}
  }
 }
 return m
}
console.log(check(1280,96))