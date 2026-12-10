"""Restore the three registered fine-pad inputs at the original H040 return-105 readers."""
from hashlib import sha256
import importlib
import json
from pathlib import Path
from types import FunctionType

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
MATERIALIZER = ['scripts/materialize_preserved_H040_original_archives_from_signed_byte_chunks_4f20805d.py',
                'f691520e8493956b8e9fba2d3df3818e20430771b9fe49d96ad29982ae8969b0']
PRESERVED = ['parameters/H040_return105_fine_pad_weights_and_penalty_field_preserved_by_589_4f20805d.json',
             '4c61c998c5ad27570bc2db0f7111ff003cd3d12be9c445368f481cde0263ea8a']
WINDOWS = ['parameters/contact_H040_fixed_sync_return105_two_actual_pressure_windows_4f20805d.json',
           'b7196cdc98e5e2b9213890ed786fef0c424269c5d3a34c92a4c6f7c38204aea8']
# In original_args, positive-window run, curvature run and the retained frame run,
# these four directories successively become the child numerical grid.
RETURN_GRID = Path('original_frames/material_source_replay/retained_frame_644/retained_frame')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def signed(ref):
    path = (BASE / ref[0]).resolve()
    require(path.is_relative_to(BASE) and sha256(path.read_bytes()).hexdigest() == ref[1],
            'Different signed fine-pad input ' + ref[0])
    return path


def source():
    path = signed(MATERIALIZER)
    tool = importlib.import_module(path.stem)
    require(Path(tool.__file__).resolve() == path, 'Different fine-pad archive materializer')
    proof = json.loads(signed(PRESERVED).read_bytes())
    record = proof['preserved_input']
    preserve = proof['registered_originals']
    specs = json.loads(signed(preserve).read_bytes())['archives']
    windows = json.loads(signed(WINDOWS).read_bytes())
    original_registration = json.loads(signed(windows['original_registration']).read_bytes())
    fine = original_registration['parent']
    weights = json.loads(signed(windows['weight_source']).read_bytes())

    def archive_source(q):
        return dict(archive_id=q['artifact_id'], archive_sha256=q['zip_sha256'],
                    archive_bytes=q['zip_bytes'], run_id=int(q['run']), source_commit=q['source_sha'],
                    archive_name='q151-extension-' + str(q['run']) + '-1-' + q['case'])

    consumers = [
        (archive_source(fine), RETURN_GRID/'actual_fine_pad'/(str(fine['artifact_id'])+'.zip'),
         [fine['receipt_path'], fine['receipt_sha256']]),
        (archive_source(weights), RETURN_GRID/'original_weight_archive'/(str(weights['artifact_id'])+'.zip'),
         [weights['receipt_path'], weights['receipt_sha256']]),
        (windows['archive'], RETURN_GRID/'actual_return-105_endpoint.zip', None),
    ]
    require([s['archive_id'] for s in specs] == [15912824799, 15920243646, 15923469630],
            'Different original fine-pad input sequence')
    bindings = {}
    for spec, (expected, target, receipt) in zip(specs, consumers, strict=True):
        original = {k:spec[k] for k in tool.KEYS}
        require(original == expected and (receipt is None or spec['producer_receipt'] == receipt),
                'Different original fine-pad archive at its registered consumer')
        bindings[original['archive_id']] = (original, target.as_posix())
    return tool, preserve, record, bindings


def prepare(work):
    tool, _, record, _ = source()
    backup = tool.check_backup(record['archive'])
    packed, delivery, waited = tool.backup_file(backup, Path(work))
    return dict(source=PRESERVED, archive=backup, filename=packed.name,
                bytes=packed.stat().st_size, sha256=tool.digest(packed),
                delivery=delivery, actual_rate_wait_seconds=waited)


def install(grid, work):
    tool, preserve, record, bindings = source()
    work = Path(work)
    backup = tool.check_backup(record['archive'])
    packed = work / ('backup_' + str(backup['archive_id']) + '.zip')
    require(packed.is_file() and packed.stat().st_size == backup['archive_bytes'] and
            tool.digest(packed) == backup['archive_sha256'], 'Different prepared fine-pad archive')

    def original_identity(spec):
        require(bindings[spec['archive_id']][0] == spec, 'Different exact fine-pad ZIP')
        return spec

    def settings(ref, spec):
        require(ref == PRESERVED and spec == original_identity(spec), 'Different original fine-pad binding')
        return dict(original=spec, preservation_request=preserve, backup=backup, receipt=record['receipt'])

    scope = dict(tool.materialize.__globals__, original_identity=original_identity, settings=settings)
    fn = FunctionType(tool.materialize.__code__, scope, tool.materialize.__name__,
                      tool.materialize.__defaults__, tool.materialize.__closure__)
    fn.__kwdefaults__ = tool.materialize.__kwdefaults__
    deliveries = []
    for spec, relative in bindings.values():
        target = Path(grid) / relative
        result = fn(PRESERVED, spec, target, work)
        require(result['original_zip_bytes_verified'] and result['original'] == spec and
                target.stat().st_size == spec['archive_bytes'] and tool.digest(target) == spec['archive_sha256'],
                'Different delivered ZIP at the original fine-pad reader')
        deliveries.append(dict(grid_relative=target.relative_to(grid).as_posix(), delivery=result))
    return dict(source=PRESERVED, prepared_archive=backup, preserved_sources=deliveries,
                new_material_integrations=0, new_equilibria=0)
