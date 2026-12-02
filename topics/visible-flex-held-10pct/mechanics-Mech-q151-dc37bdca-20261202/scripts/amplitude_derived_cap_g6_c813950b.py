"""Derive the single q151 G6 cap rule from the archived 20 G4 parameters."""
import copy
import hashlib
import json
from pathlib import Path

import numpy as np
from amplitude_native_quadrature import _augment, _digest, _gauss
from q151_ritz import R


DONOR = Path(__file__).resolve().parents[1] / (
    "results/amplitude_c813950b/runs/46938303361/H150-h060-P-F24-L12x16-S32-a30-native-recovery/"
    "oneoff_native_cap_parameters_c813950b_parameters.json")
DONOR_SHA256 = "024c75d9c807127d7f3f875a2eb4cef5c1845a73d8ba7239aefa327f113b218a"


def read_parameters():
    raw = DONOR.read_bytes()
    if hashlib.sha256(raw).hexdigest() != DONOR_SHA256:
        raise ValueError("the original cap parameter receipt differs")
    doc = json.loads(raw)
    if (doc["scope"] != "native_cap_rule_parameters" or doc["parameter_count"] != 20
            or not doc["full_axis_hashes_pass"] or not doc["decimal_roundtrip_pass"]):
        raise ValueError("the cap parameter receipt lacks original-worker verification")
    return doc


def cap_rule(doc):
    pole = np.asarray(doc["near_pole_edges"], dtype="<f8")
    roots = np.asarray(doc["common_cap_roots"], dtype="<f8")
    if (pole.shape != (17,) or roots.shape != (3,) or
            not np.isfinite(np.r_[pole, roots]).all() or
            np.any(np.diff(pole) <= 0) or np.any(np.diff(roots) <= 0)):
        raise ValueError("invalid original cap parameters")
    edges = _augment(np.unique(np.r_[pole, np.linspace(1e-5, R, 65)]), roots)
    peak_extra = np.r_[edges, pole, np.linspace(1e-5, R, 97)]
    q, w = _gauss(edges, 4)
    peak = np.unique(np.r_[q, peak_extra])
    m = doc["archived_metadata"]
    if ([_digest(q), _digest(w), _digest(peak)] !=
            [m["positive_axis_sha256"]["cap_q"], m["positive_axis_sha256"]["cap_wq"],
             m["peak_axis_sha256"]["cap_q"]]):
        raise ValueError("original parameters do not replay all three G4 cap axes bitwise")
    return edges, peak_extra, (q, w, peak)


def derived_g6(plain_g6, restored_exact_g4):
    """Return G6 on exactly the parameter intervals that pass original G4 replay."""
    a = restored_exact_g4.config
    b = plain_g6.config
    if (restored_exact_g4.order != 4 or plain_g6.order != 6 or a.get("angular_rule") != "cell_gauss"
            or a.get("angular_order") != 4 or b.get("angular_order") != 6
            or any(a.get(k) != b.get(k) for k in ("angular_rule", "angular_cells", "radial_common_n", "peak_n_angle"))
            or a.get("radial_common_n") != 48):
        raise ValueError("only the specified same-cell G4 to G6 rule is supported")
    doc = read_parameters()
    edges, extra, replay = cap_rule(doc)
    m = restored_exact_g4.metadata()
    if (m != doc["archived_metadata"] or any(not np.array_equal(x, y) for x, y in
            zip(replay, (*restored_exact_g4.radial["cap"], restored_exact_g4.peak_q["cap"]), strict=True))):
        raise ValueError("active G4 plan differs from the complete archived parent")
    q6, w6 = _gauss(edges, 6)
    out = copy.copy(plain_g6)
    out.radial = dict(plain_g6.radial, cap=(q6, w6))
    out.peak_q = dict(plain_g6.peak_q, cap=np.unique(np.r_[q6, extra]))
    out._metadata = out._make_metadata()
    md = out.metadata()
    return out, dict(method="G6 on original 20-parameter cap intervals after exact original G4 replay",
                     donor_sha256=DONOR_SHA256, archived_G4_integration_sha256=m["integration_sha256"],
                     archived_G4_peak_sha256=m["peak_rule_sha256"], cap_edges_sha256=_digest(edges),
                     cap_subintervals=len(edges)-1, derived_G6_integration_sha256=md["integration_sha256"],
                     derived_G6_peak_sha256=md["peak_rule_sha256"],
                     scope="derived higher-order rule on verified physical intervals")


def self_test():
    doc = read_parameters()
    edges, _, replay = cap_rule(doc)
    changed = dict(doc, common_cap_roots=list(doc["common_cap_roots"]))
    changed["common_cap_roots"][1] = float(np.nextafter(changed["common_cap_roots"][1], np.inf))
    try:
        cap_rule(changed)
    except ValueError:
        pass
    else:
        raise AssertionError("one-ULP change of the original cap law was accepted")
    q6, w6 = _gauss(edges, 6)
    if len(q6) != 6*(len(edges)-1) or not np.all(w6 > 0):
        raise ValueError("invalid derived G6 rule")
    return dict(status="passed", scope="original archived G4 cap law and derived G6 cap coordinates",
                donor_sha256=DONOR_SHA256, cap_edges_sha256=_digest(edges), spans=len(edges)-1,
                cap_G4_axis_sha256=[_digest(v) for v in replay], G6_cap_q_sha256=_digest(q6),
                G6_cap_wq_sha256=_digest(w6), one_ulp_rejected=True)


if __name__ == "__main__":
    print(json.dumps(self_test()))
