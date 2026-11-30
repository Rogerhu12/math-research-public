"""Directed marked annulus and its degree homotopy to the R424 parent."""
import argparse
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

def mod(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
A=mod('3f95_strong_waist_rolled_spacetime_base')
D=mod('3f95_strong_waist_rolled_material_inverse_bounds')
Z=mod('3f95_strong_waist_rolled_normal_marker_bounds')
E=A.E; D.E=E; D.I=A.I; D.rat=A.rat
S,I,rat=A.S,A.I,A.rat

def run(seed,field,n,grid,rad):
    parent=A.RolledBase(seed,field,n,4096)
    developed=D.Developed(grid)
    ix=np.arange(n)
    theta=I((E.PI*I(2*ix-1)/n).l,(E.PI*I(2*ix+1)/n).h)
    bound=Z.budget(); b=rat(Q(5666,10**12));eps=rat(Q(117,10**6))
    assert 2.462*bound['mark_height_upper']+bound['mark_gradient_upper']<.000117
    dn=2*eps/(1-eps)
    wide=lambda x,r:x+I(-r.h,r.h)
    cut=sorted({Q(i,6*rad) for i in range(rad+1)}|{x for x in A.BREAKS if 0<x<Q(1,6)})
    bounds=np.array([np.inf,-np.inf,np.inf,-np.inf,np.inf,np.inf,np.inf])
    for a,h in zip(cut,cut[1:]):
        v=S.box(a,h);r=1+rat(Q(3,25))*v
        pp,dr,du,*_=developed.jets(r,theta)
        P=[wide(r+pp[0],b),wide(pp[1],b),wide(rat(S.c*S.fz)+pp[2],b)]
        tangent=[1+dr[0],dr[1],dr[2]]
        circum=[du[0],r+du[1],du[2]]
        # The bare sheet is a planar isometry. The divided cross product is
        # already unit length. Opposite vertical placement is a rigid reflection.
        N=[wide(x/r,dn) for x in S.cross(tangent,circum)]
        rho=S.norm2(P[:2]).sqrt()
        support=S.dot(P,N)-rat(S.axis)*S.dot(P[:2],N[:2])/rho
        offset=rat(S.axis)*(P[0]*N[1]-P[1]*N[0]).square()/S.powi(rho-rat(Q(37,100)),3)
        cur=np.array([support.l.min(),offset.h.max(),rho.l.min(),S.norm2(P).h.max(),1e8,1e8,N[2].l.min()])
        for j in (1,4):
            old=parent.jets(j,a,h)[0]
            z=old[2] if j==1 else -old[2]
            cur[4]=min(cur[4],np.min(P[0].l),np.min(old[0].l))
            cur[5]=min(cur[5],np.min(P[2].l),np.min(z.l))
        signs=np.array([1,-1,1,-1,1,1,1])
        bounds=np.minimum(signs*bounds,signs*cur)*signs
    W,o,rho,rad2,projection,height,nz=bounds
    assert W>.37 and o<1 and rho>.37 and rad2<3.4208 and projection>.37 and height>0 and nz>0
    return dict(shoulder=E.expected,band=A.EXPECTED,coeff=A.FIELD,annular_rows=len(cut)-1,
                angles=n,sphere_grid=grid,complete_material_width='1/6',curvature_upper=bound['K_upper'],
                support_lower=W,offset_upper=o,rho_lower=rho,norm_squared_upper=rad2,
                homotopy_radial_component_lower=projection,homotopy_signed_height_lower=height,normal_z_lower=nz)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('seed');p.add_argument('field')
    p.add_argument('--angles',type=int,default=192);p.add_argument('--grid',type=int,default=3072)
    p.add_argument('--radial',type=int,default=16)
    o=p.parse_args();print(json.dumps(run(o.seed,o.field,o.angles,o.grid,o.radial)),flush=True)
