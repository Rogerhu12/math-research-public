"""Couple a true fourth-order eighth harmonic and the seventh-order resonant trace."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from r940_shoot_the_complete_fifth_order_positive_disk_and_mixed_annulus_on_the_certified_airy_sphere import PolarDisk,transport,action
from r940_continue_the_complete_reflected_disk_through_its_fifth_order_load_with_free_turning_positions import geometry

def channels(cap,q,knot,sub,trial8):
    a=cap.a;R=2*a*(1-a*a)/cap.B;h=(1-3*a*a)/(2*a*np.sqrt(1-2*a*a))
    cs=[np.zeros(len(cap.b.ids))];loads=[];heights=[];errs=[];resps=[]
    for j in range(1,8):
        c,k,m,er=cap.particular(j,cs);ls=np.arange(2*j,2,-4,dtype=np.int64)
        ls=ls[ls<=12];A=np.zeros((j+1,2*j+1));B=np.zeros_like(A)
        for s in range(1,j+1):
            for l in range(-s,s+1,2):
                A[s,j+l]=np.mean(k[s]*np.cos(2*l*cap.theta))
                B[s,j+l]=-np.mean(m[s]*np.sin(2*l*cap.theta))
        raw=np.array([[cap.hom[n][1],cap.hom[n][2]] for n in ls]).ravel()
        x=transport(np.r_[R,h,A.ravel(),B.ravel(),raw],knot,q,sub,j,ls)
        y=-2*x[2+A.size:2+2*A.size].reshape(B.shape)[j]
        H={};resp={}
        for i,n in enumerate(ls):
            d=x[2+2*A.size+2*i+1];resp[int(n)]=float(d)
            v=trial8 if j==4 and n==8 else -y[j+n//2]/d
            if j==4 and n==8:rim8=float(y[j+n//2]+v*d)
            c+=v*cap.hom[n][0];H[int(n)]=float(v)
        cs.append(c);heights.append(H);resps.append(resp);errs.append(float(er))
        loads.append(float(y[j+1]) if j%2 else 0.)
    return dict(rim8=rim8,loads=loads,heights=heights,responses=resps,MA=errs,slope=float(x[1]))


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('cfg');ap.add_argument('out',type=Path);ap.add_argument('case',type=int)
    args=ap.parse_args();cfg=json.loads(Path(args.cfg).read_text())
    args.out.mkdir(parents=True,exist_ok=True)
    a,R=cfg['a'],cfg['R'];run=cfg['cases'][args.case];seed=np.array(cfg['q']);d0=np.array(cfg['d'])
    n=len(seed)-1;group=np.arange(n)*6//n;caps={r:PolarDisk(a,R,r,7,N=40) for r in [15,23]}
    lower=np.r_[np.full(n,-2.7),np.full(6,-.7)]
    upper=np.r_[np.full(n,2.7),np.full(6,.75)]
    base=np.r_[seed[1:],np.zeros(6)]
    out=[]

    def parameters(x):
        return np.r_[seed[0],x[:n]],np.r_[0.,np.cumsum(np.diff(d0)*np.exp(x[n:][group]))]

    def price(x,P,sub,verify=False):
        q,d=parameters(x)
        zero=channels(P,q,d,sub,0.)
        one=channels(P,q,d,sub,1.)
        A=zero['rim8'];B=zero['responses'][3][8]
        C=zero['loads'][6];E=one['loads'][6]-C
        det=C*B-A*E
        D,K,sup,fmin,parts=geometry(a,R,d,q,sub)
        losses=[zero['slope'],zero['loads'][0],zero['loads'][2],zero['loads'][4]]
        rec=dict(q=q.tolist(),d=d.tolist(),action=action(d,q),four=losses,A8=A,B8=B,A7=C,B7=E,det=det,
                 normalized_det=det/max(abs(E),abs(B),1.),
                 seventh_if_regular=det/B if abs(B)>1.e-10 else None,D=D,kmax=K,focal=D*K/10,
                 support=sup,polar_error=zero['MA'],sub=sub)
        if verify:
            half=channels(P,q,d,sub,-.5)
            rec['affine_residual']=[half['rim8']-A+.5*B,half['loads'][6]-C+.5*E]
        return rec,parts*D/10

    def save(label,x):
        for radial,sub in [(15,17),(23,52)]:
            row,unused=price(x,caps[radial],sub,True)
            row.update(label=label,a=a,radial=radial)
            out.append(row)
            (args.out/'summary.json').write_text(json.dumps(out,indent=2))
            print('FULL_COUPLED_EIGHTH_AND_SEVENTH',json.dumps(row),flush=True)
        return row

    z=save('new_eighth_channel_on_the_actual_wider_fifth_root',base)
    scale=max(abs(z['B8']),10.);last=base.copy();best=(abs(z['normalized_det']),last.copy())
    for target in run['sweep']+[None]:
        if target is None:last=best[1]
        origin=last.copy()
        def fun(x):
            row,focal=price(x,caps[15],17)
            base_eq=np.array(row['four'])/np.array([.025,.025,.1,.4])
            if run['fix_action']:
                base_eq=np.r_[base_eq,(row['action']-2*np.pi/13)/.025]
            transfer=row['B8']/scale-target if target is not None else row['normalized_det']
            return np.r_[base_eq,transfer,6*np.maximum(0.,focal-run['cap_ratio']),
                         6*np.maximum(row['D']/10+.04-row['support'],0),1e-5*(x-origin)]
        opt=least_squares(fun,last,bounds=(lower,upper),x_scale='jac',max_nfev=run['iterations'],
                          ftol=3e-10,xtol=3e-10,gtol=3e-10)
        z=save('regular_eighth_response_'+str(target) if target is not None else 'joint_sixth_equation',opt.x)
        if max(abs(x) for x in z['four'])<.002 and z['focal']<run['cap_ratio']+.004:
            last=opt.x.copy()
            score=abs(z['normalized_det'])
            if score<best[0]:best=(score,last.copy())


if __name__=='__main__':
    main()
