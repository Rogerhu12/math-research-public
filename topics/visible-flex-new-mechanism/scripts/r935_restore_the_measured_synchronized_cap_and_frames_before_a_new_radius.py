"""Restore actual synchronized three-dimensional frame and stationary cap steps without changing their material or summing independent histories."""
from pathlib import PurePosixPath
from zipfile import ZipFile
from hashlib import sha256
import json
import numpy as np
from r885_complete_named_scientific_operands import raw,sha
from r935_restore_the_shared_gauss_fit_and_the_independent_cap_proposal import restore
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import Profiles,Pose
from r935_gauss_principal_pairs_and_joint_cartesian_jet_recovery import Basis
from r935_actual_joint_cap_and_three_coordinate_frame_steps import Preimage


def receive(F,c,files):
    S,bb,old,_,previous=restore(F,c,files[:6]);m=c['synchronized_parent'];path=files[6]
    if path.stat().st_size!=m['size'] or sha256(path.read_bytes()).hexdigest()!=m['sha256']:
        raise ValueError('different synchronized frame and cap archive')
    prof=Profiles(c['radial_windows']);limits=c['admissible_lift'];Z=Pose(S,prof,np.zeros(prof.count),limits)
    with ZipFile(path) as z:
        names=[p for p in z.namelist() if PurePosixPath(p).name=='summary.json']
        if len(names)!=1:raise ValueError('missing synchronized frame state')
        a=json.loads(z.read(names[0]))
    if (a['material']!=F.tag() or a['initial_scene']!=sha(raw(Z.tag())) or len(a['accepted'])!=m['accepts'] or
        len(a['trials'])!=m['trials'] or [sum(a['calls'].values()),sum(a['costs'].values())]!=m['charged']):
        raise ValueError('different observed synchronized shape or costs')
    for h in a['accepted']:
        shape=Z.parent
        if h['spatial'] is not None:
            if not np.array_equal(h['previous_cap'],Z.q):raise ValueError('different original pose before Cartesian update')
            q=np.asarray(h['spatial'],float)
            if np.any(q):shape=Preimage(shape,Basis(*h['basis']),q,prof,Z.q)
        Z=Pose(shape,prof,h['cap_q'],limits)
        if h['scene']!=sha(raw(Z.tag())):raise ValueError('different measured three-dimensional or cap step')
    if a['scene']!=sha(raw(Z.tag())):raise ValueError('different held terminal shape')
    held=a['held'][-1]
    held_current=held['scene']==a['scene']
    hist=[held['whole']['peak'],*old]
    out=dict(scene=a['scene'],archive=m,inherited_steps=45+len(a['accepted']),observed_height=a['axial'],yaw=a['yaw'],
             parent_branch=previous,last_independent_is_current=held_current,actual_changes=[dict(kind=h['trial']['method'],cap_q=h['cap_q'],
                                                        changes_spatial_spline=h['spatial'] is not None and bool(np.any(h['spatial'])))
                                                  for h in a['accepted']])
    print('MEASURED_SYNCHRONIZED_SHELL_BEFORE_THE_PHYSICAL_RADIUS_FIT',out['scene'],out['inherited_steps'],
          out['observed_height'],out['yaw'],m['charged'],flush=True)
    return Z,bb,list({sha(raw(h)):h for h in hist}.values()),out
