"""Directed slab weights for a pole-free special conformal map of the actual 80/256 torus."""
from fractions import Fraction
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from forward_bounds import I
import integrated_area_bernstein_movie as area
from endpoint_conformal_proof import DEN,values,fr,isum
from free_both_ends import receiver

BANK='released_physical_endpoint_and_intermediate_conformal_maps_on_the_actual_eighty_over_256_supported_world.npz'
RECEIPT='the_changed_torus_after_two_released_physical_conformal_endpoints_and_their_full_directed_motion_bounds.json'
def actual():
    p=Path('previous')
    read=lambda n:np.load(p/n)
    f,_,parent,_,_,_=receiver(read)
    u=read('feasible_jet_entire_world_step_with_coefficient_supports_outside_the_actual_tight_focal_and_two_foot_neighborhoods.npz')
    maps=read(BANK);idx=int(maps['parent_index'])
    if int(u['tested_steps'][idx])!=80:raise ValueError('physical parent identity')
    K=parent+(u['gains'][idx,:,None,None,None]*u['unit_control_update']+128)//256
    return K,f['time'],maps,json.loads((p/RECEIPT).read_text())['exact_endpoint_proof']

def center_hull(a):
    # At a patch midpoint the six cardinal weights have exact denominator 3840.
    ww=values(fr(Fraction(1,2)),77,0);co=[]
    for v in ww:
        k=int(round(float(v.mid())*3840))
        if not v.contains(arb(k)/3840):raise ValueError('midpoint cardinal weight')
        co.append(k)
    if sum(co)!=3840 or min(co)<0:raise ArithmeticError('midpoint quadrature')
    if np.max(abs(a))>=2**35:raise ValueError('midpoint int64 product')
    x=sum(c*np.roll(a,2-j,axis=0) for j,c in enumerate(co))
    x=sum(c*np.roll(x,2-j,axis=1) for j,c in enumerate(co))
    # Convert the potentially > 53-bit numerator with both adjacent doubles included.
    d=x.astype(float);xc=I(np.nextafter(d,-np.inf),np.nextafter(d,np.inf))/(3840**2)/DEN
    dx=np.max(np.abs(np.roll(a,1,axis=0)-a),axis=(0,1))
    dy=np.max(np.abs(np.roll(a,1,axis=1)-a),axis=(0,1))
    return xc.expand(((I(dx+dy)/DEN)/2).h)

def b_slab(t0,t1,knots,centers,den):
    t0,t1=Fraction(float(t0)),Fraction(float(t1))
    coord=lambda t:np.array([Fraction(int(x),den) for x in centers[t]],dtype=object)
    def interp(t):
        k=min(len(knots)-2,max(0,int(np.searchsorted(knots,float(t),side='right'))-1))
        a,c=Fraction(float(knots[k])),Fraction(float(knots[k+1]))
        if not a<=t<=c:raise ValueError('time order')
        return coord(k)+(t-a)/(c-a)*(coord(k+1)-coord(k))
    values_=[interp(t0),interp(t1),*(coord(i) for i,z in enumerate(knots) if t0<Fraction(float(z))<t1)]
    scale=2**45
    lo=[min(x[q] for x in values_) for q in range(3)]
    hi=[max(x[q] for x in values_) for q in range(3)]
    ilo=np.array([v.numerator*scale//v.denominator for v in lo],dtype=np.int64)
    ihi=np.array([-((-v.numerator*scale)//v.denominator) for v in hi],dtype=np.int64)
    return ilo,ihi,I(ilo.astype(float)/scale,ihi.astype(float)/scale)

def enclose(K,ts,maps,proof,out):
    # Independent local raw position and parameter enclosures are safe across the
    # original cubic world clock and the piecewise linear conformal parameter clock.
    knot=maps['knots'];cen=maps['centers'];den=int(maps['denominator'])
    old=center_hull(K[0]);brows=[];denmins=[]
    with open('conformal-area-cell-factors.bin','wb') as weights:
        for j in range(len(ts)-1):
            a,b,ba=b_slab(ts[j],ts[j+1],knot,cen,den)
            new=center_hull(K[j+1]);xx=I(np.minimum(old.l,new.l),np.maximum(old.h,new.h))
            bb=isum(ba[k].sq() for k in range(3))
            dw=1-2*isum(xx[...,k]*ba[k] for k in range(3))+bb*isum(xx[...,k].sq() for k in range(3))
            if dw.l.min()<.5:raise ValueError('pole margin')
            q=1/dw.sq()
            if np.max(q.h)>2 or np.min(q.l)<.5:raise ArithmeticError('area factor rounding guard')
            np.stack([q.l,q.h],axis=-1).astype('<f8').tofile(weights)
            old=new;brows.append(np.r_[a,b]);denmins.append(float(dw.l.min()))
    source=area.CPP
    def replace(old,new):
        nonlocal source
        if source.count(old)!=1:raise RuntimeError(old)
        source=source.replace(old,new)
    replace('auto a=tangents(in);','ifstream mult("conformal-area-cell-factors.bin",ios::binary); auto a=tangents(in);')
    replace('array<V,3>vec{};', 'double f[2];mult.read((char*)f,sizeof(f));if(!mult||f[0]<.5||f[1]>2)throw runtime_error("area factor"); array<V,3>vec{};')
    replace('hi[h]+=sqrt(sq[h]+eps_squared);','hi[h]+=f[1]*sqrt(sq[h]+eps_squared);')
    replace('lo[h]+=dot(n,vec[h])-eps_first;','auto l0=dot(n,vec[h])-eps_first; lo[h]+=(l0>0?f[0]:f[1])*l0;')
    # Weight <=2. The inherited raw floating budgets are inside each factor.
    # Enlarge final outward sum allowance to cover the last products and summation.
    replace('lo[i]/nc-1.e-7','lo[i]/nc-1.e-6');replace('hi[i]/nc+1.e-7','hi[i]/nc+1.e-6')
    area.CPP=source
    bounds=[arb(x) for x in proof['raw_area'][0]]
    table,low,high=area.enclose(K,bounds,out)
    Path('conformal-area-cell-factors.bin').unlink()
    return table,low,high,np.asarray(brows),np.asarray(denmins)
