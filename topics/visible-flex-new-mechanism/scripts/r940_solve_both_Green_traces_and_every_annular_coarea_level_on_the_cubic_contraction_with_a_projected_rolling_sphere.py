"""Measure both true Green boundary traces and all interior levels on the cubic closed carrier."""
import json
import sys
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import brentq

from broad_profile import H, R, eta, meridian, expansion, row, mul, lift, const, inverse_sqrt, RoundedReleasedDisk
from convex_distributions import POLYS, atom, ring_basis
from full_plate import S
from true_two_ends import solve
from strong_polar_source import flatten_material, patch_six, world
from joined_material import member
from complete_green_ranges import integrate


def contraction(a):
    x, v, d, j = a
    o = 1-x
    return 1-o**3, 3*o**2*v, 3*o**2*d-6*o*v*v, 3*o**2*j-18*o*v*d+6*v**3


def ellipse_growth(y):
    t = np.maximum(y-H-.04, 0.)
    return t**4/50, 4*t**3/50, 12*t**2/50, 24*t/50


def strong_minus_weak(L, axes):
    ga, gw = leggauss(64)
    ts = [0., .04, brentq(lambda t: meridian(t,L)[1][0]-H-.04, 0.,1.), .96, 1.]
    val = 0.
    for lo, hi in zip(sorted(ts), sorted(ts)[1:]):
        t = (lo+hi)/2+(hi-lo)/2*ga
        a,y = meridian(t,L)
        v = axes[:,None]*contraction(a)[1]+np.array([eta,1.])[:,None]*(expansion(y[0])[1]+ellipse_growth(y[0])[1])*y[1]
        speeds = np.hypot(v,y[1])
        val += (hi-lo)/2*(gw@(speeds[0]-speeds[1]))
    top = expansion(H+L)[0]+ellipse_growth(H+L)[0]
    return val+(eta-1)*top+.000037162472648871736-.00008692129283460834


def physical_row(waist, labels, t, L, mix):
    z,n = waist.waist_complex(labels)
    core=z-R*n
    hc=mul(core.real,n.real)+mul(core.imag,n.imag)
    a,y,weights=ring_basis(np.full(len(labels),t),L)
    aa=contraction(a)
    yy=row(y)
    yp=row(y[1:])
    center=mul(row(aa),core)
    slope=const(0.,len(labels))
    for k in np.flatnonzero(mix.sum(axis=0)>0):
        h,e=atom(n,k)
        w,wp,wpp,wppp=sum(ww*mu for ww,mu in zip(weights,mix[:,k]) if mu>0)
        center+=mul(lift(yy,w,wp,wpp),e)
        slope+=mul(lift(yy,wp,wpp,wppp),h)
    h,e=atom(n,2)
    w,wp,wpp,wppp=ellipse_growth(y[0])
    center+=mul(lift(yy,w,wp,wpp),e)
    slope+=mul(lift(yy,wp,wpp,wppp),h)
    nh=mul(yp,n)
    nv=-mul(row(aa[1:]),hc)-mul(yp,slope)
    inv=inverse_sqrt(mul(nh.real,nh.real)+mul(nh.imag,nh.imag)+mul(nv,nv))
    zz=center+R*mul(nh,inv)
    result=np.stack((zz.real,yy+R*mul(nv,inv),zz.imag),axis=-1)
    result[:,0,1]+=.030
    return result


