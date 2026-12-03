"""Read both entire Cauchy rings in their true quarter-chord coordinate.

At the negative inlet, positions are the nontruncated smooth centered waist
plus its returned Fourier displacement. The opposite physical ring is the
complete shifted single-spindle ruling return. The caller supplies the whole
selected NPZ states; two axial samples alone cannot construct these traces.
The mixed t derivatives below are at fixed chord coordinate q, not fixed
azimuth. The Hermite input for the subsequent middle therefore carries both
the complete angular shape and its two radial derivatives.
"""

from math import factorial
import numpy as np
from numpy.polynomial.legendre import leggauss

import r938_complete_negative_cauchy_piece_of_the_returned_shared_axis_material as lower


Q=np.pi/2
ORDERS=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(2,1))


class WaistQuarter:
    """Full smooth curvature convolution, with analytic constant-arc primitives."""
    def __init__(self,order=32):
        self.z,self.w=leggauss(order)
        self.order=order
        self.mass=self.w@np.exp(-1/(1-self.z**2))
        self.left=lower.HALF-lower.EPS
        self.right=lower.HALF+lower.EPS
        self.edges=np.unique(np.r_[0.,np.linspace(self.left,self.right,17),Q])
        self.base=[np.zeros(2)]
        for a,b in zip(self.edges[:-1],self.edges[1:],strict=True):
            self.base.append(self.base[-1]+self.increment(a,np.array([b]))[0])
        self.base=np.array(self.base)
        self.origin=np.array([-self.base[-1,0],0.])

    def field(self,u):
        u=np.asarray(u)
        angle=lower.B*u+(lower.HIGH-lower.B)*np.minimum(u,lower.HALF)
        k=np.where(u<lower.HALF,lower.HIGH,lower.B)
        j=(u>self.left)&(u<self.right)
        if np.any(j):
            with lower.true_waist_constants():
                k[j],angle[j]=lower.old.initial_waist(u[j],self.order)
        return angle,k

    def increment(self,left,ends):
        ends=np.asarray(ends)
        if left>=self.right or np.max(ends)<=self.left:
            a,_=self.field(np.array([left]));b,k=self.field(ends)
            return np.stack((np.cos(b)-np.cos(a[0]),np.sin(b)-np.sin(a[0])),axis=-1)/k[:,None]
        q=(left+ends[:,None])/2+(ends[:,None]-left)*self.z/2
        v,_=self.field(q.ravel())
        M=np.stack((-np.sin(v),np.cos(v)),axis=-1).reshape(len(ends),len(self.z),2)
        return (ends[:,None]-left)/2*np.einsum("q,nqj->nj",self.w,M)

    def derivatives(self,u,count=4):
        u=np.asarray(u,float)
        if np.any(u<0) or np.any(u>Q) or not 0<=count<=4:
            raise ValueError("Only one registered physical quarter is supplied")
        inds=np.minimum(np.searchsorted(self.edges,u,side="right")-1,len(self.edges)-2)
        xy=np.empty((len(u),2))
        for i in np.unique(inds):
            m=inds==i
            xy[m]=self.origin+self.base[i]+self.increment(self.edges[i],u[m])
        out=np.zeros((count+1,len(u),3))
        out[0,:,:2]=xy;out[0,:,2]=.01
        if not count:return out
        a,k=self.field(u)
        e=np.column_stack((-np.sin(a),np.cos(a),np.zeros(len(u))))
        n=np.column_stack((-np.cos(a),-np.sin(a),np.zeros(len(u))))
        out[1]=e
        if count>=2:out[2]=k[:,None]*n
        if count>=3:
            s=(u-lower.HALF)/lower.EPS
            j=abs(s)<1
            kp=np.zeros(len(u));kpp=np.zeros(len(u))
            v=s[j];den=1-v*v
            kp[j]=-(lower.HIGH-lower.B)*np.exp(-1/den)/(lower.EPS*self.mass)
            kpp[j]=kp[j]*(-2*v)/(lower.EPS*den**2)
            out[3]=kp[:,None]*n-k[:,None]**2*e
            if count==4:
                out[4]=(kpp-k**3)[:,None]*n-(3*k*kp)[:,None]*e
        return out


