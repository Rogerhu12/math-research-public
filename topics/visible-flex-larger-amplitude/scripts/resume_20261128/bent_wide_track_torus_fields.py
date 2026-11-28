"""Noncentral closed meridian shape fields for the R803 target."""
from functools import lru_cache
import numpy as np
import jax
jax.config.update("jax_enable_x64",True)
import jax.numpy as j
from jax import lax
from r740_rolled_disk_seed import rule
import r803_wide_dent_closed_track_torus as ref

A=ref.A
PER=ref.period(24)
PI=np.pi


def frames(s,t):
    s=np.asarray(s,float)
    theta=ref.stations(s.ravel(),float(t),24)
    cuts,tab=ref.table(float(t),24)
    ix=np.clip(np.searchsorted(cuts,theta,side='right')-1,0,len(cuts)-2)
    row=tab[ix]+ref.integrate(cuts[ix],theta,float(t),24)
    gx,gy,gxx,gyy,gxxx,gyyy=ref.rates(theta,t)
    sp=np.hypot(gx,gy)
    det=gx*gyy-gy*gxx
    curv=det/sp**3
    ks=(gx*gyyy-gy*gxxx)/sp**4-3*det*(gx*gxx+gy*gyy)/sp**6
    return np.column_stack((s.ravel(),1+row[:,0]+ref.dent(theta)[0],row[:,1],
                            gx/sp,gy/sp,curv,ks))


def keys(ns,nv):
    return [(m,k,sc,vc) for m in range(ns+1) for k in range(nv+1)
            for sc in range(1+(m>0)) for vc in range(1+(k>0))]


def ramp(z):
    q=j.clip(z,0.,1.)
    return q**4*(35+q*(-84+q*(70-20*q)))


