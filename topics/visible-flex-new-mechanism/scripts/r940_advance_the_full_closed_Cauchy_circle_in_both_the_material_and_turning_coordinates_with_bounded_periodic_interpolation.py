"""Continue the known whole periodic Cauchy data into the newly chosen outer metric in a common mass coordinate."""
import json
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from flint import arb,ctx
from joined_material import member
from physical_saddle_shoulder import TrueShoulderMetric,intrinsic_controls
from shoulder_radial_selection import directed_shoulder
from curvature_radial_weight import controls,diff_controls,exact_double
from true_radial_curvature import exact,interval,low,high


def radial(g,z):
    u=np.exp(-2*z);a=g.cap_a(u);ap=2*g.g/(1+g.g*u)+g.basis(u,1)@g.coeff
    app=-2*(g.g/(1+g.g*u))**2+g.basis(u,2)@g.coeff
    J=np.sqrt(u)*np.exp(a/2);jp=-(1+u*ap)/g.R
    K=-2*np.exp(-a)*(ap+u*app)/g.R**2
    return J,jp/J,K


def periodic_primitive(values):
    """Periodic trapezoidal primitive of values minus their mean, starting at zero."""
    v=values-values.mean()
    return np.r_[0.,np.cumsum((v[:-1]+v[1:])*.5/len(v))]


def harmonic_slopes(values):
    forward=np.roll(values,-1)-values
    back=np.roll(forward,1)
    grad=np.zeros_like(values)
    ok=forward*back>0.
    grad[ok]=2*forward[ok]*back[ok]/(forward[ok]+back[ok])
    return grad


def sample(values,slopes,x):
    z=np.remainder(x,1.)*len(values)
    j=np.floor(z).astype(np.int64)
    t=z-j
    k=(j+1)%len(values)
    j%=len(values)
    left=values[j];right=values[k]
    # The harmonic-mean periodic Hermite interpolant stays within the adjacent values.
    return left+t*(slopes[j]+t*(3*(right-left)-2*slopes[j]-slopes[k]+t*(2*(left-right)+slopes[j]+slopes[k])))


def endpoints(raw,g,n,chart):
    with np.load(raw) as z:
        row=int(np.flatnonzero(abs(z['levels']-.43)<1e-9)[0])
        s=z['material_s'];P=float(z['period'])
        k,m,_=z['inward_orthonormal_shape'][row].T
        J,jp=z['metric_J_Jp'][row];err=z['angular_derivative_errors'][row]
    j0,h0,k0=radial(g,0.)
    assert min(k)>0 and abs(j0-J)<3e-12 and abs(jp-J*h0)<3e-12 and abs(k0+(.12*.43)**2)<1e-11
    assert np.max(abs(s-P*np.arange(len(s))/len(s)))<2e-10
    rho=J*k
    M=P*rho.mean()
    if chart=='mass':
        y=P*(rho.mean()*np.arange(len(k))/len(k)+periodic_primitive(rho))
        assert min(np.diff(np.r_[y,M]))>0.
        coordinates=y/M
    else:
        coordinates=s/P
    uniform=np.arange(n)/n
    def reconstruct(value):
        # Extend to two neighboring source nodes at both ends for identical periodic slopes.
        grid=np.r_[coordinates[-2:]-1,coordinates,coordinates[:2]+1]
        vec=np.r_[value[-2:],value,value[:2]]
        return PchipInterpolator(grid,vec)(uniform)
    p,q=reconstruct(1/k),reconstruct(m/k)
    before=(float(min(k)),float(max(k)),float(min(p)),float(max(p)),float(max(abs(q))))
    assert min(p)>0
    return P,M,p,q,err.tolist(),before


def speeds(P,chart,M,plus,minus,d,J,h):
    if chart=='material':
        return -minus/(P*J),-plus/(P*J)
    drift=h*periodic_primitive(plus*minus)
    return drift+d/M,drift-d/M


def advance(g,P,chart,x,p,q,M,z,step):
    # Freeze d at the midpoint for this single step. The unknowns returned are p,q,
    # so no derivative of sqrt(-K) or extrapolation through the zero of K is used.
    J,h,K=radial(g,z+step*.5)
    d=np.sqrt(max(-K,1e-30));length=g.R*J*step
    plus=q+d*p;minus=q-d*p
    a,b=speeds(P,chart,M,plus,minus,d,J,h)
    sa,sb=harmonic_slopes(a),harmonic_slopes(b)
    sp,sm=harmonic_slopes(plus),harmonic_slopes(minus)
    xp=x-.5*length*a;xm=x-.5*length*b
    af,bf=sample(a,sa,xp),sample(b,sb,xm)
    rp=sample(plus,sp,x-length*af);rm=sample(minus,sm,x-length*bf)
    p1,m1=sample(plus,sp,xp),sample(minus,sm,xp)
    p2,m2=sample(plus,sp,xm),sample(minus,sm,xm)
    rplus=rp-length*h*m1*(1+p1*p1)
    rminus=rm-length*h*p2*(1+m2*m2)
    pn=(rplus-rminus)/(2*d);qn=(rplus+rminus)/2
    mnew=(P*J*np.mean(1/pn) if chart=='material' and min(pn)>0 else
          M*np.exp(length*h*np.mean(plus*minus)))
    return pn,qn,mnew


