"""Derivative of both generalized Gram eigenvalues under a spatial chart response, including scalar advection."""
import numpy as np
import r940_fit_one_positive_conformal_metric_to_independently_parameterized_spheres_on_the_actual_direct_movie as base
core=base.core;smooth=base.smooth


def components(world,chart,rays,scalar,density,perturbations,velocity,check=False):
    eig,H,Z=base.prices(world,chart,rays,density)
    y,J=chart.jets(rays);frame=core.frames(rays);fy=core.frames(y)
    v=velocity(y);H,h1,h2=smooth.basis(y,density)
    grad=fy@np.stack((h1@scalar,h2@scalar),axis=1)[:,:,None];grad=grad[:,:,0]
    physical_frame=frame.transpose(0,2,1)@Z
    directions=J@physical_frame
    directions/=np.linalg.norm(directions,axis=1)[:,None]
    input_dirs=fy.transpose(0,2,1)@directions
    eps=1.5e-5
    derivatives=[]
    for k in range(2):
        tangent=fy[:,:,k]
        yp=np.cos(eps)*y+np.sin(eps)*tangent;ym=np.cos(eps)*y-np.sin(eps)*tangent
        derivatives.append((velocity(yp)-velocity(ym))/(2*eps))
    Dv=np.stack(derivatives,axis=2)
    chart_work=2*np.einsum('ndi,ndbk,nbi->nik',directions,Dv,input_dirs,optimize=True)
    advection=np.einsum('ni,nik->nk',grad,v)
    shape=chart_work+advection[:,None,:]
    for k,(sm,sp,h) in enumerate(perturbations):
        dG=(core.physical(sp,rays)[0]-core.physical(sm,rays)[0])/(2*h)
        shape[:,:,k]-=np.einsum('nbi,nbd,ndi->ni',Z,dG,Z,optimize=True)
    spin=np.cross(y,grad)
    if check:
        k=min(3,len(perturbations)-1);sm,sp,h=perturbations[k];vals=[]
        input0=fy.transpose(0,2,1)@J
        for sc,dt in ((sm,-h),(sp,h)):
            a=y+dt*v[:,:,k];norm=np.linalg.norm(a,axis=1);b=a/norm[:,None]
            D=J+dt*(Dv[:,:,:,k]@input0)
            D=(D-b[:,:,None]*np.einsum('ni,nik->nk',b,D)[:,None,:])/norm[:,None,None]
            G=frame.transpose(0,2,1)@core.physical(sc,rays)[0]@frame
            C=np.linalg.inv(np.linalg.cholesky(G)).transpose(0,2,1)
            S=D@C
            vals.append(np.log(np.linalg.eigvalsh(S.transpose(0,2,1)@S))+(smooth.basis(b,density)[0]@scalar)[:,None])
        distinct=np.diff(eig,axis=1)[:,0]>.001
        error=np.max(abs((vals[1]-vals[0])/(2*h)-shape[:,:,k])[distinct]);assert error<.025,error
        print('TWO TRUE PHYSICAL METRIC EIGENVALUES AND ACTIVE CHART ADVECTION DIRECTIONAL DIFFERENCE',k,error,flush=True)
    return eig+(H@scalar)[:,None],shape,spin,H
