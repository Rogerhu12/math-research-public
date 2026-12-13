
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from scipy import sparse as sp
from scipy.linalg import cho_factor,cho_solve
from math import comb
from pathlib import Path
import hashlib,sys,json,time

def log(tag,**kw):print(tag,json.dumps(kw),flush=True)
def dot(X,Y):
    return np.sum(X*Y,axis=0)
def cross(X,Y):
    return np.cross(X,Y,axis=0)
def gram(Y):
    F,V,W=Y[:3]
    return np.stack([dot(V,V),dot(V,W),dot(W,W)])
def pencil(X,P):
    a,b,c=X
    p,q,r=P
    D=a*c-b*b
    e=p/a;f=(q-e*b)/np.sqrt(D)
    m=(r*a-2*q*b+p*c)/(2*D)
    gap=np.sqrt((m-e)**2+f*f+1.e-28)
    return e,np.sqrt(2.)*f,2*m-e,m+gap,m-gap


shooting=r''''use strict';
function newsolver(o={}){
 let {n=6,N=20,S=40,Nt=30,Nit=20,K=2*n+2}=o, ne=N+1, step=Math.PI/(2*N), pi=Math.PI, max=Math.max, abs=Math.abs;
 function buf(n){return new Float64Array(n)}
 let D=buf(2*ne*ne);
 for(let i=0;i<=N;i++)for(let j=0;j<=N;j++)for(let k=1;k<N;k++){
 let w=4*k/N; D[i*ne+j]-=w*Math.sin(pi*k*i/N)*Math.cos(pi*k*j/N)*(j==0||j==N?.5:1);D[ne*ne+i*ne+j]+=w*Math.cos(pi*k*i/N)*Math.sin(pi*k*j/N)
 }
 // The initial parameter eta is the horizontal projected turning angle. Preserve theta as a state.
 let q;
 let points=[];

function raw(c,eta) {
 let C=Math.cos(eta),S=Math.sin(eta),w=1,t=eta,v=0,v1=0,v2=0;
 for(let k=0;k<n;k++){
 let j=2*(k+1),co=Math.cos(j*eta),si=Math.sin(j*eta),u=c[k];
 if(k%2===1){w+=u*co;t+=u*si/j}
 else {v+=u*si;v1+=u*j*co;v2-=u*j*j*si}
 }
 let a=Math.cos(v),d=Math.sin(v),J=Math.hypot(a,v1),n0=J/w,A=a*v2+d*v1*v1,D=J*J,B=A/D+d,Q=-B/J;
 // Frames of the geodesic
 let R=[C,S,0],E=[-S*a,C*a,d],P=[S*d,-C*d,a],T=R.map((x,i)=>(x*v1+P[i]*a)/J),N0=R.map((x,i)=>(x*a-P[i]*v1)/J);
 return {w,t,a,v,v1,n0,J,Q,C,S,E,T,N0}
}
function waist(c,derived=false){
 let y=buf(4*ne+8+(derived?12*ne:0)),xl=0,zl=0;
 if(derived){
 let O=buf(3*ne),NQ=4;
 for(let i=0;i<N;i++){
 let off=i*3;for(let v=0;v<3;v++)O[off+3+v]=O[off+v];
 for(let j=0;j<NQ;j++){
 let x=(i+(j+.5)/NQ)*step,d=step/(2*NQ);
 for(let k of [-1,1])for(let l of [-1,1]){
 let q=l<0?.3399810435848563:.8611363115940526,z=l<0?.6521451548625461:.34785484513745385;
 let o=raw(c,x+d*q*k);
 for(let v=0;v<3;v++)O[off+3+v]+=z*d*o.w*o.E[v]
 }
 }
 }
 xl=-O[3*N];zl=-O[3*N+2]/2;
 for(let i=0;i<=N;i++){
 let p=4*ne+8+12*i;
 y[p]=O[3*i]+xl;y[p+1]=O[3*i+1];y[p+2]=O[3*i+2]+zl;
 }
 }
 
 for(let i=0;i<=N;i++){
 let o=raw(c,i*step),{n0,J,Q,T,E,N0}=o,p=4*ne+8+12*i;
 y[i*4]=1/n0;y[i*4+1]=Q;y[i*4+2]=J;y[i*4+3]=o.t;
 if(derived)for(let k=0;k<3;k++){y[p+3+k]=T[k];y[p+6+k]=E[k];y[p+9+k]=N0[k]}

 }
 return y;
}
 // Transport on the negative part and across the simple Airy zero.
 function neg(c,derived=false){
 
 let beta=c[n], y=waist(c,derived), z=buf(y.length),k1=buf(y.length),k2=buf(y.length),k3=buf(y.length),k4=buf(y.length),peak=0,wmin=1e8,hmin=99;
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

 }
 }
 }
 if(derived)points.push(y.slice());
 let m=o.m??2,sigma=o.sigma??.3,a=((o.gamma??pi/Math.sqrt(8))*1.5)**(2/3),T=beta;
 if(T<=0)return {peak:Infinity};
 let G=[],ff=1,pp=m,dx0=(T+a)/(2*S);
 q=sigma*(1+m*(a+T))**2*Math.sqrt(T);
 for(let i=0;i<=2*S;i++){
 let x=-a+dx0*i,B0=x,B1=x+dx0*.5,B2=x+dx0,d=dx0,M=1+i*dx0*m;
 G.push([ff/M,sigma*(M*pp-m*ff),sigma**2*M**4*x,1/(sigma*M*M)]);
 let g1=B0*ff,f2=pp+g1*d/2,g2=B1*(ff+pp*d/2),f3=pp+g2*d/2,g3=B1*(ff+f2*d/2),f4=pp+g3*d,g4=B2*(ff+f3*d);
 ff+=d*(pp+2*f2+2*f3+f4)/6;pp+=d*(g1+2*g2+2*g3+g4)/6
 }
 {
 let cnt=S,dx=2*dx0;
 for(let k=0;k<cnt;k++){
 let x=-a+dx*k,t=G[2*k],u=G[2*k+1],v=G[2*k+2];
 deriv(x,y,k1,t); for(let i=0;i<y.length;i++)z[i]=y[i]+k1[i]*t[3]*(dx/2)
 deriv(x+dx/2,z,k2,u);for(let i=0;i<y.length;i++)z[i]=y[i]+k2[i]*u[3]*(dx/2)
 deriv(x+dx/2,z,k3,u);for(let i=0;i<y.length;i++)z[i]=y[i]+k3[i]*u[3]*dx
 deriv(x+dx,z,k4,v);for(let i=0;i<y.length;i++)y[i]+=(k1[i]*t[3]+2*k2[i]*u[3]+2*k3[i]*u[3]+k4[i]*v[3])*dx/6
 if(derived)points.push(y.slice());
 if(wmin<=0||hmin<=0||!isFinite(y[0]))return {wmin,hmin,peak:Infinity}
 }
 }
 let [f,p]=G[2*S],g=1+p*p,alpha=(f+p/q)/2,bet=(f-p/q)/2;
 let U=buf(n+1),V=buf(n+1),A=buf(n+1),B0=buf(n+1);
 for(let i=0;i<=N;i++){
 let W=y[4*i],v=y[4*i+1],H=y[4*i+2],t=y[4*i+3],w=(i==0||i==N?1:2)*H/N/g;
 for(let j=0;j<=n;j++){U[j]+=w*(1-W)*Math.cos(2*j*t);V[j]+=w*v*Math.sin(2*j*t)/q}
 }
 U[0]*=.5;
 for(let j=0;j<=n;j++){A[j]=(U[j]-V[j])*.5;B0[j]=(U[j]+V[j])*.5}
 return {q,points,y,peak,wmin,hmin,A,B0,U,V,p,f,g,alpha,bet}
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
 let err;
 for(let iter=0;iter<Nit;iter++){
 T.fill(0);
 for(let i=0;i<=M;i++)for(let j=0;j<=K;j++){
 let u=c[i],v=0;
 for(let k=1;k<=n;k++){u+=(p[i*m+k]+b[i*m+k])*ci[j*m+k];v+=(b[i*m+k]-p[i*m+k])*si[j*m+k]}
 let w=(j==0||j==K?1:2)/K*(u*u+v*v)/(1+d[i]*u);
 for(let k=0;k<=n;k++)T[i*m+k]+=w*ci[j*m+k]*(k==0?.5:1)
 }
 err=0;
 let relax=1;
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
 if(!isFinite(err)||err<2e-14)break;
 }
 return {p,b,c,err,T,d,gm}
 }
 function ev(c,extra=false){
 let u=neg(c,extra);if(!u.A)return null;let v=cap(u);if(!v||!isFinite(v.err))return null;
 let M=Nt,m=n+1,F=buf(n);for(let i=1;i<=n;i++)F[i-1]=u.B0[i]-v.b[m*M+i];
 return {u,v,F}
 }
 return {waist,neg,cap,ev}
}
function inspect(S,c,o,details=false){
 let e=S.ev(c,true);
 if(!e)throw Error('invalid solution');
 let {u:a,v:b,F}=e,{N,n,Nt:M}=o,q=a.q,ne=N+1,h=1/M;
 let rec=[],ends=[],grid=[],D=0,peak=a.peak,minn=100,traceerr=0,negtrace=0;
 function record(p,t){ D=Math.max(D,2*Math.hypot(p[0],p[1],p[2]));grid.push([p[0],p[1],p[2],p[9],p[10],p[11],t]) }
 function calc(i,t){
 let y=i*h,ff=a.alpha+a.bet*y*y,A=Math.sqrt(b.d[i]),g=A*A,ds=A/(q*ff*ff),u=b.c[i],v=0;
 for(let k=1;k<=n;k++){let p=b.p[i*(n+1)+k],q=b.b[i*(n+1)+k];u+=(p+q)*Math.cos(2*k*t);v+=(q-p)*Math.sin(2*k*t)}
 let l=ff/A*(1+g*u),m=q*ff*ff*v,K=q*q*ff**4/(g*g),k=(K+m*m)/l;
 peak=Math.max(peak,(Math.abs(k+l)+Math.sqrt((k-l)**2+4*m*m))*.5);minn=Math.min(minn,l);
 return [ds,k,m,l,u,v];
 }
 function deriv(x,b,z){
  let [s,k,m]=b;
  for(let i=0;i<3;i++){z[i]=s*x[i+3];z[i+3]=-s*k*x[i+9];z[i+6]=-s*m*x[i+9];z[i+9]=s*(k*x[i+3]+m*x[i+6])}
 }
 for(let i=0;i<ne;i++){
  let idx=4*ne+8+12*i;
  for(let j=0;j<a.points.length;j++){let p=a.points[j].subarray(idx,idx+12);D=Math.max(D,2*Math.hypot(...p.subarray(0,3)));rec.push([j,i,a.points[j][4*i+3],...p.slice(0,3)])}
  // Fixed material angle on the polar cap, fourth-order Lobatto panels.
  let p=a.y.slice(idx,idx+12),t=a.y[4*i+3],a1=calc(M,t),W=a.y[4*i],V=a.y[4*i+1];
  traceerr=Math.max(traceerr,Math.abs(a1[4]-(1/W-1)/a.g),Math.abs(a1[5]-V/(a.g*W*q)));
  let r=new Float64Array(12),s=new Float64Array(12),u=new Float64Array(12),v=new Float64Array(12),w=new Float64Array(12);
  for(let j=M;j>0;j-=2){
   let b1=calc(j-1,t),b2=calc(j-2,t);
   deriv(p,a1,u);v.set(u);w.set(u);
   for(let it=0;it<9;it++){
    for(let k=0;k<12;k++){r[k]=p[k]+h/12*(5*u[k]+8*v[k]-w[k]);s[k]=p[k]+h/3*(u[k]+4*v[k]+w[k])}
    deriv(r,b1,v);deriv(s,b2,w)
   }
   p.set(s);a1=b2;rec.push([a.points.length-1+(M-j+2)/2,i,t,...s.slice(0,3)]);
   D=Math.max(D,2*Math.hypot(...p.subarray(0,3)));if(j>2&&j%Math.max(2,2*Math.floor(M/48))==0)record(p,t)
  }
  ends.push({p,t});
 }
 return rec;
}
'''

