"""Harmonic coordinates, both physical boundary fluxes, and their spatial first variations on a marked annulus.

x is the original normalized radial coordinate and v is the original material angle.
World jets are ordered X, Xs, Xv, Xss, Xsv, Xvv with s=L*x.
"""
import numpy as np
from scipy.interpolate import BSpline, CubicSpline
from scipy.linalg import cho_factor, cho_solve

def dot(a,b):
    return np.sum(a*b,axis=-1)

class Radial:
    """A single C2 positive finite reference coordinate and its monotone inverse."""
    def __init__(self,p,L):
        nodes=np.linspace(0.,1.,513)
        x,w=np.polynomial.legendre.leggauss(10)
        mid=(nodes[1:]+nodes[:-1])/2
        half=np.diff(nodes)/2
        inc=half*((L/p(mid[:,None]+half[:,None]*x))@w)
        if np.min(inc)<=0:raise ValueError('nonpositive reference density')
        self.T=float(inc.sum())
        y=np.r_[0.,np.cumsum(inc)/self.T];y[-1]=1.
        self.map=CubicSpline(nodes,y,bc_type=((1,L/float(p(0.))/self.T),(1,L/float(p(1.))/self.T)))
        self.p=p
        b=self.map.c
        left=b[2];h=np.diff(nodes)
        v=np.clip(-b[1]/np.where(b[0]!=0.,3*b[0],1.),0,h)
        self.minimum=float(np.min(np.minimum.reduce([left,left+2*b[1]*h+3*b[0]*h*h,left+2*b[1]*v+3*b[0]*v*v])))
        if self.minimum<=0:raise ValueError('the finite reference chart folds')
    def inverse(self,f):
        f=np.asarray(f);lo=np.zeros_like(f);hi=np.ones_like(f)
        for _ in range(48):
            m=(lo+hi)/2;take=self.map(m)<f
            lo=np.where(take,m,lo);hi=np.where(take,hi,m)
        return np.where(f<=0,0.,np.where(f>=1,1.,(lo+hi)/2))

class Basis:
    def __init__(self,x,v,breaks,modes):
        self.x=np.asarray(x);self.v=np.asarray(v)
        if np.any(np.diff(x)<=0) or x[0]!=0 or x[-1]!=1:raise ValueError('radial quadrature must span both rims')
        if len(v)<=2*modes or np.max(abs(np.diff(np.r_[v,v[0]+2*np.pi])-2*np.pi/len(v)))>1e-9:raise ValueError('expected a full regular angular layout')
        self.kn=np.r_[np.zeros(4),breaks,np.ones(4)]
        self.nr=len(self.kn)-4;self.na=1+2*modes
        self.spline=BSpline(self.kn,np.eye(self.nr),3)
        k=np.arange(1,modes+1,dtype=float)[None,:];kv=np.asarray(v)[:,None]*k
        cos=np.cos(kv);sin=np.sin(kv);one=np.ones((len(v),1));zero=one*0
        angle=[np.c_[one,cos,sin],np.c_[zero,-k*sin,k*cos],np.c_[zero,-k*k*cos,-k*k*sin]]
        self.mats=[]
        for dx,du in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            M=np.einsum('ri,uj->ruij',self.spline(x,dx),angle[du],optimize=True)
            self.mats.append(np.ascontiguousarray(M.reshape(len(x)*len(v),-1)))
        self.k=np.r_[0.,k[0],k[0]]
        self.n=len(x)*len(v);self.shape=(len(x),len(v))
        wx=np.diff(x);wx=np.r_[wx[0]/2,(wx[:-1]+wx[1:])/2,wx[-1]/2]
        self.weights=np.repeat(wx*2*np.pi/len(v),len(v))
    def active(self,locked):
        ids=np.arange(self.nr*self.na).reshape(self.nr,self.na)
        if locked:
            # The four omitted cubic end controls leave an open collar at either end.
            one=ids[4:-4].ravel()
            return [one,one]
        return [ids[1:-1].ravel(),ids.ravel()[1:]]
    def usage(self,c):
        row=c.reshape(self.nr,self.na)
        ds=np.diff(row,axis=0)*3/(self.kn[4:-1]-self.kn[1:-4])[:,None]
        return np.max(np.sum(abs(ds),axis=1)),np.max(np.sum(abs(row)*self.k,axis=1))

def geometry(W,L):
    P=np.stack((W[1]*L,W[2]),axis=-2).reshape(-1,2,3)
    I=P@np.swapaxes(P,1,2)
    d=np.linalg.det(I)
    if np.min(d)<=0:raise ArithmeticError('nonpositive material area')
    inv=np.linalg.inv(I)
    return P,I,inv,np.sqrt(d)[:,None,None]*inv

def tensor_variation(P,Iinv,A,dP):
    t=dP@np.swapaxes(P,1,2)
    dI=t+np.swapaxes(t,1,2)
    dA=.5*np.einsum('nij,nji->n',Iinv,dI)[:,None,None]*A-A@dI@Iinv
    return dI,dA

def coordinates(basis,radial,coeff):
    nx,nu=basis.shape
    x=np.repeat(basis.x,nu);u=np.tile(basis.v,nx)
    f=np.stack((radial.map(x),radial.map(x,1),0*x,radial.map(x,2),0*x,0*x))
    a=np.stack((u,0*x,np.ones_like(x),0*x,0*x,0*x))
    return np.stack((f,a),axis=2)+np.stack([M@coeff for M in basis.mats])

