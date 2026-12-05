"""Recover the 30-degree K81 coefficient fields and their measured Cartesian material arrays."""
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import fold_a30_K81_M11_virtual_work_at_connected_roots_4f20805d as measured
import fold_a90_M13_original_endpoint_and_middle_sources_4f20805d as storage

own, require, radial, branch = measured.own, measured.require, measured.radial, measured.branch
take=own.measurement.extract
download=own.measurement.prior.receiver.archive_source.archive_download


def material_work(a,p,tmp):
    work=own.original.checked(a,p['work_request'])
    formal=own.original.checked(a,p['added_work'])
    pair=own.original.checked(a,work['pair'])
    common=pair['a30']['connected_pair']
    source=formal['inputs']['sources']
    require(formal['h_mm']==common['common_parent']['h_mm']==.00365 and
            formal['original_common_middle']==common['common_parent'] and formal['alpha_deg']==30 and
            all(radial.sha(a.base/n)==x for n,x in work['operators'].items()),'Different measured pair')
    archive=tmp/'measured-M11-work.zip'
    download(p['work_archive'],archive)
    known={}
    with ZipFile(archive) as z:
        report=json.loads(take(z,tmp/'work','a30_M11_endpoint_source_work_and_selected_response.json',
                               source['report']['sha256']).read_bytes())
        evidence=report['source']
        ident=branch.nested.signature([p['work_request'][1],radial.sha(Path(measured.__file__)),work['pair']])
        coordinates=formal['coordinate_registration']
        require(coordinates['contract']==ident and evidence['natural_reference']==formal['actual_M11_natural_reference'],
                'Different measured natural coordinate frame')
        native=source['native_index']['path'].split('/output/')[1]
        storage.restore_native(z,a.out,dict(member=native,sha256=source['native_index']['sha256'],
                                          dimension=5628,matrix_sha256=coordinates['natural_sha256']))
        # Guard the native lookup before the builder, so a changed frame cannot start a new reference assembly.
        add=np.arange(19*81*3,23*81*3)
        key=branch.nested.signature(dict(run=ident,role='native_M11_plus24',h_mm=.05,original=work['native_H0_sha256'],
                                         keep=evidence['retained_indices_sha256'],add=radial.digest(add)))
        require(native=='reference_matrices/'+key+'/index.json','Changed original natural stage')
        name=Path(source['coordinates']['path'].split('/output/')[1])
        take(z,a.out,name,source['coordinates']['sha256'])
        take(z,a.out,name.with_suffix('.npz'),coordinates['sha256'])
        for role in ('well','saddle'):
            for tag in ('G3','G5'):
                m=report['measurements'][tag][role]
                r=report['responses'][tag][role]
                f=formal['by_rule'][tag]['endpoints'][role]
                require(m['source']['state']==f['original_state'] and m['source']['x']==f['original_x'] and
                        m['force_array_sha256']==f['force_array_sha256'] and f['selected_response']==r,
                        'Different measured endpoint source')
                where=tmp/'work'
                force=take(z,where,f'M11_{role}_{tag}_force.npz',m['force_array_sha256'])
                direction=take(z,where,f'M11_{role}_{tag}_local_direction.npz',r['direction_data_sha256'])
                known[role,int(tag[1:])]=dict(force=force,direction=direction,measurement=m,
                                              response=r,selected=report['selected'][role])
    archive.unlink()
    old,setup,kept,added,reg,native=own.frames(a,work,ident,tmp)
    model,_,_,L,D,_,_=setup
    require(radial.digest(model._reference)==coordinates['natural_sha256'] and
            radial.digest(kept)==evidence['retained_indices_sha256'] and
            radial.digest(D)==evidence['fixed_basis_sha256'] and radial.digest(L)==evidence['lift_sha256'] and
            np.array_equal(added,add),'Different measured source coordinates')
    return work,pair,known,old,setup,kept,added,reg,native


def source_member(archive,member):
    prefix='q151-extension-'+str(archive['run_id'])+'-1-'
    require(archive['archive_name'].startswith(prefix),'Different source history name')
    case=archive['archive_name'][len(prefix):]
    return '/'.join((str(archive['run_id']),'1',case,str(archive['archive_id']),archive['archive_sha256'],member))


