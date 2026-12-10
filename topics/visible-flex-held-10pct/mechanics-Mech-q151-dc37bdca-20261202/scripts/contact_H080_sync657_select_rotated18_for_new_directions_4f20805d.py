"""H080, fixed original 652 coordinates: change the solve for future proposals only."""
from pathlib import Path
from hashlib import sha256
import json

PRECEDING_BINDING=["scripts/contact_H080_sync657_resume_61_steps_and_initialize_the_first_unstored_ray_4f20805d.py","57819f5c3f71f1fa09fa9201d304031d9c3d4d5d6822f9fa47f12a096c259afd"]
_binding=Path(__file__).resolve().parents[1]/PRECEDING_BINDING[0]
_text=_binding.read_bytes()
if sha256(_text).hexdigest()!=PRECEDING_BINDING[1]:
    raise ValueError("Different parent execution binding")
_defs,_sep,_cli=_text.decode().partition("if __name__ == '__main__':")
if not _sep:raise ValueError('Missing entry point')
exec(compile(_defs,str(_binding),'exec'),globals())

import math
import numpy as np
from types import FunctionType
_solve_with_old_check=registered_request
PREVIOUS_POLICY=POLICY
POLICY={
  "schema": "q151-H080-657-first-rotated18-trust-solve-v1",
  "proposal": [
    "scripts/rotate_18_at_fixed_radius_in_H080_sync657_original_652_space_4f20805d.py",
    "de5726d373ec1fbc7896be2040bd3ac6bdb30f334b9137543ca9f5f80f9620f5"
  ],
  "solver": [
    "scripts/continue_H080_sync657_in_its_saved_allowed_basis_from_positive32_sources_4f20805d.py",
    "7a990c7c80e4d2ebdbf015869854705f402d55bc3aa297ebd14ff6269a073abc"
  ],
  "scaled_solver": [
    "scripts/equilibrate_coupled_ball_step_at_the_original_radius_4f20805d.py",
    "6ff2e96457bb32e32c54d78f479994c1db5a269f5c1b1bcd6456f9254bc7f6dd"
  ],
  "prior_wrapper": [
    "scripts/contact_H080_sync657_resume_61_steps_and_initialize_the_first_unstored_ray_4f20805d.py",
    "57819f5c3f71f1fa09fa9201d304031d9c3d4d5d6822f9fa47f12a096c259afd"
  ],
  "model_check": [
    "scripts/H080_sync657_exact_directional_form_4f20805d.py",
    "ef7146e3fb25e22fafb7afa01c1c1c3db033ae3b1525b4a8e9cbe676fec1af20"
  ],
  "matrix_samples": [
    "results/runs/48609275551/extension-1-H080-sync657-rotate-18-with-exact-small-products-and-original-step-check/output/H080_s657_three_models_rotated18.json",
    "4a63f9ffbc1253a55390a1fd336beeb3dec1bc2d5329d70898392e05f23940cf"
  ],
  "opening_radii": [
    0.0001,
    0.000001
  ],
  "exact_model_tolerance": 0.001,
  "actual_acceptance": "Original paired work, control, orientation and measured radius feedback; no predicted acceptance",
  "fallback": "Original shifted direction at the original radius"
}
POLICY_SCHEMA=POLICY['schema']
RAY=POLICY['proposal']
PREVIOUS=PRECEDING_BINDING
SCHEMA='q151-H080-sync657-uniform-pair-rotated18-v1'
SCOPE='Retain each original direction and paired partial; solve in the rotated block only for a new direction'
check(SOLVER==POLICY['solver'],'Different 32-point physical epoch')


def registered_request(ref):
    registration,original,prior=_solve_with_old_check(ref)
    for k in ('model_check','scaled_solver','matrix_samples'):
        signed(POLICY[k])
    return registration,original,prior


