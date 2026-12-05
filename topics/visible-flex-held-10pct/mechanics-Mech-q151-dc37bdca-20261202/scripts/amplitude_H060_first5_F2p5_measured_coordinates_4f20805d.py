"""Recover the measured 36 midpoint displacements, the two source forces and the old G3 tangent."""
from copy import copy
import json
from pathlib import Path

import numpy as np
from scipy.linalg import cho_factor, cho_solve

import amplitude_H060_first5_material_angle_refinement_4f20805d as survey
import amplitude_H010_measured_chord_column_4f20805d as column

radial, require = survey.radial, survey.require


def document(a,pair):
    file=a.base/pair[0]
    require(radial.sha(file)==pair[1],'Changed registered physical source '+pair[0])
    return json.loads(file.read_bytes())


class MidpointShell(column.union.JoinedShell):
    def uncached_sample(self,chart,q,u,side):
        view=copy(self.legacy.sample(chart,q,u,side))
        old=view.basis
        markers=np.stack(old.extra)
        raw,scale,_=survey.angles.raw_at(self.legacy,chart,q,u,side,view.grid.y0,markers,self.frame['centers'])
        extra,error=survey.angles.columns(raw,markers,scale,self.frame)
        require(np.max(error)<=survey.angles.material.SAMPLER_GATE,'Changed midpoint source reconstruction')
        view.basis=copy(old)
        view.basis.extra=[*old.extra,*extra]
        view.size=self.size
        return view


def joined(old,frame,rows,parts):
    require(old.size==3009 and frame['rank']==36 and rows.shape==(8,36),'Unexpected physical chart')
    new=copy(old)
    new.__class__=MidpointShell
    new.legacy,new.frame,new.sample_cache=old,frame,None
    new.size=old.size+frame['rank']
    native=np.empty((36,)+old.grid.y0.shape)
    coverage=np.zeros(len(old.grid.q),dtype=int)
    for ids,markers,raw,scale,*_ in survey.angles.native_parts(old,frame['centers']):
        v,err=survey.angles.columns(raw,markers,scale,frame)
        require(np.max(err)<=survey.angles.material.SAMPLER_GATE,'Different native midpoint reconstruction')
        native[:,:,ids,:,:]=v
        coverage[ids]+=1
    require(np.all(coverage==1),'Incomplete native material charts')
    new.basis=copy(old.basis)
    new.basis.extra=[*old.basis.extra,*native]
    new.s=copy(old.s)
    new.s.basis,new.s.size=new.basis,new.size+2
    new.s.xrest=np.zeros(new.s.size)
    new.s._last=None
    actual=np.vstack((new.pose_rows(new.registration_weights,new.grid.yr[0]),column.union.angular.material_rows(new)))
    registered=np.column_stack((np.vstack((old.gauge,old.observables)),rows))
    require(np.max(abs(actual-registered))<1e-8,'Physical pose or harmonic rows changed')
    new.gauge,new.observables=registered[:6],registered[6:]
    new._reference=np.block([[old._reference,parts['cross']],[parts['cross'].T,parts['self_block']]])
    return new


def augmented_frame(oldsolver,model,stored):
    old=oldsolver.s
    off,A=model.projected_equator(np.deg2rad(5.))
    D0=oldsolver.control(5.,False)[6]
    def expand(W,F,T):
        return np.block([[W,F],[np.zeros((36,W.shape[1])),T]])
    D=expand(D0,stored['old_coeff'],stored['new_coeff'])
    W=expand(oldsolver.W,stored['pose_old_coeff'],stored['pose_new_coeff'])
    require(D.shape==(3045,3038) and W.shape==(3045,3039) and
            max(np.max(abs(A[1]@D)),np.max(abs(model.gauge@D)),np.max(abs(model.gauge@W)))<1e-8,
            'Saved midpoint directions left the physical fixed-S or pose section')
    for arr in (D,W):
        added=arr[:,-36:]
        actions=model._reference@added
        require(np.max(abs(added.T@actions-np.eye(36)))<1e-5 and
                np.max(abs(arr[:,:-36].T@actions))<1e-5,'Different measured natural complement')
    return off,A,D,W,D0


class ParentInverse:
    """Old positive deformed G3 block as a search preconditioner; new columns are in natural units."""
    def __init__(self,old_reduced):
        self.n=len(old_reduced)
        self.factor=cho_factor((old_reduced+old_reduced.T)/2,check_finite=False)

    def __matmul__(self,p):
        return np.r_[cho_solve(self.factor,p[:self.n],check_finite=False),p[self.n:]]


