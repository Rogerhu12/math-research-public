"""Resume unreturned R940C strong-position actions from their actual scientific checkpoint."""
import argparse,json
from pathlib import Path
import numpy as np
from r940c_continue_the_actual_closed_force_position_using_both_real_material_laplacians import (
    checkpoint_io,RULES,current,Meridian,ID,old_grid,GreenReturn,ForceParent,Strong,check,Model,labels,
    sheet_controls,keys,site,observe,small,preview,useful,cost,SCIENCE,measured,listify)

def main(orig,child,screw,disk,shoulder,boost,green,force,partial,out):
    out.mkdir(parents=True,exist_ok=True);arrays={}
    pp=next(partial.rglob('true-tangential-force.npz'))
    st=json.loads(pp.with_name('summary.json').read_text())
    if st['parent']!=46532535492 or st['fixed_metric']!=ID or st['complete']:raise ValueError('not the partial true force operation')
    with np.load(pp,allow_pickle=False) as f:arrays={k:f[k] for k in f.files}
    st['resumed_partial_run']=46543301636
    st['previous_counted_exclusive_ns']=st.get('exclusive_scientific_ns')
    st['previous_retained_science']=st.get('science')
    st['previous_uncheckpointed_computation_ns']=None
    st['reused_full_actions']=[];st['new_complete_actions']=[];st['rebuilt_missing_model_inputs']=[]
    st.pop('error',None)
    summary=dict(complete=st['complete'],old_exclusive=st['previous_counted_exclusive_ns'],
                 saved_full=[(r['index'],r['gain'],len(r['read']),r['passed']) for r in st['full']],
                 saved_directions=[(r['index'],len(r['trials'])) for r in st['proposals']],
                 initial_grids=len(st.get('parent_on_augmented_grids',[])),stored_npz_keys=list(arrays),
                 original_update_rows=st['updates'],has_held='held_out' in st)
    print('RECEIVED_ORIGINAL_C_FORCE '+json.dumps(summary,default=listify,separators=(',',':')),flush=True)
    @checkpoint_io
    def save():
        st['science']=SCIENCE;st['exclusive_scientific_ns']=sum(v['exclusive_ns'] for v in SCIENCE.values())
        f=out/'summary.tmp';f.write_text(json.dumps(st,default=listify,allow_nan=False,separators=(',',':'))+'\n');f.replace(out/'summary.json')
        f=out/'motion.tmp.npz';np.savez_compressed(f,**arrays);f.replace(out/'true-tangential-force.npz')
    try:
        sp=next(force.rglob('normal-force-position.npz'));parent=json.loads(sp.with_name('summary.json').read_text())
        if not parent['complete'] or parent['parent']!=46524895684 or parent['fixed_metric']!=ID:raise ValueError('wrong whole-force parent')
        gp=next(green.rglob('whole-sphere-green.npz'));gr=json.loads(gp.with_name('summary.json').read_text())
        if gr['updates'] or not gr['complete'] or gr['parent']!=46516958610:raise ValueError('wrong authenticated zero-update Green return')
        retained=None;gain=0.
        if parent['updates']:
            if len(parent['updates'])!=1:raise ValueError('unexpected number of closed physical updates')
            v=parent['updates'][0];gain=v['step']
            with np.load(sp,allow_pickle=False) as ab:retained=ab[f"profile_{v['index']}"]
        base=json.loads(next(shoulder.rglob('summary.json')).read_text())
        with np.load(next(boost.rglob('boosts.npz')),allow_pickle=False) as f:previous={k:f[k] for k in f.files}
        @measured('R940C_remaining_strong_sphere_assembly_all_direction_mixes_and_true_trial_selection')
        def compute_from_received_state():
            mer=Meridian();w,*_=current(orig,child,screw,disk,mer)
            if 'nearby_normal_groups' in st:
                hot=list(map(keys,st['material_sites']));contact=[(keys(a),keys(b),sg) for a,b,sg in st['ordered_pairs']]
                dp=list(map(keys,st['diameter_labels']));D=st['old_D']
                anchors=[(str(n),float(t),float(p),float(width)) for n,t,p,width in st['centres']]
            else:hot,contact,dp,D,anchors=labels(parent)
            st.update(physical_parent_count=parent['physical_parent_count']+len(parent['updates']),old_D=D,diameter_labels=dp,
                      material_sites=hot,ordered_pairs=contact,centres=anchors,force_gain=gain)
            def raw_body(n,k,off):
                raw=old_grid(w,k,n,off,hot,base,previous);gparent=GreenReturn(raw,mer,gr['basis_degree'],None,0.)
                return ForceParent(gparent,mer,parent['basis_degree'],retained,gain)
            first=None
            if 'nearby_normal_groups' not in st:
                first=raw_body(*RULES[0][:3]);more,multiple=sheet_controls(first,mer,D);anchors.extend(more)
                st.update(centres=anchors,nearby_normal_groups=multiple)
            def mesh(n,k,off,origin=None):
                if origin is None:origin=raw_body(n,k,off)
                d=Strong(origin,mer,anchors)
                d.oldpair=[site(d.names,d.material,v) for v in dp];d.hot=np.array([site(d.names,d.material,v) for v in hot],dtype=int)
                d.contact=[(site(d.names,d.material,i),site(d.names,d.material,j),sig) for i,j,sig in contact]
                found=float(np.linalg.norm(np.diff(origin.current(np.array(d.oldpair),0)[:,0],axis=0)))
                if abs(found-D)>1.e-8:raise ArithmeticError('a true physical diameter label or parent changed')
                d.located=True;d.old_d=found;return d
            cache={}
            def grid(i):
                if i not in cache:cache[i]=mesh(*RULES[i][:3],first if i==0 else None)
                return cache[i]
            first_mesh=grid(0);q0=np.zeros(first_mesh.count);use=[0,len(RULES)-1]
            before=st.get('parent_on_augmented_grids');fit={}
            if before is None:
                before=[]
                for i,rule in enumerate(RULES):
                    v=observe(grid(i),q0,rule[3],True);before.append(small(v))
                    if i in use:fit[i]=v
                st.update(parent_on_augmented_grids=before,fixed_metric_identity_errors=[grid(i).fixed_metric_difference for i in range(len(RULES))],
                          sampled_background_metric_eigenvalue_lowers=[float(grid(i).ell.min()) for i in range(len(RULES))]);save()
            signed=st.get('signed_quadratic_checks')
            if signed is None:
                pos=np.unique(np.r_[first_mesh.hot[::5],np.linspace(0,first_mesh.n-1,32,dtype=int)])
                signed=check(first_mesh,pos);st['signed_quadratic_checks']=signed;save()
            if not np.isfinite([[v['relative_FD'],v['finite_quadratic_error']] for v in signed]).all() or max(v['relative_FD'] for v in signed)>3e-5 or max(v['finite_quadratic_error'] for v in signed)>2e-8:
                raise ArithmeticError('actual material strong-force derivatives disagree with the physical positions')
            model=None
            def need_model():
                nonlocal model
                if model is None:
                    for k in use:
                        if k not in fit:
                            fit[k]=observe(grid(k),q0,RULES[k][3],True)
                            st['rebuilt_missing_model_inputs'].append(dict(grid=k,reason='original small return omits per-phase active sets needed for missing LP or chord rows'))
                    model=Model([grid(k) for k in use],[fit[k] for k in use])
                return model
            best=None;old_rows={r['index']:r for r in st['proposals']};done={(r['index'],r['gain']):r for r in st['full']}
            if len(old_rows)==4 and all(f'direction_{i}' in arrays for i in range(4)):
                proposals=[(arrays[f'direction_{i}'],old_rows[i]['lp']) for i in range(4)]
            else:
                m=need_model();proposals=m.proposals();st.update(strong_parent=m.stats,
                    affine_material_chords=[v for _,v in m.anchors],joint_endpoint_designs=m.design)
                for i,(direction,detail) in enumerate(proposals):
                    if i in old_rows:
                        if f'direction_{i}' not in arrays:
                            arrays[f'direction_{i}']=direction
                            st.setdefault('reconstructed_direction_missing_from_checkpoint',[]).append(i)
                        if not np.allclose(direction,arrays[f'direction_{i}'],rtol=2.e-10,atol=2.e-13):
                            raise ArithmeticError('reconstructed LP direction differs from the retained operation')
                        proposals[i]=(arrays[f'direction_{i}'],old_rows[i]['lp'])
                    else:arrays[f'direction_{i}']=direction
                st['total_directions']=len(proposals);save()
            for i,(direction,detail) in enumerate(proposals):
                if i in old_rows:row=old_rows[i];roots=row['stationary']
                else:
                    poly,roots=need_model().polynomial(direction)
                    row=dict(index=i,lp=detail,quartic=poly,stationary=roots,trials=[]);st['proposals'].append(row)
                choices=list(dict.fromkeys(roots+[1.,.50,.16,.05,.012,.003,-.035]))
                short=[]
                previous_previews={v['step']:v for v in row['trials']}
                for s in choices:
                    if s in previous_previews:
                        v=previous_previews[s].get('preview')
                        if v is not None and np.isfinite([v['trial_ratio'],v['eta'],v['curvature']]).all():short.append((s,v))
                        continue
                    try:
                        v=preview(first_mesh,s*direction);row['trials'].append(dict(step=s,preview=v,two_changing_endpoint_chords=need_model().material_chords(s*direction)))
                        if np.isfinite([v['trial_ratio'],v['eta'],v['curvature']]).all():short.append((s,v))
                    except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:row['trials'].append(dict(step=s,error=str(e)))
                take=[]
                for r in (sorted(short,key=lambda z:z[1]['eta']+2*max(0.,z[1]['curvature']-1.)),
                          sorted(short,key=lambda z:max(0.,z[1]['curvature']-1.)+.5*z[1]['eta']-.5*z[1]['trial_ratio']),
                          sorted(short,key=lambda z:-z[1]['trial_ratio']+max(0.,z[1]['curvature']-1.03))):
                    if r and r[0][0] not in take:take.append(r[0][0])
                for s in take:
                    trial=s*direction
                    if (i,s) in done:
                        v=done[(i,s)];res=v['read'];good=v['passed'];st['reused_full_actions'].append([i,s])
                    else:
                        key=f'{i}/{repr(s)}';checkpoint=st.setdefault('in_progress_physical_reads',{})
                        res=checkpoint.get(key,[]);good=True
                        for j in (5,0,4,2,1,3):
                            existing=next((rr for k,rr in res if k==j),None)
                            if existing is None:
                                rr=small(observe(grid(j),trial,RULES[j][3],True));res.append((j,rr));checkpoint[key]=res;save()
                            else:rr=existing
                            if not useful(rr,before[j]):good=False;break
                        st['full'].append(dict(index=i,gain=s,read=res,passed=good));st['new_complete_actions'].append([i,s]);save()
                    if good:
                        obj=max(cost(v)-cost(before[j]) for j,v in res)
                        if best is None or obj<best[0]:best=(obj,i,s,trial,[r for _,r in sorted(res)])
                    save()
                save()
            if best is None:q=q0
            else:
                _,i,s,q,obs=best;arrays['accepted']=q
                st['updates']=[dict(index=i,spatial=True,material=False,gain=s,observations=obs)]
            save()
            if 'held_out' not in st:
                h=mesh(127,200,.369);st['held_out']=small(observe(h,q,25,True))
            st['complete']=True
        compute_from_received_state()
    except Exception as e:st['error']=type(e).__name__+': '+str(e);raise
    finally:
        save();print(json.dumps({k:st.get(k) for k in ('parent','physical_parent_count','complete','error','updates','held_out','exclusive_scientific_ns','resumed_partial_run','previous_counted_exclusive_ns','reused_full_actions','new_complete_actions','rebuilt_missing_model_inputs')},
            default=listify,allow_nan=False,separators=(',',':')),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for x in ('orig','child','screw','disk','shoulder','boost','green','force','partial','out'):p.add_argument(x,type=Path)
    a=p.parse_args();main(a.orig,a.child,a.screw,a.disk,a.shoulder,a.boost,a.green,a.force,a.partial,a.out)
