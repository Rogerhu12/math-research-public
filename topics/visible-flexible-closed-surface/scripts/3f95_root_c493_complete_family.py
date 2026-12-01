"""The literal six-chart R434 field as a free-initial discovery input.

The supplied 53d reference supplies fixed numerical units during discovery.
Its old isometry and curvature conclusions are not conclusions about a new
initial surface. The frozen-discovery factory later binds that new surface.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import types

import numpy as np
import scipy


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


path = Path(__file__).with_name('3f95_short_waist_complete_metric_jets.py')
spec = importlib.util.spec_from_file_location('c493_original_complete_jets', path)
W = importlib.util.module_from_spec(spec)
spec.loader.exec_module(W)


def sources():
    root = Path(__file__).resolve().parent
    seen = {}
    def visit(value):
        path = getattr(value, '__file__', None)
        if path is None:
            return
        path = Path(path).resolve()
        if path.parent != root or path.name in seen:
            return
        seen[path.name] = digest(path)
        for item in vars(value).values():
            if isinstance(item, types.ModuleType):
                visit(item)
    visit(W)
    seen[Path(__file__).name] = digest(__file__)
    return dict(sorted(seen.items()))


class Family:
    def __init__(self, parent, reference):
        self.original = W.Waist(parent, reference)
        if self.original.field_id != 'c493afb3920915cf8ac12add0f7f004e9ab83b4c46a8fe5242f454341a8cba78':
            raise ValueError('this discovery input is the literal R434 c493 field')
        if self.original.metric_id != '53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d':
            raise ValueError('different numerical whitening reference')
        self.m = self.original.m
        self.identity = dict(schema='literal-R434-complete-discovery-input-1',
            native_coefficients=self.original.field_id,
            native_archive=digest(parent),
            whitening_coefficients=self.original.metric_id,
            whitening_archive=digest(reference),
            local_sources=sources(),
            numerical_radial_roots=[float(v).hex() for v in self.m.bs],
            numerical_parameters={key:float(getattr(self.m,key)).hex()
                for key in ('width','flat','rf','ri','eps')},
            numpy=np.__version__, scipy=scipy.__version__,
            original_four_static_holder_marks=True,
            all_original_charts_and_material_labels=True)
        self.physical = hashlib.sha256(json.dumps(
            self.identity, sort_keys=True, separators=(',', ':')).encode()).hexdigest()

    def six(self, chart, x, u, h=0.):
        return np.moveaxis(self.original.jets(chart, x, u, h), -2, 0)


def load_family(parent, reference):
    return Family(parent, reference)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('parent', type=Path)
    parser.add_argument('reference', type=Path)
    args = parser.parse_args()
    family = Family(args.parent, args.reference)
    print(json.dumps(dict(stage='literal-c493-complete-discovery-input',
        physical=family.physical, identity=family.identity,
        discovery_is_fixed_target_refinement=False,
        inherited_new_field_geometry=False)), flush=True)
