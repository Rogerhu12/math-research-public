"""Price the true initial affine diameter before the complete torus geometry and motion tests."""
import json
from pathlib import Path
from released_initial_and_moving_affine_torus import main
from actual_affine_initial_diameter import InitialGauge

if __name__=='__main__':
    record=json.loads((Path('previous')/'bound_complete_physical_parent.json').read_text())
    main(int(record['run']),InitialGauge)
