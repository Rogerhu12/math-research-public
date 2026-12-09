"""Solve for a closed height with a distributed torsion budget, then reprice the exact lifted Frenet frame."""
import sys,json
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_simpson
from scipy.optimize import linprog

from r940_evaluate_the_complete_analytic_elliptic_waist_and_round_polar_disk_with_its_own_soft_physical_annulus import Ellipse
from r940_start_two_centrally_reflected_caps_from_one_closed_spatial_elliptic_waist_with_real_torsion_and_unchanged_quarter_marks import transport

def initial_curve(E,u):
    X,T,N,rho=E.waist(u);phi,dp,_=E.arcinv(u)
    v=np.hypot(E.a*np.sin(phi),E.b*np.cos(phi))
    ru=3*v*(E.a*E.a-E.b*E.b)*np.sin(phi)*np.cos(phi)*dp/(E.a*E.b)
    return X,T,N,1/rho,-ru/rho**2

def basis(u,freq):
    return [np.sin(u[:,None]*freq+j*np.pi/2)*freq**j for j in range(4)]

def select(E,modes,clear):
    freq=np.arange(1,2*modes,2);u=np.linspace(0,np.pi/2,1501)
    X,T,N,k,ku=initial_curve(E,u);f,d,e,g=basis(u,freq)
    d=d/E.R;e=e/E.R**2;g=g/E.R**3
    # Relative to original arclength. The exact torsion equals this numerator
    # divided by 1+h_s^2+(h_ss/k)^2, everywhere at least one.
    tau=-(g-(ku/(E.R*k))[:,None]*e+(k*k)[:,None]*d)/k[:,None]
    c=1/.966;K0=-.015
    margin=clear*np.sqrt(np.maximum(0.,np.minimum((c*k-K0)*(c-k)/c,(c*k+K0)*(c+k)/c)))
    M=np.vstack([tau,-tau,d,-d,e,-e,f,-f]);b=np.r_[margin,margin,np.full(2*len(u),.21),.42*k,.42*k,np.full(2*len(u),.20)]
    cons=np.vstack([d[0],f[-1],e[-1]])
    res=linprog(-tau[0],A_ub=M,b_ub=b,A_eq=cons,b_eq=np.zeros(3),bounds=(None,None),method='highs')
    if not res.success:raise ArithmeticError(res.message)
    return freq,res.x

def actual(E,n,freq,coeff):
    u0=np.linspace(0,2*np.pi,32769);du=basis(u0,freq)[1]@coeff
    arc=cumulative_simpson(np.hypot(E.R,du),x=u0,initial=0.);R=arc[-1]/(2*np.pi)
    theta=2*np.pi*np.arange(n)/n;u=np.interp(R*theta,arc,u0)
    X,T,N,k,ku=initial_curve(E,u);ey=np.zeros_like(X);ey[:,1]=1.
    f,d,e,g=[v@coeff for v in basis(u,freq)]
    x=X+f[:,None]*ey;dx=E.R*T+d[:,None]*ey
    d2=E.R**2*k[:,None]*N+e[:,None]*ey
    d3=E.R**2*ku[:,None]*N-E.R**3*(k*k)[:,None]*T+g[:,None]*ey
    norm=np.linalg.norm(dx,axis=1);tan=dx/norm[:,None]
    raw=d2-np.sum(d2*tan,axis=1)[:,None]*tan;ll=np.linalg.norm(raw,axis=1)
    no=raw/ll[:,None];vv=-np.cross(tan,no);cross=np.cross(dx,d2)
    tors=np.sum(cross*d3,axis=1)/np.sum(cross*cross,axis=1)
    state=np.c_[ll/norm**2,tors,tan,vv,no,x]
    return R,state,np.linalg.norm(x[0])-np.linalg.norm(x[n//4])

def main():
    E=Ellipse(np.load(sys.argv[1])['shape']);out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    candidates=[];co={}
    for modes,clear in [(7,.68),(13,.68),(25,.68),(13,.42)]:
        q,a=select(E,modes,clear);key='%s_%s'%(modes,clear);co[key]=a
        for n in (128,256):
            R,st,macro=actual(E,n,q,a)
            best=-1
            for hold in (.35,.65,.90,1.15,1.4):
                rec,hist,world=transport(R,st,hold,.62,n,.0035 if n==128 else .0018)
                rec.update(modes=modes,margin_factor=clear,angular=n,hold=hold,initial_m_at_strong=st[0,1],
                           initial_max_abs_m=np.max(abs(st[:,1])),initial_k_range=[st[:,0].min(),st[:,0].max()],two_mark_lower=macro)
                print('OPTIMIZED_NONPLANAR_PERIODIC_WAIST',json.dumps(rec),flush=True);candidates.append(rec)
                if rec['reached']>best:
                    best=rec['reached'];np.savez_compressed(out/('curvature-selected-waist-'+key+'-'+str(n)+'.npz'),
                        original_waist=st,history=hist,frame=world,frequency=q,height_coefficients=a,material_radius=R)
    (out/'selected-spatial-developments.json').write_text(json.dumps(candidates,indent=2))
if __name__=='__main__':main()
