// Numerical experiment, no interval certification.
// Run with Node without dependencies. The default compares three fixed-input
// evaluations. Use --fit for a new fit and --rows only to export the frame.
'use strict';
function newsolver(o={}){
 let {n=6,N=20,b=1,q=2.2,S=40,Nt=30,Nit=20,Nr=6,K=2*n+2}=o, ne=N+1, step=Math.PI/(2*N), pi=Math.PI, max=Math.max, abs=Math.abs;
 function buf(n){return new Float64Array(n)}
 let D=buf(2*ne*ne);
 for(let i=0;i<=N;i++)for(let j=0;j<=N;j++)for(let k=1;k<N;k++){
 let w=4*k/N; D[i*ne+j]-=w*Math.sin(pi*k*i/N)*Math.cos(pi*k*j/N)*(j==0||j==N?.5:1);D[ne*ne+i*ne+j]+=w*Math.cos(pi*k*i/N)*Math.sin(pi*k*j/N)
 }
 // The initial parameter eta is the turning angle. Preserve theta as a state.

function setup(f,p,d,N,func){
 let A=[],dx=d/(2*N);
 for(let i=0;i<=2*N;i++){
   let x=dx*i,u=func(x),v=func(x+dx/2),w=func(x+dx);
   A.push([f,p,u]);if(i===2*N)break;
   let g1=u*f,f2=p+g1*dx/2,g2=v*(f+p*dx/2),f3=p+g2*dx/2,g3=v*(f+f2*dx/2),f4=p+g3*dx,g4=w*(f+f3*dx);
   f+=dx*(p+2*f2+2*f3+f4)/6;p+=dx*(g1+2*g2+2*g3+g4)/6
 }
 return A;
}

let {a=1,d=1,t1=.32,h=.31,t2=.427,Nw=32,Nm=16,frac=.125}=o;
function profile(t1,t2){
 const s=frac, first=t1/d/(1-s*.5),mid=h/a/(1-s),last=t2/b/(1-s),end=s*last;
 function smooth(x){return x<=0?0:x>=1?1:x*x*(3-2*x)}
 let Y=setup(1,0,first,Nw,x=>-d*d*smooth((1-x/first)/s)),
     G=setup(...Y.at(-1).slice(0,2),mid,Nm,x=>a*a*smooth(x/(mid*s))*smooth((1-x/mid)/s)),
     J=setup(...G.at(-1).slice(0,2),last,S,x=>-b*b*smooth(x/(last*s))*smooth((1-x/last)/s)),
     F=setup(...J.at(-1).slice(0,2),end,Nr,x=>q*q*smooth(x/end));
 return [[Y,first/Nw],[G,mid/Nm],[J,last/S],[F,end/Nr]];
}
function linear(Y,j,mode=0){
 let v=1,w=0,idx=0;
 for(let [A,d] of Y){for(let i=0;i<A.length-1;i+=2){
   let u=j*j*A[i][2],y=j*j*A[i+1][2],z=j*j*A[i+2][2];
   let g1=u*v,f2=w+g1*d/2,g2=y*(v+w*d/2),f3=w+g2*d/2,g3=y*(v+f2*d/2),f4=w+g3*d,g4=z*(v+f3*d);
   v+=d*(w+2*f2+2*f3+f4)/6;w+=d*(g1+2*g2+2*g3+g4)/6
 }
 if(++idx===2&&mode)return w/j+a*v;}
 return w+j*q*v;
}

function tune(u=t1,t=t2){
 for(let i=0;i<16;i++){
   let yy=profile(u,t),v=linear(yy,2),w=linear(yy,4);if(Math.max(Math.abs(w),Math.abs(v))<1e-11)break;
   let eps=1e-6,ya=profile(u+eps,t),yb=profile(u,t+eps),a=(linear(ya,2)-v)/eps,c=(linear(ya,4)-w)/eps;
   let d1=(linear(yb,2)-v)/eps,d2=(linear(yb,4)-w)/eps,det=a*d2-c*d1;
   u-=(v*d2-w*d1)/det;t-=(a*w-c*v)/det;
 }
 return [u,t];
}
function centerline(c,y){
 for(let i=0;i<=N;i++){
  let eta=i*step,p=4*ne+8+12*i,C=Math.cos(eta),S=Math.sin(eta);
  y[p]=C;y[p+1]=S;
  for(let k=0;k<n;k++){
    let a=2*(k+1),w=c[k]*.5;
    y[p]+=w*(Math.cos((1+a)*eta)/(1+a)+Math.cos((1-a)*eta)/(1-a));
    y[p+1]+=w*(Math.sin((1+a)*eta)/(1+a)+Math.sin((1-a)*eta)/(1-a))
  }
  y[p+5]=1;y[p+6]=-S;y[p+7]=C;y[p+9]=C;y[p+10]=S;
 }
}
function waist(c,derived=false){
 let y=buf(4*ne+8+(derived?12*ne:0)),C=[1,1];
 for(let k=0;k<n;k++){let j=2*(k+1);C[0]+=c[k]/(1-j*j);C[1]+=c[k]*(-1)**(k+1)/(1-j*j)}
 for(let i=0;i<=N;i++){
 let x=step*i,w=1,t=x;
 for(let k=0;k<n;k++){let j=2*(k+1);w+=c[k]*Math.cos(j*x);t+=c[k]*Math.sin(j*x)/j}
 y[4*i]=w;y[4*i+1]=0;y[4*i+2]=1;y[4*i+3]=t;
 }
 y[4*ne+0]=C[0]; y[4*ne+3]=C[1];if(derived)centerline(c,y);return y;
 }
 function transport(y,[middle,dx],derived=false){
 let S=(middle.length-1)/2,z=buf(y.length),k1=buf(y.length),k2=buf(y.length),k3=buf(y.length),k4=buf(y.length),peak=0,wmin=99,hmin=99,ax=[y[4*ne],y[4*ne+3]];
 function deriv(x,y,dy,B){
 let f,p;[f,p,B]=B;
 let g=1+p*p,S=p*f/g,A=Math.sqrt(g);
 for(let i=0;i<=N;i++){
 let W=y[4*i],V=y[4*i+1],H=y[4*i+2],dW=0,dV=0;
 for(let j=0;j<=N;j++){dW+=D[i*ne+j]*y[4*j];dV+=D[ne*ne+i*ne+j]*y[4*j+1]}
 let J=S*(B-B*W*W-V*V);
 dy[4*i]=-dV/H-W*J;dy[4*i+1]=B*dW/H+S*V*(B+B*W*W+V*V);dy[4*i+2]=H*J;dy[4*i+3]=-V;
 if(W<wmin)wmin=W;if(H<hmin)hmin=H;
 if(i==0||i==N||derived){
 if(derived){
 let pt=4*ne+8+12*i,v=A/(f*f),w=V/f,C=B*W*f/g,D=V*p/A;
 for(let j=pt;j<pt+3;j++){
  dy[j]=v*y[j+3]-w*y[j+6];
  dy[j+3]=D*y[j+6]-C*y[j+9];
  dy[j+6]=-D*y[j+3];dy[j+9]=C*y[j+3]
 }
}
 // m=V f²/(g W), n=f/(A W), k=f³/(A³)*(B W+V²/W)
 let k=f**3/(A*g)*(B*W+V*V/W),m=V*f*f/(g*W),l=f/(A*W),peak0=(abs(k+l)+Math.sqrt((k-l)**2+4*m*m))/2;
 peak=max(peak,peak0)
 if(i==0||i==N){
 let t=4*ne+(i==0?0:3),v=A/(f*f),phi=y[t+2];dy[t]=-v*Math.sin(phi);dy[t+1]=v*Math.cos(phi);dy[t+2]=v*k;
 ax[i==0?0:1]=max(ax[i==0?0:1],y[t]);
 }
 }
 }
 }

 let parallel=[],points=[],arc=0;
 function speed([f,p]){return Math.hypot(1,p)/(f*f)}
 if(derived){parallel.push([0,...middle[0]]);points.push(y.slice())}
 for(let k=0;k<S;k++){
  let x=k*dx;
  deriv(x,y,k1,middle[2*k]);for(let i=0;i<y.length;i++)z[i]=y[i]+k1[i]*(dx/2)
  deriv(x+dx/2,z,k2,middle[2*k+1]);for(let i=0;i<y.length;i++)z[i]=y[i]+k2[i]*(dx/2)
  deriv(x+dx/2,z,k3,middle[2*k+1]);for(let i=0;i<y.length;i++)z[i]=y[i]+k3[i]*dx
  deriv(x+dx,z,k4,middle[2*k+2]);for(let i=0;i<y.length;i++)y[i]+=(k1[i]+2*k2[i]+2*k3[i]+k4[i])*dx/6
  if(derived){points.push(y.slice());arc+=dx/6*(speed(middle[2*k])+4*speed(middle[2*k+1])+speed(middle[2*k+2]));parallel.push([arc,...middle[2*k+2]])}
  if(wmin<=0||hmin<=0||!isFinite(y[0]))return {wmin,hmin,peak:Infinity}
 }

 let [f,p]=middle.at(-1),g=1+p*p;
  let U=buf(n+1),V=buf(n+1),A=buf(n+1),B0=buf(n+1);
 for(let i=0;i<=N;i++){
 let W=y[4*i],v=y[4*i+1],H=y[4*i+2],t=y[4*i+3],w=(i==0||i==N?1:2)*H/N/g;
 for(let j=0;j<=n;j++){U[j]+=w*(1-W)*Math.cos(2*j*t);V[j]+=w*v*Math.sin(2*j*t)/q}
 }
 U[0]*=.5;
 for(let j=0;j<=n;j++){A[j]=(U[j]-V[j])*.5;B0[j]=(U[j]+V[j])*.5}

 return {points,parallel,y,peak,wmin,hmin,ax,A,B0,U,V,p,f,g}
}
 let ci=buf((n+1)*(K+1)),si=buf(ci.length);
 for(let k=0;k<=n;k++) for(let j=0;j<=K;j++){ci[j*(n+1)+k]=Math.cos(pi*k*j/K);si[j*(n+1)+k]=Math.sin(pi*k*j/K)}
 // Cubic Lagrange panel weights for the exact integrating factors.
 let bf=buf(6*(n+1)*(Nt+1)),br=buf(bf.length);
 for(let sign of [-1,1])for(let k=0;k<=n;k++)for(let i=0;i<=Nt;i++){
 let m=n+1,j=2*k;if(sign<0&&i==0||sign>0&&(i==Nt||k==0))continue;
 let idx=(i*m+k)*6,bg=sign<0?bf:br,u=sign<0?j+2:j-2,t=sign<0?(i-1)/i:i/(i+1),a=t**u;
 bg[idx]=a;
 let off=sign<0?(i==1?-2:i==Nt?0:-1):(i==0?0:i==Nt-1?-2:-1);
 bg[idx+1]=i+sign*off;
 let M=[u==0?(i==0?0:Math.log1p(1/i)):(1-a)/u];
 for(let d=1;d<=3;d++){
 if(i==0){M[d]=u==0?1/d:0; continue}
 M[d]=u==sign*d?i*i*(Math.log1p(1/i)-2/(i+1)+(1-t*t)/2):(d*i*M[d-1]-a)/(u-sign*d)
 }
 if(i==0&&u>0)M[0]=0;
 for(let l=0;l<4;l++){
 let P=[1];for(let m=0;m<4;m++)if(l!=m){
 let K=Array(P.length+1).fill(0);for(let v=0;v<P.length;v++){K[v+1]+=P[v]/(l-m);K[v]-=P[v]*(m+off)/(l-m)}P=K
 }
 bg[idx+2+l]=M.reduce((s,v,d)=>s+v*P[d],0)
 }
 }
 // Damped variables U,V are regular at y=0. The two Fourier signs
 // have opposite directions of integration. The free data are A_j(1).
 function cap(outer){
 let {alpha,bet,A}=outer;if(!(alpha>0))return null;
 let M=Nt,m=n+1,d=buf(M+1),gm=buf(M+1),r=buf(M+1),p=buf(m*(M+1)),b=buf(m*(M+1)),c=buf(M+1),T=buf(m*(M+1)),peak=outer.peak;
 for(let i=0;i<=M;i++){
 let y=i/M;r[i]=y;d[i]=y*y+q*q*(alpha-bet*y*y)**2;gm[i]=q*q*(alpha*alpha-bet*bet*y**4)
 for(let k=1;k<=n;k++)p[i*m+k]=A[k]*y**(2*k-2)
 }
 
 let P=outer.P,len=P.length-1,dx=outer.dx,Np=len*m;
 const U=buf(Np+m),V=buf(Np+m),Z=buf(Np+m),Y=buf(Np+m),F=buf(Np+m),H=buf(Np+m),CX=buf(Np),CV=buf(Np);
 let g=P.map(x=>1+x[1]*x[1]),pf=P.map(x=>x[0]*x[1]),B=P.map(x=>x[2]),T11=buf(Np),T12=buf(Np),inv=buf(Np),r11=buf(Np),r12=buf(Np),r21=buf(Np),r22=buf(Np),err;
 for(let k=1;k<=n;k++)Z[Np+k]=outer.left?a:q;
 for(let i=len-2;i>=0;i-=2)for(let k=0;k<=n;k++){
  let l=i*m+k,r=l+2*m,j=2*k,a=j*dx/6,b=3*a,c=j*j*dx*dx/12;
  let I=1+c*B[i+2],J=b,K0=a*(B[i+2]+2*B[i+1]),L=1+c*B[i+1],den=I*L-J*K0;
  r11[l]=L/den;r12[l]=J/den;r21[l]=K0/den;r22[l]=I/den;
  let p=1+c*B[i],v=a*(B[i]+2*B[i+1]);
  T11[l]=r11[l]*p+r12[l]*v;T12[l]=r11[l]*b+r12[l]*L;
  let t21=r21[l]*p+r22[l]*v,t22=r21[l]*b+r22[l]*L;
  inv[l]=1/(t22+Z[r]*T12[l]);Z[l]=(t21+Z[r]*T11[l])*inv[l];
 }
 for(let iter=0;iter<Nit;iter++){
  let stepErr=0;U[Np]=c[M];for(let k=1;k<=n;k++)Y[Np+k]=outer.left?outer.link[k-1]:2*q*b[M*m+k];
  for(let i=len-2;i>=0;i-=2)for(let k=0;k<=n;k++){
   let l=i*m+k,r=l+2*m,u=2*k*dx/2;
   let a=dx/6*(F[l]+4*F[l+m]+F[r]+u*(H[l]-H[r]));
   let w=dx/6*(H[l]+4*H[l+m]+H[r]+u*B[i+1]*(F[l]-F[r]));
   CX[l]=r11[l]*a+r12[l]*w;CV[l]=r21[l]*a+r22[l]*w;
   if(k)Y[l]=(Y[r]-CV[l]-Z[r]*CX[l])*inv[l];
   else U[l]=U[r]-CX[l];
  }
  if(outer.left){let off=outer.U[0]-U[0];for(let i=0;i<=len;i+=2)U[i*m]+=off}
  for(let k=1;k<=n;k++){U[k]=outer.U[k];if(!len)V[k]=Y[k]-Z[k]*U[k]}
  for(let i=0;i<len;i+=2)for(let k=0;k<=n;k++){
   let l=i*m+k,r=l+2*m,j=2*k;
   V[l]=Y[l]-Z[l]*U[l];if(k)U[r]=T11[l]*U[l]+T12[l]*V[l]+CX[l];
   V[r]=Y[r]-Z[r]*U[r];
   U[l+m]=.5*(U[l]+U[r])+dx/8*(j*(V[l]-V[r])+F[l]-F[r]);
   V[l+m]=.5*(V[l]+V[r])+dx/8*(j*(B[i]*U[l]-B[i+2]*U[r])+H[l]-H[r]);
  }
  for(let i=0;i<=len;i++){
   let l=i*m,tmp=buf(m);
   for(let j=0;j<=K;j++){
    let u=U[l],v=0;for(let k=1;k<=n;k++){u+=U[l+k]*ci[j*m+k];v+=V[l+k]*si[j*m+k]}
    let h=(j===0||j===K?1:2)/K*(B[i]*u*u+v*v)/(1+g[i]*u);
    for(let k=0;k<=n;k++)tmp[k]+=h*ci[j*m+k];
   }
   tmp[0]*=.5;
   for(let k=0;k<=n;k++){
    let a=-pf[i]*tmp[k],b=-2*k*g[i]*tmp[k],rel=o.rel??1;
    stepErr=max(stepErr,abs(F[l+k]-a),abs(H[l+k]-b));
    F[l+k]+=rel*(a-F[l+k]);H[l+k]+=rel*(b-H[l+k]);
   }
  }
  if(outer.left){err=stepErr;if(!isFinite(err)||err<1e-12)break;continue}
  for(let k=1;k<=n;k++){
   A[k]=U[Np+k]-b[M*m+k];
   stepErr=max(stepErr,abs(A[k]-p[M*m+k]));p[M*m+k]=A[k];
  }

 T.fill(0);
 for(let i=0;i<=M;i++)for(let j=0;j<=K;j++){
 let u=c[i],v=0;
 for(let k=1;k<=n;k++){u+=(p[i*m+k]+b[i*m+k])*ci[j*m+k];v+=(b[i*m+k]-p[i*m+k])*si[j*m+k]}
 let w=(j==0||j==K?1:2)/K*(u*u+v*v)/(1+d[i]*u);
 for(let k=0;k<=n;k++)T[i*m+k]+=w*ci[j*m+k]*(k==0?.5:1)
 }
 err=stepErr;
 let relax=o.rel??1;
 for(let k=0;k<=n;k++){
 let j=2*k;
 let bs=0;
 if(k==0)bs=gm[0]*T[0]/2;
 for(let i=1;i<=M;i++){
 let idx=(i*m+k)*6;bs*=bf[idx];let ii=bf[idx+1];for(let v=2;v<6;v++){let ix=ii+2-v;bs+=bf[idx+v]*(gm[ix]+j*d[ix])*T[ix*m+k]*(k?.5:1)}
 if(k){err=max(err,abs(bs-b[i*m+k]));b[i*m+k]+=relax*(bs-b[i*m+k])}
 else{err=max(err,abs(bs-c[i]));c[i]+=relax*(bs-c[i])}
 }
 if(k==0)continue;
 let ps=A[k];
 for(let i=M-1;i>=0;i--){
 let idx=(i*m+k)*6;ps*=br[idx];let ii=br[idx+1];for(let v=2;v<6;v++){let ix=ii+v-2;ps-=br[idx+v]*(gm[ix]-j*d[ix])*T[ix*m+k]*.5}
 err=max(err,abs(ps-p[i*m+k]));p[i*m+k]+=relax*(ps-p[i*m+k])
 }
 }
 c[0]=d[0]*p[1]**2/(1+Math.sqrt(1+d[0]**2*p[1]**2));
 if(!isFinite(err)||err<1e-12)break;
 }
 return {p,b,c,err,T,d,gm,U,V}
 }
 function bridge(w,I,[P,dx],derived){
  let y=buf(w.y.length),peak=0,traceerr=0,points=[],parallel=[];
  let r=buf(12),ss=buf(12),u=buf(12),v=buf(12),z=buf(12);
  function deriv(x,a,Z){
   let [,,s,k,m]=a;
   for(let i=0;i<3;i++){Z[i]=s*x[i+3];Z[i+3]=-s*k*x[i+9];Z[i+6]=-s*m*x[i+9];Z[i+9]=s*(k*x[i+3]+m*x[i+6])}
  }
  function calc(i,t){
   let [f,p,B]=P[i],g=1+p*p,A=Math.sqrt(g),idx=i*(n+1),u=I.U[idx],v=0;
   for(let k=1;k<=n;k++){u+=I.U[idx+k]*Math.cos(2*k*t);v+=I.V[idx+k]*Math.sin(2*k*t)}
   let l=1+g*u,k=(f/A)**3*(B+g*g*v*v)/l,m=f*f*v,J=f/A*l;
   peak=max(peak,(abs(k+J)+Math.hypot(k-J,2*m))/2);
   return [l,v*g/l,A/(f*f),k,m,J]
  }
  let arc=w.parallel.at(-1)?.[0];
  function speed([f,p]){return Math.hypot(1,p)/(f*f)}
  if(derived)for(let j=0;j<P.length-1;j+=2){
    arc+=dx*(speed(P[j])+4*speed(P[j+1])+speed(P[j+2]))/6;
    parallel.push([arc,...P[j+2]]);points.push(buf(y.length));
  }
  for(let i=0;i<=N;i++){
   let t=w.y[4*i+3],dt=w.y[4*i]*w.y[4*i+2],idx=4*ne+8+12*i;
   if(derived){
    let p=w.y.slice(idx,idx+12),a1=calc(0,t);
    traceerr=max(traceerr,abs(a1[0]-1/w.y[4*i]),abs(a1[1]-w.y[4*i+1]));
    for(let j=0;j<P.length-1;j+=2){
     let b1=calc(j+1,t),b2=calc(j+2,t);
     deriv(p,a1,u);v.set(u);z.set(u);
     for(let it=0;it<7;it++){
      for(let k=0;k<12;k++){
       r[k]=p[k]+dx/24*(5*u[k]+8*v[k]-z[k]);ss[k]=p[k]+dx/6*(u[k]+4*v[k]+z[k]);
      }
      deriv(r,b1,v);deriv(ss,b2,z);
     }
     p.set(ss);a1=b2;
     let row=points[j/2];row.set(ss,idx);row.set([1/b2[0],b2[1],dt*b2[0],t],4*i);
    }
    y.set(p,idx)
   }
   let a=calc(P.length-1,t);y.set([1/a[0],a[1],dt*a[0],t],4*i);
  }
  return {y,points,parallel,peak,traceerr,arc}
 }
 function ev(c,extra=false){
 let t1=c[2*n],t2=c[2*n+1];if(!(t1>0&&t2>0))return null;
 let [A,C,D,G]=profile(t1,t2),w=transport(waist(c,extra),A,extra);
 if(!w.U)return null;
 let I=cap({alpha:1,bet:0,U:w.U,P:C[0],dx:C[1],A:buf(n+1),left:true,link:c.slice(n,2*n)});
 if(!I||!isFinite(I.err)||I.err>1e-3)return null;
 let J=bridge(w,I,C,extra),u=transport(J.y,D,extra);if(!u.U)return null;
 let [f,p]=G[0].at(-1);
 Object.assign(u,{P:G[0],dx:G[1],alpha:(f+p/q)/2,bet:(f-p/q)/2});
 let v=cap(u);if(!v||!isFinite(v.err))return null;
 let F=buf(2*n);for(let i=1;i<=n;i++){F[i-1]=(u.V[i]-v.V[i]/q)*.5;F[n+i-1]=(w.V[i]*q-I.V[i])*.5}
 if(extra){
  u.points=[...w.points,...J.points,...u.points.slice(1)];
  u.parallel=[...w.parallel,...J.parallel,...u.parallel.slice(1).map(([s,...r])=>[s+J.arc,...r])];
  u.peak=max(w.peak,J.peak,u.peak)
 }
 return {u,v,F,w,I,J}
 }
 return {waist,ev,profile,linear,tune};
}
function continuation(S,c0,targets,maxit=12){
 const max=Math.max,abs=Math.abs;
 function solve(A,b){
 let n=b.length,x=Array(n).fill(0);
 for(let k=0;k<n;k++){
 let best=k;for(let i=k;i<n;i++)if(abs(A[i][k])>abs(A[best][k]))best=i;
 [A[k],A[best]]=[A[best],A[k]];[b[k],b[best]]=[b[best],b[k]];
 if(abs(A[k][k])<1e-14)return null;
 for(let i=k+1;i<n;i++){let t=A[i][k]/A[k][k];for(let j=k+1;j<n;j++)A[i][j]-=t*A[k][j];b[i]-=t*b[k]}
 }
 for(let i=n-1;i>=0;i--){let y=b[i];for(let j=i+1;j<n;j++)y-=x[j]*A[i][j];x[i]=y/A[i][i]}
 return x
 }
 function norm(e){if(!e||!(e.v.err<1e-3))return Infinity;return max(...Array.from(e.F).map(abs))}
 let ans=[],c=c0.slice(),n=c.length-2;
 for(let t of targets){
 let init=c.slice();c[0]=-t[0];c[1]=-t[1];
 let e=S.ev(c),err=norm(e);
 for(let iter=0;iter<maxit&&isFinite(err)&&err>2e-12;iter++){
 let A=Array.from({length:n},()=>Array(n)),b=Array.from(e.F);
 for(let i=0;i<n;i++){
 let p=c.slice(),eps=1e-6;p[i+2]+=eps;let e1=S.ev(p);if(!e1)return ans;for(let k=0;k<n;k++)A[k][i]=(e1.F[k]-e.F[k])/eps
 }
 let u=solve(A,b);if(!u)break;
 let ok=false;
 for(let j=0;j<12;j++){
 let p=c.slice();for(let i=0;i<n;i++)p[i+2]-=u[i]/2**j;
 let e1=S.ev(p),n1=norm(e1);if(n1<err){err=n1;c=p;e=e1;ok=true;break}
 }
 if(!ok)break;
 }
 if(!isFinite(err)||err>1e-6)break;
 ans.push({c:c.slice(),err})
 }
 return ans
}
// Propagate positions and the orthonormal frame. Check the two terminal
// second form traces, all meridian endpoints, and sampled normal distances.
function inspect(S,c,o,details=false,output=false){
 let e=S.ev(c,true);
 if(!e)throw Error('invalid solution');
 let {u:a,v:b,F}=e,{N,n,Nt:M}=o,q=o.q,ne=N+1,h=1/M;
 let rows=[],ends=[],grid=[],D=0,peak=a.peak,minn=100,traceerr=0,negtrace=0;
 function record(p,t){ D=Math.max(D,2*Math.hypot(p[0],p[1],p[2]));grid.push([p[0],p[1],p[2],p[9],p[10],p[11],t]) }
 function calc(i,t){
 let y=i*h,ff=a.alpha+a.bet*y*y,A=Math.sqrt(b.d[i]),g=A*A,ds=A/(q*ff*ff),u=b.c[i],v=0;
 for(let k=1;k<=n;k++){let p=b.p[i*(n+1)+k],q=b.b[i*(n+1)+k];u+=(p+q)*Math.cos(2*k*t);v+=(q-p)*Math.sin(2*k*t)}
 let l=ff/A*(1+g*u),m=q*ff*ff*v,K=q*q*ff**4/(g*g),k=(K+m*m)/l;
 peak=Math.max(peak,(Math.abs(k+l)+Math.sqrt((k-l)**2+4*m*m))*.5);minn=Math.min(minn,l);
 return [ds,k,m,l,u,v];
 }

 function ramp(i,t){
   let [f,p,B]=a.P[i],g=1+p*p,A=Math.sqrt(g),l=i*(n+1),u=b.U[l],v=0;
   for(let k=1;k<=n;k++){u+=b.U[l+k]*Math.cos(2*k*t);v+=b.V[l+k]*Math.sin(2*k*t)}
   let N=f/A*(1+g*u),m=v*f*f,K=B*f**4/(g*g),k=(K+m*m)/N;
   peak=Math.max(peak,(Math.abs(k+N)+Math.sqrt((k-N)**2+4*m*m))*.5);minn=Math.min(minn,N);
   return [A/(f*f),k,m,N,u,v/q];
 }
 function deriv(x,b,z){
  let [s,k,m]=b;
  for(let i=0;i<3;i++){z[i]=s*x[i+3];z[i+3]=-s*k*x[i+9];z[i+6]=-s*m*x[i+9];z[i+9]=s*(k*x[i+3]+m*x[i+6])}
 }
 if(output)for(let j=0;j<a.points.length;j++){
    let row=a.points[j],[s,f,p,B]=a.parallel[j],A=Math.hypot(1,p),R=1/f,Rp=-p/A,K=B*f**4/A**4,samples=[];
    for(let i=0;i<ne;i++){
      const idx=4*ne+8+12*i,W=row[4*i],V=row[4*i+1],H=row[4*i+2];
      const k=f**3/A**3*(B*W+V*V/W),m=V*f*f/(A*A*W),l=f/(A*W);
      samples.push([row[4*i+3],W*H,k,m,l,...row.subarray(idx,idx+12)]);
    }
    rows.push({s,R,Rp,K,samples});
  }
 for(let i=0;i<ne;i++){
  let idx=4*ne+8+12*i;
  for(let j=0;j<a.points.length;j++){let p=a.points[j].subarray(idx,idx+12);D=Math.max(D,2*Math.hypot(...p.subarray(0,3)));if(j%Math.max(1,Math.floor(o.S/24))==0)record(p,a.points[j][4*i+3])}
  // Fixed material angle on the polar cap, fourth-order Lobatto panels.
  let p=a.y.slice(idx,idx+12),t=a.y[4*i+3],a1=ramp(0,t),W=a.y[4*i],V=a.y[4*i+1];
  traceerr=Math.max(traceerr,Math.abs(a1[4]-(1/W-1)/a.g),Math.abs(a1[5]-V/(a.g*W*q)));
  let r=new Float64Array(12),s=new Float64Array(12),u=new Float64Array(12),v=new Float64Array(12),w=new Float64Array(12);

  for(let j=0;j<a.P.length-1;j+=2){
   let b1=ramp(j+1,t),b2=ramp(j+2,t),dx=a.dx;
   deriv(p,a1,u);v.set(u);w.set(u);
   for(let it=0;it<7;it++){
    for(let k=0;k<12;k++){
     r[k]=p[k]+dx/24*(5*u[k]+8*v[k]-w[k]);
     s[k]=p[k]+dx/6*(u[k]+4*v[k]+w[k]);
    }
    deriv(r,b1,v);deriv(s,b2,w);
   }
   if(output){
    let id=a.points.length+j/2;
    if(i===0){
      let [f,p,B]=a.P[j+2],g=1+p*p,R=1/f,Rp=-p/Math.sqrt(g),arc=rows.at(-1).s+dx*(a1[0]+4*b1[0]+b2[0])/6;
      rows.push({s:arc,R,Rp,K:B*f**4/(g*g),samples:[]});
    }
    rows[id].samples.push([t,a.y[4*i]*a.y[4*i+2],b2[1],b2[2],b2[3],...s]);
   }
   p.set(s);a1=b2;
   D=Math.max(D,2*Math.hypot(...p.subarray(0,3)));
   if((j+2)%Math.max(2,2*Math.floor(o.S/24))===0)record(p,t);
  }
  let polar=calc(M,t);
  traceerr=Math.max(traceerr,Math.abs(a1[4]-polar[4]),Math.abs(a1[5]-polar[5]));
  a1=polar;

  for(let j=M;j>0;j-=2){
   let b1=calc(j-1,t),b2=calc(j-2,t);
   deriv(p,a1,u);v.set(u);w.set(u);
   for(let it=0;it<9;it++){
    for(let k=0;k<12;k++){r[k]=p[k]+h/12*(5*u[k]+8*v[k]-w[k]);s[k]=p[k]+h/3*(u[k]+4*v[k]+w[k])}
    deriv(r,b1,v);deriv(s,b2,w)
   }
   if(output){
     let k=M-j+2,id=a.points.length+(a.P.length-1)/2+k/2-1,y=1-k/M;
     if(i===0){
       let ff=a.alpha+a.bet*y*y,g=b.d[j-2],R=y/ff,Rp=-q*(a.alpha-a.bet*y*y)/Math.sqrt(g);
       let arc=rows.at(-1).s+h*(a1[0]+4*b1[0]+b2[0])/3;
       rows.push({s:arc,R,Rp,K:q*q*ff**4/(g*g),samples:[]});
     }
     rows[id].samples.push([t,a.y[4*i]*a.y[4*i+2],b2[1],b2[2],b2[3],...s]);
   }
   p.set(s);a1=b2;
   D=Math.max(D,2*Math.hypot(...p.subarray(0,3)));if(j>2&&j%Math.max(2,2*Math.floor(M/48))==0)record(p,t)
  }
  ends.push({p,t});
 }
 let ref=ends[0].p,z=ref[2],def=0,xyz=0;
 for(let {p,t} of ends){
 let vals=[0,0,z,-Math.cos(t),-Math.sin(t),0,-Math.sin(t),Math.cos(t),0,0,0,1];
 for(let i=0;i<12;i++) def=Math.max(def,Math.abs(vals[i]-p[i]));
 xyz=Math.max(xyz,Math.hypot(p[0],p[1],p[2]-z));
 }
 

 // Compare the two diameters at each sampled material parallel. Reflection
 // across the vertical mirror conjugates the horizontal complex coordinate.
 let nper=grid.length/ne,minR=1/peak,best=null,bestU=null,amp=0,upper=0;
 for(let i=0;i<nper;i++){
  let data=[];
  for(let k=0;k<ne;k++){
   let p=grid[i+k*nper],c=Math.cos(p[6]),s=Math.sin(p[6]);
   data.push([Math.hypot(p[0],p[1]),p[2],c*p[0]+s*p[1],Math.abs(c*p[1]-s*p[0])]);
  }
  for(let k=0;k<ne;k++)for(let l=k;l<ne;l++){
   let p=data[k],q=data[l],h=p[0]*q[0],v=p[1]*q[1],dz=q[1]-p[1];
   let dl=Math.hypot(p[0]-q[0],dz),du=Math.hypot(p[2]-q[2],p[3]+q[3],dz);
   if(dl>amp&&(v>=0||h+2*v>=0&&4*z*z*h>=(h-2*v)*dl*dl)){amp=dl;best=[i,k,l,...p.slice(0,2),...q.slice(0,2)]}
   if(du>upper){upper=du;bestU=[i,k,l,...p,...q]}
  }
 }
 if(details){
 grid.push([0,0,z,0,0,1]);
 // Reflect all three signs independently.
 for(let i=0;i<grid.length;i++){
 let v=grid[i];for(let sign of [-1,1]){
 let x=Math.abs(v[0]+sign*minR*v[3]),y=Math.abs(v[1]+sign*minR*v[4]),z=v[2]+sign*minR*v[5];
 for(let j=0;j<grid.length;j++)for(let flip of [0,1]){
 let w=grid[j],u=flip?[w[0],w[1],-w[2]]:w,dx=x-Math.abs(u[0]),dy=y-Math.abs(u[1]),dz=z-u[2];
 if(dx*dx+dy*dy+dz*dz+1e-12<minR*minR){
 for(let k=0;k<4;k++){
 let a=v[0]-(k&1?1:-1)*u[0],b=v[1]-(k&2?1:-1)*u[1],c=v[2]-u[2],d2=a*a+b*b+c*c;
 if(d2>1e-12)minR=Math.min(minR,d2/(2*Math.abs(a*v[3]+b*v[4]+c*v[5])))
 }
 x=Math.abs(v[0]+sign*minR*v[3]);y=Math.abs(v[1]+sign*minR*v[4]);z=v[2]+sign*minR*v[5];
 }
 }
 }
 }
 }
 if(output)return rows;
 return {n,N,M,q:o.q,t1:c.at(-2),t2:c.at(-1),bridge:e.J.traceerr,waist:[grid[0][0],grid[0][2]],best,bestU,upper,upperRatio:upper/D,norm:Math.max(...F.map(Math.abs)),mean:Math.abs(b.U[0]-a.U[0]),last:b.err,traceerr,wmin:a.wmin,hmin:a.hmin,minn,xyz,def,z,D,peak,minR,reachRatio:minR/D,amp,ampRatio:amp/D,points:grid.length};
}

