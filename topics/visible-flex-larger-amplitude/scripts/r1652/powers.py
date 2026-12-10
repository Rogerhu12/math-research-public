"""Changed smooth Frenet curvatures and torsions, a genuine quarter-root and
external nonrigid closed sections. The variables include the physical hard family."""
import sys,json
import numpy as np
from numpy.linalg import norm
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist
from scipy.spatial.transform import Rotation
from scipy.stats import qmc
pi=np.pi
def coef(q,h,v):
    T,pt,b6,dp,a,b,c,p,off,jit,rad,gain,amp=v
    x=4*q-p;y=4*q-p-off
    return (1-h)*a*(np.cos(x)+c*np.cos(2*x+.2))+h*b*(np.cos(y)+c*np.cos(2*y-.2))+jit*np.sin(pi*h)*np.cos(4*q-.7)
def tors(q,v):
    return v[0]*(np.cos(2*q-v[1])+v[2]*np.cos(6*q-3*v[1]+v[3]))
def track(v,h,c,N):
    dt=pi/(2*N);qu=np.array([1.,0.,0.,0.]);xx=np.zeros(3)
    out=np.empty((N+1,7));out[0,:4]=qu;out[0,4:]=xx
    for i in range(N):
        q=(i+.5)*dt;k=c+coef(q,h,v);t=tors(q,v);mag=np.sqrt(k*k+t*t)
        z=mag*dt/2
        for part in range(2):
            sc=.5*dt*np.sinc(z/(2*pi))*.5;bc=np.cos(z/2)
            w,a,b,d=qu;ox=t*sc;oz=k*sc
            qu=np.array([bc*w-a*ox-d*oz,bc*a+w*ox+b*oz,bc*b+d*ox-a*oz,bc*d+w*oz-b*ox])
            if part==0:
                w,a,b,d=qu;xx+=dt*np.array([1-2*(b*b+d*d),2*(a*b+w*d),2*(a*d-w*b)])
        out[i+1,:4]=qu;out[i+1,4:]=xx
    return out
def rootpath(v,h,N):
    a=1.24;b=1.62
    x=track(v,h,a,N)[-1,3]-np.sqrt(.5);y=track(v,h,b,N)[-1,3]-np.sqrt(.5)
    for _ in range(14):
        if abs(y)<8e-14:break
        if abs(y-x)<1e-12:break
        c=max(.6,min(3.15,b-y*(b-a)/(y-x)));a,b=b,c;x,y=y,track(v,h,c,N)[-1,3]-np.sqrt(.5)
    return b,y,track(v,h,b,N)
