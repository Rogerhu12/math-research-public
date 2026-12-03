"""Re-evaluate signed numeric adjacent-K comparisons using built-in booleans and the fine denominator."""
import argparse
import hashlib
import json
import math
from pathlib import Path


def check(ok,what):
    if not ok:
        raise ValueError(what)


def fine_metric(row):
    x,y=row.get('coarse'),row.get('fine')
    if x is None or y is None:
        return None
    x,y=float(x),float(y)
    check(math.isfinite(x) and math.isfinite(y),'Nonfinite compared observable')
    delta=abs(x-y)
    check(math.isclose(delta,row['absolute_difference'],rel_tol=2e-15,abs_tol=1e-30),'Stored absolute difference differs')
    return bool(delta<=.02*abs(y)) if y else None


def numeric_flags(pair,phase):
    if pair is None:
        return dict(available=False,phase_observables_2pct=None,six_and_relevant_2pct=None)
    obs=pair['observables']
    freq=['C_over_C0','torque_Nm','S_constraint_reaction_N'] if phase else []
    named={key:fine_metric(obs[key]) for key in freq}
    relevant=fine_metric(obs[pair['relevant_observable']])
    six={key:fine_metric(row) for key,row in pair['six_metrics'].items()}
    check(len(six)==6 and all(row['passes_fine_2pct']==six[key] for key,row in pair['six_metrics'].items()),
          'Signed constituent energy or strain classification differs')
    phase_pass=all(v is True for v in named.values()) if phase else None
    return dict(available=True,from_K=pair['from_K'],to_K=pair['to_K'],six_metrics=six,
                relevant_observable_2pct=relevant,phase_observables=named,
                phase_observables_2pct=phase_pass,reported_phase_observables_2pct=pair.get('phase_C_torque_S_force_all_2pct'),
                six_and_relevant_2pct=bool(all(v is True for v in six.values()) and relevant is True and
                                             pair['same_interior_control_regime']))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--input',type=Path,required=True)
    p.add_argument('--sha',required=True)
    p.add_argument('--out',type=Path,required=True)
    a=p.parse_args()
    data=a.input.read_bytes()
    digest=hashlib.sha256(data).hexdigest()
    check(digest==a.sha,'Different producer comparison document')
    original=json.loads(data)
    check(original['schema']=='q151-fixed-native-ring-branch-source-levels-v1','Unknown source branch document')
    is_phase=original['original_inputs']['C_target_mm'] is None
    rows=[numeric_flags(pair,is_phase) for pair in original['adjacent_space_comparisons']]
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(dict(source_sha256=digest,rows=rows,new_solves=0),indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
