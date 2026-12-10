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
    uqq=om(uq1,kk,t)+uqq+om(uq,kk,t)+om(u,dk,dt);urq+=om(ur,kk,t)
    n=np.cross(ur,uq1);area=norm(n,axis=-1);n/=np.maximum(area[...,None],1e-15)
    dot=lambda x,y:(x*y).sum(-1)
    aa=dot(ur,ur);bb=dot(ur,uq1);cc=dot(uq1,uq1);l=dot(n,urr);m=dot(n,urq);zz=dot(n,uqq)
    det=np.maximum(area**2,1e-18);u0=(aa*zz+cc*l-2*bb*m)/(2*det);K=(l*zz-m*m)/det
    cur=abs(u0)+np.sqrt(np.maximum(u0*u0-K,0));ij=np.unravel_index(cur.argmax(),cur.shape)
    X=P[None]+np.einsum('qij,rqi->rqj',H,u);nw=np.einsum('qij,rqi->rqj',H,n)
    return X,nw,area,cur,aa,bb,cc,c
P=np.array([1.6352470111022877,0.914222060971791,-0.2320870607474939,-0.15341138918710653,0.9878768741037031,1.0405746525377746,0.0279666884158205,5.212008817013445,2.855208641428336,0.19998150013571186,0.34487165696918964,-0.0806102210681115,-0.034286973109827784,0.04939262481508607,6,0.005236458234369279,-0.5585982496875705,-0.03414464955079331,0.027617311787509837,0.012])
from pathlib import Path
import os,hashlib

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
def cost(h,v,Q,M,K,J,fine,coeff=None):
    names=list(freq(1-v,K,J))
    X,N,A,C,E,F,G,c=jet(P,h,Q,M,fine)
    R=np.stack([G,-F,-F,E],-1).reshape((M,Q,2,2))/A[:,:,None,None]
    q=np.arange(Q)*2*pi/Q;r=np.arange(M)*2/M
    L=fields(names,r,q,v)
    if coeff is not None:
        V=L@np.r_[1.,coeff]
        return float(4*pi*np.sum(V*(R@V[...,None])[...,0])/(Q*M))
    B=L.reshape((-1,len(names)+1))
    mat=B.T@(R@L).reshape(B.shape)*(4*pi/(Q*M))
    ctrl=np.linalg.solve(mat[1:,1:],-mat[1:,0])
    return float(mat[0,0]),float(mat[0,0]+mat[0,1:]@ctrl),ctrl

word=int(os.environ['DUAL_FORM'])
K,J=[(1,1),(2,1),(2,2),(3,2),(3,3),(4,4),(6,5),(8,6)][word]
rows=[];polys=[]
for h in (0,1):
    for v in (0,1):
        raw,m,x=cost(h,v,96,128,K,J,18)
        ck=np.rint(x*2**26).astype(int)
        held=cost(h,v,180,256,K,J,32,ck.astype(float)/2**26)
        row=dict(endpoint=h,angular=v,K=K,J=J,original=raw,training=m,rounded=held)
        rows.append(row)
        print('PAIR',json.dumps(row),flush=True)
        polys.append(ck.tolist())
data=json.dumps(dict(rows=rows,dyadic=polys)).encode()
Path("trial.json").write_bytes(data)
print("DIGEST","trial.json",len(data),hashlib.sha256(data).hexdigest())
