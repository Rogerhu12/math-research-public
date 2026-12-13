from pathlib import Path
import json,sys,subprocess,hashlib,time,concurrent.futures
import numpy as np
JS=r"""
// Numerical experiment, no interval certification.
// Run with Node without dependencies. The default compares three fixed-input
// evaluations. Use --rows to export the frame of the new mixed-boundary calculation.
'use strict';
function newsolver(o={}){
 let {n=6,N=20,b=1,q=2.2,S=40,Nt=30,Nit=20,smallM=n,LL=0,Lr=.01,Nr=6,K=2*n+2}=o, ne=N+1, step=Math.PI/(2*N), pi=Math.PI, max=Math.max, abs=Math.abs;
 function buf(n){return new Float64Array(n)}
 let D=buf(2*ne*ne);
 for(let i=0;i<=N;i++)for(let j=0;j<=N;j++)for(let k=1;k<N;k++){
 let w=4*k/N; D[i*ne+j]-=w*Math.sin(pi*k*i/N)*Math.cos(pi*k*j/N)*(j==0||j==N?.5:1);D[ne*ne+i*ne+j]+=w*Math.cos(pi*k*i/N)*Math.sin(pi*k*j/N)
 }
 // The initial parameter eta is the turning angle. Preserve theta as a state.
 let count=0;
 let points=[];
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
 // Transport on the negative part and through the cubic ramp.
 function neg(c,derived=false){
 count++;
 let beta=c[n], X=beta/b-Lr/2, y=waist(c,derived), z=buf(y.length),k1=buf(y.length),k2=buf(y.length),k3=buf(y.length),k4=buf(y.length),peak=0,wmin=99,hmin=99,ax=[y[4*ne],y[4*ne+3]],a=0;
 function deriv(x,y,dy,B){
 let f,p;if(Array.isArray(B)){[f,p,B]=B}else if(B==0){p=-b*Math.sin(beta);f=Math.cos(beta)+(x-X)*p}else{f=Math.cos(x*b);p=-b*Math.sin(x*b)}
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
 peak=max(peak,peak0);if(derived)negcost[i]=Math.max(negcost[i]||0,peak0)
 if(i==0||i==N){
 let t=4*ne+(i==0?0:3),v=A/(f*f),phi=y[t+2];dy[t]=-v*Math.sin(phi);dy[t+1]=v*Math.cos(phi);dy[t+2]=v*k;
 ax[i==0?0:1]=max(ax[i==0?0:1],y[t]);
 }
 }
 }
 }
 function core(){
    let A=[],d=X/(2*S),f=1,p=0;
    function B(t){let a=0;for(let j=0;j<(o.no||[]).length;j++)a+=o.no[j]*(1-(-1)**(j+1)*Math.cos((j+1)*Math.PI*t))*.5;return -b*b*Math.exp(a)}
    for(let i=0;i<=2*S;i++){
       let u=B(i/(2*S)),v=B((i+.5)/(2*S)),w=B((i+1)/(2*S));
       A.push([f,p,u]);
       let r=u*f,F=p+r*d/2,P=v*(f+p*d/2),F1=p+P*d/2,P1=v*(f+F*d/2),F2=p+P1*d,P2=w*(f+F1*d);
       f+=d*(p+2*F+2*F1+F2)/6;p+=d*(r+2*P+2*P1+P2)/6
    }return A
 }
 let CORE=core();
 let parallel=[];
 function cosine(x){return [Math.cos(b*x),-b*Math.sin(b*x),-b*b]}
 function speed([f,p]){return Math.hypot(1,p)/(f*f)}
 let arc=0;
 if(derived){points=[y.slice()];parallel.push([0,1,0,CORE[0][2]])}
 let G=[],ff=CORE[2*S][0],pp=CORE[2*S][1],dx0=Lr/(2*Nr);
 function profile(t){return -b*b+(q*q+b*b)*t*t*(3-2*t)}
 for(let i=0;i<=2*Nr;i++){
 let B0=profile(i/(2*Nr)), B1=profile((i+.5)/(2*Nr)), B2=profile((i+1)/(2*Nr)),d=dx0;
 G.push([ff,pp,B0]);
 let g1=B0*ff,f2=pp+g1*d/2,g2=B1*(ff+pp*d/2),f3=pp+g2*d/2,g3=B1*(ff+f2*d/2),f4=pp+g3*d,g4=B2*(ff+f3*d);
 ff+=d*(pp+2*f2+2*f3+f4)/6;pp+=d*(g1+2*g2+2*g3+g4)/6
 }
 // Stop transport at the first sampled nonnegative ramp station.
 let cut=0;while(G[2*cut][2]<0)cut++;
 for(let part=0;part<(Lr>0?2:1);part++){
 let L=part==0?X:Lr, start=part==0?0:X, cnt=part==0?S:Nr,dx=L/cnt,B=part==0?-b*b:0;
 for(let k=0;k<(part?cut:cnt);k++){
 let x=start+dx*k;
 deriv(x,y,k1,part?G[2*k]:CORE[2*k]); for(let i=0;i<y.length;i++)z[i]=y[i]+k1[i]*(dx/2)
 deriv(x+dx/2,z,k2,part?G[2*k+1]:CORE[2*k+1]);for(let i=0;i<y.length;i++)z[i]=y[i]+k2[i]*(dx/2)
 deriv(x+dx/2,z,k3,part?G[2*k+1]:CORE[2*k+1]);for(let i=0;i<y.length;i++)z[i]=y[i]+k3[i]*dx
 deriv(x+dx,z,k4,part?G[2*k+2]:CORE[2*k+2]);for(let i=0;i<y.length;i++)y[i]+=(k1[i]+2*k2[i]+2*k3[i]+k4[i])*dx/6
 if(derived){
 let lo=part?G[2*k]:CORE[2*k],mid=part?G[2*k+1]:CORE[2*k+1],hi=part?G[2*k+2]:CORE[2*k+2];
 arc+=dx*(speed(lo)+4*speed(mid)+speed(hi))/6;
 parallel.push([arc,...hi]);points.push(y.slice());
 }
 if(wmin<=0||hmin<=0||!isFinite(y[0]))return {wmin,hmin,peak:Infinity}
 }
 }
 let [f,p]=G[2*Nr],g=1+G[2*cut][1]**2,alpha=(f+p/q)/2,bet=(f-p/q)/2;
 let U=buf(n+1),V=buf(n+1),A=buf(n+1),B0=buf(n+1);
 for(let i=0;i<=N;i++){
 let W=y[4*i],v=y[4*i+1],H=y[4*i+2],t=y[4*i+3],w=(i==0||i==N?1:2)*H/N/g;
 for(let j=0;j<=n;j++){U[j]+=w*(1-W)*Math.cos(2*j*t);V[j]+=w*v*Math.sin(2*j*t)/q}
 }
 U[0]*=.5;
 for(let j=0;j<=n;j++){A[j]=(U[j]-V[j])*.5;B0[j]=(U[j]+V[j])*.5}
 return {P:G.slice(2*cut),dx:2*dx0,points,parallel,y,peak,wmin,hmin,ax,A,B0,U,V,p,f,g,alpha,bet}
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
 
 // At each frequency propagate the affine constraint v+Z*u=Y backwards.
 // Recover u forwards. The two-end formulas impose Hermite-Simpson panels.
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
  for(let k=1;k<=n;k++)U[k]=outer.U[k];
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
 let u=neg(c,extra);if(!u.A)return null;let v=cap(u);if(!v||!isFinite(v.err))return null;
 let M=Nt,m=n+1,F=buf(n);for(let i=1;i<=n;i++)F[i-1]=(u.V[i]-v.V[i]/q)*.5;
 return {u,v,F}
 }
 return {waist,neg,cap,ev}
}
// Fix the second mode. Vary all other waist coefficients and the ramp center.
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
 let ans=[],c=c0.slice(),n=c.length-1;
 for(let t of targets){
 let init=c.slice();c[0]=-t;
 let e=S.ev(c),err=norm(e);
 for(let iter=0;iter<maxit&&isFinite(err)&&err>2e-12;iter++){
 let A=Array.from({length:n},()=>Array(n)),b=Array.from(e.F);
 for(let i=0;i<n;i++){
 let p=c.slice(),eps=1e-6;p[i+1]+=eps;let e1=S.ev(p);if(!e1)return ans;for(let k=0;k<n;k++)A[k][i]=(e1.F[k]-e.F[k])/eps
 }
 let u=solve(A,b);if(!u)break;
 let ok=false;
 for(let j=0;j<12;j++){
 let p=c.slice();for(let i=0;i<n;i++)p[i+1]-=u[i]/2**j;
 let e1=S.ev(p),n1=norm(e1);if(n1<err){err=n1;c=p;e=e1;ok=true;break}
 }
 if(!ok)break;
 }
 if(!isFinite(err)||err>1e-6)break;
 e=S.ev(c,true);let waist=S.waist(c),i=waist.length-8;
 ans.push({c:c.slice(),err,cap:e.v.err,wmin:e.u.wmin,peak:e.u.peak,a:waist[i],b:waist[i+3],ax:e.u.ax,H:e.u.y[i+1],p:e.u.y[i+2]})
 }
 return ans
}
// Propagate positions and the orthonormal frame. Check the two terminal
// second form traces, all meridian endpoints, and sampled normal distances.
function inspect(S,c,o,details=false,output=false){
 negcost=[];poscost=[];radcost=[];let e=S.ev(c,true);
 if(!e)throw Error('invalid solution');
 let {u:a,v:b,F}=e,{N,n,Nt:M,q}=o,ne=N+1,h=1/M;
 let rows=[],ends=[],grid=[],D=0,peak=a.peak,minn=100,traceerr=0,negtrace=0;
 function record(p,t){ D=Math.max(D,2*Math.hypot(p[0],p[1],p[2]));grid.push([p[0],p[1],p[2],p[9],p[10],p[11],t]) }
 function calc(i,t){
 let y=i*h,ff=a.alpha+a.bet*y*y,A=Math.sqrt(b.d[i]),g=A*A,ds=A/(q*ff*ff),u=b.c[i],v=0;
 for(let k=1;k<=n;k++){let p=b.p[i*(n+1)+k],q=b.b[i*(n+1)+k];u+=(p+q)*Math.cos(2*k*t);v+=(q-p)*Math.sin(2*k*t)}
 let l=ff/A*(1+g*u),m=q*ff*ff*v,K=q*q*ff**4/(g*g),k=(K+m*m)/l;
 let val=(Math.abs(k+l)+Math.sqrt((k-l)**2+4*m*m))*.5;peak=Math.max(peak,val);poscost[label]=Math.max(poscost[label]||0,val);minn=Math.min(minn,l);
 return [ds,k,m,l,u,v];
 }

 function ramp(i,t){
   let [f,p,B]=a.P[i],g=1+p*p,A=Math.sqrt(g),l=i*(n+1),u=b.U[l],v=0;
   for(let k=1;k<=n;k++){u+=b.U[l+k]*Math.cos(2*k*t);v+=b.V[l+k]*Math.sin(2*k*t)}
   let N=f/A*(1+g*u),m=v*f*f,K=B*f**4/(g*g),k=(K+m*m)/N;
   let val=(Math.abs(k+N)+Math.sqrt((k-N)**2+4*m*m))*.5;peak=Math.max(peak,val);poscost[label]=Math.max(poscost[label]||0,val);minn=Math.min(minn,N);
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
  label=i;
  let idx=4*ne+8+12*i;
  for(let j=0;j<a.points.length;j++){let p=a.points[j].subarray(idx,idx+12);D=Math.max(D,2*Math.hypot(...p.subarray(0,3)));radcost[i]=Math.max(radcost[i]||0,2*Math.hypot(...p.subarray(0,3)));if(j%Math.max(1,Math.floor(o.S/24))==0)record(p,a.points[j][4*i+3])}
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
   D=Math.max(D,2*Math.hypot(...p.subarray(0,3)));radcost[i]=Math.max(radcost[i]||0,2*Math.hypot(...p.subarray(0,3)));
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
   D=Math.max(D,2*Math.hypot(...p.subarray(0,3)));radcost[i]=Math.max(radcost[i]||0,2*Math.hypot(...p.subarray(0,3)));if(j>2&&j%Math.max(2,2*Math.floor(M/48))==0)record(p,t)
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
 return {F:Array.from(F),negcost,poscost,radcost,n,N,M,beta:c.at(-1),waist:[grid[0][0],grid[0][2]],best,bestU,upper,upperRatio:upper/D,norm:Math.max(...F.map(Math.abs)),mean:Math.abs(b.U[0]-a.U[0]),last:b.err,traceerr,wmin:a.wmin,hmin:a.hmin,minn,xyz,def,z,D,peak,minR,reachRatio:minR/D,amp,ampRatio:amp/D,points:grid.length};
}

// c[0..n-1] are cosine coefficients in turning angle. The last entry
// c[n] is beta, the center parameter of the change of sign.
const settings={b:1.458,q:2.13,Lr:.183,n:18,N:48,Nt:60,S:78,Nr:36,Nit:60,rel:.65};
const coefficients=[-0.66275,-0.04980303368368716,0.01681589158395393,-0.005722657382092713,-0.004261680160033224,-0.00030233278779187605,0.00014292579124937268,-0.00005828230423726814,-0.00004214225807552147,-0.0000027453967091032705,0.0000015907978597267198,-6.139834181179861e-7,-4.613837903434531e-7,-2.5656199330027193e-8,1.4179085728773549e-8,-1.2040405028814501e-8,-6.240089856434017e-9,-4.5202204543372245e-10,0.4951621323660736];

let negcost=[],poscost=[],radcost=[],label=0
function trial(o,v){
 let n=o.n, T={...o,b:v[n+1],q:v[n+2],Lr:v[n+3],no:v.slice(n+4,-1)},c=v.slice(0,n+1);
 if(c[n]/T.b<=.5*T.Lr+.002)return null
 let S=newsolver(T);
 try{
   let d=inspect(S,c,T,false);let w=S.waist(c),k=w.length-8;
   if(!(d.D>0&&d.def<.6&&d.last<.04&&d.minn>0&&d.wmin>.01&&d.hmin>.01))return null
   return {...d,gap:w[k]-w[k+3]}
 }catch(e){return null}
}

require('readline').createInterface({input:process.stdin}).on("line",s=>{
  let [mesh,v]=JSON.parse(s);
  console.log(JSON.stringify(v===null?coefficients.slice(0,mesh.n).concat(coefficients.at(-1),settings.b,settings.q,settings.Lr,Array(mesh.d).fill(0),2.94):trial(mesh,v)))
})
"""
class Node:
    def __init__(self,path):
        self.p=subprocess.Popen(["node",str(path)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
    def call(self,mesh,x):
        self.p.stdin.write(json.dumps([mesh,None if x is None else x.tolist()])+"\n");self.p.stdin.flush()
        return json.loads(self.p.stdout.readline())
    def end(self):
        self.p.stdin.close();self.p.wait()
def run(spec):
    from scipy.optimize import least_squares
    index,path,cfg,out=spec
    j=Node(path);mesh=cfg['meshes'][0].copy();dataset=[]
    D=mesh["d"];x=np.asarray(j.call(mesh,None),float)
    raw=[]
    log=lambda tag,**kw:print(tag,json.dumps(dict(track=index,**kw)),flush=True)
    start=time.monotonic()
    for stage,mesh in enumerate(cfg['meshes']):
        n=mesh["n"];x=np.r_[x[:-(5+D)],np.zeros(n+5+D-len(x)),x[-(5+D):]]
        L=np.r_[-1.53,np.full(n-1,-.92),.091,.45,.64,.012,np.full(D,-2.65),2.12]
        U=np.r_[-.14,np.full(n-1,1.14),1.39,3.55,4.9,.68,np.full(D,2.65),4.35]
        scale=np.r_[.22,.16/np.arange(1,n)**1.25,.14,.54,.8,.1,.68/np.arange(1,D+1)**.6,.42]
        ncall=0
        for step,(goal,pressure,w,ng) in enumerate(cfg['tracks'][index][stage]):
            def fun(x):
                nonlocal ncall
                v=j.call(mesh,x);ncall+=1
                if not v:return np.full(n+3*(mesh["N"]+1)+D+9,4.8)
                d=x[-1];dev=cfg['weights'][index]
                q=np.asarray(v['negcost']+v['poscost'])
                b=np.asarray(v['radcost'])
                return np.concatenate((
                    w*np.array(v["F"]),np.maximum(q*d-pressure,0)*.15,
                    np.maximum(b-d,0)*1.75,
                    .000035*np.arange(1,D+1)**1.35*x[-1-D:-1],
                    np.array([max(0.,goal*d-v['gap']),.002*max(0.,2.5-d),.002*max(0.,d-3.5),
                     .01*max(v['traceerr']-.002,0.),.01*max(v['def']-.002,0.),.02*max(v['last']-.0005,0.),
                     .05*max(.08-v['hmin'],0.),dev*max(.01+np.sum(x[n+4:-1:2]),0.),
                     .02*max(0.,v['mean']-.00005)])))
            def jac(x):
                z=fun(x)
                mat=np.empty((len(z),len(x)))
                for k in range(len(x)):
                    p=x.copy()
                    h=2.e-6*scale[k]
                    p[k]+=h
                    f=fun(p)
                    if f[0]==4.8:
                        p[k]=x[k]-h
                        h=-h;f=fun(p)
                    mat[:,k]=(f-z)/h
                return mat
            z=least_squares(fun,x,jac=jac,x_scale=scale,bounds=(L,U),max_nfev=ng,ftol=2.e-9,xtol=2.e-9)
            x=z.x
            v=j.call(mesh,x)
            if not v:
                log('STALLED',stage=stage,step=step,calls=ncall);break
            record={key:v[key] for key in ['norm','traceerr','mean','def','last','D','peak','reachRatio','gap','ampRatio','wmin','hmin','xyz','z','upperRatio']}
            log("SHOOT",stage=stage,step=step,goal=goal,b=x[n+1],q=x[n+2],a=x[0],c2=x[1],X=x[n]/x[n+1]-x[n+3]/2,
                boost=float(-np.sum(x[n+4:-1:2])),merit=float(z.cost),steps=z.nfev,calls=ncall,detail=record,seconds=time.monotonic()-start)
            raw.append(dict(stage=stage,step=step,v=v,x=x.tolist()))
        if len(raw)>0:
            later=cfg['measures'][stage]
            pose=np.r_[x[:n],np.zeros(later['n']-n),x[n:]]
            v=j.call(later,pose)
            if v:
                raw.append(dict(stage=stage,step=-1,v=v,x=pose.tolist()))
                log("FINER",stage=stage,detail={key:v[key] for key in record})
    j.end()
    name=out/("ray-%d.json"%index)
    name.write_text(json.dumps(raw,sort_keys=True,separators=(',',':')))
    log("PROFILE",sha=hashlib.sha256(name.read_bytes()).hexdigest(),seconds=time.monotonic()-start)
if __name__=="__main__":
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    path=Path('transport.cjs')
    path.write_text(JS)
    with concurrent.futures.ProcessPoolExecutor(3) as pool:
        list(pool.map(run,[(i,path,cfg,out) for i in range(len(cfg['tracks']))]))
