"""Build a three-turn physical meridian with two separated even-mode phase gaps."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from scipy.linalg import qr
from r940_shoot_the_complete_fifth_order_positive_disk_and_mixed_annulus_on_the_certified_airy_sphere import PolarDisk,Shoot
from r940_continue_the_complete_reflected_disk_through_its_fifth_order_load_with_free_turning_positions import geometry


def windows(d,q):
    out=[]
    curr=0.
    for h,a,b in zip(np.diff(d),q[:-1],q[1:]):
        if a>0 and b>0:
            sa,sb=np.sqrt(a),np.sqrt(b)
            curr+=2*h*(a+sa*sb+b)/(3*(sa+sb))
        elif a<0 and b>0:curr+=2*h*b**1.5/(3*(b-a))
        elif a>0 and b<0:
            curr+=2*h*a**1.5/(3*(a-b));out.append(curr);curr=0.
    if q[-1]>0:out.append(curr)
    if len(out)!=2:raise ValueError('the prescribed two positive intervals changed')
    return np.array(out)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('cfg');ap.add_argument('out',type=Path)
    args=ap.parse_args();cfg=json.loads(Path(args.cfg).read_text())
    args.out.mkdir(parents=True,exist_ok=True)
    q0=np.array(cfg['q']);d0=np.array(cfg['d']);a=cfg['a'];R=cfg['R']
    n=len(q0)-1;idx=np.arange(n)*6//n
    cap=PolarDisk(a,R,17,5);fine=PolarDisk(a,R,23,5)
    start=np.r_[q0[1:],np.zeros(6)]
    lo=np.r_[np.where(q0[1:]<0,-2.5,.00004),np.full(6,-.6)]
    hi=np.r_[np.where(q0[1:]<0,-.00004,2.5),np.full(6,.6)]
    target=np.pi*np.array([.1,.05]);out=[]
    def evaluate(x,cap,steps):
        q=np.r_[q0[0],x[:n]]
        d=np.r_[0.,np.cumsum(np.diff(d0)*np.exp(x[n:][idx]))]
        ls,hs,ma=Shoot(cap,d,steps)(q)
        act=windows(d,q)
        vals=np.r_[ls[0:3],act-target,ls[4]]
        D,K,supp,fmin,parts=geometry(a,R,d,q,steps)
        return q,d,vals,D,K,supp,D*parts/10,hs,ma
    def fun(x):
        q,d,e,D,K,S,parts,hs,ma=evaluate(x,cap,22)
        return np.r_[e/np.array([.04,.04,.1,.03,.03,.6]),8*np.maximum(parts-.87,0.),
                     8*max(0.,D/10+.08-S),.000015*(x-start)]
    best=least_squares(fun,start,bounds=(lo,hi),max_nfev=85,x_scale='jac',xtol=3e-12,ftol=3e-12,gtol=3e-12)
    for stage,(P,steps) in enumerate([(cap,22),(fine,65)]):
        q,d,e,D,K,S,parts,hs,ma=evaluate(best.x,P,steps)
        if stage==1:
            # Refine only six actual nodal controls. Keep all optimized knots fixed;
            # choose independent response columns on the two-action system.
            def val(x,rad=P,sub=steps):return evaluate(x,rad,sub)[2]
            step=2e-6;eye=np.eye(len(best.x))
            J=np.column_stack([(val(best.x+step*eye[i])-val(best.x-step*eye[i]))/(2*step) for i in range(n)])
            ids=list(map(int,qr(J,pivoting=True,mode='economic')[2][:6]))
            def slim(z):
                x=best.x.copy();x[ids]=z;return val(x)
            fit=least_squares(slim,best.x[ids],xtol=2e-13,ftol=2e-13,gtol=2e-13,max_nfev=15,x_scale='jac')
            Z=best.x.copy();Z[ids]=fit.x
            q,d,e,D,K,S,parts,hs,ma=evaluate(Z,P,steps)
            # For the five-condition interval proof, the fifth-order balance will
            # remain a separate small numerical evaluation on that enclosure.
            jid=list(map(int,qr(J[:5,:],pivoting=True,mode='economic')[2][:5]))
        else:ids=[];jid=[]
        row=dict(stage=stage,a=a,R=R,q=q.tolist(),d=d.tolist(),full_six=e.tolist(),D=D,
                 curvature=K,ratio=D*K/10,support=S,heights=hs,polar_MA=ma,
                 physical_node_ids=[i+1 for i in ids],five_interval_node_ids=[i+1 for i in jid])
        out.append(row);print('TWO_ACTION_PHYSICAL_ROOT',json.dumps(row),flush=True)
        (args.out/'summary.json').write_text(json.dumps(out,indent=2))


if __name__=='__main__':main()
