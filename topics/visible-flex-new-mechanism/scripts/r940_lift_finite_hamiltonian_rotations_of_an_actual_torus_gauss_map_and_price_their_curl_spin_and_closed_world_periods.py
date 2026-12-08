"""Finite lifts of spherical Hamiltonians and smooth material-sheet controls."""
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import betainc
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist
from math import comb
import r940_make_one_exact_periodic_biquintic_torus_movie_and_price_its_entire_initial_diameter_two_terminal_witnesses_and_focal_obstructions as body


def grid(n,m):
    return np.stack(np.meshgrid(np.arange(n)/n,np.arange(m)/m,indexing='ij'),axis=-1).reshape(-1,2)


def bern(t,d):
    return np.stack([comb(d,i)*t**i*(1-t)**(d-i) for i in range(d+1)],axis=1)


def rational_six(P,x):
    n,m=P.shape[:2];x=(np.asarray(x)%1)*np.array([n,m])
    ij=np.floor(x).astype(int);y=x-ij
    H=P[ij[:,0],ij[:,1]].astype(float)/body.D
    result=[]
    for i,j in [(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)]:
        a,b=bern(y[:,0],5-i),bern(y[:,1],5-j)
        Q=np.diff(np.diff(H,n=i,axis=1),n=j,axis=2)
        u=[1,5*n,20*n*n][i];v=[1,5*m,20*m*m][j]
        result.append((u*v)*np.einsum('pa,pb,pabd->pd',a,b,Q,optimize=True))
    return np.stack(result,axis=1)


