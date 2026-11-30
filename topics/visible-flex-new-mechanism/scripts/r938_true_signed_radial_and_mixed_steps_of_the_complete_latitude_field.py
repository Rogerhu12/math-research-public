"""A joint signed E,F direction on both registered grids of the new physical first bridge."""
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import lsq_linear
from r938_actual_registered_convex_upper_and_polar_lower_tensor_cuts import dataset
from r938_two_buffered_spaces_without_the_retired_R924_reference import DEN
from r938_both_cartesian_and_projected_shape_rows_on_every_opposing_face import proposals as original,directions
from r938_independent_spatial_fields_at_the_attained_two_bridge_curvature_supports import NC


def solve_pose(port,z,job):
    matrices=[];values=[];counts=[]
    for grid in (0,1):
        g=dataset(port,z,grid,0);t,p=g['t'],g['p']
        before=len(values)
        for j in range(0,len(t),4):
            tt=t[j:j+4]
            ix,y,J=port.posed(tt,p,True)
            if not len(ix):continue
            md=np.array([[(v.lo+v.hi)/(2*DEN) for v in port.world.law.law.bound(*([Q.from_float(float(ti))]*2))] for ti in tt[ix]])
            m=md[:,0,None,None];D=md[:,1,None,None]
            T=y[1]/m;C=y[2]/D;dT=J[1]/m[...,None];dC=J[2]/D[...,None]
            E=np.einsum('tpi,tpi->tp',T,T)-1.;F=np.einsum('tpi,tpi->tp',T,C)
            dE=2*np.einsum('tpi,tpij->tpj',T,dT)
            dF=np.einsum('tpi,tpij->tpj',T,dC)+np.einsum('tpi,tpij->tpj',C,dT)
            for residual,columns in ((E,dE),(F,dF)):
                weight=(1.+np.abs(residual))**.3/np.sqrt(len(t)*len(p))
                matrices.append((columns*weight[...,None]).reshape(-1,J.shape[-1]))
                values.extend((residual*weight).ravel())
        counts.append(len(values)-before)
    A=np.vstack(matrices);r=np.asarray(values)
    trust,_=directions(port,job);h=trust[:NC//2]
    # The first 45 coordinates are translations, the next 45 are Euler angles.
    # The box is imposed in those physical coordinates. Rows for both meshes
    # use the identical candidate, phase and spatial derivative convention.
    ridge=float(job['pose_ridge'])
    B=np.vstack((A*h[None,:],np.sqrt(ridge)*np.eye(len(h))))
    b=np.r_[-r,np.zeros(len(h))]
    step=lsq_linear(B,b,bounds=(-1,1),method='bvls',tol=1.e-9,max_iter=3*len(h))
    d=step.x*h
    if not np.isfinite(d).all():raise ArithmeticError('nonfinite coupled latitude-pose direction')
    return np.r_[d,np.zeros(NC//2)],dict(rows=counts,status=int(step.status),
        old_weighted_residual=float(np.linalg.norm(r)),linearized_residual=float(np.linalg.norm(r+A@d)),
        shape='translations and rotations of the registered entire latitude')


def proposals(port,z,marks,job,tau,meshes):
    packed=original(port,z,marks,job,tau,meshes)
    d,detail=solve_pose(port,z,job)
    packed['models'].insert(0,detail)
    packed['directional_counts']['first_bridge_signed_E_and_F']=sum(detail['rows'])
    if np.max(abs(d))>1.e-11:
        ws=[]
        for bank in packed['actual_baseline_witnesses']:
            best=max(bank,key=lambda x:Q(x['lower_ratio']))
            ws.append({key:best[key] for key in ('index','order','yaw')})
        packed['axes'].insert(0,dict(d=d.tolist(),weights='both normalized E,F grids',witnesses=ws))
    return packed
