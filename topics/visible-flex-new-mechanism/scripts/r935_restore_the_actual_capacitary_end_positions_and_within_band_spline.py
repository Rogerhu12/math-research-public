"""Restore the measured free-flux cap and its clamped interior tables before releasing mirror symmetry."""
from io import BytesIO
from hashlib import sha256
from pathlib import PurePosixPath
from zipfile import ZipFile
import json
import numpy as np
from r885_complete_named_scientific_operands import raw,sha
from r935_read_the_actual_weighted_shell_before_releasing_its_cap_flux import restored
from r935_two_stationary_cap_poses_and_the_complete_marked_spatial_shell import Profiles,Pose
from r935_actual_joint_cap_and_three_coordinate_frame_steps import Preimage
from r935_cylindrical_radius_and_two_periodic_closure_equations import Table
from r935_genuine_free_cap_flux_and_two_rim_harmonic_reconstruction import RouteBasis


def receive(F,c,files):
    X,budget,history,src=restored(F,c,files[:5]);m=c['free_flux_parent'];p=files[5]
    if p.stat().st_size!=m['size'] or sha256(p.read_bytes()).hexdigest()!=m['sha256']:raise ValueError('different cap-flux archive')
    profiles=Profiles(c['radial_windows']);limits=c['admissible_lift'];W=Pose(X,profiles,np.zeros(profiles.count),limits)
    with ZipFile(p) as z:
        names=[p for p in z.namelist() if PurePosixPath(p).name=='summary.json']
        if len(names)!=1:raise ValueError('missing free-flux terminal summary')
        s=json.loads(z.read(names[0]));base=PurePosixPath(names[0]).parent
        if s['material']!=F.tag() or s['initial_scene']!=sha(raw(W.tag())) or [len(s['accepted']),len(s['trials'])]!=m['counts'] or [sum(s['calls'].values()),sum(s['costs'].values())]!=m['charged']:
            raise ValueError('different cap-flux costs or starting geometry')
        for row in s['accepted']:
            if not np.array_equal(row['previous_cap'],W.q):raise ValueError('different original cap rotation')
            q=np.asarray(row['coefficients']);inner=W.parent
            if np.any(q):
                tabs=[]
                for name in row['tables']:
                    path=PurePosixPath(name)
                    if path.is_absolute() or '..' in path.parts:raise ValueError('invalid cap-flux table path')
                    with np.load(BytesIO(z.read(str(base/path))),allow_pickle=False) as v:tabs.append(Table(v['y'],v['c']))
                inner=Preimage(inner,RouteBasis(row['basis_breaks'],row['angles'],tabs),q,profiles,W.q)
            W=Pose(inner,profiles,row['cap_q'],limits)
            if sha(raw(W.tag()))!=row['scene']:raise ValueError('different physical cap-flux trial')
    if sha(raw(W.tag()))!=s['scene']:raise ValueError('different selected terminal shell')
    prev=[h['whole']['peak'] for h in s['held'][-1:]]+history
    receipt=dict(scene=s['scene'],upstream=src,archive=m,steps=42+len(s['accepted']),height=W.lift_end,yaw=W.angle_end,
                 last_holdout_is_current=s['held'][-1]['scene']==s['scene'])
    print('RESTORED_FREE_FLUX_BEFORE_TWO_INDEPENDENT_SPATIAL_SHEETS',receipt,flush=True)
    return W,budget,list({sha(raw(v)):v for v in prev}.values()),receipt