function gaugeCheck(r,h,n,d){
 // Material angle in units of one quadrant mesh step. The stored misalignment
 // jets are signed integers on a 2^-42 grid in these units.
 const deg=2*d+1,Z=2**42,U=BigInt(Z),scale=10*(d+1);
 let D=1n;for(let i=0;i<d;i++)D*=BigInt(deg-i);
 let jets=[];
 for(let i=0;i<=n;i++){
   let a=[];
   for(let k=0;k<=d;k++){
     let idx=i*scale+10*k;
     let x=Math.round(r[idx]/h*Z);
     if(!Number.isSafeInteger(x))throw Error('invalid angular coefficient');
     a.push(BigInt(x));r[idx]=x/Z*h;
   }
   a[0]+=BigInt(i)*U;a[1]+=U;jets.push(a);
 }
 let lo=D*U;
 for(let i=0;i<n;i++){
   let b=Array(deg+1);
   for(let side of [0,1])for(let j=0;j<=d;j++){
      let x=0n,A=1n,f=1n;
      for(let k=0;k<=j;k++){
        x+=A*(D/f)*jets[i+side][k]*(side&&k%2?-1n:1n);
        A=A*BigInt(j-k)/BigInt(k+1);f*=BigInt(deg-k);
      }
      b[side?deg-j:j]=x;
   }
   for(let j=0;j<deg;j++){
      let y=BigInt(deg)*(b[j+1]-b[j]);
      if(4n*y<=D*U)throw Error('angular Bernstein lower bound');
      if(y<lo)lo=y;
   }
 }
 return Number(lo)/Number(D*U);
}