def inherited_directions(registration,prior):
    # The complete signed continuation inventory is also verified by the numerical delegate.
    folder = Path(registration['continued'][0]).parent
    table = []
    for name,n,digest in prior['inventory_pages']:
        check(Path(name).name == name and 0 < n < 100000,'Unsafe continuation page')
        body = signed([(folder/name).as_posix(),digest])
        page = json.loads(body)
        check(len(body)==n and page['schema']==delegate.SCHEMA+'/inventory-page',
              'Different continuation page')
        table.extend(page['members'])
    check(table==sorted(table) and len({r[0] for r in table})==len(table)==prior['members'] and
          sha256(encoded(table)).hexdigest()==prior['inventory_sha256'],'Different complete prior inventory')
    saved = {}
    for ref in table:
        path = Path(ref[0])
        if path.parts[:2]==('saved_basis_positive32_epoch','surface_search') and path.name=='direction.npz':
            check(len(path.parts)==4 and str(int(path.parts[2]))==path.parts[2],'Unexpected direction path')
            saved[int(path.parts[2])] = ref
    ids = sorted(saved)
    count = prior['accepted_count']
    check(count>=52 and ids and ids==list(range(48,ids[-1]+1)) and ids[-1]>=52 and
          ids[-1] in (count-1,count),'Different retained or pending direction boundary')
    wrapper = prior['execution_wrapper']['entry']
    old=prior['same_ray_epoch']
    if wrapper==PREVIOUS:
        check(old['policy']==PREVIOUS_POLICY,'Different predecessor direction policy')
        first=ids[-1]+1
    else:
        first=old['first_eligible_index']
        check(wrapper==self_ref() and old['policy']==POLICY and
              type(first) is int and 62<=first<=ids[-1]+1,'Different rotated continuation')
    return saved,dict(policy=POLICY,first_eligible_index=first,
                      first_unstored_index=ids[-1]+1,prior_execution=wrapper,
                      prior_receipt=registration['continued'],prior_inventory=prior['inventory_sha256'],
                      retained_direction_references_sha256=sha256(encoded([saved[i] for i in ids])).hexdigest(),
                      last_retained_direction=saved[ids[-1]])


def choose(H,g,incoming,first,rotated,exact,original):
    opening=POLICY['opening_radii'] if first else []
    attempts=[]
    for rad in dict.fromkeys(opening+[float(incoming)]):
        try:
            delta,info=rotated.try_step(H,g,rad)
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            attempts.append([rad,type(exc).__name__])
            continue
        if delta is None:
            attempts.append([rad,info['status']])
            continue
        meas=exact.reference_check(H,g,delta,rad,info['model_drop_Nmm'])
        direct=-float(delta@g)-.5*float(delta@(H@delta))
        if not (meas['within_closed_ball'] and meas['descent'] and direct>0 and
                meas['discrepancy_over_model_drop']<=POLICY['exact_model_tolerance'] and
                abs(direct/meas['drop_Nmm']-1.)<=POLICY['exact_model_tolerance']):
            attempts.append([rad,'original quadratic form or radius'])
            continue
        attempts.append([rad,'rotated18'])
        return delta,float(info['shift']),rad,dict(method=RAY,attempts=attempts,
            exact=meas,rotated_drop_Nmm=info['model_drop_Nmm'],direct_drop_Nmm=direct,
            rotation_defect=info['orthogonality_inf'])
    delta,shift=original(H,g,incoming)
    return delta,float(shift),incoming,dict(method=delegate.module(SOLVER).DIRECTION,
        attempts=attempts,exact=None,rotated_drop_Nmm=None,direct_drop_Nmm=None)


