"""Optimize one returned H83 branch using new common spatial anisotropy windows and independent source/target contact replay."""
import argparse
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path
import time
import numpy as np
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_time_resolved_affine_and_conformal_motions_of_the_complete_shell import Moving,identity,candidate_windows
from r935_supports_and_two_endpoints_after_time_resolved_linear_and_conformal_motion import verify


def run(cfg,mode,branch,first,second,third,out):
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
             whole_path_qualification=False,controls=None,status='restoring two official continued bodies')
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
        orig,center,previous=io(lambda:[json.loads(f.read_text()) for f in (first,second,third)])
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
        if previous['fixed_metric_sha256']!=digest or previous['mode']!=mode or previous['branch']!=branch or previous['status']!='returned':
            raise ValueError('the returned H86 branch does not match both original inputs')
        if cfg['parents'][mode][str(branch)].get('controls') is not None and previous['controls']!=cfg['parents'][mode][str(branch)]['controls']:
            raise ValueError('the restored ambient coefficient array differs')
        parent=cfg['parents'][mode][str(branch)]
        if previous['accepted']!=parent['accepted'] or previous['exclusive_science_ns']!=parent['fee']:
            raise ValueError('the event and cost do not match the selected physical return')
        prior=np.asarray(previous['controls'])
        doc.update(previous_ambient_run=cfg['parents'][mode][str(branch)],previous_spatial_updates=previous['accepted'],
                   previous_spatial_fee_ns=previous['exclusive_science_ns'],previous_controls=previous['controls'],
                   previous_held=previous['held']['metrics'],previous_two_handed_bound=previous['directed']['relative_lower']);save()
        grids=[paid('rebuild both actual prior ambient and material legs from the archived spatial fields',
                     lambda g=g:Moving(orig,a,previous,g,cfg)) for g in cfg['grids']]
        knots=cfg['knots']
        q=np.tile(identity(),(2,len(knots),1))
        times=sorted(set(cfg['loads'])|set(knots))
        def train(x):
            return [paid('all true new two-jet spatial and material rows on each independent work grid',
                         lambda g=g:g.read(x,times)) for g in grids[:2]]
        def merit(obs):
            def loss(row):
                eta,k,gap,amp=row['metrics'];w=cfg['merit_weights']
                return eta+w[0]*max(0,k-1)+w[1]*max(0,-gap)+w[2]*max(0,.3-amp)
            s=[loss(o) for o in obs];return float(max(s)+.25*np.mean(s))
        best_obs=train(q);best=merit(best_obs);doc.update(initial=best_obs,controls=q.tolist(),current_merit=best);save()
        def trial(x,kind):
            nonlocal q,best,best_obs
            try:o=train(x)
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as ex:
                doc['trials'].append(dict(kind=kind,error=repr(ex)));return False
            sc=merit(o);yes=sc<best-1e-8
            doc['trials'].append(dict(kind=kind,score=sc,metrics=[s['metrics'] for s in o],accepted=yes))
            if yes:
                best=sc;q=x.copy();best_obs=o;doc['accepted']+=1
                doc.update(controls=q.tolist(),current_merit=best,design=o)
            return yes
        for sweep in range(cfg['sweeps']):
            componentwise=q.copy()
            schedule=[(i,j) for j in range(len(knots)-1,0,-1) for i in (1,0)]
            for i,j in schedule:
                if (time.monotonic_ns()-start)*1e-9>cfg['seconds']-cfg['reserve']:break
                try:
                    offers,info=paid('finite common spatial anisotropy and Euclidean conformal level sets',
                        lambda:candidate_windows(grids[:2],q,i,j,cfg))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:
                    doc['proposals'].append(dict(sweep=sweep,leg=i,knot=j,error=repr(ex)));save();continue
                # The unmodified actual source at this knot yields each complete proposed transform.
                # All other knots, including both identical central poses, retain their own controls.
                base=q.copy()
                if offers:componentwise[i,j]=offers[0][0]
                doc['proposals'].append(dict(sweep=sweep,leg=i,knot=j,source=info,offered=len(offers)))
                for row,meta in offers:
                    for h in cfg['line']:
                        cand=base.copy();cand[i,j]=(1-h)*base[i,j]+h*row
                        trial(cand,dict(leg=i,knot=j,weight=h,proposal=meta))
                save()
            initial=q.copy()
            for h in cfg['line']:
                trial((1-h)*initial+h*componentwise,dict(kind='simultaneous full two-leg nodal update',weight=h))
            save()
            if (time.monotonic_ns()-start)*1e-9>cfg['seconds']-cfg['reserve']:break
        # Six independent, invertible Cartesian shear parameters per knot are free after the scalar cone search.
        rng=np.random.default_rng(cfg['seed']+branch+13*(mode=='new3'))
        for n in range(cfg['shear_trials']):
            if (time.monotonic_ns()-start)*1e-9>cfg['seconds']-cfg['reserve']:break
            leg=n%2;j=1+(n//2)%(len(knots)-1);v=rng.normal(size=6);v/=np.linalg.norm(v)
            base=q.copy()
            for sign in (1.,-1.):
                cand=base.copy();cand[leg,j,11:]+=sign*cfg['shear_size']*v
                trial(cand,dict(leg=leg,knot=j,free_cartesian_shear=(sign*v).tolist()))
            save()
        held=paid('independent, denser, newly phased full Cartesian grid',lambda:grids[2].read(q,cfg['held_loads']))
        doc.update(held=held,controls=q.tolist(),status='physical endpoint returned; enclosing its two marked clouds');save()
        witness=paid('directed two-handed endpoints, true chord labels and whole initial diameter bound',
                     lambda:verify(orig,a,prior,previous['directed'],q,grids[2],cfg))
        D=Q(witness['diameter_upper'])
        doc.update(directed=witness)
        final=paid('independent original curvature and undivided balls at the whole initial diameter upper bound',
                   lambda:grids[2].read(q,cfg['held_loads'],D))
        doc.update(at_whole_D=final,status='returned',whole_reach_enclosed=False,all_material_times_enclosed=False);save()
        print('ACTUAL_TIME_RESOLVED_COMMON_WINDOW',mode,branch,doc['accepted'],len(doc['trials']),held['metrics'],float(D),
              float(Q(witness['relative_lower'])),final['metrics'],doc['exclusive_science_ns'],flush=True)
    except Exception as e:
        doc.update(status='interrupted after saved work',exception=repr(e));save();raise


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--mode',choices=('2','new3'),required=True);p.add_argument('--branch',type=int,required=True)
    for n in ('config','bicycle','centered','ambient','output'):p.add_argument('--'+n,type=Path,required=True)
    v=p.parse_args();run(json.loads(v.config.read_text()),v.mode,v.branch,v.bicycle,v.centered,v.ambient,v.output)
