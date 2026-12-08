"""Certify the angular derivative of the unshifted nonlinear transport trial."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from material_terminal_directed import roots

N = 4096
REV = np.array([int(format(i,'012b')[::-1],2) for i in range(N)])
RT = roots(N)

def inverse_grid(pos):
    x = np.zeros((*pos.shape[:-1],N),complex)
    width = pos.shape[-1]
    x[...,:width] = pos
    x[...,N-width+1:] = pos[...,1:][...,::-1].conj()
    x = x[...,REV].copy()
    for i in range(1,13):
        m = 1 << i
        y = x.reshape((*x.shape[:-1],-1,m))
        left = y[...,:m//2].copy()
        right = y[...,m//2:] * RT[::N//m][:m//2]
        y[...,:m//2] = left+right
        y[...,m//2:] = left-right
    return x.real

def pos_norm(z):
    return (2*np.sum(abs(z),axis=-1))*(1+1e-11)+1e-230

def main(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!="d3cd50b4da1bb4b886fbec59c02adcc21055b4b4b2ddcee01c73602ec1407186":
        raise ValueError("different graded physical chart")
    with np.load(path,allow_pickle=False) as f:
        knots,ys,ls,rs = [f[name] for name in ('nodes','p','l','r')]
    if ys.shape!=(8768,257) or ls.shape!=(8767,257) or rs.shape!=ls.shape or np.min(np.diff(knots))<=0:
        raise ValueError("different radial clock or Fourier order")
    freq = np.arange(257)
    lo,hi,second=float("inf"),0.,0.
    intm=0.
    # The whole cubic and its derivative are convex sums of these controls.
    for first in range(0,len(ls),12):
        end=min(first+12,len(ls))
        l=ys[first:end];r=ys[first+1:end+1];h=np.diff(knots[first:end+1])
        lc=h[:,None]*ls[first:end]/3; rc=h[:,None]*rs[first:end]/3
        bz=np.stack((l,l+lc,r-rc,r),axis=1)
        base=pos_norm(l)+pos_norm(r)+pos_norm(lc)+pos_norm(rc)
        arithmetic=3e-12*(1+base)
        dz=bz*(1j*freq)
        dgrid=1+inverse_grid(dz)
        # A global extremum on a circle has zero first derivative. Apply
        # Taylor to the nearest grid point. The third derivative of g is
        # bounded on every Bezier control, so the conclusion is joint in time.
        err=(pos_norm(bz*freq**3)+arithmetic[:,None]*256**3)*(.5*(3.141593/N)**2)
        err+=arithmetic[:,None]*256+3e-12*(1+pos_norm(dz))
        lo=min(lo,float(np.min(np.min(dgrid,axis=-1)-err)))
        hi=max(hi,float(np.max(np.max(dgrid,axis=-1)+err)))
        second=max(second,float(np.max(pos_norm(bz*freq**2)+arithmetic[:,None]*256**2)))
        # Integral of material-time derivative on the .015 contour.
        # exp(.015*256)<47; no floating exponential enters the upper bound.
        db=3*np.diff(bz,axis=1)
        ut=47*(np.max(pos_norm(db),axis=1)+6*arithmetic)
        ux=1+47*(np.max(pos_norm(dz),axis=1)+256*arithmetic)
        intm+=float(np.sum(ut+3*55*h*ux))
    intm=intm*(1+2e-9)+1e-10
    if not (lo>.2 and np.isfinite(hi+second+intm)):
        raise ArithmeticError("real characteristic derivative not enclosed")
    # Split residual at N0. The integrated real residual itself is an
    # earlier completed signed certificate. Use true c on the .015 contour.
    N0=3200
    tail=2*1.43e-21*((2*N0+1)+1/.0148)*intm/.0148
    dr=(N0*1.800271e-6+tail)*(1+1e-10)
    log_error=dr/lo*(1+1e-9)
    # exp(d)-1 <= d/(1-d) for 0<=d<1, in both orientations.
    if not 0<log_error<1:
        raise ArithmeticError("unusable reference chart derivative comparison")
    print("TRUE_BASELINE_CHART_DERIVATIVE",json.dumps(dict(bezierLower=lo-1e-11,
        bezierUpper=hi+1e-11,bezierSecond=second*(1+1e-10),analyticResidualIntegral=intm,
        derivativeTail=tail*(1+1e-9),integratedDerivative=dr,relativeLogError=log_error,
        relativeFactorMinusOne=(log_error/(1-log_error))*(1+1e-10),
        scope="reference R497 physical bare chart, every negative material time and angle")))

if __name__=='__main__': main(Path(sys.argv[1]))
