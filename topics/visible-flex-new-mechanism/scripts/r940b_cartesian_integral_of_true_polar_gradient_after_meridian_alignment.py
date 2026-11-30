"""A globally integrated true Cartesian correction after registering the physical meridians of R940B."""
import numpy as np
from scipy.interpolate import BSpline
from r940b_tilted_blind_cap_and_curved_tube_physical_two_jets import L,target
from r940b_returned_vertical_spine_and_registered_equal_length_meridians import density
from r940b_full_latitude_length_centers_and_physical_second_derivatives import target_radius
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def translate(t,order):
    x=t/L
    if order==0:return x**3*(10+x*(-15+6*x))
    if order==1:return 30*x**2*(1-x)**2/L
    return 60*x*(1-x)*(1-2*x)/L**2


class FourierSpline:
    def __init__(self,cuts,co,tail):
        self.cuts=np.asarray(cuts,float)
        self.co=co;self.tail=np.asarray(tail,float)
        nc=len(self.cuts)-4
        self.spl=BSpline(self.cuts,np.eye(nc)[:,3:-3],3,extrapolate=False)
    def six(self,k,t,p):
        t,p=np.asarray(t,float),np.asarray(p,float);out=np.zeros((len(t),6,3))
        if k!='tube':
            if k.startswith('lower'):out[:,0]=self.tail
            return out
        mode=np.arange(1,self.co.shape[1]);phase=np.exp(1j*p[:,None]*mode)
        def val(i,j):
            B=self.spl(t,nu=i);a=np.einsum('nd,dmj->nmj',B,self.co,optimize=True)
            out=2*np.einsum('nm,nmj->nj',phase*(1j*mode)**j,a[:,1:]).real
            if j==0:out+=a[:,0].real+translate(t,i)[:,None]*self.tail
            return out
        return np.stack([val(i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)


@measured('physical_closest_orthonormal_frames_and_global_Cartesian_gradient_integration')
def fit(surface,nr=31,order=65,harmonics=12):
    cuts=np.unique(np.r_[np.linspace(0.,L,nr+1),.1,.35,3.70,4.12,4.4,4.59,4.735,4.87,5.1])
    knots=np.r_[np.zeros(3),cuts,np.full(3,L)]
    nc=len(knots)-4;core=BSpline(knots,np.eye(nc)[:,3:-3],3,extrapolate=False)
    # Gaussian weights pay for the same physical meridians on each true radial span,
    # with fixed target transitions included in the quadrature partition.
    spans=np.unique(np.r_[cuts,.1+4.65/200,.1+4.65*(1-1/200),4.75])
    nodes,w=np.polynomial.legendre.leggauss(4)
    t=((spans[1:]+spans[:-1])[:,None]/2+(np.diff(spans)/2)[:,None]*nodes).ravel()
    dt=((np.diff(spans)/2)[:,None]*w).ravel()
    m=density(t);D=target_radius(t,'tube')[0];weight=np.sqrt(m*D*dt)
    p=2*np.pi*np.arange(order)/order
    a,b=np.meshgrid(t,p,indexing='ij')
    Y=surface.six('tube',a.ravel(),b.ravel()).reshape(len(t),order,6,3)
    V=Y[:,:,1:3]/np.stack((m,D),axis=1)[:,None,:,None]
    h=V@V.swapaxes(-1,-2);ev,U=np.linalg.eigh(h)
    if not np.all(ev>1e-7):raise ArithmeticError('singular physical polar frame')
    sigma=np.sqrt(ev)
    B=[core(t,nu=j) for j in range(3)]
    fields=[];info=[]
    for cap,bend in ((0.,.025),(.12,.012),(.12,.045),(.22,.018)):
        wanted=np.clip(sigma,np.sqrt(1-cap),np.sqrt(1+cap))
        change=(U*((wanted/sigma-1.)[...,None,:]))@U.swapaxes(-1,-2)@V
        H=np.fft.rfft(change,axis=1)/order
        co=np.zeros((B[0].shape[1],harmonics+1,3),complex);tail=np.zeros(3)
        errors=[]
        for j in range(harmonics+1):
            b0,b1,b2=B
            if j==0:
                b0=np.c_[b0,translate(t,0)];b1=np.c_[b1,translate(t,1)];b2=np.c_[b2,translate(t,2)]
            mats=[weight[:,None]*b1/m[:,None],weight[:,None]*(1j*j)*b0/D[:,None],
                  bend*weight[:,None]*b2/m[:,None]**2,
                  (2**.5)*bend*weight[:,None]*(1j*j)*b1/(m*D)[:,None],
                  bend*weight[:,None]*j*j*b0/D[:,None]**2]
            z=np.zeros((len(t),3))
            rhs=np.concatenate([weight[:,None]*H[:,j,0],weight[:,None]*H[:,j,1],z,z,z])
            A=np.concatenate(mats);v=np.linalg.lstsq(A,rhs,rcond=1e-10)[0]
            if j==0:
                co[:,j]=v[:-1].real;tail=v[-1].real
            else:co[:,j]=v
            errors.append(float(np.linalg.norm(A@v-rhs)))
        f=FourierSpline(knots,co,tail);fields.append(f)
        info.append(dict(target_spectral_band=cap,bending_weight=bend,angular_modes=harmonics,
            complex_mode_residuals=errors,translation_of_whole_lower_cap=tail))
    return fields,info
