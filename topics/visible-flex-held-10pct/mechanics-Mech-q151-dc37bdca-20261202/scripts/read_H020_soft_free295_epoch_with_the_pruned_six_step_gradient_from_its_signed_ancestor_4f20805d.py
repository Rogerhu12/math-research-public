"""Read the actual H020 epoch, borrowing one signed six-step gradient as ancestry evidence.

The current ZIP member list and the original current-field checks are unchanged.
Only the historical gradient removed by the original keep() policy is read from
its registered predecessor ZIP. No material evaluation or equilibrium is run.
"""
import argparse
from hashlib import sha256
from importlib import import_module
from io import BytesIO
import json
from pathlib import Path
import traceback
from unittest.mock import patch
from zipfile import ZipFile

BASE = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve()
SCHEMA = 'q151-H020-explicit-ancestor-gradient-readback-v1'
PROOF = 'H020_scaled_gradient_epoch_explicit_ancestor_readback.json'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def signature(path):
    return sha256(path.read_bytes()).hexdigest()


def signed(ref):
    path = (BASE / ref[0]).resolve()
    check(path.is_relative_to(BASE) and signature(path) == ref[1],
          'Different signed ancestry input ' + ref[0])
    return json.loads(path.read_bytes())


def save(path, value):
    data = (json.dumps(value, separators=(',', ':'), allow_nan=False) + '\n').encode()
    check(len(data) < 100000, 'Ancestry evidence exceeds the small-file limit')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def received(args, registration, proof):
    q = signed(registration)
    check(q['schema'] == SCHEMA and
          q['entry'] == [str(HERE.relative_to(BASE)), signature(HERE)],
          'Different explicit ancestry reader')
    source = (BASE / q['original_reader'][0]).resolve()
    check(source.is_relative_to(BASE) and signature(source) == q['original_reader'][1],
          'Different original current-field reader')
    reader = import_module(source.stem)
    check(Path(reader.__file__).resolve() == source, 'Different imported current-field reader')
    epoch = reader.epoch
    plan = signed(q['current_reader_request'])
    c, previous = reader.registered(plan)
    gradient = q['ancestor_gradient']
    check(plan['resume'] is None and previous == c['received'] and
          q['ancestor_receipt'] == c['plan']['received'] and
          signed(q['ancestor_receipt']) == c['received'] and
          q['ancestor_archive'] == c['received']['archive'] == c['original']['archive'] and
          gradient == c['received']['current_field']['gradient'] and
          len(gradient) == 4 and gradient[0] ==
          'peak_field/saved_g5_' + epoch.PARENT[0] + '.npz',
          'Different registered six-step gradient or first epoch')
    pruning = BASE / q['pruning_implementation'][0]
    check(signature(pruning) == q['pruning_implementation'][1],
          'Different original accepted-gradient retention implementation')
    failure = signed(q['observed_reader_failure'])
    check(failure['original_reader'] == q['original_reader'] and
          failure['original_reader_verified'] is True and
          failure['requested_plan'] == q['current_reader_request'] and
          failure['type'] == 'KeyError' and gradient[0] in failure['error'] and
          failure['new_integrations'] == failure['new_equilibria'] == 0,
          'Different observed missing historical member')
    proof.update(original_reader=q['original_reader'],
                 original_reader_request=q['current_reader_request'],
                 observed_reader_failure=q['observed_reader_failure'],
                 current_archive=plan['archive'], ancestor_archive=q['ancestor_archive'],
                 ancestor_receipt=q['ancestor_receipt'], ancestor_gradient=gradient,
                 pruning_implementation=q['pruning_implementation'],
                 pruning_function='stationary_field.keep',
                 retention='After saving the newest gradient, the original keep deletes other saved_g5_*.npz files.',
                 stage='downloading the two registered archives',
                 fallback_calls=[])
    save(args.out / PROOF, proof)
    current_path = c['legacy'].official_archive(plan, args.grid_dir / 'current_epoch')
    donor_path = c['legacy'].official_archive(c['original'], args.grid_dir / 'six_step_ancestor')
    proof['both_archive_bytes_and_sha256_verified'] = True
    with ZipFile(current_path) as current, ZipFile(donor_path) as donor_zip:
        donor = c['legacy'].prior.Members(donor_zip)
        names = current.namelist()
        check(len(names) == len(set(names)), 'Duplicate current epoch archive member')
        check(gradient[0] not in set(names), 'The fixed current ZIP unexpectedly contains the historical gradient')
        unchanged = epoch.checked_member
        data = unchanged(donor, gradient[:3])
        import numpy as np
        with np.load(BytesIO(data), allow_pickle=False) as saved:
            meta = json.loads(saved['metadata'].item())
            g = saved['gradient']
            raw = c['legacy'].prior.raw(g)
            check(g.shape == (1935,) and np.isfinite(g).all() and
                  raw == meta['g'] == gradient[3] and
                  [meta['owner'], meta['x']] ==
                  [c['received']['material_frame']['original_operator'], epoch.PARENT[0]],
                  'Different original six-step gradient payload or physical owner')
        proof.update(stage='reading the actual current epoch with one explicit ancestry input',
                     ancestor_member_verified=True, ancestor_gradient_raw=raw,
                     ancestor_gradient_shape=[1935], ancestor_gradient_owner=meta['owner'],
                     ancestor_gradient_x=meta['x'], current_zip_contains_ancestor_gradient=False,
                     current_archive_member_names_modified=False)
        save(args.out / PROOF, proof)

        def historical_member(book, ref, name=None):
            actual_name = ref[0] if name is None else name
            if actual_name in book.names:
                return unchanged(book, ref, name)
            if (book.z is current and name is None and
                    list(ref) == gradient[:3]):
                # The bytes stay in the donor. They are not added to current.names.
                value = unchanged(donor, ref)
                proof['fallback_calls'].append(dict(member=list(ref),
                    use='Original inherited_members six-step ancestry check only',
                    archive=q['ancestor_archive']))
                return value
            return unchanged(book, ref, name)

        with patch.object(epoch, 'checked_member', historical_member):
            out = reader.read_bound_archive(plan, q['current_reader_request'], current)
        check(current.namelist() == names and epoch.checked_member is unchanged,
              'Current archive or original ancestry function changed')
    complete = out.get('archive_read_complete') is True
    if complete:
        check(len(proof['fallback_calls']) == 1,
              'Different use of the one registered historical gradient')
    proof.update(stage='original current-field read completed' if complete else 'original read returned an incomplete stage',
                 archive_read_complete=complete,
                 source_scope='The current physical ZIP plus the explicitly signed historical gradient; not a claim that the current ZIP contains every inherited member.',
                 current_field_checks='The original read_bound_archive, accepted prefix, paired-search, gradient and source/face readers are unchanged.',
                 future_resume='An unadapted old epoch reader still requires the pruned historical member. This receipt records the ancestry adapter explicitly.')
    out['ancestry_readback'] = dict(proof)
    out['receipt_generators'] = [q['entry'], q['original_reader']]
    reader.write_receipt(args.out, out, c['legacy'])
    proof['actual_output'] = reader.OUT
    save(args.out / PROOF, proof)


def run(args):
    registration = [str(args.plan.resolve().relative_to(BASE)), args.plan_sha256]
    proof = dict(schema=SCHEMA, entry=[str(HERE.relative_to(BASE)), signature(HERE)],
                 adapter_request=registration, new_integrations=0, new_equilibria=0,
                 stage='checking the signed ancestry request', archive_read_complete=False)
    try:
        received(args, registration, proof)
    except Exception as exc:
        proof.update(type=type(exc).__name__, error=str(exc), trace=traceback.format_exc(),
                     archive_read_complete=False)
        save(args.out / PROOF, proof)
        raise


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan', 'out', 'grid-dir'):
        parser.add_argument('--' + name, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
