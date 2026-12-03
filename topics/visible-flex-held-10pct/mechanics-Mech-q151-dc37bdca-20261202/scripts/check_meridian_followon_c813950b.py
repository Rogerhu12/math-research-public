"""Check both follow-on grid choices using the archived L48 displacement and its exact central16 injection."""
import argparse
import json
from pathlib import Path

import numpy as np

from amplitude_free_spline import _basis
from amplitude_l48_direction_c813950b import read_inputs
from amplitude_meridian_common96_c813950b import meridians
from amplitude_meridian_insert_c813950b import inject
from amplitude_native_reference_c813950b import state_sha
from locate_local16_meridian_change_c813950b import shortlist
from run_meridian_followon_c813950b import proposal
from run_meridian_local16_c813950b import digest


def check(path):
    _, _, states, _ = read_inputs(path)
    coarse, local, _ = meridians()
    x = inject(states[0], coarse, local, 64, 28)
    if state_sha(x) != "75c4309809809182d67d45224cca15baa47b15d2754e9fbab17fa01e00bbb001":
        raise ValueError("original central16 injection differs")
    t = np.unique(np.r_[np.linspace(-1, 1, 171), local])
    u = 2*np.pi*(.257+np.arange(73))/73
    def jets(nodes, v):
        mats = _basis(t, np.ones_like(t), np.zeros_like(t), u, len(nodes)-1, 64, meridian_nodes=nodes)
        return [(a @ v[:-28]).reshape(-1, 3) for a in mats]
    source = jets(local, x)
    rows = []
    for span, n in ((8, 96), (31, 192)):
        probe = np.zeros((64, 3))
        probe[span, 0] = 1.
        peak = np.zeros((2, 64, 4))
        selected = shortlist(local, probe, peak, ["Um_J"], .8)
        row, old, new = proposal(dict(candidate_meshes=[selected], parent_nodes_t=local.tolist()), .8)
        if row["common_radial_n"] != n or row["coefficients"] != 12526:
            raise ValueError("wrong common refinement grid or physical dimension")
        v = inject(x, old, new, 64, 28)
        target = jets(new, v)
        d = [float(np.max(np.linalg.norm(aa-bb, axis=1)) / max(1., np.max(np.linalg.norm(aa, axis=1))))
             for aa, bb in zip(source, target, strict=True)]
        if max(d) > 1e-10 or not np.array_equal(v[-28:], x[-28:]):
            raise ArithmeticError("nonuniform-source knot insertion failed")
        rows.append(dict(probe_span=span, mirrored_spans=row["selected_parent_span_indices"],
                         common_radial_n=n, next_coefficients=len(v), max_scaled_error_by_t_u_jet=d))
    probe = np.zeros((64, 3)); peak = np.zeros((2, 64, 4)); peak[1, 0, 0] = 1.
    pick = shortlist(local, probe, peak, ["mid_peak_pct"], .8)
    if not pick["first_or_last_polar_support_spans"] or pick["polar_preserving_nested_insertion_possible"]:
        raise ValueError("altered polar support incorrectly admitted")
    return dict(origin_artifact_sha256=digest(path), local_injection_state_sha256=state_sha(x),
                QA_source_sha256=digest(Path(__file__)), tests=rows, altered_polar_support_rejected=True,
                scope="Two manufactured marking patterns on one real archived shape. No final local16 artifact, spatial pass or physical continuation is assumed.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--original-l48-zip", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    args.out.write_text(json.dumps(check(args.original_l48_zip), indent=2)+"\n")

