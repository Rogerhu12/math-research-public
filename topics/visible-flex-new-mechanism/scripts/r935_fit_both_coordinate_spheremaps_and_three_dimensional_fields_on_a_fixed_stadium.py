"""Continue one of the two real material tensors from the radial image-preserving path and change complete positions."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from r935_material_stadium_between_two_displaced_parallel_planar_ports import HEIGHT,D_UPPER,MATERIAL,MARKS
from r935_physical_coordinate_shears_and_parallel_bodies_on_the_marked_stadium import PhysicalBasis,HILL_RADIUS,HILL_CURVATURE,TRANSITION
from r935_two_hard_disks_and_spherical_material_actions_on_the_stadium import RaySpace
from r935_signed_elliptic_side_and_physical_coordinates_on_the_radial_stadium import SideMesh,methods



def native(o):
    if isinstance(o,np.ndarray):return o.tolist()
    if isinstance(o,np.generic):return o.item()
    raise TypeError(type(o).__name__)


def score(r):
    return float(np.log1p(r['eta'])+.18*np.log1p(r['rms'])+2*np.log1p(max(0,r['k_tau']-1))+
                 .5*np.log1p(max(0,r['signed_side_model_debt']))+1.5*np.log1p(max(0,r['shared_chord']))+4*np.log1p(max(0,-r['ball'])/(.1*r['sample_D'])**2))


def main(cfg,out,parent):
    out.mkdir(exist_ok=True,parents=True);start=time.monotonic_ns();io_ns=0;costs={}
    def pay(name,f):
        t=time.monotonic_ns()
        try:return f()
        finally:
            c=costs.setdefault(name,[0,0]);c[0]+=1;c[1]+=time.monotonic_ns()-t
    t=time.monotonic_ns()
    parent_summary=json.loads((parent/'summary.json').read_text())
    if parent_summary['fixed_sha256']!=cfg['target'] or parent_summary['accepted_steps']!=0:
        raise ValueError('unexpected measured coordinate-shear parent')
    io_ns+=time.monotonic_ns()-t
    W=pay('construct the actual material, star ray charts, and free Cartesian spaces',lambda:RaySpace(cfg))
    q0=np.zeros(W.dim)
    grids=[pay('evaluate actual initial tensor and diameter on the material labels',lambda g=g:SideMesh(W,q0,g))
           for g in cfg['training']+[cfg['validation']]]
    train=grids[:-1];hold=grids[-1]
    phase=np.pi*np.asarray(cfg['training_phases']);ind=np.pi*np.asarray(cfg['independent_phases'])
    desc=parent_summary['fixed_descriptor']
    SHA=hashlib.sha256(json.dumps(desc,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    if SHA!=cfg['target']:raise ValueError('incorrect frozen identity')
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
    zero=read(q,hold,ind)[0]
    doc['independent_uncorrected_radial_action']=zero
    doc['direct_shear_parent']=dict(run=cfg['parent_run'],costs=parent_summary['costs'],independent=parent_summary['independent'])
    seeds=[('pure radial action',q.copy())]
    for j,mode in enumerate(W.modes):
        x=q.copy();x[1+j]=1.;seeds.append(('individual sphere registration '+str(mode),x))
    best=None
    for name,x in seeds:
        obs=[read(x,g,phase)[0] for g in train]
        value=max(score(r) for r in obs)
        doc['seeds'].append(dict(field=name,coefficients=x[:W.leading],observations=[compact(r) for r in obs]))
        if best is None or value<best[0]:best=(value,x.copy())
    q=best[1];doc['opening_controls']=q.tolist();cp()
    print('PROJECTIVE_OPEN',cfg['terrain'],SHA,compact(zero),q[:W.leading],flush=True)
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
    doc['greatest_physical_ray_residual']=W.max_root_error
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
    doc['space_coordinate_norm']=float(np.linalg.norm(q[W.leading:]))
    doc['port_traces']=pay('check all six real planar disk interface traces',seams)
    cp();bad=max(final['phases'],key=lambda r:r['eta']);kg=max(final['phases'],key=lambda r:r['k_tau'])
    ball=min(final['phases'],key=lambda r:r['minimum_signed_squared_ball'])
    print('RADIAL_ACTION_FINAL',SHA,doc['accepted_steps'],sum(c[0] for c in costs.values()),doc['exclusive_ns'],compact(final),
          'gram',bad,'curvature',kg['beta'],kg['curvature_point'],'contact',ball['beta'],ball['ball'],flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--config',type=Path,required=True);ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--parent',type=Path,default=Path('parent'))
    args=ap.parse_args();main(json.loads(args.config.read_text()),args.output,args.parent)
