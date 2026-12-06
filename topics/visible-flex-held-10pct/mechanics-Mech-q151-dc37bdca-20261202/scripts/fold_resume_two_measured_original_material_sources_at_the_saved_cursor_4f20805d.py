"""Continue the original K81/M13 critical wall or the independent 90-degree M15 pair at its saved material source."""
from copy import copy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import fold_a30_K81_M13_local_fold_from_its_two_measured_M11_source_fields_4f20805d as fold
import fold_a90_M15_actual_connected_pair_from_measured_material_work_4f20805d as pair
import fold_a90_M13_original_endpoint_and_middle_sources_4f20805d as stored
import read_K81_and_affine60_actual_M11_fold_source_sections_4f20805d as reader

branch, radial, require = fold.branch, fold.radial, fold.require


def signed(item):
    return reader.signed.read_registered(item)


def source_registration(source, spec):
    marker = spec.get('producer', spec.get('source', spec))
    return all(marker.get(k) == source[k] for k in ('run_id','job_id','archive_id','archive_sha256'))


def read_sections(report, p):
    paths = {}
    for key, owner in report[p['records_key']].items():
        if p.get('role')=='saddle' and key.startswith('minimum-'):
            continue
        path, checksum = p['sections'][key]
        require(path.endswith('/'+owner['member']) and checksum==owner['sha256'], 'Different actual section receipt')
        data=signed([path,checksum])
        if p['case']=='K81_M13':
            before=key+'/'
            state=data.get('state')
            if state:
                paths[before+'progress.json']=state['progress_sha256']
                paths[state['member']]=state['checkpoint_sha256']
            for kind in ('full_section','directional_derivatives'):
                if kind in data:
                    entry=data[kind]
                    require(entry['member']==before+'states/blocks/'+kind+'/index.json',
                            'Different original material index path')
                    paths[entry['member']]=entry['sha256']
        else:
            for name,state in data.get('latest_states',{}).items():
                paths[name]=state['progress_sha256']
                paths[state['member']]=state['checkpoint_sha256']
            for name,entry in data.get('source_cursors',{}).items():
                require(name==entry['member'], 'Different original source ownership')
                paths[name]=entry['sha256']
    return paths


def installation(a, p, source, physical, proof, folder):
    original_request=source['producer_request'][1]
    original_entry=source['producer_entry'][1]
    if p['case']=='K81_M13':
        contract=branch.nested.signature([original_request,original_entry,physical['old_centers']])
    else:
        contract=branch.nested.signature([original_request,original_entry,physical['M15_work_request'],
                                          physical['measured_work_archive']['archive_sha256']])
    require(contract==proof['identity']['contract'] and source_registration(source,proof),'Different original physical work')
    members=read_sections(proof,p)
    actual=p['progress']
    require(actual['index'] in members and actual['progress'] in members and
            members[actual['index']]==actual['index_sha256'] and members[actual['progress']]==actual['progress_sha256'],
            'Missing registered interrupted material source')
    archive=folder/'physical.zip'
    reader.archive.archive_download(source,archive)
    with ZipFile(archive) as z:
        names=z.namelist();require(len(names)==len(set(names)),'Duplicate material member')
        identity=json.loads(z.read('identity.json'))
        require(identity==dict(contract=contract,request_sha256=original_request),'Different original numerical identity')
        def read(member,expected):
            return json.loads(stored.extract(z,folder/'checked',Path(member),expected).read_bytes())
        report=read(p['numerical_report'],proof['report_sha256'])
        require(report['contract']==contract,'Different original continuation report')
        current=read(actual['progress'],members[actual['progress']])
        block=read(actual['index'],members[actual['index']])
        require(current['checkpoint_sha256']==actual['state'] and current['x_sha256']==actual['x']
                and current['profile_contract']==contract and current['parent']==actual['parent']
                and block['contract_sha256']==actual['source_contract'] and block['completed']==actual['completed']
                and block['total']==actual['total'] and block['phase']==actual['phase'],
                'Different current field, parent or source coverage')
        installed={}
        for name,checksum in members.items():
            if not name.endswith('/index.json'):
                stored.extract(z,a.out,Path(name),checksum)
                installed[name]=checksum
                continue
            index=json.loads(stored.extract(z,a.out,Path(name),checksum).read_bytes())
            installed[name]=checksum
            base=Path(name).parent
            for series in index['members'].values():
                stop=0
                for part in series:
                    require(part['file']==part['sha256']+'.npz' and part['start']==stop<=part['stop'],
                            'Different continuation source member')
                    stop=part['stop']
                    sub=base/part['file']
                    if str(sub) not in installed:
                        stored.extract(z,a.out,sub,part['sha256'])
                        installed[str(sub)]=part['sha256']
        if p['case']=='K81_M13':
            native=signed(p['native'])
            require(native['complete'] and native['matrix']['dimension']==6600 and
                    native['coordinates']=='reference_matrices/'+contract+'/K81_M13_physical_coordinates.json',
                    'Different K81/M13 original natural material frame')
            stored.restore_native(z,a.out,native['matrix'])
            coord=Path(native['coordinates'])
            stored.extract(z,a.out,coord,native['coordinate_index_sha256'])
            stored.extract(z,a.out,coord.with_suffix('.npz'),native['coordinate_npz_sha256'])
        audit=dict(source=source,physical_contract=contract,starting_source=actual,
                   original_report=p['measured_report'],restored_material_members=len(installed),
                   restored_members_sha256=branch.nested.signature(installed))
        radial.save(a.out/'actual_original_material_continuation.json',audit)
    archive.unlink()
    return contract


def run(a,p,tmp):
    require(p['case'] in ('K81_M13','M15') and
            all(radial.sha(a.base/k)==v for k,v in p['operators'].items()), 'Different physical source operators')
    source=signed(p['physical_registration'])
    physical=signed(source['producer_request'])
    proof=signed(p['measured_report'])
    original=fold if p['case']=='K81_M13' else pair
    require(source['producer_entry'][0]=='scripts/'+Path(original.__file__).name
            and radial.sha(Path(original.__file__))==source['producer_entry'][1],
            'Different registered original numerical entry')
    if a.resume:
        require(p['contract']==proof['identity']['contract'],'Different saved numerical identity')
        branch.bound(branch.restore,__file__=__file__)(a,p['contract'],tmp)
    else:
        with TemporaryDirectory(dir=tmp) as folder:
            contract=installation(a,p,source,physical,proof,Path(folder))
            require(contract==p['contract'],'Changed original material identity')
    child=copy(a)
    child.request_sha=source['producer_request'][1]
    child.resume=None
    if p['case']=='M15':
        role=p['role']
        previous=p['common_negative']
        require(role in ('minimum','saddle') and proof['interior'][-1]['G5_state']==previous
                and proof['interior'][-1]['force_sign']==-1,'Different common negative M15 section')
        # Both roles take exactly the same archived negative section and projected M15 branch.
        execute=fold.space.adapt(original.run,[
            ("        for role in names:","        for role in (chosen_role,):"),
            ("        names={'minimum':'well','saddle':'saddle'}",
             "        require(mid['sha']==expected_middle,'Different restored M15 common negative section')\n"
             "        names={'minimum':'well','saddle':'saddle'}"),
        ],chosen_role=role,expected_middle=previous)
        return execute(child,physical,tmp)
    return original.run(child,physical,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
