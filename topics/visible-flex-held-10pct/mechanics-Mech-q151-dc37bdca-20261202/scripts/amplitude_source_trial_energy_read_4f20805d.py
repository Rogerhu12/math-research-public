"""Read the original block energy before computing an unused rejected-trial gradient."""
import ast
import builtins
from pathlib import Path
import time

import numpy as np

import amplitude_actual_corrector_numeric_resume_4f20805d as numeric
from amplitude_archived_canonical_material_frame_4f20805d import bind, proxy
from free_shell_4f20805d import FreeShell


def adapter(a):
    stats=dict(energy_only_sweeps=0,ordinary_trial_gradients=0,omitted_rejected_gradients=0,
               exact_energy_comparisons=0,energy_only_seconds=0.,ordinary_trial_seconds=0.,queries={})
    status={}

    def save():
        try:
            numeric.radial.save(a.out/'source_trial_energy_read.json',stats)
        except OSError:
            pass

    def ordinary(q,x):
        begin=time.monotonic()
        try:
            return q.energy_gradient(x)
        finally:
            stats['ordinary_trial_gradients']+=1
            stats['ordinary_trial_seconds']+=time.monotonic()-begin

    def read(q,z,E,t,slope):
        identity=(type(q).__module__,type(q).__name__,getattr(q,'contract',None))
        supported=identity[:2] in (('amplitude_joint_material_half_read_4f20805d','CheckedRule'),
                                    ('amplitude_H010_measured_chord_column_4f20805d','Source'))
        if not supported or status.get(identity) is False:
            return ordinary(q,z)
        initial=identity not in status
        scalar=0.
        start=time.monotonic()
        for block,_,_ in q.blocks():
            if time.monotonic()>=a.deadline:
                raise TimeoutError('Saved the accepted iterate before an unfinished source energy trial')
            if getattr(block.energy_gradient,'__func__',None) is not FreeShell.energy_gradient:
                status[identity]=False
                stats['queries'][str(identity)]='ordinary gradient for an unrecognized block'
                return ordinary(q,z)
            y=block.jets(z)
            _,_,e,k=block.forms_at(y)
            wm=block.s.invariant(e,block.Cm)[0]
            wb=block.s.invariant(k,block.Cb)[0]
            scalar+=float(wm.sum()+wb.sum())
        stats['energy_only_sweeps']+=1
        stats['energy_only_seconds']+=time.monotonic()-start
        scale=max(1.,abs(E),abs(scalar))
        rounding_band=5e-12*max(1.,abs(E))
        margin=16*np.finfo(float).eps*scale
        reject=(np.isfinite(scalar) and scalar>E+1e-4*t*slope+margin and
                abs(scalar-E)>rounding_band+margin)
        if not initial and reject:
            stats['omitted_rejected_gradients']+=1
            if stats['omitted_rejected_gradients']%64==0:
                save()
            return None
        full=ordinary(q,z)
        equal=np.float64(full[0]).tobytes()==np.float64(scalar).tobytes()
        stats['exact_energy_comparisons']+=1
        status[identity]=bool(equal)
        stats['queries'][str(identity)]='same block scalar bytes' if equal else 'ordinary gradient after scalar difference'
        return full

    def install(source,filename,mode):
        if filename!=numeric.original.__file__+'::actual_numeric_resume' or mode!='exec':
            return builtins.compile(source,filename,mode)
        tree=ast.parse(source)
        old=ast.parse('val,new=q.energy_gradient(z)').body[0]
        replacement=ast.parse('trial=_read_source_trial(q,z,E,t,slope)\nif trial is None:\n    continue\nval,new=trial').body
        changed=0
        for node in ast.walk(tree):
            if isinstance(node,ast.For) and isinstance(node.target,ast.Name) and node.target.id=='t':
                for idx,entry in enumerate(node.body):
                    if ast.dump(entry,include_attributes=False)==ast.dump(old,include_attributes=False):
                        node.body[idx:idx+1]=replacement
                        changed+=1
                        break
        if changed!=1:
            stats['ordinary_corrector_fallback']='source line-search structure differed'
            return builtins.compile(source,filename,mode)
        stats['energy_trial_ast_sha256']=numeric.tree_sha(tree)
        return builtins.compile(ast.fix_missing_locations(tree),filename,mode)

    def execute(code,env):
        env['_read_source_trial']=read
        builtins.exec(code,env)

    return proxy(numeric,adapted_corrector=bind(numeric.adapted_corrector,compile=install,exec=execute)),save
