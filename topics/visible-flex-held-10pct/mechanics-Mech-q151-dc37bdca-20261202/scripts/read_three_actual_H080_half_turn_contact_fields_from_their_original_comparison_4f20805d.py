"""Read the three held-field comparisons already computed on the 180-degree control map."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as archive

BASE = Path(__file__).resolve().parents[1]


def signed(binding, commit):
    name, checksum = binding
    path = BASE / name
    raw = path.read_bytes() if path.is_file() else b''
    if sha256(raw).hexdigest() != checksum:
        raw = subprocess.check_output(['git', '-C', str(BASE), 'show', commit + ':./' + name])
    archive.require(sha256(raw).hexdigest() == checksum, 'Different source ' + name)
    return raw


def run(a, p):
    producer = p['producer_job']
    args = producer['args']
    archive.require(producer['name'] == p['case'] and producer['script'] == Path(p['producer_entry'][0]).name
                    and [args[args.index('--audit')+1], args[args.index('--audit-sha256')+1]] == p['source_plan'],
                    'Different original comparison')
    signed(p['producer_entry'], p['source_commit'])
    signed(p['downloader'], p['source_commit'])
    plan = json.loads(signed(p['source_plan'], p['source_commit']))
    source = plan['fixture']['formal']
    formal = json.loads(signed([source['path'], source['sha256']], source['commit']))
    a.out.mkdir(exist_ok=True, parents=True)
    a.grid_dir.mkdir(exist_ok=True, parents=True)
    sources = {}
    with TemporaryDirectory(dir=a.grid_dir) as tmp:
        pack = Path(tmp)/'original.zip'
        archive.archive_download(p, pack)
        with ZipFile(pack) as z:
            archive.require(len(set(z.namelist())) == len(z.namelist()), 'Ambiguous archived member')
            for name in ('held_half_turn_registered_sources.json', 'actual_half_turn_contact_replay.json'):
                raw = z.read(name)
                (a.out / name).write_bytes(raw)
                sources[name] = dict(bytes=len(raw), sha256=sha256(raw).hexdigest())
    centers = json.loads((a.out/'held_half_turn_registered_sources.json').read_bytes())
    measured = json.loads((a.out/'actual_half_turn_contact_replay.json').read_bytes())
    owners = {r['case_name']:r['source'] for r in plan['control_owners']}
    archive.require(centers['centers'] == plan['centers'] and centers['new_history_nodes'] == 0
                    and len(owners) == len(centers['owners']) == 16
                    and all(centers['owners'][key]['source'] == value for key,value in owners.items()),
                    'Different held-center and chart inventory')
    indices = plan['fixture']['measured_indices']
    archive.require(measured['source'] == plan['fixture'] and len(formal['accepted']) == 19 and
                    [f['index'] for f in measured['fields']] == indices == [14,16,18] and
                    all(measured[k] == 0 for k in ('new_equilibria','new_history_nodes','new_material_integrations')),
                    'Different measured fields')
    for f in measured['fields']:
        i = f['index']
        original = formal['accepted'][i]
        archive.require(f['original_theta_deg'] == original['theta_deg'] and
                        f['half_turn_theta_deg'] == original['theta_deg']+180 and
                        f['source_endpoint'] == original['endpoint'] and
                        f['source_parent'] == original['source_predecessor'] == formal['accepted'][i-1]['endpoint']
                        and f['x'] == original['x'] and f['original_d'] == original['d']
                        and f['original_material_gradient'] == original['stored']['shell_gradient_raw']
                        and f['original_stationary'] and isinstance(f['mapped_stationary'],bool)
                        and isinstance(f['active_symmetric_difference'],int)
                        and len(f['first_mismatches']) == min(f['active_symmetric_difference'],8),
                        'Different original orientation or stored field comparison')
    archive.save(a.out/'original_half_turn_comparison_receipt.json',
                 dict(source={k:p[k] for k in ('run_id','source_commit','job_id','archive_id','archive_bytes','archive_sha256')},
                      original_outputs=sources, fixture=plan['fixture']['formal'],
                      measured_indices=indices, new_history_nodes=0, new_equilibria=0, new_source_integrations=0))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--registration',type=Path,required=True)
    parser.add_argument('--sha256',required=True)
    parser.add_argument('--grid-dir',type=Path,required=True)
    parser.add_argument('--out',type=Path,required=True)
    a = parser.parse_args()
    run(a,json.loads(archive.original(a.registration,a.sha256)))
