"""Source correction with the retained angular section measured in its own natural metric."""
import json
import time
import numpy as np
from scipy.linalg import eigh
import amplitude_multithickness_source_corrector_4f20805d as parent
import amplitude_radial_equilibrium_4f20805d as radial
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

base=parent.base
field=parent.field
verify_witness=parent.verify_witness
require=parent.require


def symmetrize(matrix,source=None,subtract=None):
    """Average symmetric tile pairs in place, optionally adding the symmetric natural correction."""
    for lo in range(0,len(matrix),128):
        row=slice(lo,min(lo+128,len(matrix)))
        for co in range(lo,len(matrix),128):
            col=slice(co,min(co+128,len(matrix)))
            part=.5*(matrix[row,col]+matrix[col,row].T)
            if source is not None:
                part+=source[row,col]-subtract[row,col]
            matrix[row,col]=part
            if lo!=co:
                matrix[col,row]=part.T


def retained_projection(Dold,Lold,shell,row,x,g):
    oldg=g[shell.angular_parent_indices]
    fixed=row['target_mm'] is not None
    off,J=shell.projected_equator(np.deg2rad(row['degree']))
    p=Dold.T@oldg
    if not fixed and (off+J@x)[0]<=1e-7:
        p[0]=min(0.,p[0])
    return dict(retained_angular_order=int(shell.M)-2,retained_angular_projected_inf=float(np.max(abs(p))),
                retained_angular_affine_reactions_N=(Lold.T@oldg).tolist())


def assess(shell,solver,Dold,Lold,row,x,g,obs):
    r=parent.local.branches.qualify(shell,solver,row,x,g,obs)
    r.update(retained_projection(Dold,Lold,shell,row,x,g))
    return r


