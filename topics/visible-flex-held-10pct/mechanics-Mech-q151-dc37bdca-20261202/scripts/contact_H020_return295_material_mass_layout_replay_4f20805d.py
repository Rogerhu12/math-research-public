"""Replay the 24 signed inner material-mass arrays of the returning 295-degree soft pad."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import resource
import time

import numpy as np
from q151_geometry import Q151Geometry, LENGTH


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def raw(array):
    return hashlib.sha256(np.ascontiguousarray(array).view(np.uint8)).hexdigest()


def run(a):
    registry = json.loads(a.registry.read_bytes())
    if digest(a.registry) != '2c390e2d0cbfd6e831f4b99c6001f5f1a8ec51f7d0bbb661c2a397a40fad7197':
        raise ValueError('Different original 295-degree material weights')
    for path, identity in registry['material_source'].items():
        if digest(a.cache / path) != identity:
            raise ValueError('Different material input ' + path)
    expected = registry['raw_checks']['reference_weight_hashes']['signed']
    geom = Q151Geometry.from_cache(a.cache)
    scale = 150 / geom.height
    qmax = min(LENGTH, np.ceil(.30 * 16 / LENGTH) * LENGTH / 16)
    nodes, weights = np.polynomial.legendre.leggauss(3)
    edges = np.linspace(0., qmax, 97)
    q = ((edges[:-1, None] + edges[1:, None]) / 2 + np.diff(edges)[:, None] * nodes / 2).ravel()
    w = (np.diff(edges)[:, None] * weights / 2).ravel()
    u = np.arange(3072) * 2 * np.pi / 3072
    rows = []
    start = time.monotonic()
    for index in range(1, 25):
        side = 1 if index <= 12 else -1
        first = 256 * ((index - 1) % 12)
        uu = u[first:first + 256]
        y = np.asarray(geom.jets('shoulder', q, uu, side=side)) * scale
        v = np.linalg.norm(np.cross(y[1], y[2]), axis=-1) * w[:, None] * (2 * np.pi / 3072)
        identity = raw(v)
        row = dict(index=index, side=side, original=expected[index],
                   reconstructed=identity, exact=identity == expected[index])
        if index == a.tiled_index:
            tiled = np.empty_like(y)
            for i in range(0, len(q), 2):
                for j in range(0, len(uu), 64):
                    tiled[:, i:i + 2, j:j + 64] = geom.jets('shoulder', q[i:i + 2], uu[j:j + 64], side=side)
            tiled *= scale
            v2 = np.linalg.norm(np.cross(tiled[1], tiled[2]), axis=-1) * w[:, None] * (2 * np.pi / 3072)
            row['tiled'] = dict(sha256=raw(v2), exact=raw(v2) == expected[index],
                                relative_l2=float(np.linalg.norm(v2-v)/np.linalg.norm(v)),
                                max_absolute_mm2=float(np.max(np.abs(v2-v))))
        rows.append(row)
    result = dict(physical_source_run=47227661233, failed_run=47364800858,
                  retained_model_source=registry['model_source'], material_source=registry['material_source'],
                  registry_sha256=digest(a.registry), source_sha256=digest(Path(__file__)),
                  geometry_implementation_sha256=digest(Path(__import__('q151_geometry').__file__)),
                  shell_height_mm=150., radial_panels=96, angular_nodes=3072, native_nr=16,
                  shoulder_qmax=qmax, band_shape=[len(q),256], original_inner_bands=24,
                  exact_inner_bands=sum(row['exact'] for row in rows), compared_tiled_band=a.tiled_index,
                  numpy=np.__version__, numpy_disabled_cpu_features=os.environ.get('NPY_DISABLE_CPU_FEATURES'),
                  openblas_coretype=os.environ.get('OPENBLAS_CORETYPE'), seconds=time.monotonic()-start,
                  peak_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                  bands=rows, scope='Reference areas on the two near-waist shoulders; zero shell integrations or equilibria. Exterior native band zero is checked by the production recovery at every actual state when required.')
    a.out.write_text(json.dumps(result, allow_nan=False, indent=2) + '\n')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for key in ('registry','cache','out'):
        p.add_argument('--'+key, type=Path, required=True)
    p.add_argument('--tiled-index', type=int, default=1, choices=range(1,25))
    run(p.parse_args())
