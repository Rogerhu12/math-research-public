#!/usr/bin/env python3
"""Run156 actual R1221 equal-perimeter round-tail seed and once-chosen pooled reference.
The whole physical six-jet field is unchanged from the published R1221 original.
Only this independent run's initial reference chooses E=Ebase+0.11*lambda_prime**2.
The full solver then jointly designs once and freezes one actual target.
"""
from r1221_equal_perimeter_round_tail_seed import *
import r1221_equal_perimeter_round_tail_seed as original
reference_metric=original.pooled_reference_metric
SCIENTIFIC_JOIN_STATIONS=tuple(FLAT+x for x in
    (0.,original.CLOCK_BOX,original.CLOCK_UP,original.CLOCK_UP+original.CLOCK_BOX,
     original.CLOCK_TIME-original.CLOCK_DOWN,
     original.CLOCK_TIME-original.CLOCK_DOWN+original.CLOCK_BOX,
     original.CLOCK_TIME,original.CLOCK_TIME+original.CLOCK_BOX))
CONSTANTS=dict(original.CONSTANTS,actual_clock_join_stations=SCIENTIFIC_JOIN_STATIONS,
    original_physical_input="R1221 equal-perimeter round-tail closed sphere",
    initial_reference="R1221 Ebase+0.11*lambda_prime**2; G unchanged",
    seed_diameter_strict_upper=4.28,seed_whole_phase_reach_strict_lower=0.429)
