"""Entire R888 defined displacement and immutable physical reference metric."""
import numpy as np
from r859_material_two_jets_with_variations import lift,variable
from r885_full_material_chart_and_cartesian_six import MAT,XYZ,DES,SCALE,BASE_N,labels,basis,registration_bounds
from r888_displaced_oval_and_true_offset_cap import TWO_PI,SIX,seed_row,interior_seed,probe,direction,traces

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
