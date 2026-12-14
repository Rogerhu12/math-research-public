"""Actual initial Gram, full normal shape, ordered chords and signed R857 field for R855."""
import numpy as np
import density_lip_inverse as original
import periodic_tail_lip_inverse as inherited
import fixed_trace_lip_shape as control
import fixed_trace_lip_world as field
import wide_density_lip_contacts as near
import fixed_trace_lip_flow as flow
import travelling_cell_static_system as stencil

PeakMetric=original.PeakMetric

class Problem(original.Problem):
    def __init__(self, world, sp):
        return control.shared_init(control, field, np, stencil, self, world, sp)

    def prepare(self, z, ref):
        return original.shared_problem_prepare_fixed(PeakMetric, flow, near, self, z, ref)

    def optimize(self,z):
        z,report=super().optimize(z)
        report["unpaid_normal_pairs"]=[max((ch.extra.facts[k] for ch in self.chords),
                  key=lambda fact:fact["maximum_inverse_normal_chord"]) for k in range(4)]
        for i,side in enumerate(report["lips"]):
            shapes=[loc[i].shape.facts for loc in self.locals]
            side["full_second_form"]={k:np.max([s[k] for s in shapes],axis=0).tolist() for k in shapes[0]}
            side["minimum_normalized_sampled_signed_flow"]=min(row[i].flow_min for row in self.locals)
            side["fixed_preallocation_factor"]=1.
            side["finite_entropy_recovery_angles"]=sum(row[i].b.d.recovered_angles for row in self.tiles)
        return z,report