def annular_levels(V,F,u):
    vec=V[F]
    v,w=vec[:,1]-vec[:,0],vec[:,2]-vec[:,0]
    n=np.cross(v,w)
    norm=np.linalg.norm(n,axis=1)
    if np.min(norm)<=0:
        raise ArithmeticError("zero-area physical triangle")
    basis=np.stack((np.cross(v-w,n),np.cross(w,n),np.cross(n,v)),axis=1)/norm[:,None,None]**2
    du=np.einsum('fij,fi->fj',basis,u[F]-u[F][:,:1])
    return integrate(V,F,u,np.linalg.norm(du,axis=1),norm/2)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    root,out=map(Path,sys.argv[2:4])
    out.mkdir(exist_ok=True)
    for j in range(2):
        with np.load(member(root,f'new-whole-four-measure-contraction-and-actual-both-traces-{j}.npz')) as d:
            V0,F,old,strip=d['V'],d['F'],d['side_six'],d['strip_six']
            regs,s,ts,mix=d['registered_s'],d['s'],d['t'],d['mixture']
            n=int(d['n'])
            POLYS[:]=list(d['polynomial_supports'])
            old_u=d['u']
        with np.load(member(root,f'selected-new-entire-trace-controlled-annulus-and-physical-sections-{j}.npz')) as d:
            patch=d['patch_params']
            amp=float(d['patch_amplitude'])
        P=n*(s[1]-s[0])
        waist=RoundedReleasedDisk(root,P,cfg)
        z,nv=waist.waist_complex(np.array([0.,P/4]))
        core=(z-R*nv)[:,0]
        axes=np.array([core[0].real,core[1].imag])
        L=brentq(lambda l:strong_minus_weak(l,axes),2.14,2.16,xtol=4e-14)
        side=np.stack([physical_row(waist,labels,t,L,mix) for labels,t in zip(regs,ts)])
        first=len(strip)*n
        last=first+len(side)*n
        rim=old[-1,:,0][:,[0,2]]
        xy=V0[last:].reshape(-1,n,3)[:,:,[0,2]]
        ro=np.linalg.norm(rim,axis=1)
        nr=len(xy)
        blend=(1-(np.arange(nr)+1)/nr)[:,None]*S((np.linalg.norm(xy,axis=2)-.351)/(ro[None]-.351))[0]
        p=xy+blend[:,:,None]*(side[-1,:,0][:,[0,2]]-rim)[None]
        x,z=flatten_material(p.reshape(-1,2))
        cap=patch_six(world(x,z,H+L+.030),patch,amp)
        V=np.vstack((V0[:first],side[:,:,0].reshape(-1,3),cap[:,0]))
        ff=F[(F>=last-n).all(axis=1)]
        tt=V[ff][:,:,[0,2]]
        b,c=tt[:,1]-tt[:,0],tt[:,2]-tt[:,0]
        det=b[:,0]*c[:,1]-b[:,1]*c[:,0]
        orient=float(min(abs(det))) if min(det)*max(det)>0 else -float(min(abs(det)))
        if orient<=0:
            raise ArithmeticError(('chosen polar triangulation crosses',min(det),max(det)))
        np.savez_compressed(out/f'physical-rolling-cubic-complete-surface-and-regular-polar-jets-{j}.npz',
                            V=V,F=F,L=L,strip_six=strip,side_six=side,polar_six=cap,registered_s=regs,t=ts,s=s,
                            lower_reflection=[1.,-1.,1.],mixture=mix,polynomial_supports=np.array(POLYS),
                            patch_params=patch,patch_amplitude=amp)
        J,data,u,adj,G=solve(V,F,n,2*np.pi*H/P)
        np.savez_compressed(out/f'actual-Green-solution-both-traces-and-world-stress-on-the-cubic-sphere-{j}.npz',
                            u=u,adj=adj,G=G,J=J,q=u[:n],p=u[-n:])
        print('TRUE_CUBIC_ROLLING_HEMISPHERE_TRACES',j,json.dumps(dict(**data,L=L,axes=axes.tolist(),orientation=orient)),flush=True)
        for desc,points,field in [('four-sector-parent',V0,old_u),('new-cubic',V,u)]:
            levels,left,right,report=annular_levels(points,F,field)
            np.savez_compressed(out/f'every-{desc}-annular-Green-level-on-the-same-two-end-form-{j}.npz',
                                levels=levels,left=left,right=right,report=json.dumps(report))
            print('ACTUAL_COAREA_SAME_SINGLE_TWO_END_FIELD',desc,j,json.dumps(report),flush=True)


if __name__=='__main__':
    main()
