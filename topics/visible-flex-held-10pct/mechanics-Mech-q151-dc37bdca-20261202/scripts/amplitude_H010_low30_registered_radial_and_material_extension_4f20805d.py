"""Embed one signed H010 positive-amplitude field in its nested shoulder and material dictionaries."""
from copy import copy
import hashlib
import json
from pathlib import Path
import shutil
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np

import amplitude_H010_actual_positive_low30_3735_fixed_phase_tangent_4f20805d as retained
import amplitude_H010_own_saved_material_border_4f20805d as saved_mid
import amplitude_measured_shoulder_second_space_4f20805d as shoulder
import amplitude_actual_fine_phase_torque_peak_material_comparison_4f20805d as phase

owner, shared = retained.owner, saved_mid.shared
radial, require = owner.radial, owner.require


def get_plan(a, pair):
    path = a.base / pair[0]
    require(radial.sha(path) == pair[1], 'Changed original physical request '+pair[0])
    return json.loads(path.read_bytes())


def array_readback(z, name, wanted):
    content=z.read(name)
    require(hashlib.sha256(content).hexdigest()==wanted, 'Changed archived member '+name)
    return json.loads(content)


def natural3975(a,p,tmp,wide,rules):
    receipt=get_plan(a,p['shoulder_receipt'])
    ref=receipt['source']
    arc=p['shoulder_archive']
    require((ref['run'],ref['artifact'],ref['ZIP_SHA256'],ref['producer']) ==
            (arc['run_id'],arc['archive_id'],arc['archive_sha256'],arc['source_commit']) and
            receipt['dimensions']==[3711,3975], 'Different original 3975 natural source')
    plan=get_plan(a,p['shoulder_plan'])
    model,geom=shoulder.build(wide,plan['target_positive_band_knots'],plan['maximum_knot_offset'])
    file=tmp/'shoulder3975.zip'
    shared.received.source.archive_download(arc,file)
    try:
        with ZipFile(file) as z:
            require(len(z.namelist())==len(set(z.namelist())), 'Duplicate shoulder member')
            metric=array_readback(z,'physical_metric.json',ref['metric_sha256'])
            physical=array_readback(z,'source.json',ref['source_sha256'])
            require(physical['radial_rules']==[r.meta for r in rules] and
                    physical['material_rings']==model.grid.q[model.rings].tolist() and
                    physical['space']['physical_parent_index_sha256']==geom['physical_parent_index_sha256'],
                    'Different parent indices, geometric reference or source rule on the 3975 space')
            cat=p['shoulder_index']
            prefix='reference_matrices/'+metric['reference']+'/'
            require(cat[0]==prefix+'index.json','Different saved natural reference')
            idx=array_readback(z,cat[0],cat[1])
            dest=tmp/'restored_3975'
            folder=dest/prefix;folder.mkdir(parents=True,exist_ok=True)
            (folder/'index.json').write_bytes(z.read(cat[0]))
            for name,spec in idx['matrices'].items():
                require(spec['dimension']==3975 and spec['matrix_sha256']==receipt['natural_component_sha256'][name],
                        'Different signed natural component '+name)
                for part in spec['upper_parts']:
                    entry=part['file']
                    require(Path(entry).name==entry,'Unexpected natural component path')
                    with z.open(prefix+entry) as src, (folder/entry).open('wb') as out:
                        shutil.copyfileobj(src,out)
                    require(radial.sha(folder/entry)==part['sha256'],'Changed natural matrix block')
            blocks,check=shoulder.sweeps.take_metric(dest,metric['reference'],3975)
            require(check==metric['extended'] and set(blocks)=={'membrane','bending'} and
                    all(radial.digest(v)==receipt['natural_component_sha256'][k] for k,v in blocks.items()),
                    'Incomplete physical natural reference')
    finally:
        file.unlink(missing_ok=True)
    return model,.1*blocks['membrane']+.1**3*blocks['bending'],geom


