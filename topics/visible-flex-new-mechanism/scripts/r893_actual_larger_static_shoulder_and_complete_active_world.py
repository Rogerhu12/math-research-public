"""All 338 shape columns on a new stationary metric and the identical retained active material."""
import argparse
import json
from pathlib import Path
import numpy as np
from r851_native_paid_book import aid,plain,ClockStop,save_json
from r858_book_and_completed_donor import digest_file
from r859_actual_frozen_Enneper_material_clock_continuation import small_svd,qualifications
from r879_actual_registered_long_material_closed_shell import choose
from r893_exact_active_operands_on_the_new_closed_shell import setup
from r884_actual_whole_transferred_cone_and_paired_shoulders import make_models,portal
from r884_log_transverse_speed_closed_port import SlopeShoulders
from r893_four_charts_on_one_new_static_world import grid,complete,fixed_rows,gates


def assessment(h,models,settings,q,a,b,k,scale,opt):
    nets=[grid(m,h.joined,z) for m,z in zip(models,settings,strict=True)]
    results=[]
    for i,m in enumerate(models):
        for j,net in enumerate(nets):
            key=[i,j,settings[i],settings[j],aid(q),float(a),float(b),k,scale,h.joined.port_id]
            result=h.book.unit('R893_entire_fixed_chart_read_on_complete_other_or_original_grid',key,
                lambda:complete(h.book,m,h.joined,q,a,b,k,scale,net,settings[i],settings[j],opt))
            results.append(result)
    common=max(v['reference_PL_diameter_upper'] for v in results)
    physical=np.concatenate([gates(v,qualifications,common) for v in results])
    eta=np.array([z['gram']['peak'] for z in results])
    rms=np.array([z['gram']['rms'] for z in results])
    return dict(geometry=physical,eta=eta,rms=rms,common_reference_PL_diameter_upper=common,charts=results,
                rank=[int(np.count_nonzero(physical>1)),float(max(physical)),float(max(eta)),float(np.sum(rms))],
                all_continuous_full_shell_proved=False)


def good(new,old,opt):
    phys=np.where(old['geometry']<=1.,1.,old['geometry']*(1+opt['geometry_relative_slack']))+1.e-12
    return (np.all(new['geometry']<=phys) and
            np.all(new['eta']<=old['eta']*(1+opt['peak_slack'])+1.e-13) and
            np.all(new['rms']<=old['rms']*(1+opt['independent_slack'])+1.e-13))


def change(q,a,b,dx,amount):
    r=q.copy();r[:-10]+=amount*dx[:-2]
    return r,a+amount*dx[-2],b+amount*dx[-1]


