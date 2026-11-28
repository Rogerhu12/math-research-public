"""R773 finite-amplitude Darboux equation and exact first-harmonic balance.

The jets are those of d=u-Z_eta. All values and directional increments may
have complex dtype for an independent complex-step check. Periodic grids are
unshifted material grids. Radial integrals below are external paid quadratures.
"""
import numpy as np


def _terms(r, w, wp, d):
    r, w, wp = (np.asarray(x).reshape(-1, 1) for x in (r, w, wp))
    e = 1 + w*w
    gamma = w*wp/e
    curvature = gamma/(r*e)
    dr, dy = d[1, 0], d[0, 1]
    rr = d[2, 0] - gamma*dr
    yy = d[0, 2] + r*dr/e
    ry = d[1, 1] - dy/r
    g = r*r*dr*dr + e*dy*dy
    linear = (r*w*d[2, 0]+wp*(r*dr+d[0, 2]))/e
    nonlinear = rr*yy - ry*ry + curvature*g
    return r,w,wp,e,gamma,curvature,dr,dy,rr,yy,ry,g,linear,nonlinear


def equation(r, w, wp, d):
    t = _terms(r,w,wp,d)
    return dict(linear=t[-2], quadratic=t[-1], darboux=t[-2]+t[-1])


def derivative(r, w, wp, d, dw, dwp, h):
    """Frechet derivative in any full (height, two material valleys, pose) direction."""
    r,w,wp,e,gamma,kg,dr,dy,rr,yy,ry,g,linear,n = _terms(r,w,wp,d)
    dw, dwp = (np.asarray(x).reshape(-1,1) for x in (dw,dwp))
    de = 2*w*dw
    dg = (dw*wp+w*dwp-gamma*de)/e
    dk = dg/(r*e)-kg*de/e
    lr = h[2,0]-dg*dr-gamma*h[1,0]
    ly = h[0,2]+r*(h[1,0]-dr*de/e)/e
    lm = h[1,1]-h[0,1]/r
    dl = (r*dw*d[2,0]+r*w*h[2,0]+dwp*(r*dr+d[0,2])
          +wp*(r*h[1,0]+h[0,2])-linear*de)/e
    dn = (lr*yy+rr*ly-2*ry*lm+dk*g
          +kg*(2*r*r*dr*h[1,0]+de*dy*dy+2*e*dy*h[0,1]))
    return dict(linear=dl, quadratic=dn, darboux=dl+dn)


def all_modes(values, degree):
    """Return cos and sin coefficients through 2*degree, including every product mode."""
    count = values.shape[1]
    if count < 4*degree+1:
        raise ValueError('Angular multiplication needs at least 4K+1 unshifted points.')
    freq = np.arange(2*degree+1)
    angles = np.arange(count)*(2*np.pi/count)
    a = angles[:,None]*freq[None,:]
    cosine = (2/count)*(values@np.cos(a)); cosine[:,0] /= 2
    sine = (2/count)*(values@np.sin(a)); sine[:,0] = 0
    return np.stack((cosine,sine),axis=-1)


def measured_balance(r,w,wp,d,degree,weights,test,amodes):
    """Truncated interval with two real finite end traces, no implicit omission of either true cap.

    test[i] is the integral of 1/(r^2*w) from a common material reference
    to r[i]. weights is the complete real quadrature row of this interval.
    amodes[j] are fixed test fields (p,p',p'') on the same radial points.
    They may be paid midpoint modes with a nonzero exact differential defect.
    """
    r,w,wp,q,t = (np.asarray(x) for x in (r,w,wp,weights,test))
    if min(r.size,w.size,wp.size,q.size,t.size)!=max(r.size,w.size,wp.size,q.size,t.size):
        raise ValueError('All radial inputs must be on the same physical interval.')
    if np.any(w.real<=0) or np.any(np.diff(r)<=0):
        raise ValueError('Use strictly positive w on an actual increasing interior cut.')
    eq = equation(r,w,wp,d); e = 1+w*w
    n = all_modes(eq['quadratic'],degree); D = all_modes(eq['darboux'],degree)
    z = all_modes(d[0,0],degree); dz = all_modes(d[1,0],degree)
    W = w[:,None]*(r[:,None]*dz[:,1]-z[:,1])
    end = z[-1,1]/r[-1]-z[0,1]/r[0]
    end_tw = t[-1]*W[-1]-t[0]*W[0]
    ie = q*e
    flux_n,flux_d = ie@n[:,1],ie@D[:,1]
    weighted_n,weighted_d = (t*ie)@n[:,1],(t*ie)@D[:,1]
    observed = dict(cut_first_height_over_r_difference=end,cut_tw_difference=end_tw,
                    cut_first_flux_difference=W[-1]-W[0],quadratic_flux=flux_n,
                    actual_darboux_flux=flux_d,quadratic_angle=weighted_n,
                    actual_darboux_angle=weighted_d,
                    quadrature_flux_identity_error=W[-1]-W[0]+flux_n-flux_d,
                    quadrature_angle_identity_error=end-end_tw-weighted_n+weighted_d)
    projections={}
    for j,pdata in amodes.items():
        if j not in (2,3) or j>degree:
            raise ValueError('Expected the two supported actual test modes.')
        p,pr,prr=map(np.asarray,pdata)
        pdef = w*prr+wp*(pr-j*j*p/r)
        boundary=w[:,None]*(p[:,None]*dz[:,j]-pr[:,None]*z[:,j])
        proj_n=(ie*p/r)@n[:,j]; proj_D=(ie*p/r)@D[:,j]
        test_def=(q*pdef)@z[:,j]
        projections[j]=dict(nonlinear=proj_n,darboux=proj_D,actual_test_defect=test_def,
                two_end_boundary=boundary[-1]-boundary[0],
                quadrature_identity_error=proj_D-proj_n-test_def-boundary[-1]+boundary[0])
    return dict(all_darboux_modes=D,all_quadratic_modes=n,first=observed,kernel=projections,
                whole_cap_remainders_included=False,continuous_integrals_enclosed=False)
