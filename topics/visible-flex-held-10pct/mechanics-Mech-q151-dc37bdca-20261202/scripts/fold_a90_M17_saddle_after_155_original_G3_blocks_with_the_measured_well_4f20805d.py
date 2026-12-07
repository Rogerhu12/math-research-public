"""Continue the original M17 saddle from its retained 155-block G3 source."""
from copy import copy, deepcopy
from hashlib import sha256
import json
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import fold_a90_M17_connected_roots_at_the_measured_M15_pair_thickness_4f20805d as physical
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive

branch, radial, require = physical.branch, physical.radial, physical.require
SADDLE = 'points/saddle-M17-01/G3'
REPORT = 'a90_M17_connected_equilibria_and_signed_barrier_at_00218.json'


def restore_source(a, p, prior, tmp):
    spec = prior['archive']
    states, indices = prior['latest_states'], prior['source_cursors']
    expected = {}
    for name, state in states.items():
        expected[name] = state['progress_sha256']
        expected[state['member']] = state['checkpoint_sha256']
    for name, index in indices.items():
        expected[name] = index['sha256']
    parent = prior['interior'][-1]['G5_state']
    well = prior['branches']['minimum']['root']
    first = states[SADDLE+'/progress.json']
    retained = indices[SADDLE+'/states/blocks/full_section/index.json']
    require(prior['contract'] == p['original_contract'] and prior['accepted_pair'] is None
            and prior['original_stops']['incomplete.json']['record']['status'] == 'time_budget'
            and well['G5_state'] == p['minimum_state'] and well['parent'] == parent == p['middle_state']
            and first['checkpoint_sha256'] == p['saddle_state'] and first['x_sha256'] == p['saddle_x']
            and first['parent']['state_sha256'] == parent and first['status'] == 'assembling_source_section'
            and (retained['completed'], retained['total']) == (155,328)
            and retained['sha256'] == p['saddle_index'] and len(states) == len(indices) == 7
            and all(state['status'] == 'solved' for name,state in states.items() if name != SADDLE+'/progress.json'),
            'Different accepted M17 well, negative parent or current saddle source')
    full = tmp/'original_M17.zip'
    archive.archive_download(spec, full)
    try:
        with ZipFile(full) as z:
            names = set(z.namelist())
            require(len(names) == len(z.infolist()) and set(expected) <= names, 'Missing original M17 fields')
            report = z.read(REPORT)
            require(sha256(report).hexdigest() == prior['original_report']['sha256']
                    and len(report) == prior['original_report']['bytes'], 'Different original branch record')
            report = json.loads(report)
            require(json.loads(z.read('identity.json')) == dict(contract=prior['contract'],request_sha256=p['original_request'][1])
                    and report['contract'] == prior['contract']
                    and report['branches']['minimum']['accepted_root']['source_state'] == well['G5_state']
                    and report['shared_middle']['G5_state'] == parent, 'Different original branch identity')
            for name,wanted in indices.items():
                idx = z.read(name)
                require(sha256(idx).hexdigest() == wanted['sha256'], 'Changed retained material index')
                info = json.loads(idx)
                require((info['completed'],info['total'],info['contract_sha256']) ==
                        (wanted['completed'],wanted['total'],wanted['contract']), 'Different retained material block owner')
                for pieces in info['members'].values():
                    for part in pieces:
                        require(part['file'] == part['sha256']+'.npz' and Path(part['file']).name == part['file'],
                                'Unexpected original source shard')
                        expected[str(Path(name).parent/part['file'])] = part['sha256']
            require(set(expected) <= names,'Original indexed material source is missing')
            for name in sorted(names):
                v = Path(name)
                require(not v.is_absolute() and '..' not in v.parts,'Invalid original archive path')
                if name.endswith('/'):
                    continue
                # The same source, progress and reference families used by the original branch restorer.
                if (name not in expected and v.parts[0] != 'reference_matrices' and
                        not (v.parts[0] == 'points' and
                             ('blocks' in v.parts or v.name in ('source_block_receipts.json','physical_stop.json')))):
                    continue
                out = a.out/v
                out.parent.mkdir(parents=True,exist_ok=True)
                sha = sha256()
                with z.open(name) as src, out.open('wb') as dst:
                    while chunk := src.read(4*1024*1024):
                        dst.write(chunk)
                        sha.update(chunk)
                require(name not in expected or sha.hexdigest() == expected[name], 'Changed retained source '+name)
            require((a.out/'reference_matrices'/prior['contract']/'M17_physical_coordinates.json').is_file(),
                    'Original M17 material frame not recovered')
            return report
    finally:
        full.unlink(missing_ok=True)


def run(a,p,tmp):
    read = lambda spec: physical.center.physical.verified(a,spec)
    prior = read(p['measured_source'])
    original = read(p['original_request'])
    require(radial.sha(Path(physical.__file__)) == p['original_entry'][1]
            and prior['producer_request'] == p['original_request']
            and prior['archive'] == p['archive'] and prior['original_M15_pair'] == original['M15_pair']
            and (prior['degree'],prior['K'],prior['M'],prior['h_mm']) == (90,65,17,.00218),
            'Different original 90-degree material study')
    report = restore_source(a,p,prior,tmp)
    # A subsequent registered attempt can carry a newer saddle cursor under the same physical contract.
    if a.resume:
        branch.bound(branch.restore,__file__=__file__)(a,prior['contract'],tmp)
    child = copy(a)
    child.resume = None
    child.request = a.base/p['original_request'][0]
    child.request_sha = p['original_request'][1]
    section, trace, middle = physical.extended.methods()

    def connected(a,setup,source,identity,role,mid,parents,oldpair,history,save):
        require(identity == prior['contract'] and mid['sha'] == p['middle_state'],
                'Different restored negative M17 predecessor')
        if role == 'saddle':
            return trace(a,setup,source,identity,role,mid,parents,oldpair,history,save)
        require(role == 'minimum','Unexpected M17 role')
        old = report['branches']['minimum']
        root = old['accepted_root']
        require(root['from_same_M17_middle'] == mid['sha'] and root['fixed_section'] == 6856
                and old['status'] == 'measured_connected_root' and root['radial_sign'] == 1
                and root['source_state'] == p['minimum_state'], 'Different previously accepted M17 well')
        row = prior['branches']['minimum']['root']['by_rule']['G5']
        x,m,_ = physical.center.cp.load_state(a.out/row['state'],row['state_sha256'],physical.fold.SCHEMA,a.plan_sha)
        physical.fold.trusted_parent(m)
        require(root['state'] == row['state'] and radial.digest(x) == row['x_sha256'] == m['x_sha256']
                and m['profile_contract'] == identity and m['C_mm'] == row['C_mm']
                and m['order'] == 5 and m['M'] == 17 and m['status'] == 'solved', 'Changed accepted M17 G5 well')
        history.update(deepcopy(old))
        save()
        return dict(x=x,m=m,member=row['state'],sha=row['state_sha256'],summary=root['measurement']),old['status']

    radial.save(a.out/'restored_M17_saddle_from_the_first_measured_G3_source.json',dict(
        archive=p['archive'], measured=p['measured_source'], contract=prior['contract'], middle=p['middle_state'],
        minimum=p['minimum_state'], saddle=p['saddle_state'], saddle_x=p['saddle_x'], source_index=p['saddle_index'],
        original_completed=155,original_total=328, registered_resume=a.resume))
    with patch.object(physical.extended,'methods',return_value=(section,connected,middle)):
        physical.run(child,original,tmp)


if __name__ == '__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
