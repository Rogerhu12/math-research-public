"""Eight actual fixed-chart nodal RHS and full boundary rows on the R112 warm transplant."""
import os
for key in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[key]='1'
import json,sys,hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
from scipy.interpolate import PPoly
topic=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(topic/'scripts'))
from resume_f9f458c8_newton import make_model
r=json.loads((topic/'notes/2026-11-29-design-lambda256-M48-strict-accepted.json').read_bytes())
def checked(p):
    data=Path(p['path']).read_bytes()
    if hashlib.sha256(data).hexdigest()!=p['sha256']:
        raise ValueError('accepted input digest differs')
    return Path(p['path'])
run=json.loads(checked(r['run']).read_bytes())
raw=np.load(checked(r['raw']),allow_pickle=False)
cmd=run['command'][:]
warm=json.loads((topic/'notes/2026-11-29-f9f458c8-math-tall-column-warm-seed.json').read_bytes())
assert not warm['accepted_prefix'] and warm['source_run_sha256']==r['run']['sha256']
mode=sys.argv[1]
if mode not in ('old','new'):
    raise ValueError('expected old or new design')
with TemporaryDirectory() as tmp:
    if mode=='new':
        cfg=run['core_settings'].copy()
        cfg.update(halfwidth=warm['halfwidth_binary64'],homotopy=warm['new_lambda'])
        cf=Path(tmp)/'settings.json'; cf.write_text(json.dumps(cfg))
        cmd[cmd.index('--core-config')+1]=str(cf)
    model=make_model(cmd)
    scale=raw['pscale']; p=raw['p'].copy(); x=raw['x']; y=raw['y']
    assert np.array_equal(scale,model.pscale)
    if mode=='new':
        primary,*controls=warm['normal_support_coefficients']
        assert primary==run['gauge_q'] and warm['seed_delta']==run['frozen_profile']['delta']
        p[1:]=np.array(controls)/scale
    model.initial(p)
    bc=model.bc(y[:,0],y[:,-1],p)
    ids=np.linspace(0,len(x)-1,8,dtype=int)
    poly=PPoly.construct_fast(raw['cubic_c'],raw['cubic_x'],axis=1)
    expected=poly(x[ids],1)
    actual=np.column_stack([model.fun(x[i:i+1],y[:,i:i+1],p)[:,0] for i in ids])
    errors=abs(actual-expected)
    print(json.dumps(dict(case=mode,old_run_sha=r['run']['sha256'],old_raw_sha=r['raw']['sha256'],
        radial_ids=ids.tolist(),radial_x=x[ids].tolist(),M=model.M,angular=run['angular'],
        sampled_rhs_errors=np.max(errors,axis=0).tolist(),sampled_rhs_max=float(errors.max()),
        complete_weighted_bc_inf=float(abs(bc).max()),weighted_bc_rows=int(len(bc)),
        rhs_norm_at_sample=float(np.max(abs(actual))),accepted_new_window=False),indent=2))
