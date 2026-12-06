"""Restore both measured M13 roots, their common section, and the completed M15 work without a new source sweep."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

import fold_a90_M15_added_work_on_measured_M13_endpoints_4f20805d as work
import fold_a90_M13_original_endpoint_and_middle_sources_4f20805d as stored

branch, radial, require=work.branch,work.radial,work.require


def read_work(a,plan,tmp,old,receipt,identity):
    reg=plan['measured_work_archive']
    measured=plan['measured_work_members']
    saved={}
    where=tmp/'measured_M15_work'
    where.mkdir(parents=True,exist_ok=True)
    with TemporaryDirectory(dir=tmp) as scratch:
        path=Path(scratch)/'M15_endpoint_source.zip'
        work.source.records.wall.archived.archive_download(reg,path)
        with ZipFile(path) as z:
            require(len(z.namelist())==len(set(z.namelist())),'Duplicate M15 source member')
            filename='M15_endpoints_virtual_work_and_local_response.json'
            report=json.loads(stored.extract(z,where,filename,measured[filename]).read_bytes())
            require(report['contract']==identity and report['source_shape']==[6084,6076] and
                    report['angle_deg']==90 and report['h_mm']==receipt['h_mm']==.00218 and
                    report['original_common_M13_middle_G5']==receipt['common_middle_G5'] and
                    report['original_M13_barrier_J']==receipt['by_rule']['G5']['saddle_minus_well']['energy_J'],
                    'Different M13 endpoints, source wall or M15 reference')
            native=report['native']
            key=branch.nested.signature(dict(run=identity,role='native_M15_plus24',h_mm=.024,
                original=radial.digest(old._reference),keep=native['retained_indices_sha256'],
                add=radial.digest(np.arange(27*65*3,31*65*3))))
            index='reference_matrices/'+key+'/index.json'
            stored.restore_native(z,a.out,dict(member=index,sha256=measured[index],dimension=6084,
                matrix_sha256=native['natural_reference']['new_sha256']))
            coord=Path('reference_matrices')/identity/'M15_physical_coordinates.json'
            record=json.loads(stored.extract(z,a.out,coord,measured[coord.as_posix()]).read_bytes())
            require(record['contract']==identity and record['natural_sha256']==native['natural_reference']['new_sha256'],
                    'Different M15 physical natural metric')
            stored.extract(z,a.out,coord.with_suffix('.npz'),record['sha256'])
            for order,blocks in ((3,328),(5,556)):
                tag='G'+str(order)
                coverage=report['source_coverage'][tag]
                require(coverage['first_variation']['completed_blocks']==blocks,'Incomplete original M15 forces')
                for role in ('well','saddle'):
                    rec=report['measurements'][tag][role]
                    selected=report['selected'][role]
                    node=receipt['roots'][role]['by_rule'][tag]
                    require(rec['source']['old_state']==node['state_sha256'] and rec['source']['old_x']==node['x_sha256']
                            and rec['source']['full_section_index']==node['index'] and rec['new_raw_work_count']==780
                            and rec['retained_force_values']==5304 and rec['minimum_area_ratio']>0,
                            'Different parent of the 780 measured virtual works')
                    strength=stored.extract(z,where,f'M15_{role}_{tag}_force.npz',rec['force_array_sha256'])
                    item=dict(force=strength,measurement=rec,selected=selected)
                    response=report.get('responses',{}).get(tag,{}).get(role,{})
                    if selected['residual_l2']:
                        require(coverage['selected_HVP']['completed_blocks']==blocks,'Missing current material action')
                        item['response']=response
                        item['direction']=stored.extract(z,where,f'M15_{role}_{tag}_local_direction.npz',
                                                         response['direction_data_sha256'])
                    saved[role,order]=item
    return report,saved


def restore(a,p,tmp):
    request=work.center.physical.verified(a,p['M15_work_request'])
    require(all(radial.sha(a.base/k)==v for k,v in request['operators'].items()),'Changed retained endpoint operator')
    identity=branch.nested.signature([p['M15_work_request'][1],radial.sha(Path(work.__file__)),request['measured_M13_pair']])
    old_setup,original,receipt,_=work.source.restore(a,request,tmp,orders=(3,5),include_middle=True)
    old=old_setup[0]
    work.fold.wall(old,.024)
    report,saved=read_work(a,p,tmp,old,receipt,identity)
    setup,keep,added,proof=work.new.build(a,identity,old_setup)
    model,off,A,L,D,_,_=setup
    native=report['native']
    require(D.shape==(6084,6076) and radial.digest(D)==native['fixed_basis_sha256'] and
            radial.digest(L)==native['lift_sha256'] and radial.digest(keep)==native['retained_indices_sha256']
            and radial.digest(model._reference)==native['natural_reference']['new_sha256'],
            'Different 90-degree M15 displacement space')
    work.fold.wall(old,receipt['h_mm'])
    work.fold.wall(model,receipt['h_mm'])
    parents={}
    for (key,order),prior in original.items():
        role='well' if key=='minimum' else key
        x=prior['x']
        embedded,physical=work.new.natural.angular.embed(old,model,x,90.)
        require(np.array_equal(embedded[keep],x) and not np.any(embedded[added]) and
                np.max(abs(off+A@embedded-[prior['m']['C_mm'],0.]))<1e-8 and np.max(abs(model.gauge@embedded))<1e-8,
                'The larger chart changed this parent field')
        data=None
        if role!='middle':
            item=saved[role,order]
            measured=item['measurement']
            with np.load(item['force'],allow_pickle=False) as z:
                g=z['physical_g'].copy();fixed=z['fixed_g']
                require(g.shape==(6084,) and fixed.shape==(6076,) and np.array_equal(z['x'],embedded) and
                        radial.digest(g[keep])==measured['source']['old_force'] and np.max(abs(D.T@g-fixed))<1e-10,
                        'Different measured force at the M13 embedded endpoint')
            data=dict(g=g,force_sha256=measured['force_array_sha256'])
            if 'direction' in item:
                with np.load(item['direction'],allow_pickle=False) as z:
                    trial=z['raw'].copy();action=z['source_HVP'].copy();relaxed=z['relaxed'].copy()
                response=item['response']
                require(trial.shape==action.shape==relaxed.shape==(6084,) and
                        radial.digest(trial)==item['selected']['chosen_direction_sha256'] and
                        radial.digest(relaxed)==response['relaxed_direction_sha256'],'Different measured local response')
                data.update(trial=trial,action=action,relaxed=relaxed,response=response)
        parents[role,order]=dict(prior,x=embedded,embedding=physical,known=data)
    return setup,parents,keep,added,receipt,proof
