// Frozen double-precision trial, no interval certification.
// Run with Node. No dependencies. --extra adds the largest mesh.
'use strict';
function newsolver(o={}){
 let {n,N,q,Nt,Nit,Nr,K=2*n+2}=o, ne=N+1, step=Math.PI/(2*N), pi=Math.PI, max=Math.max, abs=Math.abs;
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

let {Nw}=o;
function profile(t1,t2){
 const first=t1,end=t2;
 function poly(v,z){
   let x=Math.max(0,Math.min(1,v))*(z.length-1),j=Math.min(z.length-2,Math.floor(x)),u=x-j,H=u*u*(3-2*u);
   return (1-H)*z[j]**2+H*z[j+1]**2
 }
 function left(x){return -poly(x/first,[...o.minus,0])}
 function right(x){return poly(x/end,[0,...o.plus,q])}
 let Y=setup(1,0,first,Nw,left),F=setup(...Y.at(-1).slice(0,2),end,Nr,right);
 return [[Y,first/Nw],[F,end/Nr]];
}
function centerline(c,y){
 for(let i=0;i<=N;i++){
  let eta=i*step,p=4*ne+8+12*i,C=Math.cos(eta),S=Math.sin(eta);
  y[p]=C;y[p+1]=S;
  for(let k=0;k<c.length-2;k++){
    let a=2*(k+1),w=c[k]*.5;
    y[p]+=w*(Math.cos((1+a)*eta)/(1+a)+Math.cos((1-a)*eta)/(1-a));
    y[p+1]+=w*(Math.sin((1+a)*eta)/(1+a)+Math.sin((1-a)*eta)/(1-a))
  }
  y[p+5]=1;y[p+6]=-S;y[p+7]=C;y[p+9]=C;y[p+10]=S;
 }
}
function waist(c,derived=false){
 let y=buf(4*ne+8+(derived?12*ne:0)),C=[1,1];
 for(let k=0;k<c.length-2;k++){let j=2*(k+1);C[0]+=c[k]/(1-j*j);C[1]+=c[k]*(-1)**(k+1)/(1-j*j)}
 for(let i=0;i<=N;i++){
 let x=step*i,w=1,t=x;
 for(let k=0;k<c.length-2;k++){let j=2*(k+1);w+=c[k]*Math.cos(j*x);t+=c[k]*Math.sin(j*x)/j}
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
 for(let k=1;k<=n;k++)Z[Np+k]=q;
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
  let stepErr=0;U[Np]=c[M];for(let k=1;k<=n;k++)Y[Np+k]=2*q*b[M*m+k];
  for(let i=len-2;i>=0;i-=2)for(let k=0;k<=n;k++){
   let l=i*m+k,r=l+2*m,u=2*k*dx/2;
   let a=dx/6*(F[l]+4*F[l+m]+F[r]+u*(H[l]-H[r]));
   let w=dx/6*(H[l]+4*H[l+m]+H[r]+u*B[i+1]*(F[l]-F[r]));
   CX[l]=r11[l]*a+r12[l]*w;CV[l]=r21[l]*a+r22[l]*w;
   if(k)Y[l]=(Y[r]-CV[l]-Z[r]*CX[l])*inv[l];
   else U[l]=U[r]-CX[l];
  }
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

 function ev(c,extra=false){
  let t1=c.at(-2),t2=c.at(-1);if(!(t1>0&&t2>0))return null;
  let [A,G]=profile(t1,t2),u=transport(waist(c,extra),A,extra);if(!u.U)return null;
  let [f,p]=G[0].at(-1);
  Object.assign(u,{P:G[0],dx:G[1],alpha:(f+p/q)/2,bet:(f-p/q)/2});
  let v=cap(u);if(!v||!isFinite(v.err))return null;
  let F=buf(n);for(let i=1;i<=n;i++)F[i-1]=(u.V[i]-v.V[i]/q)*.5;
  return {u,v,F,J:{traceerr:0}}
 }
 return {waist,ev,profile}
}
// Propagate positions and the orthonormal frame. Check the two terminal
// second form traces and all meridian endpoints.
function inspect(S,c,o){
 let e=S.ev(c,true);
 if(!e)throw Error('invalid solution');
 let {u:a,v:b,F}=e,{N,n,Nt:M}=o,q=o.q,ne=N+1,h=1/M;
 let rows=[],ends=[],D=0,peak=a.peak,minn=100,traceerr=0,negtrace=0;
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
 for(let j=0;j<a.points.length;j++){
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
  for(let j=0;j<a.points.length;j++){let p=a.points[j].subarray(idx,idx+12);D=Math.max(D,2*Math.hypot(...p.subarray(0,3)));}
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
   {
    let id=a.points.length+j/2;
    if(i===0){
      let [f,p,B]=a.P[j+2],g=1+p*p,R=1/f,Rp=-p/Math.sqrt(g),arc=rows.at(-1).s+dx*(a1[0]+4*b1[0]+b2[0])/6;
      rows.push({s:arc,R,Rp,K:B*f**4/(g*g),samples:[]});
    }
    rows[id].samples.push([t,a.y[4*i]*a.y[4*i+2],b2[1],b2[2],b2[3],...s]);
   }
   p.set(s);a1=b2;
   D=Math.max(D,2*Math.hypot(...p.subarray(0,3)));
   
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
   {
     let k=M-j+2,id=a.points.length+(a.P.length-1)/2+k/2-1,y=1-k/M;
     if(i===0){
       let ff=a.alpha+a.bet*y*y,g=b.d[j-2],R=y/ff,Rp=-q*(a.alpha-a.bet*y*y)/Math.sqrt(g);
       let arc=rows.at(-1).s+h*(a1[0]+4*b1[0]+b2[0])/3;
       rows.push({s:arc,R,Rp,K:q*q*ff**4/(g*g),samples:[]});
     }
     rows[id].samples.push([t,a.y[4*i]*a.y[4*i+2],b2[1],b2[2],b2[3],...s]);
   }
   p.set(s);a1=b2;
   D=Math.max(D,2*Math.hypot(...p.subarray(0,3)));
  }
  ends.push({p,t});
 }
 let ref=ends[0].p,z=ref[2],def=0,xyz=0;
 for(let {p,t} of ends){
 let vals=[0,0,z,-Math.cos(t),-Math.sin(t),0,-Math.sin(t),Math.cos(t),0,0,0,1];
 for(let i=0;i<12;i++) def=Math.max(def,Math.abs(vals[i]-p[i]));
 xyz=Math.max(xyz,Math.hypot(p[0],p[1],p[2]-z));
 }
 


 return {rows,traceerr,def,F:Array.from(F),err:b.err,peak,D};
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


function reference(o,c,panels=3072){
 let {q}=o,X=c.at(-2),Lr=c.at(-1),G=[];
 let s=0;
 function station(R,Rp,K){G.push({s,R,Rp,Q:-K*R})}
 function collect(f,p,B){station(1/f,-p/Math.hypot(1,p),B*f**4/(1+p*p)**2)}
 function speed(f,p){return Math.hypot(1,p)/(f*f)}
 let v=newsolver({...o,n:1,N:2,Nw:panels,Nr:512}).profile(X,Lr),f,p;
 for(let [A,h] of v){
   for(let i=0;i<A.length-1;i+=2){
    collect(...A[i]);s+=h*(speed(...A[i])+4*speed(...A[i+1])+speed(...A[i+2]))/6;
   }
   [f,p]=A.at(-1)
 }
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
 let dual=Infinity,support=Infinity,worst=0,peak=0,diam=0,where=null,near=null,wx=0,wy=0,Z=0;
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
        dual=Math.min(dual,D*(X*F[0]+Y*F[1]+.5*Z*F[2])/(X*X+Y*Y+.5*Z*Z));
        support=Math.min(support,(X*F[0]+Y*F[1]+Z*F[2])/D);
        let dot=p=>-(X*F[p]+Y*F[p+1]+Z*F[p+2])/D;
        let l=dot(9)*scale*scale,m=dot(12)*scale/R,n=dot(15)/(R*R);
        let H=(l*g+n*e-2*m*f)/(2*D*D),K=(l*n-m*m)/(D*D);
        let cap=Math.abs(H)+Math.sqrt(Math.max(0,H*H-K));if(cap>peak){peak=cap;near=[i,k,j,l,m,n]}
        diam=Math.max(diam,2*Math.hypot(F[0],F[1],F[2]));
      }
      lo=hi;
   }
 }
 return {dual,support,mind,worst,where,peak,near,diam,rho:1/(peak*diam),scale}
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
let settings={"q":2.25,"minus":[1.0734180939399829,1.4414700731896872,1.220691917099993,1.225310307512155,1.630143176591933,1.4822406865127087],"plus":[0.6506263514329178,1.9680092639889304,2.2547920319811783],"n":36,"N":102,"Nw":180,"Nr":40,"S":20,"Nt":144,"Nit":58,"rel":0.68},coefficients=[-0.7054232328765528,-0.0637519407651709,0.02612557377283108,0.03361809076289435,0.007882188824377022,-0.0016426796503391725,0.0008150940367311982,0.0010369452751279242,0.00007977850412091927,0.000012920679107794637,0.000021880031236049545,-0.000004030564422994956,-4.501159298880803e-8,2.6531063551674903e-7,-9.356541898595053e-7,-1.3974386014003012e-7,4.5914377200901645e-8,-1.7943856957620406e-8,4.562099809143106e-9,-2.424160106643844e-8,-1.8719069817342337e-8,-1.5357098049829702e-8,8.064362178538723e-9,-4.866777342866577e-9,1.6501962361648835e-8,3.5106964439755083e-9,-3.7912303578835925e-9,-1.6221021721270257e-8,-2.213403987779007e-8,8.281913412694349e-9,2.0037219961954466e-8,5.855003054881116e-9,1.1685974899389878e-9,4.249871526649709e-9,3.3444311960216825e-9,9.612425253905734e-10,0.38596539834688204,0.015561264295269722];
const levels=[{"n":18,"N":54,"Nw":90,"Nr":20,"Nt":72},{"n":26,"N":72,"Nw":120,"Nr":28,"Nt":96},{"n":36,"N":102,"Nw":180,"Nr":40,"Nt":144},{"n":48,"N":138,"Nw":252,"Nr":56,"Nt":194},{"n":60,"N":174,"Nw":306,"Nr":68,"Nt":244}];
function solution(mesh={}){
 let o={...settings,...mesh};
 return inspect(newsolver(o),coefficients,o)
}
const source={settings,coefficients,rows:mesh=>solution(mesh).rows};
function diagnostic(mesh={}){
 let g=solution(mesh),{rows:data}=g,ref=reference(settings,coefficients),o={...settings,...mesh};
 let w=data[0].samples[0][5]-data[0].samples.at(-1)[6],A=assess(data,ref,o.N,4),u=data[o.Nw];
 return {mesh,waist:w,amplitude:w/A.diam,pressure:(u.Rp+.23*(u.R-1)/u.s)/(u.s*settings.minus[0]**2),frame:g.def,join:g.traceerr,step:g.err,rows:Math.max(...g.F.map(Math.abs)),...A}
}
module.exports={model,diagnostic,source,levels};
if(require.main===module)for(let mesh of levels.slice(0,process.argv.includes('--extra')?levels.length:levels.length-1))console.log(JSON.stringify(diagnostic(mesh)));