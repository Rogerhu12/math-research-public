"""Read the 657-coordinate archive produced after the original frozen parent has loaded."""
import argparse
from hashlib import sha256
from pathlib import Path
from unittest.mock import patch

import contact_H080_soft_sync90_657_membrane_directions_after_loading_the_frozen_parent_4f20805d as producer
import read_H080_soft_sync90_657_middle_membrane_work_and_common_grid_4f20805d as original


HERE = Path(__file__).resolve()
ORIGINAL = HERE.with_name('read_H080_soft_sync90_657_middle_membrane_work_and_common_grid_4f20805d.py')
ORIGINAL_SHA256 = '0469c139fd57b912077f0080e10b38b6adc11523b685c316b6fe83779c8d4047'


def run(args):
    if Path(original.__file__).resolve() != ORIGINAL or sha256(ORIGINAL.read_bytes()).hexdigest() != ORIGINAL_SHA256:
        raise ValueError('Different signed 657-coordinate archive reader')
    # The original archive checks must see the actual producer and reader identities.
    with patch.object(original, 'w', producer), patch.object(original, 'HERE', HERE):
        original.run(args)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'grid-dir', 'out'):
        parser.add_argument('--' + key, type=Path, required=True)
    parser.add_argument('--plan-sha256', required=True)
    run(parser.parse_args())