def endpoints(a,work,pair,old,setup,tmp,reg,known,kept):
    # The original intake checks each literal endpoint and its actual source. Include the
    # other Cartesian sums needed for its rectangular tangent extension now as well.
    read=own.adapter.translated(own.read_endpoints,[
        ("for key in ('H','force'):","for key in header['members']:"),
        ("dict(y=y,old_force=g,index=index,signed=dict(","dict(y=y,m=m,member=source_member(reg,row['state']),"
         "old_force=g,index=index,signed=dict(")],source_member=source_member)
    rows=read(a,work,pair,old,setup,tmp,reg)
    D=setup[4]
    fields={}
    for key,row in rows.items():
        saved=known[key]
        m=saved['measurement']
        require(row['evidence']['state']==m['source']['state'] and row['evidence']['x']==m['source']['x'] and
                radial.sha(row['index'])==m['source']['index'],'Different endpoint source fields')
        with np.load(saved['force'],allow_pickle=False) as z:
            g=z['physical_g']
            require(g.shape==(5628,) and np.array_equal(z['x'],row['y']) and
                    np.array_equal(g[kept],row['old_force']) and z['fixed_g'].shape==(5620,) and
                    np.max(abs(D.T@g-z['fixed_g']))<1.e-10,'Different measured complete force')
        with np.load(saved['direction'],allow_pickle=False) as z:
            raw,action,relaxed=z['raw'],z['source_HVP'],z['relaxed']
            require(raw.shape==action.shape==relaxed.shape==(5628,) and np.isfinite(action).all() and
                    radial.digest(relaxed)==saved['response']['relaxed_direction_sha256'] and
                    radial.digest(raw)==saved['selected']['chosen_direction_sha256'],'Different selected direction')
        fields[key]=dict(x=row['y'],m=row['m'],sha=row['evidence']['state'],member=row['member'],index=row['index'],
                         known=dict(g=g,trial=raw,action=action,relaxed=relaxed,response=saved['response'],
                                    force_sha256=m['force_array_sha256']))
    return fields


def middle(a,p,work,signed,old,setup,tmp):
    request=own.original.checked(a,work['native_problem'])
    receipt=own.original.checked(a,request['bracket_receipt'])
    spec=p['middle_archive']
    parts=receipt['source'].split('/')
    middle,=[r for r in receipt['sections'] if r['label']=='middle']
    parent=signed['a30']['connected_pair']['common_parent']
    require(int(parts[0])==spec['run_id'] and int(parts[-2])==spec['archive_id'] and
            parts[-1]==spec['archive_sha256'] and receipt['source_sha']==spec['source_commit'] and
            middle['force_interval_N'][1]<0 and middle['C_mm']==parent['common_middle_C_mm'] and
            middle['by_rule']['G5']['state_sha256']==parent['common_middle_state'],
            'Different originally negative common middle')
    old_model,off,A,_,_,grid,rules=old
    model,offset,axes,_,_,_,_=setup
    target=tmp/'middle.zip'
    download(spec,target)
    found={}
    with ZipFile(target) as z:
        for order in (3,5):
            row=middle['by_rule']['G'+str(order)]
            ref=row['full_section']
            local=tmp/'middle'
            src=take(z,local,row['state'],row['state_sha256'])
            index_name=Path(row['progress']).parent/'states/blocks/full_section/index.json'
            idx=take(z,local,index_name,ref['index_sha256'])
            header=json.loads(idx.read_bytes())
            total={3:328,5:556}[order]
            require(header['completed']==header['total']==total and ref['completed_blocks']==total and
                    ref['contract_sha256']==header['contract_sha256'],'Incomplete original middle sections')
            for group in header['members'].values():
                for part in group:
                    require(part['file']==part['sha256']+'.npz','Changed original source part')
                    take(z,local,index_name.parent/part['file'],part['sha256'])
            x,m,e=own.cp.load_state(src,row['state_sha256'],own.fold.SCHEMA,a.plan_sha)
            own.fold.trusted_parent(m)
            require(m['status']=='solved' and m['mode']=='section' and m['order']==order and m['M']==9 and
                    m['K']==81 and m['angle_deg']==30 and m['h_mm']==.00365 and m['source_sha256']==a.source_kernels
                    and m['axes']==rules[order].meta and m['parent']==row['predecessor'] and
                    m['C_mm']==middle['C_mm'] and m['x_sha256']==row['field']==parent['common_middle_x'] and
                    m['source_block_coverage']['full_section']['index_sha256']==radial.sha(idx),
                    'Different original negative middle or source')
            own.original.section.inputs.physical.recorded.evidence(old_model,x,off,A,e,m,grid,a.fold_plan)
            y,_=own.space.angular.embed(old_model,model,x,30.)
            require(radial.digest(x)==row['field'] and np.max(abs(offset+axes@y-[m['C_mm'],0.]))<1e-8 and
                    np.max(abs(model.gauge@y))<1e-8,'Different embedded negative middle')
            found['middle',order]=dict(x=y,m=m,sha=row['state_sha256'],
                member=receipt['source']+'/'+row['state'],index=idx,known=None)
    target.unlink()
    require(found['middle',5]['m']['parent']['state_sha256']==found['middle',3]['sha'] and
            np.array_equal(found['middle',5]['x'],found['middle',3]['x']),'Different middle source pair')
    return found
