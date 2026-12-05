"""Checkpoint the outstanding cap comparison before the independent interior box pass."""
import json,sys
from pathlib import Path
import r939_bound_every_opposite_spindle_cap_chord_by_the_round_disk_support_and_its_certified_nonround_error as caps
import r939_check_both_signs_of_the_principal_curvature_tensor_on_whole_spindle_parameter_boxes as core


if __name__=='__main__':
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2])
    caps.main()
    initial=json.loads((out/'summary.json').read_text())
    (out/'cap-support.json').write_text(json.dumps(initial,indent=2)+'\n')
    boxes=core.run(cfg,out)
    (out/'summary.json').write_text(json.dumps(dict(cap=initial,core=boxes),indent=2)+'\n')
    print('CORE_CURVATURE_BOXES',json.dumps(boxes),flush=True)
