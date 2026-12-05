"""Continue the five measured h=.6 half-amplitude fields with their own saved physical forces."""
import json
from pathlib import Path

import amplitude_H060_five_half_fields_private_mapped_resume_4f20805d as saved
import amplitude_actual_source_short_krylov_search_4f20805d as search


def run(a, config, tmp):
    if a.resume == config['first_parent']:
        run_id, attempt, case, _, _ = a.resume.split('/')
        manifest_path = a.base/'results'/'runs'/run_id/('extension-'+attempt+'-'+case)/'run.json'
        manifest = json.loads(manifest_path.read_bytes())
        saved.require(saved.sha(manifest_path) == config['first_manifest_sha256'],
                      'Changed original five-field resume manifest')
        for row in config['measured_parent_fields']:
            prefix = 'fields/a'+str(row['degree'])+'/'
            array = manifest['outputs'][prefix+'corrector_resume_cache.npz']
            saved.require(array['npy_raw_payload_sha256'] == row['numerical_array_payloads'] and
                          manifest['outputs'][row['field']['member']]['sha256'] == row['field']['npz_sha256'],
                          'Changed accepted displacement, energy, force or inverse')

    numerical, finish = search.adapter(a)
    def save(path, value):
        if Path(path).name == 'mapped_execution.json':
            value = dict(value, first_parent_had_stored_inverse=True,
                         first_parent_had_five_measured_G3_gradients=True)
        return saved.original.radial.save(path, value)

    physical = saved.proxy(saved.original, radial=saved.proxy(saved.original.radial, save=save))
    try:
        saved.bind(saved.run, __file__=__file__, original=physical, numeric=numerical)(a, config, tmp)
    finally:
        finish()


if __name__ == '__main__':
    import py_compile
    for filename in (__file__, saved.__file__, search.__file__, search.trials.__file__):
        py_compile.compile(filename, doraise=True)
    saved.bind(saved.original.joint.main, run=run)()
