"""Closed double-periodic length-matched normal completion of R798.

Both w and y are material periods (2*pi and 1). y is true section arclength
divided by its full initial length. This module evaluates the closed torus
of Section 6, without the extra marked body of Section 7. Small-thickness
existence is analytical; choosing a finite d0 here is a numerical choice.
"""
from functools import lru_cache
import numpy as np
import jax
jax.config.update("jax_enable_x64",True)
import jax.numpy as j
from jax import lax
from r740_rolled_disk_seed import rule
import r798_closed_bour_annulus_two_jets as front


def scalar_root(fun,guess,lower,upper):
    def solve(g,ignored):
        def advance(i,br):
            lo,hi=br
            mid=(lo+hi)/2
            return lax.cond(g(mid)<=0,lambda: (mid,hi),lambda: (lo,mid))
        lo,hi=lax.fori_loop(0,64,advance,(lower,upper))
        ok=(g(lower)<=0)&(g(upper)>=0)
        return j.where(ok,(lo+hi)/2,j.nan)
    return lax.custom_root(fun,guess,solve,lambda g,b: b/g(j.ones_like(b)))


@lru_cache(maxsize=32)
def model(phase,d0,order):
    a,b,V=front.A,front.B,front.HALF_SECTOR
    nodes,weights=map(j.asarray,rule(order))
    h=front.MAX_PITCH*np.sin(phase)**2
    def integrate(fun,x0,x1):
        return (x1-x0)*j.tensordot(weights,jax.vmap(fun)(x0+(x1-x0)*nodes),axes=1)
    def beta(s):
        return j.pi*s**3*(10-15*s+6*s*s)
    def ics(s):
        return integrate(lambda x: j.array([j.cos(beta(x)),j.sin(beta(x))]),0.,s)
    k=ics(1.)[1]

    def setup(pitch):
        sh,omega=front.constants(pitch)
        def rawu(s):
            r=1-a*j.sin(2*s)
            return (1-(pitch/r)**2)*(1+(b*j.sin(s)/(2*a*j.cos(2*s)))**2)
        u2=jax.grad(jax.grad(rawu))
        def rate(w):
            n=j.floor(w/j.pi)
            s=w-(n+.5)*j.pi
            rr=1-a*j.sin(2*s)
            rp=-2*a*j.cos(2*s)
            dist=s-sh
            def near():
                root=integrate(lambda z: (1-z)*u2(sh+z*dist),0.,1.)
                return -j.abs(rp)*dist*j.sqrt(root)
            def away():
                z0p=-b*j.sin(s)
                rad=(1-(pitch/rr)**2)*(rp**2+z0p**2)-(rp/omega)**2
                return j.where(dist<0.,1.,-1.)*j.sqrt(rad)
            zp=j.where(j.mod(n,2)==0,1.,-1.)*lax.cond(j.abs(s)<.24,near,away)
            return j.array([zp,-pitch*omega*zp/(rr**2-pitch**2)])
        if pitch!=0.:
            cuts=j.array(np.unique(np.r_[np.linspace(0.,np.pi,17),np.pi/2+sh,
                                          np.pi/2-.24,np.pi/2+.24]))
            pieces=jax.vmap(lambda l,r: integrate(rate,l,r))(cuts[:-1],cuts[1:])
            cum=j.vstack((j.zeros((1,2)),j.cumsum(pieces,axis=0)))
            tab=cum-cum[-1]/2
        def scalar_data(w):
            r=1+a*j.sin(2*w)
            rp=2*a*j.cos(2*w)
            z0p=b*j.cos(w)
            if pitch==0.:
                z,chi=b*j.sin(w),0.
                zp=z0p
            else:
                n=j.floor(w/j.pi)
                wh=w-n*j.pi
                idx=j.clip(j.searchsorted(cuts,wh,side="right")-1,0,cuts.size-2)
                z,chi=j.where(j.mod(n,2)==0,1.,-1.)*(tab[idx]+integrate(rate,cuts[idx],wh))
                zp=rate(w)[0]
            root=j.sqrt(r*r-pitch*pitch)
            rho=root/omega
            rhop=r*rp/(omega*root)
            denom=j.sqrt(rp*rp+z0p*z0p)*r
            nr=-r*r*zp/(omega*rho*denom)
            na=-pitch*rhop/denom
            nz=rhop*rho*omega/denom
            return r,rho,z,chi,nr,na,nz
        def coefficients(w):
            r,rho,_,_,nr,na,_=scalar_data(w)
            return r,-omega**2*rho*nr,omega**2*(nr*nr+na*na)
        def surface(w,v,q):
            _,rho,z,chi,nr,na,nz=scalar_data(w)
            t=j.pi*j.cos(w)/2+v
            phi=chi+omega*t
            c,s=j.cos(phi),j.sin(phi)
            return j.array([(rho+q*nr)*c-q*na*s,(rho+q*nr)*s+q*na*c,z+pitch*t+q*nz])
        return coefficients,surface

    coeff0,_=setup(0.)
    coeff,world=setup(h)
    def amp(c,q):
        r,bvv,cvv=c
        return r*r+q*(-2*bvv+q*cvv)
    def arc_integral(c,d,s):
        r=c[0]
        def speed(u):
            ang=beta(u)
            height=d*ics(u)[1]
            return j.sqrt(100*j.cos(ang)**2*amp(c,height)/(r*r)+j.sin(ang)**2)
        return integrate(speed,0.,s)
    def fee(c,d):
        r,bvv,cvv=c
        q=k*d
        diff=q*(-2*bvv+q*cvv)/(j.sqrt(amp(c,q))+r)
        return 2*V*diff+2*d*arc_integral(c,d,1.)
    def field(uv):
        w,y=uv
        c0=coeff0(w)
        c=coeff(w)
        r=c[0]
        target=fee(c0,d0)
        if h==0.:
            d=d0
        else:
            d=scalar_root(lambda dd: fee(c,dd)-target,j.array(d0),
                          j.array(.1*d0),j.array(10*d0))
        length=j.mod(y,1.)*(4*V*r+target)
        straight=2*V*r
        bend=d*arc_integral(c,d,1.)
        back=2*V*j.sqrt(amp(c,k*d))
        def round_part(signed_length,right):
            # A left bend is the reversed radial-level traversal of a right bend.
            target_arc=signed_length if right else bend-signed_length
            s=scalar_root(lambda u: d*arc_integral(c,d,u)-target_arc,
                          j.array(.5),j.array(0.),j.array(1.))
            ic,is_=ics(s)
            return ((V+10*d*ic/r) if right else (-V-10*d*ic/r)),d*is_
        def front_part():
            return -V+length/r,j.array(0.)
        def remaining():
            def middle():
                return V-(length-straight-bend)/j.sqrt(amp(c,k*d)),k*d
            return lax.cond(length<=straight+bend,
                            lambda: round_part(length-straight,True),
                            lambda: lax.cond(length<=straight+bend+back,middle,
                                    lambda: round_part(length-straight-bend-back,False)))
        v,q=lax.cond(length<=straight,front_part,remaining)
        return world(w,v,q)
    def jet(uv):
        f=field(uv)
        d=jax.jacfwd(field)(uv)
        dd=jax.jacfwd(jax.jacfwd(field))(uv)
        return j.stack((f,d[:,0],d[:,1],dd[:,0,0],dd[:,0,1],dd[:,1,1]))
    return jax.jit(jax.vmap(jet))


def chart_jet(w,y,phase=0.,order=16,d0=.0001):
    """Full closed torus, world XYZ, F,Fw,Fy,Fww,Fwy,Fyy."""
    w,y=np.broadcast_arrays(np.asarray(w,float),np.asarray(y,float))
    uv=np.column_stack((w.ravel(),y.ravel()))
    return np.asarray(model(float(phase),float(d0),int(order))(uv)).reshape(w.shape+(6,3))
