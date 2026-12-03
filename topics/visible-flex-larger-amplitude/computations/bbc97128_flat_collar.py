"""A true cylindrical polar collar with a flat-to-all-orders shoulder onset.

The collar width and the smooth transition width use physical meridian length.
The spline for sigma and the chosen physical widths belong to the metric.
The P basis can subsequently be refined without changing them.
"""
from math import comb, factorial
import numpy as np
from scipy.special import expit


def activation(t, L, width, transition, order):
    """Physical d-derivatives of A and 1-A, with d=L*(1-t)."""
    if not (L > 0 and width > 0 and transition > 0 and width+transition < L):
        raise ValueError("the physical collar and transition must end before the mirror waist")
    d = L * (1-np.atleast_1d(np.asarray(t, dtype=float)))
    x = (d-width)/transition
    A = np.zeros((order+1, *x.shape))
    H = np.zeros_like(A)
    A[0] = x >= 1
    H[0] = x <= 0
    ix = (x > 0) & (x < 1)
    if not np.any(ix):
        return A, H
    q = x[ix]
    logit = 1/(1-q)-1/q
    av, hv = expit(logit), expit(-logit)
    A[0][ix], H[0][ix] = av, hv
    # Taylor-series recurrence for A'=A(1-A)*logit'(q). Both zeroth weights
    # are computed independently, including on the exponentially small side.
    active = (av > 0) & (hv > 0)
    if not active.any():
        return A, H
    q = q[active]
    aa, hh = [av[active]], [hv[active]]
    terms = [None]+[((-1.)**(j+1)/q**(j+1)+1/(1-q)**(j+1)) for j in range(1,order+1)]
    for j in range(1,order+1):
        total = np.zeros_like(q)
        for k in range(1,j+1):
            product = sum(aa[i]*hh[j-k-i] for i in range(j-k+1))
            total += k*terms[k]*product
        aa.append(total/j)
        hh.append(-aa[j])
        row = np.zeros_like(av)
        row[active] = factorial(j)*aa[j]/transition**j
        A[j][ix], H[j][ix] = row, -row
    return A, H


class FlatRadius:
    """Replace State.rs by this callable for a metric serialized in this basis."""
    def __init__(self, sigma, L, rho, width, transition):
        self.sigma, self.L, self.rho = sigma, L, rho
        self.width, self.transition = width, transition

    def __call__(self, t, derivative=0):
        x = np.atleast_1d(t)
        a, h = activation(x, self.L, self.width, self.transition, derivative)
        rc = self.rho+self.L*(1-x)
        ans = np.zeros_like(x, dtype=float)
        for j in range(derivative+1):
            k = derivative-j
            scale = comb(derivative,j)*(-self.L)**j
            raw = self.sigma(x,k) if k <= self.sigma.k else np.zeros_like(x)
            cyl = rc if k == 0 else (-self.L if k == 1 else 0.)
            ans += scale*(a[j]*raw+h[j]*cyl)
        return ans[0] if np.ndim(t)==0 else ans


def _weighted(jets, mask, slots):
    """Multiply a field of t,u jets by a purely radial mask."""
    n = np.ndim(jets)-2
    a, at, att = [v.reshape((-1,)+(1,)*n) for v in mask]
    if slots == 3:
        f, ft, ftt = jets
        return np.stack((a*f,a*ft+at*f,a*ftt+2*at*ft+att*f))
    f, ft, fu, ftt, ftu, fuu = jets
    return np.stack((a*f,a*ft+at*f,a*fu,a*ftt+2*at*ft+att*f,a*ftu+at*fu,a*fuu))


