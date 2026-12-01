"""Bind the actual two-endpoint derivative and its fully observed physical trial."""
from pathlib import Path
import hashlib
import json
import shutil
import zipfile

import numpy as np

base=Path(__file__).resolve().parent
root=base.parent
case=base/'period-candidate-one'
rows=[]
for name in ('ef48-period-four-grid','ef48-period-fifth-grid'):
    src=Path('/home/agent')/(name+'.log')
    dst=base/(name+'.log')
    if src.exists():shutil.copy2(src,dst)
    found=[]
    for line in dst.read_text().splitlines():
        try:row=json.loads(line)
        except ValueError:continue
        if row.get('stage') in ('actual-complete-feasibility-restoration-start',
                                'independent-complete-feasibility-restoration-field'):
            found.append(row)
    assert len(found)==1
    rows.append(found[0])
candidate=json.loads((case/'candidate.json').read_text())
reports=[json.loads((base/name).read_text().splitlines()[-1]) for name in (
    'actual-aeb64a-period-adjoint.log','actual-aeb64a-period-adjoint-small-step.log')]
observations=[]
for row in rows:
    assert row['field']==candidate['field']
    observed=row['rows'] if 'rows' in row else [row['observation']]
    m=row['material']
    checks=dict(paired=max(x['peak'] for x in observed)<=.0002,
        curvature=max(x['K'] for x in observed)<2.704,
        material=m['material_lower']>=.1848+.00003,
        value_bound=bool(np.isfinite(m['C0_bound'])),
        support=min(x['support'] for x in observed)>.373,
        geometric_offset=max(x['offset'] for x in observed)<1.8,
        radial_hole=min(x['rho_min'] for x in observed)>.4,
        diameter_search=max(x['diameter_sample'] for x in observed)<3.694,
        area=min(x['minimum_area'] for x in observed)>1e-4,
        normal_pose=max(x['normal_pose_max_debt'] for x in observed)<=1e-8,
        retained=candidate['retained_minimum']>=0)
    assert all(checks.values()),checks
    observations.append(dict(peaks=[x['peak'] for x in observed],
        points=sum(x['all_material_time_points'] for x in observed),
        P=sum(x['continuous_complementarity_sum'] for x in observed)/
            sum(x['all_material_time_points'] for x in observed),
        maximum_K=max(x['K'] for x in observed),material=m['material_lower'],
        checks=checks))
assert candidate['new_period']<candidate['old_period']
summary=dict(candidate,observations=observations,finite_difference=reports,
    accepted_for_period_objective=True,accepted_for_P_objective=False,
    scope='finite grids, free initial metric, not continuous reach or fixed metric convergence')
summary.pop('full_physical_acceptance')
summary['all_finite_physical_guards_passed']=True
(base/'period-candidate-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
paths=[base/'3f95_root_marked_period_shape_adjoint.py',base/'make_period_candidate.py',
    Path(__file__),base/'actual-aeb64a-period-adjoint.npz',
    base/'actual-aeb64a-period-adjoint.log',base/'actual-aeb64a-period-adjoint-small-step.log',
    base/'ef48-period-four-grid.log',base/'ef48-period-fifth-grid.log',
    base/'period-candidate-summary.json',case/'candidate.npz',case/'direction.npz',case/'candidate.json']
manifest=[dict(path=str(p.relative_to(base)),bytes=p.stat().st_size,
    sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in paths]
old=root/'root-complementarity/C493-continuous-higher-accepted-fields.zip'
assert hashlib.sha256(old.read_bytes()).hexdigest()=='f9a8886cd0c1823b09304f04308dc41bbf63b322958782bf71a6a26ac571dd9e'
target=base/'C493-actual-period-adjoint-and-ef48-candidate.zip'
with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
    for p in paths:z.write(p,str(p.relative_to(base)))
    z.write(old,'parent-checkpoint/'+old.name)
    z.writestr('manifest.json',json.dumps(manifest,indent=2)+'\n')
with zipfile.ZipFile(target) as z:assert z.testzip() is None
print(json.dumps(dict(path=str(target),bytes=target.stat().st_size,
    sha256=hashlib.sha256(target.read_bytes()).hexdigest(),summary={
      k:v for k,v in summary.items() if k not in ('finite_difference','observations')},
    observations=observations)))
