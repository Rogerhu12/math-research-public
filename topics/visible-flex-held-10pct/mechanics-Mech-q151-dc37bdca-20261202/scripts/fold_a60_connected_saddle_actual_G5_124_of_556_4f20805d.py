"""Resume the connected 60-degree affine saddle from its accepted fourth section and fifth-section G5 block 124."""
import json
import shutil
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

import fold_a60_same_wall_connected_amplitude_roots_4f20805d as original
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archives

branch, radial, require = original.branch, original.radial, original.require
ENTRY = Path(__file__)
REGISTRATION = ['parameters/fold_a60_connected_saddle_actual_G5_124_of_556_4f20805d.json', '311292c48c9f068d4462f93eeecd73ebcecda531dad38eff7bbf2e4b525e3e7d']


def recover(a, contract, tmp):
    if a.resume:
        return branch.bound(branch.restore,__file__=str(ENTRY))(a,contract,tmp)
    reg = original.inputs.checked(a,REGISTRATION)
    summary = original.inputs.checked(a,reg['readback'])
    require(reg['producer_request'][1] == a.request_sha and reg['producer_entry'][1] == radial.sha(Path(original.__file__)) and
            reg['archive_reader'][1] == radial.sha(Path(archives.__file__)) and
            summary['archive_sha256'] == reg['archive_sha256'] and summary['original_source_contract'] == contract and
            summary['status'] == 'tracing' and summary['degree'] == 60 and
            summary['endpoint'] is None and summary['paired_barrier'] is None and
            summary['physical_dimension'] == 3745 and summary['fixed_section_dimension'] == 3736 and
            summary['original_affine_chord'] == 0.16821778205495375 and
            radial.sha(a.base/reg['archive_probe'][0]) == reg['archive_probe'][1],
            'Different 60-degree material branch or physical source')
    root = 'points/section-005/G5/'
    cursors = summary['source_cursors']
    unfinished = cursors[root+'progress.json']
    partial = cursors[root+'states/blocks/full_section/index.json']
    require(unfinished['status'] == 'assembling_source_section' and
            (partial['completed'],partial['total']) == (124,556) and
            len(summary['steps']) == 4 and all(s['accepted'] for s in summary['steps']) and
            cursors['points/section-005/G3/states/blocks/full_section/index.json']['completed'] == 328 and
            cursors['points/section-005/G3/progress.json']['x_sha256'] == unfinished['x_sha256'] and
            summary['measured_force_bracket_mm'][0] < unfinished['C_mm'] < summary['measured_force_bracket_mm'][1],
            'Different measured branch progress')
    path = Path(tmp)/'original_saddle.zip'
    archives.archive_download(reg,path)
    with ZipFile(path) as z:
        members = z.namelist()
        require(len(set(members)) == len(members),'Duplicate numerical member')
        connected = z.read('connected_root.json')
        require(archives.digest(connected) == summary['source_root_sha256'] and
                len(connected) == summary['source_root_bytes'] and json.loads(connected)['contract'] == contract and json.loads(connected)['role'] == 'saddle' and
                json.loads(z.read('identity.json'))['contract'] == contract,'Different archived saddle')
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
    radial.save(a.out/'original_60_degree_saddle_recovery.json',dict(
        role='saddle',source=reg['archive_sha256'],source_entries=count,
        G5_completed=partial['completed'],G5_total=partial['total'],actual_state=unfinished))


def run(a,plan,tmp):
    registered = SimpleNamespace(**dict(vars(branch),restore=recover))
    # Keep the original execution filename in the finite-section identity; the new entry owns future resumes.
    return branch.bound(original.run,branch=registered)(a,plan,tmp)


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
