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


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('folder', type=Path)
    parser.add_argument('--stop-after-panel-containing', type=int)
    parser.add_argument('--panel-dir', type=Path)
    parser.add_argument('--verify-original', action='store_true')
    args = parser.parse_args()
    build(args.folder, args.stop_after_panel_containing, args.panel_dir, args.verify_original)
