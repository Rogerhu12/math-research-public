"""Compare all 48 angles at ten original G5 radial samples. No energy or equilibrium evaluations."""
from argparse import ArgumentParser
from hashlib import sha256
import json
import os
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import traceback
from time import perf_counter

import compare_the_original_64_angle_shoulder_products_in_reversible_order_4f20805d as probe
import numpy as np

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
PROBE=["scripts/compare_the_original_64_angle_shoulder_products_in_reversible_order_4f20805d.py","8518c3706b0ec87745bfcb1c7e226bfa862a2f43df0b24002bc7c59d2c5d0953"]
SPLINE=["scripts/reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d.py","07d0593563780e9ccbc213a4eb0d1e5e71724adf78c124a2c12c891fa20a7e64"]
OUT='actual_H060_8192_all_48_angular_arguments.json'
CASE='compare-H060-8192-geometry-on-all-48-phase-arguments'
need,local=probe.need,probe.local
FIXED=probe.FIXED


def test_fields(a,p,r,flush):
    need(local(PROBE)==Path(probe.__file__).resolve() and p['comparison']==PROBE and p['spline']==SPLINE,
         'Different geometric operators')
    restore=probe.module(["scripts/restore_registered_historical_reception_sources_page2_4f20805d.py","c1e9434ee0d8ba08aa597c6cf82b2386a68cc6851c4113abea030d3e72a7bee3"])
    dep=["scripts/amplitude_fold_readback_4f20805d.py","4677b818b1ac848779067bbe100c503e9c01e07a6d39eab194692927b020e655"]
    restore.run(SimpleNamespace(only=[dep[0]],verify_only=False))
    local(dep)
    coefficients=probe.module(SPLINE)
    need(p['degrees']==list(np.arange(0.,180.,3.75)),'Different original 48 directions')
    def observed(q,u,alpha,side,tiled,new,previous):
        # process all 48 azimuths in their natural sequence using the original
        # spline cache and compare both the cold and repeated calls
        need(len(u)==8192 and len(q) in (1,2),'Different sampled rule')
        found,why=coefficients.coefficient_cache(SimpleNamespace(old=SimpleNamespace(_geom=tiled)))
        need(found is not None,'Different spline input: '+str(why))
        geometry,cache=found
        mismatch=[]
        results=[sha256() for _ in range(3)]
        timing=np.zeros(3)
        phase_times=[]
        with patch.object(geometry,'rep',cache):
            for degree in p['degrees']:
                cfg=dict(side=side,alpha=float(np.deg2rad(degree)),markers=False)
                hashes=[]
                dt=[]
                for i,fn in enumerate((tiled.jets,new,new)):
                    start=perf_counter()
                    values=fn('shoulder',q,u,**cfg)
                    dt.append(perf_counter()-start)
                    need(values.shape==(6,len(q),8192,3) and values.dtype==np.float64 and
                         np.isfinite(values).all(),'Invalid six-jet data')
                    hashes.append(probe.digest(values))
                    results[i].update(bytes.fromhex(hashes[-1]))
                    del values
                timing+=dt
                phase_times.append(dt)
                if len(set(hashes))!=1:
                    mismatch.append(dict(degree=degree,raw=hashes))
        return dict(side=side,n=8192,rings=len(q),angles=48,q=probe.digest(q),u=probe.digest(u),
                   raw_sha256_of_ordered_binary_digests=[x.hexdigest() for x in results],
                   seconds=timing.tolist(),median_seconds_per_call=np.median(phase_times,axis=0).tolist(),
                   mismatches=len(mismatch),examples=mismatch[:3],bitwise=not mismatch)
    with patch.object(probe,'compare',observed):
        probe.test_fields(a,p,r,flush)


def run(a):
    p=json.loads(a.plan.read_bytes())
    ref=[str(a.plan.resolve().relative_to(BASE)),a.plan_sha256]
    need(local(ref)==a.plan.resolve() and p['entry']==[str(HERE.relative_to(BASE)),sha256(HERE.read_bytes()).hexdigest()]
         and p['fixed']==FIXED and p['case']==os.environ['CASE']==CASE and
         p['angular']==[8192] and p['maximum_table_mib']==192,'Different test')
    a.out.mkdir(exist_ok=True,parents=True)
    r=dict(request=ref,entry=p['entry'],run_id=os.environ['GITHUB_RUN_ID'],source=os.environ['GITHUB_SHA'],
           new_equilibria=0,new_material_integrals=0,complete=False,checks=[],rules=[],
           order=['original_with_splines','batched_first','batched_repeat'],
           scope='Comparison on saved source coordinates, not a mesh convergence or production speed claim.')
    def flush():
        raw=(json.dumps(r,allow_nan=False,separators=(',',':'))+'\n').encode()
        need(len(raw)<98000,'Large comparison')
        tmp=a.out/(OUT+'.partial')
        tmp.write_bytes(raw)
        tmp.replace(a.out/OUT)
    try:
        test_fields(a,p,r,flush)
    except Exception as exc:
        r.update(error=str(exc)[:600],trace=traceback.format_exc()[-2400:])
        flush()
        raise


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    for key in ('plan','cache','out'):
        parser.add_argument('--'+key,required=True,type=Path)
    parser.add_argument('--plan-sha256',required=True)
    run(parser.parse_args())
