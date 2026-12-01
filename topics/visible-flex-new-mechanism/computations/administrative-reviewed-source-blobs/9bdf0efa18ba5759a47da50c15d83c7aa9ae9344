"""Initialize a new two-sided positive material fit from each genuine returned octic trajectory."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path
from time import monotonic_ns
import numpy as np
from scipy.linalg import solve
from r935_continue_the_two_returned_octic_states_by_free_positive_temporal_numerators import OcticWorld
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import Jacobi
from r935_continue_the_calibrated_quartic_sphere_by_its_real_twofold_bending import native
from r935_coupled_threefold_and_thirteenfold_position_clocks_on_two_physical_legs import block,expand
from r935_the_bounded_high_order_response_of_the_two_actual_secondary_bodies import read
from r935_two_native_label_charts_and_saved_secondary_contacts_at_their_original_loads import history
from r935_affine_reproduction_and_normalized_spherical_controls_for_the_returned_octic_paths import (
    AveragedPath,all_time_gram)
from r935_directed_endpoints_of_the_two_affine_reproducing_spherical_paths import End,both_ends
from r935_reopen_thin_material_tangents_and_retain_all_previous_octic_contacts import retained_grid,chord_seed,reopen


def run(cfg,files,out,pair):
    start=monotonic_ns();excluded=0;cost={}
    doc=dict(identity=cfg['identity'],pair=pair,source=cfg['source'],status='restoring',branches=[],
        qualified=False,physical_clock='R=diag(-1,-1,1); Y0(1-S5(2u),n) then R Y1(S5(2u-1),R n); S5(t)=10t^3-15t^4+6t^5')
    def io(fn):
        nonlocal excluded
        t=monotonic_ns()
        try:return fn()
        finally:excluded+=monotonic_ns()-t
    def pay(label,fn):
        before=monotonic_ns();old=excluded
        try:return fn()
        finally:
            row=cost.setdefault(label,[0,0]);row[0]+=1;row[1]+=monotonic_ns()-before-(excluded-old)
    def save():
        fee=monotonic_ns()-start-excluded
        doc['exclusive_science_ns']=fee;doc['costs']={**cost,'other numerical and active work':[1,fee-sum(v[1] for v in cost.values())]}
        def write():
            p=out/'summary.tmp';p.write_text(json.dumps(doc,default=native,allow_nan=False,separators=(',',':'))+'\n');p.replace(out/'summary.json')
        io(write)
    def say(*args):io(lambda:print(*args,flush=True))
    io(lambda:out.mkdir(parents=True,exist_ok=True));save()
    try:
        prev,clocks,old,donor=io(lambda:[json.loads(p.read_text()) for p in files])
        docs=(prev,clocks,old,donor)
        for k,p in zip(('source','coupled','original','donor'),docs,strict=True):
            if p['exclusive_science_ns']!=cfg[k]['fee']:raise ValueError('different exclusive ledger in '+k)
        if (prev['parent_cost_ns']!=clocks['exclusive_science_ns'] or clocks['original_fee']!=old['exclusive_science_ns']
            or clocks['donor_fee']!=donor['exclusive_science_ns'] or any(
              d['fixed_metric_sha256']!=cfg['original']['metric'] for d in (prev,clocks,old)) or
            [x['accepted'] for x in prev['branches']]!=cfg['source']['updates'] or
            [x['accepted'] for x in clocks['branches']]!=cfg['coupled']['updates']):
            raise ValueError('the four true returned states, their ancestry, or the original metric disagree')
        w=pay('restore the fixed octic middle, its original and transferred Cartesian fields',lambda:OcticWorld(old,donor))
        j=len(w.fields);powers=[expand(w.powers(i),block(len(w.modes),j)) for i in range(2)]
        w.fields.extend([{int(k):[Jacobi(r['alpha'],r['co']) for r in v] for k,v in f.items()}
                         for f in clocks['all_new_polar_fields']])
        w.dimension+=18
        grids=[pay('build physical evaluation charts',lambda g=g:w.chart(g)) for g in cfg['grids']]
        site=pay('original two-leg material quadrature for the positive kernels',lambda:w.chart(cfg['sites']))
        named,req=pay('all recorded physical partners, curvatures and Grams at original loads',
            lambda:retained_grid(w,prev,grids[-1],cfg['history_stride']))
        for grid in [site,named,*grids]:
            for side,c in enumerate(grid[:2]):c.patch_leg=side
        doc.update(fixed_metric_sha256=w.digest,parents_exclusive_ns={k:v['fee'] for k,v in cfg.items() if isinstance(v,dict) and 'fee' in v},
            previous_history_labels=named[0].labels,previous_history_requests=req)
        save()
        for index in cfg['pairs'][pair]:
            b=prev['branches'][index];a=clocks['branches'][b['parent']]
            if a['accepted']!=b['inherited_updates']:raise ValueError('wrong corresponding native clock')
            p=powers[a['parent']]
            for choice in cfg['branches']:
                keep=choice['protect_original_first_velocity']
                path=pay('fit physical positions on both legs at all Bernstein load nodes',lambda:AveragedPath(
                    site,p,np.asarray(b['free']),a['high'],b['patches'],choice['degree'],choice['lambda'],cfg['time_degree']))
                q=path.seed.copy()
                if choice['chord']:
                    q,proposal=pay('generate a free terminal or initial material-chord control step',lambda:chord_seed(
                        path,grids[1],q,keep,cfg['chord_goal']))
                else:proposal=dict(chord_requested=False)
                st=dict(source_branch=index,inherited_patch_updates=b['accepted'],inherited_clock_updates=a['accepted'],
                        choice=choice,initial_chord_proposal=proposal,affine_fit_ranks=path.affine_ranks,
                        sites=[v.tolist() for v in path.axes],source_velocity=path.slope,coefficients=q,
                        accepted=0,trials=[],status='fitted seed')
                doc['branches'].append(st);save()
                def observation(y):
                    return [read(g,None,y,keep,cfg['train_loads'],cfg,piece=path.piece) for g in grids[:2]]+[
                        history(named,req,None,y,keep,cfg,piece=path.piece)]
                def merit(obs,goal):
                    vals=[x['score'] for x in obs]
                    return max(vals)+.16*np.mean(vals)+cfg['retention']*max(0.,goal-min(x['metrics'][3] for x in obs))
                try:
                    obs=pay('actual resulting spacetime shape and dates of old peaks',lambda:observation(q))
                    goal=min(.3,min(v['metrics'][3] for v in obs));score=merit(obs,goal)
                    st.update(started_metrics=[v['metrics'] for v in obs],score=score);save()
                    for step,phase in enumerate(cfg['orders']):
                        if keep and phase==1:continue
                        n=q.shape[2];per=cfg['columns']
                        # Include affine columns and sites nearest the current observed bad material points.
                        hot=[]
                        for v in obs[:2]:
                            for r in sorted(v['phases'],key=lambda g:g['curvature_ratio'],reverse=True)[:2]:
                                hot.extend((r['leg'],np.asarray(p)) for p in [r['curvature_label'],*r['ball_pair'][1:]])
                        near=[3+int(np.argmin(np.sum((path.axes[side]-n0)**2,axis=1))) for side,n0 in hot]
                        ix=np.array(list(dict.fromkeys([0,1,2,*near,*np.roll(np.arange(3,n),-7*step).tolist()]))[:per])
                        def sys():
                            terms=[read(g,None,q,keep,cfg['train_loads'],cfg,phase,ix,piece=path.piece) for g in grids[:2]]
                            terms.append(history(named,req,None,q,keep,cfg,phase,ix,piece=path.piece))
                            A,h=reopen(path,grids[0],named,req,q,keep,phase,ix,cfg)
                            return A+sum(v[1] for v in terms),h+sum(v[2] for v in terms)
                        A,h=pay('coupled metric ball curvature material and thin-singular-value equations',sys)
                        scale=np.maximum(.015,np.sqrt(np.maximum(0.,np.diag(A))))
                        d=solve(A/scale[:,None]/scale[None,:]+cfg['ridge']**2*np.eye(len(h)),h/scale,assume_a='pos')/scale
                        d=d[1:].reshape(2,len(ix),3);d*=min(1.,cfg['trust']/max(1.e-12,np.max(abs(d))))
                        best=None
                        for v in cfg['scales']:
                            trial=q.copy()
                            for side in range(2):trial[side,phase,ix]+=v*d[side]
                            rec=dict(order=phase,columns=ix,gain=v);st['trials'].append(rec)
                            try:
                                candidate=pay('finite step on the complete physical two-leg surface',lambda:observation(trial))
                                val=merit(candidate,goal);rec.update(score=val,metrics=[o['metrics'] for o in candidate])
                                if val<score and min(o['metrics'][3] for o in candidate)>=cfg['material_retention']*goal:
                                    score=val;best=trial,candidate,rec
                            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:rec['error']=repr(e)
                        if best is not None:
                            q,obs,rec=best;rec['accepted']=True;st.update(coefficients=q,score=score,accepted=st['accepted']+1)
                        save()
                    ends=[End(w,path.axes[s],path.lam,path.degree,q[s,-1]) for s in (0,1)]
                    z=[path.piece(c,None,q,keep,1.,None,None) for c in grids[-1][:2]]
                    cert=pay('separate complete endpoints, normalized weights and two-handed bounds',lambda:both_ends(*ends,*z,cfg))
                    D=Q(cert['diameter_upper'])
                    held=pay('independent full-radius physical rows',lambda:read(grids[-1],None,q,keep,cfg['held_loads'],cfg,whole=D,piece=path.piece))
                    saved=pay('all old pairs and extreme labels on the final positions at the new full radius',
                              lambda:history(named,req,None,q,keep,cfg,whole=D,piece=path.piece))
                    times=pay('all native time Gram Bernstein coefficients at finite independent tags',lambda:[
                        all_time_gram(path,c,q,keep,cfg['time_bisections']) for c in grids[-1][:2]])
                    st.update(status='returned',endpoint=cert,whole=held,history=saved,finite_tag_time_hulls=times,
                              image_witness=bool(keep and b['protected_first_velocity']) or Q(cert['image_gap'])>0)
                    save();say('AFFINE_SPHERICAL_PATH_RETURN',index,choice['name'],st['accepted'],held['metrics'],
                               saved['metrics'],cert['lower_ratio'],cert['diameter_upper'],st['image_witness'])
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:
                    st.update(status='physical evaluation failed with current coefficients retained',error=repr(e));save()
        doc['status']='completed physical proposals';save()
    except Exception as e:
        doc.update(status='interrupted with all fitted states retained',error=repr(e));raise
    finally:save();say('AFFINE_SPHERICAL_PATH_EXCLUSIVE_NS',doc['exclusive_science_ns'])


if __name__=='__main__':
    a=argparse.ArgumentParser()
    for name in ('config','source','coupled','original','donor','out'):a.add_argument('--'+name,type=Path,required=True)
    a.add_argument('--pair',type=int,required=True)
    v=a.parse_args();run(json.loads(v.config.read_text()),[v.source,v.coupled,v.original,v.donor],v.out,v.pair)
