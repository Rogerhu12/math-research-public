"""Continue the thinner M13 saddle from its original G5 blocks and accepted same-wall well."""
from copy import copy
import inspect
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import fold_a90_M13_second_thickness_from_two_measured_roots_4f20805d as owner
import read_a90_M13_second_positive_wall_and_original_endpoint_sections_4f20805d as reader


archive, branch, radial, require = reader.archive, owner.branch, owner.radial, owner.require
MIDDLE = 'same_middle_M13_thinner'
FIRST = 'saddle-M13-thinner-01'


def retained(a,p,proof,physical,registration,folder,install):
    """Check the untouched measured wall and install only its negative middle and saddle source."""
    path = folder/'measured_second_wall.zip'
    archive.archive_download(registration,path)
    try:
        with ZipFile(path) as z:
            require(len(set(z.namelist())) == len(z.namelist()), 'Duplicated source or checkpoint member')
            name = 'M13_two_thicknesses_connected_barrier.json'
            raw = z.read(name)
            require(reader.hashlib.sha256(raw).hexdigest() == proof['registration_sha256'],
                    'Different numerical second-wall report')
            report = json.loads(raw)
            contract = branch.nested.signature([registration['producer_request'][1],
                registration['producer_entry'][1],physical['measured_M13_pair']])
            require(json.loads(z.read('identity.json')) == proof['identity'] ==
                    dict(contract=contract,request_sha256=registration['producer_request'][1]) and
                    report['source']['study'] == contract and report['old_pair'] == physical['measured_M13_pair'] and
                    report['target'] == proof['target'] and report['target']['target_h_mm'] == .0021146 and
                    report['target']['original_h_mm'] == .00218 and proof['two_wall_comparison'] is None and
                    report['measured_thickness_pair'] is None and proof['incomplete']['status'] == 'time_budget',
                    'Different thickness, geometry or original material reference')
            well = report['branches']['minimum']['accepted_root']
            root = proof['branches']['minimum']['root']
            middle = proof['interior'][-1]
            require(well['source_state'] == root['G5_state'] == p['well'] and root['C_mm'] == well['measurement']['C_mm']
                    and well['radial_sign'] == 1 and well['fixed_section'] == 5296 and
                    well['from_same_M13_middle'] == middle['G5_state'] == p['middle'] and
                    report['middle']['G5_state'] == p['middle'] and middle['force_sign'] == -1 and
                    all(well['measurement']['by_rule'][tag]['state_sha256'] == root['by_rule'][tag]['state_sha256'] and
                        root['by_rule'][tag]['fixed_section_positive'] and root['by_rule'][tag]['k_N_per_mm']>0 and
                        all(well['measurement']['by_rule'][tag]['source_observables'][key] == value
                            for key,value in root['by_rule'][tag]['source_observables'].items()) for tag in ('G3','G5')),
                    'Different accepted well, fixed spectrum, source energies or common negative middle')
            copied = {}
            def get(member,signature):
                if member not in copied:
                    if install:
                        owner.parent.prior.extract(z,a.out,Path(member),signature)
                    else:
                        require(member in z.namelist(), 'Missing original input member')
                    copied[member] = signature
                require(copied[member] == signature,'Conflicting numerical source member')
            for node in (MIDDLE,FIRST):
                spec = p['node_records'][node]
                require(spec[0].endswith('/'+proof['source_records'][node]['member']) and
                        spec[1] == proof['source_records'][node]['sha256'],'Wrong retained section')
                record = reader.former.read_registered(spec)
                for tag,total in (('G3',328),('G5',556)):
                    directory = 'points/'+node+'/'+tag+'/'
                    rel = directory+'states/blocks/full_section/index.json'
                    ix = record['source_cursors'][rel]
                    get(rel,ix['sha256'])
                    idx = json.loads(z.read(rel))
                    done = 537 if (node,tag) == (FIRST,'G5') else total
                    require(idx['completed'] == ix['completed'] == done and idx['total'] == ix['total'] == total and
                            idx['phase'] == 'full_section' and idx['contract_sha256'] == ix['contract'],
                            'Different material blocks or section identity')
                    for parts in idx['members'].values():
                        stop = 0
                        for part in parts:
                            require(part['start'] == stop <= part['stop'] and part['file'] == part['sha256']+'.npz',
                                    'Different source shard')
                            get(str(Path(rel).parent/part['file']),part['sha256'])
                            stop = part['stop']
                    name = directory+'progress.json'
                    state = record['latest_states'][name]
                    get(name,state['progress_sha256'])
                    m = json.loads(z.read(name))
                    require(m['parent'] == state['parent'] and m['profile_contract'] == contract and
                            m['x_sha256'] == state['x_sha256'] and m['checkpoint_sha256'] == state['checkpoint_sha256']
                            and directory+m['checkpoint_file'] == state['member'] and
                            (m['h_mm'],m['K'],m['M'],m['order'],m['angle_deg']) == (.0021146,65,13,int(tag[1]),90),
                            'Different signed second-wall state')
                    if node == FIRST:
                        expected = p['middle'] if tag == 'G3' else p['saddle_first_G3']
                        require(m['parent']['state_sha256'] == expected and state['x_sha256'] == p['saddle_first_x'] and
                                (tag != 'G5' or state['checkpoint_sha256'] == p['saddle_first_G5']),
                                'Different G3/G5 saddle seed or chronological predecessor')
                    get(state['member'],state['checkpoint_sha256'])
            return contract,well,dict(original_archive=registration['archive_sha256'],contract=contract,
                earlier_wall_report=proof['registration_sha256'],current_target_h_mm=.0021146,
                earlier_root=well['source_state'],earlier_middle=p['middle'],copied_source_members=len(copied),
                copied_signatures=branch.nested.signature(copied),first_saddle_G5_before=537,
                first_saddle_G5_total=556)
    finally:
        path.unlink(missing_ok=True)


