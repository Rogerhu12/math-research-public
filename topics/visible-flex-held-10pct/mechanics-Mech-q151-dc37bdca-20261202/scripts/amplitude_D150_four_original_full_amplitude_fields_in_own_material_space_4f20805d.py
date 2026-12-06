"""Read the D150 natural border and check its four measured full-amplitude peaks."""
from copy import copy
from io import BytesIO
import inspect
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import numpy as np

import amplitude_D150_actual_half_material_native_axes_and_two_original_source_rules_4f20805d as measured
import amplitude_H040_H080_selected_fixed_curve_peak_controls_4f20805d as peak

prior=measured.prior
inputs,shared,joint,radial,require=peak.inputs,peak.shared,peak.joint,peak.radial,peak.require


def owned_reference(a, physical, tmp):
    # The original D150 audit fills old_identity from the five original half fields.
    # measured.run binds its actual component check into old_model before calling this function.
    prior.archive_fields(a,physical,physical['groups'][0],tmp)
    return old_model(a,physical,tmp)


def transfer_probes(fn, evidence):
    # For identical registered axes reuse the three source actions already measured on this 2985 matrix.
    # A physically different set of axes still invokes the producer's real three-vector quadrature.
    def prior_probes(plan, model, cm, cb, numeric, source, hs):
        facts=evidence['components']
        axes=facts['present_raw_discretization_axes']['current']
        matrix=facts['direct_2985_from_original_archive']['current']
        if not (hs==[.6] and model.size==2985 and model.scale==.8268001397202 and cb is None
                and axes==numeric and matrix==radial.digest(cm) and source['numerical_axes']==
                facts['legacy_original_numerical_axes']['current'] and plan['identity']==
                facts['legacy_identity']['current'] and plan['manifest_sha256']==
                facts['legacy_manifest_sha256']['current'] and plan['producer']==facts['legacy_producer']['current']):
            return None
        replay=evidence['complete_G3_reference_action_residuals']
        values=replay.get(str(hs[0]),[])
        if evidence['original_complete_G3_natural_action_gate'] and len(values)==3 and np.isfinite(values).all() and max(values)<=2e-8:
            return replay
        return None
    text=inspect.getsource(fn)
    needle='    if not exact:\n'
    require(text.count(needle)==1,'Changed natural source action replay')
    update=("    saved = None if exact else prior_probes(s,model,cm,cb,numeric,source,hs)\n"
            "    if saved is not None:\n        errors=saved\n    elif not exact:\n")
    namespace=dict(fn.__globals__,prior_probes=prior_probes)
    exec(compile(text.replace(needle,update),fn.__code__.co_filename,'exec'),namespace)
    return namespace[fn.__name__]


