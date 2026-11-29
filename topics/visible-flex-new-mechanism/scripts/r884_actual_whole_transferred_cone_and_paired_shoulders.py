"""Finite trials and full 338-column corrections on both registered fields, with exact restart units."""
import argparse
import json
from pathlib import Path
import numpy as np
from r851_native_paid_book import aid,plain,ClockStop,save_json
from r858_book_and_completed_donor import digest_file
from r859_actual_frozen_Enneper_material_clock_continuation import small_svd,qualifications
from r879_actual_registered_long_material_closed_shell import choose
from r879_true_material_rows_and_complete_opposite_image import Model
from r884_certified_focus_and_both_marked_port_observers import exact_oval,outgoing,compare_ports
from r884_calibrated_periodic_source_and_whole_angle_port import measured_cut,finite_chart_cover
from r884_verified_parent_operands_and_true_seam_height import setup
from r884_inherited_and_new_material_rows import retained
from r884_complete_nonrotational_cone_and_all_six_jets import Oval,evaluate
from r884_four_actual_grids_and_all_closed_shape_rows import grid,complete,fixed_rows,gates
from r884_log_transverse_speed_closed_port import SlopeShoulders,continuous_port_certificate
from fractions import Fraction as Q


from r884_exact_full_insertion_and_static_meridian_gate import full_insertion_gate

def make_models(h,opt,level):
    return [Model(h.book,h.world,h.coef,h.q0,opt,level[name],h.ref,h.law,h.donors[1])
            for name in ('work','independent')]


def portal(h,m,q,k,scale,label):
    c=h.joined.clock;phi=2*np.pi*np.arange(65)/65
    # Both true material cut intervals and the single finite chart values are preserved.
    radii=[c['d0'],c['d0']-.75*(c['left']-c['right'])]
    slope=isinstance(h.joined,SlopeShoulders)
    if slope:
        true=c['true_clock']
        d0lo,d0hi=map(Q,true['d0'])
        rightlo,righthi=map(Q,true['right'])
        widthlo,widthhi=rightlo-Q(43,100),righthi-Q(43,100)
        # Both monotone extrema carry the actual R877 interval uncertainty.
        analytic=dict(material_input=true,
            lower_C=continuous_port_certificate(d0lo,widthhi),
            lower_outgoing_width=continuous_port_certificate(d0hi,widthlo))
    else:
        analytic=exact_oval(*map(Q.from_float,radii))
    result=[]
    for side,cut,r,other in (('right',c['right'],radii[0],radii[1]),('left',c['left'],radii[1],radii[0])):
        t=np.array([c['t0']+(cut-c['s0'])/c['m']])
        key=[label,aid(q),k,scale,side,aid(t),aid(phi)]
        def get():
            body,*_=retained(m,q,[],k,scale,t,phi);parent=body[:,0]
            p,rec=measured_cut(parent,c['m'],r,phi)
            certificate=finite_chart_cover(p,key,side,h.law.terminal['new_material'],Q.from_float(r),
                                      Q.from_float(other),Q(-3,4),32)
            answer=dict(port=rec,no_focus=certificate,source_reading='finite R879 world at the measured cut',
                        exact_positive_bridge_Cauchy_proved=False)
            if certificate['available']:
                end,diag=evaluate(p,np.full_like(phi,other),phi,r,-.75)
                opposite_t=np.array([c['t0']+((c['left'] if side=='right' else c['right'])-c['s0'])/c['m']])
                other_body,*_=retained(m,q,[],k,scale,opposite_t,phi)
                chain=np.array([1,c['m'],1,c['m']**2,c['m'],1]).reshape(6,1,1)
                answer.update(transferred=outgoing(end,other),inverse=diag,
                        actual_opposite_mismatch=compare_ports(chain*end,other_body[:,0],label,side))
            return answer
        result.append(h.book.unit('R884_original_cut_frame_focus_and_if_available_full_transfer',key,get))
    if slope:
        more=SlopeShoulders(h.book,c,h.joined.zcut,2*h.joined.half_order)
        for amplitude in (-.15,0.,.15):
            for side,r in zip(('right','left'),radii,strict=True):
                records=[]
                for joined in (h.joined,more):
                    def get_source(joined=joined):
                        obj=joined.source(amplitude)
                        value,diag=evaluate(obj,np.full_like(phi,r),phi,c['d0'],-.75)
                        return dict(full=outgoing(value,r),inverse=diag,material_phi=phi)
                    key=[joined.port_id,amplitude,side,r,h.joined.zcut,aid(phi)]
                    records.append(h.book.unit('R884_log_source_both_cut_six_material_jets',key,get_source))
                h.book.unit('R884_independent_angular_representation_cut_six_differences',
                    [h.joined.port_id,more.port_id,amplitude,side,r,h.joined.zcut,aid(phi)],
                    lambda:compare_ports(records[0]['full']['six'],records[1]['full']['six'],amplitude,side))
    else:
        oval=Oval(c['d0'],-.75,h.joined.zcut,.04)
        for side,r in zip(('right','left'),radii,strict=True):
            h.book.unit('R884_real_explicit_oval_both_complete_marked_second_traces',[label,side,r,h.joined.zcut],
                lambda r=r:outgoing(evaluate(oval,np.full_like(phi,r),phi,c['d0'],-.75)[0],r))
    return dict(analytic=analytic,finite_port_results=[r['no_focus']['available'] for r in result])


