"""Read-only coordinates and state provenance for archived polar-shell fields.

evaluation_design is the production six-jet implementation. This view constructs
neither the compact equilibrium matrix nor a reference stiffness or constraint solve.
"""
from pathlib import Path

import numpy as np

from amplitude_free_spline import D, N_EXTRA, FreeShell
from amplitude_native_quadrature import NativeQuadrature
from q151_geometry import Q151Geometry
from run_amplitude import sha

INPUTS = {"15391484434/tensor.npz","15391678210/cap-field.npz","joined/cartesian-cap-basis.npz"}


class SavedField:
    evaluation_design = FreeShell.evaluation_design

    def __init__(self, geometry, size, mesh):
        self.geometry = geometry
        self.size = size
        self.n_meridian = n = mesh["n_meridian"]
        self.n_angular = m = mesh["n_angular"]
        self.family_order = k = mesh.get("family_order",0)
        self.frame = mesh.get("frame")
        if (size not in ("H150","D150") or self.frame!="polar_caps" or
                any(type(value) is not int for value in (n,m,k)) or n<4 or m<6 or k<0 or k%2):
            raise ValueError("Unsupported saved shell dimensions, phase enrichment or frame")
        self.length = 150/(float(geometry.height) if size=="H150" else D)
        self.n_extra = k+4 if k else N_EXTRA
        self.n = 3*((n-1)*m+6)+self.n_extra
        family = f"cyl-even-through-{k}-v1" if k else "sampled-phase-v3"
        self.basis_signature = f"polar-cubic-v1/{n}x{m}/{family}/polar-caps-v1"
        cap_angles = mesh.get("gauge_n_angle") or max(256,8*m)
        ring_angles = mesh.get("control_n_angle") or max(256,16*m)
        self.control_signature = f"polar_caps/cap{cap_angles}/ring{ring_angles}"

    @classmethod
    def from_receipt(cls, cache, receipt):
        hashes = receipt["input_sha256"]
        if set(hashes)!=INPUTS or any(sha(cache/key)!=value for key,value in hashes.items()):
            raise ValueError("Original three geometry input hashes differ from the receipt")
        return cls(Q151Geometry.from_cache(cache),receipt["size"],receipt["mesh"])

    def quadrature(self, receipt):
        cfg = receipt["parameters"]
        return NativeQuadrature(self.geometry,cfg["readback_gauss"],cfg["readback_n_angle"],cfg["native_quadrature"])

    def coefficients(self, row, directory, grid_sha):
        state = row["state"]
        name = state["file"]
        if name!=Path(name).name or not name:
            raise ValueError("Invalid coefficient filename")
        path = directory/name
        if (sha(path)!=state["sha256"] or state["coefficients"]!=self.n or
                row["basis_signature"]!=self.basis_signature or row["control_signature"]!=self.control_signature):
            raise ValueError(f"Saved coefficient SHA, basis or controls differ: {path}")
        x = np.load(path,allow_pickle=False)
        if x.shape!=(self.n,) or not np.isfinite(x).all():
            raise ValueError(f"Wrong coefficient shape or nonfinite entry: {path}")
        native,polish = row.get("native_readback") or {},row.get("native_polish") or {}
        if native and (native.get("native_quadrature_identity")!=grid_sha or native.get("state_sha256")!=state["sha256"]):
            raise ValueError("Archived native grid or state differs")
        if polish and (not native or polish.get("state_sha256")!=state["sha256"]):
            raise ValueError("Native correction and readback reference different coefficients")
        return x