def original_field(a,p,tmp):
    src=get_plan(a,p['stationary_plan']);physical=get_plan(a,[src['physical_parent']['path'],src['physical_parent']['sha256']])
    require(all(radial.sha(a.base/k)==v for k,v in physical['operators'].items()),
            'Changed original low-field material operator')
    src=dict(src,archive_members=dict(src['archive_members']))
    src['archive_members'][p['odd_member'][0]]=p['odd_member'][1]
    root,proof,ident,prior,result,x,grads=retained.read_source(a,src,tmp)
    tag='G5_odd';item=result['source_force_files'][tag]
    file=root/item['file']
    require((item['file'],item['archive']['sha256'])==tuple(p['odd_member']) and
            not item['old_force_reused'] and radial.sha(file)==p['odd_member'][1],
            'Different odd angular source')
    with np.load(file,allow_pickle=False) as z:
        require(int(z['done'])==556 and str(z['contract'])==item['archive']['contract'] and
                np.array_equal(z['measured'],item['reported_work_39']), 'Incomplete original odd angular derivative')
        grads[tag]=np.r_[z['legacy'],z['measured'][15:]]
    require(radial.digest(grads[tag])==item['gradient_sha256'],'Changed stored odd angular force')
    orig=SimpleNamespace(**dict(vars(a),resume=None,plan=a.base/src['physical_parent']['path'],
                                plan_sha=src['physical_parent']['sha256']))
    old,parent,_,rules,point,_,matrix,missing,small,_,_=owner.geometry.prepare(orig,physical,tmp)
    require(point['actual_field']==result['prior_field'] and [r.meta for r in rules]==ident['rule'] and
            old.size==3735 and old.h==.1, 'Changed original stationary-point frame')
    shutil.copyfile(root/'border.npz',a.out/'border.npz')
    previous=owner.fill_border(orig,old,rules[0],matrix,missing,result['contract'])
    require(previous['archive']['restored']==328 and previous['archive']['blocks']==328,
            'The old 726-by-24 block was not restored from its measured parent')
    owner.geometry.natural.extend(old,matrix,parent)
    oldsolver=radial.PathSolver(old,SimpleNamespace(stationarity=radial.GATE,maxiter=0))
    owner.joint.corrector.verify_witness(SimpleNamespace(out=root),dict(prior),old,result['control'],x)
    return old,oldsolver,rules,result,x,grads,small


def prepare(a,p,tmp):
    old,oldsolver,rules,result,x,grads,small=original_field(a,p,tmp)
    wider,Hwide,geom=natural3975(a,p,tmp,old.legacy,rules)
    common=wider.parent_indices
    spec=get_plan(a,p['midpoint_plan'])
    little,_,smallrules,_=saved_mid.owner.own_model(a,spec,tmp)
    require([r.meta for r in smallrules]==[r.meta for r in rules],
            'Different rules in measured small midpoint block')
    frame,_,_,fr=shared.measure.frame(a,spec,tmp,little)
    rows,_,_,_=shared.mid.angles.native_rows(old.canonical,frame)
    BQ=saved_mid.original_border(a,spec,tmp,rules,fr)
    midmap=np.r_[common[small],np.arange(3975,3999)]
    oldmap=np.r_[common,np.arange(3975,3999)]
    smallmap=np.r_[small,np.arange(3711,3735)]
    require(owner.metric.relative(old._reference[np.ix_(smallmap,smallmap)],little._reference)<=2e-8,
            'Different natural metric on 3009 previously measured midpoint rows')
    del little
    midmodel=copy(old)
    midmodel.legacy=wider;midmodel.size=3999
    midmodel.basis=copy(wider.basis)
    midmodel.basis.extra=[*wider.basis.extra,*old.canonical.basis.extra[15:39]]
    midmodel.s=copy(wider.s);midmodel.s.basis=midmodel.basis;midmodel.s.size=4001
    midmodel.s.xrest=np.zeros(4001);midmodel.s._last=None
    midmodel.gauge=midmodel.pose_rows(midmodel.registration_weights,midmodel.grid.yr[0])
    midmodel.observables=owner.geometry.angular.material_rows(midmodel)
    require(max(np.max(np.abs(getattr(midmodel,k)[:,oldmap]-getattr(old,k))) for k in ('gauge','observables'))<1e-8
            and owner.metric.relative(Hwide[np.ix_(common,common)],old._reference[:3711,:3711])<=2e-8,
            'The 3735 original rows or the 3711 natural submatrix changed')
    midmodel._reference=np.zeros((3999,3999));midmodel._reference[:3975,:3975]=Hwide
    midmodel._reference[np.ix_(oldmap,oldmap)]=old._reference
    cross=np.zeros((3999,36))
    cross[midmap]=BQ['cross']
    construct=phase.translated(shared.joint.combined,[('model.size=3045','model.size=old.size+36')])
    model=construct(midmodel,frame,rows,cross,BQ['self_block'])
    unrepresented=np.arange(wider.basis.size).reshape(wider.basis.shape)[:,112:120].ravel()
    extra=np.arange(3999,4035)
    require(np.array_equal(np.sort(np.r_[oldmap,unrepresented,extra]),np.arange(4035)) and
            np.array_equal(np.sort(np.r_[midmap,np.arange(wider.basis.size).reshape(wider.basis.shape)[:,90:120].ravel()]),np.arange(3999)),
            'Overlapping or missing physical coordinates')
    z=np.zeros(model.size);z[oldmap]=x
    target=owner.joint.corrector.sampled_jets(model,z);before=owner.joint.corrector.sampled_jets(old,x)
    require(max(owner.joint.corrector.max_relative(l,r) for l,r in zip(target,before,strict=True))<1e-9,
            'Nested radial interpolation changed the accepted physical field')
    return model,old,oldsolver,rules,result,z,grads,oldmap,unrepresented,extra,geom