def run(req,opt,root):
    opening={}
    try:h=setup(req,opt,root,opening)
    except ClockStop:
        fresh=opening['fresh'];native=opening['native']
        report=dict(identity=fresh.id,clock_limit_in_parent_operands=True,exact_next=fresh.next,
                    new_units=fresh.new,new_exclusive_seconds=fresh.cost,complete_R879_original=native.pin)
        save_json(root/'partial-readout.json',report);return report
    book=h.book
    if not(.11999<opt['radius']<=.12) or opt['stationary_meridian_radius']!=1/8:
        raise ValueError('different stationary geometry or tested ball radius')
    limit=.15 if isinstance(h.joined,SlopeShoulders) else .04
    path=root/'checkpoint.json'
    state=json.loads(path.read_bytes()) if path.exists() else dict(identity=book.fresh.id,seeds=[],q=None,
                  level=0,iteration=0,accepts=[],backtracks=[],completed=[],next=None)
    if state['identity']!=book.fresh.id:raise ValueError('different R893 paid identity')
    def save():save_json(path,state)
    report=dict(identity=book.fresh.id,complete_R879_original=h.native.pin,original_candidate_fields=[aid(v) for _,v in h.seeds],
                material_clock=h.joined.clock,absolute_cut_height=h.zcut,cone_input=h.joined.port_id,
                amplitude_interval=[-limit,limit],complete_continuous_shell=False,
                stationary_metric='R893-parallel-1over8',fixed_grasp_diameter=1.5,
                tested_radius=opt['radius'],conditional_uniform_Gram_diameter_upper=3.88,
                stationary_partner_lower_scope='binary moving positions and normals against all true stationary partners',
                old_static_full_insertion_gate_applies=False)
    try:
        if state['q'] is None:
            stage=opt['levels'][0];settings=[stage['work'],stage['independent']];models=make_models(h,opt,stage)
            trials=[(0.,0.),(limit,1.),(-limit,1.),(limit/2,.5),(-limit/2,.5)]
            for case,q in h.seeds:
                k,sc,attempt=choose(*models,q)
                if k is None:continue
                book.unit('R884_input_port_readout_for_actual_warm_world',[case,aid(q),k,sc,h.joined.port_id],
                          lambda:portal(h,models[0],q,k,sc,case))
                saved_pose=h.seed_amplitudes.get(case)
                positions=trials if saved_pose is None else list(dict.fromkeys([saved_pose,*trials]))
                for a,b in positions:
                    key=[case,a,b]
                    if any(z['key']==key for z in state['seeds']):continue
                    state['next']=['complete_material_geometry_warm_candidate',key];save()
                    try:
                        val=assessment(h,models,settings,q,a,b,k,sc,opt)
                        item=dict(key=key,mode=k,scale=sc,rank=val['rank'],available=True,q=aid(q))
                    except (ValueError,ArithmeticError,FloatingPointError,np.linalg.LinAlgError) as exc:
                        item=dict(key=key,available=False,reason=repr(exc),q=aid(q))
                    state['seeds'].append(item);save()
            ok=[z for z in state['seeds'] if z['available']]
            if not ok:
                state['next']=None;report['all_finite_initial_inputs_unqualified']=True;return report
            best=min(ok,key=lambda z:z['rank']);case,a,b=best['key']
            q=dict(h.seeds)[case]
            state.update(q=q.tolist(),q_id=aid(q),a=a,b=b,starting_case=case);save()
        for lev in range(state['level'],len(opt['levels'])):
            stage=opt['levels'][lev];settings=[stage['work'],stage['independent']]
            models=make_models(h,opt,stage);m=models[0];net=grid(m,h.joined,settings[0])
            for it in range(state['iteration'],stage['iterations']):
                q=np.array(state['q'],dtype='<f8');a,b=state['a'],state['b']
                if aid(q)!=state['q_id']:raise ValueError('different retained Cartesian state')
                k,sc,attempt=choose(*models,q)
                if k is None:
                    state['next']=['retained_chart_domain_failure',lev,it];report['chart_domain_failure']=attempt;return report
                cur=assessment(h,models,settings,q,a,b,k,sc,opt)
                state['actual_rank']=cur['rank'];save()
                tags=cur['charts'][0]['tags']
                args=(book,m,h.joined,q,a,b,k,sc,net,settings[0],settings[0],opt)
                rows,_,_=fixed_rows(*args,[],tags)
                n=len(q)-10+2;ctx=[lev,it,aid(q),a,b,k,sc]
                cells=[]
                for l in range(0,n,opt['column_block']):
                    cols=list(range(l,min(n,l+opt['column_block'])))
                    cells.append(book.unit('R893_all_selected_Gram_and_physical_rows_on_actual_shape_block',ctx+[cols],
                                    lambda cols=cols:fixed_rows(*args,cols,tags)[1]))
                J=book.unit('R893_whole_338_cartesian_return_and_insertion_J',ctx,lambda:np.column_stack(cells))
                factor=book.unit('R893_all_rows_Householder_and_all_shape_directions',ctx,lambda:small_svd(J,rows))
                errors=[]
                for seed in opt['check_seeds']:
                    def check():
                        dx=np.random.default_rng(seed).normal(size=n);dx/=np.linalg.norm(dx)
                        # Use an inward forward stencil at constrained end amplitudes; an
                        # independent symmetric stencil is used in the interior. Both endpoints are real fields.
                        eps=opt['check_step']
                        for idx,value,lower,upper in ((-2,a,-limit,limit),(-1,b,0.,1.)):
                            if value>=upper-2*eps:dx[idx]=-abs(dx[idx])
                            if value<=lower+2*eps:dx[idx]=abs(dx[idx])
                        one_sided=abs(a)>=limit-2*eps or b<=2*eps or b>=1-2*eps
                        offsets=(1,2) if one_sided else (-1,1)
                        sides=[]
                        for v in offsets:
                            z,aa,bb=change(q,a,b,dx,v*eps)
                            rr=fixed_rows(book,m,h.joined,z,aa,bb,k,sc,net,settings[0],settings[0],opt,[],tags)[0]
                            sides.append(rr)
                        fd=((-3*rows+4*sides[0]-sides[1]) if one_sided else (sides[1]-sides[0]))/(2*eps)
                        jd=J@dx
                        return dict(direction=dx,offsets=offsets,h=eps,sides=sides,current=rows,Jd=jd,derivative=fd,
                                 error=float(np.linalg.norm(fd-jd)/max(1.,np.linalg.norm(fd),np.linalg.norm(jd))))
                    record=book.unit('R893_all_shape_independent_true_finite_direction_and_endpoints',ctx+[seed],check)
                    errors.append(record['error'])
                if max(errors)>opt['operator_tolerance']:
                    state['next']=['diagnose_retained_complete_operator',ctx,errors];report['retained_operator_failure']=dict(ctx=ctx,errors=errors);return report
                def step():
                    from scipy.optimize import lsq_linear
                    singular=factor['s'];A=np.vstack((singular[:,None]*factor['Vh'],opt['damping']*np.eye(n)))
                    rhs=np.r_[-factor['rhs'],np.zeros(n)]
                    lower=np.r_[np.full(n-2,-np.inf),-limit-a,-b];upper=np.r_[np.full(n-2,np.inf),limit-a,1-b]
                    bounded=lsq_linear(A,rhs,bounds=(lower,upper),method='bvls')
                    if not bounded.success:raise ArithmeticError('joint trust direction failed: '+bounded.message)
                    d=bounded.x
                    return d*min(1.,opt['trust']/max(1.e-300,np.linalg.norm(d)))
                dx=book.unit('R893_damped_joint_all_shape_direction',ctx,step)
                accepted=False
                for j in range(opt['backtracks']):
                    z,aa,bb=change(q,a,b,dx,2.**-j)
                    if not(abs(aa)<=limit and 0<=bb<=1):continue
                    key=ctx+[j]
                    if any(v['key']==key and not v['accepted'] for v in state['backtracks']):continue
                    state['next']=['complete_registered_trial',key,aid(z),aa,bb];save()
                    try:
                        nxt=assessment(h,models,settings,z,aa,bb,k,sc,opt)
                        r=fixed_rows(book,m,h.joined,z,aa,bb,k,sc,net,settings[0],settings[0],opt,[],tags)[0]
                        accepted=bool(good(nxt,cur,opt) and np.linalg.norm(r)<np.linalg.norm(rows))
                        line=dict(key=key,q=aid(z),a=aa,b=bb,accepted=accepted,rank=nxt['rank'])
                    except (ValueError,ArithmeticError,FloatingPointError,np.linalg.LinAlgError) as exc:
                        line=dict(key=key,q=aid(z),a=aa,b=bb,accepted=False,reason=repr(exc))
                    state['backtracks'].append(line)
                    if accepted:
                        state.update(q=z.tolist(),q_id=aid(z),a=aa,b=bb,iteration=it+1)
                        state['accepts'].append(line);save();break
                    save()
                if not accepted:break
            state['completed'].append(lev);state.update(level=lev+1,iteration=0);save()
        state['next']=None;report['completed_schedule']=True
    except ClockStop:report['clock_limit']=True
    finally:
        report.update(new_units=book.fresh.new,new_exclusive_seconds=book.fresh.cost,
                      exact_next=book.fresh.next,original_R879_operand_names_read=len(h.native.used),
                      identical_R884_active_units_read=len(book.active_hits),complete_R884_source=book.previous['official_whole'])
        save();save_json(root/'partial-readout.json',report)
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--request-path',type=Path,required=True)
    parser.add_argument('--config',type=Path,required=True);arg=parser.parse_args()
    req=json.loads(arg.request_path.read_bytes());opt=json.loads(arg.config.read_bytes())
    if digest_file(arg.config)!=req['source_sha256'][str(arg.config)]:raise ValueError('different R893 configuration')
    root=Path('r893-paid-state');root.mkdir(exist_ok=True)
    final=run(req,opt,root);save_json(root/'final.json',final);print('R893_FINAL '+plain(final),flush=True)
