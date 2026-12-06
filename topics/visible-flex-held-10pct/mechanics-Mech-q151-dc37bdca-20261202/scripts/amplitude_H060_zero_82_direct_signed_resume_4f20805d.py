"""Continue the actual common-zero iterate82 from its signed archive without inventing a missing run receipt."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch
from zipfile import ZipFile

import amplitude_H060_zero_from_its_saved_joint_iterate_with_mapped_samples_4f20805d as previous
import receive_a45_h00285_connected_saddle_archive_and_pair_4f20805d as transport

original, curve = previous.original, previous.curve
require, digest = previous.require, previous.digest
RECOVERY = None


def document(path, expected, size=None):
    raw = path.read_bytes()
    require(sha256(raw).hexdigest() == expected and (size is None or len(raw) == size),
            'Different registered original document '+str(path))
    return json.loads(raw)


def restore(a, contract, temporary, registration, readback):
    spec = registration['producer']
    resume = '/'.join((str(spec['run_id']), '1', readback['case'],
                       str(spec['archive_id']), spec['archive_sha256']))
    require(a.resume == resume and spec == readback['producer_archive'] and
            registration['producer_job_id'] == readback['source_job_id'] and
            readback['h_mm'] == .6 and readback['fixed_controls'] == dict(C_mm=0, S_mm=0),
            'Different actual archive, specimen or fixed controls')
    state = readback['correction']
    cache = readback['original_correction_cache']
    require(state['field']['iteration'] == cache['metadata']['iteration'] == registration['expected_iteration'] and
            state['field']['x_sha256'] == registration['expected_x'] ==
                cache['metadata']['owner']['physical_state_sha256'] and
            cache['matches_latest_field'] and cache['metadata']['has_BFGS_inverse'] and
            cache['metadata']['owner']['node_contract'] == registration['expected_node'] and
            cache['metadata']['execution']['execution_entry_sha256'] == previous.ORIGINAL and
            cache['metadata']['execution']['execution_parameter_sha256'] == a.plan_sha and
            cache['metadata']['execution']['original_line_search_BFGS_constraints_and_gates_unchanged'] and
            readback['material_identity']['contract'] == contract == registration['expected_curve_contract'] and
            readback['assessed_field'] is None and readback['five_rotated_controls'] is None and
            readback['original_stopping_records']['incomplete.json']['record']['kind'] == 'TimeoutError',
            'Different original numerical state, cache owner or actual stopping cause')
    expected = [readback['material_identity']['source'], state['source'], cache['source'],
                dict(member='fields/i24/corrector_resume_cache.npz', bytes=cache['bytes'],
                     sha256=cache['metadata']['array']['sha256']),
                dict(member=state['field']['member'], sha256=state['field']['npz_sha256'])]
    for record in readback['original_embedded_sources'].values():
        expected.append(record['source'])
        if 'received' in record:
            expected.append(record['received']['source'])
    expected.extend(readback['source_prefixes'])
    if 'original_correction_cache_use' in readback:
        expected.append(readback['original_correction_cache_use']['source'])
    checked, restored = [], {}
    with TemporaryDirectory(dir=temporary) as folder:
        archive = Path(folder)/'original238.zip'
        transport.archive_download(spec, archive)
        with ZipFile(archive) as z:
            require(len(z.namelist()) == len(set(z.namelist())), 'Duplicate original archive member')
            for record in expected:
                data = z.read(record['member'])
                require(sha256(data).hexdigest() == record['sha256'] and
                        ('bytes' not in record or len(data) == record['bytes']),
                        'Different measured original state or source '+record['member'])
                checked.append(dict(member=record['member'], bytes=len(data), sha256=record['sha256']))
                del data
            identity = json.loads(z.read('curve_identity.json'))
            progress = json.loads(z.read('fields/i24/progress.json'))
            require(identity['contract'] == contract and progress['contract'] == registration['expected_node'] and
                    progress['field'] == state['field'] and progress['status'] == state['status'],
                    'Different measured material contract or actual latest iterate')
            for name in sorted(z.namelist()):
                if name.endswith('/') or not name.startswith(tuple(registration['restore_prefixes'])):
                    continue
                safe = curve.joint.survey.history.safe(name)
                target = a.out/safe
                require(target.resolve().is_relative_to(a.out.resolve()), 'Archive leaves output directory')
                target.parent.mkdir(parents=True, exist_ok=True)
                raw = z.read(name)
                checksum = sha256(raw).hexdigest()
                if target.exists():
                    require(digest(target) == checksum, 'Conflicting actual resume member '+name)
                else:
                    target.write_bytes(raw)
                restored[name] = dict(bytes=len(raw), sha256=checksum)
                del raw
    curve.radial.save(a.out/'actual238_archive_recovery.json',
        dict(archive=spec, source_readback=registration['source_readback'], contract=contract,
             restored_actual_iteration=state['field']['iteration'], restored_actual_field=state['field'],
             checked_original_records=checked, restored=restored,
             original_run_receipt_created=False, original_equilibria_recomputed=False,
             original_nonlinear_solver_and_thresholds_unchanged=True))


def run(a, p, temporary):
    registration = document(RECOVERY.plan, RECOVERY.sha256)
    for key in ('original_entry','original_engine','original_curve','archive_transport'):
        name, checksum = registration[key]
        require(digest(a.base/name) == checksum, 'Different original recovery operator '+name)
    require(a.plan_sha == registration['physical_parameter'][1] == previous.PHYSICS and a.resume and
            digest(Path(original.__file__)) == previous.ORIGINAL and
            digest(Path(curve.transport.mapped.__file__)) == previous.MAPPED,
            'Different common-zero physical problem or mapped source sampler')
    spec = registration['source_readback']
    readback = document(a.base/spec['path'], spec['sha256'], spec['bytes'])
    point = original.zero_point

    def actual_previous_state(args, contract, tmp):
        return restore(args, contract, tmp, registration, readback)

    def mapped_point(corrected):
        solve = point(corrected)
        def solve_with_samples(args, folder, i, degree, contract, model, *fields):
            require(i == 24 and degree == 90 and model.size == 3009 and model.h == .6,
                    'Different common physical field')
            cache = None
            prior_cache = getattr(model, 'sample_cache', None)
            try:
                if prior_cache is None:
                    try:
                        cache = curve.transport.mapped.MappedSampleCache(model, dict(contract=contract,size=3009),
                            parent=temporary, audit_path=args.out/'zero_mapped_samples.json')
                        cache.original = model.uncached_sample
                        model.sample_cache = cache
                    except OSError as exc:
                        curve.radial.save(args.out/'zero_sample_storage_unavailable.json',dict(reason=str(exc)))
                return solve(args,folder,i,degree,contract,model,*fields)
            finally:
                model.sample_cache = prior_cache
                if cache is not None:
                    cache.close()
        return solve_with_samples

    with patch.object(curve, 'resume', actual_previous_state), patch.object(original, 'zero_point', mapped_point):
        return original.run(a, p, temporary)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument('--recovery-plan', dest='plan', type=Path, required=True)
    parser.add_argument('--recovery-sha256', dest='sha256', required=True)
    RECOVERY, remaining = parser.parse_known_args()
    sys.argv = [sys.argv[0], *remaining]
    import py_compile
    py_compile.compile(__file__, doraise=True)
    curve.source.native.bind(original.joint.main, run=run)()
