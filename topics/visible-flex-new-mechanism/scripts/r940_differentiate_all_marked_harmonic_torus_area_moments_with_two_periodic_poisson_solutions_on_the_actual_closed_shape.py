"""Two primal periodic fields and two adjoints for all simultaneous Fourier
moments on a physical torus. Geometry enters through the true three-vector
tangents, with free moving shapes at each supplied phase."""
import numpy as np
import scipy.sparse.linalg as sla
from r940_price_the_intrinsic_periods_and_normalize_the_area_of_the_five_step_torus_before_relabeling_it import gradient,minusdiv,waves
def modes(k):
    return np.array([(i,j) for i in range(k+1) for j in range(-k,k+1) if i*i+j*j<=k*k and (i>0 or j>0)],int)
class Periods:
    def __init__(self,T):
        n,m=T.shape[:2];assert n%2==1 and m%2==1
        self.density=np.linalg.norm(np.cross(T[:,:,0],T[:,:,1]),axis=-1)
        self.inverse=np.linalg.inv(T@T.swapaxes(-1,-2))
        self.C=self.density[...,None,None]*self.inverse;self.shape=(n,m);self.T=T
        self.k,self.l=waves(n,m);k,l=np.meshgrid(self.k.imag,self.l.imag,indexing='ij')
        c=self.C.mean((0,1));self.pre=c[0,0]*k*k+2*c[0,1]*k*l+c[1,1]*l*l;self.pre[0,0]=1
        self.stats=[]
        pot=np.stack([self.solve(-minusdiv(self.C[:,:,:,i],self.k,self.l)) for i in range(2)],axis=-1)
        x=np.stack(np.meshgrid(np.arange(n)/n+1/8,np.arange(m)/m,indexing='ij'),axis=-1)
        self.U=x+pot;self.D=np.stack([gradient(pot[:,:,j],self.k,self.l) for j in range(2)],axis=-1)+np.eye(2)
        self.H=(self.D.swapaxes(-1,-2)@self.C@self.D).mean((0,1))
    def solve(self,rhs):
        n,m=self.shape;rhs=rhs-rhs.mean()
        def mv(a):
            a=a.reshape(n,m);g=gradient(a,self.k,self.l)
            return (minusdiv(np.einsum('...ij,...j->...i',self.C,g),self.k,self.l)+a.mean()).ravel()
        def pc(a):return np.fft.ifft2(np.fft.fft2(a.reshape(n,m))/self.pre).real.ravel()
        B=sla.LinearOperator((n*m,n*m),matvec=mv,dtype=float);PC=sla.LinearOperator(B.shape,matvec=pc,dtype=float)
        v,status=sla.cg(B,rhs.ravel(),M=PC,rtol=2e-11,atol=1e-12,maxiter=750)
        rel=np.linalg.norm(mv(v)-rhs.ravel())/max(1,np.linalg.norm(rhs))
        if rel>5e-9:raise ArithmeticError('insufficient periodic Poisson solve '+str([status,rel]))
        self.stats.append(float(rel))
        return v.reshape(n,m)
def mean0(a):return a-a.mean(axis=0)
def stress(periods,indices,orig_area,whiten,shifts=None,loads=True):
    t=len(periods);shifts=np.zeros((t,2)) if shifts is None else np.asarray(shifts)
    k=2*np.pi*indices;w=(1+np.sum(indices**2,axis=1))**(-1.25);w/=w.sum()
    m=[];e=[];a=[];images=[]
    for j,o in enumerate(periods):
        z=np.exp(1j*np.einsum('...i,ki->...k',o.U+shifts[j],k))
        images.append(z);m.append((z*o.density[:,:,None]).mean((0,1))/orig_area)
        e.append(whiten@o.H@whiten.T);a.append(o.density.mean()/orig_area)
    dm,de,da=[mean0(np.asarray(q)) for q in (m,e,a)]
    objective=np.mean(.5*(np.sum(abs(dm)**2*w,axis=1)+np.sum(de**2,axis=(1,2))+da*da))
    report=dict(J=float(objective),moment_max=float(np.max(abs(dm))),period_max=float(np.max(np.linalg.norm(de,axis=(1,2)))),
                area_relative_spread=float(max(a)-min(a)),periods=np.asarray(e).tolist(),areas=np.asarray(a).tolist())
    if not loads:return report,None,None
    out=[];translation=[]
    for j,(o,z) in enumerate(zip(periods,images)):
        rho,inv,C,D=o.density,o.inverse,o.C,o.D
        lam=w*np.conj(dm[j]);value=da[j]/orig_area+np.real(z@lam)/orig_area
        rhs=-np.einsum('...k,ki->...i',np.imag(z*lam),k)*rho[...,None]/orig_area
        translation.append(rhs.mean((0,1))/t)
        gq=np.stack([gradient(o.solve(rhs[:,:,i]),o.k,o.l) for i in range(2)],axis=-1)
        A=D@(whiten.T@de[j]@whiten)@D.swapaxes(-1,-2)
        B=gq@D.swapaxes(-1,-2);A-=(B+B.swapaxes(-1,-2))/2
        a=rho*value+np.einsum('...ij,...ij->...',A,C)
        S=.5*a[...,None,None]*inv-rho[...,None,None]*(inv@A@inv)
        out.append(2*S@o.T/(t*np.prod(rho.shape)))
    return report,np.asarray(out),np.asarray(translation)
