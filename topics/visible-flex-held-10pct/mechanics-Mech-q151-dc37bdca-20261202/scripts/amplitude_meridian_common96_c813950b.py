"""N96 common positive cells with all archived N48 cap edges retained bitwise."""
import copy
from pathlib import Path

import numpy as np
from scipy.optimize import brentq

from amplitude_derived_cap_g6_c813950b import cap_rule,read_parameters
from amplitude_native_quadrature import NativeQuadrature,_augment,_gauss
from amplitude_free_spline import _arc
from q151_ritz import DC,HALF,R


def meridians():
    grid=np.linspace(-1.,1.,97)
    coarse=np.linspace(-1.,1.,49)
    if not np.array_equal(coarse,grid[::2]):
        raise ValueError("N96 does not retain the exact 49 old breaks")
    added=grid[2*np.arange(16,32)+1]
    return coarse, np.sort(np.r_[coarse,added]), added


def cap_additions():
    # Each archived N48 cap boundary already contains both material hemispheres.
    # Interleave the odd N96 depths before the cap-to-shoulder seam.
    ds=2*HALF*np.arange(1,96,2)/96.
    return np.array([brentq(lambda q:_arc(q)-d,0.,R) for d in ds if 1e-12<d<DC-1e-12])


def make_plans(geom,parent,spec):
    doc=read_parameters()
    parent_edges,old_peak,old_cap=cap_rule(doc)
    old_cfg={k:parent["rule"][k] for k in ("angular_rule","angular_cells","angular_order","radial_common_n","peak_n_angle")}
    old=NativeQuadrature(geom,4,256,old_cfg)
    old.radial=dict(old.radial,cap=old_cap[:2]);old.peak_q=dict(old.peak_q,cap=old_cap[2])
    if old._make_metadata()!=parent:
        raise ValueError("canonical N48 positive and peak axes failed reconstruction")
    adds=np.asarray(spec["new_cap_roots_model"],dtype="<f8")
    fresh=cap_additions()
    if adds.shape!=(3,) or fresh.shape!=adds.shape or max(abs(adds-fresh))>2e-12:
        raise ValueError("additional N96 cap cuts do not solve the archived meridian arc law")
    edges=_augment(parent_edges,adds)
    if len(edges)!=len(parent_edges)+3 or not np.isin(parent_edges,edges).all():
        raise ValueError("one of the original cap edges was lost")
    plans={}
    for order,peaks in ((4,512),(6,512),(4,1024)):
        cfg=dict(old_cfg,radial_common_n=96,angular_order=order,peak_n_angle=peaks)
        p=NativeQuadrature(geom,order,64*order,cfg)
        q,w=_gauss(edges,order)
        p.radial=dict(p.radial,cap=(q,w))
        p.peak_q=dict(p.peak_q,cap=np.unique(np.r_[q,edges,old_peak]))
        p._metadata=p._make_metadata()
        key=f"G{order}_peak{peaks}"
        exp=spec.get("expected_grids",{}).get(key)
        if exp and (p.metadata()["integration_sha256"]!=exp["integration_sha256"] or
                    p.metadata()["peak_rule_sha256"]!=exp["peak_rule_sha256"]):
            raise ValueError("new common positive or peak axes differ from their frozen hashes")
        plans[(order,peaks)]=p
    return plans


def install(plans):
    import amplitude_native_quadrature as module
    class FixedN96:
        def __new__(cls,geom,radial_order,n_angle,config):
            if config is None:
                raise ValueError("the local refinement requires the explicit N96 common rule")
            plan=plans[(radial_order,config["peak_n_angle"])]
            if (n_angle!=64*radial_order or any(config.get(k)!=v for k,v in plan.config.items()
                        if k not in ("radial_order","peak_angular_rule"))):
                raise ValueError("a consumer requested a different physical integration rule")
            return plan
    # Install before importing the original-span gradient, reference and tangent.
    import sys
    for name in ("amplitude_readback","amplitude_native_reference_c813950b","amplitude_native_tangent",
                 "amplitude_l48_zero_pilot_c813950b"):
        loaded=sys.modules.get(name)
        if loaded is not None and hasattr(loaded,"NativeQuadrature"):
            if loaded.NativeQuadrature is not NativeQuadrature:
                raise ValueError("another rule has already been installed")
            loaded.NativeQuadrature=FixedN96
    module.NativeQuadrature=FixedN96
