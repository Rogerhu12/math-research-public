"""Direct all-meridian first shape response and the seventh whole-disk reflection equation."""
import argparse
import json
from pathlib import Path

import numpy as np
from numba import njit
from scipy.optimize import least_squares
from r940_shoot_the_complete_fifth_order_positive_disk_and_mixed_annulus_on_the_certified_airy_sphere import PolarDisk,action
from r940_continue_the_complete_reflected_disk_through_its_fifth_order_load_with_free_turning_positions import geometry
from r940_price_finite_phases_and_the_seventh_reflection_load_on_the_fifth_order_closed_meridian import formal


@njit
def largest(k,m,n):
    return .5*(abs(k+n)+np.hypot(k-n,2*m))


@njit
def phase_bound(k,n,dk,dm,dn,t):
    ans=0.
    for i in range(33):
        x=i/16.-1
        # Since both signs of t and the angular half-period are included, this
        # covers the two mirrored physical eigenvectors as well as the off-axis.
        ans=max(ans,largest(k+t*dk*x,t*dm*np.sqrt(max(0.,1-x*x)),n+t*dn*x))
    return ans


@njit
def field(a,R,d,q,sub,t):
    B=2*a*(1-a*a)/R
    f=R;h=(1-3*a*a)/(2*a*np.sqrt(1-2*a*a))
    u=-8*a**3/(3*B);up=-2*a/np.sqrt(1-2*a*a)
    cappeak=0.
    for i in range(101):
        s=(a*i/100.)**2
        den=1-s;w=np.sqrt(1-2*s)
        k=B*w/den**2;n=B/(den**2*w)
        dk=-B/(den*w);dm=-B/(w*den**2);dn=B/(w**3*den)
        cappeak=max(cappeak,phase_bound(k,n,dk,dm,dn,t))
    envelope=np.zeros(2*(len(q)-1)+1)
    envelope[-1]=cappeak
    for i in range(len(d)-1):
        dx=(d[i+1]-d[i])/sub
        for j in range(sub+1):
            Q=q[i]+(q[i+1]-q[i])*j/sub
            w=np.hypot(1,h)
            k=1/(f*w);n=-Q*f/w**3
            dk=3*w*u/f**2;dm=1.5*(up/f-h*u/f**2);dn=3*Q*u/w
            ix=2*i+(j>sub//2)
            envelope[ix]=max(envelope[ix],phase_bound(k,n,dk,dm,dn,t))
            if j==sub:continue
            dq=(q[i+1]-q[i])/sub
            y=np.array([f,h,u,up])
            ab=np.array([h,Q*f,up,-3*Q*u])
            z=y+dx*ab/2
            bb=np.array([z[1],(Q+dq/2)*z[0],z[3],-3*(Q+dq/2)*z[2]])
            z=y+dx*bb/2
            cc=np.array([z[1],(Q+dq/2)*z[0],z[3],-3*(Q+dq/2)*z[2]])
            z=y+dx*cc
            dd=np.array([z[1],(Q+dq)*z[0],z[3],-3*(Q+dq)*z[2]])
            f,h,u,up=y+dx*(ab+2*bb+2*cc+dd)/6
    return envelope,u,up


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('cfg')
    ap.add_argument('out',type=Path)
    ap.add_argument('case',type=int)
    args=ap.parse_args()
    cfg=json.loads(Path(args.cfg).read_text())
    a,R=cfg['a'],cfg['R'];T=cfg['cases'][args.case]
    seed=np.array(cfg['q']);widths=np.diff(cfg['d']);n=len(widths);grp=np.arange(n)*6//n
    lower=np.r_[np.full(n,-2.1),np.full(6,-.7)]
    upper=np.r_[np.full(n,2.1),np.full(6,.7)]
    base=np.r_[seed[1:],np.zeros(6)];last=base.copy()
    cap=PolarDisk(a,R,15,7,N=40);fine=PolarDisk(a,R,23,7,N=48)
    args.out.mkdir(parents=True,exist_ok=True);out=[]

    def price(x,cap,sub,t):
        q=np.r_[seed[0],x[:n]]
        d=np.r_[0.,np.cumsum(widths*np.exp(x[n:][grp]))]
        y=formal(cap,q,d,sub)
        D,k,supp,fmin,unused=geometry(a,R,d,q,sub)
        shape,u,up=field(a,R,d,q,sub,t)
        eq=np.array([y['slope'],y['loads'][0],y['loads'][2],action(d,q)-2*np.pi/13,y['loads'][4],y['loads'][6]])
        return q,d,eq,D,k,supp,fmin,D*shape/10,u,up,y

    for target in T['targets']:
        t=T['t']
        old=last.copy()
        def fn(x):
            q,d,eq,D,k,supp,fmin,shape,u,up,y=price(x,cap,17,t)
            return np.r_[eq/np.array([.03,.03,.1,.04,.5,30.]),10*np.maximum(shape-target,0),
                         8*np.maximum([D/10+.06-supp,1.25-fmin],0),.00002*(x-old)]
        opt=least_squares(fn,old,bounds=(lower,upper),x_scale='jac',max_nfev=T['max_nfev'],
                          ftol=3e-9,xtol=3e-9,gtol=3e-9)
        for P,step in [(cap,17),(fine,50)]:
            q,d,e,D,k,supp,fmin,shape,u,up,y=price(opt.x,P,step,t)
            rec=dict(t=t,target=target,steps=step,q=q.tolist(),d=d.tolist(),loads=e.tolist(),D=D,
                     ratio=D*k/10,support=supp,rim_U=u,rim_Uprime=up,
                     predicted_full_ratio=max(shape),linear_two_phase_material=2*t*abs(u)/D,
                     max_polar_residual=max(y['MA']),nfev=opt.nfev)
            out.append(rec)
            print('FULL_FIRST_SHAPE_AND_SEVENTH_REFLECTION_SYSTEM',json.dumps(rec),flush=True)
            (args.out/'summary.json').write_text(json.dumps(out,indent=2))
        if abs(e[-1])<.1 and np.max(abs(e[:-1]))<.005:
            last=opt.x.copy()


if __name__=='__main__':
    main()
