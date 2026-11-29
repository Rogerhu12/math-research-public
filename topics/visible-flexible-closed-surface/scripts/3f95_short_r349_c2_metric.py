"""Fix one positive C2 rotational metric using complete physical endpoint germs.

This target is available only before a new freeze. Reading historical targets
keeps their original value/slope-Hermite rule and their original identities.
The independent seam diagnostic needs only the two native nine-jet tables.
"""
import numpy as np

WIDTH=1.e-4
INNER=1./3.
MEANS=181
DEFINITION="convex-complete-endpoint-germs-181-v1"


def angles():
    return (np.arange(MEANS)+.5)*np.pi/(3*MEANS)


def profile_at_port(ports,d,side):
    end,scale,_,_=d
    if side==0:
        f=float(ports.raw.f)
        return f,float(ports.raw.p),f*float(ports.raw.mu2)
    f,p,fpp=ports.raw.src.metric.profile(np.array([end],dtype=np.longdouble))
    return scale*float(f[0]),float(p[0]),float(fpp[0])/scale


def endpoint_jumps(ports,d):
    """Oriented bridge minus adjoining G_ss and Gaussian curvature at each port.

    These are evaluations at 181 physical angles, rounded to binary64. They are
    diagnostics for the former value/slope-Hermite target, not interval signs.
    Its first two cutoff derivatives vanish at the endpoint, so old G_ss is
    the second derivative of the sampled mean for every possible bridge seed.
    """
    u=angles();end,scale,height,_=d
    sides=(ports.left(u),ports.right(end,scale,height,u))
    result=[]
    for side,Z in enumerate(sides):
        f,p,fpp=profile_at_port(ports,d,side)
        mean_Gss=float(2*np.mean(np.sum(Z[1,1]*Z[1,1]+Z[0,1]*Z[2,1],axis=1)))
        actual_Gss=2*(p*p+f*fpp)
        jump=mean_Gss-actual_Gss
        result.append(dict(side=("incoming","receiving")[side],mean_Gss=mean_Gss,
            adjoining_Gss=actual_Gss,old_Gss_jump=jump,
            old_intrinsic_K_jump=-jump/(2*f*f),new_intrinsic_K_jump=0.,
            adjoining_K=-fpp/f))
    return result


def target(design,ports,d,t,space,x):
    t=np.asarray(t,dtype=float)
    end,scale,height,L=d
    if t.ndim!=1 or np.any(t<0) or np.any(t>1) or L<=2*WIDTH or scale<=0:
        raise ValueError("Endpoint germs require two separate physical neighborhoods")
    ref=design.Field(ports,d,t,angles(),*space)
    means=design.mean_metric(ref,x)
    for side in (0,1):
        dist=L*(t if side==0 else 1-t)
        use=dist<WIDTH
        if not np.any(use):continue
        s=dist[use]
        if side==0:
            f,p,_=profile_at_port(ports,d,0)
            mu=np.sqrt(float(ports.raw.mu2))
            radial=f*np.cosh(mu*s)+p*np.sinh(mu*s)/mu if mu else f+p*s
        else:
            native=(np.longdouble(end)-np.asarray(s,dtype=np.longdouble)/np.longdouble(scale))
            f,_,_=ports.raw.src.metric.profile(native)
            radial=scale*np.asarray(f,dtype=float)
        if not np.all(radial>0):raise ArithmeticError("Nonpositive adjoining metric germ")
        y=np.clip((s/WIDTH-INNER)/(1-INNER),0,1)
        # Stable right-end form of 1 - S5(y), with zero two-jet at y=1.
        w=(1-y)**3*(1+3*y+6*y*y)
        germ=np.stack((np.ones_like(s),radial**2),axis=1)
        means[use]=w[:,None]*germ+(1-w[:,None])*means[use]
    if not np.all(np.isfinite(means)) or np.min(means)<=0:raise ArithmeticError("Invalid frozen C2 metric")
    return means


def audit(design,ports,d,space,x,previous):
    q=np.linspace(0,WIDTH,97)/d[3]
    t=np.unique(np.r_[q,1-q])
    new=target(design,ports,d,t,space,x)
    old=previous(ports,d,t,space,x)
    return dict(definition=DEFINITION,physical_width=WIDTH,inner_fraction=INNER,
        angles=MEANS,old_curvature_jumps=endpoint_jumps(ports,d),
        window_sites=len(t),sampled_max_relative_target_change=float(np.max(abs(new/old-1))),
        sampled_min_positive=float(np.min(new)),new_window_sha=design.arrsha(new),
        previous_window_sha=design.arrsha(old))
