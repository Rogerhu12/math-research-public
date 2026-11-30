"""Continue at the true 24-step shape using limiting sampled rolling balls and independent compensated derivatives."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r937_recover_four_real_steps_after_twenty_and_the_failed_derivative_probe import TwentyFour
from r937_finite_normal_radius_descent_and_compensated_signed_pair_checks import sampled_limit,signed_checks
from r937_repair_the_verified_ordered_pairs_on_the_actual_twenty_step_shape import atoms,centres,pair_data,pair_values,options,Increment
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import replay_pair,TAU2
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Local,Dense,rows
from r937_release_the_two_cartesian_sides_in_material_arclength import TerminalObserver
from r937_actual_fixed_target_and_whole_shell_principal_steps import target
from r937_curvature_and_two_ordered_contact_derivatives import Cloud
from r937_exact_time_swept_active_and_stationary_partner_rows import Swept
from r937_continue_real_contact_and_fold_with_time_eliminated import measure
from r937_repair_the_actual_bvp_contact_and_curvature import costs,put


def old_probe(f,d,t,p,Y,ids,J):
    results=[]
    for seed in (93517,93720):
        v=np.random.default_rng(seed).normal(size=f.q.shape);v/=np.linalg.norm(v)
        analytic=J@v.ravel();errors=[]
        for h in (1.e-6,2.5e-7):
            y=[f.with_q(s*h*v).add(t,p,Y) for s in (1.,-1.)]
            fd=(pair_values(y[0],ids,d.r)-pair_values(y[1],ids,d.r))/(2*h)
            diff=abs(fd-analytic);j=int(np.argmax(diff))
            errors.append(dict(h=h,relative=float(np.linalg.norm(diff)/max(1.,np.linalg.norm(analytic))),
                worst_index=j,labels=ids[j][:4],directional_row=float(analytic[j]),row_error=float(diff[j])))
        results.append(dict(seed=seed,original_arithmetic=errors))
    return results


def main():
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four','out'):
        ap.add_argument(k,type=Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    state=dict(complete=False,steps=[],whole_moving_reach=False,whole_metric=False,source_steps=24)
    try:
        F=TwentyFour(a);state["original_fifth_check"]=F.former_failure;state["actual_accepts"]=F.receipt[-4:];labels,Y,t,p,err=F.survey(12,128);index={v:i for i,v in enumerate(labels)}
        fixed=[]
        for bad in F.bad:
            u,v=(tuple(map(Q,bad[k])) for k in ('source','target'));i,j=index[u],index[v]
            for left,right in ((i,j),(j,i)):
                for sign in (-1,1):fixed.append((left,right,int(bad['reflected']),sign,0.))
        fixed=list(dict.fromkeys(fixed))
        if not fixed:raise ValueError('no published original bad pair to repair')
        def exact(field,records):
            out=[]
            for i,j,side,*_ in records:
                key=(labels[i],labels[j],int(side))
                if key in seen:continue
                seen.add(key);out.append(replay_pair(field,*key))
            return out
        seen=set();state['original17_bad']=F.bad;state['at_twenty_four']=exact(F,fixed)
        print(json.dumps(dict(actual_twenty_four_same_pairs=state['at_twenty_four']),separators=(',',':')),flush=True)
        put(a.out/'summary.json',state)
        g=[TerminalObserver(8,37,False,F.end),TerminalObserver(10,47,True,F.end)];phase=np.linspace(0.,np.pi,11)
        ut,ix=np.unique(t,return_inverse=True);mapping=tuple(v[ix] for v in target(ut,np.zeros(3)))
        base=F.registered;direct=F;parentY=Y;all_events=[]
        for iteration in range(6):
            old,sweep=measure(base,g,phase)
            radius=max(float(TAU2)**.5,max(s['tau'] for s in sweep));d=Dense((t,p),parentY,mapping,radius)
            hot=atoms(d);orig=[(*z[:4],h) for z,h in zip(fixed,pair_values(parentY,fixed,radius),strict=True)]
            if iteration==0:
                original_pool=orig+hot
                former=Local(base,centres(d,original_pool));former.w=F.end.w
                _,formerJ=pair_data(former,d,original_pool)
                replay=old_probe(former,d,t,p,parentY,original_pool,formerJ)
                stable=signed_checks(former,d,original_pool,formerJ)
                state['original_fifth_same_directions']=dict(original=replay,compensated=stable,
                    original_4e_minus4_threshold=4.e-4,exact_same_centres=list(map(list,former.centres)))
                print(json.dumps(state['original_fifth_same_directions'],separators=(',',':')),flush=True)
                put(a.out/'summary.json',state)
                if not all(x['passes'] for x in stable):raise ArithmeticError('original check remains unresolved')
            limiting,certificate=sampled_limit(d)
            pool=orig+limiting+hot
            initial_peak=limiting[0][4]
            if iteration==0:
                seen=set()
                state['first_current_finite_descent']=certificate
                state['first_current_directed_labels']=exact(direct,limiting[:5])
                put(a.out/'summary.json',state)

            cc=centres(d,pool);f=Local(base,cc);f.w=F.end.w
            groups=rows(f,d);val,J=pair_data(f,d,pool);groups.append(('actual_old_labels',val,J))
            for i,gg in enumerate(g):
                for beta in (0.,np.pi/2,np.pi):
                    cloud=Cloud(gg,f,beta);groups.extend(cloud.rows(12))
                    if beta==0:groups.extend(Swept(cloud).rows(12))
            # Verify actual derivatives on both sides of these two-end constraints, with the
            # original and reflected target's physical displacement separately included.
            err=signed_checks(f,d,pool,J)
            if not all(x['passes'] for x in err):
                state['failed_new_directions']=err;put(a.out/'summary.json',state)
                raise ArithmeticError('compensated signed pair check failed')
            record=dict(state=d.stats,full=costs(old),finite_radius=certificate,peak=float(initial_peak),derivative=err,accepted=None,trials=[])
            state['steps'].append(record);win=None;score=None
            for trust in (.0008,.004):
                directions,info=options(groups,f.q.size,trust,d.stats);record.setdefault('models',[]).append(info)
                for room,v in directions:
                    for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
                        xx=f.with_q((alpha*v).reshape(f.q.shape));newY=xx.add(t,p,parentY)
                        n=Dense((t,p),newY,mapping,radius)
                        pair=pair_values(newY,pool,radius)
                        rr=dict(line=[trust,room,alpha],dense=n.stats,worst_prior_or_active=float(pair.max()))
                        record['trials'].append(rr)
                        def merit(x):return max(0.,x['ball_defect'],x['curvature']-1.)
                        if not (merit(n.stats)<merit(d.stats)-2.e-5 and n.stats['eta']<=d.stats['eta']+room
                                and n.stats['rms']<=d.stats['rms']+.0008 and pair.max()<val.max()):continue
                        ob,sw=measure(xx,g,phase);rr['full']=costs(ob)
                        R=max(float(TAU2)**.5,max(s['tau'] for s in sw))
                        n=Dense((t,p),newY,mapping,R)
                        if not (merit(n.stats)<merit(d.stats)-2.e-5 and
                            all(z['eta']<=o['eta']+room and z['rms']<=o['rms']+.0008 and z['k']<=max(1.,o['k'])+1.e-7
                                and z['ball']>=min(-1.e-10,o['ball']) and z['held']>=.3*z['D']
                                for z,o in zip(ob,old,strict=True)) and
                            all(z['k']<=max(1.,o['k'])+1.e-7 and z['ball']>=min(-1.e-10,o['ball']) for z,o in zip(sw,sweep,strict=True))):continue
                        lim_after,lim_info=sampled_limit(n)
                        rr['limiting_pair_new']=lim_after[0];rr['limiting_numerical']=lim_info
                        if lim_after[0][4]>=initial_peak-2.e-5:continue
                        vscore=(max(merit(n.stats),lim_after[0][4]),n.stats['eta'])
                        if score is None or vscore<score:
                            score=vscore;win=(xx,newY,rr['line'])
            if win:
                base,parentY,line=win;direct=Increment(direct,cc,base.q)
                record['accepted']=line;record['after_dense']=score
                np.savez(a.out/f'pair-step-{iteration}.npz',centres=np.asarray(cc),q=base.q)
                all_events.extend((limiting[0],limiting[1]))
            put(a.out/'summary.json',state)
            if not win:break
        obs,sw=measure(base,g,phase);radius=max(float(TAU2)**.5,max(z['tau'] for z in sw))
        final=Dense((t,p),parentY,mapping,radius);ext,final_info=sampled_limit(final)
        state['final_finite']=dict(dense=final.stats,limiting=final_info,whole_moving_reach=False)
        seen=set();state['final_original_and_active_directed']=exact(direct,fixed+all_events+ext[:8])
        state['complete']=True
    except Exception as ex:
        state['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        put(a.out/'summary.json',state)
        print(json.dumps(dict(complete=state['complete'],error=state.get('error'),
              accepts=[s['accepted'] for s in state['steps']],final_exact=state.get('final_original_and_active_directed')),
              separators=(',',':')),flush=True)

if __name__=='__main__':main()