function widthBasis(ord){
 // Polynomials for data at the left node on a normalized interval.
 let res=[];
 for(let k=0;k<=ord;k++){
   let a=1;for(let i=1;i<=k;i++)a/=i;
   let p=Array(k).fill(0);
   for(let l=0;l<=ord-k;l++){p.push(a);a*=((ord+l+1)/(l+1))}
   res.push(p);
 }
 return res;
}
function interpolateAt(B,u){
 let ret=[];
 for(let side of [0,1]){
   let x=side?1-u:u;
   for(let k=0;k<B.length;k++){
     let A=B[k],p=0,v=0,a=0;
     for(let j=A.length-1;j>=0;j--){a=a*x+2*v;v=v*x+p;p=p*x+A[j]}
     let q=B.length,r=1-x;
     a=r**q*a-2*q*r**(q-1)*v+q*(q-1)*r**(q-2)*p;
     v=r**q*v-q*r**(q-1)*p;p*=r**q;
     let sign=(side&&k%2)?-1:1;
     ret.push([sign*p,(side?-sign:sign)*v,sign*a]);
   }
 }
 return ret;
}
const arcBasis=widthBasis(2);
function polarJets(data){
 let z=data.at(-1),p=z.samples,n=p.length-1,H=p[0][7],k0=p[0][2],k1=p[n][2];
 return data.map(row=>{
  let r=z.s-row.s,u=Math.min(1,r),w=1-u**5*(126+u*(-420+u*(540+u*(-315+70*u)))),d=-630*u**4*(1-u)**4,a=-2520*u**3*(1-u)**3*(1-2*u);
  return row.samples.map((v,i)=>{
    let q=p[i],c=Math.cos(q[0]),s=Math.sin(q[0]),k=k0*c*c+k1*s*s,U=[v[0],...v.slice(5,11),0,0,0];
    for(let j=0;j<3;j++){
      let b=(j===2?-k:0)+q[2]*q[14+j],g=(j===0?-c:j===1?-s:0)-q[8+j];
      let y=(j===2?H:0)-q[5+j]-r*g+.5*r*r*b,h=-g+r*b;
      U[1+j]+=w*y;U[4+j]-=d*y+w*h;U[7+j]=-v[2]*v[14+j]+a*y+2*d*h+w*b;
    }
    return U;
  });
 });
}
function table(n,d){
 let m=n+1,h=Math.PI/(2*n),D=Array.from({length:4},()=>new Float64Array(d*m*m));
 for(let p=0;p<4;p++)for(let k=(p&1);k<=2*n;k+=2){
   let sin=p<2?(k&1)===0:(k&1)===1;
   if(sin&&(k===0||k===2*n))continue;
   let z=sin?Math.sin:Math.cos,w=(k===0||k===2*n?1:2)/n;
   for(let i=0;i<=n;i++)for(let j=1;j<=d;j++){
     let c=(h*k)**j*w*z(k*i*h+j*Math.PI/2);
     if((i===0||i===n)&&((i===0?sin:(p===0||p===1))?j%2===0:j%2===1))c=0;
     for(let l=0;l<=n;l++)D[p][((j-1)*m+i)*m+l]+=c*z(k*l*h)*(l===0||l===n?.5:1)
   }
 }
 return D;
}
function prepare(data,d=4){
 const grids=polarJets(data),n=grids[0].length-1,m=n+1,h=Math.PI/(2*n),D=table(n,d),B=widthBasis(d),step=10*(d+1);
 let p=data.at(-1).samples,H=p[0][7],k0=p[0][2],k1=p[n][2],L=data.at(-1).s;
 let mind=1;
 const index=[0,1,3,2,1,3,2,1,3,2];
 let nodes=grids.map(row=>{
   let u=new Float64Array(m*step);
   for(let i=0;i<m;i++){
      for(let l=0;l<10;l++){
       let val=row[i][l];
       if(l===0)val-=i*h;
       const p=index[l];
       if(i===0&&(p===0||p===3)||i===n&&(p===0||p===1))val=0;
       u[i*step+l]=val;
      }
   }
   for(let i=0;i<m;i++)for(let j=1;j<=d;j++){
    for(let l=0;l<10;l++){
      let K=D[index[l]],a=0,off=((j-1)*m+i)*m;
      for(let b=0;b<m;b++)a+=K[off+b]*u[b*step+l];
      u[i*step+10*j+l]=a;
    }
   }
   mind=Math.min(mind,gaugeCheck(u,h,n,d));return u;
 });
 function rowAt(i,t){
   let val=new Float64Array(27);
   if(i===nodes.length-1){
     let c=Math.cos(t),s=Math.sin(t);val[2]=H;val[3]=-c;val[4]=-s;val[8]=-k0*c*c-k1*s*s;
     val[12]=s;val[13]=-c;val[17]=2*(k0-k1)*c*s;
     val[21]=c;val[22]=s;val[26]=2*(k0-k1)*(c*c-s*s);
     return val;
   }
   let Q=nodes[i],j=0,k=n;
   while(k-j>1){let l=(k+j)>>1;if(t<l*h+Q[l*step])k=l;else j=l}
   let u=(t-j*h-Q[j*step])/(h+Q[k*step]-Q[j*step]),wt,der,dd;
   for(let it=0;it<10;it++){
     wt=interpolateAt(B,u);let f=(j+u)*h-t;der=h;dd=0;
     for(let r=0;r<wt.length;r++){
       let x=Q[j*step+10*r];f+=wt[r][0]*x;der+=wt[r][1]*x;dd+=wt[r][2]*x;
     }
     if(der<=0)throw Error('grid reversed');
     if(Math.abs(f)<5e-15)break;
     if(it===9)throw Error('angle '+[i,j,t,u,f,der]);
     u-=f/der;
   }
   for(let r=0;r<wt.length;r++){
     let w=wt[r],a=w[1]/der,b=(w[2]-a*dd)/(der*der);
     for(let l=0;l<9;l++){
       let x=Q[j*step+10*r+l+1];val[l]+=x*w[0];val[l+9]+=x*a;val[l+18]+=x*b;
     }
   }
   return val;
 }
 function segment(i,x,lo,hi){
   let F=new Float64Array(18),w=interpolateAt(arcBasis,x),len=data[i+1].s-data[i].s;
   for(let j=0;j<6;j++){
    let q=j<3?lo:hi,b=w[j],idx=3*(j%3),scale=len**(j%3);
    for(let k=0;k<3;k++){
      let y=q[idx+k]*scale,u=q[idx+k+9]*scale,v=q[idx+k+18]*scale;
      F[k]+=b[0]*y;F[3+k]+=b[1]*y/len;F[6+k]+=b[0]*u;
      F[9+k]+=b[2]*y/(len*len);F[12+k]+=b[1]*u/len;F[15+k]+=b[0]*v;
    }
   }
   return F;
 }
 return {nodes,L,mind,rowAt,segment,n,h,step,B};
}

