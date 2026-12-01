"""A directed support-function diameter for the complete conjugate endpoint, with second-order angular cells."""
from fractions import Fraction as Q
from math import gcd
from itertools import product
import numpy as np
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import midpoint_sin_cos,SCALE,ceiling_sqrt


def diameter(body,nz,nphi,K):
    if min(nz,nphi,K)<2:raise ValueError('support diameter needs at least two points on each axis')
    pp=[[midpoint_sin_cos(Q(i,nphi),k,Q(0)) for k in range(body.maxk+1)] for i in range(nphi)]
    cuts=[Q((nz-i)**2-i*i,(nz-i)**2+i*i) for i in range(nz,-1,-1)]
    boxes=[]
    for l,r in zip(cuts,cuts[1:]):
        rad=body.radial(l,r);err=[Q(0),Q(0),Q(0)]
        for j,k,typ,v in rad:err[j]+=k*k*max(abs(v.a),abs(v.b))
        eps=[u*(2*Q(355,113)/nphi)**2/8 for u in err]
        for p in pp:
            bounds=body.position(rad,p)
            boxes.append([[(x.a-e)*SCALE//1,-((-(x.b+e)*SCALE)//1)] for x,e in zip(bounds,eps)])
    dirs=set()
    for i,j in product(range(-K,K+1),repeat=2):
        for v in ((K,i,j),(i,K,j),(i,j,K)):
            div=gcd(gcd(abs(v[0]),abs(v[1])),abs(v[2]));v=tuple(x//div for x in v)
            if next(x for x in v if x)!=abs(next(x for x in v if x)):v=tuple(-x for x in v)
            dirs.add(v)
    maxint=max(abs(v) for p in boxes for ab in p for v in ab)
    if 12*K*maxint>=2**62:raise OverflowError('support grid needs wider integers')
    arr=np.asarray(boxes,dtype=np.int64);lo=arr[:,:,0];hi=arr[:,:,1]
    best=Q(0);active=None;dirs=sorted(dirs)
    for i in range(0,len(dirs),64):
        G=np.asarray(dirs[i:i+64],dtype=np.int64).T;pos=np.maximum(G,0);neg=np.minimum(G,0)
        upper=np.max(hi@pos+lo@neg,axis=0);lower=np.min(lo@pos+hi@neg,axis=0)
        for j,span in enumerate(upper-lower):
            v=dirs[i+j];w=Q(int(span)**2,SCALE**2*sum(x*x for x in v))
            if w>best:best=w;active=v
    cover=1-Q(1,2*K*K);D=ceiling_sqrt(best/cover)
    return dict(upper=str(D),squared_support_width=str(best),active_direction=active,cosine_squared_lower=str(cover),
                radial_slabs=nz,bearing_nodes=nphi,directions=len(dirs),angle_interpolation_order=2)
