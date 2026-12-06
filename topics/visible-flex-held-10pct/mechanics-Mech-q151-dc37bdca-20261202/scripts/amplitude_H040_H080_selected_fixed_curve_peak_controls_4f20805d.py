"""Compare the measured full-amplitude peaks, plus the H.4/30 middle-surface peak, in each wall's own material space."""
from copy import copy
from io import BytesIO
import json
from pathlib import Path
import time
from zipfile import ZipFile

import numpy as np

import amplitude_H010_H020_registered_nonzero_curves_from_preserved_fields_4f20805d as original
import amplitude_saved_positive_peak_fields_and_same_source_work_4f20805d as reader

inputs,shared,radial,require=reader.inputs,reader.shared,reader.radial,reader.require
joint,mid=shared.joint,shared.mid


def natural_blocks(a,p,physical,tmp,rules,chart):
    stamp=p['natural_source']
    identity=inputs.document(a,stamp['identity'])
    manifest=inputs.document(a,stamp['manifest'])
    cert=inputs.document(a,stamp['certificate'])
    archive=stamp['archive']
    require(manifest['source_sha']==archive['source_commit'] and int(manifest['run_id'])==archive['run_id']
            and manifest['solver_step']==manifest['source_recovery']=='success' and
            manifest['script_sha256']==p['operators']['scripts/'+manifest['job']['script']] and
            identity['source_rules']==[r.meta for r in rules] and radial.digest(chart['transform'])==stamp['transform'],
            'Different physical natural border or chart registration')
    if p['body']=='H040':
        require(identity['contract']==cert['contract'] and cert['geometric_transform_sha256']==stamp['transform']
                and cert['actual_source']['G3']['blocks']==328 and cert['G3_full_reference_action_relative']<=2e-8
                and cert['actual_source']['G3']['sha256']==stamp['member_sha256'],
                'Different H.4 original action or measured source')
    else:
        require(identity['h_mm']==.8 and identity['single_natural_reference']['old_matrix_sha256']==p['joint_matrix']
                and identity['field_and_midpoint_chart']['transformation_sha256']==stamp['transform']
                and cert['H080']['h_mm']==.8 and cert['H080']['resolved_added_directions']==36 and
                cert['H080']['complete_natural_action_relative']<=2e-8,'Different H.8 original action or source')
    member=stamp['member']
    meta=manifest['outputs'][member]
    require(meta['sha256']==stamp['member_sha256'],'Different registered source member')
    archive_file=tmp/'peak_original_natural_source.zip'
    shared.received.source.archive_download(archive,archive_file)
    try:
        with ZipFile(archive_file) as z:
            raw=reader.content(z,member,meta)
        with np.load(BytesIO(raw),allow_pickle=False) as saved:
            require(int(saved['done'])==328,'Incomplete source natural border')
            B,Q,action=[saved[k].copy() for k in ('cross','self_block','action')]
    finally:
        archive_file.unlink(missing_ok=True)
    require(B.shape==(3009,36) and Q.shape==(36,36) and action.shape==(3045,) and
            all(np.isfinite(x).all() for x in (B,Q,action)) and
            np.max(abs(Q-Q.T))<=1e-8*max(1.,float(np.max(abs(Q)))),'Invalid original material operator')
    Q=.5*(Q+Q.T)
    probe=np.sin(.39*np.arange(1,37))
    probe/=np.linalg.norm(probe)
    error=float(np.linalg.norm(np.r_[B@probe,Q@probe]-action)/max(1.,np.linalg.norm(action)))
    require(error<=2e-8,'Different original HVP and physical natural cross')
    return B,Q,dict(archive=archive['archive_id'],member=member,sha256=meta['sha256'],
                    original_matrix=p['joint_matrix'],HVP_error=error,additional_natural_integrations=0)


