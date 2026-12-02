"""Integrate one fixed midsurface field at several thicknesses using the source Koiter law."""
import argparse
import csv
import gzip
import hashlib
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
from zipfile import ZipFile

import numpy as np

from amplitude_grid_correct_4f20805d import DEFAULT_SOURCE, archive_source, save, sha
from amplitude_paths_4f20805d import provenance
from contact_readback_4f20805d import quadrature
from free_paths_readback_4f20805d import choose_root, verified_rows
from free_shell_4f20805d import FreeShell
from q151_ritz import E, NU, L, R, Ritz, forms


HERE = Path(__file__).resolve().parent
SOURCE_COMMIT = 'fa0a95e4e175de96e00964c071820d20b799863f'
RECEIPT_SHA = 'f6656ca447b3327325febc66682a3d5b6370a81390f596b9a985d7122bbc6963'
THICKNESSES = np.array([.1, .2, .4, .6, .8])
JET_NAMES = ('Y', 'Yq', 'Yu', 'Yqq', 'Yqu', 'Yuu')


def update(hasher, array):
    hasher.update(np.asarray(array, dtype='<f8').tobytes(order='C'))


def source(a, scratch):
    path, receipt, official = archive_source(a, scratch)
    if sha(receipt) != RECEIPT_SHA or official['source_sha'] != SOURCE_COMMIT:
        raise ValueError('Original Actions receipt or source commit differs')
    doc = json.loads(path.read_bytes())
    prior = doc['provenance']
    scripts = (Path(__file__).name, 'amplitude_grid_correct_4f20805d.py',
               'free_paths_readback_4f20805d.py', 'contact_readback_4f20805d.py')
    current = provenance(a.cache, scripts)
    if prior['input_sha256'] != current['input_sha256']:
        raise ValueError('Original reference geometry inputs differ')
    for name in ('free_shell_4f20805d.py', 'q151_ritz.py', 'q151_geometry.py', 'ritz_tangent.py'):
        if prior['script_sha256'][name] != current['script_sha256'][name]:
            raise ValueError('Original field model source differs: ' + name)
    signature = [prior['input_sha256'], prior['script_sha256'], prior['parameter_sha256'],
                 prior['settings'], prior['numpy']]
    if hashlib.sha256(json.dumps(signature, sort_keys=True).encode()).hexdigest() != doc['checkpoint_signature']:
        raise ValueError('Producer numerical signature differs')
    root = choose_root(path.parent/'states', path, doc)
    entries = verified_rows(path, root, doc, official)
    prior_name = path.stem + '-readback.json.gz'
    zip_path = a.archive or scratch/(str(a.source[2])+'.zip')
    with ZipFile(zip_path) as archive:
        compressed = archive.read(prior_name)
    prior_sha = hashlib.sha256(compressed).hexdigest()
    if prior_sha != official['outputs'][prior_name]['sha256']:
        raise ValueError('Independent source readback differs from original archive manifest')
    readback = json.loads(gzip.decompress(compressed))
    if (not readback['complete'] or readback['request']['native_knots'] or
            readback['request']['path_sha256'] != sha(path) or
            readback['request']['checkpoint_signature'] != doc['checkpoint_signature']):
        raise ValueError('Native and independent source fields differ')
    selected = []
    for degree in (30, 90):
        matches = [(i, e) for i, e in enumerate(entries) if e['group'] == 'from-full' and
                   e['degree'] == degree and abs(e['row']['target_mm']-.5*doc['C0_mm']) < 1.e-10]
        if len(matches) != 1:
            raise ValueError('Expected one archived half-amplitude state per angle')
        i, e = matches[0]
        r = readback['records'][i]
        if r['ordinal'] != i or r['x_sha256'] != e['x_sha256'] or r['npz_sha256'] != e['npz_sha256']:
            raise ValueError('Independent readback coefficient identity differs')
        with np.load(e['path'], allow_pickle=False) as z:
            x = z['x'].copy()
        selected.append((i, e, r, x))
    return doc, selected, readback['readback_grids']['2'], {
        'run': official['run_id'], 'case': official['case'], 'commit': SOURCE_COMMIT,
        'archive_id': int(a.source[2]), 'archive_zip_sha256': a.source[3],
        'receipt_sha256': sha(receipt), 'native_path': path.name, 'path_sha256': sha(path),
        'independent_readback': prior_name, 'readback_sha256': prior_sha,
        'checkpoint_signature': doc['checkpoint_signature'], 'geometry_sha256': prior['input_sha256'],
        'producer_sources_sha256': prior['script_sha256'], 'evaluation_sources_sha256': current['script_sha256']}


