"""Price the actual harmonic fixed material mark and its implicit world derivative."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import r940_couple_true_rolling_geometry_to_the_material_independent_harmonic_disk_on_the_latest_double_lid as target

def main():
    cp,refp,wp,out=map(Path,sys.argv[1:])
    cfg=json.loads(cp.read_text());out.mkdir(exist_ok=True)
    if hashlib.sha256(wp.read_bytes()).hexdigest()!=cfg['world_sha']:raise ValueError('actual state')
    ref=target.disk.FastProfile(refp,cfg['reference_parameters'])
    raw=np.load(wp);p=np.r_[raw['pose'],0.];co=raw['coefficients'];base=raw['base_coefficients']
    R,T=ref.bank(157,176,.359);geom=target.state(ref,cfg,base,R,T)
    sides=target.pair.fixedside(256)
    _,g=target.geom(geom,geom.evaluate(p,co),p,target.pair.directions(cfg['cube']),sides,cfg)
    del geom
    results=[]
    for n,m in cfg['pole_meshes']:
        mesh,count=target.disk.polar_mesh(ref,n,m)
        hb=(mesh,count,m,target.disk.inner_disk(m),target.state(ref,cfg,base,*mesh[:2]))
        hp,dh,dB=target.intrinsic(*hb,p,co,cfg,True)
        dd=dB/max(abs(dB));eps=.000025;trial=[]
        for d in (-eps,eps):
            val=target.intrinsic(*hb,p+d*dd[:5],co+d*dd[5:],cfg,False)
            trial.append(val['harmonic_pole_horizontal_radius'])
        it=dict(n=n,m=m,prescribed_pole_ratio=g['macro_four_mark_at_prescribed_pole'],
                diameter=g['diameter'],harmonic_pole=hp['harmonic_pole'],center_value=hp['pole_offset'],
                horizontal_radius=hp['harmonic_pole_horizontal_radius'],registered_ratio=target.clock_mark(hp,g,sides),
                adjoint=float(dB@dd),world_finite_difference=(trial[1]-trial[0])/(2*eps))
        results.append(it);print('TRUE_GEOMETRIC_HARMONIC_FIXED_MATERIAL_MARK',json.dumps(it),flush=True)
        np.savez_compressed(out/'actual-harmonic-fixed-port-radius-and-world-loader.npz',results=json.dumps(results),
                            physical_load=dB,center_harmonic_load=dh,world=cfg['world_sha'])
if __name__=='__main__':
    main()
