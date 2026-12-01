"""Continuous Frenet curvature and torsion of the moving 17ff space curve."""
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


def controls(ext,files,n):
    Q.A.compute(ext,files)
    if len(files)!=2 or n%48:raise ValueError('registered ring coordinates')
    co=[iv.cos(2*iv.pi*i/n) for i in range(n)];si=[iv.sin(2*iv.pi*i/n) for i in range(n)]
    def jets(rows,shift):
        m=(len(rows)-1)//2
        out=np.empty((n,3,3),object)
        c,s=co[shift],si[shift]
        ivc=np.vectorize(L.interval,otypes=[object])(rows)
        for i in range(n):
            ell=i+shift
            for deriv in (1,2,3):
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
        for j,(r,t) in enumerate([(ru,radius),(24*b*co[3*i%n]-radius,ru),(-80*b*si[3*i%n],48*b*co[3*i%n]-radius)]):
            old[i,j,0]+=r*co[i]-t*si[i]
            old[i,j,1]+=r*si[i]+t*co[i]
    net=np.empty((8,4,n,3,3),object)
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
    return net


def norming(degree,n):
    return 1/(1-(degree*iv.pi/n)**2/2)


def bound(ext,files,n):
    if n<=416:raise ValueError('degree-416 bending quadrature')
    net=controls(ext,files,n)
    energies=[]
    for endrow in (net[0,0],net[-1,-1]):
        length=iv.mpf(0);energy=iv.mpf(0)
        for v,d,_ in endrow:
            speed=iv.sqrt(sum(z*z for z in v))
            cross=np.cross(v,d)
            length+=speed/n
            energy+=sum(z*z for z in cross)/(n*speed**5)
        # Sup norm versus exact circle means: normalize speed by sqrt(G).
        # For |z|<.004, degree-14 tails for powers 1/2 and -5/2 are
        # bounded by sum_(j>=15) binom(j+2,2) .004^j; the ratio <.005.
        # |U x D|^2<18, 1<sqrt(G)<1.6 and both means are <4.
        # Degree 14*26+52=416 is below n, so the tapered sums integrate
        # exactly on this angular grid. Both quadrature tails together
        # change the dimensionless product by less than 1e-29.
        j=length*energy+iv.mpf(['-1e-29','1e-29'])
        energies.append(j)
    det_lo=iv.mpf('1e6')
    det_abs=iv.mpf(0)
    triple_abs=iv.mpf(0)
    acc_abs=iv.mpf(0)
    speed_abs=iv.mpf(0)
    for block in net:
        for row in block:
            for v in row[:,0]:
                speed_abs=max(speed_abs,iv.sqrt(sum(z*z for z in v)).b)
            for v in row[:,1]:
                acc_abs=max(acc_abs,iv.sqrt(sum(z*z for z in v)).b)
        prod=[]
        for ell in range(7):
            val=np.zeros((n,3),object)
            for i in range(max(0,ell-3),min(3,ell)+1):
                j=ell-i
                w=L.interval(F(comb(3,i)*comb(3,j),comb(6,ell)))
                val+=np.cross(block[i,:,0],block[j,:,1])*w
            prod.append(val)
            det_lo=min(det_lo,min(z.a for z in val[:,2]))
            det_abs=max(det_abs,max(abs(z).b for z in val[:,2]))
        for ell in range(10):
            val=np.zeros(n,object)
            for i in range(max(0,ell-3),min(6,ell)+1):
                j=ell-i
                w=L.interval(F(comb(6,i)*comb(3,j),comb(9,ell)))
                val+=np.sum(prod[i]*block[j,:,2],axis=-1)*w
            triple_abs=max(triple_abs,max(abs(z).b for z in val))
    crosslo=det_lo-det_abs*(norming(26,n)-1)
    vmax=speed_abs*norming(13,n)
    dmax=acc_abs*norming(13,n)
    # G=r^2+32b^2 at the equator and whole |U|^2/G lies in [0.996,1.004].
    # The latter check uses the registered full-time squared speed consumer.
    speed=Q.certify(ext,files,192)
    if speed['normalized_speed_squared_residual']>=.004:raise ValueError('missing speed enclosure')
    g=iv.mpf('1.4816970305')**2+32*((iv.mpf('1.5858100')-iv.mpf('1.4816970308'))/3)**2
    vmin=iv.sqrt(g*iv.mpf('.996'))
    # Both the exact total-length scale and the 384-point scale satisfy these bounds.
    minscale=1/iv.sqrt(iv.mpf('1.004'))
    maxscale=1/iv.sqrt(iv.mpf('.996'))
    cmin=crosslo/(maxscale*vmax**3)
    cmax=dmax/(minscale*vmin**2)
    bmax=triple_abs*norming(39,n)/(minscale*crosslo**2)
    # The off-equator R447 marks have disjoint support. The intrinsic
    # equator K enclosure comes from 3f95_short_waist_equator_cauchy_data.py.
    K=iv.mpf(['-.603272','-.603268'])
    trlo=cmin+K.a/cmin
    kap=K.b+bmax**2
    trhi=cmax+kap/(cmax if float(kap.b)<=0 else cmin)
    t=max(abs(trlo).b,abs(trhi).b)
    curv=(t+iv.sqrt(t*t-4*K.a))/2
    ans=dict(parent=Q.A.IDS[-1][2],g=Q.A.G,angles=n,pieces=8,
        speed_lower=float(vmin.a)-1.e-12,speed_upper=float(vmax.b)+1.e-12,
        cross_z_lower=float(crosslo.a)-1.e-12,torsion_abs_upper=float(bmax.b)+1.e-12,
        curve_curvature_lower=float(cmin.a)-1.e-12,curve_curvature_upper=float(cmax.b)+1.e-12,
        gaussian_K_range=[float(K.a)-1.e-12,float(K.b)+1.e-12],
        surface_principal_abs_upper=float(curv.b)+1.e-12)
    if (speed_abs*norming(13,n)*acc_abs*norming(13,n)).b**2>=18:
        raise ArithmeticError('bending tail prefactor')
    ans['endpoint_dimensionless_bending']=[[float(v.a)-1.e-12,float(v.b)+1.e-12] for v in energies]
    ans['endpoint_dimensionless_bending_difference_lower']=float((energies[1]-energies[0]).a)-1.e-12
    if float(crosslo.a)<=0 or float(cmin.a)<=0:raise ValueError(ans)
    return ans


if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('exterior',type=Path);a.add_argument('overlays',nargs=2,type=Path)
    a.add_argument('--angles',type=int,default=480)
    q=a.parse_args();print(json.dumps(bound(q.exterior,q.overlays,q.angles)),flush=True)
