"""Restore the five nonzero physical updates accepted after the public twelve-step R937 shape."""
import hashlib,io,json
from functools import lru_cache
import numpy as np
from scipy.interpolate import BSpline,PPoly
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import checked,member
from r937_whole_cartesian_minimax_steps_from_five_global_updates import restart
from r937_global_compatible_projection_of_material_tangent_frames import Surface
from r937_release_the_two_cartesian_sides_in_material_arclength import PositiveMeridian,LEFT,HIGH

OFFICIAL='4f0d8140dd02255fde9fcf58c84b97246c40c7ca7b6518f9b8bb39d8e9ca120f'
ACCEPTS=[[[.045,.25]],[[.012,.0625],[.045,.03125],[.045,.5],[.045,.125]]]


def stages(path):
    out=[]
    with checked(path,OFFICIAL) as z:
        raw=member(z,'summary.json');s=json.loads(raw)
        if not s['complete'] or s.get('error') or len(s['levels'])!=2:raise ValueError('incomplete actual minimax process')
        for (nr,na),level,chosen in zip(((18,26),(24,32)),s['levels'],ACCEPTS,strict=True):
            if level['level']!=[nr,na,5] or [r['chosen'] for r in level['steps'] if r['chosen'] is not None]!=chosen:
                raise ValueError('different five additional accepted spatial controls')
            raw=member(z,f'current-{nr}-{na}.npz')
            with np.load(io.BytesIO(raw),allow_pickle=False) as f:state={k:f[k].copy() for k in f.files}
            if int(state['angular_count'])!=na or not np.isfinite(state['q']).all() or not np.any(state['q']):
                raise ValueError('invalid actual minimax shape')
            out.append((state,dict(run=46337777503,level=[nr,na],chosen=chosen,
                                   member_sha256=hashlib.sha256(raw).hexdigest())))
    return out


def actual(a,cap):
    f,old=restart(a,cap);new=stages(a.seventeen)
    for st,rec in new:
        c=object.__new__(PositiveMeridian);c.nodes=st['nodes'];c.left,c.right=c.nodes[[0,-1]]
        c.speed=PPoly(st['speed_hermite'],c.nodes,extrapolate=False)
        c.primitive=c.speed.antiderivative();c.origin=c.primitive(c.left)
        c.total=float(c.primitive(c.right)-c.origin)
        k=st['knots'];n=len(k)-4;c.columns=BSpline(k,np.eye(n)[:,3:-3],3,axis=0,extrapolate=False);c.n=n-6
        if c.left!=LEFT or c.right!=HIGH or c.total<=0 or np.any(c.speed(c.nodes)<=0):raise ValueError('different material arclength')
        f=Surface(f,c,int(st['angular_count']),st['q'])
    return f,old+[r for _,r in new]
