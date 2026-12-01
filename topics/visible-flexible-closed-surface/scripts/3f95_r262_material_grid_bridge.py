"""Evaluate actual mixed fields and transfer retained ray labels to a larger material grid."""
import argparse
import hashlib
from pathlib import Path

import numpy as np


def sha_file(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def run(C,mean,near,physical_geometry,ceiling,retained_step,start_path):
    p=argparse.ArgumentParser(add_help=False,allow_abbrev=False)
    for name in ('warm','shoulder','parent','out'):
        p.add_argument('--'+name,required=True,type=Path)
    for name in ('spans','modes','time-degree','radial','angles','phases','exchange-radial','exchange-angles','exchange-phases'):
        p.add_argument('--'+name,required=True,type=int)
    for name,default in [('material-floor',.1855),('material-headroom',.00015),('diameter-search',3.70),
                         ('curvature-search',2.701),('offset-search',1.8)]:
        p.add_argument('--'+name,type=float,default=default)
    p.add_argument('--additional-fit',nargs=3,type=int,action='append',default=[])
    p.add_argument('--retained-grid-count',type=int,default=3)
    p.add_argument('--bridge-observe-only',action='store_true')
    p.add_argument('--bridge-scales',nargs='+',type=float,
                   default=[1.,.75,.625,.5,.375,.25,.125,.0625])
    o,_=p.parse_known_args()
    s=C.R.Space(o.shoulder,o.parent,o.spans,o.modes,o.time_degree)
    for key in ['material_floor','material_headroom','diameter_search','curvature_search','offset_search']:
        setattr(s,key,getattr(o,key))
    o.out.mkdir(parents=True,exist_ok=True)
    start_path=Path(start_path)
    c=C.R.load_field(o.warm,s,True)
    earlier=C.R.load_field(start_path,s,True)
    delta=c-earlier
    if c.shape!=earlier.shape or not np.any(delta):
        raise ValueError('two distinct literal fields in one physical space required')
    spec=[(o.radial,o.angles,o.phases,.5),(o.radial+5,o.angles+13,o.phases+2,.231),
          (o.radial+11,o.angles+25,o.phases+4,.137),
          (o.exchange_radial,o.exchange_angles,o.exchange_phases,.137)]
    for nr,nu,nt in o.additional_fit:
        if min(nr,nu,nt)<2:
            raise ValueError('additional full material grids need positive resolution')
        spec.append((nr,nu,nt,.137))
    if not 1<=o.retained_grid_count<=len(spec):
        raise ValueError('retained labels must refer to an exact original grid prefix')
    if not all(np.isfinite(a) and 0<a<=1 for a in o.bridge_scales):
        raise ValueError('bridge scales must be finite and in (0,1]')
    grids=[C.R.B.Grid(s,nr,na,nt,off,'bridge-'+str(i)) for i,(nr,na,nt,off) in enumerate(spec)]
    retained=mean.load_step(C,grids[:o.retained_grid_count],c,retained_step)
    grouped=[[] for g in grids]
    for ig,at,sign,pq,floor in retained.values():
        grouped[ig].append((at,sign,pq,floor))
    sig=mean.grid_signature(grids)
    C.R.emit('physical-grid-extension-input',earlier=C.R.sha(earlier),later=C.R.sha(c),
             archive_start=sha_file(start_path),archive_end=sha_file(o.warm),old_grid=mean.grid_signature(grids[:o.retained_grid_count]),
             grid=sig,points=[g.npoints for g in grids],retained=len(retained),**s.identity())
    def evaluate(x):
        rows=[g.evaluate(x) for g in grids]
        margins=[]
        for g,items in zip(grids,grouped,strict=True):
            if not items:
                continue
            with g.slice(0):
                six=np.stack([g.base[0,...,k,:]+g.apply(x,k)[0] for k in range(6)],axis=2)
            for at,sign,pq,floor in items:
                ih,ix,iu=at
                if ih!=0:raise ValueError('unexpected non-initial principal wall')
                margins.append(C.curvature_functional(six[ix,iu],pq,sign)-floor)
        mat=s.material(x)
        peak=max(r['peak'] for r in rows)
        hard=bool(physical_geometry(s,rows,mat) and mat['material_lower']>=s.material_floor+s.material_headroom and
                  all(r['minimum_area']>1e-4 and r['normal_pose_max_debt']<=1e-8 for r in rows) and min(margins)>=0.)
        return {'branch':near.objective(rows),'peaks':[r['peak'] for r in rows],'K':max(r['K'] for r in rows),
                'minimum_retained':min(margins),'material':mat['material_lower'],'normal_pose':max(r['normal_pose_max_debt'] for r in rows),
                'all_physical_guards':hard,'paired_budget_met':bool(peak<=ceiling),
                'observations':rows,'material_observation':mat}
    if o.bridge_observe_only:
        trial=evaluate(c)
        C.R.emit('actual-complete-joined-grid-observation',field=C.R.sha(c),
                 physical_acceptance=bool(trial['all_physical_guards'] and trial['paired_budget_met']),
                 old_rays_retained=len(retained),grid=sig,**trial)
        return
    old=evaluate(earlier)
    C.R.emit('actual-grid-extension-ancestor',**old)
    if not old['paired_budget_met']:
        raise ValueError('earlier endpoint outside the larger grid budget')
    for scale in o.bridge_scales:
        y=earlier+scale*delta
        trial=evaluate(y)
        accepted=bool(trial['all_physical_guards'] and trial['paired_budget_met'] and near.improves(old['branch'],trial['branch'])
                      and trial['branch'][1]<old['branch'][1]*(1-1e-8))
        C.R.emit('actual-grid-extension-candidate',factor=scale,field=C.R.sha(y),accepted=accepted,**trial)
        if not accepted:continue
        archive=C.R.save(o.out/'field.npz',s,y)
        checked=np.array([[ig,*at,sign,*pq,floor] for ig,at,sign,pq,floor in retained.values()])
        direction=o.out/'direction.npz'
        np.savez(direction,base=C.R.sha(earlier),direction=delta,direction_sha=C.R.sha(delta),grid_sha=sig,retained=checked)
        C.R.emit('physical-grid-extension-archive',archive=archive,field=C.R.sha(y),direction=sha_file(direction),
                 source_parent=C.R.sha(earlier),source_end=C.R.sha(c),factor=scale,retained=len(checked),
                 new_grid=sig,whole_continuous_proof=False)
        return
    C.R.emit('no-tested-expanded-grid-interpolant-accepted',new_grid=sig,original_principal_walls=len(retained))
