"""Use the original source sweep for the 23 non-analytic unaccepted H.1/H.2 zero-angle controls."""
import amplitude_H010_H020_registered_wall_shared_material_sources_4f20805d as original
import amplitude_H010_H020_zero_angle_preserved_curves_and_natural_origin_4f20805d as inputs

evaluate = original.shared.held.native.bind(original.evaluate,inputs=inputs)
