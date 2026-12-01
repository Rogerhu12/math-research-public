"""Freeze a discovery candidate as the complete physical parent and its own initial first form.

Factory inputs in order: original factory Python file, discovery field NPZ,
original registered reference, original registered parent, original factory inputs.
The discovery NPZ is both --reference and --parent of the subsequent fixed problem.
"""
import hashlib
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np


def module(path):
    path=Path(path)
    spec=importlib.util.spec_from_file_location(path.stem,path)
    value=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(value)
    return value


def local(name):
    return module(Path(__file__).with_name(name+'.py'))


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class Family:
    def __init__(self,space,controls,basis,reference,rate):
        self.space=space
        self.controls=controls
        self.controls.setflags(write=False)
        self.basis=basis
        self.original=reference
        self.rate=rate
        self.m=space.m
        self.identity=dict(kind='closed discovery candidate reused as physical parent',
            native_parent=space.parent.physical,source_archive=reference.definition['source_archive_sha256'],
            full_coefficients=reference.definition['full_c_sha256'],fixed_metric=reference.metric_id,
            discovery_whitening_metric=space.parent.original.metric_id,
            rotation_rate=rate,source_space=list(space.shape),source_time_domain=[0.,space.time_endpoint],
            construction_source=digest(__file__))
        self.physical=hashlib.sha256(json.dumps(self.identity,sort_keys=True,
            separators=(',',':'),allow_nan=False).encode()).hexdigest()
        # The original marker support and retained cut are material labels used
        # only for selecting observer sites. The six physical jets always include
        # the complete time-dependent discovery displacement, including there.
        for label in ('mark','collar','rf','flat','manifest','material_radial_nodes','material_angular_nodes'):
            if hasattr(space.parent,label):
                setattr(self,label,getattr(space.parent,label))

    def six(self,j,x,u,h):
        h=float(h)
        if h==0.:
            return self.original.six(j,x,u)
        if not 0.<h<=self.space.time_endpoint:
            raise ValueError('physical time outside the original discovery interval')
        x=np.atleast_1d(np.asarray(x,dtype=float))
        u=np.atleast_1d(np.asarray(u,dtype=float))
        result=np.array(self.space.parent.six(j,x,u,h),copy=True)
        angle=self.rate*h
        cosine,sine=np.cos(angle),np.sin(angle)
        rotation=np.array(((cosine,-sine,0.),(sine,cosine,0.),(0.,0.,1.)))
        time=self.space.time([h])[0]
        radial=self.space.factors(j,x)
        angular=[self.basis.angular(u-angle,self.space.modes,d) for d in range(3)]
        field=np.tensordot(time,self.controls,axes=(0,0))
        for i,(a,b) in enumerate(self.basis.JET):
            delta=np.einsum('xr,uk,rkc->xuc',radial[a],angular[b],field,optimize=True)
            result[i]+=delta@rotation.T
        return result


def load_family(source_factory,discovery_path,old_reference,old_parent,*native_inputs):
    source_factory,discovery_path,old_reference,old_parent=map(Path,
        (source_factory,discovery_path,old_reference,old_parent))
    native_inputs=list(map(Path,native_inputs))
    paths={p.resolve() for p in native_inputs}
    if old_reference.resolve() not in paths or old_parent.resolve() not in paths:
        raise ValueError('both original registered archives must occur in the original factory inputs')
    with np.load(discovery_path,allow_pickle=False) as archive:
        if str(archive['fixed_target_refinement'].item())!='false':
            raise ValueError('expected a source archive from common metric discovery')
        explicit='basis_rotation_rate' in archive.files
        rate=float(archive['basis_rotation_rate']) if explicit else 1.5
        kind=str(archive['material_witness_kind'].item()) if 'material_witness_kind' in archive.files else 'triangle'
        dims=tuple(int(archive[key]) for key in ('spans','modes','time_degree'))
        controls=archive['c'].copy()
    driver=local('3f95_root_registered_family_spacetime')
    C=driver.module('3f95_root_complete_spacetime_curvature_contacts')
    native=module(source_factory).load_family(*native_inputs)
    driver.install(C.R,old_reference,old_parent,source_factory,native_inputs,native,kind)
    # Only rebuild the original basis and its exact identity here. No grid,
    # contact search, normal matrix or solver is run during construction.
    sliced=SimpleNamespace(Grid=object)
    local('3f95_r262_corotating_spacetime').install(C,SimpleNamespace(CompleteNormal=object),sliced)
    if explicit:
        local('3f95_r262_corotating_rate').install(C,sliced,rate)
    local('3f95_r262_discover_common_metric').install(C,sliced)
    space=C.R.Space(old_reference,old_parent,*dims)
    frozen=local('3f95_r262_freeze_initial_first_form').FrozenInitialForm.from_archive(
        space,discovery_path,C.B)
    if controls.shape!=space.shape or hashlib.sha256(np.ascontiguousarray(controls,dtype='<f8').tobytes()).hexdigest()!=frozen.definition['full_c_sha256']:
        raise ValueError('full physical candidate controls differ from the archived field')
    return Family(space,controls,C.B,frozen,rate)
