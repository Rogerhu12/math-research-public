"""Run the same moving exact-foot and full-space-time checks on the actual selected successor only."""
from pathlib import Path
import json
import numpy as np
import attained_dyadic_world_continuous_verifier as check
from selected_physical_object_and_expected_parent import ID,ZIP,PARENT,REPORT,CHOICES


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    bound=json.loads((p/'bound_complete_physical_parent.json').read_text());data=json.loads((p/REPORT).read_text())
    if (bound['run'],bound['sha256'])!=(ID,ZIP) or not (data['finished'] or data.get('closed_checkpoint')) or data['source']!=PARENT:
        raise ValueError('different physical return')
    selection=None
    for key,name in CHOICES:
        if data[key] is not None:
            selection=int(data[key]);break
    if selection is None:raise ValueError('no accepted different world to verify')
    if not data['finished'] and selection not in data['evaluated']:raise ValueError('the chosen trial was not completely evaluated')
    entry=data['trials'][selection]
    if not entry['endpoint']['valid'] or max(entry['geometry'])>=1:raise ValueError('invalid attained choice')
    with np.load(p/name,allow_pickle=False) as z:
        if int(z['source'])!=PARENT or int(z['choice'])!=selection or str(z['ref'])!=data['reference']:raise ValueError('different saved physical array')
        K=z['controls'].astype(np.int64);tk=z['times'].copy();den=int(z['denominator'])
    if den<=0 or den&(den-1):raise ValueError('coefficients are not dyadic')
    print('own initial diameter, signed witnesses and unmarked chord',entry['endpoint'],flush=True)
    check.DEN=den;check.OUT=out
    check.RESULT='continuous_focal_and_double_normal_check_on_the_selected_endpoint_released_world.json'
    check.verify(K,tk,entry['endpoint'],ID,ZIP,[key,selection])


if __name__=='__main__':main()
