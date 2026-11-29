"""One true positive-depth R836 predecessor and the full real R847 height space.

The donor is stage 0 at its finite-tilt target. R836 already evaluated that
surface, including its positive-depth cap extensions, at both stage-1 grids.
The transfer receipt calls these six rows 'old'. The declared reference here is
one quintic radial Hermite/finite angular position, with a debit against both
original sets of six rows. New metric values use the exact old material records.
"""
from math import comb

import numpy as np
from scipy.interpolate import BPoly, BSpline

from r844_scalar_capacity_and_single_material_angle import angular_basis
from r847_world_ellipse_and_actual_angular_rim_jets import CapTrace, Ellipse, MarkedTrace, SIX


CENTRAL=(.09,.205)


def _radii(radius):
    r=np.asarray(radius,float)
    if r.ndim!=1 or len(r)<2 or not np.isfinite(r).all() or np.any(np.diff(r)<=0):
        raise ValueError("strictly increasing true material radii required")
    return r


def _regular_angles(phi):
    p=np.asarray(phi,float)
    if (p.ndim!=1 or len(p)<5 or len(p)%2!=1 or
        not np.allclose(p,2*np.pi*np.arange(len(p))/len(p),rtol=0.,atol=4e-15)):
        raise ValueError("an odd half-open full material circle starting at zero is required")
    return p


def protected_knots(r,mandatory,separation):
    r=_radii(r)
    m=np.unique(np.r_[r[[0,-1]],mandatory])
    if separation<=0 or not np.isin(m,r).all():
        raise ValueError("all protected seam labels must be actual sampled radii")
    output=[r[0]]
    for lo,hi in zip(m[:-1],m[1:],strict=True):
        for value in r[(r>lo)&(r<hi)]:
            if min(value-output[-1],hi-value)>=separation:
                output.append(value)
        output.append(hi)
    return np.searchsorted(r,output)


def spectrum(phi,y,degree):
    p=_regular_angles(phi)
    if (not isinstance(degree,(int,np.integer)) or degree<1 or 2*degree>=len(p)
        or y.shape[-2]!=len(p)):
        raise ValueError("the retained real Fourier modes must be resolved on the donor")
    modes=np.arange(-degree,degree+1)
    raw=np.fft.fft(y,axis=-2)/len(p)
    ids=modes%len(p)
    return modes,np.take(raw,ids,axis=-2)


def native_coefficients(r,n,record,weights,rot,C):
    """Convolve the literal finite Cartesian angular polynomials of the incoming R825 cap."""
    from r825_paid_cap_and_material_carrier import center
    from fractions import Fraction
    if float(Fraction(record["radius"]))!=r or min(n)>-4 or max(n)<4:
        raise ValueError("complete true R825 degree-four cap and original signed radius required")
    W,Wp,Z=(center(record[k]) for k in ("slope","slope_prime","z"))
    val=np.zeros((3,len(n),3),complex)
    ix={int(f):i for i,f in enumerate(n)}
    val[:,ix[0],2]=[Z,W,Wp]
    for k in (-1,1):
        er=np.array([.5,-.5j*k,0.])
        val[:,ix[k]]+=np.array([r,1.,0.])[:,None]*er
        for i,j in enumerate((2,3)):
            f,fr,frr=map(center,record["modes"][str(j)])
            ar=np.array([(r*W*fr-j*j*W*f)/(j*j-1),-W*fr,-Wp*fr-W*frr])
            for sign in (-1,1):
                m=sign*j
                amp=(weights[i,0]-1j*sign*weights[i,1])/2
                val[:,ix[k+m]]+=ar[:,None]*amp*(1-m*k/(j*j))*er
                if k==1:
                    val[:,ix[m],2]+=amp*np.array([f,fr,frr])
    val=val@np.asarray(rot).T
    val[0,ix[0]]+=C
    return val