@contextmanager
def same_ray_context(epoch,proof):
    # Preserve the registered interface to the numerical worker. The metadata
    # explicitly identifies the new policy: this is not a same-ray extension.
    core=delegate.module(SOLVER)
    rotated=delegate.module(RAY)
    exact=delegate.module(POLICY['model_check'])
    native=epoch.inner.native
    build=native.native_method
    prior_solver=epoch.solver
    original=delegate.module(core.DIRECTION).direction
    check(prior_solver.__func__ is core.Epoch.solver and delegate.CORE==SOLVER,
          'Different original displacement search')
    old_radius=epoch.before_direction
    who=ray_origin(proof)
    first=proof['same_ray_epoch']['first_eligible_index']
    pending={}

    def before(i,x,d,v,H,radius):
        incoming=old_radius(i,x,d,v,H,radius)
        path=epoch.root/'surface_search'/str(i)/'direction.npz'
        if path.exists():
            with np.load(path,allow_pickle=False) as a:
                m=json.loads(a['metadata'].item())
                check(m['i']==i and m['x']==core.raw(x) and m['d']==core.raw(d)
                      and m['g']==core.raw(v[1]) and m['positive32_coupled_model']['radius']==m['radius'],
                      'Different saved direction')
                if i>=first:
                    proof=m['rotated_selection']
                    check(proof['incoming']==incoming and proof['selected']==m['radius'] and
                          proof['delta']==core.raw(a['delta']) and proof['opening']==(i==first),
                          'Different committed selection')
                return m['radius']
        check(i>=who['boundary'] and i>=first and not pending,'Cannot replace saved proposal')
        vec,shift,rad,tag=choose(H,v[1],incoming,i==first,rotated,exact,original)
        tag.update(issuer=who,incoming=incoming,selected=rad,opening=i==first,i=i,
                   matrix=core.raw(H),gradient=core.raw(v[1]),delta=core.raw(vec),shift=shift)
        pending.update(vector=vec,tag=tag)
        return rad

    def commit(owner,h,g,radius):
        tag=pending.pop('tag')
        vec=pending.pop('vector')
        check(owner['i']==tag['i']==epoch.coupled['i'] and owner['radius']==tag['selected']==radius
              and owner['plan']==REQUEST[1] and core.raw(h)==tag['matrix']
              and owner['g']==tag['gradient']==core.raw(g) and core.raw(vec)==tag['delta'],
              'Direction not owned by the current parent')
        return vec,tag['shift'],tag

    def model(owner,H,v,shift,tag):
        implementation=FunctionType(core.Epoch.model.__code__,
                         dict(vars(core),DIRECTION=tag['method']))
        return implementation(epoch,owner,H,v,shift)

    def ordered(path,name,edits,scope):
        check(Path(path).resolve()==(BASE/core.SEARCH[0]).resolve() and name=='solve' and
              scope['epoch'] is epoch,'Different registered original controller')
        signed(core.SEARCH)
        step='            delta,shift=direction(h,v[1],radius)'
        old=('journal.write_arrays(path,dict(owner,shift=float(shift),'
             'positive32_coupled_model=epoch.model(owner,h,delta,shift)),x=x,d=d,g=v[1],delta=delta)')
        new=('journal.write_arrays(path,dict(owner,shift=float(shift),'
             'positive32_coupled_model=selected_model(owner,h,delta,shift,selection),'
             'rotated_selection=selection),x=x,d=d,g=v[1],delta=delta)')
        extra=[(step,'            delta,shift,selection=commit_direction(owner,h,v[1],radius)'),
               (old,new)]
        return build(path,name,list(edits)+extra,
                     dict(scope,commit_direction=commit,selected_model=model))

    def configured():
        with patch.object(native,'native_method',ordered):
            return prior_solver()
    with (patch.object(epoch,'solver',configured),patch.object(epoch,'before_direction',before)):
        yield


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    for key in ('plan', 'cache', 'grid-dir', 'out'):
        cli.add_argument('--' + key, type=Path, required=True)
    cli.add_argument('--plan-sha256', required=True)
    cli.add_argument('--tile-rings', type=int, default=4)
    cli.add_argument('--minutes', type=float, default=270.)
    cli.add_argument('--kernel-cache-mib', type=float, default=0.)
    args = cli.parse_args()
    try:
        run(args)
    except Exception as exc:
        args.out.mkdir(parents=True, exist_ok=True)
        save(args.out / delegate.STOP, dict(schema=delegate.SCHEMA + '/stop',
            entry=self_ref(), numerical_delegate=DELEGATE, execution=delegate.execution(),
            type=type(exc).__name__, message=str(exc), trace=traceback.format_exc()[-8000:],
            original_accepted_prefix=48, natural_reference=None,
            actual_new_progress_requires_readback=True))
        raise
