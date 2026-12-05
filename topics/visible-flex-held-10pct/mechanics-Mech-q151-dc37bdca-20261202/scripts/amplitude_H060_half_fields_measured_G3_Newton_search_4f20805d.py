"""Correct the five measured H.6 half-amplitude fields with a locally assembled physical search matrix."""
import builtins
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.linalg import cho_factor, cho_solve

import amplitude_H060_half_fields_current_HVP_from_measured_states_4f20805d as previous
from amplitude_actual_deformed_section_4f20805d import atomic_npz
from koiter_block_tangent_kernel_4f20805d import cartesian_tangent

search=previous.search
trials, numeric, saved=search.trials,search.numeric,previous.saved
require=saved.require
digest=numeric.radial.digest


def physical_matrix(a,q,x):
    """Read or finish a Cartesian G3 matrix. Its origin field remains part of the record."""
    path=q.folder.parent/'search_G3_tangent.npz'
    identity=dict(contract=q.contract,rule=q.rule.meta,h_mm=float(q.shell.h),
                  size=q.shell.size,material_kernel=saved.sha(Path(__file__)),
                  gauge_sha256=digest(q.shell.gauge),native_reference=digest(q.shell._reference))
    key=hashlib.sha256(json.dumps(identity,sort_keys=True).encode()).hexdigest()
    if path.exists():
        with np.load(path,allow_pickle=False) as z:
            require(str(z['identity'])==key,'Different search-matrix physical frame')
            owner,H=z['origin_x'].copy(),z['H'].copy()
            done=int(z['completed'])
            error=float(z['largest_native_HVP_error'])
            require(digest(owner)==str(z['x_sha']) and digest(H)==str(z['H_sha'])
                    and owner.shape==x.shape and H.shape==(len(x),len(x)) and 0<=done<=328,
                    'Changed fixed-amplitude source matrix checkpoint')
    else:
        owner=x.copy();done=0;error=0.
        H=np.zeros((len(x),len(x)))
    def persist():
        atomic_npz(path,identity=key,origin_x=owner,x_sha=digest(owner),
                   completed=done,H=H,H_sha=digest(H),largest_native_HVP_error=error)
    if done<328:
        # Keep the already integrated operator attached to its own x on restoration.
        sample_index=np.arange(1,len(x)+1,dtype=float)
        probes=np.column_stack((np.sin(.713*sample_index),np.cos(.439*sample_index)))
        probes/=np.linalg.norm(probes,axis=0)
        for i,(block,_,_) in enumerate(q.blocks()):
            if i<done:continue
            require(i==done and i<328,'Different G3 tile order or number')
            if time.monotonic()>=a.deadline:
                persist()
                raise TimeoutError('Saved the partial current-source Newton matrix')
            require(getattr(block.hessian_action,'__func__',None) is trials.FreeShell.hessian_action,
                    'Different block tangent implementation')
            local=cartesian_tangent(block,owner)
            v=probes[:,i%2]
            reference=block.hessian_action(owner)(v)
            rel=float(np.linalg.norm(local@v-reference)/max(np.linalg.norm(reference),np.finfo(float).tiny))
            require(np.isfinite(rel) and rel<=2e-8,'Analytic search-matrix block differs from the source action')
            error=max(error,rel)
            H+=local;done+=1
            if done%32==0 or done==328:persist()
        require(done==328,'Incomplete G3 source coverage')
    return H,dict(origin_x=digest(owner),source_contract=q.contract,source_blocks=done,
                  raw_H_sha256=digest(H),maximum_local_HVP_relative=error)


def factor(a,q,x,D):
    H,info=physical_matrix(a,q,x)
    K=D.T@(H@D)
    del H
    K=(K+K.T)/2
    scale=max(1.,float(np.max(np.sum(abs(K),axis=1))))
    for size in (0.,1e-10,1e-8,1e-6,1e-4,.01,.1,1.):
        shift=scale*size
        trial=K.copy(order='F')
        trial.flat[::len(trial)+1]+=shift
        try:
            L=cho_factor(trial,lower=True,check_finite=True,overwrite_a=True)
        except np.linalg.LinAlgError:
            continue
        return L,dict(info,search_shift=shift,reduced_dimension=D.shape[1],
                      accepted_spectrum_claim=False)
    return None,dict(info,reduced_dimension=D.shape[1],reason='No positive search preconditioner')


