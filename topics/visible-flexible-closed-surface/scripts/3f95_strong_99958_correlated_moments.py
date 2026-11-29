"""Directed area, radial Dirichlet and unit-flux moments on the correlated canonical Gram cells."""
from fractions import Fraction as Q
import numpy as np


def average(R,sl,ul,center,ds,du,edge,I):
    if edge:
        return R
    # For an exact derivative interval [a,b] subtract its constant midpoint along
    # every radial/angle segment. The resulting linear term integrates to zero;
    # mean distance from a symmetric one-dimensional center is its half-width/2.
    sd=I.hi(sl[1]-sl[0])
    ud=I.hi(ul[1]-ul[0])
    error=I.hi(.25*I.hi(I.hi(ds*sd)+I.hi(du*ud)))
    lo=I.lo(center[0]-error)
    hi=I.hi(center[1]+error)
    ans=np.maximum(lo,R[0]),np.minimum(hi,R[1])
    if np.any(ans[0]>ans[1]):
        raise ArithmeticError("Cell mean and whole residual intervals disagree")
    return ans


def weighted(weight,mean,whole,I):
    # The weight varies only radially. An interval multiplied by a signed mean
    # would discard cancellations of the unknown weight/field covariance.
    mid=float((weight[0]+weight[1])*.5)
    dw=I.hi(max(mid-weight[0],weight[1]-mid))
    loss=I.hi(dw*np.maximum(abs(whole[0]),abs(whole[1])))
    lo,hi=I.mult(I.pt(mid),mean)
    return I.lo(lo-loss),I.hi(hi+loss)


def densities(values,means,e,g,p,I):
    wA=I.iroot(I.mult(e,g))
    wC=I.iroot(I.div(e,g))
    wV=I.iroot(I.div(g,e))
    x,z=values[0],values[2]
    mx,mz=means[0],means[2]
    area=I.mult(I.pt(.5),I.add(weighted(wV,mx,x,I),weighted(wC,mz,z,I)))
    sc=I.mult(I.pt(.5),I.sub(weighted(I.div(wC,e),mx,x,I),weighted(I.div(wC,g),mz,z,I)))
    # For eigenvalues 1+m+-s of the normalized Gram, d=1+m-tau and
    # tau=s^2/(1+m+d). For p<1: d>=1-p, tau<=p^2/(2(1-p)).
    valid=np.isfinite(p)&(p<1.)
    pp=np.where(valid,p,0.)
    low=I.lo(1.-pp)
    p2=I.hi(pp*pp)
    tau=I.hi(I.hi(.5*p2)/low)
    cap_err=I.hi(I.hi(tau+p2)/low)
    ai=I.sub(area,(np.zeros_like(pp),I.hi(wA[1]*tau)))
    eC=I.hi(wC[1]*cap_err)
    # (1+z)/d-1=-s_x + (tau+s_x(d-1))/d, where s_x=(x-z)/2.
    di=I.lo(-sc[1]-eC),I.hi(-sc[0]+eC)
    fl=I.lo(sc[0]-eC),I.hi(sc[1]+eC)
    return valid,(wA,wC,ai,di,fl)


class Integral:
    def __init__(self):
        self.values=[(0.,0.) for _ in range(5)]
        self.mass=Q(0)
        self.invalid=0

    def append(self,packet,ix,weight,M):
        if not len(ix):
            return
        I=M.I
        good,fields=packet
        self.mass+=weight*len(ix)
        ok=good[ix]
        self.invalid+=int(len(ok)-np.count_nonzero(ok))
        inds=ix[ok]
        if not len(inds):
            return
        for j,scalar in enumerate(fields):
            l,h=(np.broadcast_to(q,good.shape)[inds] for q in scalar)
            absolute=float(np.maximum(abs(l),abs(h)).sum())
            # These are actual Numpy summands with less than 1e6 terms per angular row.
            error=I.hi(absolute*(4e-12+len(inds)*3e-16)+1e-280)
            summed=I.lo(l.sum()-error),I.hi(h.sum()+error)
            self.values[j]=I.add(self.values[j],I.mult(summed,M.qbox(weight)))

    def finish(self,unresolved,whole,I):
        mass=self.mass+unresolved.mass
        if whole and mass!=1:
            raise ArithmeticError(("The moment boxes do not partition the whole canonical cylinder",str(mass)))
        missing=self.invalid+unresolved.invalid
        if not whole or missing:
            return dict(whole=whole,mass=str(mass),missing_positive_determinant_cells=missing)
        a,c,da,du,dq=[I.add(x,y) for x,y in zip(self.values,unresolved.values)]
        if a[0]<=0 or c[0]<=0:
            raise ArithmeticError("Integral reference weights lack a positive lower bound")
        ar=I.div(da,a)
        uu=I.div(du,c)
        qq=I.div(dq,c)
        bounds=[max(0.,float(ar[0]),-float(ar[1]))]
        for v in (uu,qq):
            r=I.hi(1+v[1])
            if r<=0:
                raise ArithmeticError("A positive quadrant of the Dirichlet principle vanished")
            if r<1:
                square=I.hi(r*r)
                bounds.append(max(0.,float(I.lo(I.lo(1-square)/I.hi(1+square)))))
            else:
                bounds.append(0.)
        return dict(whole=True,mass="1",area_relative=list(ar),radial_dirichlet_relative=list(uu),
                    unit_flux_relative=list(qq),reference_area_density=list(a),reference_conformal_weight=list(c),
                    all_rim_marking_physical_error_lower=max(bounds),separate_lower_bounds=bounds)