def frames(a,p,tmp):
    physical=inputs.document(a,p['physical'])
    require((p['body'],p['size'],p['h_mm'],p['scale']) in (('H040','H150',.4,1.),('H080','H150',.8,1.))
            and physical['h_mm']==p['h_mm'] and all(radial.sha(a.base/n)==v for n,v in physical['operators'].items()),
            'Different original wall model')
    physical=dict(physical,accepted_joint_matrix_sha256=p['joint_matrix'])
    old,solver,rules,reference=shared.old_model(a,physical,tmp)
    require(old.size==3009 and old.h==p['h_mm'] and old.scale==1 and old.legacy.size==2985 and
            np.array_equal(old.canonical_indices,np.arange(15,39)) and reference['old_matrix_sha256']==p['joint_matrix'],
            'Different retained material field or natural matrix')
    frame,selected,correct,fr=shared.measure.frame(a,physical,tmp,old)
    rows,_,_,_=mid.angles.native_rows(old.canonical,frame)
    B,Q,proof=natural_blocks(a,p,physical,tmp,rules,frame)
    new=joint.combined(old,frame,rows,B,Q)
    zero_off,zero_A,D,W,condition=joint.frames(new,solver,rows,B,Q)
    original_actions=np.vstack((np.zeros((3009,36)),np.eye(36)))
    original_actions[selected]=correct
    remainder=original_actions-D@(D.T@(new._reference@original_actions))
    require(D.shape==(3045,3037) and W.shape==(3045,3039) and np.max(abs(zero_A@original_actions))<1e-8,
            'Different original fully resolved natural frame')
    return old,new,frame,rules,D,W,remainder,dict(old=reference,new=proof,frame=fr,condition=condition)


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==v for n,v in p['operators'].items()),'Different peak calculation source')
    a.tmp=tmp
    restore=shared.held.native.bind(original.restore,__file__=__file__)
    prev=restore(a,tmp)
    fields,records=reader.recover(a,p,tmp)
    old,model,frame,rules,D,W,rem,reference=frames(a,p,tmp)
    spec=dict(plan=a.plan_sha,body=p['body'],h_mm=p['h_mm'],original_2985={str(i):v['x_sha256'] for i,v in records.items()},
              selected_controls=[[v['degree'],v['i']] for v in records.values()],reference=p['joint_matrix'],
              transform=radial.digest(frame['transform']),source_rules=[r.meta for r in rules])
    contract=shared.half.screen.signature(spec)
    require(prev is None or prev['contract']==contract,'Different restored source or target field')
    radial.save(a.out/'curve_identity.json',dict(contract=contract,inputs=spec,reference=reference))
    dst=a.out/'measured_selected_fixed_control_peaks.json'
    summary=dict(contract=contract,body=p['body'],h_mm=p['h_mm'],controls=spec['selected_controls'],
                 natural_source_reused=True,measured={},source_certificates={},scope=p['scope'])
    radial.save(dst,summary)
    states={}
    for tag,rule in zip(('G3','G5'),rules,strict=True):
        states[tag]=reader.evaluate(a,p,old,frame,rule,fields,records,contract)
    off0,A0=model.projected_equator(0.)
    with_cache=None
    try:
        try:
            with_cache=shared.correct.transport.MappedSampleCache(model,dict(contract=contract,size=3045),
                parent=a.grid_dir,audit_path=a.out/'mapped_samples.json')
            with_cache.original=model.uncached_sample
            model.sample_cache=with_cache
        except OSError as exc:
            radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
        for i,data in sorted(fields.items()):
            doc=records[i]
            degree=doc['degree']
            off,A=model.projected_equator(np.deg2rad(degree))
            before,prior=old.projected_equator(np.deg2rad(degree))
            phi=np.deg2rad(2*degree)
            R=np.array([[np.cos(phi),np.sin(phi)],[-np.sin(phi),np.cos(phi)]])
            require(np.max(abs(prior-A[:,:3009]))<1e-9 and np.max(abs(before-off))<1e-9 and
                    np.max(abs(A-R@A0))<1e-9 and np.max(abs(off-R@off0))<1e-9 and
                    np.max(abs(A@D))<1e-8,'Different physical C/S section at the selected angle')
            folder=a.out/'fields'/('a%d_i%02d'%(degree,doc['i']))
            folder.mkdir(parents=True,exist_ok=True)
            branch=copy(a)
            branch.out=folder
            own=shared.half.screen.signature([contract,degree,doc['i'],doc['x_sha256']])
            dest=folder/'material_midpoint_responses.json'
            value=json.loads(dest.read_bytes()) if dest.is_file() else None
            require(value is None or value['contract']==own,'Different restored peak control')
            if value is None or not value['source_stationarity']:
                point=dict(controls=data['controls'],source={k:states[k][i][2] for k in ('G3','G5')})
                g={k:states[k][i][0] for k in ('G3','G5')}
                source={k:states[k][i][1] for k in ('G3','G5')}
                shared.correct_field(branch,model,off,A,D,W,np.r_[data['x'],np.zeros(24)],g,point,source,rules,own,rem)
                value=json.loads(dest.read_bytes()) if dest.is_file() else None
            if value is not None:
                require(value['contract']==own,'Different actual peak field')
                value['original_2985_to_3045']={k:shared.held.joint.comparisons(data['source'][k],value['measured_sources'][k])
                                                for k in ('G3','G5')}
                value.pop('held_and_midpoint_comparison',None)
                value['displacement_spaces']=[2985,3045]
                value['scope']=p['scope']
                value['original_2985_parent']=doc
                radial.save(dest,value)
                summary['measured'][str(i)]=original.short_result(value,dict(path=str(dest.relative_to(a.out)),sha256=radial.sha(dest)))
                radial.save(dst,summary)
    finally:
        model.sample_cache=None
        if with_cache is not None:with_cache.close()


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
