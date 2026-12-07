"""Continue the third 30-degree M13 saddle section at h=0.00365 mm."""
from copy import copy
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import fold_a30_K81_M13_connected_role_from_its_measured_negative_section_and_archived_material_sources_4f20805d as previous

physical, restored = previous.physical, previous.restored
branch, radial, require = physical.branch, physical.radial, physical.require
CURRENT = 'points/saddle-M13-03/G3'


def restore_fields(a, p, proof, spec, original, tmp):
    incoming = proof['latest_saddle_progress']['G3']
    complete = proof['corrected_sections']
    require(len(complete) == 2 and all(s['accepted'] for s in complete) and
            complete[0]['parent'] == proof['common_negative'] and complete[0]['state'] == complete[1]['parent'] and
            complete[0]['force_interval_N'][1] < 0 < complete[1]['force_interval_N'][0] and
            incoming['field']['parent']['state_sha256'] == complete[0]['state'] and
            incoming['progress'] == CURRENT+'/progress.json' and
            (incoming['full_section']['completed'], incoming['full_section']['total']) == (39,328) and
            proof['latest_saddle_progress']['G5']['field']['checkpoint_sha256'] == complete[1]['state'],
            'Different measured sign interval or interrupted saddle section')
    disk = tmp/'source305.zip'
    restored.reader.archive.archive_download(proof['archive'],disk)
    with ZipFile(disk) as z:
        require(len(z.namelist()) == len(set(z.namelist())), 'Duplicate member in the physical saddle archive')
        def read(name):
            return json.loads(z.read(name))
        for name,info in proof['original_documents'].items():
            data = z.read(name)
            require(len(data) == info['bytes'] and sha256(data).hexdigest() == info['sha256'], 'Changed '+name)
        report = read(spec['numerical_report'])
        require(read('identity.json') == dict(contract=proof['contract'],request_sha256=original['producer_request'][1])
                and report['contract'] == proof['contract'] and report['accepted_pair'] is None
                and set(report['branches']) == {'saddle'} and report['branches']['saddle']['accepted_root'] is None,
                'Different original saddle calculation')
        middle = [s for s in report['interior_steps'] if s['status'] == 'measured']
        steps = [s for s in report['branches']['saddle']['steps'] if s['status'] == 'measured']
        require(len(middle) == 1 and middle[0]['G5_state'] == proof['common_negative'] and
                [s['G5_state'] for s in steps] == [c['state'] for c in complete], 'Different solved predecessors')
        expected = {}
        rows = {}
        for step in middle + steps:
            for tag,m in step['measurement']['by_rule'].items():
                base = str(Path(m['state']).parent.parent)
                require(base.startswith('points/') and base.endswith('/'+tag) and tag in ('G3','G5') and
                        m['state'] == base+'/states/'+m['state_sha256']+'.npz', 'Different observed source field')
                expected[base] = (m['state_sha256'], m['x_sha256'], step[tag+'_solver_parent'])
                rows[base] = m
        require(len(expected) == 6 and CURRENT not in expected,'Different number of solved source fields')
        field = incoming['field']
        expected[CURRENT] = (field['checkpoint_sha256'],field['x_sha256'],field['parent'])
        files = {}
        for base,(state,x,parent) in expected.items():
            pfile = base+'/progress.json'
            ifile = base+'/states/blocks/full_section/index.json'
            mdata = z.read(pfile)
            idata = z.read(ifile)
            ms,ix = sha256(mdata).hexdigest(),sha256(idata).hexdigest()
            m,index = json.loads(mdata),json.loads(idata)
            order = int(Path(base).name[1:])
            n = 328 if order == 3 else 556
            require((m['K'],m['M'],m['angle_deg'],m['h_mm'],m['order']) == (81,13,30,.00365,order) and
                    (m['profile_contract'],m['checkpoint_sha256'],m['x_sha256'],m['parent']) ==
                    (proof['contract'],state,x,parent) and m['checkpoint_file'] == 'states/'+state+'.npz' and
                    index['schema'] == 'q151-source-fold-blocks-v1' and index['phase'] == 'full_section' and
                    index['total'] == n, 'Different field or material rule at '+base)
            if base == CURRENT:
                require((ms,ix,index['contract_sha256'],index['completed'],m['status'],m['C_mm']) ==
                        (field['progress_sha256'],incoming['full_section']['sha256'],incoming['full_section']['contract'],
                         39,field['status'],field['C_mm']), 'Different third-section cursor')
            else:
                saved = restored.reader.archive.read_state(z,rows[base],order,m['C_mm'],dict(
                    old_native_columns=5628,added_columns=972,h_mm=.00365,degree=30,fixed_section_dimension=6592))
                h = saved['source_block_coverage']['full_section']
                require(m['status'] == 'solved' and index['completed'] == n and
                        (h['index_sha256'],h['contract_sha256']) == (ix,index['contract_sha256']),
                        'Incomplete solved source '+base)
            files.update({pfile:ms,ifile:ix,base+'/'+m['checkpoint_file']:state})
            for series in index['members'].values():
                end = 0
                for part in series:
                    require(part['file'] == part['sha256']+'.npz' and Path(part['file']).name == part['file']
                            and part['start'] == end <= part['stop'], 'Different material shard')
                    end = part['stop']
                    files[str(Path(ifile).parent/part['file'])] = part['sha256']
        for name,digest in files.items():
            restored.stored.extract(z,a.out,Path(name),digest)
        radial.save(a.out/'restored_third_M13_saddle_section.json',dict(
            original_archive=proof['archive'],measured=p['measured_source'],contract=proof['contract'],
            accepted_well=proof['accepted_well'],well_G5_state=proof['well_G5_state'],completed_sections=complete,
            current=incoming,restored_members=len(files),members_sha256=branch.nested.signature(files)))
    disk.unlink()


