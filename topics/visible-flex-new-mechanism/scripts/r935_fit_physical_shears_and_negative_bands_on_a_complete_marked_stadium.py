"""Solve from bounded physical coordinate shears and a free space field on one explicitly identified fixed material."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from r935_material_stadium_between_two_displaced_parallel_planar_ports import HEIGHT,D_UPPER,MATERIAL,MARKS
from r935_physical_coordinate_shears_and_parallel_bodies_on_the_marked_stadium import PhysicalBasis,HILL_RADIUS,HILL_CURVATURE,TRANSITION
from r935_global_upper_and_two_sided_tangent_fits_in_physical_coordinates import methods
from r935_actual_time_dependent_geometry_on_the_rounded_stadium_sphere import Mesh


def native(o):
    if isinstance(o,np.ndarray):return o.tolist()
    if isinstance(o,np.generic):return o.item()
    raise TypeError(type(o).__name__)


def score(r):
    return float(np.log1p(r['eta'])+.18*np.log1p(r['rms'])+2*np.log1p(max(0,r['k_tau']-1))+
                 1.5*np.log1p(max(0,r['shared_chord']))+4*np.log1p(max(0,-r['ball'])/(.1*r['sample_D'])**2))


def main(cfg,out,parent):
    out.mkdir(exist_ok=True,parents=True);start=time.monotonic_ns();io_ns=0;costs={}
    def pay(name,f):
        t=time.monotonic_ns()
        try:return f()
        finally:
            c=costs.setdefault(name,[0,0]);c[0]+=1;c[1]+=time.monotonic_ns()-t
    saved=None;parent_summary=None
    if cfg['terrain']=='original':
        t=time.monotonic_ns()
        parent_summary=json.loads((parent/'summary.json').read_text())
        io_ns+=time.monotonic_ns()-t
        if parent_summary['accepted_steps']!=34 or parent_summary['fixed_sha256']!=cfg['h43_sha']:
            raise ValueError('unexpected H43 parent')
        saved=np.asarray(parent_summary['controls'])
    W=pay('actual marked material, convex core and physical space fields',lambda:PhysicalBasis(cfg,saved))
    q0=np.zeros(W.dim)
    grids=[pay('evaluate actual initial tensor and diameter on the material labels',lambda g=g:Mesh(W,q0,g))
           for g in cfg['training']+[cfg['validation']]]
    train=grids[:-1];hold=grids[-1]
    phase=np.pi*np.asarray(cfg['training_phases']);ind=np.pi*np.asarray(cfg['independent_phases'])
    if parent_summary is not None:
        desc=parent_summary['fixed_descriptor']
    else:
        desc=dict(identity='entire initial true marked sphere with four broad radial hills and one visible fixed lower relief',
                  mother=cfg['geometry_version'],centers_upper=[[-.53,-.46],[-.53,.46]],
                  centers_lower=[[.53,-.46],[.53,.46]],radius=HILL_RADIUS,
                  derivative_cap=HILL_CURVATURE,end_width=TRANSITION,lower_fixed_center=[-.84,0.],
                  lower_fixed_radius=.18,marks=MARKS,time_zero_fixed_pointwise=True)
    SHA=hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if parent_summary is not None and SHA!=cfg['h43_sha']:raise ValueError('incorrect frozen identity')
    doc=dict(identity=cfg['identity'],fixed_descriptor=desc,fixed_sha256=SHA,initial_D_upper=D_UPPER,
             hard_two_handed_lower=MATERIAL,controls=None,seeds=[],accepted_steps=0,history=[],
             finite_input_only=True,continuous_qualification=False,qualified=False)
    q=q0.copy()
    def cp():
        nonlocal io_ns
        t=time.monotonic_ns();outer='unblocked numerical setup and trial selection'
        rest=t-start-io_ns-sum(v[1] for k,v in costs.items() if k!=outer);costs[outer]=[1,max(0,rest)]
        doc.update(controls=q.tolist(),costs=costs,exclusive_ns=sum(v[1] for v in costs.values()))
        f=out/'summary.tmp'
        f.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n')
        f.replace(out/'summary.json');io_ns+=time.monotonic_ns()-t
    cached={}
    def read(x,g,ph,j=False):
        key=(x.tobytes(),id(g),tuple(ph),j)
        if key not in cached:
            val=pay('three metric entries, signed curvature, ordered normal balls and marked contacts at actual times',
                    lambda:g.residuals(x,ph,j,cfg['rows']))
            if len(cached)>12:cached.clear()
            cached[key]=val
        return cached[key]
    def compact(r):return {k:v for k,v in r.items() if k not in ('phases','short_long_partners')}
    zero=read(q,hold,ind)[0];doc['independent_direct_physical_height_shear']=zero
    best=None
    seeds=[('physical height shear',np.zeros(W.leading))]
    for i,name in enumerate(['original rotating image','true parallel body of sheared inner core','actual H43 retained body'][:W.leading]):
        for amp in cfg['opening_blends']:
            v=np.zeros(W.leading);v[i]=amp
            seeds.append((name+' '+str(amp),v))
    doc['parent_run']=cfg.get('parent_run');doc['parent_actual_independent']=None if parent_summary is None else parent_summary['independent']
    for tag,amp in seeds:
        x=q0.copy();x[:W.leading]=amp
        try:obs=[read(x,g,phase)[0] for g in train]
        except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
            doc['seeds'].append(dict(field=tag,coefficients=amp,error=repr(ex)));continue
        rec=dict(field=tag,coefficients=amp,observations=[compact(r) for r in obs],worst_score=max(map(score,obs)))
        doc['seeds'].append(rec)
        if best is None or rec['worst_score']<best[0]:best=(rec['worst_score'],x.copy())
    if best is None:raise ValueError('each genuine physical candidate failed regular evaluation')
    # The one-sided global shear is the independent physical start. Other complete paths remain true finite directions.
    doc['best_comparison_controls']=best[1].tolist()
    q=q0.copy();doc['opening_controls']=q.tolist();cp()
    print('PHYSICAL_OPEN',cfg['terrain'],SHA,compact(zero),[(r['field'],r.get('worst_score')) for r in doc['seeds']],q[:W.leading],flush=True)
    for e in range(cfg['iterations']):
        if (time.monotonic_ns()-start)/1e9>cfg['seconds']-cfg['reserve']:break
        old=[read(q,g,phase,True) for g in train]
        ds,model=pay('joint finite two-jet shape rows and physical-coordinate tangent-ball projections',
                     lambda:methods(q,W,train,phase,old,e,cfg))
        rec=dict(base=[compact(r) for r,rows in old],model=model,trials=[]);doc['history'].append(rec);ok=False
        for name,d in ds:
            for t in cfg['scales']:
                if np.max(abs(t*d))<1e-12:continue
                x=q+t*d
                try:obs=[read(x,g,phase)[0] for g in train]
                except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                    rec['trials'].append(dict(method=name,scale=t,error=repr(ex)));continue
                ok=bool(all(score(r)<score(z)-1e-7 and r['min_distinct_node_distance']>1e-11 for r,(z,_) in zip(obs,old)))
                rec['trials'].append(dict(method=name,scale=t,readings=[compact(r) for r in obs],accepted=ok))
                if ok:q=x;doc['accepted_steps']+=1;rec['accepted_controls']=q.tolist();break
            if ok:break
        cp();print('PHYSICAL_STEP',e,ok,[compact(r) for r,_ in old],flush=True)
        if not ok:break
    final=read(q,hold,ind)[0];doc['independent']=final
    doc['independent_registration']=pay('register the same two-handed material labels on independent phase specimens',
                                       lambda:hold.registered(q,ind[::2]))
    # The hard interface makes all these traces directly observable from a single physical definition.
    def seams():
        p=2*np.pi*(np.arange(63)+.289)/63
        ret=[]
        for y in [1.,4.]:
            for b in ind:
                u=np.full_like(p,y);v=W.six(u,p,b,q);z=W.six(u,p,0.,q)
                if y==1:z[:,0,0]+=2*(np.cos(b)-1);z[:,0,1]-=2*np.sin(b)
                ret.append(dict(u=y,beta=b,peak=np.max(abs(z-v),axis=(0,2))))
        return ret
    doc['port_traces']=pay('check all six real planar disk interface traces',seams)
    cp();bad=max(final['phases'],key=lambda r:r['eta']);kg=max(final['phases'],key=lambda r:r['k_tau'])
    ball=min(final['phases'],key=lambda r:r['minimum_signed_squared_ball'])
    print('PHYSICAL_FINAL',SHA,doc['accepted_steps'],sum(c[0] for c in costs.values()),doc['exclusive_ns'],compact(final),
          'gram',bad,'curvature',kg['beta'],kg['curvature_point'],'contact',ball['beta'],ball['ball'],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=Path,required=True);ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--parent',type=Path,default=Path('parent'))
    args=ap.parse_args();main(json.loads(args.config.read_text()),args.output,args.parent)