import subprocess,resource
from scipy.linalg import null_space
from scipy.optimize import brentq
def memory():return int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024)
# Seed only. The formulae in r940_shoot_the_alternating_height_waist_...
# are used with the full arrays retained, instead of extrema.
def reference(cfg):
    setting=cfg["shoot"]
    js=shooting+"\nconst o="+json.dumps(setting)+", c="+json.dumps(cfg["controls"])+";\nconsole.log(JSON.stringify(inspect(newsolver(o),c,o)));"
    dat=np.array(json.loads(subprocess.check_output(["node","-e",js])))
    n=setting['N']
    table=dat.reshape(n+1,-1,6).transpose(1,0,2)
    arc=np.linalg.norm(np.diff(table[:,0,3:],axis=0),axis=-1)
    s=np.r_[0.,np.cumsum(arc)]
    log("SEED",length=float(s[-1]),extremum=float(np.max(np.linalg.norm(table[:,:,3:],axis=2))))
    return s/s[-1],table

class Design:
    def __init__(self,cfg):
        self.cfg=cfg;self.L=cfg["length"]
        self.m=cfg["modes"]
        self.freq=np.array([2*j+1 for j in range(self.m+1)]+[-2*j-1 for j in range(self.m+1)]+[2*j for j in range(self.m+1)])
        self.nz=self.nh=2*(self.m+1)
        self.harm=len(self.freq)
        a=np.array(cfg["knots"])
        self.breaks=a
        knots=np.r_[np.zeros(5),a,np.ones(5)]
        p=len(knots)-6
        self.raw=B=BSpline(knots,np.eye(p),5)
        self.fields=[]
        self.gap=None
        self.affine=[]
        self.rel=np.zeros((p,self.harm))
        self.summaries=[]
        self.loc=[]
        for j,n in enumerate(self.freq):
            # The parity at the geodesic waist is imposed on the actual
            # Cartesian coordinates, not the shape operator.
            if cfg.get("glide",False):
                assert cfg["angular"]==0.
                sign=(-1)**int((n-1)//2) if j<self.nh else -(-1)**int(n//2)
            else:sign=1 if j<self.nh else -1
            left=np.stack([B(0.,k)[:3] for k in ([1] if sign==1 else [0,2])])
            left=null_space(left/np.linalg.norm(left,axis=1)[:,None])
            if j==0:
                orders=[0,2]
            elif j==self.nh:orders=[1]
            elif j==self.nh+1:orders=[0,1]
            else:orders=[0,1,2]
            right=np.stack([B(1.,k)[-3:] for k in orders])
            right=null_space(right/np.linalg.norm(right,axis=1)[:,None])
            for block,k0 in [(left,0),(np.eye(p-6),3),(right,p-3)]:
                for r in block.T:
                    z=np.zeros(p)
                    z[k0:k0+len(r)]=r
                    self.fields.append(z);self.loc.append(j)
        self.loc=np.array(self.loc)
        self.fields=np.stack(self.fields).T
        idx=np.argsort(np.argmax(abs(self.fields),axis=0))
        self.fields=self.fields[:,idx];self.loc=self.loc[idx]
        self.size=len(idx)
        self.T=np.eye(self.harm)[self.loc]
    def angles(self,u):
        # theta(u) is the fixed, monotone angular coordinate of the
        # rotational metric. u clusters the nodes near narrow turns.
        return u+.5*self.cfg["angular"]*np.sin(2*u)
    def fourier(self,u):
        n=self.freq[:,None]
        t=self.angles(u)
        dt=1+self.cfg["angular"]*np.cos(2*u)
        dd=-2*self.cfg["angular"]*np.sin(2*u)
        modes=n*u[None,:]
        first=n+np.zeros_like(u)
        second=np.zeros_like(first)
        for j in [0,self.nh+1]:
            modes[j]=n[j]*t
            first[j]=n[j]*dt
            second[j]=n[j]*dd
        def basis(r):
            wave=np.exp(1j*modes)
            if r==1:wave*=1j*first
            if r==2:wave*=1j*second-first*first
            a=np.zeros((3,self.harm,len(u)))
            a[0,:self.nh]=wave.real[:self.nh]
            a[1,:self.nh]=wave.imag[:self.nh]
            a[2,self.nh:]=wave.real[self.nh:]
            return a
        a,b,c=[basis(r) for r in range(3)]
        return [a,b/dt,(c-b*(dd/dt))/dt**2]
    def coeff(self,v,i=0):return (self.raw(v,i)@self.fields)/self.L**i
    def seed(self,raw):
        v,table=raw
        u=np.linspace(0.,np.pi/2,5*self.m+26)
        A=self.fourier(u)[0].transpose(0,2,1).reshape(-1,self.harm)
        P=np.linalg.pinv(A)
        U=[]
        for row in table:
            x=row[:,2].copy()
            x[0]=0.;x[-1]=np.pi/2
            y=row[:,3:].copy()
            c=np.array([-1.,1.,1.])
            d=np.array([1.,-1.,1.])
            interp=CubicSpline(np.r_[-x[1:][::-1],x,np.pi-x[:-1][::-1]],np.vstack([d*y[1:][::-1],y,c*y[:-1][::-1]]))
            U.append(P@interp(self.angles(u)).T.ravel())
        U=np.array(U)
        x=np.zeros(self.size)
        B=self.coeff(v)
        for j in range(self.harm):
            mask=self.loc==j
            x[mask]=np.linalg.lstsq(B[:,mask],U[:,j],rcond=2.e-12)[0]
        return x

def project_radial(Y):
    a,b,c=gram(Y)
    d=a.mean(axis=1)[:,None]
    f=c.mean(axis=1)[:,None]
    X=np.stack([a/d-1.,np.sqrt(2.)*b/np.sqrt(d*f),c/f-1.])
    return X,(d,f)
class Controller:
    def __init__(self,cfg,design,stage):
        self.cfg=cfg;self.st=stage
        D=self.D=design
        self.phi=np.linspace(0.,np.pi/2,stage['az']+1)
        self.theta=D.angles(self.phi)
        self.ang=D.fourier(self.phi)
        a=D.breaks
        n=self.nv=len(stage['off'])
        self.v=v=(a[:-1,None]+np.outer(np.diff(a),stage['off'])).ravel()
        self.radial=(1.-v[:,None])
        self.pairs=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]
        self.basis=[D.coeff(v,i)/self.radial**j for i,j in self.pairs]
        self.blocks=[]
        for r in range(len(a)-1):
            rr=slice(n*r,n*r+n)
            ids=np.flatnonzero(np.any(self.basis[0][rr]!=0.,axis=0))
            self.blocks.append((rr,ids))

        self.tolerance=stage["rms"]
    def body(self,x):
        return np.stack([np.einsum("vk,ckp->cvp",(b*x)@self.D.T,self.ang[j],optimize=True) for b,(_,j) in zip(self.basis,self.pairs)])
    def penalty(self,Y,detail=False):
        F,V,W,B,C,D=Y
        a,b,c=dot(V,V),dot(V,W),dot(W,W)
        det=a*c-b*b
        if not np.iscomplexobj(Y) and np.min(det)<.006:raise ValueError("immersion")
        N=cross(W,V)/np.sqrt(det);R=self.cfg["R"]
        L=[-R*dot(N,S) for S in [B,C,D]]
        _,_,_,kh,kl=pencil((a,b,c),L)
        vert=V[2]/self.radial
        rad=np.sqrt(dot(F,F))
        cyl=(dot(F[:2],N[:2])-R*dot(N[:2],N[:2]))/self.radial**2
        if detail:
            def worst(w):
                i,j=np.unravel_index(np.argmax(w),w.shape)
                return [float(w[i,j]),float(self.v[i]),float(self.theta[j])]
            return dict(focus=worst(np.maximum(kh,-kl)),height=worst(-vert),cylinder=worst(-cyl),radius=worst(rad),
                area=float(np.min(np.sqrt(det))),speeds=[float(np.sqrt(a.min())),float(np.sqrt(a.max()))])
        def pos(z):return np.where(z.real>0.,z,0.)
        g=self.st['cap'];w=self.st['weight']
        return np.stack([w*pos(kh-g),w*pos(-kl-g),.7*pos(.045-vert),.3*pos(.072-cyl),
            4.*pos(rad-self.cfg["outer"]),.12*pos(a-1.45),.12*pos(.55-a),.08*pos(.19-c)])
    def deriv(self,Y):
        r=self.penalty(Y)
        g=np.zeros((len(r),*Y.shape))
        Z=Y.astype(complex)
        for j,k in np.ndindex(6,3):
            Z[j,k]+=1.e-21j
            g[:,j,k]=self.penalty(Z).imag*1.e21
            Z[j,k]=Y[j,k]
        return r,g
    def evaluate(self,x,der=False,report=False):
        N=self
        Y=self.body(x)
        # For the glide reflection the same marked station on the two
        # mirror meridians has opposite horizontal and vertical shifts.
        # The positive-height branch is an unconditional four-point bound.
        X=Y[0,0,:,0];U=Y[0,1,:,-1];P=Y[0,2,:,0];Q=Y[0,2,:,-1]
        dist=np.hypot(X-U,P-Q)
        mask=(P*Q>0.)&(X*U>0.)
        idx=np.argmax(np.where(mask,dist,0.))
        gap=dist[idx]
        if gap<=1.e-10:raise ValueError('gap')
        hx=self.ang[0][0,self.D.loc,0]-self.ang[0][1,self.D.loc,-1]
        hz=self.ang[0][2,self.D.loc,0]-self.ang[0][2,self.D.loc,-1]
        self.Jgap=self.basis[0][idx]*((X[idx]-U[idx])*hx+(P[idx]-Q[idx])*hz)/gap
        z=self.st.get('wp',32.)
        h=np.array([min(0.,gap-self.st['gap'])*z])
        if der:
            D=(z*float(h[0]<0.)*self.Jgap)[None,:]
            r,grad=self.deriv(Y)
        else:r=self.penalty(Y)
        X,(p,q)=project_radial(Y)
        Q=X/self.tolerance
        radial=1.+self.st['rimfactor']*np.exp(-N.v[:,None]/.052)
        weights=np.sqrt(radial*(1.+np.sum(Q*Q,axis=0)))
        strain=(X*X*radial).sum()+.5*((X*X).sum(axis=0)**2*radial).sum()/self.tolerance**2
        barrier=(h@h)+(r*r).sum()
        loss=float(strain+barrier)
        if not np.isfinite(loss):raise ValueError('objective')
        if report:
            def peak(w):
                i,j=np.unravel_index(np.argmax(w),w.shape)
                return [float(w[i,j]),float(N.v[i]),float(N.phi[j])]
            u,v,w=X
            price=np.abs(u+w)*.5+np.sqrt(.25*(u-w)**2+.5*v**2)
            info=self.penalty(Y,True)
            info.update(peak=peak(price),rms=float(np.sqrt((price**2).mean())),
                waist=[float(Y[0,0,0,0]),float(P[0])],winner=[float(self.v[idx]),float(Y[0,0,idx,0]),float(U[idx]),float(P[idx]),float(Y[0,2,idx,-1])],weight=self.tolerance,score=loss,obstacle=float(barrier),opposite=float(gap),
                terms=[peak(abs(a)) for a in X],ratio=float(gap/(2*info["radius"][0])),station=peak(np.sqrt((Y[0,0,:,0]-Y[0,1,:,-1])**2+(Y[0,2,:,0]-Y[0,2,:,-1])**2)[:,None]))
            return info
        if not der:return loss
        H=D.T@D;g=D.T@h;reg=np.zeros_like(H)
        for rr,ids in self.blocks:
            J=np.empty((*Y[:,:,rr].shape,len(ids)))
            for i,(_,order) in enumerate(self.pairs):
                A=self.ang[order][:,self.D.loc[ids]].transpose(0,2,1)
                J[i]=self.basis[i][rr][:,ids][None,:,None,:]*A[:,None]
            # Differential of the diagonal radial mean at all angles.
            a,b=Y[1:3,:,rr]
            U,V=J[1:3]
            def pair(A,B):return np.einsum("crp,crpk->rpk",A,B)
            E=2.*pair(a,U)/p[rr,:,None]
            G=2.*pair(b,V)/q[rr,:,None]
            B12=np.sqrt(2.)*(pair(a,V)+pair(b,U))/np.sqrt(p[rr,:,None]*q[rr,:,None])
            P=E.mean(axis=1,keepdims=True);Q=G.mean(axis=1,keepdims=True)
            R=np.stack((E-(1.+X[0,rr,:,None])*P,
                B12-.5*X[1,rr,:,None]*(P+Q),G-(1.+X[2,rr,:,None])*Q))
            C=(R*weights[rr,:,None]).reshape(-1,len(ids))
            d=(X[:,rr]*weights[rr]).ravel()
            # The barrier derivative is local. Omit numerically zero rows.
            active=np.nonzero(r[:,rr]>1.e-12)
            ix,ii,jj=active
            if len(ix):
                gradients=grad[ix,:,:,ii+rr.start,jj].reshape(len(ix),-1)
                J0=J[:,:,ii,jj].transpose(2,0,1,3).reshape(len(ix),18,len(ids))
                W=np.einsum("ic,ick->ik",gradients,J0)
                C=np.vstack((C,W));d=np.r_[d,r[:,rr][active]]
            u=np.ix_(ids,ids)
            H[u]+=C.T@C
            g[ids]+=C.T@d
            Breg=J[:3].copy()
            Breg[0]*=.04
            T=Breg.reshape(-1,len(ids))
            reg[u]+=T.T@T
        return loss,H,g,reg

