from fractions import Fraction
import math


def hyperbolic_quotient(x, order=5):
    """Volume of a radius-R disk divided by pi R², x is k R²."""
    x=Fraction(x)
    if x<0:
        raise ValueError('nonnegative magnitude of lower curvature required')
    t=Fraction(1);s=t
    for j in range(order):
        t=t*x/((2*j+3)*(2*j+4))
        s+=t
    ratio=x/((2*order+3)*(2*order+4))
    if ratio>=1:
        raise ValueError('increase tail order')
    return s,s+t*ratio/(1-ratio)


def growth_gap(k, rho_squared, r0, eps):
    # True patch inj >= rho; rho_squared may be replaced by a smaller value.
    k,rho_squared,r0,eps=map(Fraction,(k,rho_squared,r0,eps))
    V=hyperbolic_quotient(k*rho_squared)
    W=hyperbolic_quotient((1+eps)*rho_squared/(r0*r0))
    return (1-eps)*V[0]-(1+eps)*W[1]


def epsilon_lower_bound(k, R2, r0):
    if growth_gap(k,R2,r0,0)<=0:
        return Fraction(0)
    lo,hi=Fraction(0),Fraction(1,4)
    for j in range(64):
        mid=(lo+hi)/2
        if growth_gap(k,R2,r0,mid)>0:
            lo=mid
        else:
            hi=mid
    return lo


def enclose_patch(model,p,hx,hy,n):
    from forward_bounds import I
    import numpy as np
    ij=np.indices((n,n),dtype=float)
    nxy=np.moveaxis(ij,0,-1).reshape(-1,2)
    step=np.array([hx,hy])
    center=p+(2*nxy+1-n)*(step/n)
    # Exact location is p+(2i+1-n)h/n; all tested hx,hy,n are dyadic.
    # All coordinates lie in [0,1]. 2^-48 encloses rounding in the center.
    rad=float(np.nextafter(max(hx,hy)/n+2**-48,np.inf))
    worst=-np.inf;inverse_ii=np.full(2,-np.inf)
    for j in range(0,len(center),512):
        a,b,c=model.metric(center[j:j+512],rad)
        d=a[0]*c[0]-b[0].sq()
        if np.any(d.l<=0):
            return None
        u=(a[1]/2,b[1]-a[2]/2);v=(a[2]/2,c[1]/2);w=(b[2]-c[1]/2,c[2]/2)
        def bil(x,y):
            return (c[0]*x[0]*y[0]-b[0]*(x[0]*y[1]+x[1]*y[0])+a[0]*x[1]*y[1])/d
        K=(b[4]-(a[5]+c[3])/2+bil(v,v)-bil(u,w))/d
        worst=max(worst,float(np.max(K.h)))
        inverse_ii=np.maximum(inverse_ii,[float(np.max((c[0]/d).h)),float(np.max((a[0]/d).h))])
    R2=min(Fraction(hx)**2/Fraction(float(inverse_ii[0])),Fraction(hy)**2/Fraction(float(inverse_ii[1])))
    return worst,inverse_ii,R2


def main():
    from pathlib import Path
    import json
    import numpy as np
    from actual_negative_curvature import IntrinsicTarget
    path=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    b=np.load(path/'complete-sparse-cartesian-torus-stations-and-shared-positive-tensor.npz')
    ex=np.load(path/'actual-two-dimensional-positive-tensor-curvature-extrema-and-source-sites.npz')
    p=ex['sites'][np.argmin(ex['upper'])]
    r0=Fraction(float(ex['reference_radius_lower']))
    model=IntrinsicTarget(tuple(b['target_shape']),b['frame'],b['target'])
    rows=[];best=Fraction(0)
    for n in (8,16,32,64):
        for sx,sy in ((1,1),(2,1),(1,2),(2,2),(3,2),(3,3),(4,3),(4,4)):
            hx,hy=sx/512,sy/512
            q=enclose_patch(model,p,hx,hy,n)
            if q is None:continue
            k,inv,R2=q
            eps=Fraction(0) if k>=0 or -Fraction(k)<=1/r0**2 else epsilon_lower_bound(-Fraction(k),R2,r0)
            best=max(eps,best)
            rows.append(dict(n=n,halfwidths=[hx,hy],K_upper=k,inverse_diagonal_upper=inv.tolist(),
                             radius_squared_lower=[R2.numerator,R2.denominator],epsilon_rational_lower=[eps.numerator,eps.denominator]))
        print('positive-area intrinsic curvature patch and all-registration-independent metric tolerance',
              n,float(best),flush=True)
        if best>Fraction(11,10_000_000):
            break
    q=dict(source_material=p.tolist(),radius_lower=[r0.numerator,r0.denominator],rows=rows,
           relative_tolerance_lower=[best.numerator,best.denominator],epsilon_display=float(best),
           exceeds_one_ppm=bool(best>Fraction(1,1_000_000)))
    (out/'rigorous-finite-tolerance-curvature-growth-on-the-actual-torus-target.json').write_text(json.dumps(q,indent=2)+'\n')
    print('intrinsic growth finite-tolerance theorem',q['exceeds_one_ppm'],q['epsilon_display'],flush=True)


if __name__=='__main__':main()
