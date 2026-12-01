"""Bind one actual R447 closed position to its independently described full metric.

The native family evaluates all six original charts and all six spatial jets.
This wrapper changes no position or target formula. It binds the actual exterior
archive, native parameter values, complete local source closure, and numerical
runtime in a separate reference manifest before the full-field solver starts.
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import types
import numpy as np
import scipy


def module(name):
    path=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,path)
    value=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


F=module('3f95_strong_waist_four_frenet_marked_positions')
METRIC='b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db'


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def sources():
    root=Path(__file__).resolve().parent
    seen={}
    def visit(value):
        path=getattr(value,'__file__',None)
        if not path:
            return
        path=Path(path).resolve()
        if path.parent!=root or path.name in seen:
            return
        seen[path.name]=digest(path)
        for item in vars(value).values():
            if isinstance(item,types.ModuleType):
                visit(item)
    visit(F)
    seen[Path(__file__).name]=digest(__file__)
    return dict(sorted(seen.items()))


def reference(native):
    if native.original.metric_id!=METRIC:
        raise ValueError('different prescribed complete metric')
    return dict(schema='R447-actual-complete-reference-1',
        mathematical_metric=METRIC,
        original_radial_roots=[float(v).hex() for v in native.m.bs],
        original_parameters={key:float(getattr(native.m,key)).hex()
            for key in ('width','flat','rf','ri','eps')},
        phase_interval=['0x0.0p+0',float(np.pi/3).hex()],
        phase_convention='original h; exterior rotates by h',
        local_sources=sources(),numpy=np.__version__,scipy=scipy.__version__,
        target_changes_with_exterior_archive=False)


def reference_text(native):
    return json.dumps(reference(native),sort_keys=True,indent=2)+'\n'


class Family(F.Family):
    def __init__(self,parent,metric_reference):
        super().__init__(parent)
        native_identity=self.identity
        native_physical=self.physical
        if Path(metric_reference).read_text()!=reference_text(self):
            raise ValueError('R447 complete reference source/runtime/root mismatch')
        self.identity=dict(native_identity,
            reference_manifest=digest(metric_reference),
            registered_factory=digest(__file__),native_physical=native_physical,
            numerical_reference=reference(self))
        self.physical=F.S.identity(self.identity)
        # Keep all existing complete-grid sites, then add actual patch cores,
        # transition circles and interior transition sites. No material point
        # or coefficient is frozen by this quadrature enrichment.
        offsets=np.array([0.,.0015,.003,.0031,.0045,.0065,.0085,.0099])
        signed=np.unique(np.r_[offsets,-offsets])
        radii=1.01+signed
        self.material_radial_nodes={
            1:(self.m.rf-radii)/self.m.flat,
            4:(radii-1.)/self.m.flat}
        self.material_angular_nodes=np.concatenate([
            angle+np.arcsin(signed/1.01)
            for angle in 2*np.pi*np.arange(3)/3])


def load_family(parent,metric_reference):
    return Family(parent,metric_reference)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--parent',required=True,type=Path)
    parser.add_argument('--reference-out',type=Path)
    parser.add_argument('--fixture-reference',type=Path)
    options=parser.parse_args()
    if bool(options.reference_out)==bool(options.fixture_reference):
        parser.error('choose one reference output or actual fixture')
    if options.reference_out:
        native=F.Family(options.parent)
        options.reference_out.write_text(reference_text(native))
        family=Family(options.parent,options.reference_out)
        print(json.dumps(dict(stage='actual-R447-complete-reference',
            parent_archive=digest(options.parent),
            reference_archive=digest(options.reference_out),
            physical=family.physical,identity=family.identity)),flush=True)
    else:
        family=Family(options.parent,options.fixture_reference)
        F.fixture(family)
        print(json.dumps(dict(stage='actual-R447-complete-native-family',
            parent_archive=digest(options.parent),
            reference_archive=digest(options.fixture_reference),
            physical=family.physical,identity=family.identity,
            all_six_original_charts=True,static_mark_neighborhoods_free_in_full_solver=True,
            coefficient_digest_matches_registered_exterior=family.identity['registered_exterior'],
            whole_complete_nonlinear_convergence=False)),flush=True)


if __name__=='__main__':
    main()
