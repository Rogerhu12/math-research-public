"""Compare positive material registrations of all three receivers, including the polar outlets."""
import json
import os
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve

import r940_factor_the_physical_disk_area_registration_into_two_positive_conditional_integrals as radial
import r940_pull_the_true_spindle_receiver_back_by_a_global_unwrapped_material_diffeomorphism as material
from r940_actual_marked_parabolic_initial_sphere_and_protected_polar_output_positions import Moving
from r940_couple_three_complete_spindle_return_disks_on_two_true_interior_sites_per_triangle import transition
from r940_evaluate_the_complete_new_initial_cap_with_two_oblique_physical_planes import Inclined
from r940_compare_the_complete_three_physical_disks_in_positive_harmonic_material_coordinates import mesh,true_forms,cross2,norm


def boundary(angle):
    # A ray from -e_x has x=-cos(w), z=sin(w)sin(angle).
    direction=np.abs(np.sin(angle))
    slope=.29*direction
    wx=np.arctan(slope)+np.arccos(.157/np.hypot(1.,slope))
    wz=np.where(direction>np.sin(1.025),
                np.pi-np.arcsin(np.minimum(1.,np.sin(1.025)/np.maximum(direction,1.e-15))),0.)
    return np.maximum(wx,wz)


def coefficients(X,T):
    source=[];dest=[];value=[]
    for corner in range(3):
        i,j,k=[T[:,(corner+a)%3] for a in range(3)]
        u=X[j]-X[i];v=X[k]-X[i]
        d=norm(u);e=norm(v)
        if X.shape[1]==3:
            sin_num=norm(np.cross(u,v))
        else:
            sin_num=np.abs(cross2(u,v))
        tan_half=sin_num/(d*e+np.sum(u*v,axis=1))
        for endpoint,length in [(j,d),(k,e)]:
            source.append(i);dest.append(endpoint);value.append(tan_half/length)
    return np.concatenate(source),np.concatenate(dest),np.concatenate(value)


def chart(P,r,T,source,dest,weight,clamp):
    L=coo_matrix((np.r_[weight,-weight],(np.r_[source,source],np.r_[source,dest])),
                 shape=(len(P),len(P))).tocsr()
    U=P.copy()
    free=np.flatnonzero(r<clamp-1.e-12);fixed=np.flatnonzero(r>=clamp-1.e-12)
    U[free]=spsolve(L[free][:,free],-L[free][:,fixed]@P[fixed])
    jac=cross2(U[T[:,1]]-U[T[:,0]],U[T[:,2]]-U[T[:,0]])
    if np.min(jac)<=0:
        raise ArithmeticError(('inverted material triangle',np.min(jac)))
    return U,float(np.min(jac))


def report(A,B):
    e,f,g=[A[:,i] for i in range(3)]
    E,F,G=[B[:,i] for i in range(3)]
    det=e*g-f*f
    x=E/e;y=(F-f*E/e)/np.sqrt(det)
    z=(G-2*F*f/e+E*(f/e)**2)*e/det
    spread=np.hypot(x-z,2*y)
    hi=(x+z+spread)/2
    lo=np.maximum((E*G-F*F)/(det*hi),1.e-30)
    return np.maximum(abs(hi-1),abs(lo-1)),np.maximum(hi,1/lo),np.sqrt(det)


def main():
    rings=int(os.environ.get('RINGS','48'))
    material.twist=transition
    radial.radius=boundary
    r,a,P,T=mesh(rings,4*rings)
    s,v,_=radial.coords(r,a)
    objs=[Inclined(1450),Moving(2),Moving(4)]
    X=[o.surface(o.axis(s,v))[0] for o in objs]
    I,J,base=coefficients(P,T)
    weights=[coefficients(x,T)[2] for x in X]
    areas=[]
    det0=abs(cross2(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]]))
    for x in X:
        det=norm(np.cross(x[T[:,1]]-x[T[:,0]],x[T[:,2]]-x[T[:,0]]))
        density=np.bincount(T.ravel(),weights=np.repeat(det,3),minlength=len(P))
        material_area=np.bincount(T.ravel(),weights=np.repeat(det0,3),minlength=len(P))
        areas.append(density/material_area)
    n=4315
    phi=(np.arange(n)+.391)*2.399963229728653
    radius=.998*np.sqrt((np.arange(n)+.315)/n)
    xy=np.column_stack((radius*np.cos(phi),radius*np.sin(phi)))
    records=[]
    for tau,power,clamp in [(0,0,.94),(1,0,.94),(.7,0,.94),(1,.5,.94),
                            (1,-.5,.94),(1,.5,.985),(1,-.5,.985),(1,0,.985),
                            (.7,.5,.985),(1.25,0,.985)]:
        maps=[];grams=[]
        for o,target,density in zip(objs,weights,areas):
            w=np.exp((1-tau)*np.log(base)+tau*np.log(target)
                     +power*(np.log(density[I])+np.log(density[J]))/2)
            U,jac=chart(P,r,T,I,J,w,clamp)
            ds,_=true_forms(o,P,T,U,xy)
            gram=np.stack([np.sum(ds[:,0]**2,axis=1),np.sum(ds[:,0]*ds[:,1],axis=1),
                           np.sum(ds[:,1]**2,axis=1)],axis=1)
            grams.append(gram);maps.append((U,jac))
        errors=[];dist=[];mass=None
        for i,j in [(0,1),(0,2),(1,2)]:
            err,R,w=report(grams[i],grams[j])
            if i==0:mass=w
            errors.append(np.quantile(err,[.5,.9,.99,1]).tolist())
            dist.append(R)
        joint=np.maximum.reduce(dist)
        free_target=(joint-1)/(joint+1)
        row=dict(rings=rings,tau=tau,power=power,clamp=clamp,
                 mesh_jac=[u[1] for u in maps],pair_errors=errors,
                 necessary_free_spectrum=np.quantile(free_target,[.5,.9,.99,1]).tolist(),
                 fraction_area_above_one_percent=float(np.average(free_target>.01,weights=mass)),
                 free_disk_area=[float(np.pi*np.mean(np.sqrt(g[:,0]*g[:,2]-g[:,1]**2))) for g in grams],
                 outlet_lengths=[o.length for o in objs[1:]])
        print('ACTUAL_POSITIVE_CAP_COORDINATES',json.dumps(row),flush=True);records.append(row)
    Path('clamped-outlet-gauges.json').write_text(json.dumps(records,indent=2))


if __name__=='__main__':
    main()
