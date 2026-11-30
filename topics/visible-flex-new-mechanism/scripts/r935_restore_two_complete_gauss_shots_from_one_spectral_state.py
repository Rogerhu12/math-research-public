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


def pair(F,c,paths):
    if c['starting_family']!='spectral shell':raise ValueError('unexpected source')
    S,_,_,previous=spectral_parent(F,c,paths[:-2])
    if previous['steps']!=48:raise ValueError('expected the common measured 48-operation state')
    first=one(F,S,previous,c['actual_spatial_shot'],paths[-2])
    second=one(F,S,previous,c['other_real_gauss'],paths[-1])
    if first[1]['scene']==second[1]['scene'] or not np.array_equal(first[0].port,second[0].port):
        raise ValueError('two independent shots on the same true open waist required')
    return first,second


def one(F,S,previous,card,f):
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
    meta=dict(steps=previous['steps']+len(a['accepted']),common_initial=a['initial'],scene=scene,
              natural=card,selected=a['accepted'][0]['trial'],previous_calls=a['calls'],previous_costs=a['costs'])
    return S,meta
