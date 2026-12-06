"""Run the 75-degree two-dimensional source check with the original native frame's numerical dispatch."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import runpy
import sys

PROFILE={'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1','MKL_NUM_THREADS':'1','BLIS_NUM_THREADS':'1',
         'OPENBLAS_CORETYPE':'Zen','NPY_DISABLE_CPU_FEATURES':'AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'}
BASE=Path(__file__).resolve().parents[1]
WORKER=BASE/'scripts/contact_measured_material_sources_over_positive_shoulder_subdomains_4f20805d.py'
PLAN=BASE/'parameters/H040_fixed_free75_positive_material_subdomains_at_the_measured_field_4f20805d.json'
WORKER_DIGEST='6cc2e81bc3e4a28fa5b027f74afabf45edda4943aa60c63ef7e60ef69f73dfed'
PLAN_DIGEST='312c1f63e711209165bb462218995b6c4644a5f469335a5ccf79fe5ec7e2094d'

def save(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(data,separators=(',',':'),allow_nan=False)+'\n')

def dispatch():
    if any(os.environ.get(k)!=v for k,v in PROFILE.items()):
        os.execve(sys.executable,[sys.executable,str(Path(__file__).resolve()),*sys.argv[1:]],dict(os.environ,**PROFILE))
    p=argparse.ArgumentParser(add_help=False)
    for k in ('plan','out'):p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--plan-sha256',required=True)
    a,_=p.parse_known_args()
    if a.plan.resolve()!=PLAN.resolve() or sha256(a.plan.read_bytes()).hexdigest()!=a.plan_sha256 or a.plan_sha256!=PLAN_DIGEST:
        raise ValueError('Different 0.4 mm fixed/free 75-degree source request')
    if sha256(WORKER.read_bytes()).hexdigest()!=WORKER_DIGEST or 'numpy' in sys.modules:
        raise ValueError('Different two-dimensional source worker or native array dispatch at startup')
    context=dict(source=WORKER_DIGEST,request=PLAN_DIGEST,dispatch=PROFILE)
    save(a.out/'actual_75_material_frame_dispatch.json',context)
    try:
        runpy.run_path(str(WORKER),run_name='__main__')
    except ValueError as exc:
        tb=exc.__traceback__
        while tb is not None:
            frame=tb.tb_frame
            if (frame.f_code.co_name=='extended_frame' and Path(frame.f_code.co_filename).name==
                    'contact_H040_free_K24_material_peak_chart_4f20805d.py' and str(exc)=='Different registered direct material frame'):
                q,actual,A=[frame.f_locals[k] for k in ('q','owner','A')]
                expected=q['owner']
                diff={key:dict(stored=expected.get(key),reconstructed=actual.get(key)) for key in sorted(expected.keys()|actual.keys())
                      if key not in actual or key not in expected or actual[key]!=expected[key]}
                save(a.out/'actual_75_direct_frame_difference.json',dict(context,original_guard=str(exc),owner_differences=diff,
                    original_A=q['A'],reconstructed_A=frame.f_globals['raw'](A),A_shape=list(A.shape)))
                break
            tb=tb.tb_next
        raise

if __name__=='__main__':
    dispatch()
