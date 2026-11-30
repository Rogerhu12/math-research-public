"""Restore the actual independently modified upper and lower annuli, their waist, and both measured stationary caps."""
from hashlib import sha256
import json
from pathlib import PurePosixPath
from zipfile import ZipFile
import numpy as np
from r885_complete_named_scientific_operands import raw,sha
from r935_restore_the_actual_capacitary_end_positions_and_within_band_spline import receive
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import Pose
from r935_actual_joint_cap_and_three_coordinate_frame_steps import Preimage
from r935_compact_local_planes_and_spatially_integrable_area_fields import Atlas
from r935_independent_spatial_wings_and_complete_ordered_contacts import Pair


def restore(F,c,files):
    X,budget,history,src=receive(F,c,files[:6]);S=Pair(X,X);m=c['two_wing_parent'];p=files[-1]
    if p.stat().st_size!=m['size'] or sha256(p.read_bytes()).hexdigest()!=m['sha256']:raise ValueError('different independent-wing archive')
    with ZipFile(p) as z:
        names=[f for f in z.namelist() if PurePosixPath(f).name=='summary.json']
        if len(names)!=1:raise ValueError('expected the final asymmetric summary')
        a=json.loads(z.read(names[0]))
    if (a['initial']!=sha(raw(S.tag())) or a['material']!=F.tag() or
        [len(a['accepted']),len(a['trials'])]!=m['counts'] or [sum(a['calls'].values()),sum(a['costs'].values())]!=m['charged']):
        raise ValueError('different beginning, steps or costs in the asymmetric archive')
    for step in a['accepted']:
        if step['previous']!=sha(raw(S.tag())):raise ValueError('wrong previous two-wing geometry')
        sides=[]
        for W,h in zip(S.sides,step['sides'],strict=True):
            if not np.array_equal(W.q,h['previous_cap']):raise ValueError('different registered physical cap pose')
            co=np.asarray(h['coeff']);inner=W.parent
            if np.any(co):inner=Preimage(inner,Atlas(h['knots'],h['angles'],h['charts']),co,W.basis,W.q)
            sides.append(Pose(inner,W.basis,h['cap'],W.limits))
        S=Pair(*sides)
        if step['scene']!=sha(raw(S.tag())):raise ValueError('cannot reproduce a two-sided spatial change')
    if a['scene']!=sha(raw(S.tag())):raise ValueError('different terminal state of the two wings')
    held=a['held'][-1]
    trial=a['accepted'][-1]['trial'] if a['accepted'] else None
    info=None if trial is None else dict(name=trial['name'],fraction=trial['fraction'],scores=trial['scores'],
            selected_grids=[[r[k] for k in ('eta','curvature_ratio','squared_ball_margin','best_phase_separation')] for r in trial['observed']])
    print('RECOVERED_MEASURED_TWO_WING_PARENT',a['scene'],a['two_poses'],info,held['scene']==a['scene'],
          a.get('terminal_error'),m['charged'],flush=True)
    h=[held['whole']['peak']]+history
    return S,budget,list({sha(raw(v)):v for v in h}.values()),dict(scene=a['scene'],upstream=src,parent=m,
          current_held=a['held'][-1]['scene']==a['scene'],steps=src['steps']+len(a['accepted']))
