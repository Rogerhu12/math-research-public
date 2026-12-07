"""Restore a committed paired 8192 field with its original JSON pointer and read subsequent archives."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import traceback
from unittest.mock import patch
from zipfile import ZipFile

HERE = Path(__file__).resolve()
PRODUCER = '9012c6ed0871d467670c2100ae6b7cf89d668409588bd79196f0e4d63300f2b8'
READER = '3ae5216f44caeabc663c881692be7b8b93d1042fee22343bdef11387db525ff0'
PREFIX = 'field/correct_8192/'
MARKER = 'restored_committed_paired_8192_pointer.json'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def source_state(plan, signed):
    receipt = signed(plan['paired_field_receipt'])
    arc = plan['paired_archive']
    check(receipt['archive'] == arc and receipt['verified_archive_read'] and
          receipt['current'] and receipt['raw_pointer'], 'Missing verified current paired field')
    current = receipt['current']
    pointer = receipt['raw_pointer']
    keys = ('x', 'd', 'g', 'step', 'field')
    check(pointer['record'] == dict({k: current[k] for k in keys}, member=current['member']['sha256']) and
          pointer['source']['member'] == PREFIX+'accepted.json', 'Different accepted field or pointer')
    return dict(receipt=plan['paired_field_receipt'], archive=arc, accepted=current['member'],
                pointer=pointer['source'], step=current['step'], x=current['x']), pointer['record']


def restore_pointer(dest, archive, state, record):
    source = state['pointer']
    with ZipFile(archive) as z:
        data = z.read(source['member'])
    check(len(data) == source['bytes'] and sha256(data).hexdigest() == source['sha256'] and
          json.loads(data) == record, 'Different archived accepted pointer')
    vec = dest / PREFIX / 'accepted.npz'
    check(vec.stat().st_size == state['accepted']['bytes'] and
          digest(vec) == record['member'], 'Restored vector differs from its committed pointer')
    target = dest / source['member']
    tmp = target.with_suffix('.restoring')
    tmp.write_bytes(data)
    tmp.replace(target)


def run_physical(args, original):
    previous = original.previous
    plan = previous.reader.signed([str(args.request), args.request_sha])
    state, record = source_state(plan, previous.reader.signed)
    physical = previous.physical
    run = physical.run

    def run_with_pointer(child):
        restore = physical.restore_checkpoint

        def restore_both(dest):
            restore(dest)
            restore_pointer(dest.out, dest.grid_dir / 'additional_paired_source.zip', state, record)
            previous.save(dest.out / MARKER, state)

        with patch.object(physical, 'restore_checkpoint', restore_both):
            return run(child)

    with patch.object(physical, 'run', run_with_pointer):
        return original.run(args)


def read_archive(args, original, reader):
    plan = reader.prior.signed([str(args.plan), args.plan_sha256])
    check(plan['producer'] == ['scripts/'+HERE.name, digest(HERE)], 'Different actual producer registration')
    inspect = reader.inspect_archive

    def read(z, p, req, arc, receipt, old_decisions, out):
        state, _ = source_state(req, reader.prior.signed)
        if MARKER not in z.namelist():
            stop = 'paired_material_stop.json'
            return dict(archive=arc, execution=[p['producer'], p['producer_request'], p['producer_job']],
                        current=None, verified_archive_read=False, stage='paired pointer restoration unfinished',
                        stop=json.loads(z.read(stop)) if stop in z.namelist() else None,
                        new_physical_integrations_by_reader=0)
        check(json.loads(z.read(MARKER)) == state, 'Different input archive or committed pointer')
        frozen = ['scripts/'+Path(original.__file__).name, PRODUCER]
        result = inspect(z, dict(p, producer=frozen), req, arc, receipt, old_decisions, out)
        result['execution'] = [p['producer'], p['producer_request'], p['producer_job']]
        result['original_paired_worker'] = frozen
        result['restored_paired_pointer'] = state
        return result

    with patch.object(reader, 'inspect_archive', read):
        return reader.run(args)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--request', type=Path)
    mode.add_argument('--plan', type=Path)
    parser.add_argument('--request-sha')
    parser.add_argument('--plan-sha256')
    parser.add_argument('--cache', type=Path)
    parser.add_argument('--minutes', type=float, default=270.)
    parser.add_argument('--grid-dir', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    if args.request:
        if not args.request_sha or not args.cache:
            parser.error('physical mode requires --request-sha and --cache')
        env = dict(OPENBLAS_CORETYPE='Zen', OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1',
                   BLIS_NUM_THREADS='1', MKL_NUM_THREADS='1',
                   NPY_DISABLE_CPU_FEATURES='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_SPR')
        if any(os.environ.get(k) != v for k, v in env.items()):
            os.execve(sys.executable, [sys.executable, *sys.argv], dict(os.environ, **env))
    elif not args.plan_sha256:
        parser.error('read mode requires --plan-sha256')
    import contact_H060_fixed_free80_paired_material_differences_after_three_measured_8192_trials_4f20805d as original
    import read_H060_fixed_free80_actual_8192_paired_material_work_and_accepted_fields_4f20805d as reader
    try:
        check(digest(original.__file__) == PRODUCER and digest(reader.__file__) == READER,
              'Different original paired worker or archive reader')
        if args.request:
            check(env == original.PROFILE, 'Different numerical profile')
            return run_physical(args, original)
        return read_archive(args, original, reader)
    except Exception as exc:
        name = 'paired_material_stop.json' if args.request else 'failure_reading_paired_8192_material_work.json'
        original.previous.save(args.out / name, dict(type=type(exc).__name__, error=str(exc),
                                                     trace=traceback.format_exc()[-4500:]))
        raise


if __name__ == '__main__':
    sys.exit(main())
