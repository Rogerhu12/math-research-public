"""Check four real G3 geometry tiles without integrating a shell energy or solving a field."""
import argparse
from copy import copy
import hashlib
import json
from pathlib import Path

import numpy as np

from amplitude_radial_equilibrium_4f20805d import RadialRule
from amplitude_stride_preserving_samples_4f20805d import StridePreservingSampleCache, pack_with_layout
from fold_measured_24_material_space_4f20805d import CommonMaterialShell
from free_shell_4f20805d import FreeShell
from q151_geometry import Q151Geometry
from q151_ritz import forms


def same_bytes(x, y):
    return np.asarray(x).tobytes() == np.asarray(y).tobytes()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for arg in ('cache', 'grid-dir', 'chart', 'out'):
        p.add_argument('--'+arg, type=Path, required=True)
    a = p.parse_args()
    chart_sha = hashlib.sha256(a.chart.read_bytes()).hexdigest()
    if chart_sha != '8a7110794d6d040b5bf42102a449df89ede33da6524a6b5e86d8421edd053ace':
        raise ValueError('Different actual source material column units')
    chart = json.loads(a.chart.read_bytes())
    a.grid_dir.mkdir(parents=True, exist_ok=True)
    old = FreeShell(a.cache, 64, 128, 65, 9, .024, grid_dir=a.grid_dir)
    old._geom = Q151Geometry.from_cache(a.cache)
    model = copy(old)
    model.__class__ = CommonMaterialShell
    model.phase_parent = old
    model.phase_units = np.array(chart['geometry']['coordinate_units'])
    model.old_label_error_upper = np.zeros((11, 6))
    model.size = old.size+24
    model.h = .005
    rule = RadialRule(old._geom, 3, 128, 16)
    v = np.sin(np.arange(model.size)+.29)/model.size
    cache = StridePreservingSampleCache(model, {'material_units':chart_sha}, parent=a.grid_dir)
    cache.original = model.uncached_sample
    slices = []
    try:
        for side in (1, -1):
            for name in ('shoulder', 'cap'):
                q, _, u, _ = rule.integration(name, side)
                q = q[:16]
                reference = cache.sample(model, name, q, u, side)
                stored = cache.sample(model, name, q, u, side)
                logical, header = pack_with_layout(reference)
                restored, other = pack_with_layout(stored)
                first, second = reference.jets(v), stored.jets(v)
                forces = np.cos(np.arange(first.size)).reshape(first.shape)
                if (header != other or any(not same_bytes(value, restored[k]) for k, value in logical.items()) or
                    not same_bytes(first, second) or not same_bytes(reference.jet_adjoint(forces), stored.jet_adjoint(forces)) or
                    any(not same_bytes(x,y) for a0,a1 in zip(forms(first),forms(second),strict=True)
                        for x,y in zip(a0,a1,strict=True))):
                    raise ValueError('A cached physical tile differs from its original sampler')
                slices.append(dict(chart=name, side=side, radial_nodes=len(q), angular_nodes=len(u),
                    geometry_arrays=len(logical), raw_bytes=sum(x.nbytes for x in logical.values()),
                    noncontiguous_original_arrays=sum(header['original_layouts'][k]['strides'] != list(x.strides)
                                                       for k,x in logical.items()),
                    all_array_bytes_and_layouts_equal=True, applied_jets_equal=True,
                    whole_jet_adjoint_equal=True, first_second_fundamental_forms_equal=True))
        if cache.stats['cache_hits'] != 4 or cache.stats['layout_fallbacks'] != 0:
            raise ValueError('Not every real geometry tile used its verified second read')
        report = dict(original_Q151_source_geometry=True, native_grid=[64,128], K=65, M=9,
            geometry_coordinates=model.size, angular_material_chart_sha256=chart_sha,
            scope='Four G3 sample tiles in the current runtime. No physical state, energy, gradient or Hessian integral was evaluated.',
            source_transport_sha256=cache.report()['stride_preserving_source_sha256'], slices=slices, timing_seconds={
              k: cache.stats[k] for k in ('original_sample_seconds','write_seconds','read_seconds')},
            raw_bytes=cache.stats['raw_bytes_written'], compressed_bytes=cache.stats['stored_bytes'])
        a.out.write_text(json.dumps(report, indent=2, allow_nan=False)+'\n')
    finally:
        cache.close()


if __name__ == '__main__':
    main()