def direction(H,g,B,mu):
    L=H+mu*B
    d=np.sqrt(np.maximum(np.diag(L),1.e-18));L/=d;L/=d[:,None]
    for extra in [2.e-13,1.e-11,1.e-9,1.e-7]:
        L.flat[::len(g)+1]+=extra
        try:
            v=cho_solve(cho_factor(L,check_finite=False),-g/d,check_finite=False)/d
            if np.isfinite(v).all():return v
        except np.linalg.LinAlgError:pass
    raise ValueError("singular")
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True)
    raw=Design(cfg)
    probe=Controller(cfg,raw,cfg['independent'])
    init=raw.seed(reference(cfg))
    x=init.copy()
    clock=time.monotonic()
    log("REVOLUTION_START",size=len(x),report=probe.evaluate(x,report=True))
    for level,st in enumerate(cfg["fitradial"]):
        if st.get("reset",False):x=init.copy()
        sim=Controller(cfg,raw,st)
        start=sim.evaluate(x,report=True)
        log("REVOLUTION_PASS",level=level,report=start)
        mu=st['mu']
        for i in range(st['steps']):
            value,H,g,B=sim.evaluate(x,True)
            if i==0:
                p=direction(H,g,B,max(.001,mu))
                w=min(1.e-4,.000001/(np.max(abs(p))+1.e-12))
                for test in range(40):
                    try:
                        chk=(sim.evaluate(x+w*p)-sim.evaluate(x-w*p))/(2.*w)
                        break
                    except ValueError:w*=.25
                else:chk=0.
                log("REVOLUTION_CHECK",diff=float(chk),analytic=float(2*g@p),step=float(w))
            gain=0.
            for trial in range(6):
                p=direction(H,g,B,mu)
                pred=-2.*g@p-p@H@p
                if pred<=0.:mu*=16.;continue
                for alpha in (1.,.61,.31,.16,.072,.032,.014):
                    try:loss=sim.evaluate(x+alpha*p)
                    except (ValueError,FloatingPointError):continue
                    if loss<value:
                        gain=(value-loss)/value
                        actual=(value-loss)/(-2*alpha*g@p-alpha**2*p@H@p)
                        x+=alpha*p
                        if alpha==1. and actual>.53:mu=max(st['floor'],mu*.42)
                        elif alpha<=.31 or actual<.1:mu*=3.
                        break
                if gain>0.:break
                mu*=11.
            del H,B,g
            if (i+1)%5==0 or i<3 or gain<1.e-10:
                log("REVOLUTION_ITER",level=level,k=i,rho=float(mu),gain=float(gain),
                    report=sim.evaluate(x,report=True),seconds=time.monotonic()-clock,memory=memory())
            if mu>1.e5 or gain<1.e-10 or time.monotonic()-clock>15800:break
        dest=out/f"radial-{level}.npz"
        np.savez_compressed(dest,x=x)
        log("REVOLUTION_END",level=level,report=probe.evaluate(x,report=True),sha=hashlib.sha256(dest.read_bytes()).hexdigest(),seconds=time.monotonic()-clock)
        if time.monotonic()-clock>15800:break
if __name__=="__main__":main()
