'use strict';
const A=require('./c2_polarized_signed_axis'),polar=A.polar,k=2,d=3,pi=Math.PI;
const plus=(a,b,h)=>a.map((x,j)=>x+h*b[j]);
function rk4(f,s,y,h) {
  const a=f(s,y), b=f(s+h/2,plus(y,a,h/2)), c=f(s+h/2,plus(y,b,h/2)), e=f(s+h,plus(y,c,h));
  return y.map((x,j)=>x+h*(a[j]+2*b[j]+2*c[j]+e[j])/6);
}
function baseAngle(t0,t1,k0,k1,L,u) {
  const delta=.12, m=((t1-t0)/L-delta*(k0+k1)/2)/(1-delta);
  const ramp=v=>v**3*(10-15*v+6*v*v), integral=v=>v**4*(2.5-3*v+v*v);
  if(u<=delta){const v=u/delta;return [t0+L*delta*(k0*v+(m-k0)*integral(v)),k0+(m-k0)*ramp(v)];}
  if(u>=1-delta){const v=(1-u)/delta;return [t1-L*delta*(k1*v+(m-k1)*integral(v)),k1+(m-k1)*ramp(v)];}
  return [t0+L*(delta*(k0+m)/2+(u-delta)*m),m];
}

function angle(P,j,t0,t1,k0,k1,L,u){
 const a=baseAngle(t0,t1,k0,k1,L,u),x=2*u-1,t=u*(1-u),s=64*t**3,ds=192*t*t*(1-2*u),p=P.slice(6+j*3,9+j*3);
 if(!p.length)return a;const g=(p[0]||0)+(p[1]||0)*x+(p[2]||0)*(3*x*x-1)/2,dg=2*(p[1]||0)+6*x*(p[2]||0);
 return [a[0]+s*g,a[1]+(ds*g+s*dg)/L];}
function shoot(P,t,N,want=false,iterations=8) {
  const [cn,tn,cs,tb,L1,L2]=P, north=polar(cn,tn), south=polar(cs,t),ts=[t,tb,pi-tn],ls=[L1,L2],ks=[0,0,north.K];
  let scale=north.r/south.r;
  for(let a=0;a<iterations;a++){
    ks[0]=south.K/scale;let dr=0;
    for(let j=0;j<2;j++)for(let i=0;i<=2*N;i++){
      let [th]=angle(P,j,ts[j],ts[j+1],ks[j],ks[j+1],ls[j],i/(2*N));
      if(!(th>.025&&th<pi-.025))return;
      dr+=ls[j]*Math.cos(th)*(i===0||i===2*N?1:i%2?4:2)/(6*N);
    }
    let next=(north.r-dr)/south.r;
    if(!(next>.16&&next<15))return;
    if(Math.abs(next-scale)<1e-12){scale=next;break;}
    scale=next;
  }
  ks[0]=south.K/scale;
  let y=[scale*south.r,scale*south.z,scale*south.B,south.T], rows=[];
  for(let j=0;j<2;j++){
    const L=ls[j];
    function field(u,y,save=false){
      const [theta,K]=angle(P,j,ts[j],ts[j+1],ks[j],ks[j+1],L,u),p=Math.cos(theta),w=Math.sin(theta),[r,z,B,T]=y;
      if(save)return {r,z,B,T,K,p,w,f:(r*T+d*p*B/w)/k};
      return [L*p,L*w,L*w*T,L*d*K*B/(r*w*w)];
    }
    for(let i=0;i<N;i++){
      if(want)rows.push(field(i/N,y,true));
      y=rk4(field,i/N,y,1/N);if(!(y[0]>.015))return;
    }
    if(want&&j===1)rows.push(field(1,y,true));
  }
  const [r,z,B,T]=y,p=-north.p,w=north.w,f=(r*T+d*p*B/w)/k,norm=Math.hypot(B,f);
  const det=(B*north.f+f*north.B)/norm;
  if(!want)return det;
  const mu=(B*north.B-f*north.f)/(norm*norm);
  const sc=(x,L,m)=>({...x,r:x.r*L,z:x.z*L,K:x.K/L,B:x.B*m*L,T:x.T*m,f:x.f*m*L});
  return {P,t,scale,mu,H:z+north.z,ps:[Array.from({length:N+1},(_,i)=>polar(cn,tn*i/N)),rows.map(x=>sc(x,1,mu)),Array.from({length:N+1},(_,i)=>sc(polar(cs,t*i/N),scale,mu))]};
}
function body(P,br,N,tight=false){
  let [a,b]=br,iterations=tight?24:8,fa=shoot(P,a,N,false,iterations),fb=shoot(P,b,N,false,iterations);
  if(!(fa*fb<0))return;
  for(let i=0;i<(tight?46:28);i++){let t=(a+b)/2,h=shoot(P,t,N,false,iterations);if(!Number.isFinite(h))return;if(fa*h>0){a=t;fa=h;}else b=t;}
  return shoot(P,(a+b)/2,N,true,iterations);
}

function call(fn){const old=A.body;A.body=body;try{return fn();}finally{A.body=old;}}
module.exports={shoot,body,call};