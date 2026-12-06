"""Check the H.6 full-amplitude middle-surface strain at the measured 30-degree field."""
from copy import copy
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import amplitude_H060_three_measured_full_amplitude_fields_on_own_material_space_4f20805d as natural
import amplitude_H060_fixed30_peak_and_two_valley_controls_from_23_measured_gradients_4f20805d as source

shared, radial, require = natural.shared, natural.radial, natural.require


def field(a,p,tmp):
    m=source.registered_document(a,p['manifest'])
    doc=source.registered_document(a,p['point'])
    certified=source.registered_document(a,p['formal'])
    arc=p['archive']
    base=certified['controls']['0']
    f=doc['field']
    tag_names=('G3','G5')
    require(m['source_sha']==arc['source_commit'] and int(m['run_id'])==arc['run_id'] and
            m['solver_step']=='success' and certified['archive']==arc and
            doc['contract']==base['contract'] and f==base['field'] and doc['source']==base['source'] and
            doc['parent']==base['parent'] and f['iteration']==31 and doc['source_stationarity_pass'] and
            doc['controls']['degree']==30 and doc['controls']['target_mm']==base['C_mm'] and
            set(doc['source'])==set(tag_names), 'Different measured wall, control or source')
    pack=tmp/'H060_fixed30_accepted_amp_and_source.zip'
    source.parent.archive_download(arc,pack)
    try:
        with ZipFile(pack) as z:
            def numeric(member):
                return np.load(BytesIO(natural.peak.reader.content(z,member,m['outputs'][member])),allow_pickle=False)
            require(m['outputs'][f['member']]['sha256']==f['npz_sha256'], 'Different archived displacement')
            with numeric(f['member']) as v:
                x=v['x'].copy()
                require(x.shape==(3009,) and radial.digest(x)==f['x_sha256'] and
                        str(v['contract'])==doc['contract'] and int(v['iteration'])==f['iteration'],
                        'Different corrected full-amplitude field')
            with numeric(f['member'][:-4]+'-witness.npz') as w:
                witness={key:w[key].copy() for key in ('jets','cs','pose')}
            g={}
            for tag,count in zip(tag_names,(328,556),strict=True):
                s=doc['source'][tag]; reg=s['archive']; member=reg['file']
                require(s['all_three_stationarity_pass'] and reg['field_sha256']==f['x_sha256'] and
                        m['outputs'][member]['sha256']==reg['sha256'], 'Different archived force '+tag)
                with numeric(member) as v:
                    g[tag]=v['gradient'].copy()
                    require(str(v['signature'])==reg['source_sha256'] and int(v['done'])==reg['blocks']==count and
                            g[tag].shape==(3009,) and radial.digest(g[tag])==reg['joined_gradient_sha256'] and
                            radial.digest(v['canonical'])==reg['canonical_gradient_sha256'],
                            'Different original source vector '+tag)
    finally:
        pack.unlink(missing_ok=True)
    return doc,x,g,witness