function reference(o,c,panels=2048){
 let q=o.q,G=[],s=0;
 let r=newsolver({...o,n:1,N:2,Nw:2048,Nm:2048,S:2048,Nr:512,Nt:8}),Y=r.profile(...c.slice(-2)),A=Y.at(-1)[0];
 function station(R,Rp,K){G.push({s,R,Rp,Q:-K*R})}
 function collect([f,p,B]){station(1/f,-p/Math.hypot(1,p),B*f**4/(1+p*p)**2)}
 function speed([f,p]){return Math.hypot(1,p)/(f*f)}
 for(let [P,h] of Y){
   for(let i=0;i<P.length-1;i+=2){
      collect(P[i]);s+=h*(speed(P[i])+4*speed(P[i+1])+speed(P[i+2]))/6;
   }
 }
 let [f,p]=A.at(-1);
 let alpha=(f+p/q)/2,bet=f-alpha;
 function cap(y){return Math.hypot(y,q*(alpha-bet*y*y))/(q*(alpha+bet*y*y)**2)}
 for(let i=0;i<=panels;i++){
   let h=1/panels,y=1-h*i,ff=alpha+bet*y*y,p=q*(alpha-bet*y*y),A=Math.hypot(y,p);
   station(y/ff,-p/A,q*q*(ff/A)**4);
   if(i!==panels)s+=h*(cap(y)+4*cap(y-h/2)+cap(y-h))/6;
 }
 function radius(z){
   if(z>=s)return 0;
   let i=0,j=G.length-1;
   while(j-i>1){let m=(i+j)>>1;if(z<G[m].s)j=m;else i=m}
   let l=G[i],r=G[j],h=r.s-l.s,w=interpolateAt(arcBasis,(z-l.s)/h);
   return w[0][0]*l.R+w[1][0]*h*l.Rp+w[2][0]*h*h*l.Q+w[3][0]*r.R+w[4][0]*h*r.Rp+w[5][0]*h*h*r.Q;
 }
 return {L:s,radius};
}
function assess(data,ref,N=40,M=3,d=4){
 const {rowAt,segment,L,mind}=prepare(data,d),scale=L/ref.L;
 let support=Infinity,cylinder=Infinity,worst=0,peak=0,diam=0,where=null,near=null,wx=0,wy=0,Z=0;
 let Rs=data.slice(0,-1).map((x,i)=>Array.from({length:M},(_,k)=>ref.radius((x.s+(data[i+1].s-x.s)*k/M)/scale)));
 for(let j=0;j<=N;j++){
   let t=j*Math.PI/(2*N),lo=rowAt(0,t);
   for(let i=0;i<data.length-1;i++){
      let hi=rowAt(i+1,t);
      for(let k=0;k<M;k++){
        let F=segment(i,k/M,lo,hi),R=Rs[i][k],x=F[3]*scale,y=F[4]*scale,z=F[5]*scale,a=F[6]/R,b=F[7]/R,c=F[8]/R;
        let e=x*x+y*y+z*z,f=x*a+y*b+z*c,g=a*a+b*b+c*c;
        let err=.5*(Math.abs(e+g-2)+Math.hypot(e-g,2*f));
        if(err>worst){worst=err;where=[i,k,j,e-1,f,g-1,R]}
        let X=b*z-c*y,Y=c*x-a*z,Z=a*y-b*x,D=Math.sqrt(e*g-f*f);
        cylinder=Math.min(cylinder,D*(X*F[0]+Y*F[1])/(X*X+Y*Y));support=Math.min(support,(X*F[0]+Y*F[1]+Z*F[2])/D);
        let dot=p=>-(X*F[p]+Y*F[p+1]+Z*F[p+2])/D;
        let l=dot(9)*scale*scale,m=dot(12)*scale/R,n=dot(15)/(R*R);
        let H=(l*g+n*e-2*m*f)/(2*D*D),K=(l*n-m*m)/(D*D);
        let cap=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K));if(cap>peak){peak=cap;near=[i,k,j,l,m,n]}
        diam=Math.max(diam,2*Math.hypot(F[0],F[1],F[2]));
      }
      lo=hi;
   }
 }
 return {support,cylinder,mind,worst,where,peak,near,diam,rho:1/(peak*diam),scale}
}

