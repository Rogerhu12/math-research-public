"""Actual compensated Cauchy shoulders of the fitted waist, with a selectable spherical entry curve."""
import argparse
import importlib.util
import json
from pathlib import Path
from types import SimpleNamespace
import numpy as np

sp=importlib.util.spec_from_file_location('fitted',Path(__file__).with_name('3f95_strong_waist_rich_rolled_cauchy_continuation.py'))
G=importlib.util.module_from_spec(sp);sp.loader.exec_module(G)
D2=G.load('3f95_r262_waist_twofold_shoulder')
comp=G.load('3f95_r262_waist_rolled_compensated')


def solve(ref,out,entry,side,modes,angles,cells,step,observe):
    w=G.M.M.J.Waist(reference=ref);top=side=='upper';metric=G.Metric(w,top)
    end=1.12 if entry=='twofold' else 1.069
    old=comp.module
    def factory(name):
        if name=='3f95_r262_waist_rolled_continuation':return SimpleNamespace(WaistMetric=lambda:metric)
        if name=='3f95_r262_waist_rolled_seam_jets' and entry=='twofold':return D2
        return old(name)
    comp.module=factory
    try:row=comp.run(modes,angles,step,end,cells,out)
    finally:comp.module=old
    path=out/f'compensated-m{modes}.npz'
    sh=D2.Shoulder(path) if entry=='twofold' else G.F.Shoulder(path)
    # The field remains the full analytic rolled cuff plus a real Cartesian
    # Fourier series across the quintic Hermite cells. Read the actual target.
    knots=sh.radii;delta=np.diff(knots)
    points=np.sort(np.r_[knots,knots[:-1]+delta*.2113248654,knots[:-1]+delta*.7886751346])
    e,g,k=metric.values((points-metric.r0)/metric.length)
    table={float(r):(float(np.sqrt(a)),float(np.sqrt(b)),0.,float(c)) for r,a,b,c in zip(points,e,g,k)}
    sh.metric=SimpleNamespace(parts=lambda r:table[float(r)])
    actual=G.F.verify(sh,observe)
    result=dict(entry=entry,upper=top,target=w.metric_id,reference=G.M.sha(ref),archive=G.M.sha(path),
        direct_target_crosscheck=metric.interp,physical=actual,advance=row,source=G.M.sha(__file__))
    (out/'physical.json').write_text(json.dumps(result))
    print(json.dumps(result),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('reference',type=Path);p.add_argument('output',type=Path)
    p.add_argument('--entry',choices=['twofold','threefold'],required=True)
    p.add_argument('--side',choices=['upper','lower'],required=True)
    p.add_argument('--modes',type=int,default=72);p.add_argument('--angles',type=int,default=304)
    p.add_argument('--cells',type=int,default=144);p.add_argument('--step',type=float,default=.00032)
    p.add_argument('--observe',type=int,default=419)
    o=p.parse_args();solve(o.reference,o.output,o.entry,o.side,o.modes,o.angles,o.cells,o.step,o.observe)