def integrate(shell, fields, grid):
    nr, nt, order = (grid[k] for k in ('nr', 'nt', 'gauss_order'))
    u = np.arange(nt)*2*np.pi/nt
    Cm = E*THICKNESSES/(2*(1-NU**2))
    Cb = E*THICKNESSES**3/(24*(1-NU**2))
    native = int(np.flatnonzero(THICKNESSES == shell.h)[0])
    if not np.allclose([Cm[native], Cb[native]], [shell.Cm, shell.Cb], rtol=2.e-15, atol=0):
        raise ValueError('Source stiffness coefficients differ')
    # Thickness is the leading batch index. All five evaluations use the same two strain tensors.
    cm, cb = Cm[:, None, None], Cb[:, None, None]
    energies = np.zeros((len(fields), len(THICKNESSES), 2))
    jet_hash = [[hashlib.sha256() for _ in JET_NAMES] for _ in fields]
    nodes = hashlib.sha256()
    natural = hashlib.sha256()
    area_sum = 0.
    charts = []
    for chart, extent in (('shoulder', L), ('cap', R)):
        count = nr if chart == 'shoulder' else max(2, round(nr*R/L))
        q, w, panels = quadrature(extent, count, order)
        charts.append(dict(chart=chart, radial_panels=panels, stations=len(q), azimuths=nt, sides=[1,-1]))
        for side in (1, -1):
            nodes.update(f'{chart} {side}\n'.encode())
            for array in (q, w, u):
                update(nodes, array)
            for start in range(0, len(q), 8):
                sl = slice(start, start+8)
                field = shell.sample(chart, q[sl], u, side)
                y0 = field.grid.y0
                update(natural, y0)
                A, B, _, jac = forms(y0)
                deti = 1/jac**2
                ref = SimpleNamespace(ai=(A[2]*deti, -A[1]*deti, A[0]*deti), detai=deti,
                                      weights=jac*w[sl,None]*(2*np.pi/nt))
                area_sum += ref.weights.sum()
                for i, x in enumerate(fields):
                    jets = field.jets(x)
                    for key, block in zip(jet_hash[i], jets):
                        update(key, block)
                    a, b, _, _ = forms(jets)
                    membrane = tuple((t-t0)/2 for t, t0 in zip(a, A))
                    bending = tuple(t-t0 for t, t0 in zip(b, B))
                    for j, (tensor, stiffness) in enumerate(((membrane, cm), (bending, cb))):
                        energy_density, _ = Ritz.invariant(ref, tensor, stiffness)
                        energies[i,:,j] += energy_density.sum(axis=(1,2))/1000
    if not np.isclose(area_sum, grid['area_mm2'], rtol=2.e-12, atol=1.e-8):
        raise ValueError('Independent integration area differs from the original fine grid')
    return energies, [dict(zip(JET_NAMES,[h.hexdigest() for h in state])) for state in jet_hash], {
        'nr':nr, 'nt':nt, 'order':order, 'charts':charts, 'weight':'reference surface area in square millimetres',
        'area_mm2':float(area_sum), 'node_weight_sha256':nodes.hexdigest(), 'reference_six_jets_sha256':natural.hexdigest(),
        'moduli':dict(E_MPa=E, nu=NU, membrane_N_per_mm=Cm.tolist(), bending_N_mm=Cb.tolist())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path, required=True)
    parser.add_argument('--grid-dir', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--archive', type=Path, help='optional existing original artifact ZIP')
    parser.add_argument('--base', type=Path, default=HERE.parent)
    a = parser.parse_args()
    a.source, a.kind = DEFAULT_SOURCE, 'amplitude'
    a.out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='q151-fixed-field-thickness-') as tmp:
        doc, states, fine, provenance_info = source(a, Path(tmp))
        saved_h = doc['h_mm']
        native = list(THICKNESSES).index(saved_h)
        shell = FreeShell(a.cache, *(doc[k] for k in ('nr','nt','K','M')), saved_h,
                          angles=doc['raw_angles_deg'], scale=doc['scale'], grid_dir=a.grid_dir)
        if shell.size != doc['n_coeff'] or abs(shell.natural_C-doc['C0_mm']) > 1.e-9:
            raise ValueError('Original basis or material amplitude map differs')
        energies, jets, grid = integrate(shell, [item[3] for item in states], fine)
        records, table = [], []
        for i, (ordinal, entry, prior, x) in enumerate(states):
            row = entry['row']
            offset, linear = shell.projected_equator(np.deg2rad(row['degree']))
            C, S = offset+linear@x
            if max(abs(C-row['C_mm']),abs(S-row['S_mm'])) > 2.e-9:
                raise ValueError('Archived material ring values differ')
            baseline = energies[i,native]
            reference = np.array([prior['fine']['membrane_J'], prior['fine']['bending_J']])
            if np.any(baseline <= 0):
                raise ValueError('Positive membrane and bending baselines required for ratios')
            source_match = bool(np.allclose(baseline, reference, rtol=2.e-10, atol=1.e-13))
            series = []
            for h, (um, ub) in zip(THICKNESSES, energies[i]):
                fraction = h/saved_h
                ratios = np.array([um,ub])/baseline
                predicted = np.array([fraction, fraction**3])
                error = ratios/predicted-1
                item = dict(h_mm=h, membrane_J=um, bending_J=ub, membrane_ratio=ratios[0],
                            bending_ratio=ratios[1], expected_membrane_ratio=predicted[0],
                            expected_bending_ratio=predicted[1], membrane_relative_error=error[0],
                            bending_relative_error=error[1], ratio_gate=bool(np.max(abs(error)) <= 2.e-12))
                series.append(item)
                table.append(dict(ordinal=ordinal, material_angle_deg=row['degree'], C_mm=C, source_h_mm=saved_h,
                                  coefficient_sha256=entry['x_sha256'], **item))
            records.append(dict(ordinal=ordinal, branch=row['branch'], source_index=row['index'],
                material_angle_deg=row['degree'], C_mm=C, S_mm=S, target_mm=row['target_mm'], C_over_C0=C/doc['C0_mm'],
                parent=entry['parent'], coefficient_sha256=entry['x_sha256'], checkpoint_sha256=entry['npz_sha256'],
                six_jets_sha256=jets[i], source_native_J=[row['membrane_J'],row['bending_J']],
                source_independent_J=reference.tolist(), independent_baseline_difference_J=(baseline-reference).tolist(),
                source_independent_gate=source_match, thicknesses=series))
        result = dict(schema='q151-fixed-midsurface-thickness-audit-1', source=provenance_info,
            source_h_mm=saved_h, size=doc['size'], scale=doc['scale'], source_grid=[doc[k] for k in ('nr','nt','K','M')], independent_grid=grid,
            shell_only=True, reoptimized=False, ratio_relative_tolerance=2.e-12, states=records,
            interpretation='The same six midsurface derivatives and fixed material coordinates are used at every thickness. Re-equilibration can change these tensors, so this calculation establishes a scaling law only for each saved field.',
            passed=all(s['source_independent_gate'] and all(v['ratio_gate'] for v in s['thicknesses']) for s in records))
        save(a.out/'fixed_thickness.json', result)
        with (a.out/'fixed_thickness.csv').open('w',newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=list(table[0]))
            writer.writeheader()
            writer.writerows(table)
        if not result['passed']:
            raise RuntimeError('Fixed-field or source cross-check failed; see fixed_thickness.json')


if __name__ == '__main__':
    main()
