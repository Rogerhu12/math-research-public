"""Recover the chosen natural complete two-wing state and only its physically needed ancestors and measured contacts."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import PurePosixPath
from zipfile import ZipFile
import numpy as np

from r885_complete_named_scientific_operands import raw,sha
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table
from r935_actual_joint_cap_and_three_coordinate_frame_steps import Preimage
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import Pose
from r935_genuine_free_cap_flux_and_two_rim_harmonic_reconstruction import RouteBasis
from r935_independent_spatial_wings_and_complete_ordered_contacts import Pair
from r935_recover_measured_sharp_hessian_and_polygon_boundary_steps import restore as spectral_parent
from r935_restore_the_actual_full_waist_support_evolution_and_its_cartesian_steps import restore as heat_parent


def restore(F,c,paths):
    mode=c['starting_family']
    if mode=='spectral shell':loader=spectral_parent
    elif mode=='waist support evolution':loader=heat_parent
    else:raise ValueError('unregistered parent family')
    S,budget,history,previous=loader(F,c,paths[:-1])
    f=paths[-1];card=c['actual_spatial_shot']
    if f.stat().st_size!=card['size'] or sha256(f.read_bytes()).hexdigest()!=card['sha256']:
        raise ValueError('natural spatial shot archive mismatch')
    with ZipFile(f) as z:
        members=z.namelist()
        def member(name):
            match=[v for v in members if PurePosixPath(v).name==name]
            if len(match)!=1:raise ValueError('missing or ambiguous spatial operand: '+name)
            return z.read(match[0])
        def table(name):
            with np.load(BytesIO(member(name)),allow_pickle=False) as d:return Table(d['y'],d['c'])
        a=json.loads(member('summary.json'))
        if (a['initial']!=sha(raw(S.tag())) or a['material']!=F.tag() or 'error' in a or
            [len(a['accepted']),len(a['trials'])]!=card['counts'] or
            [sum(a['calls'].values()),sum(a['costs'].values())]!=card['charged']):
            raise ValueError('unexpected input, natural endpoint, physical proposal count, or paid cost')
        for change in a['accepted']:
            if sha(raw(S.tag()))!=change['previous']:raise ValueError('unmatched incoming spatial world')
            sides=[]
            for side,op in zip(S.sides,change['sides'],strict=True):
                if not np.array_equal(side.q,op['previous_cap']):raise ValueError('unmatched incoming hard cap pose')
                rb=RouteBasis(op['knots'],op['angles'],[table(x) for x in op['tables']]);q=np.asarray(op['coeff'],float)
                shape=Preimage(side.parent,rb,q,side.basis,side.q) if np.any(q) else side.parent
                sides.append(Pose(shape,side.basis,op['cap'],side.limits))
            S=Pair(*sides)
            if sha(raw(S.tag()))!=change['scene']:raise ValueError('different spatial field after recovered controls')
    scene=sha(raw(S.tag()))
    if scene!=a['scene']:raise ValueError('natural spatial endpoint differs from reconstructed world')
    labels={tuple(v) for v in previous['watchpoints']};held=a.get('held',[])
    for hold in held:
        history.insert(0,hold['whole']['peak'])
        for wing in hold.get('regions',[]):
            labels.update(tuple(r['raw_label']) for r in wing)
    for move in a['accepted']:
        for wing in move['trial'].get('actual_regions',[]):labels.update(tuple(v['raw_label']) for v in wing)
    keep=held[-1] if held and held[-1]['scene']==scene else None
    retained=card['artifact'] if a.get('meshes') else a.get('retained_meshes_in_previous_archive')
    meta=dict(steps=previous['steps']+len(a['accepted']),previous=previous,donor=card,
              measured_scene=scene,watchpoints=sorted(labels),previous_paid_calls=a['calls'],
              previous_paid_exclusive_ns=a['costs'],inherited_measured_work=a.get('previous_measured_work'),
              selected_actual_proposals=[v['trial'] for v in a['accepted']],retained_mesh_reference=retained)
    print('ACTUAL_NATURAL_SPATIAL_PARENT',meta['steps'],scene,card['charged'],
          None if keep is None else [keep['whole']['peak']['metric'][0],1+keep['whole']['peak']['curvature'][0],
                                      -.01*keep['whole']['D']**2*keep['whole']['peak']['ball'][0]],flush=True)
    return S,budget,list({sha(raw(v)):v for v in history}.values()),meta,keep
