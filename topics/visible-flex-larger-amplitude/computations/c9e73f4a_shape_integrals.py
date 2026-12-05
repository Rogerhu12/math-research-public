"""Integral shape-only observables of the archived physical shoulder and its fixed reference."""
from pathlib import Path
import json,numpy as np
from c9e73f4a_transport_parent import reopen
from c9e73f4a_transport_solve import STATE
from c9e73f4a_knot_release import radial_bump
from c9e73f4a_metric_curvature import values

def radial(g,t,u,dt,du):
    p=g.base
    v=g.sp(np.clip(t,p.pinned,1.),dt)*g.scale
    v[t<=p.pinned]=0
    k=g.kk
    q=(np.cos(k[:,None]*u+np.pi*du/2)*k[:,None]**du)
    f=(v@g.z[:g.ordinary].reshape(g.na,-1))@q+(dt+du==0)
    for i,center in enumerate(g.release.centers):
        H=g.release.ratios[i]*g.release.h
        mask=abs(t-center)<H
        if not any(mask):continue
        b=radial_bump(t[mask]-center,g.release.h,H,dt)
        k=p.release_k
        f[mask]+=g.z[-3+i]*b[:,None]*((p.release_coefficients[i]*k**du)@np.cos(k[:,None]*u+np.pi*du/2))
    return f

def gauss(knots,n):
    l,r=knots[:-1],knots[1:]
    m=(r+l)/2;h=(r-l)/2;x,w=np.polynomial.legendre.leggauss(n)
    return (m[:,None]+h[:,None]*x).reshape(-1),(h[:,None]*w).reshape(-1)

def geometry(g,ch,c,n):
    ends=np.unique(np.r_[0.,1.,g.base.ends,g.conformal_breaks,np.arange(g.j+1)/g.j,
        1-g.endcap.width/g.l,1-g.endcap.width/(4*g.l),1-g.rho/(8*g.l),g.sp.t])
    t,W=gauss(ends,n)
    u,wu=gauss(np.linspace(0.,np.pi/2,8+1),n)
    u=np.r_[0.,np.pi/2,u]
    length=np.zeros(2);area=0.
    for j in range(0,len(t),6):
        v=t[j:j+6];wt=W[j:j+6];raw=g.base.at(v,u);f=radial(g,v,u,0,0)
        S=g.base.at(v,u,1,0)*f+raw*radial(g,v,u,1,0)
        T=g.base.at(v,u,0,1)*f+raw*radial(g,v,u,0,1)
        length+=wt@np.linalg.norm(S[:,:,:2],axis=0)
        area+=wt@np.linalg.norm(np.cross(S[:,:,2:],T[:,:,2:],axis=0),axis=0)@wu
    cuts=np.unique(np.r_[0.,1.,ch.R.t,ch.flat,.91,ch.hard,ch.transition]);v,w=gauss(cuts,16)
    R,_,A,*_=ch.reference(v,ch.fixed_radius,c,False)
    L=w@A;ar=(w@(A*R))*np.pi/2
    return dict(order=n,meridian_L=length.tolist(),required_L=L,meridian_strain_necessary=((length/L)**2-1).tolist(),shoulder_quadrant_area=area,required_area=ar,area_strain_necessary=area/ar-1)

if __name__=='__main__':
    base=Path('..');g,ch,c,_,_,_=reopen(base/'step3.json',base/'shape4.json',base/'collar-output/collar.json',Path('refined-final.json'),STATE,Path('mixed-guide.json'),base/'guide.json')
    for n in (6,10):
        print(json.dumps(geometry(g,ch,c,n)),flush=True)
