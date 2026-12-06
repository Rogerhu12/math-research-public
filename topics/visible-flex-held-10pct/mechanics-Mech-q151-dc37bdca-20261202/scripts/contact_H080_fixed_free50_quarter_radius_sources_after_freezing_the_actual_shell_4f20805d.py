"""Load the 50-degree peak windows only after the original K36 material model is frozen."""
import argparse
import json
from pathlib import Path
import traceback

import contact_H080_fixed_free50_measured_membrane_quarter_radius_and_independent_sources_4f20805d as original


HERE = Path(__file__).resolve()


def run(a):
    original.check(original.digest(a.plan)==a.plan_sha256,'Different quarter-radius request')
    p=json.loads(a.plan.read_bytes())
    original.check(original.digest(original.__file__)==p['quarter_radius_operator'] and
                   p['plan_path']=='parameters/'+HERE.stem+'.json','Different quarter-radius source solver')
    import_windows='    from contact_H040_strain_peak_material_windows_4f20805d import PeakWindows'
    import_recovery='    import contact_H040_soft_free270_three_measured_peaks_next_displacement_space_4f20805d as restart'
    restore='    prior.FunctionType(restart.restore.__code__,dict(restart.restore.__globals__,HERE=HERE))(a,p)'
    replay='    def replay(child_args,old_plan,source,ctrl,high,contract,guard,base_contact):'
    # The measured K32/K36 producer checks loaded_sources before invoking this material callback.
    # Its physics modules and both source operators are now bound to the signed original checkout.
    frozen_replay=replay+'\n'+'\n'.join('    '+line for line in (import_windows,import_recovery,restore))
    from types import FunctionType
    step=original.next_space
    rebound=FunctionType(step.__code__,dict(step.__globals__,HERE=HERE),step.__name__,step.__defaults__,step.__closure__)
    execute=original.translated(original.run,'quarter_radius_after_geometry_freeze',[
        (import_windows+'\n',''),(import_recovery+'\n',''),(restore+'\n',''),(replay,frozen_replay)],HERE=HERE,next_space=rebound)
    return execute(a)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    for k in ('plan','cache','grid-dir','out'):cli.add_argument('--'+k,type=Path,required=True)
    cli.add_argument('--plan-sha256',required=True);cli.add_argument('--resume',type=Path);cli.add_argument('--resume-sha256')
    cli.add_argument('--minutes',type=float,default=268.);cli.add_argument('--tile-rings',type=int,default=4)
    cli.add_argument('--kernel-cache-mib',type=float,default=12000.)
    a=cli.parse_args()
    try:raise SystemExit(run(a))
    except Exception as error:
        a.out.mkdir(parents=True,exist_ok=True)
        original.save(a.out/'failure_frozen_quarter_radius.json',dict(type=type(error).__name__,error=str(error),
                      trace=traceback.format_exc()[-5500:]))
        raise
