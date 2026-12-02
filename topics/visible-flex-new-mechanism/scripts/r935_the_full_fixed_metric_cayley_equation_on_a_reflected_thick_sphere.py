"""Full fixed-metric Cayley closure on a smooth, reflected material sphere.

A physical equatorial Fourier coefficient pins the load. Both hemispheres
and the regular poles are part of every spherical-harmonic space. All
remaining coefficients vary in the nonlinear solve. The pole Green fields
provide only its initial iterate. Independently reconstruct smooth positions
from all three rotated one-forms, then measure the actual material Gram.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from time import monotonic_ns

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import CubicSpline
from scipy.sparse.linalg import LinearOperator, lsmr

from r935_cubic_rational_rotation_closure_on_the_thick_octic import ThickPade
from r935_longdouble_refined_meridian_and_rotation_fields import _fraction, _json_numbers
from r935_matched_quadratic_pole_and_physical_rotation_derivatives import PoleGreenGrid


def dots(a,b):
    return np.sum(a*b,axis=-1)


def radial(z,L):
    """Normalized associated Legendre functions and theta rates. No factorials."""
    z=np.asarray(z,dtype=float)
    u=np.sqrt(np.maximum(0.,1-z*z))
    diag=np.ones(len(z))
    dt=np.zeros(len(z))
    out={}
    for m in range(L+1):
        if m:
            factor=-np.sqrt((2*m+1)/(2*m))
            diag,dt=factor*u*diag,factor*(z*diag+u*dt)
        v=np.empty((len(z),L-m+1))
        d=np.empty_like(v)
        v[:,0],d[:,0]=diag,dt
        if m<L:
            c=np.sqrt(2*m+3.)
            v[:,1],d[:,1]=c*z*diag,c*(-u*diag+z*dt)
        for l in range(m+2,L+1):
            k=l-m
            a=np.sqrt((4*l*l-1.)/(l*l-m*m))
            b=np.sqrt(((l-1)**2-m*m)/(4.*(l-1)**2-1))
            v[:,k]=a*(z*v[:,k-1]-b*v[:,k-2])
            d[:,k]=a*(-u*v[:,k-1]+z*d[:,k-1]-b*d[:,k-2])
        out[m]=v,d
    return out


class Basis:
    def __init__(self,z,p,L,kind):
        self.z,self.p,self.L=np.asarray(z),np.asarray(p),L
        self.u=np.sqrt(np.maximum(0.,1-self.z*self.z))
        if np.min(self.u)<=0:
            raise ValueError("evaluate the regular basis via interior latitudes")
        profiles=radial(z,L)
        sine=[True,False,True] if kind=="axial" else [False,True,False]
        parity=[1,1,0] if kind=="axial" else [0,0,1]
        self.blocks,self.keys,self.degrees=[],[],[]
        for k in range(3):
            blocks=[]
            for m in range(L+1):
                if m==0 and sine[k]:
                    continue
                ls=np.arange(m+parity[k],L+1,2)
                if not len(ls):
                    continue
                v,d=profiles[m]
                v=v[:,ls-m]
                d=d[:,ls-m]
                start=len(self.keys)
                self.keys.extend((k,int(l),m) for l in ls)
                self.degrees.extend(ls)
                blocks.append((m,slice(start,start+len(ls)),v,d,v/self.u[:,None]))
            mode=np.array([b[0] for b in blocks])[:,None]
            arg=mode*self.p[None,:]
            factor=np.where(mode==0,1.,np.sqrt(2.))
            angles=factor*(np.sin(arg) if sine[k] else np.cos(arg))
            derivative=factor*mode*(np.cos(arg) if sine[k] else -np.sin(arg))
            self.blocks.append((blocks,angles,derivative))
        self.degrees=np.array(self.degrees)
        self.size=len(self.keys)

    def apply(self,coeff):
        shp=(len(self.z),len(self.p),3)
        value,theta,phi=(np.empty(shp) for _ in range(3))
        for k,(blocks,a,da) in enumerate(self.blocks):
            V,T,P=(np.empty((len(self.z),len(blocks))) for _ in range(3))
            for i,(_,sl,v,d,b) in enumerate(blocks):
                c=coeff[sl]
                V[:,i],T[:,i],P[:,i]=v@c,d@c,b@c
            value[:,:,k]=V@a
            theta[:,:,k]=T@a
            phi[:,:,k]=P@da
        return value,theta,phi

    def adjoint(self,vv,tt,pp):
        out=np.empty(self.size)
        for k,(blocks,a,da) in enumerate(self.blocks):
            va=None if vv is None else vv[:,:,k]@a.T
            ta=None if tt is None else tt[:,:,k]@a.T
            pa=None if pp is None else pp[:,:,k]@da.T
            for i,(_,sl,v,d,b) in enumerate(blocks):
                c=np.zeros(sl.stop-sl.start)
                if va is not None:
                    c+=v.T@va[:,i]
                if ta is not None:
                    c+=d.T@ta[:,i]
                if pa is not None:
                    c+=b.T@pa[:,i]
                out[sl]=c
        return out

    def pin(self):
        # Physical sine coefficient 2*mean_p(w_z*sin(3p)) at z=0.
        v=radial(np.array([0.]),self.L)[3][0][0]
        return np.array([np.sqrt(2.)*v[l-3] if k==2 and m==3 else 0.
                         for k,l,m in self.keys])


def mesh(nz,npang,offset=0.):
    z,w=leggauss(nz)
    return (z+1)/2,w/2,2*np.pi*(np.arange(npang)+offset)/npang


def reference(g,P,z,p):
    z=np.asarray(z)
    s=g.shape_at(np.arctanh(z))
    u=np.sqrt(1-z*z)
    c,si=np.cos(p)[None,:],np.sin(p)[None,:]
    rho,V,rx=(np.asarray(v,dtype=float)[:,None] for v in (s.rho,s.V,s.rhox))
    sc=np.sqrt(np.asarray(P,dtype=float))
    shape=(len(z),len(p),3)
    X,E,H=(np.empty(shape) for _ in range(3))
    X[:,:,0],X[:,:,1],X[:,:,2]=rho*c/sc[0],rho*si/sc[1],z[:,None]
    E[:,:,0],E[:,:,1],E[:,:,2]=-rx*c/(u[:,None]*sc[0]),-rx*si/(u[:,None]*sc[1]),-u[:,None]
    H[:,:,0],H[:,:,1],H[:,:,2]=-V*si/sc[0],V*c/sc[1],0.
    return X,E,H


class State:
    def __init__(self,g,P,z,weights,p,L):
        self.b=Basis(z,p,L,"axial")
        self.X,self.E,self.H=reference(g,P,z,p)
        self.area=np.sqrt(dots(np.cross(self.E,self.H),np.cross(self.E,self.H)))
        self.weight=weights[:,None,None]/len(p)
        self.rweight=np.sqrt(self.weight)/self.area[:,:,None]

    def defect(self,c):
        w,t,p=self.b.apply(c)
        A=t-np.cross(w,t)
        B=p-np.cross(w,p)
        residual=np.cross(A,self.H)-np.cross(B,self.E)
        return (w,t,p),residual

    def scores(self,c):
        _,r=self.defect(c)
        d=np.sqrt(dots(r,r))/self.area
        return dict(max=float(np.max(d)),rms=float(np.sqrt(np.sum(d*d*self.weight[:,:,0]))))

    def jac(self,fields,h):
        w,t,p=fields
        v,dt,dp=self.b.apply(h)
        A=dt-np.cross(v,t)-np.cross(w,dt)
        B=dp-np.cross(v,p)-np.cross(w,dp)
        return np.cross(A,self.H)-np.cross(B,self.E)

    def adjoint(self,fields,y):
        w,t,p=fields
        a=np.cross(self.H,y)
        b=-np.cross(self.E,y)
        return self.b.adjoint(np.cross(a,t)+np.cross(b,p),
                              a+np.cross(w,a),b+np.cross(w,b))


def seed_coefficients(g,rot,state):
    b=state.b
    nangle=rot[1].shape[1]
    if nangle<=2*b.L:
        raise ValueError("the incoming physical transfer lacks these angular coefficients")
    out=[]
    weights=state.weight[:,0,0]*len(b.p)
    xi=np.arctanh(b.z)
    xx=np.asarray(g.x,dtype=float)
    if max(xi)>max(xx):
        raise ValueError("incoming fields terminate before the quadrature")
    for order in range(1,5):
        f=np.fft.rfft(np.asarray(rot[order],dtype=float),axis=1)/nangle
        spl=[]
        for k in range(3):
            # Even meridian axial z, odd meridian axial x/y.
            sig=1 if k==2 else -1
            val=f[:,:,k]
            if k in (0,2):
                val=-val.imag*np.sqrt(2.)
            else:
                val=val.real*np.sqrt(2.)
                val[:,0]/=np.sqrt(2.)
            spl.append(CubicSpline(np.r_[-xx[::-1],xx],np.vstack([sig*val[::-1],val]))(xi))
        c=np.zeros(b.size)
        for k,(blocks,_,_) in enumerate(b.blocks):
            for m,sl,v,_,_ in blocks:
                c[sl]=v.T@(weights*spl[k][:,m])
        out.append(c)
    return out


def pinned_seed(seed,pin,load):
    amps=np.asarray([pin@v for v in seed])
    if abs(amps[0])<1.e-8:
        raise ValueError("the material equatorial threefold loading functional vanishes")
    target=load/amps[0]
    roots=np.polynomial.polynomial.polyroots(np.r_[-load,amps])
    real=[r.real for r in roots if abs(r.imag)<1.e-9 and r.real*target>0]
    t=min(real,key=lambda v:abs(v-target)) if real else target
    return sum(t**j*c for j,c in enumerate(seed,start=1)),dict(
        polynomial_parameter=float(t),pin_coefficients=amps.tolist(),
        pin_prediction=float(np.polynomial.polynomial.polyval(t,np.r_[0.,amps])))


def solve(state,c,load,opt):
    b=state.b
    pin=b.pin()
    pre=1/(1.+b.degrees)
    row=pin*pre
    pivot=int(np.argmax(abs(row)))
    free=np.arange(b.size)!=pivot
    def enforce(x):
        y=x.copy()
        y[pivot]+=(load-pin@y)/pin[pivot]
        return y
    def expand(v):
        y=np.empty(b.size)
        y[free]=np.asarray(v).ravel()
        y[pivot]=-(row[free]@y[free])/row[pivot]
        return pre*y
    def restrict(v):
        q=pre*v
        return q[free]-q[pivot]*row[free]/row[pivot]
    c=enforce(c)
    hist=[]
    for iteration in range(int(opt.get("newton",7))+1):
        fields,raw=state.defect(c)
        rr=raw*state.rweight
        val=float(np.linalg.norm(rr))
        rec=dict(iteration=iteration,rms=val,
                 maximum=float(np.max(np.sqrt(dots(raw,raw))/state.area)))
        hist.append(rec)
        if val<float(opt.get("stop_rms",3.e-12)) or iteration==int(opt.get("newton",7)):
            break
        def mv(v):
            return (state.jac(fields,expand(v))*state.rweight).ravel()
        def rmv(v):
            y=np.asarray(v).reshape(rr.shape)*state.rweight
            return restrict(state.adjoint(fields,y))
        A=LinearOperator((rr.size,b.size-1),matvec=mv,rmatvec=rmv,dtype=float)
        if iteration==0:
            d=np.cos(.731*np.arange(b.size-1))
            a=np.sin(.593*np.arange(rr.size))
            aa=float(a@mv(d))
            bb=float(d@rmv(a))
            rec["adjoint_relative_error"]=abs(aa-bb)/max(1.,abs(aa),abs(bb))
            if rec["adjoint_relative_error"]>3.e-10:
                raise ArithmeticError("nonlinear tangent and adjoint do not agree")
        sol=lsmr(A,-rr.ravel(),damp=float(opt.get("damping",1.e-9)),
                 atol=float(opt.get("linear_tolerance",1.e-10)),
                 btol=float(opt.get("linear_tolerance",1.e-10)),
                 conlim=3.e12,maxiter=int(opt.get("linear_iterations",180)))
        dx=expand(sol[0])
        rec["linear"]=dict(stop=int(sol[1]),iterations=int(sol[2]),residual=float(sol[3]),
                           normal=float(sol[4]),cond=float(sol[6]))
        rec["step_l2"]=float(np.linalg.norm(dx))
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
            trial=enforce(c+alpha*dx)
            _,v=state.defect(trial)
            if np.linalg.norm(v*state.rweight)<val:
                c=trial
                rec["accepted_step"]=alpha
                break
        else:
            rec["accepted_step"]=0.
            break
    return c,dict(history=hist,pin=float(pin@c),load=float(load),unknowns=b.size-1)

def rotate_delta(w,e):
    # Cayley(w)e-e = 2(w x e + w x (w x e))/(1+|w|^2).
    q=np.cross(w,e)
    return 2*(q+np.cross(w,q))/(1+dots(w,w))[:,:,None]


def equator_trace(g,P,L,c,nz,npang):
    # Independent meridian primitive from the physical north pole to the
    # entire equator. Its nonconstant vertical trace is the reflection gap.
    xx,ww=leggauss(nz)
    theta=(np.pi/4)*(xx+1)
    z=np.cos(theta)
    p=2*np.pi*(np.arange(npang)+.371)/npang
    b=Basis(z,p,L,"axial")
    w=b.apply(c)[0]
    X,E,H=reference(g,P,z,p)
    del X,H
    de=np.tensordot(ww*np.pi/4,rotate_delta(w,E),axes=(0,0))
    planar=de[:,2]-np.mean(de[:,2])
    fc=np.fft.rfft(planar)/npang
    return dict(maximum=float(np.max(abs(planar))),rms=float(np.sqrt(np.mean(planar**2))),
                absolute_spectrum=[float(abs(q)*(1 if j==0 or (npang%2==0 and j==npang//2) else 2))
                                   for j,q in enumerate(fc)],
                equator_vertical_mean=float(np.mean(de[:,2])))


def symmetric_cloud(X):
    return np.vstack((X.reshape(-1,3),X.reshape(-1,3)*np.array([1,1,-1])))


def moments(F,U,V,weights):
    cart=np.cross(U,V)
    density=dots(F,cart)*weights
    # Restoring the lower hemisphere doubles the even-z moments; odd-z
    # moments vanish. The common 4*pi factor cancels after volume division.
    vol=float(np.sum(density)/3)
    if vol<=0:
        raise ArithmeticError("position development has nonpositive oriented volume")
    mean=np.sum(F*density[:,:,None],axis=(0,1))/(4*vol)
    mean[2]=0
    Y=F-mean
    cen_density=dots(Y,cart)*weights
    third=np.einsum("ab,abi,abj,abk->ijk",cen_density,Y,Y,Y)/(6*vol)
    for i in range(3):
        for j in range(3):
            for k in range(3):
                if ((i==2)+(j==2)+(k==2))%2:
                    third[i,j,k]=0.
    return dict(volume=float(4*np.pi*vol),centroid=mean.tolist(),
                third_volume_tensor_norm=float(np.linalg.norm(third)))


def diagnose(g,P,L,c,opt):
    # The round-sphere Hodge potential uses a separate oversampled quadrature.
    # Its derivatives form a genuine single-valued smooth position field on
    # both hemispheres, irrespective of the size of the remaining curl.
    J=L+int(opt.get("position_extra_degrees",12))
    nz=int(np.ceil(1.6*J))+6
    npang=4*J+14
    z,wt,p=mesh(nz,npang,.173)
    ax=Basis(z,p,L,"axial")
    ps=Basis(z,p,J,"polar")
    X,E,H=reference(g,P,z,p)
    w=ax.apply(c)[0]
    wt2=wt[:,None,None]/npang
    proj=ps.adjoint(None,wt2*rotate_delta(w,E),wt2*rotate_delta(w,H))
    den=ps.degrees*(1+ps.degrees)
    u=np.divide(proj,den,out=np.zeros_like(proj),where=den>0)
    z,wt,p=mesh(nz+5,npang+11,.419)
    ab=Basis(z,p,L,"axial")
    bp=Basis(z,p,J,"polar")
    X,E,H=reference(g,P,z,p)
    d,du,dv=bp.apply(u)
    F,U,V=X+d,E+du,H+dv
    w=ab.apply(c)[0]
    direct1,direct2=rotate_delta(w,E),rotate_delta(w,H)
    denE,denG=dots(E,E),dots(H,H)
    relative=np.stack([(dots(U,U)-denE)/denE,(dots(U,V)-dots(E,H))/np.sqrt(denE*denG),
                       (dots(V,V)-denG)/denG],axis=-1)
    weight=wt[:,None]/len(p)
    wflat=np.repeat(wt,len(p))/(2*len(p))
    bothw=np.r_[wflat,wflat]
    A,B=symmetric_cloud(X),symmetric_cloud(F)
    A=A-bothw@A
    B=B-bothw@B
    l,sv,r=np.linalg.svd((A*bothw[:,None]).T@B,full_matrices=False)
    # Orthogonal registration includes reflections. The fitted RMS is a
    # lower bound on discrete minimax material displacement for these points.
    err=np.linalg.norm(A@(l@r)-B,axis=1)
    physical_rms=float(np.sqrt(bothw@(err*err)))
    FN=np.cross(U,V)
    area=np.sqrt(dots(FN,FN))
    N=FN/area[:,:,None]
    # Sample the ordered tangent-ball radius on an independent full sphere.
    # A finite pair minimum is an upper witness for reach, never a certified
    # lower bound. Excluding exact duplicate endpoints avoids a zero chord.
    ii=np.unique(np.linspace(0,len(z)-1,min(17,len(z)),dtype=int))
    jj=np.unique(np.linspace(0,len(p)-1,min(39,len(p)),dtype=int))
    rip=F[ii[:,None],jj]
    nor=N[ii[:,None],jj]
    check=symmetric_cloud(rip)
    normals=symmetric_cloud(nor)
    best=float("inf")
    diameter=0.
    for index,(pt,normal) in enumerate(zip(check,normals,strict=True)):
        v=check-pt
        q=dots(v,v)
        support=2*abs(v@normal)
        good=(q>1.e-20)&(support>1.e-16)
        if np.any(good):
            best=min(best,float(np.min(q[good]/support[good])))
        diameter=max(diameter,float(np.sqrt(max(q))))
    return dict(position_degrees=J,holdout_nodes=[len(z),len(p)],
        max_relative_gram_components=np.max(abs(relative),axis=(0,1)).tolist(),
        rms_relative_gram_components=np.sqrt(np.sum(weight[:,:,None]*relative**2,axis=(0,1))).tolist(),
        reconstructed_minus_rotated_differentials=[
            float(np.max(np.sqrt(dots(du-direct1,du-direct1)/denE))),
            float(np.max(np.sqrt(dots(dv-direct2,dv-direct2)/denG)))],
        normalized_min_area=float(np.min(area/np.sqrt(dots(np.cross(E,H),np.cross(E,H))))),
        material_registered_rms=physical_rms,
        rms_lower_over_reference_diameter_upper_2p2=physical_rms/2.2,
        sample_max_at_rms_optimum=float(max(err)),
        sampled_current_diameter=diameter,sampled_ordered_tangent_ball_radius=best,
        moment_reference=moments(X,E,H,weight),moment_solved=moments(F,U,V,weight),
        north_developed_equator=equator_trace(g,P,L,c,nz+8,npang+9))


def main(old,cfg,out,group):
    start=monotonic_ns()
    excluded=0
    opt=cfg["search"].get("sphere_cayley",{})
    mid=lambda bounds:sum(map(Fraction,bounds))/2
    q2=mid(old["mixed_roots"][group]["q_squared"])
    q=np.sqrt(_fraction(q2))
    ratio=mid(old["mixed_roots"][group]["mixed_ratio"])
    report=dict(identity=cfg["identity"],group=group,static=cfg["static"],
        metric=dict(a=str(old["profile_a"]),bd=[str(mid(row)) for row in old["static_proof"]["rectangle"]],
                    sigma=str(old["sigma"]),q_squared=str(q2),canonical_seed_ratio=str(ratio)),
        fixed_loading="physical sine-three coefficient of axial rotation z on the equator",
        levels=[])
    def emit(label,data):
        nonlocal excluded
        tic=monotonic_ns()
        print("R935_SPHERE_CAYLEY",group,label,json.dumps(_json_numbers(data),separators=(",",":"),
              allow_nan=False),flush=True)
        excluded+=monotonic_ns()-tic
    def save():
        nonlocal excluded
        tic=monotonic_ns()
        out.mkdir(parents=True,exist_ok=True)
        report["exclusive_science_ns"]=tic-start-excluded
        raw=(json.dumps(_json_numbers(report),separators=(",",":"),allow_nan=False)+"\n").encode()
        (out/"summary.tmp").write_bytes(raw)
        (out/"summary.tmp").replace(out/"summary.json")
        excluded+=monotonic_ns()-tic
        return raw
    try:
        n,L0,nphi=opt.get("pole_grid",[384,8,256])
        g=PoleGreenGrid(old,cfg,n,L0)
        ids=[g.closest(j) for j in (3,13)]
        work=ThickPade(g,nphi,[3,13],ids,Fraction(old["sigma"]))
        rot,P,base=work.four(_fraction(ratio),q)
        report["initial_physical_fields"]=dict(grid=[n,L0,nphi],primary_indices=ids,readings=base)
        prev={}
        loads=list(map(float,opt.get("loads",[.008,.024,.06])))
        if any(t==0 for t in loads):
            raise ValueError("positive or negative nonzero physical loads are required")
        for layer,L in enumerate(opt.get("degrees",[20,30,42])):
            L=int(L)
            z,w,p=mesh(int(np.ceil(1.45*L))+5,4*L+10,.017)
            train=State(g,P,z,w,p,L)
            zz,ww,pp=mesh(len(z)+7,len(p)+13,.391)
            held=State(g,P,zz,ww,pp,L)
            seed=seed_coefficients(g,rot,train)
            pin=train.b.pin()
            level=dict(degree=L,collocation_grid=[len(z),len(p)],independent_grid=[len(zz),len(pp)],loads=[])
            report["levels"].append(level)
            new={}
            subdivisions=opt.get("load_subdivisions",[1])
            subdiv=int(subdivisions[min(layer,len(subdivisions)-1)])
            if subdiv<1:
                raise ValueError("positive load subdivision required")
            fine_loads=[]
            for lo,hi in zip([0.]+loads[:-1],loads,strict=True):
                fine_loads.extend(float(hi) if j==subdiv else float(lo+(hi-lo)*j/subdiv)
                                  for j in range(1,subdiv+1))
            earlier=None
            for t in fine_loads:
                initial,meta=pinned_seed(seed,pin,t)
                current_seed=initial.copy()
                row=dict(load=t,seed=meta,raw_seed=held.scores(initial))
                options=[("reference_polar_seed",initial)]
                if earlier is not None:
                    old_t,old_solution,old_seed=earlier
                    factor=t/old_t
                    if .15<factor<5.:
                        options.append(("neighboring_load_predictor",initial+factor*(old_solution-old_seed)))
                if t in prev:
                    lookup=prev[t]
                    coarse=np.array([lookup.get(k,0.) for k in train.b.keys])
                    row["preceding_frozen"]=held.scores(coarse)
                    # Prolong the preceding real solution and add just the newly
                    # represented polar-seed harmonics. Compare both actual
                    # full nonlinear residuals before choosing a starting point.
                    lifted=np.array([lookup.get(k,v) for k,v in zip(train.b.keys,initial,strict=True)])
                    options.extend([("previous_coefficients",coarse),("previous_plus_new_seed_modes",lifted)])
                source,initial=min(options,key=lambda item:train.scores(item[1])["rms"])
                row["initial_source"]=source
                candidate,solver=solve(train,initial,t,opt)
                row["solver"]=solver
                row["independent_cayley"]=held.scores(candidate)
                if earlier is not None:
                    old_t,old_solution,_=earlier
                    row["interpolated_half_step"]=dict(load=(old_t+t)/2,
                        independent_cayley=held.scores((candidate+old_solution)/2))
                earlier=t,candidate,current_seed
                row["positions"]=diagnose(g,P,L,candidate,opt)
                row["coefficients"]=candidate.tolist()
                row["basis_order"]="components x,y,z; increasing m then increasing l with material parities"
                level["loads"].append(row)
                new[t]=dict(zip(train.b.keys,candidate,strict=True))
                diag=row["positions"]
                emit("fixed_load",dict(L=L,load=t,curl=row["independent_cayley"],
                    gram=diag["max_relative_gram_components"],north_trace=diag["north_developed_equator"]["maximum"],
                    material_rms=diag["material_registered_rms"],sampled_ball=diag["sampled_ordered_tangent_ball_radius"]))
                save()
            prev=new
        report["status"]="fixed metric and loads read with full nonlinear fields and independent positions"
    except (ArithmeticError,ValueError,OverflowError,np.linalg.LinAlgError) as e:
        report["status"]="global Cayley read incomplete"
        report["error"]=repr(e)
    raw=save()
    emit("receipt",dict(exclusive_science_ns=report["exclusive_science_ns"],summary_bytes=len(raw),
                        summary_sha256=hashlib.sha256(raw).hexdigest()))


if __name__=="__main__":
    pa=argparse.ArgumentParser()
    for key in ("static","config","out"):
        pa.add_argument("--"+key,type=Path,required=True)
    pa.add_argument("--group",type=int,choices=[0,1,2],required=True)
    args=pa.parse_args()
    main(json.loads(args.static.read_text()),json.loads(args.config.read_text()),args.out,args.group)
