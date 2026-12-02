"""Check and stage a locally recomputed D45 predecessor without assigning an Actions identity."""
import hashlib
import json

import numpy as np
from check_d45_face_peaks import compare_levels, parse_level
from run_d150_45_refinement import LEVELS, metrics
from run_held_ultrafine import tag


def staged_local_predecessor(previous, coarse_g4, out, specification, expected_scale):
    k = specification['K']
    level = next(row for row in LEVELS if row[0] == k)
    _, m, nr, nt = level
    recorded = {}

    def read(path):
        data = path.read_bytes()
        recorded[path.name] = hashlib.sha256(data).hexdigest()
        return data

    summary_path = previous/'D150-45-adjacent.json'
    history = json.loads(read(summary_path))
    coarse, fine = history['levels'][-2:]
    if [coarse['K'], fine['K']] != [k-16,k]:
        raise ValueError('Local history must end at the requested consecutive degrees')
    coarse_g4 = coarse_g4 or previous/f'D150-K{k-16}-G4.json'
    if coarse_g4.name != f'D150-K{k-16}-G4.json':
        raise ValueError('The coarse G4 filename must match the preceding degree')
    peak_files = [coarse_g4, previous/f'D150-K{k}-G4.json']
    peak_bytes = [read(path) for path in peak_files]
    reports = [parse_level(json.loads(data),dict(path=path.name,sha256=recorded[path.name]))
               for path,data in zip(peak_files,peak_bytes)]
    if [r[0] for r in reports] != [k-16,k]:
        raise ValueError('Local G4 data must come from the two stated degrees')
    compare_levels(*reports)
    for _,peak,_ in reports:
        if not np.isclose(peak['scale'],expected_scale,rtol=1.e-13,atol=0.):
            raise ValueError('Local G4 scale differs from the original geometry D150 scale')
        settings = (peak['physicalThicknessMm'],peak['widthD'],peak['bodyDivisions'],
                    peak['collarDivisions'],peak['azimuths'])
        if settings != (.6,.05,256,96,256):
            raise ValueError('Local shell thickness or D45 replay grid differs from the frozen model')
    for level_row, (_, peak, _) in zip((coarse,fine), reports):
        for metric, observed in [('G4UNmm',peak['UNmm']),('surfaceMin',peak['faceMin']['strain']),
                                 ('surfaceMax',peak['faceMax']['strain']),('vonMisesMPa',peak['faceVmMax']['MPa'])]:
            if level_row['physicalMetrics'][metric] != observed:
                raise ValueError(f'{metric} does not agree with its own local G4 report')

    native = json.loads(read(previous/f'D150-{tag(level)}.json'))
    if (native['K'],native['M'],native['nr'],native['nt']) != tuple(level):
        raise ValueError('Local optimizer report has the wrong basis or integration grid')
    row, = native['records']
    if (row['deg'] != 45 or row['branch'] != 'forward' or not row['residualTargetReached']
            or not fine['stationarityTargetMet'] or not 0 <= row['projectedGradientInf'] <= 2.e-5
            or row['projectedGradientInf'] != fine['projectedGradientInf']):
        raise ValueError('Local optimizer and history must agree on stationary 45-degree state')
    for key,value in metrics(reports[-1][1],row).items():
        if not np.isfinite(value) or fine['physicalMetrics'][key] != value:
            raise ValueError(f'{key} does not agree with its local optimizer and G4 records')

    state = previous/f'D150-normalized-{tag(level)}-forward-45.npz'
    with state.open('rb') as stream:
        recorded[state.name] = hashlib.file_digest(stream,'sha256').hexdigest()
    with np.load(state,allow_pickle=False) as data:
        x, coeff = data['x'], data['coeff']
        if (coeff.shape != (2*m+1,k,3) or x.shape != (coeff.size+2,) or not np.all(np.isfinite(x))
                or not np.array_equal(x[2:],coeff.ravel())
                or not np.isclose(x[0],np.pi/4,rtol=0.,atol=1.e-12)
                or float(data['scale']) != reports[-1][1]['scale']):
            raise ValueError('Local state layout, phase or D150 physical scale is inconsistent')
    local_receipt = previous/'run.json'
    if local_receipt.exists():
        declared = json.loads(local_receipt.read_bytes())['hashes']
        for name,sha in recorded.items():
            if name in declared and declared[name] != sha:
                raise ValueError(f'Local writer receipt mismatch for {name}')

    provenance = dict(source='user-supplied local recomputation', K=k, inputHashes=recorded,
                      expectedD150ScaleFromOriginalGeometry=expected_scale, stateScale=reports[-1][1]['scale'],
                      projectedGradientInf=fine['projectedGradientInf'],
                      stationarityEvidence='Stored local optimizer gradient and convergence record')
    ledger = out/'D150-local-predecessor.json'
    if (out/'D150-45-adjacent.json').exists() and not ledger.exists():
        raise ValueError('Existing output has no local predecessor provenance')
    if ledger.exists() and json.loads(ledger.read_text()) != provenance:
        raise ValueError('Existing output belongs to a different local recomputation')
    for path,data in zip(peak_files,peak_bytes):
        dest = out/path.name
        if dest.exists() and dest.read_bytes() != data:
            raise ValueError(f'Conflicting local continuation report {dest.name}')
        dest.write_bytes(data)
    temp = ledger.with_suffix('.tmp')
    temp.write_text(json.dumps(provenance,indent=2,allow_nan=False)+'\n')
    temp.replace(ledger)
    local_spec = dict(specification,state=state.name,state_sha256=recorded[state.name])
    return local_spec, state, history
