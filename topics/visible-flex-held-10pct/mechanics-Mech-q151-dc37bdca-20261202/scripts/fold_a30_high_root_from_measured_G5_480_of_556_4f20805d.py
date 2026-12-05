"""Resume the connected 30-degree minimum at its own third section and 480th G5 source block."""
import json
import shutil
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import fold_a30_high_amplitude_connected_root_from_measured_slopes_4f20805d as original
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archives

branch, radial, require = original.branch, original.inputs.radial, original.require
ENTRY = Path(__file__)
REGISTRATION = ['parameters/fold_a30_high_root_from_measured_G5_480_of_556_4f20805d.json', '24c2a02e36276c5a67c3a003f88d973557d3d6546ce950d7200ecf7a4d4b1fb9']


def recover(a, contract, tmp):
    if a.resume:
        return branch.bound(branch.restore,__file__=str(ENTRY))(a,contract,tmp)
    reg = original.inputs.checked(a,REGISTRATION)
    summary = original.inputs.checked(a,reg['readback'])
    require(reg['physical_request'][1] == a.request_sha and reg['producer_entry'][1] == radial.sha(Path(original.__file__)) and
            reg['archive_reader'][1] == radial.sha(Path(archives.__file__)) and
            summary['archive_sha256'] == reg['archive_sha256'] and summary['control_contract'] == contract and
            summary['source_status'] == 'tracing_from_common_middle' and summary['role'] == 'minimum' and
            summary['qualified_root'] is None and summary['stop']['incomplete.json']['record']['status'] == 'time_budget',
            'Different 30-degree material branch or physical source')
    root = 'points/section-003/G5/'
    cursors = summary['original_cursors']
    unfinished = cursors[root+'progress.json']
    partial = cursors[root+'states/blocks/full_section/index.json']
    require(unfinished['status'] == 'assembling_source_section' and
            (partial['completed'],partial['total']) == (480,556) and
            len(summary['measured_steps']) == 2 and all(s['accepted'] for s in summary['measured_steps']),
            'Different measured branch progress')
    path = Path(tmp)/'original_high_root.zip'
    archives.archive_download(reg,path)
    with ZipFile(path) as z:
        members = z.namelist()
        require(len(set(members)) == len(members),'Duplicate numerical member')
        connected = z.read('connected_root.json')
        require(archives.digest(connected) == summary['result_member_sha256'] and
                len(connected) == summary['result_member_bytes'] and json.loads(connected)['contract'] == contract and
                json.loads(z.read('identity.json'))['contract'] == contract,'Different archived minimum')
        for name,item in cursors.items():
            require(archives.digest(z.read(name)) == item['sha256'],'Changed source cursor '+name)
        count = 0
        for name in members:
            if not name.startswith('points/section-') or name.endswith('/'):
                continue
            rel = Path(name)
            require(not rel.is_absolute() and '..' not in rel.parts,'Invalid measured section member')
            out = a.out/rel
            out.parent.mkdir(exist_ok=True,parents=True)
            with z.open(name) as source, out.open('wb') as target:
                shutil.copyfileobj(source,target,4*1024*1024)
            if out.suffix == '.npz' and len(out.stem) == 64:
                require(radial.sha(out) == out.stem,'Different numerical source array '+name)
            count += 1
    path.unlink()
    for name,item in cursors.items():
        if name.endswith('/progress.json'):
            source = a.out/name
            meta = json.loads(source.read_bytes())
            require(meta['profile_contract']==contract and meta['checkpoint_sha256']==item['checkpoint_sha256'] and
                    radial.sha(source.parent/meta['checkpoint_file'])==item['checkpoint_sha256'] and
                    meta['x_sha256']==item['x_sha256'],'Different material field or numerical cursor')
    radial.save(a.out/'original_30_degree_high_branch_recovery.json',dict(
        role='minimum',source=reg['archive_sha256'],source_entries=count,
        G5_completed=partial['completed'],G5_total=partial['total'],actual_state=unfinished))


def run(a,plan,tmp):
    registered = SimpleNamespace(**dict(vars(branch),restore=recover))
    # Keep the original execution filename in the finite-section identity; the new entry owns future resumes.
    return branch.bound(original.run,branch=registered)(a,plan,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
