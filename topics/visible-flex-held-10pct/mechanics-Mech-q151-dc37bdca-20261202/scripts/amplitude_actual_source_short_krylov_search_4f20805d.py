"""Use up to three physical G3 Hessian actions to choose a descent step for a slow source corrector."""
import ast
import builtins
from copy import deepcopy
from pathlib import Path
import time

import numpy as np

import amplitude_source_trial_energy_read_4f20805d as trials

numeric=trials.numeric
SUPPORTED={('amplitude_joint_material_half_read_4f20805d','CheckedRule'),
           ('amplitude_H010_measured_chord_column_4f20805d','Source'),
           ('amplitude_actual_F5_first_phase_points_4f20805d','RememberedMaterialRule')}


def krylov(q,x,D,p,inverse,deadline):
    """Truncated preconditioned CG on D.T H_G3(x) D. Every trial remains in the original physical model."""
    residual=-p.copy()
    residual0=float(np.linalg.norm(residual))
    z=inverse@residual
    rz=float(residual@z)
    search=z.copy()
    answer=np.zeros_like(z)
    log=[]
    if not np.isfinite(rz) or rz<=0.:
        return None,log,'numerical inverse has no downhill action'
    for j in range(3):
        d=D@search
        physical=np.zeros_like(x)
        blocks=0
        for block,_,_ in q.blocks():
            if time.monotonic()>=deadline:
                raise TimeoutError('Kept the current accepted source field before an incomplete Hessian action')
            if getattr(block.hessian_action,'__func__',None) is not trials.FreeShell.hessian_action:
                return None,log,'unrecognised block tangent; ordinary direction retained'
            physical+=block.hessian_action(x)(d)
            blocks+=1
        projected=D.T@physical
        curvature=float(search@projected)
        scale=float(np.linalg.norm(search)*np.linalg.norm(projected))
        record=dict(source_blocks=blocks,d_H_d_Nmm=curvature,roundoff_scale=scale*np.finfo(float).eps)
        log.append(record)
        if not np.isfinite(curvature) or curvature<=32*np.finfo(float).eps*scale:
            return (answer if j else None),log,'truncated at unresolved or nonpositive curvature'
        alpha=rz/curvature
        candidate=answer+alpha*search
        descent=float(p@candidate)
        if not np.all(np.isfinite(candidate)) or not np.isfinite(descent) or descent>=0.:
            return (answer if j else None),log,'retained last downhill direction'
        answer=candidate
        residual=residual-alpha*projected
        relative=float(np.linalg.norm(residual)/residual0)
        record.update(step=alpha,remaining_linear_residual_l2_ratio=relative,energy_slope_Nmm=descent)
        if j==2 or relative<=.25:
            return answer,log,'short physical model ready'
        z=inverse@residual
        new_rz=float(residual@z)
        if not np.isfinite(new_rz) or new_rz<=0.:
            return answer,log,'truncated after numerical-inverse breakdown'
        search=z+(new_rz/rz)*search
        rz=new_rz


def install_direction_loop(source):
    """Keep the original Armijo and near-roundoff tests inside the direction choice."""
    tree=ast.parse(source) if isinstance(source,str) else deepcopy(source)
    match=ast.dump(ast.parse('dz=-inv@p').body[0],include_attributes=False)
    owners=[node for node in ast.walk(tree) if isinstance(node,ast.For)
            and any(ast.dump(item,include_attributes=False)==match for item in node.body)]
    if len(owners)!=1:
        return None
    owner=owners[0]
    start=next(i for i,node in enumerate(owner.body) if ast.dump(node,include_attributes=False)==match)
    loops=[i for i,node in enumerate(owner.body[start+1:],start+1) if isinstance(node,ast.For)
           and isinstance(node.target,ast.Name) and node.target.id=='t']
    if len(loops)!=1:
        return None
    end=loops[0]
    line=owner.body[end]
    # The original else marks the nonlinear iteration stalled. It belongs after
    # both directions. On an exhausted Krylov search, try the original -inv@p.
    if not line.orelse or not isinstance(line.orelse[-1],ast.Break):
        return None
    failed=line.orelse
    line.orelse=[ast.Continue()]
    directions=ast.parse("for method,dz in _actual_directions(a,q,x,D,p,inv,m,rec):\n    pass").body[0]
    mark=ast.parse("rec['history'][-1]['accepted_direction']=method").body[0]
    directions.body=owner.body[start+1:end]+[line,mark,ast.Break()]
    directions.orelse=failed
    owner.body[start:end+1]=[directions]
    return ast.fix_missing_locations(tree)


def adapter(a):
    stats=dict(attempted_iterates=0,physical_HVPs=0,physical_HVP_seconds=0.,selected_owner_kinds={})
    def write():
        try:
            numeric.radial.save(a.out/'source_short_krylov.json',stats)
        except OSError:
            pass

    def directions(a,q,x,D,p,inv,m,rec):
        old=-inv@p
        previous=[row['accepted_step'] for row in rec['history'][-4:] if 'accepted_step' in row]
        identity=(type(q).__module__,type(q).__name__)
        slow=len(previous)>=2 and max(previous[-2:])<=.125
        if (slow and not m['active_C_nonnegative'] and identity in SUPPORTED and
                q.rule.meta['order']==3 and getattr(q,'tracking',None) is None and D.shape[0]==len(x)):
            start=time.monotonic()
            candidate,data,reason=krylov(q,x,D,p,inv,a.deadline)
            elapsed=time.monotonic()-start
            stats['attempted_iterates']+=1
            stats['physical_HVPs']+=len(data)
            stats['physical_HVP_seconds']+=elapsed
            stats['selected_owner_kinds'][str(identity)]=True
            rec['history'][-1]['physical_HVP_count']=len(data)
            rec['last_physical_search']=dict(method='short preconditioned CG',
                rules=q.rule.meta.get('order'),fixed_amplitude=bool(m['C_reaction_N'] is not None),
                source_contract=getattr(q,'contract',None) or getattr(a,'current_G3_layout',None),field_sha256=numeric.radial.digest(x),previous_accepted_steps=previous[-2:],
                positive_model_steps=sum('step' in v for v in data),actions=data,outcome=reason,wall_seconds=elapsed)
            write()
            if candidate is not None:
                yield 'G3-short-PCG',candidate
        yield 'original-BFGS',old

    def compile_search(source,filename,mode,*args,**kwargs):
        if filename==numeric.original.__file__+'::actual_numeric_resume' and mode=='exec':
            adapted=install_direction_loop(source)
            if adapted is not None:
                stats['active']=True
                return builtins.compile(adapted,filename,mode,*args,**kwargs)
            stats['active']=False
        return builtins.compile(source,filename,mode,*args,**kwargs)

    def execute(code,env):
        env['_actual_directions']=directions
        return builtins.exec(code,env)

    dispatch=trials.proxy(builtins,compile=compile_search,exec=execute)
    opt,end_trial=trials.bind(trials.adapter,builtins=dispatch)(a)
    base_corrector=opt.adapted_corrector
    def corrected(driver,spec):
        physical,execution=base_corrector(driver,spec)
        execution.update(search_method='ordinary BFGS or up to three current-source preconditioned-CG actions',
            search_direction_module_sha256=numeric.radial.sha(Path(__file__)),
            source_Armijo_and_BFGS_update_unchanged=True,
            full_physical_deformed_tangent_spectrum_assessed=False)
        return physical,execution
    def finish():
        try:
            end_trial()
        finally:
            write()
    return trials.proxy(opt,adapted_corrector=corrected),finish