def true_cylinder(t, u, L, cap, p):
    """Absolute P jets and their log L and axial pole-position derivatives."""
    d = L*(1-np.atleast_1d(t))[:,None]
    r = cap.rho+d
    c, s = np.cos(u)[None,:],np.sin(u)[None,:]
    z = r*c
    J, _, _, theta, k = cap.values(z)
    f,h = J[0],z+J[2]
    st,ct = np.sin(theta),np.cos(theta)
    ramp = np.clip((abs(z)-cap.eta)/cap.ramp,0.,1.)
    kz = -cap.c*30*ramp**2*(1-ramp)**2*np.sign(z)/cap.ramp
    tangent = (p+f)*st+h*ct
    support = (p+f)*ct-h*st
    b1,b2,b3 = tangent-z,k*support,kz*support-k*k*tangent
    P = ((p+f)**2+(r*s)**2+h**2)/2
    Pd = r+b1*c
    Pu = -b1*r*s
    Pdd = 1+b2*c*c
    Pdu = -b2*r*c*s-b1*s
    Puu = b2*(r*s)**2-b1*r*c
    Pddd = b3*c**3
    Pddu = -b3*r*c*c*s-2*b2*c*s
    Pduu = b3*c*(r*s)**2+2*b2*r*s*s-b2*r*c*c-b1*c
    jets = np.stack((P,-L*Pd,Pu,L**2*Pdd,-L*Pdu,Puu))
    logL = np.stack((d*Pd,-L*(Pd+d*Pdd),d*Pdu,
                     L**2*(2*Pdd+d*Pddd),-L*(Pdu+d*Pddu),d*Pduu))
    zt,zu = -L*c,-r*s
    pole = np.stack((p+f,st*zt,st*zu,k*ct*zt**2,k*ct*zt*zu+st*L*s,k*ct*zu**2-st*z))
    return tuple(v.reshape(6,-1) for v in (jets,logL,pole))


def blend(t, u, L, cap, p, width, transition, P, radial, dP=None, dr=None, dL=None, dpole=None):
    """Blend actual cylinder jets with free spline jets and their full Jacobian.

    P,radial have the Model.fields layout (6,N),(3,N). dP,dr are the
    corresponding free-body Jacobians with the last parameter axis; dL,dpole
    are physical, e.g. dL[-1]=L for a log-length variable. Returns applied
    P,r,dP,dr. The input coefficient fields must be evaluated before the
    hard waist constraints, or consistently use already-projected derivatives.
    """
    t,u = np.atleast_1d(t),np.atleast_1d(u)
    n = len(u)
    d = L*(1-t)
    ad,hd = activation(t,L,width,transition,3)
    def tmask(g):
        return np.stack([np.repeat((-L)**j*g[j],n) for j in range(3)])
    a,h = tmask(ad),tmask(hd)
    al = np.stack([np.repeat((-L)**j*(j*ad[j]+d*ad[j+1]),n) for j in range(3)])
    P = np.asarray(P).reshape(6,-1)
    radial = np.asarray(radial).reshape(3,-1)
    # The non-analytic cylindrical profile is only needed in its active collar.
    active = d < (width+transition)
    i = np.repeat(active,n)
    cyl = np.zeros_like(P);cylL=np.zeros_like(P);cylp=np.zeros_like(P)
    if active.any():
        cyl[:,i],cylL[:,i],cylp[:,i]=true_cylinder(t[active],u,L,cap,p)
    rc=np.stack((np.repeat(cap.rho+d,n),np.full(len(i),-L),np.zeros(len(i))))
    rL=np.stack((np.repeat(d,n),np.full(len(i),-L),np.zeros(len(i))))
    actualP = _weighted(P,a,6)+_weighted(cyl,h,6)
    actualr = _weighted(radial,a,3)+_weighted(rc,h,3)
    if dP is None and dr is None and dL is None and dpole is None:
        return actualP,actualr,None,None
    if any(j is None for j in (dP,dr,dL,dpole)):
        raise ValueError("supply all derivative inputs, including an explicit zero dpole if fixed")
    dl = np.asarray(dL)/L
    dpole = np.asarray(dpole)
    slopeP=_weighted(P-cyl,al,6)+_weighted(cylL,h,6)
    sloper=_weighted(radial-rc,al,3)+_weighted(rL,h,3)
    outP=_weighted(dP,a,6)+slopeP[:,:,None]*dl+_weighted(cylp,h,6)[:,:,None]*dpole
    outr=_weighted(dr,a,3)+sloper[:,:,None]*dl
    return actualP,actualr,outP,outr

