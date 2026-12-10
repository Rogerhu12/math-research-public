"""Verify the original F51 field, atomic work, timing and the actual sixty-minute stage boundary."""
import argparse
from pathlib import Path
from types import FunctionType

import contact_H080_neighbour_registered_coordinate_inputs_4f20805d as io

HERE = Path(__file__).resolve()
PHYSICAL = ["scripts/contact_H060_F51_continue_committed_paired_work_in_sixty_minute_stages_4f20805d.py","14b42aac4e0e3590475823864b7195632b3ecb9f28648811eff0eb25ab686077"]
READER = ['scripts/read_H060_F51_original_atomic_material_stages_with_spline_value_reuse_4f20805d.py',
          'f51bebf9d1d70cb5ef650aba9eb483253a3c547a21115ee1c58b8b0a0f1e74cf']


def run(a):
    reader = io.module(READER)
    # The delegated stage audit obtains policy and temporal limits from the actual physical entry.
    return FunctionType(reader.run.__code__, dict(reader.run.__globals__, HERE=HERE, PHYSICAL=PHYSICAL))(a)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('plan','grid-dir','out'):
        parser.add_argument('--'+name, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
