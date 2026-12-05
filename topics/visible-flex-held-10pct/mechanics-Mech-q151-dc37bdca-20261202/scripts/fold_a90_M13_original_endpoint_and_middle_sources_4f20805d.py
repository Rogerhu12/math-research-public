"""Restore the measured M11 branch and its M13 Cartesian and natural material data."""
import json
from pathlib import Path
import tempfile
from zipfile import ZipFile

import numpy as np

import fold_a90_M13_actual_well_and_saddle_virtual_work_4f20805d as prior

center, branch, radial, require = prior.center, prior.branch, prior.radial, prior.require
extract = prior.extract


def restore_native(z, target, ref):
    path = extract(z,target,ref['member'],ref['sha256'])
    matrix = json.loads(path.read_bytes())['matrices']['direct']
    require(matrix['dimension']==ref['dimension'] and matrix['matrix_sha256']==ref['matrix_sha256'],
            'Different archived natural material matrix')
    for part in matrix['upper_parts']:
        extract(z,target,Path(ref['member']).parent/part['file'],part['sha256'])


def inputs(a,p,tmp):
    read=lambda spec:center.physical.verified(a,spec)
    request=read(p['work_request'])
    formal=read(p['work_receipt'])
    reg=formal['inputs']['producer']
    original=read(request['old_frame'])
    pair=read(request['pair'])['a90_M11']
    run_identity=branch.nested.signature([p['work_request'][1],radial.sha(Path(prior.__file__)),request['pair']])
    require(all(radial.sha(a.base/path)==v for path,v in request['operators'].items())
            and run_identity==formal['coordinate_contract']['contract'] and
            pair['common_middle_G5']==formal['common_M11_middle_G5']==original['shared_middle']['G5_state']
            and original['shared_middle']['force_interval_N'][1]<0 and original['h_mm']==formal['h_mm']==.00218,
            'Different measured endpoints or common interior field')
    # Retain only the reference coefficients, full force and previously measured Hessian actions.
    specs=formal['inputs']['sources']
    saved={}
    archive=tmp/'M13-work.zip'
    prior.prior.receiver.archive_source.archive_download(reg,archive)
    with ZipFile(archive) as z:
        require(len(z.namelist())==len(set(z.namelist())),'Repeated material-work archive member')
        report=json.loads(extract(z,tmp/'work','M13_endpoints_virtual_work_and_local_response.json',
                                  specs['report']['sha256']).read_bytes())
        for native in original['reference_matrices']:
            restore_native(z,a.out,native)
        coords=original['coordinate_arrays']
        for key in ('index','data'):
            extract(z,a.out,coords[key]['member'],coords[key]['sha256'])
        index=specs['native_index']['path'].split('/output/',1)[1]
        restore_native(z,a.out,dict(member=index,sha256=specs['native_index']['sha256'],dimension=5304,
                                    matrix_sha256=formal['coordinate_contract']['natural_sha256']))
        index=Path(specs['coordinates']['path'].split('/output/',1)[1])
        extract(z,a.out,index,specs['coordinates']['sha256'])
        extract(z,a.out,index.with_suffix('.npz'),formal['coordinate_contract']['sha256'])
        for tag in ('G3','G5'):
            for role in ('well','saddle'):
                data=report['measurements'][tag][role]
                response=report['responses'][tag][role]
                row=formal['by_rule'][tag]['endpoints'][role]
                require(data['source']['old_state']==row['state_M11'] and data['source']['old_x']==row['x_M11']
                        and row['force_array_sha256']==data['force_array_sha256']
                        and row['selected_response']==response,'Different embedded field, gradient, or HVP')
                force=extract(z,tmp/'work',f'M13_{role}_{tag}_force.npz',data['force_array_sha256'])
                direction=extract(z,tmp/'work',f'M13_{role}_{tag}_local_direction.npz',response['direction_data_sha256'])
                saved[role,int(tag[1:])]=dict(force=force,direction=direction,measurement=data,
                                             response=response,selected=report['selected'][role])
    archive.unlink()
    with tempfile.TemporaryDirectory(dir=tmp) as folder:
        m9setup,_=center.frame(a,read(request['old_grid_plan']),Path(folder))
    # The reconstruction uses the saved native matrices and both complete allowed frames.
    # Stop before the native builder if the chart identifier would select a new matrix.
    def native_key(identity,role,model,keep_sha,added):
        return branch.nested.signature(dict(run=identity,role=role,h_mm=model.h,
            original=radial.digest(model._reference),keep=keep_sha,add=radial.digest(added)))
    first=native_key(original['physical_contract'],'native_M11_plus24',m9setup[0],
                     original['native_source']['retained_indices_sha256'],np.arange(19*65*3,23*65*3))
    require((a.out/'reference_matrices'/first/'index.json').is_file(),'Missing original M11 natural matrix')
    m11setup,_,_,_=prior.prior.space.build(a,original['physical_contract'],m9setup)
    del m9setup
    second=native_key(run_identity,'native_M13_plus24',m11setup[0],report['native']['retained_indices_sha256'],
                      np.arange(23*65*3,27*65*3))
    require((a.out/'reference_matrices'/second/'index.json').is_file(),'Missing original M13 natural matrix')
    setup,keep,add,frame=prior.new.build(a,run_identity,m11setup)
    old,_,_,oldL,oldD,_,_=m11setup
    model,_,_,L,D,_,_=setup
    require(radial.digest(old._reference)==coords['natural_sha256'] and
            radial.digest(oldD)==original['native_source']['fixed_basis_sha256'] and
            radial.digest(oldL)==original['native_source']['lift_sha256'] and
            radial.digest(model._reference)==formal['coordinate_contract']['natural_sha256'] and
            radial.digest(D)==report['native']['fixed_basis_sha256'] and radial.digest(L)==report['native']['lift_sha256']
            and len(add)==780 and D.shape==(5304,5296),'Different physical reference or allowed section')
    prior.fold.wall(old,pair['h_mm'])
    prior.fold.wall(model,pair['h_mm'])
    return request,original,pair,saved,m11setup,setup,keep,add,frame


