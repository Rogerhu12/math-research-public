"""Pointwise angular covariances for the thirteen physical observations on each measured element.

The input is the original pair of condensed faces. No field or radial solves are repeated.
"""
import argparse
import hashlib
import itertools
from functools import lru_cache
from pathlib import Path

import numpy as np

from material_terminal_complete_angular_sweep import fourier_grid
from material_terminal_selected_interface_gram import EPS
from r633_critical_six_radial_moments import LD, SM, UP, one
from r633_material_radial_source_observations import KEYS, TARGETS
from fractions import Fraction as F
from material_terminal_matched_source_merge import physical_budgets
from material_terminal_merge_backward import inertia, solve


def terminal(L,H,sgn,sign):
    li=[0,1,4,5,2,3];ui=[0,1,2,3,0,0];v=np.array([1,1,-1,-1,0,0]);vv=np.outer(v,v)
    def ent(d,k):return d[k+'0'].astype(LD)+d[k+'1'].astype(LD)
    P=ent(L,'P')[np.ix_(li,li)]-vv*ent(H,'P')[np.ix_(ui,ui)]
    Y=ent(L,'Y')[li]-(sgn*v)[:,None]*ent(H,'Y')[ui]
    GG=L['gram'].astype(LD)
    P[4:,4:]-=LD(6)/35*GG
    ep=L['errors'][li].astype(LD)+abs(v)*H['errors'][ui].astype(LD)
    ep[:4]+=2*np.array(list(map(float,physical_budgets())),dtype=LD)
    ez1=(LD('5.73401e-7')+LD('1.648946e-8'))/35
    ez3=(LD('5.47765e-7')+LD('1.557460e-8'))/35
    ez13=(LD('5.60167e-7')+LD('1.601156e-8'))/35+LD('1e-16')
    ep[4:]+=np.array([ez1,ez3])+LD('2.1e-6')/35+LD('1.001e-10')
    P[4,5]+=sign*ez13
    P[5,4]+=sign*ez13
    ey=L['errors'][6:].astype(LD)+H['errors'][4:].astype(LD)+L['rowRadius'].astype(LD)+H['rowRadius'].astype(LD)
    ly=abs(L['Y0'][li])+abs(L['Y1'][li]);hy=abs(v[:,None])*(abs(H['Y0'][ui])+abs(H['Y1'][ui]))
    py=LD('3e-15')*(ly+hy)+SM;ep+=py.sum(axis=1);ey+=py.sum(axis=0)
    pl=abs(L['P0'][np.ix_(li,li)])+abs(L['P1'][np.ix_(li,li)])
    ph=abs(vv)*(abs(H['P0'][np.ix_(ui,ui)])+abs(H['P1'][np.ix_(ui,ui)]))
    ep+=LD('3e-15')*(pl+ph).sum(axis=1);ep[4:]+=LD('3e-15')*abs(GG).sum(axis=1)
    P[np.diag_indices(6)]-=ep*LD('1.00000002')
    p=np.asarray(P,float);p[np.diag_indices(6)]=np.nextafter(p.diagonal()-3e-15*(abs(p).sum(axis=1)+np.asarray(ep,float))-1e-170,-np.inf)
    if not np.array_equal(p,p.T):raise ValueError('asymmetry')
    rat=[[F(float(x)) for x in r] for r in p]
    ng=inertia(rat);ng4=inertia([r[:4] for r in rat[:4]])
    if ng!=1 or ng4!=1 or 8773825+int(L['negative'])-int(H['negative'])+ng-2!=8773827:
        raise ValueError("incorrect physical pivot or full directed inertia")
    inv=np.array(solve(rat,[[F(i==j) for j in range(6)] for i in range(6)]),dtype=float)
    return inv,np.asarray(Y,float),ey


@lru_cache(maxsize=1)
def frequencies():
    j=np.arange(355)
    difference=(j[:,None]-j[None,:]+354).ravel()
    total=(j[:,None]+j[None,:]).ravel()
    return j,difference,total