def frames(a,p,tmp):
    request=inputs.document(a,p['source_registration'])
    physical=inputs.document(a,p['physical'])
    state=inputs.document(a,p['source_identity'])
    component=inputs.document(a,p['material_comparison'])
    manifest=inputs.document(a,p['source_manifest'])
    archive=p['natural_archive']
    require(physical['physical_family']=='D150' and request['physical']==[p['physical']['path'],p['physical']['sha256']]
            and manifest['source_sha']==archive['source_commit'] and int(manifest['run_id'])==archive['run_id']
            and manifest['script_sha256']==p['operators']['scripts/'+manifest['job']['script']]
            and set(component['differences'])<={'present_raw_discretization_axes'} and
            (component['original_G3_numerical_layout'] or component['original_complete_G3_natural_action_gate']),
            'Different D150 material reference or source')
    source=copy(a)
    source.plan_sha=p['source_registration']['sha256']
    source.plan=a.base/p['source_registration']['path']
    require(source.plan_sha in manifest['job']['args'],'Different measured D150 execution')
    target=prior.native.proxy(prior,run=owned_reference)
    original=prior.diameter.screen.path.inputs
    metric=transfer_probes(original.saved_metric,component)
    with patch.object(original,'saved_metric',metric):
        old,solver,rules,reference=prior.native.bind(measured.run,prior=target)(source,request,tmp)
    require(old.size==3009 and old.legacy.size==2985 and old.h==.6 and old.scale==p['scale']
            and reference['old_matrix_sha256']==p['joint_matrix'] and
            [r.meta for r in rules]==state['source_rules'] and state['h_mm']==.6 and
            state['single_natural_reference']['old_matrix_sha256']==p['joint_matrix'],
            'Different physical dictionary or source rules')
    rawpath=tmp/'D150_own_physical_material.zip'
    shared.received.source.archive_download(archive,rawpath)
    try:
        with ZipFile(rawpath) as z:
            for name,digest in p['source_members'].items():
                require(manifest['outputs'][name]['sha256']==digest,'Different D150 original source member')
            name='D150_material_midpoints/native_chart.npz'
            body=peak.reader.content(z,name,manifest['outputs'][name])
            at=a.out/name
            at.parent.mkdir(parents=True,exist_ok=True)
            at.write_bytes(body)
            name='shared_sources/G3.npz'
            src=peak.reader.content(z,name,manifest['outputs'][name])
        with np.load(BytesIO(src),allow_pickle=False) as data:
            require(int(data['done'])==328,'Incomplete D150 material reference')
            B,Q,action=(data[k].copy() for k in ('cross','self_block','action'))
    finally:
        rawpath.unlink(missing_ok=True)
    frame,selected,correct,fr=prior.native_frame(source,physical,tmp,old)
    rows,_,_,_=shared.mid.angles.native_rows(old.canonical,frame)
    require(fr['native_chart_sha256']==p['source_members']['D150_material_midpoints/native_chart.npz'] and
            fr['transformation_sha256']==state['field_and_midpoint_chart']['transformation_sha256'] and
            B.shape==(3009,36) and Q.shape==(36,36) and action.shape==(3045,) and
            np.isfinite(B).all() and np.isfinite(Q).all() and np.isfinite(action).all() and
            np.max(abs(Q-Q.T))<=1e-8*max(1.,float(np.max(abs(Q)))),'Different D150 angular chart or tangent')
    Q=.5*(Q+Q.T)
    probe=np.sin(.39*np.arange(1,37))
    probe/=np.linalg.norm(probe)
    err=float(np.linalg.norm(np.r_[B@probe,Q@probe]-action)/max(1.,np.linalg.norm(action)))
    require(err<=2e-8,'D150 original complete reference action failed')
    model=joint.combined(old,frame,rows,B,Q)
    off,A,D,W,condition=joint.frames(model,solver,rows,B,Q)
    directions=np.vstack((np.zeros((3009,36)),np.eye(36)))
    directions[selected]=correct
    remainder=directions-D@(D.T@(model._reference@directions))
    require(D.shape[0]==W.shape[0]==3045 and 3001<=D.shape[1]<=3037 and 3003<=W.shape[1]<=3039 and
            np.max(abs(np.vstack((model.gauge,A))@directions))<1e-8,'Different eight fixed control rows')
    return old,model,frame,rules,D,W,remainder,dict(original=reference,source_archive=archive['archive_id'],
        members=p['source_members'],source_HVP_error=err,natural_matrix_assemblies=0,
        fixed_directions=D.shape[1],pose_free_directions=W.shape[1],condition=condition)


def run(a,registration,tmp):
    original=inputs.document(a,registration['actual_fields'])
    require(original['body']=='D060' and original['size']=='D150' and original['scale']==.8268001397202 and
            original['h_mm']==.6 and [d['degree'] for d in original['controls']]==[30,45,60,90] and
            original['physical_source_registration']==registration['source_registration'] and
            set(original['physical_operators']).issubset(registration['operators']) and
            all(registration['operators'][k]==v for k,v in original['physical_operators'].items()),
            'Different D150 full-amplitude controls or source')
    p=dict(original,**{k:v for k,v in registration.items() if k!='actual_fields'})
    return prior.native.bind(peak.run,frames=frames,__file__=__file__)(a,p,tmp)


if __name__=='__main__':
    prior.native.bind(shared.held.joint.main,run=run)()