def run(a,p,tmp):
    require(radial.sha(Path(natural.__file__))==p['natural_entry_sha256'] and
            radial.sha(Path(shared.__file__))==p['sweep_entry_sha256'], 'Changed H.6 material calculation')
    a.tmp=tmp
    own=source.registered_document(a,p['natural_plan'])
    require(own['h_mm']==.6 and own['size']=='H150' and own['scale']==1. and
            all(radial.sha(a.base/k)==v for k,v in own['operators'].items()),
            'Different natural matrices or shell')
    doc,x,g,witness=field(a,p,tmp)
    old,model,frame,rules,D,W,remainder,ref=natural.frames(a,own,tmp)
    off,A=model.projected_equator(np.deg2rad(30.))
    before,original=old.projected_equator(np.deg2rad(30.))
    zero,B=model.projected_equator(0.)
    ang=np.deg2rad(60.)
    R=np.array([[np.cos(ang),np.sin(ang)],[-np.sin(ang),np.cos(ang)]])
    cs,pose=shared.measure.original.controls(old,doc['controls'],x)
    require(radial.digest(old._reference)==own['joint_matrix'] and model.h==old.h==.6 and
            D.shape==(3045,3037) and W.shape==(3045,3039) and
            max(shared.measure.max_relative(v,w) for v,w in zip(
                shared.measure.sampled_jets(old,x),witness['jets'],strict=True))<1e-9 and
            np.max(abs(cs-witness['cs']))<1e-9 and np.max(abs(pose-witness['pose']))<1e-8 and
            abs(cs[0]-doc['controls']['target_mm'])<1e-8 and abs(cs[1])<1e-8 and
            np.max(abs(before-off))<1e-9 and np.max(abs(original-A[:,:3009]))<1e-9 and
            np.max(abs(off-R@zero))<1e-9 and np.max(abs(A-R@B))<1e-9 and np.max(abs(A@D))<1e-8,
            'Different two-ring control, current field or allowable directions')
    spec=dict(plan=a.plan_sha,h_mm=.6,degree=30,control=0,parent=doc['contract'],field=doc['field'],
              reference_3009=own['joint_matrix'],reference_3045=radial.digest(model._reference),
              additional_material_directions=36,frame=radial.digest(frame['transform']),
              current_forces={tag:radial.digest(v) for tag,v in g.items()},rules=[r.meta for r in rules])
    contract=shared.half.screen.signature(spec)
    restore=shared.held.native.bind(shared.restore,__file__=__file__)
    restore(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,inputs=spec,natural_border=ref))
    observations={30:dict(doc=doc,x=x,g=g)}
    options=dict(degrees=[30],h_mm=.6,peak={'30':'middle'})
    forces={};provenance={}
    for tag,rule in zip(('G3','G5'),rules,strict=True):
        value,record=shared.measurements(a,options,old,observations,frame,rule,False,contract)
        work=value['work'][0]
        require(work.shape==(36,) and np.isfinite(work).all(), 'Different added material work')
        forces[tag]=np.r_[g[tag],work]
        provenance[tag]=dict(shared_sweep=record,old_gradient=radial.digest(g[tag]),
                             old_source=doc['source'][tag]['archive'],added_work=work.tolist(),
                             measured_middle_peak=value['location'][0].tolist())
    radial.save(a.out/'measured_work_at_original_full_field.json',
                dict(field=doc['field'],contract=contract,source=provenance))
    cache=None
    try:
        try:
            cache=shared.correct.transport.MappedSampleCache(model,dict(contract=contract,size=3045),
                      parent=a.grid_dir,audit_path=a.out/'mapped_samples.json')
            cache.original=model.uncached_sample
            model.sample_cache=cache
        except OSError as exc:
            radial.save(a.out/'cache_unavailable.json',dict(reason=str(exc)))
        folder=a.out/'angles'/'30'
        folder.mkdir(parents=True,exist_ok=True)
        branch=copy(a);branch.out=folder
        key=shared.half.screen.signature([contract,30,0,radial.digest(x)])
        dest=folder/'material_midpoint_responses.json'
        old_result=json.loads(dest.read_bytes()) if dest.is_file() else None
        require(old_result is None or old_result['contract']==key,'Different saved response')
        if old_result is None or not old_result['source_stationarity_on_resolved_section']:
            shared.correct_field(branch,model,off,A,D,W,x,forces,doc,provenance,rules,key,remainder)
        if dest.is_file():
            res=json.loads(dest.read_bytes())
            require(res['contract']==key and res['displacement_spaces']==[3009,3045],
                    'Different adjacent material response')
            res['scope']='Full prescribed H.6 amplitude at 30 degrees, using the measured 3009-coefficient field.'
            res['parent_3009']=doc['field']
            res['targeted_quantity']='quadrature_mid_abs'
            radial.save(dest,res)
    finally:
        model.sample_cache=None
        if cache is not None:cache.close()


if __name__=='__main__':
    shared.held.native.bind(shared.held.joint.main,run=run)()