class Source:
    def __init__(self,source_ind,material_ind,source_work,material_work,mandatory,separation,degree,native_rims,amplitudes,theta,inner_C):
        self.records={}
        for label,s,m in (("independent",source_ind,material_ind),("work",source_work,material_work)):
            r,p=_radii(s["r"]),_regular_angles(s["phi"])
            q=np.asarray(s["old"],float)
            if (not np.array_equal(r,m["r"]) or not np.array_equal(p,m["phi"]) or
                not np.array_equal(q,m["parent"]) or q.shape!=(6,len(r),len(p),3) or
                not np.isfinite(q).all() or np.asarray(m["E"]).shape!=r.shape or
                np.asarray(m["Er"]).shape!=r.shape or not np.isfinite(m["Er"]).all() or
                not np.isfinite(m["E"]).all() or np.any(m["E"]<=0)):
                raise ValueError("native old-six/material record identity mismatch")
            self.records[label]=(r,p,q,m["E"],m["Er"])
        r,p,actual,_,_=self.records["independent"]
        ri=self.records["work"][0]
        if not np.array_equal(r[[0,-1]],ri[[0,-1]]):
            raise ValueError("two source grids have different positive boundaries")
        if len(native_rims)!=2 or degree<4:
            raise ValueError("two actual signed cap records and all cap modes through order four required")
        ids=protected_knots(r,mandatory,separation)
        # Three independent radial jets in each retained Fourier coefficient.
        modes,coeff=spectrum(p,actual[[0,1,3]][:,ids],degree)
        from r825_paid_cap_and_material_carrier import rotation
        for k,ii in enumerate((0,-1)):
            rot=rotation(1,theta) if k==0 else np.eye(3)
            C=np.asarray(inner_C) if k==0 else np.zeros(3)
            coeff[:,ii]=native_coefficients(r[ii],modes,native_rims[k],amplitudes[k],rot,C)
        self.rim_coeff=coeff[:,[0,-1]].copy()
        self.theta=float(theta)
        self.knots=r[ids]
        self.real=BPoly.from_derivatives(self.knots,coeff.real.transpose(1,0,2,3),extrapolate=False)
        self.imag=BPoly.from_derivatives(self.knots,coeff.imag.transpose(1,0,2,3),extrapolate=False)
        self.modes=modes
        self.debits={}
        for label,(rr,pp,old,E,Ep) in self.records.items():
            diff=self.read(rr,pp)-old
            self.debits[label]=dict(r=rr,phi=pp,diff=diff,maximum=np.max(np.linalg.norm(diff,axis=-1),axis=(1,2)),
                                    cap_maximum=np.max(np.linalg.norm(diff[:,[0,-1]],axis=-1),axis=2))

    def read(self,r,phi):
        r,phi=np.asarray(r,float),np.asarray(phi,float)
        if r.ndim!=1 or phi.ndim!=1 or not np.isfinite(r).all() or not np.isfinite(phi).all() or np.any(r<self.knots[0]) or np.any(r>self.knots[-1]):
            raise ValueError("outside the retained ordinary surface")
        e=np.exp(1j*self.modes[:,None]*phi[None,:])
        radial=[self.real(r,i)+1j*self.imag(r,i) for i in range(3)]
        # Use retained endpoint coefficients literally instead of evaluating divided differences there.
        for edge,rv in enumerate(self.knots[[0,-1]]):
            for i in range(3):
                radial[i][r==rv]=self.rim_coeff[i,edge]
        return np.stack([np.einsum("rnc,np->rpc",radial[i],(1j*self.modes[:,None])**j*e,optimize=True).real
                         for i,j in SIX])

    def material(self,r,label):
        rr,_,_,E,Ep=self.records[label]
        r=np.asarray(r,float)
        ids=np.searchsorted(rr,r)
        if np.any(ids>=len(rr)) or not np.array_equal(rr[ids],r):
            raise ValueError("target metric requested at unpaid material radii")
        return E[ids].copy(),Ep[ids].copy()

    def transfer_receipt(self,label):
        d=self.debits[label]
        return dict(**d,knots=self.knots,positive_degrees=self.modes,source_is_stage0_fixed_target=True,
                    source_accepted=False,read_from_stage1_old=True)


