"""Restore the actual spatial tables and cap poses retained by the preceding complete-waist support calculation."""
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
from r935_read_the_independent_spatial_hemispheres_for_the_waist_evolution import restore as donor


def restore(F,c,paths):
    S,budget,history,prior=donor(F,c,paths[:-1])
    p=paths[-1];meta=c['physical_support_parent']
    if p.stat().st_size!=meta['size'] or sha256(p.read_bytes()).hexdigest()!=meta['sha256']:
        raise ValueError('different public support-evolution archive')
    with ZipFile(p) as z:
        names=z.namelist();summaries=[x for x in names if PurePosixPath(x).name=='summary.json']
        if len(summaries)!=1:raise ValueError('expected one complete finite physical support summary')
        a=json.loads(z.read(summaries[0]))
        if (a['initial']!=sha(raw(S.tag())) or a['material']!=F.tag() or
            [len(a['accepted']),len(a['trials'])]!=meta['counts'] or
            [sum(a['calls'].values()),sum(a['costs'].values())]!=meta['charged']):
            raise ValueError('different incoming material, actual controls, trials or paid work')
        def table(path):
            match=[x for x in names if PurePosixPath(x).name==path]
            if len(match)!=1:raise ValueError('missing or ambiguous measured spatial table '+path)
            with np.load(BytesIO(z.read(match[0])),allow_pickle=False) as f:return Table(f['y'],f['c'])
        for d in a['accepted']:
            if d['previous']!=sha(raw(S.tag())):raise ValueError('unmatched incoming shell at a measured correction')
            sides=[]
            for w,op in zip(S.sides,d['sides'],strict=True):
                if not np.array_equal(w.q,op['previous_cap']):raise ValueError('different original cap position')
                b=RouteBasis(op['knots'],op['angles'],[table(x) for x in op['tables']])
                q=np.asarray(op['coeff'],float);base=w.parent
                if np.any(q):base=Preimage(base,b,q,w.basis,w.q)
                sides.append(Pose(base,w.basis,op['cap'],w.limits))
            S=Pair(*sides)
            if sha(raw(S.tag()))!=d['scene']:raise ValueError('different measured Cartesian correction or cap')
    if sha(raw(S.tag()))!=a['scene']:raise ValueError('support-evolution terminal identity mismatch')
    actual=[v['trial'] for v in a['accepted']];hold=a['held'][-1] if a['held'] else None;watch=set()
    reports=[] if hold is None else list(hold['regions'])
    if hold is not None:history=[hold['whole']['peak'],*history]
    for r in actual:reports+=r.get('actual_regions',[])
    for side in reports:
        for row in side:watch.add(tuple(row['raw_label']))
    info=dict(scene=a['scene'],donor=meta,steps=prior['steps']+len(actual),previous=prior,
              held_matches_current=hold is not None and hold['scene']==a['scene'],watchpoints=sorted(watch),
              actual_selected=[dict(method=r['method'],working=[[v[k] for k in ('eta','curvature_ratio',
                'squared_ball_margin','best_phase_separation')] for v in r['working']]) for r in actual])
    print('ACTUAL_PEAKS_AND_COSTS_OF_THE_INCOMING_COMPLETE_SUPPORT_SHELL',info['steps'],info['actual_selected'],
          info['held_matches_current'],meta['charged'],flush=True)
    return S,budget,list({sha(raw(v)):v for v in history}.values()),info
