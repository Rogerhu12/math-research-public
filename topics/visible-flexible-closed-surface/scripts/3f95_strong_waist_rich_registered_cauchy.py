"""Fit the azimuthal phase of a same-sign Cauchy ring to a frozen physical parent."""
import argparse
import importlib.util
from pathlib import Path
import numpy as np
p=importlib.util.spec_from_file_location('join',Path(__file__).with_name('3f95_strong_waist_rich_curved_join_cauchy.py'))
J=importlib.util.module_from_spec(p);p.loader.exec_module(J)

def main():
    p=argparse.ArgumentParser()
    for k in ('position','reference','out'):p.add_argument(k,type=Path)
    p.add_argument('--alpha',type=float,default=.011)
    p.add_argument('--frequency',type=int,default=3)
    p.add_argument('--modes',type=int,default=36)
    p.add_argument('--angles',type=int,default=168)
    p.add_argument('--inward',type=float,default=.03)
    p.add_argument('--outward',type=float,nargs='+',default=[.025])
    p.add_argument('--spacing',type=float,default=.00045)
    p.add_argument('--step',type=float,default=.0002)
    o=p.parse_args()
    if o.angles<3*o.modes+5 or o.alpha<=0:raise ValueError('angular fit parameters')
    w=J.F.W.Waist(o.position,o.reference)
    a=o.alpha;o.out.mkdir(exist_ok=True,parents=True)
    for side,j,x in (('upper',0,1.),('lower',5,0.)):
        u=np.arange(131)*2*np.pi/131
        height=w.jets(j,[x],u)[0,:,0,2]
        # The centered primitive of z_u = f sin(alpha sin(m u)) has negative cosine coefficient.
        o.alpha=float(-np.sign(np.mean(height*np.cos(o.frequency*u)))*a)
        J.solve(w,side,o,o.out)

if __name__=='__main__':main()
