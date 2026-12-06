"""Eight finite, intrinsically flat tongues on an actual eccentric lower lid.

The new material coordinates are (sigma,u), r=rho(u)+sigma. The domain is
0 <= sigma <= aperture - rho(u). Six derivatives are partials in (sigma,u).
The output ring uses sigma=0, the old circular seam is the other boundary.
"""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import hashlib
import json
import math
import time

import numpy as np


def step(x):
    v = np.clip(x,0.,1.)
    return v**3*(10.-15.*v+6.*v*v), 30.*v*v*(1.-v)**2


class Tongues:
    def __init__(self, config):
        self.c = config
        self.nodes,self.weights = np.polynomial.legendre.leggauss(config["gauss_order"])

    def edge(self,u):
        c=self.c
        u=np.asarray(u)
        n=c["count"]
        group=np.floor(n*u/(2*np.pi)+.5).astype(int)
        delta=u-2*np.pi*group/n
        t=delta/c["half_angle"]
        bump=np.zeros_like(t)
        d=np.zeros_like(t)
        dd=np.zeros_like(t)
        mask=np.abs(t)<1.
        w=t[mask]
        g=1.-w*w
        h=np.exp(-w*w/g)
        first=-2*w/g**2
        bump[mask]=h
        d[mask]=h*first/c["half_angle"]
        dd[mask]=h*(first**2-2/g**2-8*w*w/g**3)/c["half_angle"]**2
        size=c["indent"]
        return c["base_edge"]-size*bump,-size*d,-size*dd,group%n,delta

    def field(self,t,sigma,u):
        c=self.c
        sigma,u=np.broadcast_arrays(np.asarray(sigma,dtype=float),np.asarray(u,dtype=float))
        shape=u.shape
        u=u.reshape(-1)
        sigma=sigma.reshape(-1)
        rho,rp,rpp,group,d=self.edge(u)
        radius=rho+sigma
        if np.any(sigma< -1e-13) or np.any(radius>c["aperture"]+1e-13):
            raise ValueError("Outside the specified material annulus")
        angle=2*np.pi*group/c["count"]
        e=np.column_stack((np.cos(angle),np.sin(angle),np.zeros_like(u)))
        f=np.column_stack((-np.sin(angle),np.cos(angle),np.zeros_like(u)))
        normal=np.zeros_like(e)
        normal[:,2]=1.
        co,si=np.cos(d),np.sin(d)
        x,y=radius*co,radius*si
        length=c["root"]-x
        active=(np.abs(d)<c["half_angle"]) & (length>0.)
        alpha=c["angle_max"]*np.sin(.5*np.pi*t*(group+1)/c["count"])
        theta=np.zeros_like(x)
        theta_l=np.zeros_like(x)
        height=np.zeros_like(x)
        shift=np.zeros_like(x)
        cuts=np.array([0.,c["angle_rise"],c["angle_fall_start"],c["angle_stop"]])
        for row in np.flatnonzero(active):
            l=length[row]
            a=alpha[row]
            for lo,hi0 in zip(cuts[:-1],cuts[1:]):
                hi=min(l,hi0)
                if hi<=lo:
                    continue
                s=(lo+hi)/2+(hi-lo)*self.nodes/2
                h1,d1=step(s/cuts[1])
                h2,d2=step((cuts[-1]-s)/(cuts[-1]-cuts[-2]))
                th=a*h1*h2
                height[row]+=(hi-lo)*np.dot(self.weights,np.sin(th))/2
                shift[row]+=(hi-lo)*np.dot(self.weights,2*np.sin(th/2)**2)/2
            h1,d1=step(l/cuts[1])
            h2,d2=step((cuts[-1]-l)/(cuts[-1]-cuts[-2]))
            theta[row]=a*h1*h2
            theta_l[row]=a*(d1*h2/cuts[1]-h1*d2/(cuts[-1]-cuts[-2]))
        xder=np.cos(theta)[:,None]*e-np.sin(theta)[:,None]*normal
        ynormal=np.sin(theta)[:,None]*e+np.cos(theta)[:,None]*normal
        xsecond=theta_l[:,None]*ynormal
        xs,ys=co,si
        xu,yu=rp*co-radius*si,rp*si+radius*co
        xuu,yuu=(rpp-radius)*co-2*rp*si,(rpp-radius)*si+2*rp*co
        def jet(ax,ay):
            return ax[:,None]*xder+ay[:,None]*f
        position=(x+shift)[:,None]*e+y[:,None]*f+height[:,None]*normal
        six=np.stack([position,jet(xs,ys),jet(xu,yu),xs[:,None]**2*xsecond,
                      jet(-si,co)+(xs*xu)[:,None]*xsecond,
                      jet(xuu,yuu)+xu[:,None]**2*xsecond],axis=1)
        return (six.reshape(shape+(6,3)),ynormal.reshape(shape+(3,)),
                theta_l.reshape(shape),rho.reshape(shape),rp.reshape(shape))