def diagnose(state, width, transition):
    """Evaluate one already serialized unactivated bridge as the design input."""
    L=state.L;p=state.p;cap=state.cap
    t=np.unique(np.r_[np.linspace(0.,1.,181),1-width/L,1-(width+transition)/L,
                      1-(width+np.linspace(0,1,51)*transition)/L])
    u=np.linspace(0.,np.pi/2,73)
    P=state.fields(t,u)
    r=np.stack([np.repeat(state.rs(t,j),len(u)) for j in range(3)])
    pp,rr,_,_=blend(t,u,L,cap,p,width,transition,P,r)
    rf=FlatRadius(state.rs,L,cap.rho,width,transition)
    rcheck=max(np.max(abs(rf(t,j)-rr[j].reshape(len(t),len(u))[:,0])) for j in range(3))
    W2=2*pp[0]-(pp[1]/L)**2-(pp[2]/rr[0])**2
    tc=1-width/L
    cylinder,_,_=true_cylinder(t[t>=tc],u,L,cap,p)
    mask=np.repeat(t>=tc,len(u))
    # Derivative check for the newly added mask, cylinder and free coefficients,
    # including the dependence of all effective basis functions on log L.
    st=t[::7];su=u[::8];N=len(st)*len(su)
    g=state.fields(st,su);r0=np.stack([np.repeat(state.rs(st,i),len(su)) for i in range(3)])
    rng=np.random.default_rng(4365);dg=np.zeros((6,N,3));dr=np.zeros((3,N,3))
    dg[:,:,2]=.02*rng.normal(size=g.shape);dr[:,:,2]=.03*rng.normal(size=r0.shape)
    dp=np.array([0.,1.,0.]);dL=np.array([L,0.,0.])
    _,_,jg,jr=blend(st,su,L,cap,p,width,transition,g,r0,dg,dr,dL,dp)
    step=3e-7
    errors=[]
    for j in range(3):
        vals=[]
        for z in [-step,step]:
            vals.append(blend(st,su,L*np.exp(z*dL[j]/L),cap,p+z*dp[j],width,transition,
                              g+z*dg[:,:,j],r0+z*dr[:,:,j])[:2])
        errs=[]
        for i,expr in enumerate((jg,jr)):
            fd=(vals[1][i]-vals[0][i])/(2*step)
            errs.append(float(np.max(abs(fd-expr[:,:,j]))/max(1.,abs(fd).max())))
        errors.append(errs)
    if max(max(a) for a in errors)>5e-6 or rcheck>5e-12:
        raise ArithmeticError(f"flat collar derivative or profile mismatch: {errors}, {rcheck}")
    return dict(width=width,transition=transition,source_metric_id=state.metric_id,L=L,p=p,
                intrinsic_outer_radius=cap.rho+width,mean_radius_free_minus_cylinder_at_turn_on=float(state.rs(tc)-cap.rho-width),
                radial_profile_crosscheck=float(rcheck),cylinder_six_jet_roundoff=float(abs(pp[:,mask]-cylinder).max()),
                sample_min_W2=float(W2.min()),sample_max_R=float(np.sqrt(2*pp[0].max())),
                K_range=[float((-rr[2]/(L*L*rr[0])).min()),float((-rr[2]/(L*L*rr[0])).max())],
                Jacobian_relative_errors_logL_p_free=errors)


if __name__=="__main__":
    import argparse
    import json
    from bbc97128_whole_potential import State
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("unactivated_state")
    parser.add_argument("--width",type=float,default=.06)
    parser.add_argument("--transition",type=float,default=.20)
    args=parser.parse_args()
    print(json.dumps(diagnose(State(args.unactivated_state),args.width,args.transition)),flush=True)