def from_archive(z,a,tmp,folder,key,spec,point,setup,m11setup,native_id,keep,saved,archive):
    order=int(key[1:])
    ptr_path=extract(z,tmp/folder,spec['progress'],spec['progress_sha256'])
    ptr=json.loads(ptr_path.read_bytes())
    source_dir=Path(spec['progress']).parent
    name=source_dir/ptr['checkpoint_file']
    path=extract(z,tmp/folder,name,point['state'])
    index_name=source_dir/'states/blocks/full_section/index.json'
    index=extract(z,tmp/folder,index_name,spec['index_sha256'])
    head=json.loads(index.read_bytes())
    expected=328 if order==3 else 556
    require(head['completed']==head['total']==expected and ptr['source_block_coverage']['full_section']['index_sha256']==radial.sha(index)
            and ptr['source_block_coverage']['full_section']['contract_sha256']==head['contract_sha256']
            and ptr['checkpoint_sha256']==point['state'] and ptr['x_sha256']==point['x'], 'Different saved fixed section')
    for group in head['members'].values():
        for part in group:
            require(part['file']==part['sha256']+'.npz','Different original source shard')
            extract(z,tmp/folder,index_name.parent/part['file'],part['sha256'])
    old,_,_,L0,D0,_,rules=m11setup
    model,off,A,_,D,_,_=setup
    x,m,e=center.cp.load_state(path,point['state'],prior.fold.SCHEMA,a.plan_sha)
    prior.fold.trusted_parent(m)
    require(m['profile_contract']==native_id and m['axes']==rules[order].meta and m['source_sha256']==a.source_kernels
            and m['angle_deg']==90 and m['M']==11 and m['K']==65 and m['h_mm']==.00218 and m['mode']=='section'
            and m['order']==order and m['status']=='solved' and m['C_mm']==point['C_mm']
            and m['parent']==ptr['parent'] and m['x_sha256']==point['x']==radial.digest(x)
            and m['fixed_section_D_sha256']==radial.digest(D0) and m['one_mm_radial_lift_sha256']==radial.digest(L0[:,0]),
            'Changed M11 material state, control, or source')
    witness=branch.inputs.physical_witness(old,x,dict(m=m,e=e),old._reference@center.cp.reference_probes(old.size))
    y,embedding=prior.new.natural.angular.embed(old,model,x,90.)
    require(np.array_equal(y[keep],x) and np.max(abs(off+A@y-[point['C_mm'],0.]))<1e-8
            and np.max(abs(model.gauge@y))<1e-8,'Different physical displacement in M13')
    entry=dict(x=y,m=m,sha=point['state'],member=str(archive['run_id'])+'/'+archive['archive_name']+'/'+name.as_posix(),
               index=index,witness=witness,embedding=embedding,role=folder,known=None)
    if saved is not None:
        sample=saved['measurement']
        with np.load(saved['force'],allow_pickle=False) as f:
            g=f['physical_g']; fixed=f['fixed_g']
            require(g.shape==(5304,) and fixed.shape==(5296,) and np.array_equal(f['x'],y) and
                    radial.digest(g[keep])==sample['source']['old_force'] and
                    np.max(abs(fixed-D.T@g))<1e-10,'Changed registered whole physical gradient or control projection')
        with np.load(saved['direction'],allow_pickle=False) as f:
            trial,action,relaxed=f['raw'],f['source_HVP'],f['relaxed']
            require(trial.shape==action.shape==relaxed.shape==(5304,) and
                    radial.digest(relaxed)==saved['response']['relaxed_direction_sha256'] and
                    radial.digest(trial)==saved['selected']['chosen_direction_sha256'],
                    'Different measured source tangent direction')
        entry['known']=dict(g=g,trial=trial,action=action,relaxed=relaxed,response=saved['response'],
                            force_sha256=sample['force_array_sha256'])
    return entry