def geom(W):
    T=W[:,1:3];L=np.linalg.cholesky(T@T.swapaxes(1,2));z=np.linalg.inv(L)
    n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
    ii=np.einsum('pjd,pd->pj',W[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
    dn=-(np.linalg.solve(T@T.swapaxes(1,2),ii).swapaxes(1,2)@T)
    k=np.linalg.eigvalsh(z@ii@z.swapaxes(1,2))
    return n,dn,L,z,k


def rot(k,b,V):
    k=np.broadcast_to(k,(len(V),3));z=np.cross(k[:,None,:],V)
    return V+np.sin(b)[:,None,None]*z+2*np.sin(b/2)[:,None,None]**2*np.cross(k[:,None,:],z)


class Mode:
    def __init__(self,axis,order,center=None):
        self.axis=np.array(axis,dtype=float);self.axis/=np.linalg.norm(self.axis)
        self.order=int(order);self.center=None if center is None else np.asarray(center)
        if self.center is None:
            P=np.polynomial.legendre.Legendre.basis(self.order)/self.order**2
            self.polys=[P.deriv(i) for i in range(3)]
    def spatial_mask(self,x):
        if self.center is None:return np.ones(len(x)),np.zeros((len(x),2))
        dx=np.pi*(x-self.center);size=np.array([.47,.78])
        v=(np.sin(dx)**2/size**2).sum(1)
        dv=np.pi*np.sin(2*dx)/size**2
        u=np.clip((v-.20)/.80,0.,1.)
        mask=1-betainc(6,6,u)
        # Derivative of the same complete beta polynomial.
        d=-2772*u**5*(1-u)**5/.8
        return mask,d[:,None]*dv
    def values(self,n):
        z=n@self.axis
        if self.center is None:return z,*[p(z) for p in self.polys]
        c=.80
        y=np.maximum(0,(z-c)/(1-c))
        return z,y**6/20,6*y**5/(20*(1-c)),30*y**4/(20*(1-c)**2)
    def record(self):
        return dict(axis=self.axis.tolist(),order=self.order,center=(None if self.center is None else self.center.tolist()))


class Orbit:
    def __init__(self,W,shape,x):
        self.x=x;self.shape=shape;self.W=W
        self.T=W[:,1:3];n,dn,L,self.Z,self.k=geom(W)
        self.rho=np.linalg.det(L)
        self.ini=(self.T,n,dn,np.zeros((len(W),3)),np.zeros((len(W),2)))
        a,b=shape
        u,v=np.meshgrid(2*np.pi*np.fft.fftfreq(a)*a,2*np.pi*np.fft.fftfreq(b)*b,indexing='ij')
        self.freq=np.stack([u,v],axis=-1)
        self.den=u*u+v*v;self.den[0,0]=1
        marks=np.array([[36/96,8/32],[84/96,8/32]])
        self.mark_exp=np.exp(1j*np.einsum('ki,abi->kab',marks,self.freq))
        # Matrix of a real-linear map from a one-form at all grid sites to
        # the difference of its two zero-mean Poisson potential values.
        de=self.mark_exp[0]-self.mark_exp[1]
        self.weights=np.fft.fftn((-1j/self.den)[...,None]*self.freq*de[...,None],
            axes=(0,1)).real.reshape(-1,2)/len(W)
    def potential(self,A):
        F=np.fft.fftn((A-self.T).reshape(*self.shape,2,3),axes=(0,1),norm='forward')
        return -1j*np.einsum('abi,abid->abd',self.freq,F)/self.den[...,None]
    def mark(self,dA):return np.einsum('pi,pid->d',self.weights,dA)
    def linear(self,S,mode,mask):
        A,n,dn,C,spin=S;m,dm=mask
        z,f,fp,fpp=mode.values(n)
        k=mode.axis
        v=fp[:,None]*k+(f-z*fp)[:,None]*n
        om=m[:,None]*v
        dz=dn@k
        dom=dm[:,:,None]*v[:,None,:]+m[:,None,None]*(
            (fpp[:,None]*dz)[:,:,None]*(k[None,None,:]-z[:,None,None]*n[:,None,:])
            +(f-z*fp)[:,None,None]*dn)
        da=np.cross(om[:,None],A)
        dc=np.cross(om,C)+np.cross(dom[:,0],A[:,1])-np.cross(dom[:,1],A[:,0])
        return da,dc,f[:,None]*dm
    def kick(self,S,mode,mask,amplitude):
        A,n,dn,C,spin=S;m,dm=mask
        k=mode.axis
        z,f,fp,fpp=mode.values(n)
        u=amplitude*m*fp;b=amplitude*m*(f-z*fp)
        dz=dn@k
        du=amplitude*(dm*fp[:,None]+(m*fpp)[:,None]*dz)
        db=amplitude*(dm*(f-z*fp)[:,None]-(m*z*fpp)[:,None]*dz)
        body=du[:,:,None]*rot(n,-b,np.broadcast_to(k,(len(A),1,3)))+n[:,None,:]*db[:,:,None]
        body+=np.sin(b)[:,None,None]*dn-2*np.sin(b/2)[:,None,None]**2*np.cross(n[:,None,:],dn)
        def rotate(V):return rot(k,u,rot(n,b,V))
        return (rotate(A),rotate(n[:,None])[:,0],
            rotate(dn+np.cross(body,n[:,None,:])),
            rotate((C+np.cross(body[:,0],A[:,1])-np.cross(body[:,1],A[:,0]))[:,None])[:,0],
            spin+amplitude*f[:,None]*dm)
    def residual(self,S,goal,contact,weights):
        A,n,dn,C,spin=S
        return self.row(A-goal,C,spin,self.mark(A-self.T)-contact,weights,period=A.mean(0))
    def row(self,a,c,sp,contact,weights,period=None):
        N=len(a);shape,curl,mark,arm=weights
        return np.r_[(shape*self.Z@a).ravel()/np.sqrt(N),
            (curl*c/self.rho[:,None]).ravel()/np.sqrt(N),
            (arm*sp).ravel()/np.sqrt(N),mark*contact,
            .2*(a.mean(0) if period is None else period).ravel()]


def library(orb,T1):
    from scipy.spatial import cKDTree
    axes=list(np.eye(3))
    for j in range(10):
        z=(j+.5)/10;r=np.sqrt(1-z*z);a=j*np.pi*(3-np.sqrt(5))
        axes.append([r*np.cos(a),r*np.sin(a),z])
    modes=[Mode(k,i) for k in axes for i in (2,3,5)]
    # Locate separated material patches with actual negative curvature and
    # actual tangential change in the registered terminal reference.
    score=np.linalg.norm(orb.Z@(orb.T-T1),axis=(1,2))*np.minimum(.75,np.maximum(-np.prod(orb.k,axis=1),0))
    selected=[]
    for idx in np.argsort(-score):
        if score[idx]<=0:break
        if all(np.sum(np.sin(np.pi*(orb.x[idx]-orb.x[i]))**2)> .13 for i in selected):selected.append(idx)
        if len(selected)==14:break
    for idx in selected:
        n=orb.ini[1][idx];t=orb.T[idx,0]/np.linalg.norm(orb.T[idx,0])
        for axis in (n,n+.28*t,n-.28*t):modes.append(Mode(axis,6,orb.x[idx]))
    return modes
