"""Remove the measured first angular strain harmonic by an exact half-turn center while preserving the frozen waist pointwise."""
from pathlib import Path
import numpy as np
import json,sys,hashlib
import r940_reprice_the_frozen_radial_quotient_in_extended_precision_and_resolve_the_full_radial_frequency_of_the_closed_cartesian_cap as wide
from r940_refine_the_literally_closed_K20_Cartesian_cap_in_its_frozen_metric_with_compact_radial_and_angular_vector_fields import Grid,Bank
frozen=wide.frozen
def load_np(root,name,sha=None):
    f,=root.rglob(name)
    if sha and hashlib.sha256(f.read_bytes()).hexdigest()!=sha:raise ArithmeticError("wrong native parent")
    with np.load(f) as z:return {k:z[k] for k in z.files}
def center(grid):
    import copy
    n=len(grid.theta);assert n%2==0 and abs(grid.theta[n//2]-np.pi)<1e-14
    m=.5*(grid.x[:,0,:2]+grid.x[:,n//2,:2]);dy=.5*(grid.dy[:,0,:2]+grid.dy[:,n//2,:2])
    g=copy.copy(grid);g.x=grid.x.copy();g.dy=grid.dy.copy()
    g.x[:,:,:2]-=(m-m[:1])[:,None,:];g.dy[:-1,:,:2]-=dy[:-1,None,:]
    return g,dict(max_center_shift=float(np.max(np.linalg.norm(m-m[:1],axis=1))),max_normalized_center_derivative=float(np.max(np.linalg.norm(dy[:-1],axis=1)/grid.a[:-1])),waist_derivative=dy[0].tolist())
def main():
    p,out=map(Path,sys.argv[1:3]);out.mkdir(exist_ok=True);v=load_np(p,'fixed-integral-K20.npz','1cb33155ab26ba212962d67243f12a7fbfd2631b341a5873d6041eee474d561f')
    low=load_np(p,'actual-fixed-metric-Cartesian-corrections.npz');high=load_np(p,'dense-physical-radial-refinements.npz')
    z=np.r_[v['integral_parameters'].ravel(),v['beta']];profile=frozen.original.Profile();w=wide.Wide(profile,z,20,288)
    closed=frozen.HalfTurn(profile,z,20,288,position=w);rows=[]
    for k,(n,t,shift) in enumerate(((667,388,.283),(982,524,.671),(1288,612,.352))):
        y=np.r_[0.,.5*(1-np.cos(np.pi*(np.arange(n)+shift)/n)),1.];_,arr=closed.evaluate(y,t,8);g=Grid(arr,w);new,stat=center(g)
        r=dict(shape=[n+2,t],base=g.price(),centered_base=new.price(),center=stat)
        for layer in (low,high):
            for j in range(3):
                i=str(j)
                if 'coeff'+i not in layer:continue
                b=Bank(layer['edges'+i],int(layer['modes'+i]));new=new.changed(b,layer['coeff'+i]);g=g.changed(b,layer['coeff'+i])
        r.update(uncentered_six=g.price(),centered_six=new.price(),residual_fourier=wide.frequencies(new));rows.append(r)
        if k==2:np.savez_compressed(out/'dense-centered-frozen-cap-with-six-Cartesian-corrections.npz',y=y,theta=new.theta,xyz=new.x,derivative_y=new.dy,derivative_theta=new.dt)
        print('MEASURED TRUE HALFTURN CENTERS',json.dumps(r,separators=(',',':')),flush=True)
    (out/'true-centered-frozen-field.json').write_text(json.dumps(rows,separators=(',',':'),allow_nan=False))
if __name__=='__main__':main()