function model(mesh={}){
 let data=source.rows(mesh),ref=reference(source.settings,source.coefficients);
 let {rowAt,segment,L,mind}=prepare(data),scale=L/ref.L;
 function at(s,t,phase=0){
   // phase is an actual shift angle in radians. The six triples are
   // X, X_s, X_theta, X_ss, X_s_theta, X_theta_theta in the fixed metric.
   let z=Math.abs(s)*scale,sz=s<0?-1:1;
   if(Math.abs(s)>ref.L+1e-13)throw Error('meridian coordinate');
   let u=t+phase,X=Math.cos(u),Y=Math.sin(u),sx=X<0?-1:1,sy=Y<0?-1:1;
   let angle=Math.atan2(Math.abs(Y),Math.abs(X)),i=0,j=data.length-1;
   while(j-i>1){let k=(i+j)>>1;if(z<data[k].s)j=k;else i=k}
   let h=(z-data[i].s)/(data[j].s-data[i].s);
   let r=segment(i,Math.min(1,Math.max(0,h)),rowAt(i,angle),rowAt(j,angle));
   let P=[sx,sy,sz],S=[1,sz*scale,sx*sy,scale*scale,sz*scale*sx*sy,1];
   for(let k=0;k<18;k++)r[k]*=P[k%3]*S[Math.floor(k/3)];
   return r;
 }
 return {L:ref.L,radius:s=>ref.radius(Math.abs(s)),at,mind};
}
function diagnostic(mesh={}){
 let data=source.rows(mesh),ref=reference(source.settings,source.coefficients);
 return assess(data,ref,mesh.N||source.settings.N,4);
}

