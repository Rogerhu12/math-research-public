"""Publish the original ordinary numerical documents from three completed readers."""
import argparse
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import read_H020_H060_H080_registered_grip_paths_from_244_actual_archives_4f20805d as original

require = original.require
LIMIT = 100000

def digest(data):
    return sha256(data).hexdigest()

def document(z, name):
    path = PurePosixPath(name)
    require(not path.is_absolute() and '..' not in path.parts and path.suffix == '.json',
            'Unexpected ordinary numerical member')
    require(0 < z.getinfo(name).file_size < LIMIT, 'Original document exceeds the small-text limit')
    body = z.read(name)
    value = json.loads(body, parse_constant=lambda s: (_ for _ in ()).throw(ValueError(s)))
    require(isinstance(value, dict), 'Expected a complete ordinary numerical object')
    return body, value

def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)

def main(a):
    plan = original.previous.signed([str(a.plan), a.plan_sha256])
    require(plan['session'] == 'Mech-q151-4f20805d-20261202' and
            set(plan['cases']) == {'H060_45', 'H080_sync310', 'three_amplitude_archives'},
            'Different completed readbacks')
    a.out.mkdir(parents=True, exist_ok=True)
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    received = {}
    for label, item in plan['cases'].items():
        arc = item['archive']
        require(arc['run_id'] == 47694304106 and
                arc['source_commit'] == 'b4ae1bb1411b4ffef31b3571f4e8c6581f1e3864' and
                arc['archive_name'] == 'q151-extension-47694304106-1-' + item['job_name'] and
                0 < arc['archive_bytes'] < LIMIT and len(item['members']) == len(set(item['members'])),
                'Different completed numerical archive')
        with TemporaryDirectory(dir=a.grid_dir) as temp:
            path = Path(temp) / 'original.zip'
            original.source.archive.archive_download(arc, path)
            with ZipFile(path) as z:
                require(len(z.namelist()) == len(set(z.namelist())), 'Duplicate archive member')
                copied = {name: document(z, name) for name in item['members']}
                if label == 'three_amplitude_archives':
                    _, manifest = copied['three_original_material_continuation_receipts.json']
                    require(manifest['scientific_archive_errors'] == [] and
                            manifest['new_material_integrations'] == manifest['new_equilibria'] == 0 and
                            set(manifest['cases']) == {'H060_90', 'H010_45', 'H010_60'},
                            'The original three-case readback was not complete')
                    for name, (body, _) in copied.items():
                        if name == 'three_original_material_continuation_receipts.json':
                            continue
                        case, member = name.split('/', 1)
                        proof = manifest['cases'][case]
                        require(proof['reader_completed'] and proof['ordinary_json'][member] ==
                                dict(bytes=len(body), sha256=digest(body)),
                                'Changed original three-case member')
                elif label == 'H080_sync310':
                    body, report = copied['return310_common_face_peak_half_radius_comparison.json']
                    _, proof = copied['actual_3599_field_and_source_members.json']
                    require(proof['signed_members']['return310_common_face_peak_half_radius_comparison.json'] ==
                            dict(bytes=len(body), sha256=digest(body)) and
                            proof['new_source_integrations'] == proof['new_equilibria'] == 0 and
                            report['allowed_dimensions'] == [3596, 3599],
                            'Changed original 3599-coordinate comparison')
                else:
                    _, report = copied[item['members'][0]]
                    require(report['new_source_integrations'] == report['new_equilibria'] == 0 and
                            report['body'] == 'H060' and report['degree'] == 45 and report['index'] == 0,
                            'Different actual full-amplitude intermediate field')
                members = {}
                for name, (body, _) in copied.items():
                    target = PurePosixPath(label) / name
                    save(a.out / str(target), body)
                    members[name] = dict(destination=str(target), bytes=len(body), sha256=digest(body))
                received[label] = dict(archive=arc, original_whole_documents=members)
    summary = json.dumps(dict(cases=received, new_equilibria=0, new_source_integrations=0),
                         separators=(',', ':'), allow_nan=False).encode() + b'\n'
    require(len(summary) < LIMIT, 'Oversized source index')
    save(a.out / 'original_298_numerical_document_sources.json', summary)

if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'out', 'grid-dir'):
        cli.add_argument('--' + key, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    main(cli.parse_args())