def run(a,p,tmp):
    proof = restored.signed(p['measured_source'])
    require(proof['producer_entry'] == p['previous_entry'] and radial.sha(Path(previous.__file__)) == p['previous_entry'][1]
            and proof['archive'] == p['archive'] and proof['accepted_saddle'] is None and proof['accepted_pair'] is None
            and proof['original_stops']['incomplete.json']['status'] == 'time_budget', 'Different completed source run')
    well = restored.signed(proof['accepted_well'])
    require(well['contract'] == proof['contract'] and well['common_negative'] == proof['common_negative'] and
            well['accepted_minimum']['G5_state'] == proof['well_G5_state'], 'Different accepted well')
    spec = restored.signed(proof['producer_request'])
    original = restored.signed(spec['physical_registration'])
    request = restored.signed(original['producer_request'])
    require(spec['role'] == 'saddle' and spec['contract'] == proof['contract'] and
            original['producer_entry'] == ['scripts/'+Path(physical.__file__).name,radial.sha(Path(physical.__file__))] and
            proof['contract'] == branch.nested.signature([original['producer_request'][1],original['producer_entry'][1],
                request['actual_work_archive']['archive_sha256'],request['native_archive']['archive_sha256']]),
            'Changed physical M13 source contract')
    if a.resume:
        branch.bound(branch.restore,__file__=__file__)(a,proof['contract'],tmp)
    else:
        with TemporaryDirectory(dir=tmp) as stage:
            restore_fields(a,p,proof,spec,original,Path(stage))
    child = copy(a)
    child.request_sha = original['producer_request'][1]
    child.resume = None
    execute = physical.space.adapt(physical.run,[(
        '        for role in work.ROLES:', "        require(mid['sha'] == measured_middle, 'Different negative middle')\n        for role in ('saddle',):")],
        measured_middle=proof['common_negative'])
    return execute(child,request,tmp)


if __name__ == '__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
