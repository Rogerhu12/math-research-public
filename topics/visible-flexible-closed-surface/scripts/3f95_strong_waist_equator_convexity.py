"""Continuous signed angular normal-curvature bound for the actual 17ff equator."""
import argparse
from fractions import Fraction as F
from importlib import import_module
from math import comb
from pathlib import Path
import json
import numpy as np
from mpmath import iv

Q=import_module('3f95_strong_waist_all_time_equator_speed')
L=Q.L
iv.dps=32


def compare(ext,files,n=384):
    Q.A.compute(ext,files)
    if len(files)!=2 or n%48:raise ValueError('registered ring coordinates')
    co=[iv.cos(2*iv.pi*i/n) for i in range(n)];si=[iv.sin(2*iv.pi*i/n) for i in range(n)]
    def jets(rows,shift):
        m=(len(rows)-1)//2
        out=np.empty((n,2,3),object)
        c,s=co[shift],si[shift]
        ivc=np.vectorize(L.interval,otypes=[object])(rows)
        for i in range(n):
            ell=i+shift
            for deriv in (1,2):
                w=[co[(k*ell+deriv*n//4)%n]*(k**deriv) for k in range(1,m+1)]
                w+=[si[(k*ell+deriv*n//4)%n]*(k**deriv) for k in range(1,m+1)]
                x,y,z=np.asarray(w,dtype=object)@ivc[1:]
                out[i,deriv-1]=[c*x+s*y,-s*x+c*y,z]
        return out
    with np.load(ext,allow_pickle=False) as z:
        ns,m,mult=int(z['spans']),len(z['ks']),int(z['equator_multiplicity'])
        old=jets(Q.W.half_controls(z['c'].reshape(ns+mult-2,2*m+1,3),ns,mult),0)
    radius=iv.mpf(['1.4816970305','1.4816970308']);high=iv.mpf(['1.5858100','1.5858113'])
    b=(radius-high)/3
    for i in range(n):
        ru=8*b*si[3*i%n]
        for j,(r,t) in enumerate([(ru,radius),(24*b*co[3*i%n]-radius,ru)]):
            old[i,j,0]+=r*co[i]-t*si[i]
            old[i,j,1]+=r*si[i]+t*co[i]
    net=np.empty((8,4,n,2,3),object)
    net[:]=old
    for file in files:
        with np.load(file,allow_pickle=False) as z:
            ns,m=int(z['spans']),int(z['modes'])
            c=z['c'].reshape(-1,ns-1,2*m+1,3);nt=len(c)
            data=np.stack([jets(Q.W.half_controls(a,ns,1),j*n//(6*(nt-1))) for j,a in enumerate(c)])
        weight=Q.B.cardinal(nt).reshape(nt-1,4,nt)
        if nt==5:weight=np.stack([half for a in weight for half in Q.bezier_left_and_right(a)])
        weight=np.vectorize(L.interval,otypes=[object])(weight)
        net+=(weight@data.reshape(nt,-1)).reshape(net.shape)
    # Test each vector against the fixed covector in its maximizing direction.
    loss13=1-(13*iv.pi/n)**2/2
    maxima=[0.,0.]
    for block in net:
        for row in block:
            for j in (0,1):
                measured=max(iv.sqrt(sum(a**2 for a in v)).b for v in row[:,j])
                maxima[j]=max(maxima[j],float((measured/loss13).b)+1.e-12)
    umax,dmax=maxima
    dlo=1.e30;dhi=0.
    for block in net:
        for ell in range(7):
            val=np.zeros(n,dtype=object)
            for i in range(max(0,ell-3),min(3,ell)+1):
                k=ell-i;w=L.interval(F(comb(3,i)*comb(3,k),comb(6,ell)))
                p=block[i,:,0,0]*block[k,:,1,1]-block[i,:,0,1]*block[k,:,1,0]
                val+=p*w
            dlo=min(dlo,min(float(a.a) for a in val)-1.e-12)
            dhi=max(dhi,max(float(abs(a).b) for a in val)+1.e-12)
    loss=(26*iv.pi/n)**2/2
    lower=iv.mpf(dlo)-dhi*loss/(1-loss)
    # V/e0 is within .039671 of the vertical axis. Both later material
    # maps preserve its oriented normal, with positive angular Jacobian.
    det=lower-iv.mpf('.039671')*umax*dmax
    rawN=det/(iv.mpf('1.04')*umax)
    latter=iv.mpf('.998')/iv.mpf('1.005')**2*rawN
    if float(latter.a)<=0:raise ArithmeticError(('unpaid normal curvature',str(latter)))
    return dict(target=Q.A.G,physical=Q.A.IDS[-1][2],angles=n,angular_degree=26,time_pieces=8,
                tangent_upper=umax,angular_acceleration_upper=dmax,
                projected_determinant_lower=float(lower.a)-1.e-12,
                oriented_uu_lower_after_two_maps=float(latter.a)-1.e-12)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('exterior',type=Path);p.add_argument('overlays',type=Path,nargs=2)
    q=p.parse_args();print(json.dumps(compare(q.exterior,q.overlays)),flush=True)
