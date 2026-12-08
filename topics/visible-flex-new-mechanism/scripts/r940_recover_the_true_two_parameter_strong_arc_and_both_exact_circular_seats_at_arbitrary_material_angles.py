"""Evaluate the exact nominal profile and the compact strong-arc change on arbitrary material stations."""
import ast
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

from released_waist_shoulders import _AngleFamily


def restored_gamma(root,period,cfg):
    src_dir=Path(__file__).parent
    config=dict(seat_source=str(src_dir/'seat_seed.py'),parallel_source=str(src_dir/'seat_seed.py'),
                tangent_angle_amplitude=-.08)
    source=(src_dir/'changed_waist.py').read_text()
    env=dict(Path=Path,config=config,np=np,ast=ast,solve_ivp=solve_ivp)
    text=source[source.index('seat_source ='):source.index('period = float(g')]
    exec(compile(text,str(src_dir/'changed_waist.py'),'exec'),env)
    g=env['g']
    if abs(g['P']-period)>1e-11:raise ArithmeticError('mismatched material period')
    original=_AngleFamily(period,0.,0.)
    changed=_AngleFamily(period,*cfg['waist_parameters'])
    def difference(u,d):
        z0=original.field(np.array([u]))[0][0,0];z1=changed.field(np.array([u]))[0][0,0]
        return [-2*np.cos((z0+z1)/2)*np.sin((z1-z0)/2),-2*np.sin((z0+z1)/2)*np.sin((z1-z0)/2)]
    diff=solve_ivp(difference,(0.,1.2),[0.,0.],method='DOP853',max_step=.004,
                   dense_output=True,rtol=2.3e-14,atol=2e-16)
    if not diff.success or np.max(abs(diff.y[:,-1]))>3e-13:
        raise ArithmeticError(('released waist endpoint closure',diff.y[:,-1]))
    def transform(a):
        return np.stack((a[:,0],np.zeros(len(a)),a[:,1]),axis=1)
    def gamma(s):
        xy,n,T,k,_=g['profile'](np.asarray(s))
        q=period/4
        phase=np.mod(s,period);quad=np.floor(phase/q).astype(int)%4;u=phase-quad*q
        u=np.where(quad%2,q-u,u)
        signs=np.column_stack((np.where((quad==0)|(quad==3),1.,-1.),np.where(quad<2,1.,-1.)))
        inside=u<1.2
        if np.any(inside):
            us=u[inside]
            xy[inside]+=signs[inside]*diff.sol(us).T
            th,kk=changed.field(us)
            n[inside]=signs[inside]*np.column_stack((np.cos(th[:,0]),np.sin(th[:,0])))
            T[inside]=np.column_stack((-n[inside,1],n[inside,0]))
            k[inside]=kk[:,0]
        return transform(xy),transform(T),transform(-k[:,None]*n)
    return gamma
