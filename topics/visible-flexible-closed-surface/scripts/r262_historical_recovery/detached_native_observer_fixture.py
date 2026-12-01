"""Exercise the exact historical trial loop after dropping its Jacobian process."""
from pathlib import Path
from types import SimpleNamespace
import importlib.util
import json
import tempfile
import numpy as np
import detached_native_observer as d


class Restart(Exception):
    pass


def stopped():
    raise Restart()


def atom(path,row):
    path.write_text(json.dumps(row,allow_nan=False))


def run():
    where=Path(__file__).resolve().parent.parent/'2ecf-m12-h2-inplace-direct-lm.py'
    spec=importlib.util.spec_from_file_location('r262_frozen_observer_fixture',where)
    core=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(core)
    d.split_functions(where.read_text(),core)
    # Actual positive physical band, original H2 diagonal and native DPB.
    rng=np.random.default_rng(1174)
    nrad,nch=6,3
    n=nrad*nch
    gram=np.zeros((6*nch,n),dtype=float,order='F')
    gram[0]=2+rng.uniform(size=n)
    gram[1,:-1]=.035
    h2=np.zeros((nch,6,nrad))
    h2[:,0]=1
    gradient=rng.normal(size=(nrad,nch))
    lam=1e-8
    change,factor,scale,diagnostics=core.factor_solve(gram,h2,lam,gradient)
    coeff=rng.normal(size=change.shape)
    basis=SimpleNamespace(knots=np.linspace(0.,1.,12),pm=np.array([-2,1,4]),zm=np.array([0,3]))
    z=np.array([.125,.375,.625,.875])
    w=np.array([.25]*4)
    position=SimpleNamespace(src=SimpleNamespace(source_identity={'actual_fixture':d.array_sha(gram)}))
    alphas=[]
    with tempfile.TemporaryDirectory() as scratch:
        root=Path(scratch)
        owner=SimpleNamespace(root=root)
        action=d.Split(owner,atom,stopped)
        R=root/'frozen-source.dat'
        R.write_bytes(b'physical chart fixture')
        args=SimpleNamespace(out=root/'field.json',data=R,grid=R,query_report=R,query_cache=R,initial_field=R,initial_result=R,
                lambda_step=lam,lambda_retries=4,steps=1,block=24,normal_assembly_block=8,
                hessian_step_cap=.05,gradient_tolerance=1e-8,observe_angular_factor=2)
        assembly={'original_points':4*16,'factor_sha256':d.array_sha(factor)}
        atom(root/'native-factor-complete.json',dict(binding=root.name,lambda_step=lam,original_assembly=assembly))
        for scale0,want in [(1.,1.),(.2,.25),(-1.,None)]:
            target=coeff+scale0*change
            def stats(c):
                gap=c-target
                return dict(weighted_energy=float(np.sum(gap*gap)),metric_peak=float(np.max(abs(gap))))
            traces=[]
            def observe(basis1,nodes,weights,source,c,angles,block):
                if basis1 is not basis or source is not position or nodes is not z or weights is not w or angles!=16 or block!=24:
                    raise AssertionError('Changed original observation grid')
                traces.append(c.copy())
                return stats(c)
            stream=SimpleNamespace(observe=observe)
            try:
                action.save(args,coeff,basis,z,w,16,position,0,0,[],[],stats(coeff),assembly,diagnostics,change,1.,lam)
            except Restart:
                pass
            else:
                raise AssertionError('The full solver did not close at its verified direction')
            work=coeff.copy()
            if want is None:
                try:
                    action.observe(args,coeff,basis,z,w,16,position,stream,work,core._observe_saved)
                except Restart:
                    pass
                else:
                    raise AssertionError('Failure of the six true trials did not request the original fallback')
                if len(traces)!=6 or not np.array_equal(work,coeff) or not (root/d.MISS).is_file():
                    raise AssertionError('Rejected trials changed the parent')
                (root/d.MISS).unlink()
            else:
                rows,start=action.observe(args,coeff,basis,z,w,16,position,stream,work,core._observe_saved)
                picked=rows[0]['accepted']['alpha']
                if start!=stats(coeff) or picked!=want or work.tobytes()!=(coeff+picked*change).tobytes():
                    raise AssertionError('Stored and resumed physical step differs from direct arithmetic')
                alphas.append(picked)
            for k,out in enumerate(traces):
                if out.tobytes()!=(coeff+2.**(-k)*change).tobytes():
                    raise AssertionError('A genuine original nonlinear trial changed')
        wrong=coeff.copy()
        wrong.flat[0]=np.nextafter(wrong.flat[0],np.inf)
        try:
            action.observe(args,wrong,basis,z,w,16,position,stream,wrong.copy(),core._observe_saved)
        except ValueError:
            pass
        else:
            raise AssertionError('A different physical parent was accepted')
    print(json.dumps(dict(original_core_sha256=d.CORE_SHA,accepted_actual_original_alphas=alphas,
                          rejected_six_trials_return_to_original_solver=True, one_ulp_foreign_parent_rejected=True,
                          direction_sha256=d.array_sha(change))))


if __name__=='__main__':
    run()
