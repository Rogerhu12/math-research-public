"""Retain the material point and original nodal fields for rejected and escaping Frenet guards."""
import inspect
import json
import os
from pathlib import Path
import traceback

import numpy as np


class Trace:
    def __init__(self, dest):
        self.dest=Path(dest)
        self.dest.mkdir(exist_ok=False)
        self.count=0
        self.accepted=0
        self.bases=0
        self.mesh=None
        self.phase='initial'
        self.iteration=None
        self.alpha=None
        self.y=self.p=None

    def state(self,phase,y,p,iteration=None,alpha=None):
        self.phase,self.y,self.p,self.iteration,self.alpha=phase,y,p,iteration,alpha

    def save(self,name,y=None,p=None):
        path=self.dest/(name+'.npz')
        temp=self.dest/(name+'.tmp.npz')
        np.savez_compressed(temp,x=self.mesh,y=self.y if y is None else y,p=self.p if p is None else p)
        os.replace(temp,path)
        return path.name

    def keep_base(self):
        self.bases+=1
        name=f'base-{self.bases:03d}-{len(self.mesh)}'
        self.event(event='original_newton_base',nodes=len(self.mesh),field=self.save(name))

    def keep_accepted(self):
        self.accepted+=1
        path=self.save(f'accepted-step-{self.accepted:04d}')
        self.event(event='accepted_original_newton_step',iteration=self.iteration,alpha=self.alpha,field=path)

    def event(self,**row):
        with (self.dest/'events.jsonl').open('a') as log:
            log.write(json.dumps(row,allow_nan=False)+'\n')

    def error(self,exc,operator):
        row=dict(event='domain_guard',phase=self.phase,iteration=self.iteration,alpha=self.alpha,
                 operator=operator,error=str(exc),trace=traceback.format_exception(exc))
        trace=exc.__traceback__
        while trace:
            local=trace.tb_frame.f_locals
            if trace.tb_frame.f_code.co_name=='frame' and 'margin' in local and 's' in local:
                margin=local['margin'].real
                i,j=np.unravel_index(np.argmin(margin),margin.shape)
                row.update(physical_s=float(local['s'][i]),angle_index=int(j),angular=margin.shape[1],
                           material_angle=float(local['g']['theta'][i,j]),minimum_margin=float(margin[i,j]))
            trace=trace.tb_next
        if self.y is not None:
            self.count+=1
            row['field']=self.save(f'guard-{self.count:04d}')
        self.event(**row)


def replace(code,old,new):
    if code.count(old)!=1:raise ValueError('Different original Newton near '+old)
    return code.replace(old,new)


def install(out):
    import scipy.integrate._bvp as bvp
    import f6curve_domain_newton as domain
    trace=Trace(out)
    original_prepare=bvp.prepare_sys
    def prepare(*args,**kwargs):
        bound=inspect.signature(original_prepare).bind(*args,**kwargs).arguments
        trace.mesh=np.array(bound['x'],copy=True)
        return original_prepare(*args,**kwargs)
    bvp.prepare_sys=prepare
    rms=bvp.estimate_rms_residuals
    def observed_rms(*args,**kwargs):
        old=trace.phase
        trace.phase='five_point_rms'
        try:return rms(*args,**kwargs)
        finally:trace.phase=old
    bvp.estimate_rms_residuals=observed_rms
    # Preserve all original guards, Jacobian, search direction, merit tests and stopping rules.
    src=inspect.getsource(domain.solve_newton)
    src=replace(src,'data=evaluate(y,p);',"""trace.state('newton_base',y,p)
    trace.keep_base()
    data=evaluate(y,p);""")
    src=replace(src,'try:factor=splu(jac(y,p,ym,ff,fm,br))',"""factor=None
            trace.state('fresh_jacobian',y,p,iteration)
            try:factor=splu(jac(y,p,ym,ff,fm,br))""")
    src=replace(src,'try:\n                trial=evaluate(trial_y,trial_p);',"""trace.state('line_search_trial',trial_y,trial_p,iteration,alpha)
            try:
                trial=evaluate(trial_y,trial_p);""")
    src=replace(src,"y,p,data,step,cost,alpha=accepted;","""y,p,data,step,cost,alpha=accepted;
        trace.state('accepted_step',y,p,iteration,alpha)
        trace.keep_accepted()
        """)
    old='return y,p,False'
    src=replace(src,old,"trace.state('post_newton',y,p)\n    "+old)
    env=dict(domain.__dict__,trace=trace)
    exec(compile(src,domain.__file__+':observed','exec'),env)
    bvp.solve_newton=env['solve_newton']
    return trace


def observe_object(obj,trace):
    for name in ('fun','fun_jac','bc','bc_jac'):
        owner=getattr(obj,name)
        def observed(*args,_f=owner,_name=name,**kwargs):
            try:return _f(*args,**kwargs)
            except FloatingPointError as exc:
                trace.error(exc,_name)
                raise
        setattr(obj,name,observed)