def frame(v,h,Q,fine):
    c,err,d=rootpath(v,h,(Q//4)*fine)
    if abs(err)>2e-8:raise ValueError('quarter root residual')
    d=d[::fine];F=Rotation.from_quat(d[:,[1,2,3,0]]).as_matrix()
    J=F[-1]@np.diag([1,1,-1]);O=np.linalg.solve(np.eye(3)-J,d[-1,4:])
    X=d[:-1,4:]-O;axis=np.linalg.svd(J+np.eye(3))[2][-1];axis*=np.sign(axis@F[0,:,2]) or 1
    ex=F[0,:,0]-axis*(axis@F[0,:,0]);ex/=norm(ex);G=np.stack([ex,np.cross(axis,ex),axis])
    row=np.concatenate([F[:-1].transpose(0,2,1),X[:,None]],axis=1);p=[]
    for _ in range(4):p.append(row@G.T);row=row@J.T;row[:,2]*=-1
    frame=np.concatenate(p);return frame,c,err
def spec(x,axis,period,order=1):
    n=x.shape[axis];a=np.fft.fftfreq(n)*n;freq=1j*a*2*pi/period;freq[n//2]=0
    if order<0:
        fac=np.zeros(n,complex);i=freq!=0;fac[i]=1/freq[i]
    else:fac=freq**order
    sz=[1]*x.ndim;sz[axis]=n;y=np.fft.ifft(np.fft.fft(x,axis=axis)*fac.reshape(sz),axis=axis).real
    return y-np.take(y,[0],axis=axis) if order<0 else y
def jet(v,h,Q,M,fine):
    ph=v[:13];f,c,err=frame(ph,h,Q,fine);q=np.arange(Q)*2*pi/Q;r=np.arange(M)*2/M;H=f[:,:3];P=f[:,3]
    kk=c+np.array([coef(x,h,ph) for x in q]);t=np.array([tors(x,ph) for x in q])
    dk=spec(kk,0,2*pi);dt=spec(t,0,2*pi);turnAmp,m,rq,rphase,camb,free2,d=v[13:]
    md=round(m);rad=v[10]*(1+rq*np.cos(4*q-rphase));delta=d;arc=pi*rad+delta
    length=arc+.16/(1+turnAmp);x=(r[:,None]%1)*length[None]-.08/(1+turnAmp)
    def turn(vv):
        a=np.clip(vv/delta,0,1);return delta/rad[None]*(2.5*a**4-3*a**5+a**6)
    def smooth(y):
        z=np.clip(y/delta,0,1);return z**3*(10+z*(-15+6*z))
    a=np.where(x<=0,0,np.where(x<delta,turn(x),np.where(x<arc-delta,(x-delta/2)/rad[None],np.where(x<arc,pi-turn(arc-x),pi))))
    ar=length[None]/rad[None]*smooth(x)*smooth(arc[None]-x)
    theta=a+pi*(r[:,None]>=1);fp=-np.sin(theta);bp=np.cos(theta)
    dens=1+turnAmp*np.cos(a)**(2*md);densr=-2*md*turnAmp*np.sin(a)*np.cos(a)**(2*md-1)*ar
    kref=np.array([coef(y,.43,ph) for y in q]);eta=spec(kref,0,2*pi,-1);eta=(eta-eta.mean())*v[11]+camb*np.cos(4*q-v[7])
    y=np.stack((fp*eta,fp,bp),-1);dy=np.stack((-bp*eta,-bp,fp),-1)*ar[...,None]
    z=length[None,:,None]*dens[...,None]*y;dr=length[None,:,None]*(densr[...,None]*y+dens[...,None]*dy)
    coat=v[12]*(1+.4*np.cos(4*q))*(h+.2*np.sin(pi*h))+free2*np.cos(4*q-v[7]+.4)*h
    rot=np.sin(a)**3*coat[None];rotp=3*np.sin(a)**2*np.cos(a)*ar*coat[None]
    co=np.cos(rot);si=np.sin(rot)
    def rotz(y):return np.stack((y[...,0]*co-y[...,1]*si,y[...,0]*si+y[...,1]*co,y[...,2]),-1)
    ur=rotz(z);urr=rotz(dr)+rotp[...,None]*np.stack((-ur[...,1],ur[...,0],np.zeros_like(rotp)),-1)
    u=spec(ur,0,2,-1);uq=spec(u,1,2*pi);uqq=spec(uq,1,2*pi);urq=spec(ur,1,2*pi)
    def om(x,k,t):return np.stack((-k*x[...,1],k*x[...,0]-t*x[...,2],t*x[...,1]),-1)
    uq1=uq+om(u,kk,t);uq1[...,0]+=1
    center=P.copy();U=ur.copy();V=uq1.copy()
    uqq=om(uq1,kk,t)+uqq+om(uq,kk,t)+om(u,dk,dt);urq+=om(ur,kk,t)
    n=np.cross(ur,uq1);area=norm(n,axis=-1);n/=np.maximum(area[...,None],1e-15)
    dot=lambda x,y:(x*y).sum(-1)
    aa=dot(ur,ur);bb=dot(ur,uq1);cc=dot(uq1,uq1);l=dot(n,urr);m=dot(n,urq);zz=dot(n,uqq)
    det=np.maximum(area**2,1e-18);u0=(aa*zz+cc*l-2*bb*m)/(2*det);K=(l*zz-m*m)/det
    cur=abs(u0)+np.sqrt(np.maximum(u0*u0-K,0));ij=np.unravel_index(cur.argmax(),cur.shape)
    X=P[None]+np.einsum('qij,rqi->rqj',H,u);nw=np.einsum('qij,rqi->rqj',H,n)
    return (X,center,H,U,V,urr,urq,uqq,kk,t,c)
P=np.array([1.6352470111022877,0.914222060971791,-0.2320870607474939,-0.15341138918710653,0.9878768741037031,1.0405746525377746,0.0279666884158205,5.212008817013445,2.855208641428336,0.19998150013571186,0.34487165696918964,-0.0806102210681115,-0.034286973109827784,0.04939262481508607,6,0.005236458234369279,-0.5585982496875705,-0.03414464955079331,0.027617311787509837,0.012])
from pathlib import Path
import os,hashlib


from scipy.sparse.linalg import cg,LinearOperator
from scipy.ndimage import map_coordinates
from scipy.spatial import cKDTree
dot=lambda a,b:np.sum(a*b,axis=-1)
def metric(src,b,full=False):
    X,center,H,U,V,urr,urq,uqq,k,t,c=src
    W=V.copy();W[...,0]+=b
    n=np.cross(U,W);d=norm(n,axis=-1);n/=d[...,None]
    E=dot(U,U);F=dot(U,W);G=dot(W,W)
    A=np.stack((G,-F,-F,E),-1).reshape(d.shape+(2,2))/d[...,None,None]
    if not full:
        der=np.stack((2*W[...,0],-U[...,0],-U[...,0],0*d),-1).reshape(A.shape)
        return A,(der-A*((E*W[...,0]-F*U[...,0])/d)[...,None,None])/d[...,None,None]
    xx=X+b*center[None]
    W2=uqq.copy();W2[...,1]+=b*k
    nn=np.einsum("qij,rqi->rqj",H,n)
    l=dot(n,urr);m=dot(n,urq);r=dot(n,W2)
    mean=(l*G+r*E-2*m*F)/(2*d*d)
    cur=abs(mean)+np.sqrt(np.maximum(0,mean**2-(l*r-m*m)/d**2))
    return xx,nn,d,np.stack([E,F,F,G],-1).reshape(A.shape),cur


def freq(variant,K,J):
    for j in range(J+1):
        for k in range(K+1):
            odd=(j+variant)%2
            if not k and odd:continue
            if not (k or j):continue
            for phase in range(1+(j>0)):
                yield k,odd,2*j,phase
def fields(names,r,q,variant):
    z=np.zeros((len(r),len(q),2,len(names)+1))
    z[:,:,variant,0]=1/(2*pi) if variant else .5
    for i,(k,odd,j,p) in enumerate(names,1):
        cr=np.cos(k*pi*r-.5*pi*odd);cq=np.cos(j*q-.5*pi*p)
        sr=-k*pi*np.sin(k*pi*r-.5*pi*odd);sq=-j*np.sin(j*q-.5*pi*p)
        z[:,:,0,i]=np.outer(sr,cq)
        z[:,:,1,i]=np.outer(cr,sq)
    return z




cpp=r'''#include <array>
#include <cstdio>
#include <cfloat>
#include <cmath>
#include <cassert>
#include <cfenv>
#include <iostream>
#include <limits>
#include <vector>
#include <algorithm>
using namespace std;
using R=double;
const R ep=2e-14, tiny=1e-290;
struct A{
    R a,q,t,h,c,r;
    A(R v=0,R b=0,R d=0,R e=0,R f=0,R g=0):a(v),q(b),t(d),h(e),c(f),r(g){}
    R w()const{return abs(q)+abs(t)+abs(h)+abs(c)+r;}
    R L()const{return abs(a)+w();}
    R high()const{return a+w()+ep*L()+tiny;}
    R low()const{return a-w()-ep*L()-tiny;}
    A integ(int i)const{A b=*this;if(i==0)b.q=0;else b.t=0;return b;}
};
A operator+(A x,A y){
    return A(x.a+y.a,x.q+y.q,x.t+y.t,x.h+y.h,x.c+y.c,
       (x.r+y.r+ep*(x.L()+y.L()))*(1+ep)+tiny);
}
A operator-(A x){return A(-x.a,-x.q,-x.t,-x.h,-x.c,x.r);}
A operator-(A x,A y){return x+(-y);}
A operator*(A x,A y){
    return A(x.a*y.a,x.a*y.q+x.q*y.a,x.a*y.t+x.t*y.a,x.a*y.h+x.h*y.a,x.a*y.c+x.c*y.a,
       (abs(x.a)*y.r+abs(y.a)*x.r+x.w()*y.w()+ep*x.L()*y.L())*(1+ep)+tiny);
}
A uni(A x,R z,R dz,R e){
    return A(z,x.q*dz,x.t*dz,x.h*dz,x.c*dz,
       (abs(dz)*x.r+e+ep*(abs(z)+x.L()*abs(dz)))*(1+ep)+tiny);
}
A inv(A x){
    assert(x.low()>0);
    R v=1/x.a,m=v*x.w();
    return uni(x,v,-v*v,m*m/x.low());
}
A operator/(A x,A y){return x*inv(y);}
A root(A x){
    assert(x.low()>0);
    R v=sqrt(x.a),z=sqrt(x.low());
    return uni(x,v,.5/v,x.w()*x.w()/(8*z*z*z));
}
A power(A x,int n){
    A r=1;
    while(n){if(n%2)r=r*x;x=x*x;n/=2;}
    return r;
}
const A pi(3.141592653589793,0,0,0,0,3e-16);
const A one=1;
struct Pair{A s,c;};
Pair trig(A x){
    R y=x.a;
    assert(abs(y)<150.);
    int k=(int)round(y/(pi.a*.5));
    R z=y-k*(pi.a*.5);assert(abs(z)<.8);
    R p=z,q=1,s=z,c=1;
    for(int i=2;i<=22;i+=2){
        p*=(-z*z)/(i*(i+1));
        q*=(-z*z)/(i*(i-1));
        s+=p;c+=q;
    }
    if(k%2){R a=c;c=-s;s=a;}
    if((k%4+4)%4>=2){c=-c;s=-s;}
    R e=5e-13*(1+x.w())+.5*x.w()*x.w();
    return {uni(x,s,c,e),uni(x,c,-s,e)};
}
A sn(A x){return trig(x).s;}
A cs(A x){return trig(x).c;}
using V=array<A,3>;
V operator*(A x,V y){return {x*y[0],x*y[1],x*y[2]};}
V operator+(V x,V y){return {x[0]+y[0],x[1]+y[1],x[2]+y[2]};}
A dot(V x,V y){return x[0]*y[0]+x[1]*y[1]+x[2]*y[2];}
V J(V x){return {-x[1],x[0],0};}
V turn(V x,Pair t){return {t.c*x[0]-t.s*x[1],t.c*x[1]+t.s*x[0],x[2]};}

const R v[]={1.6352470111022877,0.914222060971791,-0.2320870607474939,-0.15341138918710653,0.9878768741037031,1.0405746525377746,0.0279666884158205,5.212008817013445,2.855208641428336,0.19998150013571186,0.34487165696918964,-0.0806102210681115,-0.034286973109827784,0.04939262481508607,6,0.005236458234369279,-0.5585982496875705,-0.03414464955079331,0.027617311787509837,0.012};
const R centers[]={1.5309182463509257,1.4945212349839745,1.459682475483663,1.4263656669038334,1.3945582973792816,1.3642524247067147,1.335432644215506,1.3080691008958178,1.2821142226978515,1.2575022207155182,1.2341505903830636,1.211962973106107,1.1908328472814598,1.1706476254525866,1.1512928393685051,1.1326561906664674,1.1146313254311315};
const A e(v[13]),d(v[19]);
struct Basis{int k,o,j,p; R u;};
vector<Basis> coefficients[2];
constexpr int K=8;
struct Trial{
    A dr[2][K+1][2],dq[2][K+1][2];
    Trial(A q){
        for(int b=0;b<2;b++)for(Basis f:coefficients[b]){
            Pair z=trig(f.j*q-f.p*pi*.5);
            A &r=dr[b][f.k][f.o], &w=dq[b][f.k][f.o];
            r=r-f.u*f.k*pi*z.c;w=w-f.u*f.j*z.s;
        }
    }
    void grad(A r,A *fr,A *fq){
        fr[0]=0;fr[1]=.5;fq[0]=.5/pi;fq[1]=0;
        for(int k=0;k<=K;k++){
            auto z=trig(k*pi*r);
            for(int i=0;i<2;i++){
                fr[i]=fr[i]+dr[i][k][0]*z.s-dr[i][k][1]*z.c;
                fq[i]=fq[i]+dq[i][k][0]*z.c+dq[i][k][1]*z.s;
            }
        }
    }
};
struct Section{
    A k,tau,R0,Rq,eta,eq,f,fq;
    Section(A q,A h,A c){
        A z=4*q-v[7],u=z-v[8],z2=2*z+.2,u2=2*u-.2;
        A a=v[4]*(cs(z)+v[6]*cs(z2)),b=v[5]*(cs(u)+v[6]*cs(u2));
        A j=v[9]*cs(4*q-.7);
        k=(1-h)*a+h*b+j*sn(pi*h)+c;
        tau=v[0]*(cs(2*q-v[1])+v[2]*cs(6*q-3*A(v[1])+v[3]));
        R0=v[10]*(1+v[15]*cs(4*q-v[16]));
        Rq=-4*A(v[10])*v[15]*sn(4*q-v[16]);
        A ref=.43;
        eta=v[11]*((1-ref)*v[4]*(sn(z)*.25+v[6]*sn(z2)*.125)+ref*v[5]*(sn(u)*.25+v[6]*sn(u2)*.125)+v[9]*sn(pi*ref)*sn(4*q-.7)*.25)+v[17]*cs(z);
        eq=v[11]*((1-ref)*a+ref*b+sn(pi*ref)*j)-4*A(v[17])*sn(z);
        A amp=h+.2*sn(pi*h);
        f=v[12]*(1+.4*cs(4*q))*amp+v[18]*cs(z+.4)*h;
        fq=-4*A(v[12])*.4*sn(4*q)*amp-4*A(v[18])*sn(z+.4)*h;
    }
    V O(V u){
        return {-k*u[1],k*u[0]-tau*u[2],tau*u[1]};
    }
    void cell(int j,A t,V &w,V &g,A &r,A &rt,A &rq){
        A ff=A(.08)/(1+e),b=2*ff+pi*R0+d;
        A l[]={A(),ff,ff+d,ff+pi*R0,ff+pi*R0+d};
        A width[]={ff,d,pi*R0-d,d,ff};
        A W=width[j],Wq=(j==2?pi*Rq:A());
        r=(l[j]+W*t)/b;rt=W/b;
        rq=((j>=3?pi*Rq:A())+Wq*t-r*pi*Rq)/b;
        if(j==0||j==4){
            w={0,0,j==0?.08:-.08};g={};return;
        }
        A a,aq;
        if(j==2){
            a=pi*t+(.5-t)*d/R0;aq=(t-.5)*d*Rq/(R0*R0);
        }else{
            if(j==3)t=1-t;
            A theta=power(t,4)*(2.5-3*t+t*t)*d/R0;
            a=j==1?theta:pi-theta;
            aq=(j==1?-1:1)*theta*Rq/R0;
        }
        auto [s,c]=trig(a);
        A coeff=1+e*power(c,12);
        A D=W*coeff,Dq=Wq*coeff-W*e*12*power(c,11)*s*aq;
        A p=s*s*s,phi=p*f,phiq=3*s*s*c*aq*f+p*fq;
        V x={-s*eta,-s,c},xq={-s*eq-c*eta*aq,-c*aq,-s*aq};
        Pair rot=trig(phi);
        w=D*turn(x,rot);
        g=turn(D*xq+Dq*x,rot)+phiq*J(w);
    }
};

// Integrate on either side of a point with the same normalized local variable.
V primitive(V old,V x,A w,int sign){
    V p;
    for(int i=0;i<3;i++){
        A z=x[i].integ(1);
        if(!sign){p[i]=old[i]+w*z;continue;}
        A extra(0,0,0,0,0,abs(x[i].t)*.25);
        p[i]=old[i]+w*(A(.5,0,.5*sign)*z+extra);
    }
    return p;
}
struct Data{V w,g;A r,rt,rq,step;};
struct Sums{A t[3];};
int exponent,axis;
Sums panel(Section &s,Trial &fn,int N,A left,A right){
    vector<Data> cells;
    int ns[]={6,N/12,N,N/12,6};
    for(int j=0;j<5;j++){
        A step=one/ns[j];
        for(int i=0;i<ns[j];i++){
            Data v; v.step=step;
            s.cell(j,A(i+.5,0,.5)*step,v.w,v.g,v.r,v.rt,v.rq);
            cells.push_back(v);
        }
    }
    Sums sums;
    for(int sign:{1,-1}){
        V X={},Y={};
        if(sign<0)reverse(cells.begin(),cells.end());
        for(auto &m:cells){
            V F=primitive(X,m.w,m.step,sign);
            V D=primitive(Y,m.g,m.step,sign);
            X=primitive(X,m.w,m.step,0);
            Y=primitive(Y,m.g,m.step,0);
            V V0=sign*m.w,T=D+s.O(F);
            A fr[2],fq[2];fn.grad(m.r+(sign<0?1:0),fr,fq);
            A e0=dot(V0,V0);
            for(int b=0;b<2;b++){
                V W=T;W[0]=W[0]+1+(b?left:right);
                A f0=dot(V0,W),g0=dot(W,W);
                A den=root(e0*g0-f0*f0);
                A x=fr[b]*m.rt,y=fq[b]+fr[b]*m.rq;
                A z=(g0*x*x-2*f0*x*y+e0*y*y)/den;
                if(exponent>2){
                    A val=z/den;
                    if(b==axis){
                        z=den*power(val,exponent/2);
                    }else{
                        R base=pow(max(val.a,1.e-10),1./(2*(exponent-1)));
                        assert(base>0 && base<10);
                        A g=power(A(base),exponent-2);
                        A w=power(A(base),exponent);
                        z=den*(exponent*val/g+(exponent-2)*w)/(2*exponent-2);
                    }
                }
                sums.t[b]=sums.t[b]+m.step*z.integ(1);
                if(b==0)sums.t[2]=sums.t[2]+m.step*den.integ(1);
            }
        }
    }
    return sums;
}
int main(){
    static_assert(sizeof(R)==8 && numeric_limits<R>::is_iec559);
    assert(fegetround()==FE_TONEAREST);
    int i,H,Q,N;
    cin>>i>>H>>Q>>N>>exponent>>axis;
    for(int b=0;b<2;b++){
        int n;cin>>n;
        for(int j=0;j<n;j++){
            Basis v;long long a;cin>>v.k>>v.o>>v.j>>v.p>>a;
            assert(v.k>=0&&v.k<=K&&abs(a)<(1LL<<40)&&v.j<=16);
            v.u=ldexp(R(a),-30);
            coefficients[b].push_back(v);
        }
    }
    assert(cin);
    A h,c,L0,R0;
    h=A(i);c=A(centers[i*16],0,0,0,.0000200001);
    if(i){
        if(exponent==2){
            L0=A(9765)/100000;
            R0=A(9832)/100000;
        }else{
            L0=R0=A(.097985,0,0,0,.00033501);
        }
    }
    Sums all;
    for(int k=0;k<Q;k++){
        A q=A(k+.5,.5)*pi*.5/Q;
        Trial fn(q);Section s(q,h,c);
        Sums part=panel(s,fn,N,L0,R0);
        for(int j=0;j<3;j++)all.t[j]=all.t[j]+part.t[j].integ(0);
    }
    cout.precision(17);
    for(auto z:all.t){
        z=z*2*pi/Q;
        cout<<z.low()<<" "<<z.high()<<" "<<z.a<<" "<<z.h<<" "<<z.c<<" "<<z.r<<"\n";
    }
}
'''
import subprocess
from flint import arb,ctx
ctx.prec=100
src=Path('integrate.cpp')
src.write_text(cpp)
subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off','-march=x86-64','-o','integrate',str(src)],check=True)
def select(src,h,shift,axis,p,K,J):
    Q,M=src[0].shape[1],src[0].shape[0]
    A=metric(src,shift)[0]
    area=metric(src,shift,True)[2]
    names=list(freq(axis,K,J))
    phi=fields(names,np.arange(M)*2/M,np.arange(Q)*2*pi/Q,1-axis)
    n=len(names)+1
    U=phi.reshape(-1,2,n)
    V=(A@phi).reshape(-1,2,n)
    den=area.reshape(-1)
    def prod(x,y):return x.reshape(-1,n).T@y.reshape(-1,n)
    B=prod(U,V)
    a=np.r_[1.,-np.linalg.solve(B[1:,1:],B[1:,0])]
    def value(a):
        x=U@a;y=V@a
        z=dot(x,y)/den
        return 4*pi*np.mean(den*z**(.5*p))
    it=0
    for it in range(14 if p!=2 else 0):
        x=U@a;y=V@a;z=dot(x,y)/den
        assert z.min()>0
        w=z**(.5*p-1)
        H=prod(U,V*w[:,None,None])
        L=(y[:,None,:]@U)[:,0,:]
        B=H+(p-2)*L.T@(L*(w/(z*den))[:,None])
        d=np.r_[0.,-np.linalg.solve(B[1:,1:],(H@a)[1:])]
        if norm(d)<1.e-12:break
        v=value(a)
        for j in range(18):
            b=a+d*.5**j
            if value(b)<v:
                a=b;break
        else:break
    r=np.round(a*2**30)
    val=value(r/2**30)
    lines=[str(len(names))]
    for (k,o,j,d),c in zip(names,r[1:]):lines.append('%d %d %d %d %d'%(k,o,j,d,c))
    return '\n'.join(lines)+'\n',val,it

w=int(os.environ["HIGHER_POWER"])
i=w%2
p=[2,4,4,6,6,8,8][w//2]
axis=[0,0,1,0,1,0,1][w//2]
Q,M=96,144
x=jet(P,i,Q,M,24)
angle=.097973*i
F=metric(x,angle,True)
area=4*pi*F[2].mean()
tags=[];vals=[];its=[]
for b in (0,1):
    K=6
    st,val,it=select(x,i,angle,b,p if b==axis else p/(p-1),K,K)
    tags.append(st);vals.append(val);its.append(it)
row=dict(i=i,p=p,axis=axis,samples=vals,area=area,iterations=its)
print("RAW_POWER",json.dumps(row),flush=True)
rows=[]
for Q,N in ([(1152,1104),(1792,1776)] if p==2 else [(416,408),(784,756)]):
    raw=('%d 0 %d %d %d %d\n'%(i,Q,N,p,axis)+''.join(tags)).encode()
    ans=subprocess.run(['./integrate'],input=raw,stdout=subprocess.PIPE,check=True)
    data=[s.split() for s in ans.stdout.decode().splitlines()]
    assert len(data)==3 and np.isfinite(np.array(data,dtype=float)).all()
    b=dict(row,Q=Q,N=N,data=data)
    print("POWER",json.dumps(b),flush=True)
    rows.append(b)
    n=json.dumps(dict(entries=rows,coeff=tags)).encode()
    Path("powers.json").write_bytes(n)
print("DIGEST","powers.json",len(n),hashlib.sha256(n).hexdigest())
