"""Use the recovered actual full-circle frames, and choose a new physical curvature history around them."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline

from r940_evaluate_the_complete_analytic_elliptic_waist_and_round_polar_disk_with_its_own_soft_physical_annulus import Ellipse
from r940_move_the_full_elliptic_annulus_and_its_two_material_shears_at_one_fixed_curvature_and_flux_screened_metric import fixed_target

def move(data,ref,shoulder,hold,ratio,discretization):
    E=Ellipse(shoulder['shape']);target,controls=fixed_target(ref,E)
    c0=BSpline(target.kt,controls,5);L=target.L;n=len(data['material_angle'])
    x0=float(data['checkpoints'][0,0])*L;y0=data['periodic_states'][0]
    C0=c0(x0/L);v0=c0(x0/L,nu=1)/L;Kstart=-c0(x0/L,nu=2)/(C0*L**2)
    state=np.r_[C0,v0,y0.ravel()];Rpol=.30+.05*L;freq=np.arange(n//2+1)
    waves=np.where(freq<=n//3,1j*freq,0.)
    def diff(y):
        return np.fft.irfft(np.fft.rfft(y,axis=0)*waves[:,None],n=n,axis=0)
    def step(t):
        t=np.clip(t,0,1);return t*t*t*(10+t*(-15+6*t))
    def quantities(x,st):
        C,v=st[:2];w=st[2:].reshape(n,14);k,m=w[:,:2].T
        c=1/.966 # physical curvature reserve relative to r=.95
        lo=np.max(-c*k-c*m*m/np.maximum(c+k,.003))
        hi=np.min(c*k-c*m*m/np.maximum(c-k,.003))
        u=x-x0
        # Request a nonpositive transport interval, then a complete circumference/velocity return.
        # End values are C=R_pol, C'=-1. The finite shots are not treated as exact endpoint matches.
        rem=max(.45,.95*L-x)
        final_acc=6*(Rpol-C-v*rem)/rem**2-2*(-1-v)/rem
        close=-final_acc/max(C,.15)
        negative=-ratio*max(0.,-lo)
        future=negative+(close-negative)*step((u-hold)/.21)
        desire=Kstart+(future-Kstart)*step(u/.12)
        K=np.clip(desire,lo,hi) if lo<hi else (lo+hi)/2
        nn=(K+m*m)/np.maximum(k,1e-4)
        return C,v,w,k,m,nn,K,lo,hi
    def rhs(x,st):
        C,v,w,k,m,nn,K,lo,hi=quantities(x,st)
        d=diff(np.c_[m,nn])/max(C,.1)
        T,V,N=w[:,2:5],w[:,5:8],w[:,8:11]
        ww=np.c_[d[:,0]+v/C*(nn-k),d[:,1]-2*v/C*m,
                 m[:,None]*N,nn[:,None]*N,-m[:,None]*T-nn[:,None]*V,V]
        return np.r_[v,-C*K,ww.ravel()]
    x=x0;dt=L/discretization;frames=[];hist=[];reason='full_free_length'
    while x<.95*L:
        C,v,w,k,m,nn,K,lo,hi=quantities(x,state)
        lower=(k+nn-np.hypot(k-nn,2*m))/2;upper=k+nn-lower
        focus=.95*max(abs(lower).max(),abs(upper).max())
        diameter=2*np.linalg.norm(w[:,11:14],axis=1).max()
        if len(hist)==0 or x-hist[-1][0]>.035 or x+dt>=.95*L:
            ferror=abs(diff(w[:,11:14])-C*w[:,2:5]).max()
            hist.append([x,C,v,K,k.min(),k.max(),abs(m).max(),lo,hi,focus,diameter,ferror])
            frames.append(w.copy())
        if k.min()<=.003 or lo>=hi or focus>1.003 or diameter>10.17 or C<=.25 or abs(v)>1.06:
            reason=('noncharacteristic' if k.min()<=.003 else 'empty_curvature' if lo>=hi else
                    'focal' if focus>1.003 else 'point_diameter' if diameter>10.17 else 'signed_radius_or_slope')
            break
        h=min(dt,.95*L-x);a=rhs(x,state);b=rhs(x+h/2,state+h*a/2)
        c=rhs(x+h/2,state+h*b/2);d=rhs(x+h,state+h*c);state+=h*(a+2*b+2*c+d)/6;x+=h
    C,v,w,k,m,nn,K,lo,hi=quantities(x,state)
    ferror=abs(diff(w[:,11:14])-C*w[:,2:5]).max()
    return dict(angular_count=n,negative_hold=hold,negative_fraction=ratio,
                free_depth=x,xi=x/L,C=C,Cprime=v,fixed_flat_conditions=[Rpol,-1.],
                minimum_k=k.min(),maximum_k=k.max(),K=K,side_bounds=[lo,hi],
                point_diameter_bound=2*np.linalg.norm(w[:,11:14],axis=1).max(),
                angular_position_residual=ferror,reason=reason),np.array(hist),np.array(frames)

def main():
    ref=np.load(sys.argv[1]);shoulder=np.load(sys.argv[2]);parent=Path(sys.argv[3])
    out=Path(sys.argv[4]);out.mkdir(exist_ok=True,parents=True);records=[]
    for n in (128,256):
        runs=[(h,a) for h in (0.,.40,.80,1.20,1.55,1.90) for a in ((.75,) if h==0 else (.45,.85))]
        if n==256:
            # Retain the best penetration at each distinct prescribed negative strength.
            key=lambda row:(row['free_depth'],-row['angular_position_residual'])
            chosen=[max([r for r in records if abs(r['negative_fraction']-a)<.01],key=key) for a in (.45,.75,.85)]
            runs=[(r['negative_hold'],r['negative_fraction']) for r in chosen]
        arr=np.load(parent/('periodic-shoulder-forward-%s.npz'%n));best=-1.
        for hold,ratio in runs:
            row,h,f=move(arr,ref,shoulder,hold,ratio,1600 if n==128 else 3100)
            records.append(row);print('ACTUAL_CONTROLLED_PERIODIC_FRAME',json.dumps(row),flush=True)
            if row['free_depth']>best:
                best=row['free_depth']
                np.savez_compressed(out/('deepest-controlled-frame-%s.npz'%n),history=h,physical_frames=f,
                                    material_angle=arr['material_angle'])
    (out/'complete-periodic-shots.json').write_text(json.dumps(records,indent=2))
if __name__=='__main__':main()