def correct(a,folder,rec,y,row,solver,retained,q,native_zero,pre):
    shell=solver.s
    fixed=row['target_mm'] is not None
    off,A,_,_,_,_,D,_=solver.control(row['degree'],fixed)
    _,_,_,_,_,Lold,Dold,_=retained.control(row['degree'],fixed)
    fp=folder/'progress.json'
    if fp.exists():
        before=json.loads(fp.read_bytes())
        require(before['contract']==rec['contract'] and before['original']==rec['original'] and
                before['actual_previous_parent']==rec['actual_previous_parent'],'Different path history on resume')
        rec=before
        x=base.saved(a,rec)
        verify_witness(a,rec,shell,row,x)
        if rec['status'] in ('G3_assessed','G3_line_search_stalled','G3_physical_check_failed'):
            return x,rec
        first=rec['field']['iteration']
        if rec['status']=='G3_iteration_budget':
            rec.setdefault('continued_numeric_budgets',[]).append(dict(iteration=first,
                x_sha256=radial.digest(x),projected_inf=rec['G3']['projected_inf']))
    else:
        x=y.copy()
        first=0
    if pre is not None and radial.digest(x)==pre['identity']:
        E,g=1000.*pre['observables']['total_J'],pre['gradient']
    else:
        E,g=q.energy_gradient(x)
    inv=None
    for i in range(first,first+a.max_steps+1):
        m=radial.assess(shell,solver,row,x,g)
        o=retained_projection(Dold,Lold,shell,row,x,g)
        residual=max(m['projected_inf'],o['retained_angular_projected_inf'])
        require(m['constraint_pose_pass'] and shell.strains(x)['registration_min_eigen_mm2']>0,
                'Corrector left the registered material or body frame')
        if not rec['history'] or rec['history'][-1]['iteration']!=i:
            rec['history'].append(dict(iteration=i,U_J=E/1000,full_inf=m['projected_inf'],
                                       retained_angular_inf=o['retained_angular_projected_inf']))
        field(a,folder,rec,x,i,'correcting',shell,row)
        if residual<=radial.GATE/10 or (i==first and residual<=radial.GATE) or i==first+a.max_steps:
            break
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Saved a path iterate at the source-gradient time limit')
        p=D.T@g
        if inv is None:
            current=cartesian_tangent(shell,x)
            symmetrize(current,shell._reference,native_zero)
            work=current@D
            del current
            R=D.T@work
            del work
            symmetrize(R)
            lam,V=eigh(R,overwrite_a=True)
            del R
            inv=(V/np.maximum(abs(lam),1e-4))@V.T
            rec['preconditioner_only_native_eigenvalue_range']=[float(lam[0]),float(lam[-1])]
            del V,lam
        dz=-inv@p
        if m['active_C_nonnegative'] and dz[0]<0:
            dz-=inv[:,0]*dz[0]/inv[0,0]
        dx=D@dz
        slope=float(p@dz)
        require(np.isfinite(slope) and slope<0,'No downhill direction on this section')
        dc=float(A[0]@dx)
        cap=min(1.,max(0.,float(off[0]+A[0]@x))/-dc) if not fixed and dc<0 else 1.
        for t in cap*.5**np.arange(18):
            if time.monotonic()>=a.deadline:
                raise TimeoutError('Saved a path iterate before a further line-search trial')
            z=x+t*dx
            val,new=q.energy_gradient(z)
            if not np.isfinite(val):
                continue
            if val<E and val<=E+1e-4*t*slope:
                break
            if abs(val-E)<=5e-12*max(1.,abs(E)):
                trial=radial.assess(shell,solver,row,z,new)
                lower=retained_projection(Dold,Lold,shell,row,z,new)
                if max(trial['projected_inf'],lower['retained_angular_projected_inf'])<residual:
                    break
        else:
            rec['history'][-1]['stop']='source line search exhausted'
            break
        syvec=D.T@new-p
        st=t*dz
        sy=float(st@syvec)
        if sy>1e-10*np.linalg.norm(st)*np.linalg.norm(syvec):
            b=inv@syvec
            # Symmetric inverse BFGS update, with bounded scratch memory on the fixed section.
            scale=(1+syvec@b/sy)/sy
            for start in range(0,len(st),96):
                sl=slice(start,min(start+96,len(st)))
                inv[sl]+=scale*np.outer(st[sl],st)-(np.outer(st[sl],b)+np.outer(b[sl],st))/sy
            for row0 in range(0,len(st),96):
                row_slice=slice(row0,min(row0+96,len(st)))
                for col0 in range(row0,len(st),96):
                    col_slice=slice(col0,min(col0+96,len(st)))
                    same=.5*(inv[row_slice,col_slice]+inv[col_slice,row_slice].T)
                    inv[row_slice,col_slice]=same
                    if col0!=row0:inv[col_slice,row_slice]=same.T
        rec['history'][-1]['accepted_step']=float(t)
        x,E,g=z,val,new
    if pre is not None and radial.digest(x)==pre['identity']:
        obs,g=pre['observables'],pre['gradient']
        obs={k:obs[k] for k in ('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs',
                                   'quadrature_interior_abs','min_area_ratio')}
    else:
        obs,g,_=q.evaluate(x)
    rec['G3']=assess(shell,solver,Dold,Lold,row,x,g,obs)
    rec['G3_valid']=bool(rec['G3']['stationarity_pass'] and rec['G3']['constraint_pose_pass'] and
        rec['G3']['retained_angular_projected_inf']<=radial.GATE and rec['G3']['min_area_ratio']>0 and
        rec['G3']['registration_min_eigen_mm2']>0)
    rec['G3_numeric_layout']=a.current_G3_layout
    if rec['G3_valid']:
        status='G3_assessed'
    elif rec['history'][-1].get('stop')=='source line search exhausted':
        status='G3_line_search_stalled'
    elif i==first+a.max_steps and residual>radial.GATE:
        status='G3_iteration_budget'
    else:
        status='G3_physical_check_failed'
    field(a,folder,rec,x,i,status,shell,row)
    return x,rec
