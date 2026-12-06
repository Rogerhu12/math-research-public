"""Use the measured H010 physical rows and archived natural border for each projected third control."""
from pathlib import Path
from unittest.mock import patch

import amplitude_five_measured_fixed_sections_projected_onto_their_own_intermediate_material_spaces_4f20805d as previous
import read_H010_fixed45_iteration80_with_original_natural_blocks_and_physical_rows_4f20805d as physical

HERE = Path(__file__).resolve()
require, radial = previous.require, previous.radial


def run(a, p, tmp):
    require(radial.sha(Path(previous.__file__)) == p['projected_reader_sha256'] and
            radial.sha(Path(physical.__file__)) == p['physical_border_reader_sha256'],
            'Different fixed-section projection or original natural border')
    original = previous.shared.document(a, p['original_request'])
    degree = p['degree']
    require(degree in (60, 90) and original['field'] == 'H010_'+str(degree)+'_i03',
            'Different H010 fixed-angle third control')
    # Use the same physical border reconstruction as the accepted 3045 fields.
    # Preserve the current entry identity for any restart of its 3009 correction.
    calculate = previous.shared.held.native.bind(previous.run, __file__=str(HERE))
    def measured_control(case, diagnostic_request, tmp0):
        return calculate(case, original, tmp0)

    replay = physical.physical.translate(physical.run, [
        ("a.out/'actual_45_material_row_replay.json'", "a.out/replay_name")],
        replay_name='actual_'+str(degree)+'_material_row_replay.json')
    with patch.object(physical.original, 'run', measured_control):
        return replay(a, previous.curve.inputs.document(a, p['row_replay']), tmp)


if __name__ == '__main__':
    previous.shared.held.native.bind(previous.shared.held.joint.main, run=run)()
