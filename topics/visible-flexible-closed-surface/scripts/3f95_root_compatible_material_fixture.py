"""Differentiate the literal E(3) triangle witness on actual compatible fields."""
import argparse
import importlib.util
from pathlib import Path
import numpy as np


def main():
    p=argparse.ArgumentParser()
    for name in ('reference','parent','overlay','out'):
        p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args()
    path=Path(__file__).with_name('3f95_root_compatible_rich_spacetime.py')
    spec=importlib.util.spec_from_file_location('compatible_fixture_driver',path)
    driver=importlib.util.module_from_spec(spec);spec.loader.exec_module(driver)
    C=driver.module('3f95_root_complete_spacetime_curvature_contacts');R=C.R
    physical,_=driver.install(R,a.reference,a.parent,a.overlay)
    s=R.Space(a.reference,a.parent,24,13,3)
    s.material_floor,s.material_headroom,s.diameter_search=.1851,.00003,3.70
    rng=np.random.default_rng(1201261927)
    fields=[np.zeros(s.shape),rng.normal(size=s.shape)*2e-5]
    results=[]
    for c in fields:
        value,gradient=s.optimization_material(c,True)
        recorded=s.material(c)
        if value!=recorded['triple_lower']:
            raise ArithmeticError('constraint is not the reported literal material triangle')
        errors=[]
        for _ in range(2):
            direction=rng.normal(size=s.shape)*.001
            eps=2e-5
            finite=(s.optimization_material(c+eps*direction)[0]-
                    s.optimization_material(c-eps*direction)[0])/(2*eps)
            exact=float(np.sum(gradient*direction))
            error=abs(finite-exact)
            if error>3e-9:raise ArithmeticError(('physical material derivative',finite,exact,error))
            errors.append(dict(finite=finite,analytic=exact,error=error))
        angles=np.arange(3)*2*np.pi/3
        x,y=[s.points(c,0,[0.],angles,h)[0] for h in (0.,R.END)]
        x=x-x.mean(axis=0);y=y-y.mean(axis=0)
        left,_,right=np.linalg.svd(x.T@y)
        fit=float(np.sqrt(np.mean(np.sum((y-x@(left@right))**2,axis=1))))
        if value>fit+3e-15:raise ArithmeticError('triangle lower bound exceeds its all-O(3) optimum')
        results.append(dict(field=R.sha(c),triangle=value,all_O3_three_point_RMS=fit,
                            weighted_all_O3_twelve_point_RMS=recorded['weighted_all_O3_rms'],
                            derivatives=errors))
    R.emit('literal-compatible-material-physical-fixture',unknowns=s.size,
           parent=physical.physical,metric=physical.original.metric_id,
           witness=s.material_witness,actual_fields=results,
           whole_continuous_proof=False)


if __name__=='__main__':main()
