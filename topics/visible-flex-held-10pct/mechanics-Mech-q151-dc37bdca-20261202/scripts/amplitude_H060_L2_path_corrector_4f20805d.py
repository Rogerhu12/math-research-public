"""A source-gradient correction for either fixed C,S or a continuous one-angle, nonnegative-C step."""
import json
from pathlib import Path
import time
import numpy as np
from scipy.linalg import eigh
import amplitude_real_L1_to_L2_three_anchors_4f20805d as local
import amplitude_nested_equilibria_4f20805d as nested
import amplitude_radial_equilibrium_4f20805d as radial
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

require=local.require


def seed(model,solver,row,old):
    fixed=row['target_mm'] is not None
    off,A,_,_,_,lift,_,_=solver.control(row['degree'],fixed)
    x=old.copy()
    if fixed:
        residual=np.array([row['target_mm'],0.])-off-A@x
    else:
        residual=np.array([-(off+A@x)[1]])
    if np.max(abs(residual))>1e-12:
        x+=lift@residual
    c,s=off+A@x
    if not fixed and c<0:
        two=solver.control(row['degree'],True)[5]
        x+=two@(-off-A@x)
    c,s=off+A@x
    require(abs(s)<1e-8 and c>=-1e-8 and (not fixed or abs(c-row['target_mm'])<1e-8) and
            np.max(abs(model.gauge@x))<1e-8,'Predictor did not transfer to the requested material section')
    return x


def field(a,folder,rec,x,i,state):
    sha=radial.digest(x)
    dest=folder/'states'/(sha+'.npz')
    dest.parent.mkdir(exist_ok=True)
    if not dest.exists():
        nested.write_x(dest,x,rec['contract'],i)
    old=rec.get('field')
    rec['field']=dict(member=str(dest.relative_to(a.out)),x_sha256=sha,npz_sha256=radial.sha(dest),iteration=i)
    rec['status']=state
    radial.save(folder/'progress.json',rec)
    if old and old['member']!=rec['field']['member']:
        (a.out/old['member']).unlink(missing_ok=True)


def saved(a,rec):
    fs=rec['field']
    path=a.out/fs['member']
    require(radial.sha(path)==fs['npz_sha256'],'Resumable path iterate differs')
    return nested.checked_x(path,fs['x_sha256'],rec['contract'])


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
        x=saved(a,rec)
        if rec['status']=='G3_assessed':
            return x,rec
        first=rec['field']['iteration']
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
        field(a,folder,rec,x,i,'correcting')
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
    field(a,folder,rec,x,i,'G3_assessed')
    return x,rec
