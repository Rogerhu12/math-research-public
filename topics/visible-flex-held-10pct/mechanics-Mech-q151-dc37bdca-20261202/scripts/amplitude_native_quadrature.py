"""Common physical-coordinate integration and zero-weight extrema grids for q151."""
import hashlib
from pathlib import Path

import numpy as np
from scipy.optimize import brentq
from scipy.special import roots_legendre

from amplitude_free_spline import _arc
from phase_mechanics import quadrature
from q151_ritz import DC, HALF, L, R


def _digest(values):
    return hashlib.sha256(np.ascontiguousarray(values,dtype="<f8").tobytes()).hexdigest()


def _combine(hashes):
    return hashlib.sha256("\n".join(hashes).encode("ascii")).hexdigest()


def _augment(edges,extra):
    # All source knots survive bit for bit. Only new knots within a few ULP
    # of existing edges are identified (e.g. the two mirrored radial charts).
    initial = np.sort(np.unique(np.asarray(edges,dtype=float)))
    kept = list(initial)
    for x in sorted(float(v) for v in extra if initial[0]<v<initial[-1]):
        if min(abs(x-y) for y in kept)>16*np.finfo(float).eps*max(1.,abs(x)):
            kept.append(x)
    return np.asarray(sorted(kept))


def _gauss(edges,order):
    nodes,weights = roots_legendre(order)
    mid = .5*(edges[1:]+edges[:-1])
    half = .5*np.diff(edges)
    return (mid[:,None]+half[:,None]*nodes).ravel(),(half[:,None]*weights).ravel()


def _positive_int(value,name):
    if isinstance(value,bool) or not isinstance(value,(int,np.integer)) or value<1:
        raise ValueError(f"{name} must be a positive integer")
    return int(value)


class NativeQuadrature:
    """Make a model-independent reproducible integration rule in material coordinates.

    integration(chart,side) returns 1-D q,wq,u,wu for positive weights only.
    peak_search(chart,side) returns independent 1-D q,u for a zero-weight
    tensor-product sampling grid. No area factors are included in either axis.
    """
    def __init__(self,geom,radial_order,n_angle,config=None):
        self.order = _positive_int(radial_order,"radial_order")
        self.radial = {}
        self.peak_q = {}
        legacy_cap_peak = np.r_[np.geomspace(1e-9,1e-5,17),np.linspace(1e-5,geom.R,97)]
        if config is None:
            n = _positive_int(n_angle,"n_angle")
            self.u = 2*np.pi*np.arange(n)/n
            self.wu = np.full(n,2*np.pi/n)
            self.peak_u = self.u
            self.config = dict(angular_rule="uniform_legacy",angular_n=n,radial_order=self.order,
                               peak_angular_rule="same_uniform",peak_n_angle=n)
            for chart in ("shoulder","cap"):
                self.radial[chart] = quadrature(geom,chart,self.order)
                added = geom.data["knots"] if chart=="shoulder" else legacy_cap_peak
                self.peak_q[chart] = np.r_[self.radial[chart][0],added]
        else:
            required = {"angular_rule","angular_cells","angular_order","radial_common_n","peak_n_angle"}
            if required!=set(config) or config["angular_rule"]!="cell_gauss":
                raise ValueError("Provide angular_rule=cell_gauss, angular_cells, angular_order, radial_common_n, peak_n_angle")
            cells = _positive_int(config["angular_cells"],"angular_cells")
            ang_order = _positive_int(config["angular_order"],"angular_order")
            radial_n = _positive_int(config["radial_common_n"],"radial_common_n")
            peak_n = _positive_int(config["peak_n_angle"],"peak_n_angle")
            self.u,self.wu = _gauss(np.linspace(0.,2*np.pi,cells+1),ang_order)
            self.peak_u = 2*np.pi*np.arange(peak_n)/peak_n
            self.config = dict(config,radial_order=self.order,peak_angular_rule="uniform")
            # t=q/HALF on the upper shoulder, t=1-l_pole/HALF on its cap.
            # Reflection gives the negative-side t. Union both sides for an
            # identical physical grid and include fitting-law transitions.
            t = np.unique(np.abs(np.linspace(-1.,1.,radial_n+1)))
            shoulder_q = HALF*t
            arc_distance = HALF*(1.-t)
            cap_extra = [brentq(lambda q:_arc(q)-d,0.,R)
                         for d in arc_distance if 1e-12<d<DC-1e-12]
            native = np.asarray(geom.data["knots"],dtype=float)
            shoulder = _augment(native,np.r_[shoulder_q,geom.data["lift_width"],.75*L])
            cap_source = np.unique(np.r_[np.geomspace(1e-9,1e-5,17),np.linspace(1e-5,geom.R,65)])
            cap = _augment(cap_source,cap_extra)
            for chart,edges in (("shoulder",shoulder),("cap",cap)):
                self.radial[chart] = _gauss(edges,self.order)
                extra = edges if chart=="shoulder" else np.r_[edges,legacy_cap_peak]
                self.peak_q[chart] = np.unique(np.r_[self.radial[chart][0],extra])
        self._metadata = self._make_metadata()

    def integration(self,chart,side):
        if side not in (-1,1):
            raise ValueError("side must be -1 or 1")
        q,w = self.radial[chart]
        return q,w,self.u,self.wu

    def peak_search(self,chart,side):
        if side not in (-1,1):
            raise ValueError("side must be -1 or 1")
        return self.peak_q[chart],self.peak_u

    def _make_metadata(self):
        axes = {"u":_digest(self.u),"wu":_digest(self.wu)}
        peaks = {"u":_digest(self.peak_u)}
        for chart in ("shoulder","cap"):
            q,w = self.radial[chart]
            axes[chart+"_q"],axes[chart+"_wq"] = _digest(q),_digest(w)
            peaks[chart+"_q"] = _digest(self.peak_q[chart])
        return dict(rule=self.config,source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                    integration_sha256=_combine([k+":"+v for k,v in sorted(axes.items())]),
                    positive_axis_sha256=axes,peak_rule_sha256=_combine([k+":"+v for k,v in sorted(peaks.items())]),
                    peak_axis_sha256=peaks,positive_angles=len(self.u),peak_angles=len(self.peak_u),
                    radial_points={k:len(v[0]) for k,v in self.radial.items()},
                    cap_lower_radius_model=1e-9,hash_encoding="contiguous little-endian float64 axes")

    def metadata(self):
        return self._metadata.copy()
