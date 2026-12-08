"""Metric-preserving changes of frame reduce curl and periods before XYZ integration."""
import numpy as np
from scipy.sparse.linalg import LinearOperator, lsmr
from scipy.spatial.transform import Rotation
import r940_project_a_periodic_torus_coframe_to_three_single_valued_coordinates_with_two_periods_and_true_second_jets as cf


class Complement:
    def __init__(self,n,m):
        if n%2==0 or m%2==0:raise ValueError("Use odd material FFT grids")
        self.n,self.m=n,m
        a,b=np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(m)*m,indexing="ij")
        k=np.stack((a,b),axis=-1);den=np.sum(k*k,axis=-1)
        den[0,0]=1.
        self.symbol=np.eye(2)-k[..., :,None]*k[..., None,:]/den[...,None,None]
    def __call__(self,a):
        x=a.reshape(self.n,self.m,2,3)
        z=np.fft.fftn(x,axes=(0,1),norm="forward")
        return np.fft.ifftn(self.symbol@z,axes=(0,1),norm="forward").real.reshape(-1,2,3)


class RotationStep:
    def __init__(self,A,T,L,phi,projector,reg):
        self.A,self.T=A,T
        self.z=np.linalg.inv(L)/np.sqrt(len(T))
        self.phi=phi
        self.size=phi.shape[1]*3
        self.q=projector
        self.reg=reg
    def field(self,p):return self.phi@p.reshape(-1,3)
    def matvec(self,p):
        a=self.field(p)
        d=np.cross(a[:,None,:],self.A)
        return np.r_[(self.z@self.q(d)).ravel(),self.reg*p]
    def rmatvec(self,v):
        l=self.A.size
        g=self.q(self.z.swapaxes(1,2)@v[:l].reshape(self.A.shape))
        k=(self.phi.T@np.cross(self.A,g).sum(axis=1)).ravel()
        return k+self.reg*v[l:]
    def merit(self,aa):
        x=self.z@self.q(aa-self.T)
        return float(np.sum(x*x))
    def retract(self,p,alpha):
        matrix=Rotation.from_rotvec(alpha*self.field(p)).as_matrix()
        return self.A@matrix.swapaxes(-1,-2)
    def step(self,debug):
        raw=self.z@self.q(self.A-self.T)
        A=LinearOperator((self.A.size+self.size,self.size),matvec=self.matvec,
                         rmatvec=self.rmatvec,dtype=float)
        b=-np.r_[raw.ravel(),np.zeros(self.size)]
        info=lsmr(A,b,atol=2e-7,btol=2e-7,maxiter=85)
        p=info[0];initial=float(np.sum(raw*raw));best=initial;bestA=self.A
        alpha=0.
        for a in [1.,.5,.25,.125,.0625]:
            q=self.retract(p,a);m=self.merit(q)
            if m<best:alpha,best,bestA=a,m,q
        record=dict(before=initial,after=best,step=alpha,iterations=int(info[2]),
                    predicted_derivative=float(-2*b@A.matvec(p)),
                    max_angle=float(alpha*np.linalg.norm(self.field(p),axis=1).max()))
        if debug:
            rng=np.random.default_rng(487112)
            x=rng.standard_normal(self.size);v=rng.standard_normal(A.shape[0])
            record['adjoint_error']=float(abs(v@A.matvec(x)-x@A.rmatvec(v)))
            h=2e-5
            num=(self.merit(self.retract(p,h))-self.merit(self.retract(p,-h)))/(2*h)
            record['rotation_fd_error']=float(abs(num-record['predicted_derivative']))
        return bestA,alpha*p,record


def invariant_rows(T,dphi,periods):
    n,m=T.shape[:2]
    p=periods(T);H=p.H;rho=p.density
    root=np.sqrt(np.linalg.det(H));g0=H[0,0]/root;g1=H[0,1]/root
    a=np.zeros((2,2));a[0,0]=1/H[0,0]
    inv=np.linalg.inv(H)
    terms=[a-inv/2,np.array([[0.,.5],[.5,0.]])/root-g1*inv/2,None]
    rows=[]
    for B in terms:
        if B is None:load=(p.C@T)/rho.mean()
        else:
            K=p.D@B@p.D.swapaxes(-1,-2)
            tr=np.sum(K*p.C,axis=(-1,-2))
            load=(tr[...,None,None]*p.inverse-2*rho[...,None,None]*(p.inverse@K@p.inverse))@T
        rows.append(np.einsum('pib,pid->bd',dphi,load.reshape(-1,2,3))/len(dphi))
    return np.array([np.log(g0),g1,np.log(rho.mean())]),rows
