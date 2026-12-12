from r940_price_compact_spacetime_responses_of_the_curved_volume_preserving_torus_from_the_recorded_physical_frames_and_real_tangent_checks import host,three,continuation,solve

if __name__=='__main__':
    three._GEOMETRY_CHECKS=2
    host.three=three
    host.one.ID,host.one.ZIP=continuation.ID,continuation.ZIP
    host.one.main(joint=lambda data:solve(data,completed_bank=True),only_inputs=True)