def real_coefficients_at_corner(l,h,inv,y,ey):
    """The real-angle cosine-series numerator before the common factor 1/(2 EPS^2)."""
    j,difference,total=frequencies()
    c=y.T@(inv@y)
    c=(c+c.T)*.5
    gram_error=2.1e-13*((abs(y).T@abs(inv))@abs(y))+1e-230
    c[np.diag_indices(len(j))]+=np.asarray((ey+gram_error.sum(axis=1))*UP,dtype=float)
    coeff=[]; errors=[]
    for d in range(3):
        v=(3*j).astype(float)**d
        z=c*v[:,None]*v[None,:]*.5
        minus=np.bincount(difference,weights=z.ravel(),minlength=709)
        mixed=np.bincount(total,weights=z.ravel(),minlength=709)*((-1)**d)
        mixed[0]+=minus[354]
        mixed[1:355]+=minus[355:]+minus[353::-1]
        left=l["fourier"][d]; right=h["fourier"][d]
        coeff.append(mixed-left+right)
        # Each ordered Fourier bin in each of the two accumulations contains <=355 terms.
        # Include both accumulations, folding +/- differences, and the two original arrays.
        er=6e-13*np.sum(abs(z))+3e-15*np.sum(abs(mixed)+abs(left)+abs(right))
        errors.append((er+l["ferr"][d]+h["ferr"][d])*UP+SM)
    return np.asarray(coeff),np.asarray(errors,dtype=LD)


@lru_cache(maxsize=1)
def cosine_table():
    return fourier_grid()[2]


def upper(rows):
    # Bound the global maximum of each complete two-orientation polynomial,
    # including its sign-independent Fourier and sampling radii. On the real
    # line the angular variable is x=3 theta and the polynomial has degree 708.
    coeff=np.stack([x[0] for x in rows])
    er=np.stack([x[1] for x in rows])
    all_bounds=[]
    delta=.5*(3.14159265359*708/8192)**2
    for ia,ib in itertools.product((0,1),(2,3)):
        s=coeff[ia]+coeff[ib]
        weight=np.sum(abs(s),axis=1,dtype=LD)*UP+SM
        add=(er[ia]+er[ib]+3.1e-15*np.sum(abs(coeff[ia])+abs(coeff[ib]),axis=1))*UP+SM
        grid=s@cosine_table()
        grid_err=3.1e-11*weight+SM
        # At an interior extremum the first derivative vanishes. Applying the
        # trigonometric Bernstein inequality twice also to -p controls |p|.
        norm=np.minimum(weight,(np.max(abs(grid),axis=1)+grid_err)/(1-delta))*UP+SM
        bound=np.maximum(0,np.minimum(weight,np.max(grid,axis=1)+grid_err+delta*norm))*UP+SM
        all_bounds.append((bound+add)*UP+SM)
    price=np.max(all_bounds,axis=0)
    if np.any(price<=0) or not np.all(np.isfinite(price)):
        raise ArithmeticError('invalid paired physical covariance')
    return (np.sqrt(price/(2*LD(EPS)**2))*UP+SM)


def run(root,out):
    out.mkdir(parents=True,exist_ok=True)
    for i in TARGETS:
        sides=[]
        for orientation in (-1,1):
            with np.load(one(root,f'thirteen-material-ports-{orientation}-{i}.npz')) as f:
                sides.append((f["nodes"],[dict({k:f[k+str(m)] for k in KEYS},gram=f["gram"]) for m in range(13)]))
        path=one(root,f'six-full-material-observations-{i}.npz')
        with np.load(path) as f:
            nodes=f["nodes"]; gs=f["source"].astype(LD)
            if int(f["cell"])!=i or len(gs)!=13 or not all(np.array_equal(nodes,b[0]) for b in sides):
                raise ValueError('different measured cells')
        table=[]
        for m,(l,h) in enumerate(zip(sides[0][1],sides[1][1],strict=True)):
            rows=[real_coefficients_at_corner(l,h,*terminal(l,h,a,b)) for a in (-1,1) for b in (-1,1)]
            table.append(upper(rows)*gs[m]*UP+SM)
        dst=out/f'thirteen-real-point-prices-{i}.npz'
        np.savez_compressed(dst,cell=i,nodes=nodes,radii=np.asarray(table,float)*(1+1e-12),
                            pairedInput=hashlib.sha256(path.read_bytes()).hexdigest())
        print("REAL_ANGLE_THIRTEEN_PRICES",i,hashlib.sha256(dst.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();run(args.root,args.out)
