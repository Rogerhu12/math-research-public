"""Solve the Cartesian Poisson equation at all retained harmonics on the fixed wide metric."""
from fractions import Fraction
import numpy as np
from scipy.interpolate import BPoly
import r938_fit_the_actual_wide_sphere_to_its_repaired_metric_by_full_ball_diffeomorphisms_fixing_both_donors as parent


class Metric:
    def __init__(self,state,receipt):
        reference=parent.ref
        self.L=float(Fraction(state['length']))
        L=reference.ar(Fraction(state['length']))
        l,r=[[reference.core.interval_from_pair(v) for v in row] for row in receipt['exact_donor_jets']]
        a,q=reference.terminal_base(l,r,L,state['degree'])
        increments=list(map(Fraction,state['coefficient_increments']))
        m=state['degree']-5
        for j in range(m):
            a[3+j]+=reference.ar(increments[j])
            q[3+j]+=reference.ar(increments[m+j])
        self.A=BPoly(reference.mid(a)[:,None],[0.,1.])
        self.Q=BPoly(reference.mid(q)[:,None],[0.,1.])

    def read(self,x):
        A,Q=self.A(x),self.Q(x)
        At,Qt=self.A(x,nu=1)/self.L,self.Q(x,nu=1)/self.L
        return A,Q,At,Qt

    def rate(self,x):
        return self.L*np.sqrt(self.A(x)/self.Q(x))


def harmonic(k,y,T):
    y=np.asarray(y)
    if not k:
        return np.stack((1-y/T,y/T),axis=-1),np.broadcast_to([-1/T,1/T],y.shape+(2,)).copy()
    d=-np.expm1(-2*k*T)
    def side(v):
        z=np.exp(-k*v);other=np.exp(-2*k*(T-v))
        return z*(-np.expm1(-2*k*(T-v)))/d,-k*z*(1+other)/d
    l,ld=side(y);r,rd=side(T-y)
    return np.stack((l,r),axis=-1),np.stack((ld,-rd),axis=-1)


def kernels(k,knots,z,T):
    y=knots[:,None];z=z[None,:];left=z<y
    lo=np.minimum(y,z);hi=np.maximum(y,z)
    if not k:
        return -lo*(T-hi)/T,np.where(left,z/T,-(T-z)/T)
    e=np.exp(-k*(hi-lo))/(2*(-np.expm1(-2*k*T)))
    a=-np.expm1(-2*k*lo);b=-np.expm1(-2*k*(T-hi))
    return -e*a*b/k,np.where(left,e*a*(1+np.exp(-2*k*(T-hi))),-e*b*(1+np.exp(-2*k*lo)))


class ClampedGreen:
    def __init__(self,metric,left,right,spans,order):
        self.metric=metric;L=metric.L
        n=max(left.shape[1],right.shape[1])
        self.modes=np.arange(n)
        edge=np.zeros((3,2,n,3),complex)
        edge[:,0,:left.shape[1]]=left;edge[:,1,:right.shape[1]]=right
        # Every output node is a quadrature panel endpoint. The normal
        # derivative of the Green kernel has a jump at that point.
        phase=np.linspace(0,np.pi,spans+1);x=(1-np.cos(phase))/2
        self.x=x
        h=np.diff(x);v,wt=np.polynomial.legendre.leggauss(order);v=(v+1)/2;wt=wt/2
        z=x[:-1,None]+h[:,None]*v;vweight=h[:,None]*wt*metric.rate(z)
        y=np.r_[0,np.cumsum(vweight.sum(axis=1))]
        yz=y[:-1,None]+h[:,None]*v*np.einsum('ijn,n->ij',metric.rate(x[:-1,None,None]+h[:,None,None]*v[None,:,None]*v[None,None,:]),wt)
        T=y[-1];yz=yz.ravel();zs=z.ravel()
        measure=vweight.ravel()*metric.Q(zs);rho=yz/T*(1-yz/T)
        A,Q,At,Qt=metric.read(x);g=np.sqrt(A/Q);gt=g*(At/A-Qt/Q)/2
        V=edge[1]/g[[0,-1],None,None]
        W=(edge[2]-V*gt[[0,-1],None,None])/g[[0,-1],None,None]**2
        jets=np.empty((len(x),3,n,3),complex)
        lower=0.;clamped_energy=0.;flux_error=0.;end_error=np.zeros(3);mode_energy=[]
        for k in range(n):
            phi,_=harmonic(k,yz,T);B,Bp=harmonic(k,y,T)
            ep=edge[0,:,k];hv=Bp@ep
            rhs=np.stack((hv[0]-V[0,k],V[1,k]-hv[-1]))
            gram=(phi.T*measure)@phi
            weighted=(phi.T*(rho*measure))@phi
            coef=np.linalg.solve(gram,rhs)
            mode_weight=np.pi if k else 2*np.pi
            emin=mode_weight*np.vdot(coef,rhs).real;lower+=emin
            fend=(W[:,k]-k*k*ep)/Q[[0,-1],None]
            # phi at the two endpoints is the identity. Correct the two
            # forcing traces, then cancel both induced flux changes.
            residual=fend-coef
            cancel=np.linalg.solve(weighted,gram@residual)
            force=phi@fend-rho[:,None]*(phi@cancel)
            node_force=B@fend-(y/T*(1-y/T))[:,None]*(B@cancel)
            flux_error=max(flux_error,float(np.max(abs((phi.T*measure)@force-rhs))))
            ee=mode_weight*np.sum(measure[:,None]*abs(force)**2)
            clamped_energy+=ee;mode_energy.append([float(emin),float(ee)])
            G,Gy=kernels(k,y,yz,T);wf=measure[:,None]*force
            pos=B@ep+G@wf;dy=hv+Gy@wf;dyy=k*k*pos+Q[:,None]*node_force
            tjet=np.stack((pos,g[:,None]*dy,g[:,None]**2*dyy+gt[:,None]*dy),axis=1)
            end_error=np.maximum(end_error,np.max(abs(tjet[[0,-1]]-edge[:,:,k].transpose(1,0,2)),axis=(0,2)))
            # This explicit finite position has all three original primary
            # boundary traces exactly in its mathematical coefficient data.
            tjet[[0,-1]]=edge[:,:,k].transpose(1,0,2)
            jets[:,:,k]=tjet*np.array([1,L,L**2])[None,:,None]
        self.re= BPoly.from_derivatives(x,jets.real)
        self.im= BPoly.from_derivatives(x,jets.imag)
        self.info=dict(spans=spans,gauss_order=order,mode_count=n,conformal_length=float(T),
            first_force_energy=float(lower),clamped_force_energy=float(clamped_energy),per_mode=mode_energy,
            max_flux_residual=flux_error,natural_endpoint_coefficient_error=end_error.tolist(),
            area=float(2*np.pi*np.sum(measure)))

    def field(self,x,u):
        L=self.metric.L;k=self.modes;wave=np.exp(1j*np.outer(k,u))
        co=[(self.re(x,nu=i)+1j*self.im(x,nu=i))/L**i for i in range(3)]
        return np.array([np.einsum('ikd,kj->ijd',co[i],(1j*k[:,None])**j*wave,optimize=True).real
                         for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])


def covariant_laplace(W,metric,x):
    A,Q,At,Qt=metric.read(x)
    scale=lambda v:v[:,None,None]
    return W[3]/scale(A)+W[5]/scale(Q)+scale((Qt/Q-At/A)/(2*A))*W[1]
