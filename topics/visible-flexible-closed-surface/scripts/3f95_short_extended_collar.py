"""Continue the R328 negative-curvature metric beyond 4/25 by constant f''/f."""
import argparse
import importlib.util
import json
from pathlib import Path

spec=importlib.util.spec_from_file_location('reconstructed_w040',Path(__file__).with_name('3f95_short_collar.py'))
source=importlib.util.module_from_spec(spec);spec.loader.exec_module(source)
np=source.np
prev=source.prev
original=prev.metric
edge=4/25
fa=1+10*edge**4
va=40*edge**3
mu=np.sqrt(120*edge**2/fa)


def metric(x):
    x=np.asarray(x)
    t=np.maximum(x-edge,0)
    f=fa*np.cosh(mu*t)+va/mu*np.sinh(mu*t)
    fp=fa*mu*np.sinh(mu*t)+va*np.cosh(mu*t)
    inside=original(x)
    return tuple(np.where(x<=edge,left,right) for left,right in zip(inside,(f,fp/f,np.full_like(x,mu**2))))


def main():
    ap=argparse.ArgumentParser();ap.add_argument('out',type=Path);ap.add_argument('--end',type=float,default=.22)
    ap.add_argument('--angles',type=int,default=3072);ap.add_argument('--cells',type=int,default=55);ap.add_argument('--steps',type=int,default=26)
    a=ap.parse_args();prev.L=a.end;prev.metric=metric
    # Choose cells so that the C2 breakpoint is a radial integration knot.
    if abs((edge/a.end*a.cells)-round(edge/a.end*a.cells))>1e-9:raise ValueError('Resolve the curvature junction in the mesh')
    geo=source.physics.NormalCurve();mesh,cs=source.reconstructed_flow(geo,a.angles,a.cells,a.steps)
    obj=prev.Collar(geo,mesh,cs);o=prev.observe(obj,source.physics,829,2*a.cells+5)
    np.savez_compressed(a.out,mesh=mesh,coefficients=cs,end=prev.L)
    print(json.dumps(o))


if __name__=='__main__':main()
