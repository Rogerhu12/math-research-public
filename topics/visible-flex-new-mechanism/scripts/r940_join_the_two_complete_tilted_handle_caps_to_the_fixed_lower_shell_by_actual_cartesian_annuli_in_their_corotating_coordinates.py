"""Cartesian C2 annuli with complete hard collars, evaluated in the rigidly corotated frame."""
import math
import numpy as np
from scipy.interpolate import BSpline,BPoly
from scipy.spatial import cKDTree
from scipy.spatial.distance import cdist


def harmonics(v,m,order):
    r=[np.ones_like(v) if order==0 else np.zeros_like(v)]
    for n in range(1,m+1):
        r.extend([n**order*np.cos(n*v+order*np.pi/2),n**order*np.sin(n*v+order*np.pi/2)])
    return np.stack(r,axis=-1)


def profiles(x,low,high,d0,d1):
    # Exact open native lines, and the unique quintic matching their two-jets.
    h=.035
    a=low+h*d0;b=high-h*d1;z0=0*low;z1=0*high
    Q=BPoly.from_derivatives([h,1-h],[[a,d0,z0],[b,d1,z1]])
    out=[]
    for i in range(3):
        result=Q(x,nu=i)
        if i==0:L=low[None]+x[:,None,None]*d0;R=high[None]+(x[:,None,None]-1)*d1
        elif i==1:L=d0;R=d1
        else:L=z0;R=z1
        result=np.where((x<h)[:,None,None],L,np.where((x>1-h)[:,None,None],R,result))
        out.append(result)
    return out


class Model:
    def __init__(self,data,length,m=3,interior=7):
        self.params=np.asarray(data['params'])
        b,H,l,dx,rt,rn,ro,tilt=self.params
        a=data['inner_profile'][1,0];self.a=float(a);self.length=float(length);self.m=m
        Q=np.array([[np.cos(tilt),0,np.sin(tilt)],[0,1,0],[-np.sin(tilt),0,np.cos(tilt)]])
        z=np.eye(3);src=np.zeros((2*m+1,3));dst=src.copy();d0=src.copy();d1=src.copy()
        src[0]=[dx,0,H];src[1]=a*Q[:,0];src[2]=a*Q[:,1];dst[1:3]=b*z[:2]
        if rt>0:d0[1:3]=length*Q[:,:2].T
        else:d0[0]=-length*Q[:,2]
        d1[1:3]=length*z[:2];self.ends=(src,dst,d0,d1)
        k=np.r_[[0.]*6,np.linspace(0,1,interior+2)[1:-1],[1.]*6]
        self.K=k;nb=len(k)-6
        self.B=BSpline(k,np.eye(nb)[:,3:-3],5,extrapolate=False)
        self.shape=(nb-6,2*m+1,3);self.size=int(np.prod(self.shape))
        self.hardx=np.asarray(data['inner_x'])[::3,::2].reshape(-1,3)
        self.hardn=np.asarray(data['inner_n'])[::3,::2].reshape(-1,3)
        R,Z,NR,NZ=np.asarray(data['outer_profile'])[:,::3]
        angles=2*np.pi*np.arange(64)/64;co=np.cos(angles);si=np.sin(angles)
        outer=np.stack(np.broadcast_arrays(R[:,None]*co,R[:,None]*si,Z[:,None]),axis=-1)
        norms=np.stack(np.broadcast_arrays(NR[:,None]*co,NR[:,None]*si,NZ[:,None]),axis=-1)
        self.hardx=np.vstack((self.hardx,outer.reshape(-1,3)))
        self.hardn=np.vstack((self.hardn,norms.reshape(-1,3)))

    def radial(self,x):
        h=.035;y=np.clip((x-h)/(1-2*h),0,1);out=[]
        for i in range(3):
            b=self.B(y,nu=i)/(1-2*h)**i
            out.append(np.where(((x>h)&(x<1-h))[:,None],b,0.))
        return out

    def seed(self,v):
        # Three independently specifiable broad stations, not a material phase correction.
        # Each requested radius or center change is measured in world units.
        a,x,y,z,stretch,tilt,bend,skew=v
        part=np.zeros(self.shape)
        fs=np.linspace(0,1,self.shape[0]+2)[1:-1]
        for k,t in enumerate(fs):
            gate=np.sin(np.pi*t)
            part[k,0]=gate*np.array([x+bend*(2*t-1),y+.22*skew*np.sin(2*np.pi*t),z])
            part[k,1]=gate*np.array([a+stretch,skew,tilt])
            part[k,2]=gate*np.array([.22*skew,a-stretch,.14*y])
            if self.m>=2:
                part[k,3]=gate*np.array([.08*stretch,.18*y,.13*bend])
                part[k,4]=gate*np.array([.1*y,.1*skew,.13*stretch])
        return part.reshape(-1,3)


