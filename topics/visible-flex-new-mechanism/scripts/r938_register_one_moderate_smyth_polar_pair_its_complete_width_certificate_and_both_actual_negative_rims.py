"""Pay for one changed complete polar donor, its hard geometry and saved Cauchy rims."""
import hashlib
import json
import sys
import time
from pathlib import Path
import numpy as np
from r938_enclose_the_complete_quarter_swapped_moderate_smyth_disks_and_their_inward_center_diameter import hard_certificate
from r938_develop_the_moderately_curved_true_smyth_poles_and_their_nonzero_negative_rims import ModerateDonor


def ident(f):return dict(path=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())


def main():
    tic=time.perf_counter_ns();cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2])
    proof,centers=hard_certificate(*cfg['certificate'])
    np.savez_compressed(out/'directed-reference-centers.npz',X=centers[0],C=centers[1],scale=2**32)
    (out/'directed.json').write_text(json.dumps(proof,indent=2)+'\n')
    print('MODERATE_SMYTH_CERTIFICATE',json.dumps(proof),flush=True)
    data=[]
    for name,layout in zip(['coarse','fine'],cfg['layouts']):
        d=ModerateDonor(*layout,cfg['collar'])
        np.savez_compressed(out/('moderate-donor-'+name+'.npz'),u=d.u,X=d.X,F=d.F,
            ell=d.ell,m=d.m,n=d.n,P=d.P,v=d.v,K=d.K,
            q=d.qrad,a=d.arad,cloud_X=d.cloud_X,cloud_N=d.cloud_N,width=d.width)
        ids=[0,len(d.u)//4];ends=d.X[ids]
        data.append(dict(layout=layout,diagnosis=d.diagnosis,axis_locations=ends.tolist(),
             axis_tangents=d.F[ids,:,0].tolist(),axis_normals=d.F[ids,:,2].tolist(),
             sampled_macro=float(np.linalg.norm(ends[0]-np.array([ends[1,1],0,ends[1,2]]))),
             min_rim_origin_support=float(np.min(np.sum(d.F[:,:,2]*d.X,axis=1))),
             smallest_principal_circumferential=float(np.min(d.ell)),relative_to='one new W=.15 h=1.17 positive pole and its single negative Cauchy collar.'))
    c=np.load(out/'moderate-donor-coarse.npz');f=np.load(out/'moderate-donor-fine.npz')
    err={k:float(np.max(abs(c[k]-f[k][::len(f['u'])//len(c['u'])]))) for k in ['X','F','ell','m','n']}
    report=dict(certificate=proof,actual=data,cross_resolution=err,new_ode_polar_levels=2,
           new_negative_collar_levels=2,old_polar_repeats=0,whole_bridge_evaluations=0,
           files=[ident(p) for p in sorted(out.glob('*.npz'))],elapsed_ns=time.perf_counter_ns()-tic)
    (out/'summary.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print('MODERATE_SMYTH_HARD',json.dumps(report,allow_nan=False),flush=True)

if __name__=='__main__':main()
