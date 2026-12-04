"""Read two archived 0.1-mm ancestor progress records for the original shoulder continuation."""
from pathlib import Path
from unittest.mock import patch

import amplitude_H010_distal_shoulder_relaxation_4f20805d as solver

original_run = solver.run
reader = solver.inputs.paired.data
require = solver.require


def run(a, envelope, tmp):
    original_plan = solver.signed(a.base, *envelope['physical_plan'])
    require(solver.radial.sha(Path(original_run.__code__.co_filename)) == envelope['physical_entry_sha256'],
            'Changed shoulder relaxation implementation')
    registered = envelope['archived_progress']
    directory = reader.prior.run_folder(a, registered['producer'])
    manifest = solver.signed(directory, 'run.json', registered['manifest_sha256'])
    names = registered['members']
    require(manifest['solver_step'] == 'success' and manifest['source_sha'] == registered['source_commit']
            and {f'points/{name}/progress.json' for name in original_plan['fields']} == set(names)
            and all(manifest['outputs'][key]['sha256'] == value for key,value in names.items()),
            'Original two 3447-coordinate parent progress records changed')
    archive, proof = reader.archives.fetch_members(a, registered['producer'], sorted(names), tmp)
    require(proof['receipt_sha256'] == registered['manifest_sha256'] and proof['members'] == names,
            'Changed original Actions progress or archive identity')
    load_signed = reader.prior.signed
    output = directory/'output'
    evidence = {}
    for name, digest in names.items():
        doc = load_signed(archive, name, digest)
        require(doc['field']['x_sha256'] == doc['sample_witness']['x_sha256'],
                'Archived progress field disagrees with its signed witness')
        evidence[name] = dict(sha256=digest, bytes=(archive/name).stat().st_size,
                              original_field=doc['field'], original_contract=doc['contract'])

    def source_record(base, name, signature):
        if Path(base) == output and str(name) in names:
            require(signature == names[str(name)], 'Different ancestor contract requested')
            return load_signed(archive, name, signature)
        return load_signed(base, name, signature)

    solver.write(a.out/'archived_ancestor_documents.json',
                 dict(source=registered, fields=evidence, physical_plan=envelope['physical_plan'],
                      numerical_parent_recomputed=False))
    # broad_fields reads old_doc through its live prior.signed binding. Other sources keep their original reader.
    with patch.object(reader.prior, 'signed', source_record):
        return original_run(a, original_plan, tmp)


if __name__ == '__main__':
    with patch.object(solver, 'run', run), patch.object(solver, '__file__', __file__):
        solver.main()
