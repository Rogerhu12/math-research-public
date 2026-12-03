"""Thickness-group continuation with signed same-x witnesses and distinct budget/physical stops."""
import json
from pathlib import Path
import time

import numpy as np
from scipy.linalg import eigh

import amplitude_H060_L2_path_corrector_4f20805d as base
import amplitude_radial_equilibrium_4f20805d as radial
import amplitude_real_L1_to_L2_three_anchors_4f20805d as local
from amplitude_multithickness_registered_sweeps_4f20805d import write_npz
from fold_source_checkpoint_4f20805d import max_relative, sampled_jets
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

require=local.require
seed=base.seed


def controls(shell,row,x):
    off,A=shell.projected_equator(np.deg2rad(row['degree']))
    return off+A@x,shell.gauge@x


def field(a,folder,rec,x,i,status,shell,row):
    old=rec.get('sample_witness')
    digest=radial.digest(x)
    path=folder/'states'/(digest+'-witness.npz')
    path.parent.mkdir(exist_ok=True)
    if not path.is_file():
        cs,pose=controls(shell,row,x)
        write_npz(path,jets=sampled_jets(shell,x),cs=cs,pose=pose)
    rec['sample_witness']=dict(file=str(path.relative_to(a.out)),sha256=radial.sha(path),x_sha256=digest)
    base.field(a,folder,rec,x,i,status)
    if old and old['file']!=rec['sample_witness']['file']:
        (a.out/old['file']).unlink(missing_ok=True)


def verify_witness(a,rec,shell,row,x):
    entry=rec['sample_witness']
    path=a.out/entry['file']
    require(entry['x_sha256']==radial.digest(x) and radial.sha(path)==entry['sha256'],
            'Different physical witness for the resumed material state')
    actual=sampled_jets(shell,x)
    cs,pose=controls(shell,row,x)
    with np.load(path,allow_pickle=False) as z:
        errors=[max_relative(i,j) for i,j in zip(actual,z['jets'],strict=True)]
        require(max(errors)<=1e-9 and max(abs(cs-z['cs']))<=1e-9 and
                max(abs(pose-z['pose']))<=1e-8,'Resumed physical field or original controls changed')
    rec['resume_six_jet_relative']=errors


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
        o=local.old_subspace(Dold,Lold,shell,row,x,g)
        residual=max(m['projected_inf'],o['old_L1_reference_projected_inf'])
        require(m['constraint_pose_pass'] and shell.strains(x)['registration_min_eigen_mm2']>0,
                'Corrector left the registered material or body frame')
        if not rec['history'] or rec['history'][-1]['iteration']!=i:
            rec['history'].append(dict(iteration=i,U_J=E/1000,full_inf=m['projected_inf'],
                                       retained_L1_inf=o['old_L1_reference_projected_inf']))
        field(a,folder,rec,x,i,'correcting',shell,row)
        if residual<=radial.GATE/10 or (i==0 and residual<=radial.GATE) or i==first+a.max_steps:
            break
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Saved a path iterate at the source-gradient time limit')
        p=D.T@g
        if inv is None:
            current=cartesian_tangent(shell,x)
            reference=shell._reference+(current+current.T)/2-native_zero
            R=D.T@reference@D
            lam,V=eigh((R+R.T)/2)
            inv=(V/np.maximum(abs(lam),1e-4))@V.T
            rec['preconditioner_only_native_eigenvalue_range']=[float(lam[0]),float(lam[-1])]
            del current,reference,R,V,lam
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
                lower=local.old_subspace(Dold,Lold,shell,row,z,new)
                if max(trial['projected_inf'],lower['old_L1_reference_projected_inf'])<residual:
                    break
        else:
            rec['history'][-1]['stop']='source line search exhausted'
            break
        syvec=D.T@new-p
        st=t*dz
        sy=float(st@syvec)
        if sy>1e-10*np.linalg.norm(st)*np.linalg.norm(syvec):
            b=inv@syvec
            inv+=(1+syvec@b/sy)*np.outer(st,st)/sy-(np.outer(st,b)+np.outer(b,st))/sy
            inv=(inv+inv.T)/2
        rec['history'][-1]['accepted_step']=float(t)
        x,E,g=z,val,new
    if pre is not None and radial.digest(x)==pre['identity']:
        obs,g=pre['observables'],pre['gradient']
        obs={k:obs[k] for k in ('membrane_J','bending_J','total_J','quadrature_mid_abs','quadrature_exterior_abs',
                                   'quadrature_interior_abs','min_area_ratio')}
    else:
        obs,g,_=q.evaluate(x)
    rec['G3']=local.assess(shell,solver,Dold,Lold,row,x,g,obs)
    rec['G3_valid']=bool(rec['G3']['stationarity_pass'] and rec['G3']['constraint_pose_pass'] and
        rec['G3']['old_L1_reference_projected_inf']<=radial.GATE and rec['G3']['min_area_ratio']>0 and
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