def energy(A,w,grad):
    return float(np.sum(w*np.einsum('ni,nij,nj->n',grad,A,grad)))

class Harmonic:
    def __init__(self,W,L,basis,radial,locked=False):
        self.b=basis;self.radial=radial;self.info=geometry(W,L)
        A=self.info[3];w=basis.weights;X,Y=basis.mats[1:3]
        K=X.T@((w*A[:,0,0])[:,None]*X+(w*A[:,0,1])[:,None]*Y)
        K+=Y.T@((w*A[:,1,0])[:,None]*X+(w*A[:,1,1])[:,None]*Y)
        self.coeff=np.zeros((X.shape[1],2))
        base=coordinates(basis,radial,self.coeff)
        self.fac=[];self.idx=basis.active(locked)
        for j,ids in enumerate(self.idx):
            mat=K[np.ix_(ids,ids)]
            self.fac.append(cho_factor(.5*(mat+mat.T),lower=True))
            grad=base[1:3,:,j].T
            rhs=self.load(A,grad)
            self.coeff[ids,j]=cho_solve(self.fac[j],-rhs[ids])
        coords=coordinates(basis,radial,self.coeff)
        self.grad=np.swapaxes(coords[1:3],0,1)
        self.cap=energy(A,w,self.grad[:,:,0]);self.T=2*np.pi/self.cap
        self.dual=energy(A,w,self.grad[:,:,1])/(2*np.pi)
    def load(self,A,grad):
        q=(A@grad[:,:,None])[:,:,0]*self.b.weights[:,None]
        return self.b.mats[1].T@q[:,0]+self.b.mats[2].T@q[:,1]
    def response(self,dA):
        dc=self.coeff*0
        for j,ids in enumerate(self.idx):
            rhs=self.load(dA,self.grad[:,:,j])
            dc[ids,j]=cho_solve(self.fac[j],-rhs[ids])
        dT=-self.T/self.cap*energy(dA,self.b.weights,self.grad[:,:,0])
        return dc,dT
    def safe_scale(self):
        dx,du=self.b.usage(self.coeff[:,0]);ax,au=self.b.usage(self.coeff[:,1])
        m=self.radial.minimum
        spectral=np.linalg.norm([[dx/m,du],[ax/m,au]],2)
        # Use normalized input (F_ref(x),v). Both derivative rows are bounded globally.
        return min(1.,.88/max(spectral,1e-15)),float(spectral)
    def record(self,W,L,basis,scale=1.):
        return measure(W,L,basis,self.radial,self.coeff*scale,self.T,self.dual)

def measure(W,L,basis,radial,coeff,T,dual):
    P,I,inv,A=geometry(W,L)
    val=coordinates(basis,radial,coeff);g=np.swapaxes(val[1:3],0,1)
    current=(A@g[:,:,0,None])[:,:,0]
    w=basis.weights
    J=np.transpose(g,(0,2,1)).copy();J[:,0]*=T
    det=np.linalg.det(J);positive=det>0
    rims=np.array([np.arange(len(basis.v)),np.arange(basis.n-len(basis.v),basis.n)])
    normals=T*current[rims,0]
    phase=val[0,rims,1]-basis.v
    err=np.column_stack((g[:,0,1]+T*current[:,1],g[:,1,1]-T*current[:,0]))
    Ef=energy(A,w,g[:,:,0]);Eu=energy(A,w,g[:,:,1])
    report=dict(modulus_from_capacity=T,modulus_from_angle=dual,evaluated_primal_energy=Ef,
        evaluated_dual_energy=Eu,energy_gap=Eu+T*T*Ef-4*np.pi*T,
        flux_density_minmax=[[float(v.min()),float(v.max())] for v in normals],
        phase_trace_oscillation=np.ptp(phase,axis=1).tolist(),phase_trace_mean=phase.mean(axis=1).tolist(),
        angular_boundary_derivative_minmax=[[float(v.min()),float(v.max())] for v in g[rims,1,1]],
        hodge_residual_rms=float(np.sqrt(np.sum(w*dot(err,err))/w.sum())),
        minimum_jacobian=float(det.min()),reversed_samples=int((~positive).sum()))
    if np.min(abs(det))<1e-14:return report,val
    Ji=np.linalg.inv(J)
    G=np.swapaxes(Ji,1,2)@I@Ji;ev=np.linalg.eigvalsh(G)
    report['conformal_log_stretch_ratio']=float(np.max(.5*np.log(ev[:,1]/np.maximum(ev[:,0],1e-300))))
    # Compare the SAME radial law in its own conformal variable, including modulus.
    # Old normalized position is radial.inverse(f), so the correct first factor is
    # L^2/(T F_ref')^2, independently of spline integration errors.
    s=radial.inverse(val[0,:,0]); p=radial.p(s)
    scale=np.stack((T*radial.map(s,1)/L,1/p),axis=1)
    H=G*scale[:,:,None]*scale[:,None,:]
    eig=np.linalg.eigvalsh(H)
    report['fixed_metric_error']=float(np.max(abs(eig-1)))
    report['maximum_absolute_log_stretch']=float(np.max(abs(.5*np.log(np.maximum(eig,1e-300)))))
    return report,val
