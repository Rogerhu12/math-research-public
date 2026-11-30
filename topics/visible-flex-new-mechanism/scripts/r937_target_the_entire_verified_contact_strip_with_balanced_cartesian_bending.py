"""Continue at the actual limiting-radius return using second-jet contact strips and moment-balanced bending fields."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from r937_integral_contact_strips_for_cartesian_correctors import physical_rows,recheck_trace
from r937_integrated_shortrange_bends_with_far_moment_compensation import SupportedBend,DirectedBend,make_sources
from r937_restore_the_true_limiting_radius_descent_return import restore
from r937_physical_cartesian_derivatives_along_the_entire_short_contact_segment import collect
from r937_repair_the_verified_ordered_pairs_on_the_actual_twenty_step_shape import centres as ordinary_centres
from r937_finite_normal_radius_descent_and_compensated_signed_pair_checks import sampled_limit,signed_checks
from r937_repair_the_verified_ordered_pairs_on_the_actual_twenty_step_shape import atoms,pair_data,pair_values,options
from r937_seek_and_certify_curvature_and_ordered_pairs_of_the_six_step_shape import replay_pair,TAU2
from r937_tangent_and_second_form_correction_on_the_six_accepted_shape import Local,Dense,rows,LEFT,HIGH
from r937_release_the_two_cartesian_sides_in_material_arclength import TerminalObserver
from r937_actual_fixed_target_and_whole_shell_principal_steps import target
from r937_curvature_and_two_ordered_contact_derivatives import Cloud
from r937_exact_time_swept_active_and_stationary_partner_rows import Swept
from r937_continue_real_contact_and_fold_with_time_eliminated import measure
from r937_repair_the_actual_bvp_contact_and_curvature import costs,put


def main():
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four','radius_run','radius_sha','out'):
        ap.add_argument(k,type=(str if k=='radius_sha' else Path))
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    state=dict(complete=False,steps=[],whole_moving_reach=False,whole_metric=False,source_steps=24)
    try:
        F=restore(a,a.radius_sha);state["source_steps"]=F.number;state["radius_parent_receipt"]=F.radius_parent;state["original_fifth_check"]=F.former_failure;state["actual_accepts"]=F.receipt[-4:];labels,Y,t,p,err=F.survey(12,128);index={v:i for i,v in enumerate(labels)}
        fixed=[];proven=[]
        for bad in F.bad+[z for z in F.radius_already_tested if z.get('reject')]:
            u,v=(tuple(map(Q,bad[k])) for k in ('source','target'));i,j=index[u],index[v]
            proven.append((i,j,int(bad['reflected']),int(bad['sign']),0.))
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
        seen=set();state['original17_bad']=F.bad;state['at_resumed_shape']=exact(F,fixed)
        print(json.dumps(dict(actual_resumed_short_pairs=state['at_resumed_shape']),separators=(',',':')),flush=True)
        put(a.out/'summary.json',state)
        g=[TerminalObserver(8,37,False,F.end),TerminalObserver(10,47,True,F.end)];phase=np.linspace(0.,np.pi,11)
        ut,ix=np.unique(t,return_inverse=True);mapping=tuple(v[ix] for v in target(ut,np.zeros(3)))
        base=F.registered;direct=F;parentY=Y;all_events=[]
        for iteration in range(4):
            old,sweep=measure(base,g,phase)
            radius=max(float(TAU2)**.5,max(s['tau'] for s in sweep));d=Dense((t,p),parentY,mapping,radius)
            hot=atoms(d);orig=[(*z[:4],h) for z,h in zip(fixed,pair_values(parentY,fixed,radius),strict=True)]
            limiting,certificate=sampled_limit(d)
            pool=orig+limiting+hot
            initial_peak=limiting[0][4]
            if iteration==0:
                seen=set()
                state['first_current_finite_descent']=certificate
                state['first_current_directed_labels']=exact(direct,limiting[:5])
                put(a.out/'summary.json',state)

            # The natural result contained certified failures in both separated radial bands.
            # Cover them before the numerical ranking can fill the trace budget in one band.
            high_first=sorted(pool,key=lambda z:-z[-1])
            verified=[(*z[:4],v) for z,v in zip(proven,pair_values(parentY,proven,radius),strict=True)]
            trace_pool=sorted([z for z in verified if z[-1]>0],key=lambda z:-z[-1])+high_first
            main_pool=high_first;probe=Local(base,ordinary_centres(d,main_pool))
            _,probe_info=collect(base,probe,d,trace_pool)
            from r937_physical_cartesian_derivatives_along_the_entire_short_contact_segment import support
            cc=support(probe_info,d)+probe.centres
            modes=make_sources(d,probe_info,LEFT,HIGH)
            f=SupportedBend(base,cc,modes);f.w=F.end.w
            extra,trace_meta,gallery=physical_rows(base,f,d,trace_pool)
            groups=rows(f,d)+extra
            for tag,v0,j0 in extra:
                if tag=='signed_trace_second_variation' and np.max(v0)>0:
                    peak=float(np.max(v0));unit=max(.1,peak)
                    groups.append(('dense_signed_ball',(v0-peak)/unit+initial_peak,j0/unit))
            val,J=pair_data(f,d,pool);groups.append(('actual_old_labels',val,J))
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
            record=dict(state=d.stats,full=costs(old),finite_radius=certificate,peak=float(initial_peak),trace_rows=trace_meta,interval_neighborhood=(gallery[1] if gallery else None),bending_sources=modes,derivative=err,accepted=None,trials=[])
            state['steps'].append(record);win=None;score=None
            for trust in (.0008,.004):
                scales=np.r_[np.ones(f.local.q.size),np.full(f.q.size-f.local.q.size,64.)]
                # A normalized bend has curvature-scale units; its two remote pulses make
                # both endpoint moments exact. Absolute Cartesian coordinates retain their old trust.
                scaled=[(tag,val,j*scales[None,:]) for tag,val,j in groups]
                directions,info=options(scaled,f.q.size,trust,d.stats);record.setdefault('models',[]).append(info)
                for room,v in directions:
                    v=v*scales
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
                        if gallery:
                            labels2,g0,gmap,gy=gallery;yy=xx.add(labels2[:,0],labels2[:,1],gy)
                            gn=Dense((labels2[:,0],labels2[:,1]),yy,gmap,R)
                            rr['new_strip_curvature']=gn.stats['curvature']
                            if gn.stats['curvature']>max(1.,g0['curvature'])+1.e-7:continue
                            if g0['curvature']>1.0001 and gn.stats['curvature']>=g0['curvature']-1.e-6:continue
                        traced=recheck_trace(xx,f,n,trace_meta)
                        rr['new_integral_strip']=traced
                        if traced and max(-v['least_margin'] for v in trace_meta)>0 and max(-v['least'] for v in traced)>=max(-v['least_margin'] for v in trace_meta)-1.e-6:continue
                        if any(u['endpoint']<v['direct_endpoint_value']-2.e-5 for u,v in zip(traced,trace_meta,strict=True)):continue
                        lim_after,lim_info=sampled_limit(n)
                        rr['limiting_pair_new']=lim_after[0];rr['limiting_numerical']=lim_info
                        if lim_after[0][4]>=initial_peak-2.e-5:continue
                        vscore=(max(merit(n.stats),lim_after[0][4]),n.stats['eta'])
                        if score is None or vscore<score:
                            score=vscore;win=(xx,newY,rr['line'])
            if win:
                base,parentY,line=win;direct=DirectedBend(direct,base)
                record['accepted']=line;record['after_dense']=score
                np.savez(a.out/f'trace-bend-step-{iteration}.npz',centres=np.asarray(cc),bends=np.asarray(modes).reshape(-1,9),q=base.q)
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
