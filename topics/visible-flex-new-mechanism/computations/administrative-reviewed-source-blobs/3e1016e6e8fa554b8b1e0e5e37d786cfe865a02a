"""Optimize one returned H83 branch using two actual ambient maps and independent source/target contact replay."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_global_ambient_conformal_motion_and_ordered_normal_ratio_transform import controls
from r935_two_ambient_shells_with_common_metric_and_all_ordered_spatial_contacts import World,direction
from r935_directed_full_diameter_and_material_witnesses_after_global_ambient_motion import verify


def run(cfg,mode,branch,first,second,out):
    start=time.monotonic_ns();io_ns=0;cost={}
    def io(fn):
        nonlocal io_ns
        a=time.monotonic_ns()
        try:return fn()
        finally:io_ns+=time.monotonic_ns()-a
    def paid(k,fn):
        a=time.monotonic_ns()
        try:return fn()
        finally:
            v=cost.setdefault(k,[0,0]);v[0]+=1;v[1]+=time.monotonic_ns()-a
    io(lambda:out.mkdir(exist_ok=True,parents=True))
    doc=dict(identity=cfg['identity'],mode=mode,branch=branch,accepted=0,trials=[],proposals=[],costs=cost,
             whole_path_qualification=False,controls=np.zeros((3,10)).tolist(),status='restoring two official continued bodies')
    def save():
        e=time.monotonic_ns()-start-io_ns
        k='all remaining scientific choices and array assembly'
        cost[k]=[1,max(0,e-sum(v[1] for j,v in cost.items() if j!=k))];doc['exclusive_science_ns']=e
        def write():
            f=out/'summary.tmp';f.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n')
            f.replace(out/'summary.json')
        io(write)
    save()
    try:
        orig,center=io(lambda:[json.loads(f.read_text()) for f in (first,second)])
        bind=cfg['modes'][mode];digest=hashlib.sha256(json.dumps(orig['descriptor'],sort_keys=True,separators=(',',':')).encode()).hexdigest()
        if digest!=bind['source']['metric'] or orig['fixed_metric_sha256']!=digest or center['fixed_metric_sha256']!=digest:
            raise ValueError('mismatched physical metric')
        a=orig['branches'][branch];b=center['branches'][branch]
        if (b['accepted']!=0 or b['current_controls'][0]!=0 or a['power_controls']!=b['restored_power_controls']
                or a['fields']!=b['restored_fields'] or orig['mode']!=mode or center['mode']!=mode):
            raise ValueError('saved centered primitive is not the archived branch selected for this continuation')
        doc.update(fixed_metric_sha256=digest,descriptor=orig['descriptor'],official_sources=bind,
                   prior_separate_science_ns=[x['exclusive_science_ns'] for x in (orig,center)],
                   restored_history=[a['restored_branch_updates'],a['accepted'],b['accepted']],
                   restored_power_controls=a['power_controls'],restored_fields=a['fields'],
                   original_parent_held_metrics=b['held']['metrics'],original_parent_directed_ratio=b['whole_D_material_ratio_lower'],
                   middle_partial_image_witness=a['partial_image_change_certified'],status='fitting the complete two physical legs');save()
        grids=[paid('construct material charts from the original saved polynomial and compact fields',
                     lambda g=g:World(orig,a,g,cfg)) for g in cfg['grids']]
        q=np.zeros((3,10));timepoints=cfg['loads'];rng=np.random.default_rng(cfg['seed']+branch+31*(mode=='new3'))
        def train(x):
            return [paid('new complete finite physical replay and both orthogonal registrations',lambda g=g:g.read(x,timepoints))
                    for g in grids[:2]]
        def merit(obs):
            def loss(row):
                eta,k,gap,amp=row['metrics']
                return eta+cfg['merit_weights'][0]*max(0,k-1)+cfg['merit_weights'][1]*max(0,-gap)+cfg['merit_weights'][2]*max(0,.3-amp)
            s=[loss(o) for o in obs];return float(max(s)+.25*np.mean(s))
        best_obs=train(q);best=merit(best_obs);doc.update(initial=best_obs,current_merit=best);save()
        def trial(x,name):
            nonlocal q,best,best_obs
            try:obs=train(x)
            except (ValueError,np.linalg.LinAlgError,FloatingPointError) as e:
                doc['trials'].append(dict(method=name,error=repr(e),q=x.tolist()));return False
            score=merit(obs);yes=score<best-1e-8
            doc['trials'].append(dict(method=name,q=x.tolist(),metrics=[o['metrics'] for o in obs],merit=score,accepted=yes))
            if yes:
                q=x.copy();best=score;best_obs=obs;doc['accepted']+=1
                doc.update(controls=q.tolist(),current_merit=best,design=best_obs)
            return yes
        paid('identify all actual ordered partners at the source before applying any conformal motion',
             lambda:grids[0].active(q,timepoints,cfg['active']))
        def candidates():
            xs=[np.zeros((3,10))]
            for j in range(cfg['conformal_samples']):
                x=np.zeros((3,10));x[:,:4]=rng.normal(size=(3,4))*np.asarray(cfg['seed_step'])
                if j%3:x[0]=0
                if j%2:x[2]=0
                xs.append(x)
            kept=[]
            for x in xs:
                s,count=grids[0].preview(x,timepoints)
                kept.append((float(s@cfg['surrogate_weights']),count,x,s))
            return sorted(kept,key=lambda v:v[0])[:cfg['keep_seeds']]
        seeds=paid('actual conformal spectra and ordered signed chord extrema on both moving legs',candidates)
        for val,n,x,s in seeds:
            doc['proposals'].append(dict(method='all conformal source extrema',score=val,exact_core_clouds=n,peaks=s.tolist()))
            if np.any(x):trial(x,'complete finite ambient conformal candidate')
        save()
        for j in range(cfg['iterations']):
            if (time.monotonic_ns()-start)/1e9>cfg['seconds']-cfg['reserve']:break
            # Frozen-initial and fully moving-initial constructions are both available.
            ids=np.arange(30) if j%3!=0 else np.arange(10,30)
            h=np.take(np.tile(cfg['steps'],3),ids)*(.82**(j//4))
            d,info=paid('differentiate actual shared physical rows and solve the finite epigraph program',
                lambda:direction(grids[:2],q,timepoints,ids,np.asarray(cfg['lp_weights'][j%len(cfg['lp_weights'])]),h,cfg['active']))
            doc['proposals'].append(dict(method='complete Cartesian two-leg correction',columns=ids.tolist(),linear_model=info))
            if d is not None:
                base=q.copy()
                for fac in cfg['line']:
                    trial(base+fac*d,'ordered normal contacts, full strain and endpoint material loading')
            save()
        held=paid('independent, denser, newly phased full Cartesian grid',lambda:grids[2].read(q,cfg['held_loads']))
        doc.update(held=held,controls=q.tolist(),status='physical endpoint returned; enclosing its two marked clouds');save()
        witness=paid('directed two-handed endpoints, true chord labels and whole initial diameter bound',
                     lambda:verify(orig,a,q,grids[2],cfg))
        D=Q(witness['diameter_upper'])
        doc.update(directed=witness)
        final=paid('independent original curvature and undivided balls at the whole initial diameter upper bound',
                   lambda:grids[2].read(q,cfg['held_loads'],D))
        doc.update(at_whole_D=final,status='returned',whole_reach_enclosed=False,all_material_times_enclosed=False);save()
        print('ACTUAL_AMBIENT_RETURN',mode,branch,doc['accepted'],len(doc['trials']),held['metrics'],float(D),
              float(Q(witness['relative_lower'])),final['metrics'],doc['exclusive_science_ns'],flush=True)
    except Exception as e:
        doc.update(status='interrupted after saved work',exception=repr(e));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mode',choices=('2','new3'),required=True);p.add_argument('--branch',type=int,required=True)
    for n in ('config','bicycle','centered','output'):p.add_argument('--'+n,type=Path,required=True)
    v=p.parse_args();run(json.loads(v.config.read_text()),v.mode,v.branch,v.bicycle,v.centered,v.output)
