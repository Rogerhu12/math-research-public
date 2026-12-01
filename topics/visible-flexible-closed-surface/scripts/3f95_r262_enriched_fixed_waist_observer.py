"""Replay the complete four-grid geometry and all retained rays on a new fixed-initial physical layer."""
import argparse
from fractions import Fraction
import gc
from importlib import import_module as module
import json
from pathlib import Path
from types import SimpleNamespace
from hashlib import sha256
import sys
import numpy as np

O=module('3f95_r262_same_initial_layer_observer')
E=module('3f95_r262_enriched_fixed_waist_basis')
X=module('3f95_r262_frozen_physical_composition')


def run(C,a,geom,ceiling):
    p=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    for n in ('warm','shoulder','parent','out'):p.add_argument('--'+n,type=Path,required=True)
    for n in ('spans','modes','time-degree','radial','angles','phases','exchange-radial','exchange-angles','exchange-phases'):
        p.add_argument('--'+n,type=int,required=True)
    for n in ('diameter-search','curvature-search','material-floor','material-headroom'):p.add_argument('--'+n,type=float,required=True)
    p.add_argument('--offset-search',type=float,default=1.8)
    q,_=p.parse_known_args()
    s=C.R.Space(q.shoulder,q.parent,q.spans,q.modes,q.time_degree)
    for n in ('material_floor','material_headroom','diameter_search','curvature_search','offset_search'):setattr(s,n,getattr(q,n))
    c=C.R.load_field(q.warm,s,True)
    with np.load(a.rays,allow_pickle=False) as z:
        if str(z['base'])!=C.R.sha(c):raise ValueError('foreign retained ray input')
        ret=z['retained'];sig=str(z['grid_sha'])
    base=X.load_family(a.continue_parent,a.original_factory,q.warm,q.shoulder,q.parent,*a.native_inputs)
    child=E.Family(base,a.enrichment,a.sequential_scalar)
    if child.original.metric_id!=a.expect_metric:raise ValueError('fixed reference changed')
    specs=[(q.radial,q.angles,q.phases,.5),(q.radial+5,q.angles+13,q.phases+2,.231),
           (q.radial+11,q.angles+25,q.phases+4,.137),(q.exchange_radial,q.exchange_angles,q.exchange_phases,.137)]
    if a.fifth:specs=[(30,120,11,.137)]
    zero=np.zeros_like(c);own=[];grids=[];guards=[];rr=[];total=0
    for i,(nr,nu,nt,off) in enumerate(specs):
        s.parent=base;g=C.R.B.Grid(s,nr,nu,nt,off,'enriched-fixed-'+str(i))
        grids.append(SimpleNamespace(h=g.h,u=g.u,blocks=g.blocks));total+=g.npoints
        g.base=O.Frames(g,child)
        own.append(g.base.own_peaks([0,child.alpha]).tolist())
        g.base.alpha=float(child.alpha);s.parent=child
        rr.append(g.evaluate(zero))
        if not a.fifth:
            for ag,ih,ix,iu,sg,pv,pw,floor in ret:
                if int(ag)==i:
                    if ih!=0:raise ValueError('unsupported retained ray')
                    guards.append(C.curvature_functional(g.base[0,int(ix),int(iu)],np.array([pv,pw]),sg)-floor)
        del g
        gc.collect()
    material=s.material(zero)
    actual_sig=module('3f95_r262_positive_branch_mean').grid_signature(grids)
    if not a.fifth and (actual_sig!=sig or len(ret)!=len(guards)):raise ValueError('lost a true retained ray or material site')
    old,now=np.array(own).T
    physical=geom(s,rr,material) and min((r['minimum_area'] for r in rr))>1e-4 and max(r['normal_pose_max_debt'] for r in rr)<=1e-8
    ok=(max(now)<max(old)*(1-1e-9) and bool(physical) and material['material_lower']>=s.material_floor+s.material_headroom
        and max(r['peak'] for r in rr)<=ceiling and min(guards,default=0)>=0)
    record=dict(fixed_actual=child.original.metric_id,parent=base.physical,child=child.physical,alpha=str(child.alpha),
        field_archive=sha256(a.enrichment.read_bytes()).hexdigest(),fixed_parent=old.tolist(),fixed_child=now.tolist(),
        old_whitening_peaks=[r['peak'] for r in rr],sites=total,grid=actual_sig,retained=len(guards),minimum_ray=min(guards,default=None),
        geometry=bool(physical),curvature=max(r['K'] for r in rr),normal_pose=max(r['normal_pose_max_debt'] for r in rr),
        minimum_area=min(r['minimum_area'] for r in rr),material=material['material_lower'],accepted=bool(ok),independent=a.fifth)
    print(json.dumps(record,allow_nan=False),flush=True)
    if ok and not a.fifth:
        q.out.mkdir(parents=True,exist_ok=True)
        (q.out/'enriched-definition.json').write_text(json.dumps({**child.identity,'physical':child.physical,
            'parent_definition_sha':sha256(a.continue_parent.read_bytes()).hexdigest(),
            'direction_archive':record['field_archive']},indent=2,sort_keys=True)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(allow_abbrev=False,add_help=False)
    p.add_argument('--enrichment',type=Path,required=True);p.add_argument('--expect-metric',required=True)
    p.add_argument('--fifth-enriched',action='store_true')
    a,rest=p.parse_known_args()
    def adapter(C,o,geom,ceiling):
        if o.sequential_scalar is None or o.continue_parent is None:raise ValueError('exact scale and base definition required')
        o.enrichment=a.enrichment;o.expect_metric=a.expect_metric;o.fifth=a.fifth_enriched
        return run(C,o,geom,ceiling)
    O.run=adapter;sys.argv[1:]=rest;O.main()
