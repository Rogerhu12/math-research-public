"""Bound all compact ambient derivatives and verify a single all-time offset.

An interval table gives derivative norms on each radial annulus. For each
space cube, exact integer distances to dyadic enclosures select every annulus
which could meet that cube. Temporal interpolation of the actual two fixed
ambient fields preserves their uniform norm bounds. The image-normalizing area
and Hodge tests use the same immutable rational offset below.
"""
from fractions import Fraction as F
from math import ceil,floor,isqrt
from pathlib import Path
import json,time
import numpy as np
import r940_balance_both_signed_normal_radii_of_the_repaired_torus_by_true_parallel_surfaces_at_one_common_area as par

OFFSET=F(17,625)
POS=2**20
SCALE=10**9
SLABS=128
def parameters():
    return dict(time=np.array([0.,1.]),offset=np.array([float(OFFSET),float(OFFSET)]))

def upper_root(a):
    q=2**30
    return F(isqrt(a.numerator*q*q//a.denominator)+1,q)

def intervals(width,quadratic):
    """Tables enclose every squared normalized radius between the two bins."""
    grad=[];hess=[]
    for i in range(SLABS):
        l=F(i,SLABS);r=F(i+1,SLABS);s=upper_root(r);v=1-l
        if quadratic:
            gr=min(F(387,1000)*width,width*(s*v**5+5*r*s*v**4))
            hs=min(F(4431,1000),v**5+25*r*v**4+40*r*r*v**3)
        else:
            gr=min(F(2081,1000)/width,10*s*v**4/width)
            hs=min(F(10)/width**2,(10*v**4+80*r*v**3)/width**2)
        grad.append(gr);hess.append(hs)
    return grad,hess

def all_ranges(entries,w):
    e=np.array([ceil(SCALE*w*x) for x in entries]+[0],dtype=np.int64)
    out=np.zeros((SLABS+1,SLABS+1),dtype=np.int64)
    for i in range(SLABS):out[i,i:]=np.maximum.accumulate(e[i:])
    return out

def cube_cover(center,coeff,side):
    ranges=[(F.from_float(float(q)),F.from_float(float(q))) for q in (par.restore.VALUE_WIDTH,par.restore.CURVATURE_WIDTH)]
    widths=[v[0] for v in ranges];tables=[intervals(w,bool(i)) for i,w in enumerate(widths)]
    lc=np.array([[floor(POS*F.from_float(float(x))) for x in p] for p in center],dtype=np.int64)
    hc=np.array([[ceil(POS*F.from_float(float(x))) for x in p] for p in center],dtype=np.int64)
    pad=ceil(POS*max(widths))
    low=(lc.min(axis=0)-pad)//side;hi=(hc.max(axis=0)+pad)//side+1
    axes=[np.arange(l,h+1,dtype=np.int64) for l,h in zip(low,hi)]
    lowbox=np.stack(np.meshgrid(*axes,indexing='ij'),axis=-1).reshape(-1,3)*side
    high=lowbox+side
    if np.max(abs(np.r_[lowbox.ravel(),high.ravel(),lc.ravel(),hc.ravel()]))>30*POS:raise ArithmeticError('distance-integer range')
    g=np.zeros(len(lowbox),dtype=np.int64);h=g.copy()
    for j,weights in enumerate(coeff.reshape(-1,2)):
        near=np.maximum(0,np.maximum(lc[j]-high,lowbox-hc[j]))
        far=np.maximum(abs(high-lc[j]),abs(lowbox-hc[j]))
        low2=np.sum(near**2,axis=1);hi2=np.sum(far**2,axis=1)
        for i,z in enumerate(weights):
            if z==0:continue
            w=widths[i];wl=floor(POS*w);wu=ceil(POS*w)
            l=np.minimum(SLABS,SLABS*low2//wu**2)
            u=np.minimum(SLABS,(SLABS*hi2+wl**2-1)//wl**2)
            a=F.from_float(abs(float(z)))
            gg=all_ranges(tables[i][0],a);hh=all_ranges(tables[i][1],a)
            g+=gg[l,u];h+=hh[l,u]
    return F(int(g.max()),SCALE),F(int(h.max()),SCALE),len(lowbox)

def main():
    tic=time.monotonic();art=par.ActualWorld()
    orig=art.embedding_bound()
    r1=F(orig['first_rho_lower'])
    rows=[];success=False
    for div in (2,4,8):
        group=[cube_cover(p,c,POS//div) for p,c in zip(art.new['centers'],art.new['coef'])]
        D=max(x[0] for x in group);H=max(x[1] for x in group)
        R=(1-D)**2/(H+(1+D)/r1) if D<1 else F(0)
        row=dict(grid_side=str(F(1,div)),jac_upper=str(D),hessian_upper=str(H),raw_reach_lower=str(R),
                 boxes=sum(x[2] for x in group),by_phase=[[str(a),str(b),c] for a,b,c in group])
        rows.append(row);print('COMPLETE TRUE COMPACT COVER',div,float(D),float(H),float(R),flush=True)
        if R>OFFSET:success=True;break
    q=dict(regular=success,offset=str(OFFSET),raw_reach=float(R),true_inverse_tube_remaining=float(R-OFFSET),
           boxes=rows[-1]['boxes'],seconds=time.monotonic()-tic)
    np.savez('new-constant-parallel-source-and-original-time-intervals.npz',num=OFFSET.numerator,den=OFFSET.denominator,
             original_knots=art.new['knots'])
    Path('whole-space-cover-of-the-true-local-fields-and-the-constant-offset.json').write_text(json.dumps(dict(summary=q,levels=rows,first=orig)))
    print('RESULT '+json.dumps(q,separators=(',',':')),flush=True)
if __name__=='__main__':main()
