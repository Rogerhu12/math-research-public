"""Directed diameter of a conformal image from refined periodic quintic control points."""
import numpy as np
from flint import arb
from forward_bounds import I,mob,radius,integer_diameter,isum

def refine_axis(X,axis):
    # The centered degree-five cardinal refinement mask is C(6,j)/32.
    left=X.roll(1,axis);right=X.roll(-1,axis);far=X.roll(-2,axis)
    even=(6*left+20*X+6*right)/32
    odd=(left+15*X+15*right+far)/32
    shape=list(X.l.shape);shape[axis]*=2
    lo=np.empty(shape);hi=np.empty(shape)
    idx=[slice(None)]*len(shape);idx[axis]=slice(0,None,2);ii=tuple(idx)
    lo[ii]=even.l;hi[ii]=even.h;idx[axis]=slice(1,None,2);ii=tuple(idx)
    lo[ii]=odd.l;hi[ii]=odd.h
    return I(lo,hi)

def radius_of_cage(P,b,den,previous,levels=(2,3,4)):
    X=I(P/den);bb=isum(b[k].sq() for k in range(3))
    span=I(np.sqrt(3.0)+1.e-12)*float(np.max(abs(P)))/den
    # A direct pole bound and the separate concavity guard are checked on the
    # whole raw control hull, including interpolation and all future refinements.
    B=arb(0)
    for j in range(3):B+=arb(float(b[j].mag()))**2
    vmax=arb(float(span.h))
    if not B.sqrt()*vmax<1:raise ArithmeticError('pole on control hull')
    wmax=(1+B.sqrt()*vmax)**2
    best=arb(previous).upper();rows=[]
    for k in range(1,max(levels)+1):
        X=refine_axis(refine_axis(X,0),1)
        if k not in levels:continue
        lower=X.l.reshape(-1,3);upper=X.h.reshape(-1,3)
        scale=2**26;rounded=[];delta=0.
        for i in range(0,len(lower),4096):
            Z=mob(I(lower[i:i+4096],upper[i:i+4096]),b)
            q=np.rint((Z.l+Z.h)*(.5*scale)).astype(np.int64)
            delta=max(delta,radius(Z-I(q)/scale));rounded.append(q)
        d,v=integer_diameter(np.vstack(rounded));cap=(arb(int(d)).sqrt()/scale+2*arb(delta)).upper()
        # For fixed y the Hessian in x of |x-y|² - D² w(x)w(y) is
        # 2(1-D²|b|²w(y)) I. Separate convexity transfers the finite maximum.
        if not cap**2*B*wmax<1:raise ArithmeticError('separate convexity cutoff')
        if cap<best:best=cap
        rows.append(dict(refinement=k,shape=list(X.l.shape[:2]),cells=len(lower),visits=v,squared=d,
                         rounding=delta,cap=str(cap),convex_slack=str((1-cap**2*B*wmax).lower())))
        print('true conformal diameter from all refined world controls',rows[-1],flush=True)
    return best,rows
