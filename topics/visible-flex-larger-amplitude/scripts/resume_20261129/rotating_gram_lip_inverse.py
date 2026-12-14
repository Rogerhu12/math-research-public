"""R872 actual nonunit initial Gram, two rotating meridian primitives, full shape and ordered chords."""
import numpy as np
import density_lip_inverse as original
import periodic_tail_lip_inverse as inherited
import central_height_lip_shape as control
import rotating_gram_physical_world as field
import wide_density_lip_contacts as near
import rotating_gram_central_transport as charts
import feedback_sleeve_lip_flow as flow
import travelling_cell_static_system as stencil

PeakMetric=original.PeakMetric

class Problem(original.Problem):
    def __init__(self, world, sp):
        return original.shared_problem_init(control, field, stencil, self, world, sp)

    def prepare(self, z, ref):
        return original.shared_problem_prepare(PeakMetric, charts, near, self, z, ref)

    def optimize(self,z):
        # Use the same parent optimizer. Its density-only report wrapper reads
        # the unit-trace Beam.A used before the moment representation.
        z,report=inherited.Problem.optimize(self,z)
        report["unpaid_normal_pairs"]=[max((ch.extra.facts[k] for ch in self.chords),
                  key=lambda fact:fact["maximum_inverse_normal_chord"]) for k in range(4)]
        for i,side in enumerate(report["lips"]):
            beams=[row[i].b for row in self.tiles]
            ideal=[]
            physical=[]
            for k,b in enumerate(beams):
                unit,derivative,*_=field.curve.trace_data(b.sg,b.theta)
                ideal.append(float(np.max(np.linalg.norm(derivative,axis=-1)/b.d.p)))
                speed,_,_,_,tl,_,_=charts.frame(self.js[k][i])
                physical.append(float(np.max(np.linalg.norm(tl,axis=-1)/speed)))
            side.update(minimum_physical_covariance_eigenvalue=min(b.d.physical_minimum_singular for b in beams),
                minimum_remaining_tetrahedral_margin=min(float(np.min(b.d.remaining_margin)) for b in beams),
                minimum_curvature_reserve_factor=min(float(np.min(b.d.lam)) for b in beams),
                maximum_true_transverse_curvature=max(physical),
                maximum_nodal_ideal_trace_speed_over_allocated_density=max(ideal),
                maximum_scaled_dual_norm=max(float(np.max(np.linalg.norm(b.d.c,axis=1))) for b in beams))
            shapes=[loc[i].shape.facts for loc in self.locals]
            side["full_second_form"]={k:np.max([s[k] for s in shapes],axis=0).tolist() for k in shapes[0]}
            side["minimum_normalized_sampled_signed_flow"]=min(row[i].flow_min for row in self.locals)
            side["minimum_normalized_sampled_signed_flow_unit_weight"]=min(row[i].flow_min_unit for row in self.locals)
            side["optimized_primary_ambient_flow_weight"]=16.
            side["rotating_gram_training_by_phase"]=[dict(phase=float(self.ts[k]),**row[i].transport.facts) for k,row in enumerate(self.locals)]
            side["fixed_preallocation_factor"]=1.
            side["finite_entropy_recovery_angles"]=sum(row[i].b.d.recovered_angles for row in self.tiles)
        return z,report
