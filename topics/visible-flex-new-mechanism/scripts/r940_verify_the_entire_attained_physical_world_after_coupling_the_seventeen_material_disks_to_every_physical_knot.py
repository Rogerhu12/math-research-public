"""Bind the accepted physical net after the seventeen material disks and verify all moving feet and time slabs."""
from pathlib import Path
import json
import numpy as np
import attained_dyadic_world_continuous_verifier as check
from selected_registered_world_after_the_material_disks import RUN,HASH,SOURCE,CHART,CHOICE

REPORT='joint_world_and_positive_clock_with_new_reference_and_harmonic_pressures.json'
NET='doubly_reconstructed_quintic_world_lowering_the_own_registered_tensor.npz'


def restore(p):
    link=json.loads((p/'bound_complete_physical_parent.json').read_text())
    d=json.loads((p/REPORT).read_text())
    if (link['run'],link['sha256'])!=(RUN,HASH) or not d['finished'] or (d['physical'],d['chart_run'],d['selected'])!=(SOURCE,CHART,CHOICE):
        raise ValueError('wrong retained registered physical return')
    k=CHOICE;row=next(x for x in d['computed'] if x['key']==k);ep=d['endpoints'][k]
    if k not in d['all_sampled'] or max(row['carried_peak'])>=1 or row['exact_overloads'] or max(d['ratios'][k])>=1 or not ep['valid']:
        raise ArithmeticError('the selected field failed its defining checks')
    with np.load(p/NET,allow_pickle=False) as z:
        if (int(z['source']),int(z['chart']),int(z['choice']))!=(SOURCE,CHART,k):raise ValueError('wrong retained coefficient array')
        K=z['controls'].copy();tk=z['times'].copy();den=int(z['denominator'])
    if den<=0 or den&(den-1) or np.max(np.abs(K))>=2**53:raise ArithmeticError('invalid dyadic world')
    print('actual registered ninth physical proposal',d['grid'],d['keys'][k],d['sampled_prices'][k],d['ratios'][k],row['carried_peak'],ep,flush=True)
    return K,tk,den,ep


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    K,tk,den,ep=restore(p)
    check.DEN=den;check.OUT=out
    check.RESULT='continuous_focal_and_double_normal_check_on_the_actual_registered_ninth_world.json'
    check.verify(K,tk,ep,RUN,HASH,['registered_physical_direction',CHOICE])


if __name__=='__main__':main()