def radial_metric(r,E0,dE0,eta):
    """m_eta=m_original+eta b, dr-primitive change is exactly eta*16*(b-a)/35."""
    r=np.asarray(r,float);m=np.sqrt(E0)
    a,b=CENTRAL;t=np.clip((r-a)/(b-a),0.,1.)
    w=64*t**3*(1-t)**3
    dw=192*t**2*(1-t)**2*(1-2*t)/(b-a)
    speed=m+float(eta)*w
    if np.any(speed<=0) or not np.isfinite(speed).all():
        raise ValueError("the designed radial speed lost positivity")
    E=speed**2;Ep=2*speed*(dE0/(2*m)+eta*dw)
    # Outside the bump the target is exactly the stored radial metric, including both cap lines.
    off=(r<=a)|(r>=b)
    E[off],Ep[off]=E0[off],dE0[off]
    return E,Ep,float(eta)*(b-a)*16/35


def lift_inner(r,a,b):
    t=(np.asarray(r)-a)/(b-a)
    return np.stack((1-10*t**3+15*t**4-6*t**5,(-30*t**2+60*t**3-30*t**4)/(b-a),
                     (-60*t+180*t**2-120*t**3)/(b-a)**2))


class Height:
    """All interior real heights, three independent inner translations and one radial design coordinate."""
    def __init__(self,src,breaks,degree,physical_scales):
        breaks=_radii(breaks)
        if not np.array_equal(breaks[[0,-1]],src.knots[[0,-1]]) or degree<1:
            raise ValueError("all variations must share the positive-depth rims")
        self.src,self.degree=src,int(degree)
        knots=np.r_[[breaks[0]]*5,breaks,[breaks[-1]]*5]
        n=len(knots)-6
        self.bs=BSpline(knots,np.eye(n)[:,3:-3],5,extrapolate=False)
        self.na=2*self.degree+1
        self.nr=n-6
        if self.nr<1:raise ValueError("height space needs at least one radial mode after cap clamping")
        self.dim=4+self.na*self.nr
        self.scales=np.broadcast_to(np.asarray(physical_scales,float),(self.dim,)).copy()
        if np.any(self.scales<=0) or not np.isfinite(self.scales).all():raise ValueError("positive coordinate scales required")
        self.a,self.b=breaks[[0,-1]]

    def components(self,x):
        x=np.asarray(x,float)
        if x.shape!=(self.dim,) or not np.isfinite(x).all():raise ValueError("requires all real R847 design coefficients")
        y=x*self.scales
        return y[:3],y[3],y[4:].reshape(self.nr,self.na)

    def height(self,x,r,p):
        c,eta,coeff=self.components(x)
        world=self.src.read(r,p)
        u=world[...,2].copy()
        center_lift=lift_inner(r,self.a,self.b)
        for k,(i,j) in enumerate(SIX):
            u[k]+=self.bs(r,i)@coeff@angular_basis(p,self.degree,j).T
            if j==0:
                u[k]+=center_lift[i,:,None]*c[2]
        return u

    def boundaries(self,x,C0,auxiliary_ratio,count):
        c,_,_=self.components(x)
        if not 0<auxiliary_ratio<.6:raise ValueError("auxiliary circle must be strictly inside the physical hole")
        cs=np.cos(self.src.theta);a=auxiliary_ratio*self.a
        ellipse=Ellipse(complex(*(np.asarray(C0)[:2]+c[:2])),a*(1+cs)/2,a*(cs-1)/2)
        pos=[]
        for i in (0,1):
            raw=self.src.rim_coeff[:,i]
            hc=(raw[...,0]+1j*raw[...,1]).copy()
            if i==0:hc[0,self.src.modes==0]+=complex(c[0],c[1])
            pos.append(MarkedTrace(CapTrace(self.src.modes,hc),ellipse,count))
        return tuple(pos)