def diagnose(P,chart,x,p,q,M,rr):
    J,h,K=rr
    k=1/p;m=q/p;n=K*p+q*q/p
    kap=(abs(k+n)+np.hypot(k-n,2*m))/2
    if chart=='material':
        s=P*x;turn=P*J*np.mean(k);perr=0.;mixed=P*J*np.mean(m)
    else:
        s=(M/J)*(x*p.mean()+periodic_primitive(p))
        turn=M;perr=float(M*p.mean()/J-P);mixed=M*np.mean(q)
    i=int(np.argmax(kap))
    return dict(max_abs_kappa=float(kap[i]),physical_s_at_max=float(s[i]),min_p=float(p.min()),
        max_p=float(p.max()),max_abs_q=float(abs(q).max()),mass=float(turn),
        period_error=perr,mixed_integral=float(mixed)),s


def propagate(g,raw,old,n,chart,out):
    P,M,p,q,old_err,before=endpoints(raw,g,n,chart)
    x=np.arange(n)/n
    scan=np.linspace(0,2.5,501)
    positive=np.flatnonzero([radial(g,z)[2]>=0 for z in scan])
    assert len(positive) and positive[0]>0
    j=positive[0];stop=brentq(lambda z:radial(g,z)[2],scan[j-1],scan[j],xtol=3e-15)
    stations=np.linspace(0,stop,25)
    start,ss=diagnose(P,chart,x,p,q,M,radial(g,0.))
    print('TRUE_INITIAL_PERIODIC_SHAPE_DATA',chart,old,n,before,start,'angular_derivative_errors',old_err,flush=True)
    history=[dict(z=0.,**start)];states=[[p.copy(),q.copy(),ss.copy()]];z=0.;irow=1;cross=None;failure=None
    steps=0
    while z<stop-1e-14 and steps<50000:
        J,h,K=radial(g,z);d=np.sqrt(max(-K,0.))
        a,b=speeds(P,chart,M,q+d*p,q-d*p,d,J,h)
        vmax=g.R*J*max(abs(a).max(),abs(b).max(),1e-8)
        step=min(.55/(n*vmax),.00030,stations[irow]-z)
        trial=advance(g,P,chart,x,p,q,M,z,step)
        # Small negative p or nonfinite data is recorded before any further iteration.
        pn,qn,mn=trial
        if not np.isfinite(pn).all() or not np.isfinite(qn).all() or min(pn)<=0:
            failure=dict(z=float(z),step=float(step),trial_min_p=float(np.nanmin(pn)),
                         trial_max_abs_q=float(np.nanmax(abs(qn))));break
        p,q,M=pn,qn,mn;z+=step;steps+=1
        val,ss=diagnose(P,chart,x,p,q,M,radial(g,z))
        if cross is None and val['max_abs_kappa']>1/.935:
            cross=dict(z=float(z),cap_u=float(np.exp(-2*z)),**val)
        if z>=stations[irow]-2e-14:
            history.append(dict(z=float(z),**val));states.append([p.copy(),q.copy(),ss.copy()]);irow+=1
        if val['max_abs_kappa']>8:
            failure=dict(z=float(z),stopped_after_large_finite_curvature=val['max_abs_kappa']);break
    report=dict(source_nodes=old,grid=n,chart=chart,zero_z=float(stop),endpoint_z=float(z),
        steps=steps,first_focal_crossing=cross,initial=start,final=diagnose(P,chart,x,p,q,M,radial(g,z))[0],
        complete=bool(z>=stop-2e-14),numerical_stop=failure,old_angular_derivative_errors=old_err)
    name=f'new-outer-negative-shoulder-{chart}-{n}'
    np.savez_compressed(out/(name+'.npz'),coordinate=x,p=p,q=q,M=M,material_s=ss,
                        z=z,stations=np.array([v['z'] for v in history]),state_history=np.asarray(states),period=P)
    (out/(name+'.json')).write_text(json.dumps(dict(report=report,history=history)))
    print('NEW_PERIODIC_CAUCHY_FIELD_IN_PHYSICAL_COORDINATE',json.dumps(report),flush=True)
    return report


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as data:
        g=TrueShoulderMetric();g.coeff[g.free]=data['coeff'][g.free]
    signed=member(root/str(cfg['prior_certificate']),'true-end-of-shoulder-angular-Codazzi-bounds.json')
    cert=json.loads(signed.read_text());assert cert['boxes']==32790 and cert['min_full_and_fullarc_sufficient'][1]>.0436
    print('RETAINED_DIRECTED_END_OF_SHOULDER_BOUND',json.dumps(cert),flush=True)
    for old in (2048,4096):
        raw=member(root/str(cfg['shoulder_bank']),f'complete-nonconstant-curvature-saddle-and-cone-{old}.npz')
        for chart,n in [('material',old),('mass',4*old)]:
            propagate(g,raw,old,n,chart,out)


if __name__=='__main__':main()
