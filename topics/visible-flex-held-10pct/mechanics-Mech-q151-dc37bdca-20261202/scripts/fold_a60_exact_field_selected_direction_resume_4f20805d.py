"""Select a common material direction from the complete archived Cartesian G3 gradient."""
import json
from pathlib import Path
import shutil
from types import FunctionType

import numpy as np

import fold_a60_exact_field_common_material_work_4f20805d as physical


def bind(fn, **replacements):
    return FunctionType(fn.__code__, dict(fn.__globals__, **replacements), fn.__name__,
                        fn.__defaults__, fn.__closure__)


def work_magnitude(value):
    # The published G3 observation contains a JSON list of the 24 signed works.
    # All the other uses in the original control loop retain their original type.
    return np.abs(value) if isinstance(value, list) else abs(value)


def run(a, registration, tmp):
    original, sha, require = physical.original, physical.radial.sha, physical.require
    require(a.resume and sha(Path(__file__)) == registration['entry_sha256'] and
            sha(Path(physical.__file__)) == registration['old_entry_sha256'],
            'Different old or current execution entry')
    first = a.resume == registration['producer']
    run_id, attempt, case, _, _ = a.resume.split('/')
    receipt = a.base/'results/runs'/run_id/('extension-'+attempt+'-'+case)/'run.json'
    mf = json.loads(receipt.read_bytes())
    require((str(mf['run_id']), str(mf['attempt']), mf['case']) == (run_id, attempt, case),
            'Different actual run')
    members = ['G3_exact_field.npz', 'exact_field_source.json']
    if first:
        require(sha(receipt) == registration['manifest_sha256'] and mf['solver_step'] == 'failure' and
                mf['source_sha'] == registration['source_commit'] and
                mf['script_sha256'] == registration['old_entry_sha256'] and
                registration['physical_plan'][1] in mf['job']['args'] and
                all(mf['outputs'][n]['sha256']==v for n,v in registration['original_members'].items()),
                'The original selection stop or its completed source changed')
    else:
        require(mf['script_sha256']==sha(Path(__file__)) and a.plan_sha in mf['job']['args'],
                'Different previous Cartesian continuation')
        members.append('selection_execution.json')
        members += [n for n in ('trial.npz','G5_exact_field.npz') if n in mf['outputs']]
    folder, proof = original.prior.fetch.fetch_members(a,a.resume,members,tmp)
    require(proof['receipt_sha256']==sha(receipt), 'Archive belongs to another manifest')
    audit = json.loads((folder/'exact_field_source.json').read_bytes())
    require(audit['contract']==registration['physical_contract'] and
            audit['plan_sha256']==registration['physical_plan'][1] and
            audit['physical_reference']['joint_coordinates']==3745 and
            audit['physical_reference']['field_sha256']==registration['physical_x_sha256'] and
            mf['outputs']['G3_exact_field.npz']['sha256']==registration['original_members']['G3_exact_field.npz'],
            'Different field, physical plan or Cartesian G3')
    if not first:
        history = json.loads((folder/'selection_execution.json').read_bytes())
        require(history['physical_contract']==audit['contract'] and history['execution_plan_sha256']==a.plan_sha,
                'Different numerical continuation')
    with np.load(folder/'G3_exact_field.npz',allow_pickle=False) as saved:
        require(int(saved['done'])==328 and saved['gradient'].shape==(3745,) and
                physical.radial.digest(saved['gradient'])==registration['gradient_sha256'] and
                np.all(np.isfinite(saved['gradient'])), 'Incomplete original Cartesian gradient')
    for name in members:
        if name.endswith('.npz'):
            shutil.copyfile(folder/name,a.out/name)
    physical.original.cp.atomic_json(a.out/'selection_execution.json',dict(
        execution_plan_sha256=a.plan_sha,execution_entry_sha256=sha(Path(__file__)),
        old_execution_entry_sha256=registration['old_entry_sha256'],incoming_producer=a.resume,
        physical_contract=audit['contract'],physical_parameter=registration['physical_plan'],
        source_archive=proof,original_G3_complete_blocks=328))
    def source_read(args,state,model,y,rule,direction,contract):
        if rule.meta['order']==3:
            # The old source signature also binds its Cartesian field, its fixed
            # chart and its complete numerical meridian and azimuth rules.
            with np.load(args.out/'G3_exact_field.npz',allow_pickle=False) as saved:
                require(str(saved['contract'])==contract, 'Current physical source differs from archived G3')
        values, record = physical.integrate(args,state,model,y,rule,direction,contract)
        if rule.meta['order']==3:
            require(record['restored']==record['completed']==328, 'Original G3 was recomputed')
        return values, record
    a.resume = None
    a.plan, a.plan_sha = registration['physical_plan']
    p = original.signed(a.base,a.plan,a.plan_sha)
    bind(physical.run,abs=work_magnitude,integrate=source_read)(a,p,tmp)


if __name__=='__main__':
    bind(physical.main,run=run)()