def assessment(h,models,settings,q,a,b,k,scale,opt):
    nets=[grid(m,h.joined,z) for m,z in zip(models,settings,strict=True)]
    results=[]
    for i,m in enumerate(models):
        for j,net in enumerate(nets):
            key=[i,j,settings[i],settings[j],aid(q),float(a),float(b),k,scale,h.joined.port_id]
            result=h.book.unit('R884_entire_fixed_chart_read_on_complete_other_or_original_grid',key,
                lambda:complete(h.book,m,h.joined,q,a,b,k,scale,net,settings[i],settings[j],opt))
            results.append(result)
    common=max(z['diameter_at_sampled_material_all_phases'] for v in results for z in v['reports'])
    physical=np.concatenate([np.r_[gates(v,qualifications),[.3*common/max(1.e-14,z['lower']) for z in v['witnesses']]]
                             for v in results])
    eta=np.array([z['gram']['peak'] for z in results])
    rms=np.array([z['gram']['rms'] for z in results])
    return dict(geometry=physical,eta=eta,rms=rms,common_sampled_diameter=common,charts=results,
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
    limit=.15 if isinstance(h.joined,SlopeShoulders) else .04
    path=root/'checkpoint.json'
    state=json.loads(path.read_bytes()) if path.exists() else dict(identity=book.fresh.id,seeds=[],q=None,
                  level=0,iteration=0,accepts=[],backtracks=[],completed=[],next=None)
    if state['identity']!=book.fresh.id:raise ValueError('different R884 paid identity')
    def save():save_json(path,state)
    report=dict(identity=book.fresh.id,complete_R879_original=h.native.pin,original_candidate_fields=[aid(v) for _,v in h.seeds],
                material_clock=h.joined.clock,absolute_cut_height=h.zcut,cone_input=h.joined.port_id,
                amplitude_interval=[-limit,limit],complete_continuous_shell=False)
    try:
        if state['q'] is None:
            stage=opt['levels'][0];settings=[stage['work'],stage['independent']];models=make_models(h,opt,stage)
            trials=[(0.,0.),(limit,1.),(-limit,1.),(limit/2,.5),(-limit/2,.5)]
            for case,q in h.seeds:
                k,sc,attempt=choose(*models,q)
                if k is None:continue
                book.unit('R884_input_port_readout_for_actual_warm_world',[case,aid(q),k,sc,h.joined.port_id],
                          lambda:portal(h,models[0],q,k,sc,case))
                for a,b in trials:
                    key=[case,a,b]
                    if any(z['key']==key for z in state['seeds']):continue
                    state['next']=['complete_material_geometry_warm_candidate',key];save()
                    gate=full_insertion_gate(book,h.joined,a,b)
                    if gate and gate['excluded']:
                        state['seeds'].append(dict(key=key,q=aid(q),available=False,
                            reason=gate['reason'],diameter_lower=gate['diameter_lower'],
                            reach_upper=gate['meridian_reach_upper']))
                        save();continue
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
                    cells.append(book.unit('R884_all_selected_Gram_and_physical_rows_on_actual_shape_block',ctx+[cols],
                                    lambda cols=cols:fixed_rows(*args,cols,tags)[1]))
                J=book.unit('R884_whole_338_cartesian_return_and_insertion_J',ctx,lambda:np.column_stack(cells))
                factor=book.unit('R884_all_rows_Householder_and_all_shape_directions',ctx,lambda:small_svd(J,rows))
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
                    record=book.unit('R884_all_shape_independent_true_finite_direction_and_endpoints',ctx+[seed],check)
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
                dx=book.unit('R884_damped_joint_all_shape_direction',ctx,step)
                accepted=False
                for j in range(opt['backtracks']):
                    z,aa,bb=change(q,a,b,dx,2.**-j)
                    if not(abs(aa)<=limit and 0<=bb<=1):continue
                    key=ctx+[j]
                    if any(v['key']==key and not v['accepted'] for v in state['backtracks']):continue
                    state['next']=['complete_registered_trial',key,aid(z),aa,bb];save()
                    gate=full_insertion_gate(book,h.joined,aa,bb)
                    if gate and gate['excluded']:
                        state['backtracks'].append(dict(key=key,q=aid(z),a=aa,b=bb,accepted=False,
                            reason=gate['reason'],diameter_lower=gate['diameter_lower'],
                            reach_upper=gate['meridian_reach_upper']))
                        save();continue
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
                      exact_next=book.fresh.next,original_R879_operand_names_read=len(h.native.used))
        save();save_json(root/'partial-readout.json',report)
    return report


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--request-path',type=Path,required=True)
    parser.add_argument('--config',type=Path,required=True);arg=parser.parse_args()
    req=json.loads(arg.request_path.read_bytes());opt=json.loads(arg.config.read_bytes())
    if digest_file(arg.config)!=req['source_sha256'][str(arg.config)]:raise ValueError('different R884 configuration')
    root=Path('r884-paid-state');root.mkdir(exist_ok=True)
    final=run(req,opt,root);save_json(root/'final.json',final);print('R884_FINAL '+plain(final),flush=True)
