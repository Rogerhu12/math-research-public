"""Minimize the fixed initial metric's union peak, with a hard full-mean branch row."""
import argparse
from importlib import import_module
import json
from pathlib import Path

import numpy as np


def main():
    args=argparse.ArgumentParser()
    args.add_argument('packet',type=Path)
    args.add_argument('out',type=Path)
    args.add_argument('--radius',type=float,default=2.)
    a=args.parse_args()
    if a.out.resolve()==a.packet.resolve() or not np.isfinite(a.radius) or a.radius<=0:
        args.error('a separate output and positive radius are required')
    stage=import_module('3f95_r262_near_physical_stage')
    initial=import_module('3f95_r262_fixed_initial_green')
    g=import_module('3f95_r262_green_column_generation')
    exchange=import_module('3f95_r262_full_green_row_exchange')
    header=stage.header(a.packet)
    count=header['nmetric'];ceiling=header['ceiling']
    solve=exchange.solve
    class Peak(g.GreenLP):
        def __init__(self,green,newton,epigraph,rhs):
            soft=np.flatnonzero(epigraph)
            if len(soft)!=1 or soft[0]<count or abs(rhs[soft[0]]+1)>5e-11:
                raise ValueError('this packet does not have one full normalized initial branch mean row')
            self.old_rhs=np.array(rhs,copy=True)
            self.gamma=float(np.max(1-rhs[:count]))
            if not 0<self.gamma<1:raise ValueError('zero does not meet the original metric search ceiling')
            e=epigraph.copy();b=rhs.copy()
            e[soft[0]]=0.;b[soft[0]]=0.
            e[:count]=self.gamma;b[:count]-=1.
            super().__init__(green,newton,e,b)
            print(json.dumps(dict(stage='fixed-initial-union-peak-objective',all_metric_rows=count,
                exact_parent_contact_peak_in_original_units=self.gamma*ceiling,
                old_ceiling=ceiling,mean_gradient_hard=True,unchanged_other_walls=len(rhs)-count-1)),flush=True)

    def checked(problem,*args,**kwargs):
        out,report=solve(problem,*args,**kwargs)
        if out is not None:
            v=problem.green.multiply(out['weights'])+out['theta']*problem.newton
            original_metric_excess=float(np.max(v[:count]-problem.old_rhs[:count]))
            if out['epigraph']>1+2e-8 or original_metric_excess>5e-8:
                raise ArithmeticError(('the complete original metric budget was lost',out['epigraph'],original_metric_excess))
            report.update(predicted_peak=out['epigraph']*problem.gamma*ceiling,
                          largest_original_metric_row_excess=original_metric_excess)
        return out,report
    g.GreenLP=Peak
    exchange.solve=checked
    initial.run(a.packet,a.out,a.radius)


if __name__=='__main__':main()
