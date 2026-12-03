"""Continue both physical F15 fields on the first missing source angular rule in one job."""
import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

import numpy as np

BASE = Path(__file__).resolve().parents[1]
PLAN = BASE/'parameters/contact_F15_source_angular_4f20805d.json'
PLAN_SHA = 'cf04a64a87a91a3135a8c28b30716fe82713ee06bdeae2b402da4532243c2cef'


def authenticated(a):
    from contact_F15_30deg_fine_4f20805d import check, digest, raw
    check(digest(PLAN) == PLAN_SHA, 'The G5 parent plan differs')
    plan = json.loads(PLAN.read_bytes())
    item = plan['parents'][a.direction]
    receipt = BASE/item['receipt_path']
    check(digest(receipt) == item['receipt_sha256'], 'The official G5 receipt differs')
    run = json.loads(receipt.read_bytes())
    check(run['case'] == item['case'] and run['run_id'] == plan['run'] and run['source_sha'] == plan['commit']
          and run['script_sha256'] == plan['driver_sha256'] and run['solver_step'] == 'success', 'Wrong G5 source job')
    folder = a.grid_dir/'F15-G5-parents'
    folder.mkdir(exist_ok=True)
    archive = folder/(str(item['artifact_id']) + '.zip')
    if not archive.is_file():
        subprocess.run([sys.executable, str(BASE.parent/'scripts'/'resume_a1252693'/'recover_artifacts.py'),
                        '--out', str(folder), str(item['artifact_id'])], check=True)
    check(digest(archive) == item['zip_sha256'], 'The G5 artifact digest differs')
    with ZipFile(archive) as zf:
        def member(name):
            data = zf.read(name)
            entry = run['outputs'][name]
            check(len(data) == entry['bytes'] and hashlib.sha256(data).hexdigest() == entry['sha256'],
                  'G5 member mismatch ' + name)
            return data
        summary = json.loads(member('summary.json'))
        detail = json.loads(member('result.json'))
        data = member(item['endpoint'])
    check(run['outputs']['summary.json']['sha256'] == item['summary_sha256']
          and summary['detailed_result_sha256'] == run['outputs']['result.json']['sha256'] == item['result_sha256'],
          'Prior summary and detail disagree')
    fine = detail['rules']['g5t256']
    check(summary['stage'] == detail['stage'] == 'complete' and fine['stationary_and_proper']
          and fine['full_spectrum']['dimension'] == 621 and fine['full_spectrum']['classification'] == 'resolved_positive'
          and fine['rule_endpoint_npz'] == summary['rules']['g5t256']['endpoint'] == item['endpoint']
          and fine['final']['x_sha256'] == item['x_sha256'], 'Wrong prior solved endpoint')
    with np.load(BytesIO(data), allow_pickle=False) as prior:
        hashes = {k+'.npy': raw(prior[k]) for k in prior.files}
        check(hashes == run['outputs'][item['endpoint']]['npy_raw_payload_sha256'], 'G5 array member identity differs')
        meta = json.loads(prior['metadata'].item())
        z = prior['x'].copy()
        d = prior['d'].copy()
    check(meta['origin'] == detail['original'] and meta['model_contract'] == detail['model_contract']
          and meta['rule'] == 'g5t256' and meta['observed'] == fine['final']
          and raw(z) == meta['x_sha256'] == item['x_sha256'] and raw(d) == meta['d_sha256'],
          'G5 chart or coefficient payload differs')
    angular = detail['changed_field_independent']['angular']
    check(set(angular['raw_original_failed']) == {'equator/exterior_max'}, 'Different prior angular failed items')
    return item, detail, meta, z, d


def frozen_fine_readback(prior):
    old = prior['changed_field_independent']['angular']
    out = {'extrema': {}, 'regional_strains': {}}
    for key, row in old['strict_global'].items():
        if key.endswith('_J'):
            out[key] = row['fine']
        else:
            out['extrema'][key] = {'strain': row['fine']}
    for key, row in old['strict_regional'].items():
        region, scalar = key.rsplit('/', 1)
        out['regional_strains'].setdefault(region, {})[scalar] = row['fine']
    return out


def target_read(sh, cp, z, theta, d, p, detail, same, guard):
    from contact_F15_30deg_fine_4f20805d import failures
    from contact_readback_4f20805d import audit_level, compare, regions
    *_, stats = cp.value(z, theta, d, p.penalty)
    rows = [('loaded', 0, {'fingers': stats['fingers']}, z, d)]
    def read(nt):
        guard()
        _, fields = audit_level(sh, rows, 48, nt, 4, False, 2, 2)
        return fields[0]
    coarse = frozen_fine_readback(detail) if same else read(256)
    fine = read(512)
    measured = failures(dict(coarse=coarse, fine=fine, comparison=compare(coarse, fine),
                            regional_comparison=regions(coarse, fine)))
    strict = measured['strict_global']
    return dict(measured=measured, reused_48x256=bool(same),
                strict_global_2pct=all(t['relative_to_fine'] is not None and t['relative_to_fine'] <= .02
                                        for t in strict.values()),
                equator_exterior_max=measured['strict_regional']['equator/exterior_max'],
                fine_extrema=fine['extrema'])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('cache', 'grid-dir', 'out'):
        parser.add_argument('--'+key, type=Path, required=True)
    parser.add_argument('--kernel-cache-mib', type=float, default=6500.)
    parser.add_argument('--tile-rings', type=int, default=4)
    parser.add_argument('--minutes-per-parent', type=float, default=135.)
    args = parser.parse_args()
    from contact_F15_30deg_fine_4f20805d import save, digest
    args.out.mkdir(parents=True, exist_ok=True)
    result = dict(schema='q151-F15-angular-512-two-physical-parents-v1', plan_sha256=digest(PLAN),
                  driver_sha256=digest(__file__), states={})
    for direction in ('increasing', 'decreasing'):
        out = args.out/direction
        argv = [sys.executable, str(BASE/'scripts/contact_F15_30deg_fine_4f20805d.py'),
                '--cache', str(args.cache), '--grid-dir', str(args.grid_dir), '--out', str(out),
                '--direction', direction, '--authenticated-angular', '--rules', 'g5t512',
                '--source-final-check', 'angular', '--kernel-cache-mib', str(args.kernel_cache_mib),
                '--tile-rings', str(args.tile_rings), '--minutes', str(args.minutes_per_parent)]
        proc = subprocess.run(argv)
        state = result['states'][direction] = dict(exit_code=proc.returncode)
        if (out/'summary.json').is_file():
            summary = json.loads((out/'summary.json').read_bytes())
            state['summary_sha256'] = digest(out/'summary.json')
            for key in ('stage', 'angular_parent', 'physical_equilibrium_attempts', 'rules', 'source_final_same_field',
                        'targeted_angular_readback'):
                if key in summary:
                    state[key] = summary[key]
        save(args.out/'angular_pair_summary.json', result)
    return int(any(v['exit_code'] or v.get('stage') != 'complete' for v in result['states'].values()))


if __name__ == '__main__':
    sys.exit(main())