def model(family,ns,nv,panels,order,jet):
    ix=np.asarray(keys(ns,nv))
    m,k,sc,vc=map(j.asarray,ix.T)
    q,wt=map(j.asarray,rule(order))
    mirror=family=="mirror"
    locked=family=="length-locked"
    par=j.asarray(np.stack([ix[:,2]==0,ix[:,2]==1,ix[:,2]==0],axis=-1))
    step=2*PI/panels
    nodes=PI+(j.arange(panels)[:,None]+q[None,:])*step
    eyez=j.array([0.,0.,1.])
    def row(frame,v,coeff):
        s,cx,cy,tx,ty,kap,ks=frame
        tang=j.array([tx,ty,0.]);nor=j.array([ty,-tx,0.])
        def bare(d,vv):
            loc=s+d
            c=j.array([cx,cy,0.])+d*tang-.5*d*d*kap*nor
            n=nor+d*kap*tang+.5*d*d*(ks*tang-kap*kap*nor)
            angular=2*PI*loc/PER
            vs=j.mod(vv,2*PI)-PI
            ls=j.mod(loc+PER/2,PER)-PER/2
            # Flat mask only on the genuine negative-curvature rectangle.
            ms=1-ramp((j.abs(ls)-.248)/.20)
            mv=1-ramp((j.abs(vs)-.10)/.30)
            mask=1-ms*mv
            ss=j.where(sc,j.sin(m*angular),j.cos(m*angular))
            ax=vv[:,None]*k[None,:]
            vvbas=j.where(vc[None,:],j.sin(ax),j.cos(ax))
            amp=coeff*(par if mirror else 1.)
            delta=(vvbas*ss[None,:])@amp
            witness=j.where(sc,0.,j.cos(PI*m))*j.where(vc,0.,1.)
            axial=(1-j.cos(angular))/2
            delta=delta.at[:,0].add(-axial*(witness@amp[:,0]))
            radial=j.cos(vv)[:,None]*n+j.sin(vv)[:,None]*eyez
            return c+A*radial+mask[:,None]*delta,mask[:,None]*radial
        def raw(d,vv):
            val,der=jax.jvp(lambda vvv:bare(d,vvv),(vv,),(j.ones_like(vv),))
            return val[0],val[1],der[0],der[1]
        def pos(d,vv):
            if not locked:
                if jet=="roots":return j.zeros((vv.size,3))
                return bare(d,vv)[0]
            _,_,dv,dr=raw(d,nodes.ravel())
            def length(ell):
                return j.sum(j.linalg.norm(dv+ell*dr,axis=-1).reshape(panels,order)*wt)*step
            def fun(el):
                return length(el)-2*PI*A
            def solve(f,start):
                def step_new(i,old):
                    value,slope=jax.jvp(f,(old,),(j.ones_like(old),))
                    return old-value/j.where(j.abs(slope)>1e-8,slope,1e-8)
                return lax.fori_loop(0,10,step_new,start)
            ell=lax.custom_root(fun,j.array(0.),solve,lambda g,b:b/g(j.ones_like(b)))
            speed=j.linalg.norm(dv+ell*dr,axis=-1).reshape(panels,order)
            prefix=j.concatenate((j.zeros(1),j.cumsum(step*(speed@wt))))
            target=A*j.mod(vv-PI,2*PI)
            ii=j.clip(j.searchsorted(prefix,target,side="right")-1,0,panels-1)
            lo=PI+ii*step
            def short(alpha):
                vn=(lo[:,None]+alpha[:,None]*q).ravel()
                _,_,dvp,drp=raw(d,vn)
                norm=j.linalg.norm(dvp+ell*drp,axis=-1).reshape(-1,order)
                return alpha*(norm@wt)+prefix[ii]-target
            def solve_arc(f,x):
                def update(i,u):
                    val,slope=jax.jvp(f,(u,),(j.ones_like(u),))
                    return u-val/j.maximum(slope,1e-10)
                return lax.fori_loop(0,5,update,x)
            u=lax.custom_root(short,(target-prefix[ii])/j.maximum(speed[ii,0],1e-8),
                              solve_arc,lambda g,b:b/g(j.ones_like(b)))
            value,direction=bare(d,lo+u)
            if jet=='roots':
                return j.stack((j.full_like(vv,fun(ell)),short(u),j.minimum(u,step-u)),axis=-1)
            loc=s+d
            axial=(1-j.cos(2*PI*loc/PER))/2
            wr=ramp((j.abs(j.mod(loc+PER/2,PER)-PER/2)-.248)/.20)
            normal_x=(nor+d*kap*tang+.5*d*d*(ks*tang-kap*kap*nor))[0]
            return (value+ell*direction).at[:,0].add(-ell*axial*wr*normal_x)
        one=j.ones_like(v)
        zero=j.array(0.)
        def derivatives(d,vv):
            fs=jax.jvp(lambda dd:pos(dd,vv),(d,),(j.array(1.),))[1]
            fv=jax.jvp(lambda va:pos(d,va),(vv,),(one,))[1]
            return fs,fv
        f=pos(zero,v)
        if jet=='position' or jet=='roots':return f
        fs,fv=derivatives(zero,v)
        if not jet:return j.stack((f,fs,fv),axis=-2)
        fss,fsv=jax.jvp(lambda d:derivatives(d,v),(zero,),(j.array(1.),))[1]
        fvv=jax.jvp(lambda vv:derivatives(zero,vv)[1],(v,),(one,))[1]
        return j.stack((f,fs,fv,fss,fsv,fvv),axis=-2)
    return jax.vmap(row,in_axes=(0,None,None))


@lru_cache(maxsize=80)
def compiled(fam,ns,nv,pan,order,jet):
    return jax.jit(model(fam,ns,nv,pan,order,jet))


def eval_jet(s,v,t,coeff,family,ns,nv,pan,order):
    # Rectangular blocks share implicit meridian solves; unstructured queries
    # are grouped by longitude, preserving original material order.
    s,v=np.broadcast_arrays(np.asarray(s,float),np.asarray(v,float))
    shape=s.shape
    sl,ix=np.unique(s.ravel(),return_inverse=True)
    vl,iv=np.unique(v.ravel(),return_inverse=True)
    fn=compiled(family,ns,nv,pan,order,True)
    if len(sl)*len(vl)<=max(10000,3*s.size):
        fr=frames(sl,t);rows=[]
        for i in range(0,len(fr),4):
            rows.append(np.asarray(fn(j.array(fr[i:i+4]),j.array(vl),j.array(coeff))))
        val=np.concatenate(rows,axis=0)[ix,iv]
    else:
        val=np.empty((s.size,6,3))
        for i,si in enumerate(sl):
            use=np.flatnonzero(ix==i)
            val[use]=np.asarray(fn(j.array(frames([si],t)),j.array(v.ravel()[use]),j.array(coeff)))[0]
    if not np.all(np.isfinite(val)):raise FloatingPointError("nonfinite physical meridian field")
    return val.reshape(shape+(6,3))