class Ring:
    """Parity-projected finite physical end data with explicit projection readout."""
    def __init__(self,u,t_jet,waist=None):
        u=np.asarray(u,float);v=np.asarray(t_jet,float)
        n=len(u)
        if (n%4 or v.shape!=(3,n,3) or np.max(abs(u-2*np.pi*np.arange(n)/n))>2e-12
                or not np.all(np.isfinite(v))):
            raise ValueError("Requires three finite Cartesian radial jets on the whole physical circle")
        c=np.fft.rfft(v,axis=1)/n
        c[:,1:-1]*=2
        cp=np.zeros_like(c)
        cp[:,1::2,0]=c[:,1::2,0].real
        cp[:,1::2,1]=1j*c[:,1::2,1].imag
        cp[:,::2,2]=c[:,::2,2].real
        self.coeff=cp
        self.k=np.arange(cp.shape[1])
        self.waist=waist
        cut=cp-c
        self.removed_parity_sup_by_t_order=np.sum(np.linalg.norm(cut,axis=2),axis=1)
        self.ends=self.values(np.array([0.,Q]),0)[:,0]
        self.A=self.ends[:,0]
        self.d=self.ends[:,1]-self.A
        self.length=float(np.linalg.norm(self.d[0]))
        if self.length<=0:raise ValueError("The actual quarter has a collapsed chord")
        self.h=self.d[0]/self.length
        # This global finite-frequency Lipschitz test resolves the angular
        # graph before a numerical inverse is used. It is a binary64 audit.
        cap=np.sum(self.k**2*abs(self.coeff[0]@self.h))
        if self.waist is not None:cap+=lower.HIGH
        size=32
        while True:
            mesh=np.linspace(0,Q,size+1)
            minima=np.min(self.values(mesh,1)[0,1]@self.h)
            self.longitudinal_lower=float(minima-cap*Q/(2*size))
            if self.longitudinal_lower>2e-8:break
            if minima<=0 or size>=8192:
                raise ArithmeticError("Strict projection on the real quarter is unresolved")
            size*=2
        self.check_nodes=size+1

    def values(self,u,count):
        u=np.asarray(u,float)
        arr=np.empty((3,count+1,len(u),3))
        if not 0<=count<=4:raise ValueError("Require at most four angular derivatives")
        # Batching avoids a dense 8193 x 1537 complex work array in the graph audit.
        for i in range(0,len(u),256):
            ids=slice(i,i+256);phase=np.exp(1j*np.outer(u[ids],self.k))
            for j in range(count+1):
                arr[:,j,ids]=np.einsum("nk,tkd->tnd",phase*(1j*self.k)**j,self.coeff,optimize=True).real
        if self.waist is not None:arr[0]+=self.waist.derivatives(u,count)
        return arr

    @classmethod
    def negative(cls,archive,waist_order=32):
        Z=archive["displacement_from_true_waist"][-1]
        t=archive["T"][-1];n=archive["N"][-1]*archive["shape"][-1,:,2,None]
        return cls(archive["u"],np.array([Z,t,n]),WaistQuarter(waist_order))

    @classmethod
    def positive(cls,archive,shift):
        X=archive["X"].copy();X[:,2]+=shift
        return cls(archive["u"],np.array([X,archive["Xt"],archive["Xtt"]]))

    def inverse(self,q):
        q=np.asarray(q,float)
        if q.ndim!=1 or np.any(q<0) or np.any(q>1):raise ValueError("Invalid registered chord labels")
        lo=np.zeros_like(q);hi=np.full_like(q,Q);u=Q*q
        dense=np.ones_like(q)
        for _ in range(48):
            f=self.values(u,1)
            residual=((f[0,0]-self.A[0])@self.h)/self.length-q
            if np.max(abs(residual))<9e-14:break
            lo=np.where(residual<0,u,lo);hi=np.where(residual>0,u,hi)
            derivative=(f[0,1]@self.h)/self.length
            if np.min(derivative)<=0:raise ArithmeticError("Lost the physical chord projection")
            trial=u-residual/derivative
            u=np.where((trial>=lo)&(trial<=hi),trial,(lo+hi)/2)
            u=np.where(q==0,0.,np.where(q==1,Q,u))
        positions=self.values(u,0)[0,0]
        error=np.max(abs((positions-self.A[0])@self.h/self.length-q))
        if error>4e-12:raise ArithmeticError("Inversion failed at an actual registered circle")
        return u,float(error)

    def chord_jets(self,q):
        """Ordinary derivatives (i,j)<=2 at fixed q, including all mixed corners.

        Taylor multiplication is in R[dt,dq]/(dt^3,dq^3). Four iterations with
        the constant derivative invert every nonconstant monomial of total
        degree <=4. Positions at the solved central labels are retained exactly.
        """
        q=np.asarray(q,float);u,err=self.inverse(q);f=self.values(u,4);n=len(q)
        def zero(d):
            return np.zeros((3,3,n,d))
        def mul(l,r):
            z=zero(max(l.shape[-1],r.shape[-1]))
            for i in range(3):
                for j in range(3):
                    for h in range(i+1):
                        for k in range(j+1):z[i,j]+=l[h,k]*r[i-h,j-k]
            return z
        A=zero(3);D=zero(3);target=zero(1);one=zero(1)
        for i in range(3):
            A[i,0]=self.A[i]/factorial(i);D[i,0]=self.d[i]/factorial(i)
        target[0,0,:,0]=q;target[0,1]=1.;one[0,0]=1.
        rhs=mul(target,mul(D,D).sum(axis=-1,keepdims=True))
        v=zero(1);jac=(f[0,1]@self.d[0])[:,None]
        def compose(h):
            out=zero(3);power=one
            for j in range(5):
                for i in range(3):
                    out[i:]+=power[:3-i]*f[i,j][None,None]/(factorial(i)*factorial(j))
                if j<4:power=mul(power,h)
            return out
        for _ in range(4):
            Y=compose(v)
            residual=mul(Y-A,D).sum(axis=-1,keepdims=True)-rhs
            v-=residual/jac[None,None]
            v[0,0]=0.
        Y=compose(v)
        final=mul(Y-A,D).sum(axis=-1,keepdims=True)-rhs
        jets=Y.copy()
        for i in range(3):
            for j in range(3):jets[i,j]*=factorial(i)*factorial(j)
        audit=dict(maximum_inverse_residual=err,
             chord_Taylor_identity_defects=np.max(abs(final),axis=(2,3)).tolist(),
             removed_parity_sup_by_t_order=self.removed_parity_sup_by_t_order.tolist(),
             minimum_longitudinal_projection_audit=self.longitudinal_lower,
             projection_nodes=self.check_nodes,projection_interval_verified=False,
             archival_ring_is_exact_isometry_certified=False)
        return jets,audit
