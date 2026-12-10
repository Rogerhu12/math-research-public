"""Time-interpolation remainder of the equal-arclength waist using its saved directed integrals."""
import hashlib
import json
from pathlib import Path
import numpy as np
from r940_bound_the_true_arclength_inverse_of_the_fixed_macro_waist_on_its_entire_quadrant_and_all_material_seams import I,q,ext,pi,up,circle_lookup,curve,initial,ell,dot
def waist_bounds(root,n_time=32):
    f,=root.rglob('true-015-material-waist-angular-brackets.npz')
    g,=root.rglob('frozen-closed-polynomial-cap-and-mass.npz')
    if hashlib.sha256(g.read_bytes()).hexdigest()!='6294025bcd79e5f60379490a225512f5602a152249345c412e8a860c510470ae':raise ValueError('different initial waist')
    d=np.load(f);w=np.load(g);n=int(d['n']);h=pi/(2*n)
    mode=np.r_[1,w['horizontal_modes']];coef=np.r_[1.+0j,w['H'][0,0]]
    if n!=65536 or np.any(mode%2!=1) or np.any(coef.imag!=0):raise ValueError('quarter symmetry or cached refinement differs')
    mid=2*np.arange(n)+1;tab=circle_lookup(n);v=curve((mode,coef),n,tab,mid,True)
    speed,_,b,bd,_,(cn,sn)=initial(v);rho0=speed/b
    rho0p=(dot(v[1],v[2])/(speed*b)-speed*bd/b.square())/b
    a=I(*d['a']);P=I(*d['P']);delta=q(1,50);_,v,vp,_=ell(cn,sn,delta,a);_,z,zp,_=ell(sn,cn,delta,q(11,100))
    rho1=q(9,40)+v+z;rho1p=vp-zp;dr=q(3,20)*(rho1-rho0);drp=q(3,20)*(rho1p-rho0p)
    raw=I(d['Stlo'],d['Sthi'])-I(d['S0lo'],d['S0hi'])
    bound=I(np.maximum(raw.at(slice(None,-1)).mag(),raw.at(slice(1,None)).mag()))+h*I((b*dr).mag())/2
    L=I(np.max(speed.h));scale=2*pi/P;res=[]
    for j in range(n_time):
        u=I(j/n_time,(j+1)/n_time);rho=rho0+u*dr;rhop=rho0p+u*drp
        A=bound.square()/rho
        # Angular derivative of B^2/rho, then derivative of the normal and arclength inversion.
        Ap=2*bound*I(dr.mag())/rho+bound.square()*I(rhop.mag())/rho.square()
        speed_change=scale*(L/rho)*(Ap.square()+A.square()).root()
        res.append([float(np.max((scale*A).h)),float(np.max(speed_change.h))])
    return np.asarray(res)

def secant_envelope(Ta,Tb,M2,h):
    """Inputs are coframes whitened by the same initial metric. M2 bounds the true second time derivative."""
    sa=np.linalg.svd(Ta,compute_uv=False);sb=np.linalg.svd(Tb,compute_uv=False)
    d=np.linalg.svd(Tb-Ta,compute_uv=False)[:,0];delta=h*h*M2/8
    hi=(np.maximum(sa[:,0],sb[:,0])+delta)**2-1
    lo=1-np.maximum(0,np.sqrt(np.maximum(0,np.minimum(sa[:,1],sb[:,1])**2-.25*d*d))-delta)**2
    return np.maximum(hi,lo)