def adapter(a):
    current={}
    log={}
    def directions(args,q,x,D,p,inv,m,rec):
        ordinary=-inv@p
        if (type(q).__module__,type(q).__name__)!=('amplitude_joint_material_half_read_4f20805d','CheckedRule') or q.rule.meta['order']!=3:
            yield 'original-BFGS',ordinary
            return
        identity=(q.contract,digest(D))
        if current.get('identity')!=identity:
            current.clear()
            L,info=factor(args,q,x,D)
            current.update(identity=identity,L=L,info=info)
        L=current['L']
        if L is not None:
            step=cho_solve(L,-p,check_finite=True)
            slope=float(step@p)
            if np.isfinite(step).all() and slope<0:
                row=dict(current['info'],field_sha256=digest(x),descent_slope=slope,
                    matrix_from_this_field=digest(x)==current['info']['origin_x'])
                rec['last_physical_search']=row
                label=q.folder.parent.name
                history=log.setdefault(label,[])
                history.append(dict(iteration=int(rec['history'][-1]['iteration']),**row))
                numeric.radial.save(a.out/'half_search_diagnostics.json',log)
                yield 'G3-factorized-source-search',step
        yield 'original-BFGS',ordinary
    def compile_direction(source,filename,mode,*args,**kwargs):
        if filename==numeric.original.__file__+'::actual_numeric_resume' and mode=='exec':
            tree=search.install_direction_loop(source)
            if tree is not None:return builtins.compile(tree,filename,mode,*args,**kwargs)
        return builtins.compile(source,filename,mode,*args,**kwargs)
    def execute(code,env):
        env['_actual_directions']=directions
        return builtins.exec(code,env)
    dispatcher=trials.proxy(builtins,compile=compile_direction,exec=execute)
    opt,finish=trials.bind(trials.adapter,builtins=dispatcher)(a)
    original=opt.adapted_corrector
    def correct(driver,spec):
        value,meta=original(driver,spec)
        meta.update(search_method='factorized G3 source tangent or original BFGS',
                    search_direction_module_sha256=saved.sha(Path(__file__)),
                    source_Armijo_and_BFGS_update_unchanged=True,full_physical_deformed_tangent_spectrum_assessed=False)
        return value,meta
    return trials.proxy(opt,adapted_corrector=correct),finish


def run(a,p,tmp):
    missing=p['prior_incomplete']
    root=a.base/missing['case_root']
    body=(root/'run.json').read_bytes()
    mf=json.loads(body)
    require(saved.sha(root/'run.json')==missing['manifest_sha256'] and mf['solver_step']=='cancelled'
            and mf['source_sha']==missing['source_commit'],'Different incomplete predecessor')
    by_angle={row['degree']:row for row in p['measured_parent_fields']}
    sources=[]
    for degree in (0,30,45,60,90):
        n=f'fields/a{degree}/progress.json'
        progress=root/'output'/n
        require(saved.sha(progress)==missing['progress'][str(degree)]==mf['outputs'][n]['sha256'],
                'Changed prior material progress')
        value=json.loads(progress.read_bytes())
        prior=by_angle[degree]
        same=prior['field']['x_sha256']==value['field']['x_sha256']
        require(same==(degree in (45,60,90)) and prior['field']['iteration']<=value['field']['iteration'],
                'Different recoverable material predecessor')
        sources.append(dict(degree=degree,accessible_parent=p['first_parent'],restored_field=prior['field'],
                       newer_observed_field=value['field'],same_physical_field=same,
                       last_recorded_residual_inf=value['history'][-1]['full_inf']))
    saved.original.radial.save(a.out/'measured_search_parents.json',sources)
    wrapper=saved.bind(previous.run,__file__=__file__,search=saved.proxy(search,adapter=adapter))
    wrapper(a,p,tmp)


if __name__=='__main__':
    import py_compile
    py_compile.compile(__file__,doraise=True)
    saved.bind(saved.original.joint.main,run=run)()
