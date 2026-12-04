"""Exact outer control functions of the cylindrical B-spline in the original hard-rim Fourier convention."""
from math import factorial
import numpy as np
import r938_register_the_two_wide_hard_rims_in_a_cylindrical_chart_with_controlled_azimuth_and_meridian_speed as cyl


def const(v):
    v=np.asarray(v);a=np.zeros((3,3,*v.shape),dtype=v.dtype);a[0,0]=v
    return a


def times(a,b):
    a,b=np.broadcast_arrays(a,b);out=np.zeros_like(a+b)
    for i in range(3):
        for j in range(3):
            for k in range(i+1):
                for l in range(j+1):
                    out[i,j]+=a[k,l]*b[i-k,j-l]
    return out


def expjet(a):
    c=a.copy();c[0,0]=0.
    one=const(np.ones_like(c[0,0]));out=one.copy();power=one
    for i in range(1,5):
        power=times(power,c)
        out+=power/factorial(i)
    return np.exp(a[0,0])*out


def logjet(a):
    v=a[0,0];c=a/v;c=c.copy();c[0,0]=0.
    out=const(np.log(v));power=const(np.ones_like(v))
    for i in range(1,5):
        power=times(power,c);out+=(-1)**(i+1)*power/i
    return out


def source_table(port,u):
    k=np.arange(port.spec.shape[1]);table=np.zeros((3,5,len(u),3))
    # Keep memory bounded for a high-frequency original shoulder.
    for j0 in range(0,len(u),128):
        ix=slice(j0,min(j0+128,len(u)));osc=np.exp(1j*k[:,None]*u[ix])
        for i,co in enumerate(port.spec):
            for j in range(5-i):
                table[i,j,ix]=((co.T@(((1j*k)**j)[:,None]*osc)).real.T)/(factorial(i)*factorial(j))
    return table


def substituted(table,du):
    v=const(np.ones_like(du[0,0]));xyz=np.zeros((*du.shape,3))
    for j in range(5):
        for i in range(min(2,4-j)+1):
            xyz[i:,:,:]+=v[:3-i,:,:,None]*table[i,j][None,None]
        v=times(v,du)
    return xyz


def data(port,u,radius,lam,fixed,angle_order=2):
    """The coefficient of s^i phi^j at the actual fixed physical azimuth, or of s^i u^j at fixed material."""
    u=np.asarray(u);shape=u.shape
    if not u.size:return np.empty((3,3,3,*shape))
    target=u.ravel()
    if fixed:
        # Symmetry folds the two mirrors even for an azimuth a few ulps outside a quadrant.
        cu=np.cos(target);su=np.sin(target);sg=np.where(cu*su<0,-1.,1.)
        off=np.rint((target-sg*np.arctan2(abs(su),abs(cu)))/np.pi)*np.pi
        src=off+sg*port.inverse(np.arctan2(abs(su),abs(cu)))
    else:src=target
    table=source_table(port,src)
    du=const(np.zeros_like(src));du[0,1]=1.
    exact=const(target);exact[0,1]=1.
    z0=table[0,0,:,0]+1j*table[0,0,:,1]
    pu=((table[0,1,:,0]+1j*table[0,1,:,1])/z0).imag
    if np.min(pu)<=0:raise ValueError('Nonpositive material angle at a hard port')
    if fixed:
        # Increase the exact order by one at each substitution. Total order four
        # determines the mixed coefficient (2,2).
        for _ in range(4):
            xyz=substituted(table,du);ang=logjet(xyz[...,0]+1j*xyz[...,1]).imag
            err=ang-exact;err[0,0]=0.;du-=err/pu
    xyz=substituted(table,du)
    lr=logjet(xyz[...,0]+1j*xyz[...,1]);rho=lr.real;phi=lr.imag.copy()
    phi[0,0]=np.angle(z0*np.exp(-1j*target));phi[0,1]-=1.
    eta=times(xyz[...,2],expjet(-lam*rho))
    ce,_,_=cyl.ceiling(eta[0,0],radius,lam);M=const(ce)
    e2=times(eta,eta);g=2*(np.exp(2*ce)+lam*np.exp(2*lam*ce)*eta[0,0]**2)
    # Implicit Taylor recursion uses the constant derivative of the ball equation.
    for _ in range(4):
        rem=expjet(2*M)+times(e2,expjet(2*lam*M));rem[0,0]=0.
        M-=rem/g
    if np.min(M[0,0]-rho[0,0])<=0:raise ValueError('A source point is outside the ball')
    loggap=logjet(M-rho)
    S=np.stack((phi,eta,loggap))
    for i in range(3):
        for j in range(3):S[:,i,j]*=factorial(i)*factorial(j)
    return S.reshape(3,3,3,*shape)


class HardControls(cyl.Graph):
    def __init__(self,ports,L,radius,lam,xknots,angular_samples,modes,proof_samples):
        super().__init__(ports,L,radius,lam,xknots,angular_samples,modes,proof_samples)
        self.br=np.array(xknots);self.cache={};self.fixed=self.C.copy()
        self.active=np.where((self.t[:len(self.grev)]>=self.br[3]-1e-15)&
                             (self.t[6:]<=self.br[-4]+1e-15))[0]
        if not self.active.size:raise ValueError('Need free field controls in the open central bridge')

    def true_outer(self,x,u,field,angle_derivatives=2):
        # Add true non-polynomial functions minus the frozen approximations only
        # where the three boundary control curves enter. Each correction has the
        # same analytic meaning at all mesh sizes.
        x=np.asarray(x);u=np.asarray(u);out=np.zeros((6,len(x),u.shape[-1]))
        for side in (0,1):
            ix=np.flatnonzero(x<self.br[3] if side==0 else x>self.br[-4])
            if not ix.size:continue
            arg=u[ix] if u.ndim==2 else u
            key=(side,field==0,arg.shape,arg.tobytes())
            if key not in self.cache:
                self.cache[key]=data(self.ports[side],arg,self.radius,self.lam,field!=0)
            S=self.cache[key][field]
            k=(self.br if side==0 else 1-self.br[::-1])*self.L;sg=1-2*side
            actual=[S[0],S[0]+sg*k[1]/5*S[1],S[0]+sg*(k[1]+k[2])/5*S[1]+k[1]*k[2]/20*S[2]]
            rows=[0,1,2] if side==0 else [-1,-2,-3]
            rad=[self.rad(x[ix],nu=i)/self.L**i for i in range(3)]
            for j0,row in enumerate(rows):
                coeff=self.fixed[field,row];A=actual[j0]
                for d,(i,j) in enumerate(cyl.JETS):
                    bare=cyl.harmonic(arg,len(coeff),field==0,j)@coeff
                    out[d,ix]+=rad[i][:,row,None]*(A[j]-bare)
        return out

    def components(self,x,u,C):
        x=np.asarray(x);u=np.asarray(u)
        ph=self.field(C[0],x,u,True)+self.true_outer(x,u,0)
        ph[0]+=u;ph[2]+=1
        e=self.field(C[1],x,ph[0],False)+self.true_outer(x,ph[0],1)
        g=self.field(C[2],x,ph[0],False)+self.true_outer(x,ph[0],2)
        return ph,e,g

    def jets(self,x,u,C=None):
        C=self.C if C is None else C
        ph,e,g=self.components(x,u,C)
        eta=cyl.compose_angle(e,ph);gap=cyl.compose_angle(g,ph)
        return cyl.spatial(ph,eta,gap,self.radius,self.lam),dict(
            azimuth_u=ph[2],height_s_at_fixed_azimuth=e[1],height=eta[0],log_gap=gap[0])
