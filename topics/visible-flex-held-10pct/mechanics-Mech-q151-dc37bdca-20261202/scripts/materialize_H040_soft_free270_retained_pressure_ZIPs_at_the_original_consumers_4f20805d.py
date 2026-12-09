"""Prepare and place the three preserved pressure inputs for the H040 free-270 assembly."""
from hashlib import sha256
import importlib
import json
from pathlib import Path
from types import FunctionType

HERE = Path(__file__).resolve()
BASE = HERE.parents[1]
MATERIALIZER = ['scripts/materialize_preserved_H040_original_archives_from_signed_byte_chunks_4f20805d.py',
                'f691520e8493956b8e9fba2d3df3818e20430771b9fe49d96ad29982ae8969b0']
PRESERVED = ['parameters/H040_soft_free270_original_pressure_512_1024_2048_fields_preserved_by_588_4f20805d.json',
             '144752073777f864e71999db0d6f22efe04c7b7d421d00bed05bc5b445286259']
REQUESTS = [
    ('parameters/contact_H040_pressure_2435_source1024_4f20805d.json',
     '403ba582972e796b1ab821fd9c3a95ffdc017b7ca0254316d094c9d09bf96bd3',
     'assembly/prior_assembly/prior_assembly/source146'),
    ('parameters/contact_H040_pressure_2435_source2048_4f20805d.json',
     '2e993dafaecedbd34ad897a8f3bef507589f1945a02b250a1360bf8b4dc95c5c',
     'assembly/prior_assembly/completed1024'),
    ('parameters/contact_H040_pressure_2435_source4096_4f20805d.json',
     '573d0ae295f467b786cf436acd09eecddedcccbf899aab6fafbcc786f17da6ac',
     'assembly/completed2048'),
]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def signed(ref):
    path = (BASE / ref[0]).resolve()
    require(path.is_relative_to(BASE) and sha256(path.read_bytes()).hexdigest() == ref[1],
            'Different signed pressure input ' + ref[0])
    return path


def source():
    path = signed(MATERIALIZER)
    tool = importlib.import_module(path.stem)
    require(Path(tool.__file__).resolve() == path, 'Different pressure archive materializer')
    proof = json.loads(signed(PRESERVED).read_bytes())
    record = proof['preserved_input']
    preserve = proof['registered_originals']
    specs = json.loads(signed(preserve).read_bytes())['archives']
    require([s['archive_id'] for s in specs] == [15896626214, 15908842509, 15920823451],
            'Different pressure source sequence')
    bindings = {}
    for spec, (request, signature, folder) in zip(specs, REQUESTS, strict=True):
        q = json.loads(signed([request, signature]).read_bytes())['parent']
        spec6 = {k:spec[k] for k in tool.KEYS}
        expected = dict(archive_id=q['artifact_id'], archive_sha256=q['zip_sha256'],
                        archive_bytes=q['zip_bytes'], run_id=int(q['run']), source_commit=q['source_sha'],
                        archive_name='q151-extension-' + q['run'] + '-1-' + q['case'])
        require(spec6 == expected and spec['producer_receipt'] == [q['receipt_path'], q['receipt_sha256']],
                'Different original pressure consumer or producer receipt')
        bindings[spec6['archive_id']] = (spec6, folder)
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
            tool.digest(packed) == backup['archive_sha256'], 'Different prepared pressure archive')

    def original_identity(spec):
        require(bindings[spec['archive_id']][0] == spec, 'Different exact pressure ZIP')
        return spec

    def settings(ref, spec):
        require(ref == PRESERVED and spec == original_identity(spec), 'Different original pressure binding')
        return dict(original=spec, preservation_request=preserve, backup=backup, receipt=record['receipt'])

    scope = dict(tool.materialize.__globals__, original_identity=original_identity, settings=settings)
    fn = FunctionType(tool.materialize.__code__, scope, tool.materialize.__name__,
                      tool.materialize.__defaults__, tool.materialize.__closure__)
    fn.__kwdefaults__ = tool.materialize.__kwdefaults__
    deliveries = []
    for spec, folder in bindings.values():
        target = Path(grid) / folder / (str(spec['archive_id']) + '.zip')
        result = fn(PRESERVED, spec, target, work)
        require(result['original_zip_bytes_verified'] and result['original'] == spec and
                target.stat().st_size == spec['archive_bytes'] and tool.digest(target) == spec['archive_sha256'],
                'Different delivered ZIP at the original pressure reader')
        deliveries.append(dict(grid_relative=target.relative_to(grid).as_posix(), delivery=result))
    return dict(source=PRESERVED, prepared_archive=backup, preserved_sources=deliveries,
                new_material_integrations=0, new_equilibria=0)
