"""Continue an actual meridian while keeping the three lower reflection conditions."""
import argparse,json
from pathlib import Path
import numpy as np
from numba import njit
from scipy.optimize import least_squares
from r940_shoot_the_complete_fifth_order_positive_disk_and_mixed_annulus_on_the_certified_airy_sphere import PolarDisk,Shoot,action


@njit
def geometry(a,R,knot,q,N):
    B=2*a*(1-a*a)/R
    depth=knot[-1]
    D=0.;curv=0.;support=1e10;fmin=1e10
    for k in range(101):
        r=a*k/100;s=r*r;w=np.sqrt(1-2*s)
        f=2*r*(1-s)/B
        y=depth+2/(3*B)*(w**3-(1-2*a*a)**1.5)
        D=max(D,2*np.hypot(f,y))
        support=min(support,(2*r*w*f+(1-3*s)*y)/(1-s))
        curv=max(curv,B/((1-s)**2*w))
    f=R;h=(1-3*a*a)/(2*a*np.sqrt(1-2*a*a))
    parts=np.zeros(2*len(q)-2)
    for i in range(len(q)-1):
        dx=(knot[i+1]-knot[i])/N
        for j in range(N+1):
            q0=q[i]+(q[i+1]-q[i])*j/N
            den=np.sqrt(1+h*h);y=depth-knot[i]-j*dx
            D=max(D,2*np.hypot(f,y));support=min(support,(f+h*y)/den)
            fmin=min(fmin,f)
            k=max(abs(q0*f)/den**3,1/(max(f,.05)*den))
            curv=max(curv,k);parts[2*i+(j>N//2)]=max(parts[2*i+(j>N//2)],k)
            if j<N:
                dq=(q[i+1]-q[i])/N
                f1,f2=h,q0*f
                g1,g2=h+.5*dx*f2,(q0+.5*dq)*(f+.5*dx*f1)
                h1,h2=h+.5*dx*g2,(q0+.5*dq)*(f+.5*dx*g1)
                l1,l2=h+dx*h2,(q0+dq)*(f+dx*h1)
                f+=dx/6*(f1+2*g1+2*h1+l1)
                h+=dx/6*(f2+2*g2+2*h2+l2)
    return D,curv,support,fmin,parts


def main():
    ap=argparse.ArgumentParser();ap.add_argument('cfg');ap.add_argument('out',type=Path);ap.add_argument('case',type=int)
    args=ap.parse_args();args.out.mkdir(exist_ok=True,parents=True)
    cfg=json.loads(Path(args.cfg).read_text());parent=json.loads(Path(cfg['parent_parameters']).read_text())
    preset=cfg['cases'][args.case];a=preset['a'];R=cfg['R'];fixed_action=preset['fixed_action']
    b=2*a*(1-a*a)/R;w=np.sqrt(1-2*a*a)
    v0=np.array(parent['potential'],float);v0[0]=-(1-a*a)*b/(8*a**3*w**4)/R
    k0=np.array(parent['knots'],float);n=len(v0);nb=6
    which=np.arange(n-1)*nb//(n-1);dw=np.diff(k0)
    cs=PolarDisk(a,R,cfg['radial_order'],5)
    fs=PolarDisk(a,R,cfg['check_radial_order'],5)
    x=np.r_[v0[1:],np.zeros(nb)]
    def design(x):
        v=np.r_[v0[0],x[:n-1]]
        knot=np.r_[0.,np.cumsum(dw*np.exp(x[n-1:][which]))]
        return v,knot
    def full(x,final=False):
        v,knot=design(x);steps=cfg['check_steps'] if final else cfg['steps']
        loads,hs,errs=Shoot(fs if final else cs,knot,steps)(v)
        D,curv,supp,fmin,parts=geometry(a,R,knot,v,steps)
        return loads,[D,curv,D*curv/10,supp,fmin],parts,D,hs,errs
    history=[]
    def checkpoint(name,target,x):
        v,knot=design(x)
        loads,geo,parts,D,hs,errs=full(x,True)
        rec=dict(label=name,case=args.case,a=a,R=R,fixed_action=fixed_action,q=v.tolist(),d=knot.tolist(),requested=target,
                 complete=loads.tolist(),geometry=geo,cap_residual=errs,cap_coefficients=hs)
        print('COMPLETE_LOAD_CONTINUATION',json.dumps(rec),flush=True)
        history.append(rec)
        (args.out/'summary.json').write_text(json.dumps(history,indent=2))
    base=full(x)
    # Raw curvature trace coefficients use the fixed strength of this positive donor.
    t0=base[0][-1]
    targets=([t0] if a!=.55 else [])+[t0*f for f in cfg['target_fractions']]
    low=np.r_[np.full(n-1,-2.5),np.full(nb,-.80)]
    high=np.r_[np.full(n-1,2.5),np.full(nb,.85)]
    if preset['single_turn']:
        low[13:n-1]=.0002;high[:13]=-.0002
    last=x.copy()
    for target in targets:
        def fun(t):
            H,geo,parts,D,hs,e=full(t)
            f,k,s,m5=H[0],H[1],H[2],H[4]
            eq=[f/.08,k/.15,s/.8,(m5-target)/6.]
            if fixed_action:eq.append(H[3]/.12)
            # Include the entire positive donor as well as the mixed extension.
            capcurv=b/((1-a*a)**2*w)
            violations=np.maximum(0.,np.r_[parts,capcurv]*D/10-preset['focal_limit'])
            return np.r_[eq,3*violations,3*max(0.,D*.105-geo[3]),3*max(0.,.8-geo[4])]
        result=least_squares(fun,last,bounds=(low,high),method='trf',jac='2-point',
                             tr_solver='lsmr',x_scale=1.,max_nfev=cfg['max_evaluations'],
                             diff_step=1e-5,gtol=1e-10,ftol=1e-11,xtol=1e-11)
        last=result.x
        checkpoint('complete_new_meridian',target,last)
        if np.linalg.norm(result.fun)>.035 and target!=targets[-1]:break


if __name__=='__main__':main()
