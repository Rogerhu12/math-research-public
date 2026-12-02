"""Derive a G6 cap rule on the archived G4 physical subintervals."""
import copy

import numpy as np
from amplitude_native_quadrature import _digest,_gauss


def cap_edges(q,w,peak):
    """Locate exact archived edges among the original peak-search nodes.

    A Gauss cell's total weight estimates its width and symmetric outer nodes
    estimate its midpoint. These estimates only select candidate archived
    endpoints. The entire G4 coordinate and weight arrays must replay bitwise.
    """
    q=np.asarray(q);w=np.asarray(w);peak=np.asarray(peak)
    if (q.ndim!=1 or w.shape!=q.shape or len(q)%4 or not len(q) or peak.ndim!=1
            or not np.isfinite(q).all() or not np.isfinite(w).all() or not np.isfinite(peak).all()
            or np.any(np.diff(q)<=0) or np.any(np.diff(peak)<=0) or np.any(w<=0)):
        raise ValueError("invalid archived cap quadrature")
    qr=q.reshape(-1,4).astype(np.longdouble)
    widths=w.reshape(-1,4).astype(np.longdouble).sum(axis=1)
    center=(qr[:,0]+qr[:,-1])*.5
    est=np.r_[center[0]-.5*widths[0],center+.5*widths]
    fixed=np.setdiff1d(peak,q,assume_unique=True)
    if not len(fixed):
        raise ValueError("missing archived cap edges")
    cand=np.array([fixed[np.argmin(abs(fixed.astype(np.longdouble)-x))] for x in est],dtype=float)
    if np.any(np.diff(cand)<=0):
        raise ValueError("could not isolate strictly increasing archived cap edges")
    qq,ww=_gauss(cand,4)
    if _digest(qq)!=_digest(q) or _digest(ww)!=_digest(w):
        raise ValueError("candidate G4 cap subintervals do not reproduce both complete axes bit for bit")
    if not np.array_equal(np.unique(np.r_[q,fixed]),peak):
        raise ValueError("archived G4 cap peak union is inconsistent")
    return cand,fixed


def derived_g6(plain_g6,restored_exact_g4):
    """Return a derived G6 plan and compact provenance after exact G4 replay."""
    a=restored_exact_g4.config;b=plain_g6.config
    if (restored_exact_g4.order!=4 or plain_g6.order!=6 or a.get("angular_rule")!="cell_gauss"
            or a.get("angular_order")!=4 or b.get("angular_order")!=6
            or any(a.get(k)!=b.get(k) for k in ("angular_rule","angular_cells","radial_common_n","peak_n_angle"))
            or a.get("radial_common_n")!=48):
        raise ValueError("only the specified same-cell G4 to G6 rule is supported")
    q4,w4=restored_exact_g4.radial["cap"];p4=restored_exact_g4.peak_q["cap"]
    meta4=restored_exact_g4.metadata()
    if [_digest(q4),_digest(w4),_digest(p4)]!=[meta4["positive_axis_sha256"]["cap_q"],
            meta4["positive_axis_sha256"]["cap_wq"],meta4["peak_axis_sha256"]["cap_q"]]:
        raise ValueError("the donor G4 arrays do not match their physical metadata")
    edges,extra=cap_edges(q4,w4,p4)
    q6,w6=_gauss(edges,6)
    out=copy.copy(plain_g6)
    out.radial=dict(plain_g6.radial,cap=(q6,w6))
    out.peak_q=dict(plain_g6.peak_q,cap=np.unique(np.r_[q6,extra]))
    out._metadata=out._make_metadata()
    md=out.metadata()
    return out,dict(method="G6 on the archived cap subintervals after exact full G4 replay",
              archived_G4_integration_sha256=meta4["integration_sha256"],archived_G4_peak_sha256=meta4["peak_rule_sha256"],
              cap_edges_sha256=_digest(edges),cap_subintervals=len(edges)-1,
              derived_G6_integration_sha256=md["integration_sha256"],derived_G6_peak_sha256=md["peak_rule_sha256"],
              scope="derived higher-order rule on the same cap edges; no archived G6 rule is asserted")


def self_test():
    edges=np.unique(np.r_[np.geomspace(1e-9,1e-5,17),np.linspace(1e-5,.295,65),.071234567,.15321,.2134])
    q,w=_gauss(edges,4)
    peak=np.unique(np.r_[q,edges,np.linspace(1e-5,.295,97)])
    got,extra=cap_edges(q,w,peak)
    assert np.array_equal(got,edges) and np.array_equal(np.unique(np.r_[q,extra]),peak)
    changed=q.copy();changed[39]=np.nextafter(changed[39],np.inf)
    try:
        cap_edges(changed,w,peak)
    except ValueError:
        pass
    else:
        raise AssertionError("a one-ULP change of the archived G4 grid was admitted")
    return dict(status="passed",scope="manufactured cap intervals",spans=len(edges)-1,one_ulp_rejected=True)


if __name__=="__main__":
    import json
    print(json.dumps(self_test()))