class Layout:
    def __init__(self,model,x,v):
        self.model=model;self.x=x;self.v=v
        self.xx=np.repeat(x,len(v));self.vv=np.tile(v,len(x));self.count=len(self.xx)
        radial=model.radial(x);fixed=profiles(x,*model.ends)
        az=[harmonics(v,model.m,i) for i in range(3)]
        self.cols=[];self.offset=[]
        for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
            B=(radial[i][:,None,:,None]*az[j][None,:,None,:]).reshape(self.count,-1)
            self.cols.append(B);self.offset.append(np.einsum('xmc,ym->xyc',fixed[i],az[j]).reshape(-1,3))
        self.units=(np.full(self.count,model.length),(1-self.xx)*model.a+self.xx*model.params[0])

    def world(self,c):
        return [o+m@c for o,m in zip(self.offset,self.cols)]

    def read(self,c):
        jets=self.world(c);X,P,U,V,M,W=jets
        G=np.stack((np.sum(P*P,axis=1),np.sum(P*U,axis=1),np.sum(U*U,axis=1)),axis=1)
        C=np.cross(P,U);ar=np.linalg.norm(C,axis=1);N=C/np.maximum(1e-13,ar)[:,None]
        II=np.stack([np.sum(N*q,axis=1) for q in (V,M,W)],axis=1)
        g=G[:,[0,1,1,2]].reshape(-1,2,2);h=II[:,[0,1,1,2]].reshape(-1,2,2)
        if np.min(np.linalg.eigvalsh(g))<1e-12:return None
        wh=np.linalg.inv(np.linalg.cholesky(g));k,ev=np.linalg.eigh(wh@h@wh.transpose(0,2,1))
        return dict(X=X,P=P,U=U,jet=jets,G=g,K=k,N=N,area=ar,ray=wh.transpose(0,2,1)@ev,
                    lapse=ar/np.linalg.norm(U,axis=1))

    def shape_row(self,st,rows,indices):
        P,U=st['P'][rows],st['U'][rows]
        N=st['N'][rows];k=st['K'][rows,indices];v=st['ray'][rows,:,indices]
        V,M,W=[h[rows] for h in st['jet'][3:]]
        a,b=v.T;ray=P*a[:,None]+U*b[:,None]
        acc=V*(a*a)[:,None]+2*M*(a*b)[:,None]+W*(b*b)[:,None]
        H=np.stack((np.sum(P*acc,axis=1),np.sum(U*acc,axis=1)),axis=1)
        g=np.linalg.solve(st['G'][rows],H[:,:,None])[:,:,0]
        one,two=self.cols[1][rows],self.cols[2][rows]
        bs=[m[rows] for m in self.cols[3:]]
        normal=(bs[0]*(a*a)[:,None]+2*bs[1]*(a*b)[:,None]+bs[2]*(b*b)[:,None]
                -one*g[:,0,None]-two*g[:,1,None])
        tangent=one*a[:,None]+two*b[:,None]
        return (normal[:,:,None]*N[:,None,:]-2*k[:,None,None]*tangent[:,:,None]*ray[:,None,:]).reshape(len(rows),-1)

    def normal_row(self,st,i,D):
        n=st['N'][i];T=np.stack((st['P'][i],st['U'][i]),axis=1)
        c=np.linalg.solve(st['G'][i],T.T@D)
        return -(c[0]*self.cols[1][i]+c[1]*self.cols[2][i])[:,None]*n


def contacts(layout,st,r,needed=0):
    model=layout.model;n=len(st['X']);cloud=np.vstack((st['X'],model.hardx));N=np.vstack((st['N'],model.hardn))
    tree=cKDTree(cloud);worst=[];constraints=[]
    for sign in (-1,1):
        center=cloud+sign*r*N
        dist,j=tree.query(center);loss=r-dist
        worst.append(float(loss.max()))
        if needed:
            for i in np.argsort(loss)[::-1][:needed]:
                j0=j[i]
                if loss[i]<2e-4 or (i>=n and j0>=n):continue
                w=(cloud[j0]-center[i])/max(dist[i],1e-11);row=np.zeros_like(layout.cols[0][0][:,None]*w)
                # derivative of r-|Xj-Xi-sign*r*Ni|.
                if j0<n:row-=layout.cols[0][j0,:,None]*w
                if i<n:
                    row+=layout.cols[0][i,:,None]*w+sign*r*layout.normal_row(st,i,w)
                constraints.append((float(loss[i]),row.ravel()))
    return worst,constraints


def diameter(layout,st):
    m=layout.model;x=st['X'];cloud=np.vstack((x,m.hardx))
    # The complete hard-hard maximum is common to all stored frames.
    d=cdist(x,cloud);i,j=np.unravel_index(d.argmax(),d.shape);value=d[i,j]
    w=(x[i]-cloud[j])/max(value,1e-10)
    g=layout.cols[0][i]-(layout.cols[0][j] if j<len(x) else 0)
    return float(value),(g[:,None]*w).ravel(),[int(i),int(j)]


def relative(st,ref):
    Q=np.linalg.inv(np.linalg.cholesky(ref['G']))
    g=Q@st['G']@Q.transpose(0,2,1);v,U=np.linalg.eigh(g)
    return v,Q.transpose(0,2,1)@U


def ray_row(layout,st,i,v):
    p=st['P'][i]*v[:,0,None]+st['U'][i]*v[:,1,None]
    b=layout.cols[1][i]*v[:,0,None]+layout.cols[2][i]*v[:,1,None]
    return (2*b[:,:,None]*p[:,None,:]).reshape(len(i),-1)
