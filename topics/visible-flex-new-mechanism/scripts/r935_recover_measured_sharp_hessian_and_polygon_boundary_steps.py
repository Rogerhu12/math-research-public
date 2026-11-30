"""Replay the two real Cartesian spatial branches and their stationary poses from the spectral-block calculation."""
from hashlib import sha256
import json
from pathlib import PurePosixPath
from zipfile import ZipFile
import numpy as np

from r885_complete_named_scientific_operands import raw,sha
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import Basis
from r935_actual_joint_cap_and_three_coordinate_frame_steps import Preimage
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import Pose
from r935_independent_spatial_wings_and_complete_ordered_contacts import Pair
from r935_restore_the_real_open_rim_radius_return_before_spatial_spectral_steps import restore as prior


def restore(F,c,paths):
    S,budget,history,info=prior(F,c,paths[:-1]);donor=c['spectral_parent'];p=paths[-1]
    if p.stat().st_size!=donor['size'] or sha256(p.read_bytes()).hexdigest()!=donor['sha256']:
        raise ValueError('different terminal archive of the sharp Hessian and boundary-area calculation')
    with ZipFile(p) as z:
        entries=[s for s in z.namelist() if PurePosixPath(s).name=='summary.json']
        if len(entries)!=1:raise ValueError('expected one spectral-shell summary')
        a=json.loads(z.read(entries[0]))
    if (a['initial']!=sha(raw(S.tag())) or a['material']!=F.tag() or
        [len(a['accepted']),len(a['trials'])]!=donor['counts'] or
        [sum(a['calls'].values()),sum(a['costs'].values())]!=donor['charged']):
        raise ValueError('wrong spectral parent material, input, trial count or recorded cost')
    for op in a['accepted']:
        if op['previous']!=sha(raw(S.tag())):raise ValueError('different previous two-hemisphere state')
        out=[]
        for w,d in zip(S.sides,op['sides'],strict=True):
            if not np.array_equal(d['previous_cap'],w.q):raise ValueError('different fixed cap chart')
            q=np.array(d['coeff'],float);parent=w.parent
            if np.any(q):parent=Preimage(parent,Basis(d['knots'],d['angles']),q,w.basis,w.q)
            out.append(Pose(parent,w.basis,d['cap'],w.limits))
        S=Pair(*out)
        if sha(raw(S.tag()))!=op['scene']:raise ValueError('cannot restore actual Cartesian controls')
    if a['scene']!=sha(raw(S.tag())):raise ValueError('different terminal sharp-Hessian state')
    selections=[dict(name=d['trial']['name'],observed=[[v[k] for k in ('eta','curvature_ratio','squared_ball_margin','best_phase_separation')]
                                  for v in d['trial']['observed']]) for d in a['accepted']]
    held=a['held'][-1] if a['held'] else None
    if held is not None:history=[held['whole']['peak'],*history]
    watched=set()
    blocks=[] if held is None else list(held['independent_sharp_blocks'])
    for op in a['accepted']:
        for side in op['trial'].get('actual_working_grid_blocks',[]):blocks.extend(side)
    for b in blocks:
        watched.add(tuple(b['eta_location']))
        for row in b['blocks']:watched.add((row['y'],row['p']))
    precise=dict(steps=info['steps']+len(selections),scene=a['scene'],selections=selections,watchpoints=sorted(watched),
                 held_matches_current=held is not None and held['scene']==a['scene'],donor=donor,upstream=info)
    print('ACTUAL_SPECTRAL_SHELL_BEFORE_ENTIRE_SHOULDER',precise['scene'],precise['steps'],selections,
          precise['held_matches_current'],donor['charged'],flush=True)
    return S,budget,list({sha(raw(q)):q for q in history}.values()),precise
