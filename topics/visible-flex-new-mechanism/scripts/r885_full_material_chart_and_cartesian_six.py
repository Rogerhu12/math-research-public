"""Actual material displacement, physical deformations and the complete six-jet Jacobian.

The immutable metric source uses one fixed angular quadrature in every level.
Cartesian shape parameters act even after both material coordinates are fixed.
"""
from math import factorial
import numpy as np
from r859_material_two_jets_with_variations import Jet,lift,variable
from r885_true_parallel_cap_world_and_polar_registration import (
    D0,RIM,SIX,TWO_PI,seed_row,interior_seed,probe,direction,traces)

MAT=("radial","angular")
XYZ=("x","y","z")
DES=("log_m","log_D")
SCALE={"x":.10,"y":.10,"z":.10,"radial":.025,"angular":.065,
       "log_m":.14,"log_D":.14}
BASE_N=193


def labels(level):
    nr,nk,nc,nm,nd=level
    out=[]
    for typ in XYZ+MAT:
        radial,angular=(nr,nk) if typ in XYZ else (nc,nm)
        for i in range(radial+1):
            for j in range(angular+1):
                for parity in (("cos",) if j==0 else ("cos","sin")):
                    out.append((typ,i,j,parity))
        if typ in XYZ:
            for j in range(1,angular+1):
                for parity in ("cos","sin"):out.append((typ,-1,j,parity))
    return out+[(typ,i,0,"cos") for typ in DES for i in range(nd+1)]


def cheb(x,n):
    a=lift(1.)
    if not n:return a
    b=x
    for k in range(2,n+1):a,b=b,2*x*b-a
    return b


def basis(u,phi,lab):
    typ,i,j,parity=lab
    if typ in MAT:
        if not .02<float(u.value)<.85:return lift(0.)
        v=(u-.02)/.83
    else:v=u
    if i<0:
        d=1-u
        if float(d.value)==0:return lift(0.)
        z=(d.log()**2).sincos()[0]
        r=64*u**3*d**6*z
    else:
        r=64*(v*(1-v))**3*cheb(2*v-1,i)
    trig=(phi*j).sincos()[0 if parity=="sin" else 1] if j else lift(1.)
    return SCALE[typ]*r*trig


def registration_bounds(labs,q):
    # |64v³(1−v)³|<=1, |(64v³(1−v)³)'|<=12, |T_n'|<=n².
    bound={k:np.zeros(3) for k in MAT}
    for lab,value in zip(labs,q,strict=True):
        typ,i,j,_=lab
        if typ in MAT:
            bound[typ]+=abs(value)*SCALE[typ]*np.array([1.,(12+2*i*i)/.83,j])
    norms={k:float(x[1]+x[2]) for k,x in bound.items()}
    if bound["radial"][0]>=.01 or max(norms.values())>=.85:
        raise ValueError("material-coordinate global displacement/derivative gate")
    return {"radial_and_angular":{k:x.tolist() for k,x in bound.items()},
            "identity_minus_derivative_row_norm":max(norms.values())}


def ref(u):
    phi=TWO_PI*np.arange(BASE_N)/BASE_N
    z,_=seed_row(float(u),phi)
    p=traces(z)
    return np.array([np.mean(np.sum(p[k]**2,axis=-1)) for k in (1,2)])


def data(uval,angles,labs,q,reference,need_columns):
    u=variable(float(uval),(1,0,0))
    phi=variable(np.asarray(angles),(0,1,0))
    n=len(angles)
    rad=lift(0.);angle=lift(0.)
    disp=[lift(0.) for k in XYZ]
    logm=0.;logD=0.
    cache={}
    for lab,value in zip(labs,q,strict=True):
        typ,i,j,par=lab
        grp="mat" if typ in MAT else "world"
        key=grp,i,j,par
        if key not in cache:cache[key]=basis(u,phi,lab)/SCALE[typ]
        f=SCALE[typ]*cache[key]
        if typ in MAT:
            if value:
                if typ=="radial":rad=rad+value*f
                else:angle=angle+value*f
        elif typ in XYZ:
            if value:disp[XYZ.index(typ)]=disp[XYZ.index(typ)]+value*f
        elif typ=="log_m":logm+=value*float(f.value)
        else:logD+=value*float(f.value)
    active=.02<uval<.85
    if active:
        U=u+rad
        S=phi+angle
        z,err=interior_seed(U,S)
        check={"arc_mark_error":err,"polar_inverse_xy_error":0.}
        if need_columns:
            du=[direction(k) for k in interior_seed(probe(U),S)[0]]
            ds=[direction(k) for k in interior_seed(U,probe(S))[0]]
    else:
        z,check=seed_row(uval,angles)
    F=traces([v+d for v,d in zip(z,disp,strict=True)])
    if not np.isfinite(F).all():raise FloatingPointError("nonfinite marked world six")
    scales=np.asarray(reference)*np.exp(2*np.array([logm,logD]))
    m,D=np.sqrt(scales)
    U,V=F[1]/m,F[2]/D
    metric=np.stack((np.einsum("ni,ni->n",U,U)-1,np.einsum("ni,ni->n",U,V),
                     np.einsum("ni,ni->n",V,V)-1),axis=-1)
    result={"six":F,"gram":metric,"m_D":np.array([m,D]),"mark_errors":check}
    if not need_columns:return result
    C=np.zeros((6,n,3,len(labs)))
    J=np.zeros((n,3,len(labs)))
    for k,lab in enumerate(labs):
        typ,i,j,par=lab
        f=SCALE[typ]*cache["mat" if typ in MAT else "world",i,j,par]
        if typ in DES:
            b=float(f.value)
            if typ=="log_m":
                J[:,0,k]=-2*b*(1+metric[:,0]);J[:,1,k]=-b*metric[:,1]
            else:
                J[:,1,k]=-b*metric[:,1];J[:,2,k]=-2*b*(1+metric[:,2])
            continue
        if typ in XYZ:
            plane=XYZ.index(typ)
            for a,(i,j) in enumerate(SIX):C[a,:,plane,k]=f.at(i,j)
        elif active:
            C[:,:,:,k]=traces([v*f for v in (du if typ=="radial" else ds)])
        p=C[1,:,:,k]/m;b=C[2,:,:,k]/D
        J[:,0,k]=2*np.einsum("ni,ni->n",p,U)
        J[:,1,k]=np.einsum("ni,ni->n",p,V)+np.einsum("ni,ni->n",U,b)
        J[:,2,k]=2*np.einsum("ni,ni->n",V,b)
    result.update(columns=C,gram_columns=J)
    return result
