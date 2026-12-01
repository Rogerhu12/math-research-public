"""Compare registration-invariant areas of the same physical R453 family."""
import argparse
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path

import numpy as np


def load_family(options):
    path = Path(__file__).with_name('3f95_r262_r447_candidate_diameter.py')
    spec = spec_from_file_location('r453_physical', path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.load_field(options.factory, options.exterior, options.reference, options.discovery)


def quadrature(cuts, order):
    nodes, weights = np.polynomial.legendre.leggauss(order)
    widths = np.diff(cuts)
    return ((cuts[:-1, None] + (1 + nodes[None, :]) * widths[:, None] / 2).ravel(),
            (widths[:, None] * weights[None, :] / 2).ravel())


def areas(family, panels, angular_panels, order, times):
    rows = np.zeros((len(times), 6))
    mark_x = getattr(family, 'material_radial_nodes', {})
    mark_u = np.mod(getattr(family, 'material_angular_nodes', ()), 2 * np.pi)
    for chart in range(6):
        cuts = np.unique(np.r_[np.linspace(0, 1, panels + 1), mark_x.get(chart, ())])
        x, radial_weights = quadrature(cuts, order)
        angles = np.linspace(0, 2 * np.pi, angular_panels + 1)
        if chart in mark_x:
            angles = np.unique(np.r_[angles, mark_u])
        u, angular_weights = quadrature(angles, order)
        for h_index, h in enumerate(times):
            for start in range(0, len(x), 8):
                part = slice(start, start + 8)
                y = family.six(chart, x[part], u, h)
                density = np.linalg.norm(np.cross(y[1], y[2]), axis=-1)
                rows[h_index, chart] += radial_weights[part] @ density @ angular_weights
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    for name in ('factory', 'exterior', 'reference', 'discovery'):
        parser.add_argument('--' + name, type=Path, required=True)
    args = parser.parse_args()
    family = load_family(args)
    if (family.physical != '56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e'
            or family.original.metric_id != '03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8'):
        raise ValueError('area observations require the literal R453 physical field and metric')
    times = family.space.time_endpoint * np.arange(5) / 4
    for panels, angular_panels, order in [(12, 36, 4), (24, 72, 5)]:
        values = areas(family, panels, angular_panels, order, times)
        total = np.sum(values, axis=1)
        print(json.dumps(dict(stage='actual-R453-area-quadrature', physical=family.physical,
            fixed_metric=family.original.metric_id, dimensions=[panels, angular_panels, order],
            phase_fractions=[0, .25, .5, .75, 1], chart_areas=values.tolist(),
            chart_ratios_minus_one=(values / values[0] - 1).tolist(),
            total_area_ratios_minus_one=(total / total[0] - 1).tolist(),
            directed=False), allow_nan=False), flush=True)
