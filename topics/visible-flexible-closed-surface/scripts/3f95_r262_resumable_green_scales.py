"""Price the diagonal of the complete physical Green operator in restartable panels."""
import argparse
import importlib
import json
from pathlib import Path

import numpy as np
from scipy.sparse import csr_matrix


# Eight RHS at a time preserves the original pricing calculation, including
# the final shorter batch. Panel boundaries must fall on a batch boundary.
BATCH = 8
PANEL = 128


def atomic_array(path, values):
    temporary = path.with_suffix('.partial')
    with temporary.open('wb') as stream:
        np.save(stream, values, allow_pickle=False)
    temporary.replace(path)


def contraction(factor, rows):
    solved = factor(rows.T.toarray())
    return np.asarray(rows.multiply(solved.T).sum(axis=1)).ravel()


def build(folder, stop=None, panel_dir=None, verify_original=False):
    stage = importlib.import_module('3f95_r262_near_physical_stage')
    sparse = importlib.import_module('3f95_r262_bounded_contact_csr')
    edge = importlib.import_module('3f95_r262_corotating_compact_edge').base(object, None)
    header = stage.header(folder)
    packet = stage.digest(folder / 'manifest.json')
    panel_dir = panel_dir or folder / 'column-scale-panels'
    panel_dir.mkdir(parents=True, exist_ok=True)

    factor = edge.__new__(edge)
    for name in ('order', 'cross', 'edge_rows', 'factor_i'):
        setattr(factor, name, stage.array(folder, header, name))
    factor.factor_b = (stage.array(folder, header, 'factor_b'), header['lower'])
    factor.nb = header['nb']
    data = tuple(stage.array(folder, header, key) for key in ('data', 'indices', 'indptr'))
    raw = csr_matrix(data, shape=header['matrix'], copy=False)
    scale = stage.array(folder, header, 'scale')
    diagonal = np.broadcast_to(scale[..., None], tuple(header['shape'])).ravel()

    count = raw.shape[0]
    squared = np.empty(count)
    for first in range(0, count, PANEL):
        end = min(count, first + PANEL)
        path = panel_dir / f'{first}.npy'
        record = panel_dir / f'{first}.json'
        if record.is_file():
            info = json.loads(record.read_bytes())
            if (info['packet'] != packet or info['end'] != end
                    or info['file'] != stage.digest(path)):
                raise ValueError('foreign or changed partial column scale')
            saved = np.load(path, allow_pickle=False)
            if saved.shape != (end - first,) or saved.dtype != squared.dtype:
                raise ValueError('invalid saved diagonal panel')
            squared[first:end] = saved
        else:
            for a in range(first, end, BATCH):
                b = min(end, a + BATCH)
                squared[a:b] = contraction(factor, sparse.whiten(raw[a:b], diagonal))
            atomic_array(path, squared[first:end])
            stage.write_json(record, dict(packet=packet, end=end, file=stage.digest(path)))
            print(json.dumps(dict(stage='complete-Green-diagonal-panel', first=first,
                                  end=end, rows=count, packet=packet)), flush=True)
        if stop is not None and end >= stop:
            return

    if verify_original:
        # Recreate the unchanged full-CSR whitening followed by its old batch slice.
        # The early, middle and final (possibly short) solves are independent checks.
        whole = sparse.whiten(raw, diagonal)
        starts = sorted({0, BATCH * ((count // 2) // BATCH), BATCH * ((count - 1) // BATCH)})
        for a in starts:
            b = min(count, a + BATCH)
            actual = contraction(factor, whole[a:b])
            if actual.tobytes() != squared[a:b].tobytes():
                raise ArithmeticError(f'original all-column operator differs at row {a}')
        print(json.dumps(dict(stage='original-full-whitening-and-batch-comparison',
                              starts=starts, rows=count, packet=packet)), flush=True)

    lengths = np.sqrt(np.maximum(squared, 1e-22))
    normalized = 1. / np.median(lengths[:header['nmetric']]) / lengths
    if not np.isfinite(normalized).all() or np.any(normalized <= 0):
        raise ArithmeticError('invalid full column norms')
    path = folder / 'column-norms.npy'
    record = folder / 'column-norms.json'
    if record.exists():
        binding = json.loads(record.read_bytes())
        if (binding['packet'] != packet or binding['sha256'] != stage.digest(path)
                or normalized.tobytes() != np.load(path, allow_pickle=False).tobytes()):
            raise ArithmeticError('staged and previously recorded normalizations differ')
    else:
        atomic_array(path, normalized)
        stage.write_json(record, dict(packet=packet, sha256=stage.digest(path)))
    print(json.dumps(dict(stage='full-resumed-physical-column-scales', verified_rows=count,
                          packet=packet, sha256=stage.digest(path))), flush=True)


def inherit_panels(original, original_panels, expanded, expanded_panels):
    """Transfer only complete RHS batches whose metric and complete inverse are identical."""
    import shutil

    stage = importlib.import_module('3f95_r262_near_physical_stage')
    old, new = stage.header(original), stage.header(expanded)
    old_id = stage.digest(original / 'manifest.json')
    new_id = stage.digest(expanded / 'manifest.json')
    n, columns = old['matrix']
    if (new.get('entering_phase_guide', {}).get('original_packet') != old_id
            or new['matrix'][0] <= n or new['matrix'][1] != columns
            or old['field'] != new['field'] or old['shape'] != new['shape']
            or old['identity'] != new['identity'] or old['grid'] != new['grid']
            or old['nmetric'] != new['nmetric'] or old['nb'] != new['nb']
            or old['lower'] != new['lower']):
        raise ValueError('packets do not identify the same original physical inverse and rows')
    for key in ('order', 'cross', 'edge_rows', 'factor_i', 'factor_b', 'scale', 'c'):
        if old['hashes'][key] != new['hashes'][key]:
            raise ValueError('changed original inverse factor or scaling '+key)
        stage.array(original, old, key)
        stage.array(expanded, new, key)
    for key in ('data', 'indices', 'indptr', 'rhs', 'epigraph'):
        a = stage.array(original, old, key)
        b = stage.array(expanded, new, key)
        if a.dtype != b.dtype or a.ndim != 1 or b.ndim != 1 or a.size >= b.size:
            raise ValueError('unexpected physical array size or type '+key)
        for start in range(0, a.size, 65536):
            end = min(a.size, start + 65536)
            if a[start:end].tobytes() != b[start:end].tobytes():
                raise ValueError('original physical array prefix changed '+key)
    copied = 0
    expanded_panels.mkdir(parents=True, exist_ok=True)
    for first in range(0, n - PANEL + 1, PANEL):
        end = first + PANEL
        record = original_panels / f'{first}.json'
        if not record.is_file():
            continue
        source = original_panels / f'{first}.npy'
        info = json.loads(record.read_bytes())
        if info['packet'] != old_id or info['end'] != end or info['file'] != stage.digest(source):
            raise ValueError('invalid original physical diagonal panel')
        dest = expanded_panels / source.name
        binding = expanded_panels / record.name
        if binding.exists():
            previous = json.loads(binding.read_bytes())
            if (previous['packet'] != new_id or previous['end'] != end
                    or previous['file'] != info['file'] or stage.digest(dest) != info['file']):
                raise ValueError('inconsistent augmented diagonal panel')
        else:
            temp = dest.with_suffix('.partial')
            shutil.copyfile(source, temp)
            temp.replace(dest)
            stage.write_json(binding, dict(packet=new_id, end=end, file=info['file'], original_packet=old_id))
        copied += PANEL
    print(json.dumps(dict(stage='verified-original-diagonal-prefix-on-augmented-packet',
                          original_packet=old_id, augmented_packet=new_id, original_rows=n,
                          augmented_rows=new['matrix'][0], copied_rows=copied)), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('folder', type=Path)
    parser.add_argument('--stop-after-panel-containing', type=int)
    parser.add_argument('--panel-dir', type=Path)
    parser.add_argument('--verify-original', action='store_true')
    parser.add_argument('--inherit-complete-panels', nargs=2, type=Path, metavar=('ORIGINAL_PACKET','ORIGINAL_PANELS'))
    args = parser.parse_args()
    if args.inherit_complete_panels:
        inherit_panels(*args.inherit_complete_panels, args.folder, args.panel_dir or args.folder/'column-scale-panels')
    build(args.folder, args.stop_after_panel_containing, args.panel_dir, args.verify_original)