def original_fields(a,p,tmp,request,proof,pair,saved,setup,m11setup,keep):
    found={}
    for role in ('well','saddle'):
        archive=request['roles'][role]
        zip_path=tmp/(role+'-M11.zip')
        prior.prior.receiver.archive_source.archive_download(archive,zip_path)
        with ZipFile(zip_path) as z:
            require(len(z.namelist())==len(set(z.namelist())),'Repeated physical source member')
            for key in ('G3','G5'):
                order=int(key[1:])
                found[role,order]=from_archive(z,a,tmp,role,key,archive['members'][key],pair['by_rule'][key][role],
                    setup,m11setup,proof['physical_contract'],keep,saved[role,order],archive)
                if role=='well':
                    item=proof['shared_middle']['by_rule'][key]
                    (ptr,)=[r for r in proof['latest_states'] if r['state']==item['state']]
                    idx=Path(item['state']).parent/'blocks/full_section/index.json'
                    (cursor,)=[r for r in proof['section_cursors'] if r['member']==idx.as_posix()]
                    spec=dict(progress=ptr['member'],progress_sha256=ptr['sha256'],index_sha256=cursor['sha256'])
                    point=dict(state=item['state_sha256'],x=item['x_sha256'],C_mm=proof['shared_middle']['C_mm'])
                    found['middle',order]=from_archive(z,a,tmp,'middle',key,spec,point,setup,m11setup,
                                                       proof['physical_contract'],keep,None,archive)
        zip_path.unlink()
    for role in ('middle','well','saddle'):
        lower,higher=found[role,3],found[role,5]
        require(higher['m']['parent']['state_sha256']==lower['sha'] and np.array_equal(lower['x'],higher['x']),
                'The two source rules were not evaluated at the same M11 field')
    return found
