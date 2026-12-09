"""Horizontal registration of a smooth northern Gauss support on a C2 material disk."""
import numpy as np

E=np.array([0.,1.,0.])
HORIZONTAL=np.array([0,2])

def norm(x):
    return np.linalg.norm(x,axis=-1)

def to_cartesian(F,p):
    r=norm(p);angle=np.arctan2(p[:,1],p[:,0]);c=np.cos(angle);sn=np.sin(angle)
    e=np.c_[c,sn];b=np.c_[-sn,c];R=np.stack((e,b),axis=2)
    V=F.field(F.S*(1-r),angle);A=-F.S*V[:,1];D=V[:,2];rr=F.S**2*V[:,3];rt=-F.S*V[:,4];tt=V[:,5]
    div=np.where(r>0,r,1.);grad=R@np.stack((A,D/div[:,None]),axis=1)
    h01=(rt-D/div[:,None])/div[:,None];h11=(tt/div[:,None]+A)/div[:,None]
    hessian=np.stack((np.stack((rr,h01),axis=1),np.stack((h01,h11),axis=1)),axis=1)
    hessian=np.einsum("nij,njkc,nlk->nilc",R,hessian,R)
    zeros=np.flatnonzero(r==0)
    if len(zeros):
        z=F.field(np.full(3,F.S),np.array([0.,np.pi/2,np.pi/4]));g=-F.S*z[:2,1];pure=F.S**2*z[:,3];mix=pure[2]-.5*(pure[0]+pure[1])
        grad[zeros]=g;hessian[zeros]=np.array([[pure[0],mix],[mix,pure[1]]])
    return V[:,0],grad,hessian

def normal_shape(F,p):
    X,P,W=to_cartesian(F,p);G=P@P.swapaxes(1,2);N=-np.cross(P[:,0],P[:,1]);N/=norm(N)[:,None]
    II=np.einsum("nijk,nk->nij",W,N);T=np.linalg.solve(G,P);S=T.swapaxes(1,2)@II@T
    return X,P,W,N,S

class Supports:
    def __init__(self,axes,cuts):
        self.axes=np.asarray(axes,dtype=float);self.cuts=np.asarray(cuts,dtype=float)
        if np.max(abs(norm(self.axes)-1))>1e-9:raise ValueError("support centers must be unit vectors")
        # The minimum vertical normal height on each support cap is attained on its spherical boundary.
        self.south=self.axes[:,1]*self.cuts-np.sqrt(np.maximum(0.,1-self.axes[:,1]**2))*np.sqrt(1-self.cuts**2)
        if min(self.south)<=.075 or min(self.cuts)<=0 or max(self.cuts)>=1:raise ValueError("support meets the horizontal chart boundary")
    def jets(self,N,w):
        p=np.maximum(0.,(N@self.axes.T-self.cuts)/(1-self.cuts));v=p**5;g=5*p**4/(1-self.cuts);h=20*p**3/(1-self.cuts)**2
        d=(g*w)@self.axes;dd=np.einsum("nm,mi,mj->nij",h*w,self.axes,self.axes);val=v@w;bias=val-(d*N).sum(1)
        proj=np.eye(3)-N[:,:,None]*N[:,None,:];return d+bias[:,None]*N,proj@dd@proj+bias[:,None,None]*proj
    def first_height(self,N):
        p=np.maximum(0.,(N@self.axes.T-self.cuts)/(1-self.cuts));f=p**5
        return f/np.where(N[:,1]>.05,N[:,1],1.)[:,None]

class Horizontal:
    def __init__(self,F,support,z):
        self.original=F;self.S=F.S;self.support=support;self.z=np.asarray(z);self.w=F.w;self.x=F.x;self.C=self;self.s=F.s;self.max_inverse=0.;self.min_registry=1.
    def fields(self,s,u,*args):
        return np.zeros((len(s),6,3,1))
    def cartesian(self,p):
        X,P,W,N,oldS=normal_shape(self.original,p);height=self.support.first_height(N)@abs(self.z);idx=np.flatnonzero(height>0)
        if not len(idx):return X,P,W
        target=X[idx][:,HORIZONTAL];q=p[idx].copy();n=N[idx];overall=0.
        for t in (.25,.5,.75,1.):
            for count in range(13):
                V,T,hw,n,S=normal_shape(self.original,q);U,B=self.support.jets(n,t*self.z);Y=V+U;L=np.eye(3)-B@S
                J=T@L.swapaxes(1,2);diff=Y[:,HORIZONTAL]-target;err=norm(diff);overall=float(err.max());sel=err>3.e-12
                if not np.any(sel):break
                step=np.linalg.solve(J[sel][:,:,HORIZONTAL].swapaxes(1,2),diff[sel,:,None])[:,:,0]
                q[sel]-=step*np.minimum(1.,.035/(norm(step)+1e-30))[:,None]
                if np.any(norm(q)>1+1e-10):raise ArithmeticError("support continuation escaped its registered disk")
            if overall>3.e-10:raise ArithmeticError(("unresolved horizontal inverse",t,overall))
        self.max_inverse=max(self.max_inverse,overall)
        qmin=float(np.linalg.svd(L,compute_uv=False)[:,-1].min());self.min_registry=min(self.min_registry,qmin)
        if qmin<.18 or min(n[:,1])<.065:raise ArithmeticError(("degenerate support or projection",qmin,float(min(n[:,1]))))
        Snew=np.linalg.solve(L.swapaxes(1,2),S.swapaxes(1,2)).swapaxes(1,2)
        # Coordinate values in the horizontal plane are held exactly; the Newton residual is recorded separately.
        X[idx,1]=Y[:,1];ny=n[:,1];P[idx,:,1]-=np.einsum("nik,nk->ni",P[idx],n)/ny[:,None]
        II=P[idx]@Snew@P[idx].swapaxes(1,2);W[idx,:,:,1]+=(II-np.einsum("nijk,nk->nij",W[idx],n))/ny[:,None,None]
        return X,P,W
    def field(self,s,u):
        result=[]
        for i in np.array_split(np.arange(len(s)),max(1,(len(s)+179)//180)):
            r=1-s[i]/self.S;e=np.c_[np.cos(u[i]),np.sin(u[i])];b=np.c_[-e[:,1],e[:,0]]
            X,P,H=self.cartesian(r[:,None]*e);vr=-e/self.S;vt=r[:,None]*b
            base=lambda f:np.einsum("ni,nij->nj",f,P)
            second=lambda a,d:np.einsum("ni,nijk,nj->nk",a,H,d,optimize=True)
            result.append(np.stack((X,base(vr),base(vt),second(vr,vr),second(vr,vt)-base(b)/self.S,second(vt,vt)-base(r[:,None]*e)),axis=1))
        return np.concatenate(result)