def old_inverse(a,p,tmp,D0,x,rule):
    spec=document(a,p['observed_frame'])
    record=document(a,p['old_G3_tangent'])
    coverage=record['source_blocks']['full_section']
    require(record['x_sha256']==radial.digest(x) and record['physical_coordinates']==3009 and
            record['source_rule']==rule.meta and record['classification']=='positive_on_full_tangent' and
            coverage['completed_blocks']==328,'Different prior physical G3 tangent')
    mfpath,m=survey.history.manifest_for(a,spec['producer'])
    require(radial.sha(mfpath)==spec['manifest_sha256'],'Changed prior tangent manifest')
    name='source_tangents/G3/states/blocks/full_section/index.json'
    root,proof=survey.archived.archive.fetch_members(a,spec['producer'],[name],tmp)
    require(proof['members'][name]==coverage['index_sha256'],'Changed prior tangent generation')
    idx=json.loads((root/name).read_bytes())
    require(idx['contract_sha256']==coverage['contract_sha256'] and idx['completed']==idx['total']==328,
            'Incomplete original tangent')
    parts=idx['members']['H']
    parent=Path(name).parent
    names=[str(parent/item['file']) for item in parts]
    folder,verified=survey.archived.archive.fetch_members(a,spec['producer'],names,tmp)
    arr=np.empty(x.size*x.size)
    done=0
    for item,n in zip(parts,names,strict=True):
        require(item['start']==done and item['start']<item['stop']<=arr.size and
                verified['members'][n]==item['sha256'],'Changed original physical Hessian shard')
        with np.load(folder/n,allow_pickle=False) as z:
            v=z['values']
            require(v.shape==(item['stop']-done,) and v.dtype==arr.dtype,'Different original Hessian contents')
            arr[done:item['stop']]=v
        done=item['stop']
    require(done==len(arr),'Incomplete original Hessian')
    H=arr.reshape(x.size,x.size)
    H=(H+H.T)/2
    require(radial.digest(H)==record['assembly']['symmetric_H_sha256'],'Changed accepted Hessian')
    return ParentInverse(D0.T@(H@D0))


def recover(a,p,tmp):
    old_plan=document(a,p['original_material_measurement'])
    reg=document(a,old_plan['first5_registration'])
    survey.archived.install(a,old_plan['native_frame'],tmp,reg['first_point'])
    plan,docs,point,x,_=survey.history.incoming(a,reg,tmp)
    old,oldsolver,_,rules,chart,_,_=survey.archived.prepare(a,plan,docs,tmp,.6)
    forces,_=survey.accepted.accepted_forces(a,reg,point,x,tmp)
    mfpath,m=survey.history.manifest_for(a,p['source'])
    require(radial.sha(mfpath)==p['manifest_sha256'] and m['script_sha256']==p['measurement_entry_sha256'] and
            m['solver_step']=='success' and old_plan['field_sha256']==radial.digest(x),'Changed first-point producer')
    names=list(p['members'])
    root,proof=survey.archived.archive.fetch_members(a,p['source'],names,tmp)
    require(proof['members']==p['members'],'Changed measured midpoint arrays')
    measured=json.loads((root/'first5_material_midpoint_result.json').read_bytes())
    owner=json.loads((root/'refinement_identity.json').read_bytes())
    require(owner['contract']==measured['contract'] and owner['source']['x']==radial.digest(x) and
            owner['source']['reference']==radial.digest(old._reference) and
            owner['source']['rule_meta']==[rule.meta for rule in rules] and
            owner['source']['force_payloads']=={k:radial.digest(v) for k,v in forces.items()} and
            measured['full_material_displacements_replayed'] and measured['fixed_S_natural_complement']['rank']==36,
            'Different measured field, source axes, or material frame')
    base=root/'material_midpoint_arrays'
    frame,rows,*_=survey.frame_data(old,base,owner['contract'])
    parts={}
    for lab in ('G3','G5'):
        with np.load(base/(lab+'_new_angles.npz'),allow_pickle=False) as z:
            require(str(z['contract'])==measured['source'][lab]['contract'] and int(z['done'])==measured['source'][lab]['blocks'],
                    'Changed measured midpoint source')
            parts[lab]={k:z[k].copy() for k in (('new_force','cross','self_block') if lab=='G3' else ('new_force',))}
            forces[lab]=np.r_[forces[lab],parts[lab]['new_force']]
    model=joined(old,frame,rows,parts['G3'])
    with np.load(base/'allowed_midpoint_directions.npz',allow_pickle=False) as z:
        require(str(z['contract'])==owner['contract'] and np.array_equal(z['chart_indices'],np.arange(36)),
                'Changed retained physical material directions')
        off,A,D,W,D0=augmented_frame(oldsolver,model,z)
    for k in ('G3','G5'):
        work=D[:,-36:].T@forces[k]
        require(np.max(abs(work-measured['by_rule'][k]['sampled_phase_work']))<=1e-9,
                'Measured parent virtual work changed')
    inverse=old_inverse(a,p,tmp,D0,x,rules[0])
    return model,off,A,D,W,inverse,np.r_[x,np.zeros(36)],forces,point,rules