def run(a,p,tmp):
    read=reader.former.read_registered
    registration=read(p['readback_request'])['a90']
    physical=read(registration['producer_request'])
    proof=read(p['measured_wall'])
    require(radial.sha(Path(owner.__file__)) == registration['producer_entry'][1] and
            registration['archive_sha256'] == proof['producer']['archive_sha256'] and
            registration['archive_id'] == proof['producer']['archive_id'] and
            proof['original_pair'] == physical['measured_M13_pair'] and proof['fixed_C_S']==5296,
            'Changed second-wall producer or source receipt')
    with TemporaryDirectory(dir=tmp) as folder:
        contract,well,audit=retained(a,p,proof,physical,registration,Path(folder),not a.resume)
    if a.resume:
        branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'resumed_thinner_saddle_source.json',audit)
    body=inspect.getsource(owner.run)
    changes=[
        ("    branch.bound(branch.restore,__file__=__file__)(a,identity,tmp)",
         "    require(identity==original_contract,'The restored second-wall material contract changed')"),
        ("        roots={}\n        for role in ('minimum','saddle'):",
         "        require(mid['sha']==actual_middle and report['middle']['G5_state']==actual_middle, "
         "'Different thinner negative middle')\n"
         "        report['previously_accepted_minimum']=accepted_minimum\n"
         "        roots={'minimum':accepted_minimum}\n"
         "        for role in ('saddle',):")]
    for before,after in changes:
        require(body.count(before)==1,'Changed original two-wall continuation')
        body=body.replace(before,after)
    env=dict(owner.run.__globals__,accepted_minimum=well,actual_middle=p['middle'],original_contract=contract)
    exec(compile(body,owner.__file__+'::restored_saddle', 'exec'),env)
    args=copy(a)
    args.request_sha=registration['producer_request'][1]
    return env['run'](args,physical,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