def directed(c):
    v={k:Q(str(x)) for k,x in c.items() if isinstance(x,(float,int))}
    r,rs,ell=v["r"],v["roll"],v["top_radius"]
    angle=v["angle_max"]
    g0=v["angle_stop"]*angle
    slope=angle/(1-angle**2/2)
    second=angle*Q(15,8)/min(v["angle_rise"],v["angle_stop"]-v["angle_fall_start"])/(1-angle**2/2)**3
    gx,gy=Q(15,8)/Q(".15"),Q(15,8)/Q(".045")
    hcut=6/Q(".15")**2+6/Q(".045")**2+2*gx*gy
    gradient=slope+g0*(gx+gy)
    hessian=second+2*slope*(gx+gy)+g0*hcut
    assert hessian<Q("1.4")<1/r and gradient<Q(".0043")
    assert (v["root"]**2+Q(".09")**2)<Q("1.019")**2
    assert Q(".8")<Q(".95")<v["base_edge"]-v["indent"]-Q(".001")
    assert v["base_edge"]*(1-v["half_angle"]**2/2)>v["root"]
    assert v["base_edge"]-v["indent"]>2*r
    # At phases in [0,1] all heights are nonnegative and the completed lower
    # graph has a true supporting convex cap underneath the perturbed island.
    d0=ell-Q("1.019")-r*gradient
    dv=g0+r*gradient**2/2
    assert d0>Q(".019") and d0*d0>2*rs*dv+dv*dv
    assert d0*d0>r*r*gradient**2
    assert (ell-Q("1.019"))**2>2*r*g0
    loss=v["aperture"]-v["base_edge"]+v["indent"]+g0+r*angle
    assert loss<Q(".03105") and v["old_cross_lower"]-loss>Q(".00905")
    return {k:str(x) for k,x in {"graph_height":g0,"graph_gradient":gradient,
            "graph_hessian":hessian,"minimum_spare_horizontal_centres":d0,
            "maximum_interior_top_loss":dv,"remaining_six_cross_margin":v["old_cross_lower"]-loss,
            "minimum_opening_radius":v["base_edge"]-v["indent"]}.items()}


def main():
    cli=argparse.ArgumentParser()
    cli.add_argument("config",type=Path);cli.add_argument("output",type=Path)
    args=cli.parse_args()
    c=json.loads(args.config.read_text())
    dest=args.output
    dest.mkdir(parents=True,exist_ok=True)
    start=time.perf_counter()
    proof=directed(c)
    obj=Tongues(c)
    thresholds=np.linspace(-c["half_angle"],c["half_angle"],145)
    angles=2*np.pi*np.arange(c["count"])/c["count"]
    u=np.unique(np.mod(np.r_[2*np.pi*np.arange(1024)/1024,
                        (angles[:,None]+thresholds[None,:]).ravel()],2*np.pi))
    fractions=np.array([0.,.03,.10,.21,.39,.60,.82,1.])
    rho=obj.edge(u)[0]
    sigma=fractions[:,None]*(c["aperture"]-rho[None,:])
    rows=[]
    for idx,t in enumerate(np.linspace(0.,1.,c["times"])):
        j,N,k,R,Ru=obj.field(t,sigma,u[None,:])
        rmat=sigma+R
        # Exact inverse-frame tangent columns for Euclidean polar source metric.
        orth0=j[:,:,1,:]
        orth1=(j[:,:,2,:]-Ru[:,:,None]*orth0)/rmat[:,:,None]
        E=np.stack([orth0,orth1],axis=-2)
        gram=E@np.swapaxes(E,-1,-2)
        error=np.max(np.abs(np.linalg.eigvalsh(gram)-1.))
        if not np.all(np.isfinite(j)) or error>3e-13:
            raise AssertionError("Actual Cartesian tangent and second derivative check failed")
        file=dest/f"eight-actual-lower-tongues-{idx:02d}.npz"
        np.savez_compressed(file,sigma=sigma,u=u,radial_fraction=fractions,jets=j,
                            normals=N,meridian_curvature=k,inner_radius=rho,
                            time=t,geometry=c["geometry_description"])
        rows.append(dict(time=t,angles=len(u),points=k.size,gram_error=error,
                         max_curvature=float(np.max(np.abs(k))),
                         max_height=float(j[...,0,2].max()),
                         file=file.name,sha256=hashlib.sha256(file.read_bytes()).hexdigest()))
        print("LOWER_ACTUAL",json.dumps(rows[-1]),flush=True)
    out=dict(directed=proof,rows=rows,seconds=time.perf_counter()-start,configuration=c)
    (dest/"summary.json").write_text(json.dumps(out,indent=2))
    print("LOWER_PROOF",json.dumps(proof),flush=True)


if __name__=="__main__":
    main()