function extend(c,n){
 let i=c.length/2-1,z=Array(n-i).fill(0);
 return c.slice(0,i).concat(z,c.slice(i,2*i),z,c.slice(-2));
}
function make(settings,coefficients){
 function evaluate(mesh={},output=false){
   let o={...settings,...mesh},c=extend(coefficients,o.n);
   if(o.n<settings.n||o.N<o.n||o.Nw%8||o.S%8||o.Nm%8||o.Nt%2)throw Error('grid');
   return inspect(newsolver(o),c,o,false,output);
 }
 return {settings,coefficients,rows:mesh=>evaluate(mesh,true),metrics:mesh=>evaluate(mesh)};
}
function opts(n,N,Nw,Nit=56){
 return {n,N,Nw,Nm:Nw,S:Nw,Nt:Nw,Nr:Nw/4,Nit,rel:.72};
}
function fit(o,c,T=[[.4,-.1]]){
 let S=newsolver(o),u=c?extend(c,o.n):Array(2*o.n).fill(0).concat(S.tune());
 let w=continuation(S,u,T);
 if(w.length!==T.length)throw Error('fit');
 return w.at(-1).c;
}

const primary={"a":1.616383915284777,"b":1.7121128319223897,"d":1.2594501156838438,"h":0.36431062068751774,"q":2.1174572625984505};
const secondary={"a":0.8187046362104936,"b":1.2930209350022532,"d":0.7327783609691637,"h":0.3053013036616259,"q":1.924776686848047};
const seed=[-0.6653784560084042,0.035781278549854884,0.007328143517054397,-0.0039062124170585627,-0.005628213999863837,0.0027564220795526957,0.4887824860019503,0.4313359049648235,0.23260391454979526,0.13327504237799423,0.0996790947671017,0.06627906190810405,0.3373729894797921,0.377916331130753];
const seedB=[-0.4,0.1,0.0023233137961972093,-0.0005054979890933789,0.00010284732811612783,0.001620218511081109,0.10476316327904303,0.23771678983626832,0.08284991534252444,0.0542618448406755,0.033194298957006395,0.01372659685806159,0.3243534910909317,0.36220742696279035];
const fitA=[[6,16,24,36],[8,20,32,42],[11,28,40,42],[14,36,48,48]];
const fitB=[[9,24,32,44],[12,36,48,54],[17,46,64,56],[22,62,88,60]];
const first=make({...primary,...opts(...fitA.at(-1))},[
 -0.53,
 0.075,
 0.007630932866027608,
 -0.0024664955099543157,
 0.000976969708727414,
 0.0005187781833153448,
 0.000011890139788606534,
 -0.000005118949836999347,
 4.5990622443285253e-7,
 0.000024737781238931176,
 0.0000037930976600949834,
 7.869992420894834e-7,
 0.0000032741027032902463,
 0.000010810524386365537,
 0.36680481833304956,
 0.5295605955637152,
 0.24405399665444663,
 0.16204197848354307,
 0.09277169649303665,
 0.060108938303196476,
 0.03736705494190156,
 0.023825755734635575,
 0.01591152382406574,
 0.010086896128869835,
 0.005754210964121731,
 0.006249065691461236,
 0.003306634733029716,
 0.0010812529293922463,
 0.3383834069087413,
 0.3754363254497856
]);
const second=make({...secondary,...opts(...fitB.at(-1))},[
 -0.4,
 0.1,
 0.0023256392350120463,
 -0.0004912129573806221,
 0.0001707451190744279,
 -0.000029164126604344193,
 -0.0000037628273278126514,
 4.984304015255395e-7,
 -8.15487364147552e-8,
 -2.1387069182918224e-7,
 5.141387366761382e-10,
 1.8654507440765545e-9,
 -1.797320199406186e-10,
 -1.2759124714318124e-10,
 -3.951335885254668e-10,
 9.365568458603019e-11,
 8.177529033403437e-11,
 9.431744515786013e-11,
 -9.835285439418913e-12,
 1.095674222181469e-9,
 1.0371582768308832e-10,
 -1.3926776839117502e-11,
 0.10475134025461028,
 0.23773309578067495,
 0.08319079044891804,
 0.05432726935555574,
 0.026305622565012798,
 0.016328524996230803,
 0.008985881409598289,
 0.005433124790629295,
 0.0031027970169036673,
 0.001900261184560073,
 0.001135200122471872,
 0.0007033932478104241,
 0.0004346462913220377,
 0.00027288279870064925,
 0.00017093140201806915,
 0.00010543280653074624,
 0.0000678987826972642,
 0.000045502779595898734,
 0.00003287190239067673,
 0.000004080389300343614,
 0.000008167503007871129,
 0.00002037499548424141,
 0.3243611495609148,
 0.3621796948343551
]);
function repeat(two=false){
 const o=two?secondary:primary;
 let c=two?seedB:seed;
 for(let p of two?fitB:fitA)c=fit({...o,...opts(...p)},c,two?[[.4,-.1]]:[[.53,-.075]]);
 return c
}
const active=typeof process==='object'&&process.argv.includes('--second');
const source=active?second:first;
const meshes=active?[opts(22,42,56),{},opts(28,84,144)]:[opts(14,30,32),{},opts(18,52,80)];
module.exports={first,second,source,fit,repeat,model,diagnostic,meshes,opts};
if(require.main===module){
 if(process.argv.includes('--fit'))console.log(JSON.stringify(repeat(active)));
 else if(process.argv.includes('--rows'))console.log(JSON.stringify(source.rows()));
 else for(let mesh of meshes)console.log(JSON.stringify({mesh,...source.metrics(mesh),geometry:diagnostic(mesh)}));
}
