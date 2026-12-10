"""One new world and material correction on the actual two-window physical field."""
import json
from pathlib import Path
import numpy as np
from flint import arb,ctx
from joint_period_physical_torus_step import main as correct,Projector,digest,report
from directed_energy_pairs import integrate,distance


RUN=48521954754
ARCHIVE='44827aa27a60f69fe8abdb652fbbd1d51e8fdec019988c4add04d383df110c17'
MEMO='disjoint_knot_gains_and_the_real_registered_tensor_on_every_changed_held_time_interval.json'
CONTROL='changed_physical_raw_spline_controls_after_disjoint_piecewise_gain_repair.npz'


class Seed:
    def __init__(self):
        self.world=None
    def __call__(self,p,K,target):
        row=json.loads((p/MEMO).read_text());data=np.load(p/CONTROL)
        binding=json.loads((p/'bound_complete_physical_parent.json').read_text())
        first=np.load(p/'new_late_compact_raw_affine_world_on_the_actual_fourth_prefix.npz')
        old=json.loads((p/'directed_marked_period_and_registered_full_tensor_of_the_late_physical_affine_change_on_prefix_four.json').read_text())
        if (old['chosen']!=0 or old['trials'][0]['gain']!=1 or old['frozen_target']!=target or str(first['target'])!=target
                or str(first['parent'])!=digest(K)):
            raise ArithmeticError(('the separate late predecessor is missing',digest(K),str(first['parent'])))
        late=K.copy();late[first['knots']]=first['selected_controls']
        if digest(late)!=str(first['world']) or not np.array_equal(late[[0,-1]],K[[0,-1]]):
            raise ArithmeticError('incorrect first compact late patch')
        if (binding['run']!=RUN or binding['sha256']!=ARCHIVE or not row['selected'] or row['parent_run']!=48507681644
                or row['frozen_target']!=target or str(data['target'])!=target or row['parent']!=digest(late)
                or str(data['parent'])!=row['parent'] or min(row['knot_levels'][j] for j in (140,328))<=0):
            raise ArithmeticError(('different selected two-window physical state',digest(late),row['parent'],str(data['parent'])))
        j=data['knots'];self.world=late.copy();self.world[j]=data['selected_controls']
        if (digest(self.world)!=row['world'] or str(data['world'])!=row['world']
                or not np.array_equal(K[[0,-1]],self.world[[0,-1]])):
            raise ArithmeticError('changed raw torus identity or endpoint')
        self.row=row
        return self.world,dict(source=binding,raw_world=row['world'],previous_world=row['parent'],fourth_prefix=digest(K),
              old_upper=row['unmodified_slab_metric_bound'],directed_periods=row['directed_new'])


def main():
    o=Path('world');p=Path('previous');seed=Seed()
    prefix=[f'accepted_full_period_step_{j:04d}' for j in range(1,5)]
    correct(prefix,continue_frozen=True,physical_seed=seed)
    record=json.loads((o/'the_full_tensor_harmonic_and_physical_contact_joint_step_on_the_actual_released_endpoint_torus.json').read_text())
    if record['physical_seed']['raw_world']!=digest(seed.world) or record['previous_world_sha']!=digest(seed.world):
        raise ArithmeticError('physical solver consumed a different saved physical surface')
    result=dict(real_parent=record['physical_seed'],held_before=record['base'],solver_choice=record['chosen'],pair_result=None)
    if record['chosen'] is not None:
        bank=np.load(o/'complete_period_informed_gram_newton_world_material_and_reduced_cone_directions.npz')
        new=Projector().world(seed.world,bank['selected_ticks'])
        if digest(new)!=str(bank['world_sha']):raise ArithmeticError('different new integrated world')
        # A changed first embedding needs its own marked harmonic matrix.
        index=([0] if not np.array_equal(new[0],seed.world[0]) else [])+[140,328]
        mats,counts=integrate([new[k] for k in index],o)
        table=dict(zip(index,mats))
        if 0 not in table:
            hist=json.loads((p/'directed_marked_period_and_registered_full_tensor_of_the_late_physical_affine_change_on_prefix_four.json').read_text())
            table[0]=list(map(arb,hist['actual_true_matrices'][0]))
        pairs=[list(map(str,distance(table[k],table[0]))) for k in (140,328)]
        result.update(candidate=digest(new),pair_result=pairs,true_matrices={str(i):list(map(str,v)) for i,v in table.items()},
                      integral_counts=counts,upper_below_old_lower=[arb(a[1]).upper()<arb(b[0]).lower() for a,b in zip(pairs,seed.row['directed_new'])])
    report(o,'world_and_material_correction_from_the_true_two_window_seed_with_both_certified_periods.json',result)
    print('true two-window world and material correction',result,flush=True)


if __name__=='__main__':main()
