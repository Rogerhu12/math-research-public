"""Check 8192-angle jets on the original radial G5 rule. No energy or equilibrium evaluations."""
from argparse import ArgumentParser
from hashlib import sha256
import json
import os
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import traceback

import compare_the_original_64_angle_shoulder_products_in_reversible_order_4f20805d as probe
import numpy as np

HERE=Path(__file__).resolve()
BASE=HERE.parents[1]
PROBE=["scripts/compare_the_original_64_angle_shoulder_products_in_reversible_order_4f20805d.py","8518c3706b0ec87745bfcb1c7e226bfa862a2f43df0b24002bc7c59d2c5d0953"]
SPLINE=["scripts/reuse_original_H040_shoulder_spline_coefficients_in_the_existing_scalar_traversal_4f20805d.py","07d0593563780e9ccbc213a4eb0d1e5e71724adf78c124a2c12c891fa20a7e64"]
OUT='H060_8192_angular_shoulder_jets_and_original_spline_comparison.json'
CASE='compare-H060-8192-angle-jets-at-original-F51-order'
need,local=probe.need,probe.local
FIXED=probe.FIXED


def test_fields(a,p,r,flush):
    need(local(PROBE)==Path(probe.__file__).resolve() and p['comparison']==PROBE and p['spline']==SPLINE,
         'Different geometric operators')
    coefficients=probe.module(SPLINE)
    compare=probe.compare
    def observed(q,u,alpha,side,tiled,new,previous):
        expected=compare(q,u,alpha,side,tiled,new,previous)
        need(expected['n']==8192 and expected['rings'] in (1,2) and expected['scalar_count']==len(q)*8192*18,
             'Different G5 8192 geometry')
        found,reason=coefficients.coefficient_cache(SimpleNamespace(old=SimpleNamespace(_geom=tiled)))
        need(found is not None,'Unrecognized live coefficient source: '+str(reason))
        geometry,cache=found
        with patch.object(geometry,'rep',cache):
            jets,tables=probe.batched(tiled,192*2**20)
            cfg=dict(side=side,alpha=float(np.deg2rad(alpha)),markers=False)
            early=jets('shoulder',q,u,**cfg)
            second=jets('shoulder',q,u,**cfg)
            for x in (early,second):
                need(x.shape==(6,len(q),8192,3) and x.dtype==np.float64 and np.isfinite(x).all(),
                     'Different combined jet layout')
            expected['raw'].extend([probe.digest(early),probe.digest(second)])
            expected['bitwise']=len(set(expected['raw']))==1
            expected['cached_spline']=cache.stats()
        return expected
    r['order'] += ['original_spline_and_batched','original_spline_and_batched_repeat']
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
           order=['original','current_four_tables','batched_first','batched_repeat'],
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
