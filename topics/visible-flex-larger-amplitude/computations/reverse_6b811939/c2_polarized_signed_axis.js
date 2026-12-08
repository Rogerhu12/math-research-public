'use strict';
const {diameter} = require('./c3_active_cold');
const k=2, d=k*k-1, pi=Math.PI;
const plus=(a,b,h)=>a.map((x,j)=>x+h*b[j]);
function rk4(f,s,y,h) {
  const a=f(s,y), b=f(s+h/2,plus(y,a,h/2)), c=f(s+h/2,plus(y,b,h/2)), e=f(s+h,plus(y,c,h));
  return y.map((x,j)=>x+h*(a[j]+2*b[j]+2*c[j]+e[j])/6);
}
function angle(t0,t1,k0,k1,L,u) {
  const delta=.12, m=((t1-t0)/L-delta*(k0+k1)/2)/(1-delta);
  const ramp=v=>v**3*(10-15*v+6*v*v), integral=v=>v**4*(2.5-3*v+v*v);
  if(u<=delta){const v=u/delta;return [t0+L*delta*(k0*v+(m-k0)*integral(v)),k0+(m-k0)*ramp(v)];}
  if(u>=1-delta){const v=(1-u)/delta;return [t1-L*delta*(k1*v+(m-k1)*integral(v)),k1+(m-k1)*ramp(v)];}
  return [t0+L*(delta*(k0+m)/2+(u-delta)*m),m];
}
function polar(C,t) {
  const w=Math.sin(t),p=Math.cos(t),g=Math.sqrt(1+C*w*w),r=w/g,z=(1-p/g)/(1+C),rho=w/(g+p),K=g**3;
  if(!t)return {p,w,r,z,K,B:0,f:0,T:0};
  const B=r*rho**k/k, T=(p/w*r+ k)*rho**k/(k*r), f=B*(k*p/w+1/r);
  return {p,w,r,z,K,B,f,T};
}
function shoot(P,t,N,want=false,iterations=8) {
  const [cn,tn,cs,tb,L1,L2]=P, north=polar(cn,tn), south=polar(cs,t),ts=[t,tb,pi-tn],ls=[L1,L2],ks=[0,0,north.K];
  let scale=north.r/south.r;
  for(let a=0;a<iterations;a++){
    ks[0]=south.K/scale;let dr=0;
    for(let j=0;j<2;j++)for(let i=0;i<=2*N;i++){
      let [th]=angle(ts[j],ts[j+1],ks[j],ks[j+1],ls[j],i/(2*N));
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
      const [theta,K]=angle(ts[j],ts[j+1],ks[j],ks[j+1],L,u),p=Math.cos(theta),w=Math.sin(theta),[r,z,B,T]=y;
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
function roots(P,N) {
  let last=null,out=[];
  for(let i=0;i<=30;i++){const t=.18+.09*i,h=shoot(P,t,N);if(Number.isFinite(h)&&last&&h*last[1]<0)out.push([last[0],t]);last=Number.isFinite(h)?[t,h]:null;}
  return out;
}
function body(P,br,N,tight=false){
  let [a,b]=br,iterations=tight?24:8,fa=shoot(P,a,N,false,iterations),fb=shoot(P,b,N,false,iterations);
  if(!(fa*fb<0))return;
  for(let i=0;i<(tight?46:28);i++){let t=(a+b)/2,h=shoot(P,t,N,false,iterations);if(!Number.isFinite(h))return;if(fa*h>0){a=t;fa=h;}else b=t;}
  return shoot(P,(a+b)/2,N,true,iterations);
}
function scan(w,b,Q,cloud=true,stride=2,visitor){
  let C=0,mark=0,support=Infinity,maxH=0,signBad=0,maxSwitchedK=0,minDet=Infinity,pts=[[0,0,0],[0,0,w.H]],at;const supports=Array(21).fill(Infinity);
  for(let h=0;h<3;h++)for(let i=0;i<w.ps[h].length;i++){
    const z=w.ps[h][i],{r,K,p,w:v}=z,B=b*z.B,f=b*z.f,T=b*z.T,zz=h?w.H-z.z:z.z;
    if(r<1e-10){const kap1=h===2?(1+.75*b*w.mu)/w.scale:1+.75*b,kap2=h===2?(1-.75*b*w.mu)/w.scale:1-.75*b;C=Math.max(C,Math.abs(kap1),Math.abs(kap2));continue;}
    if(K<0)maxH=Math.max(maxH,Math.abs(k*d*B/(r*v*v*(1+k*k*T*T))));
    const F1=v*T, Z1=k*p*T, F2=K*p*T+d*K*B/(r*v),Z2=-k*K*v*T+k*p*d*K*B/(r*v*v);
    const axial=Math.abs(Math.abs(r-k*B)-Math.abs(r+k*B));
    const dist=2*Math.hypot(k*B,f), Z=Math.max(Math.abs(zz),Math.abs(w.H-zz));
    const hor=r*r-k*k*B*B>=2*f*f&&Math.SQRT2*Z>=2*dist?dist:axial;
    if(hor>mark){mark=hor;at=[h,i,r,B,f];}
    for(let j=0;j<=Q;j++){
      let q=pi*j/(k*Q),c=Math.cos(k*q),s=Math.sin(k*q),cos=Math.cos(q),sin=Math.sin(q);
      function curv(y){
        const A=y*B,Z=y*f,U=p-k*y*F1*c,V=y*F1*s,W=v+y*Z1*c,X=d*A*s,Y=r,Zq=-k*Z*s;
        const nx=V*Zq-W*Y,ny=W*X-U*Zq,nz=U*Y-V*X,E=U*U+V*V+W*W,F=U*X+V*Y+W*Zq,G=X*X+Y*Y+Zq*Zq,det=nx*nx+ny*ny+nz*nz,dd=Math.sqrt(det);
        const L=(nx*(-v*K-k*y*F2*c)+ny*y*F2*s+nz*(p*K+y*Z2*c))/dd,M=(nx*d*y*F1*s+ny*p-nz*k*y*Z1*s)/dd,
          N=(nx*(-r+k*d*A*c)+ny*d*A*s-nz*k*k*Z*c)/dd;
        const Kt=(L*N-M*M)/det,H=(L*G-2*F*M+E*N)/(2*det);
        const pole=h?w.H:0,dir=h?-1:1,sp=-((r-k*A*c)*nx+A*s*ny+(z.z+Z*c-dir*(w.H/2-pole))*nz)/dd;
        if(visitor&&y===1){const horiz=r-k*A*c,az=A*s;visitor([(horiz*cos-az*sin),(horiz*sin+az*cos),pole+dir*(z.z+Z*c)],[(-nx*cos+ny*sin)/dd,(-nx*sin-ny*cos)/dd,-dir*nz/dd]);}
        return {H,Kt,det,C:Math.abs(H)+Math.sqrt(Math.max(0,H*H-Kt)),sp,slope:dir*nz/dd};
      }
      const a=curv(1),e=curv(-1);
      if(a.Kt>1e-10&&e.Kt>1e-10&&a.H*e.H<0){signBad++;maxSwitchedK=Math.max(maxSwitchedK,a.Kt);}
      for(let j=0;j<supports.length;j++)supports[j]=Math.min(supports[j],a.sp+(j-10)*w.H*.035*a.slope);
      C=Math.max(C,a.C,e.C);support=Math.min(support,a.sp);minDet=Math.min(minDet,a.det/(r*r));
      if(cloud&&(i%stride===0||i+1===w.ps[h].length)){for(let e of [-1,1]){let x1=(r-k*B*c)*cos-B*s*sin,y1=e*((r-k*B*c)*sin+B*s*cos),z1=zz+(h?-1:1)*f*c;pts.push([x1,y1,z1],[-x1,-y1,z1]);}}
    }
  }
  support=Math.max(...supports.map((s,j)=>Math.min(s,w.H*(.5+(j-10)*.035),w.H*(.5-(j-10)*.035))));
  const D=cloud?diameter(pts).D:0;return {C,D,CD:C*D,mark,ratio:mark/D,support,supRatio:support/D,maxH,signBad,maxSwitchedK,minDet,at};
}
module.exports={polar,shoot,roots,body,scan};
