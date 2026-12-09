"""Recover the twelve natural phase columns registered by the 270-degree producer."""
import json
from hashlib import sha256
from pathlib import Path

FIXED = '4351fe232ced3a4565c6c037ea43aca9bf985dc6'
ORIGINAL = ('results/runs/47335814193/'
            'extension-1-contact-H040-soft-free-out270-M16-actual-G3-to-enriched-G5/output/')
DOCUMENTS = {
    'phase_frame': ('phase_frame.json', 6672,
                    'c77dce6b1fc28bc5861e40cfa02c7f6db51cd463a1ab21a4d16f80bb299e848e'),
    'same_field': ('same_field.json', 18524,
                   '197433793a27e1c7923be2d7f2bae15bc04a91820a030d4156bb1fa99abcd20b'),
}
CHART = '4ef0dde8ec7b6b582e642769c8b9f86a1b90a03870fcc0a994bf22da30174e4d'


def check(ok, message):
    if not ok:
        raise ValueError(message)


def document(inputs, name):
    value = inputs[name]
    body = value if isinstance(value, bytes) else Path(value).read_bytes()
    _, size, digest = DOCUMENTS[name]
    check(len(body) == size and sha256(body).hexdigest() == digest,
          'Different registered M16 phase document ' + name)
    return json.loads(body)


def save(path, value):
    tmp = path.with_suffix('.writing')
    tmp.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n', encoding='utf-8')
    tmp.replace(path)


def recover_phase(data_json, old, bulk, parent_frame, folder, guard):
    """Accept original UTF-8 bytes or local paths for phase_frame and same_field."""
    import numpy as np
    import contact_H040_free_K24_material_peak_chart_4f20805d as chart

    ph = document(data_json, 'phase_frame')
    same = document(data_json, 'same_field')
    c, owner = same['model'], ph['owner']
    check(chart.digest(Path(chart.__file__)) == CHART, 'Different original twelve-column constructor')
    check((old.size, bulk.size) == (2391, 2403) and
          (c['parent_contract']['K'], c['parent_contract']['M']) == (24, 16),
          'Different H040 M16 natural phase parent')
    check(owner['original_endpoint'] == c['parent_endpoint'] == same['origin']['endpoint_sha256']
          and owner['producer'] == c['producer'] and owner['material_geometry'] == c['geometry']
          and c['frame_sha256'] == DOCUMENTS['phase_frame'][2]
          and {k: c[k] for k in ('A', 'W', 'H0')} == {k: ph[k] for k in ('A', 'W', 'H0')},
          'Different measured phase frame or model')
    check({k: chart.raw(getattr(old.grid, k)) for k in owner['grid']} == owner['grid']
          and {k: chart.raw(bulk.enrichment_coeff[k]) for k in owner['coefficients']} == owner['coefficients']
          and all(chart.raw(parent_frame[k]) == owner[k] for k in ('A', 'W', 'H0')),
          'Different preserved M16 bulk basis, grid, or natural frame')

    out = Path(folder)
    out.mkdir(parents=True, exist_ok=True)
    work = out/'M16_twelve_natural_columns'
    work.mkdir(exist_ok=True)
    computed = work/'phase_frame.json'
    report = out/'M16_twelve_phase_frame_recovery.json'
    proof = dict(fixed_source_commit=FIXED, documents={
        k: [ORIGINAL + name, size, h] for k, (name, size, h) in DOCUMENTS.items()},
        chart_sha256=CHART, parent_frame={k: owner[k] for k in ('A', 'W', 'H0')},
        recovered_frame=None, original_frame_matches=False,
        origin='saved locally constructed natural columns' if computed.is_file() else 'original natural column construction',
        old_endpoint_arrays_opened=False, old_loaded_material_integrations=0, new_equilibria=0)
    save(report, proof)
    A, W, index_sha = chart.extended_frame(old, bulk, parent_frame['H0'], parent_frame['A'],
                                          parent_frame['W'], work, owner, guard)
    H0 = bulk._reference
    observed = json.loads(computed.read_bytes())
    keys = ('phase_reference_border', 'phase_allowed_columns')
    check(set(observed['arrays']) == set(ph['arrays']) == set(keys) and observed['owner'] == owner
          and chart.digest(computed) == index_sha, 'Different constructed natural phase column index')
    seen = {}
    for k in keys:
        expected = ph['arrays'][k]
        part = work/expected['path']
        with np.load(part, allow_pickle=False) as bank:
            check(set(bank.files) == {'values'}, 'Different natural column container members')
            array = bank['values']
            seen[k] = dict(path=expected['path'], npz_sha256=chart.digest(part),
                           raw_sha256=chart.raw(array), shape=list(array.shape))
    observed_frame = dict(A=chart.raw(A), W=chart.raw(W), H0=chart.raw(H0))
    matched = (seen == observed['arrays'] == ph['arrays'] and
               observed_frame == {k: c[k] for k in observed_frame} and
               observed_frame == {k: observed[k] for k in observed_frame})
    proof.update(actual_constructor_index_sha256=index_sha, actual_parts=seen,
                 recovered_frame=observed_frame, original_frame_matches=matched,
                 allowed_rows_residual=observed['allowed_rows_residual'])
    save(report, proof)
    check(matched, 'Constructed natural phase columns or whole frame differ from the signed M16 registration')
    return A, W, H0, proof
