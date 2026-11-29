"""Measure the complete R929 broadened first connector on the matched R924 metric, two unknown shoulders and stationary partners on four material grids."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.optimize import lsq_linear
from r851_native_paid_book import aid,plain,ClockStop,save_json
from r858_book_and_completed_donor import digest_file
from r859_actual_frozen_Enneper_material_clock_continuation import small_svd,qualifications
from r879_actual_registered_long_material_closed_shell import choose
from r884_actual_whole_transferred_cone_and_paired_shoulders import make_models
from r893_actual_larger_static_shoulder_and_complete_active_world import good
from r895_actual_retained_R893_originals_and_older_material_operands import setup
from r924_matched_open_Enneper_collars_and_fixed_whole_metric import ID as IDENTITY,prepare
from r929_registered_broad_first_connector_and_complete_shell import Candidate,CONTROLS
from r929_two_physical_grids_and_bounded_first_shoulder_fit import fit
from r917_whole_four_grid_and_positive_phase_observations import grid,complete,fixed_rows,gates


class ChartDomainError(ValueError):
    pass


def assessment(host,models,settings,port,q,a,b,opt):
    if port.rejected_complete_insertion(q,b):
        raise ChartDomainError("R929 proved same-height low-axis ordered-ball violation on this complete insert")
    base,_,_,_=port.split(q);k,sc,debit=choose(*models,base)
    if k is None:raise ChartDomainError(str(debit))
    nets=[grid(model,port,setting) for model,setting in zip(models,settings,strict=True)]
    common_key=[port.port_id,aid(q),float(a),float(b),int(k),float(sc)]
    values=[]
    for i,model in enumerate(models):
        for j,net in enumerate(nets):
            marker=common_key+[i,j,settings[i],settings[j]]
            values.append(host.book.unit('R929_complete_fixed_material_chart_on_each_full_grid',marker,
                  lambda:complete(host.book,model,port,q,a,b,k,sc,net,settings[i],settings[j],opt)))
    polar=port.exact_known_pairs(q,b)
    diameter=max(z['reference_PL_diameter_upper'] for z in values)
    physical=np.concatenate([gates(z,qualifications,diameter) for z in values])
    eta=np.array([z['gram']['peak'] for z in values]);rms=np.array([z['gram']['rms'] for z in values])
    return dict(k=int(k),sc=float(sc),charts=values,common_diameter=diameter,
                geometry=physical,eta=eta,rms=rms,
                polar_pair_certificate=polar,rank=[int(np.count_nonzero(physical>1)),float(max(physical)),float(max(eta)),float(sum(rms))],
                continuous_proof=False)


def unpack(z):return np.r_[z[:-12],z[-10:]],float(z[-12]),float(z[-11])


def pack(q,a,b):return np.r_[q[:-10],a,b,q[-10:]]


def local_rows(host,model,port,z,setting,net,opt,k,sc,tags,cols):
    q,a,b=unpack(z)
    return fixed_rows(host.book,model,port,q,a,b,k,sc,net,setting,setting,opt,cols,tags)


def run(req,opt,root):
    if opt['active_target_for_the_new_rows']!=IDENTITY or opt['first_connector_arclength']!='47/40':
        raise ValueError('different registered first connector')
    if opt.get('first_connector_spatial_input')!='R929-broad' or opt.get('arched_first_connector_controls')!=36:
        raise ValueError('different polar starting chart')
    if req['scope'].get('active_spatial_input')!='R929':raise ValueError('different first-connector world')
    if req['scope']['active_metric_variant']!='R924' or req['scope']['stationary_body']!={'S':'1/8','h':'1/16','drop':'61/64','radius_increase':'3/10'}:
        raise ValueError('incorrect active target or stationary shell')
    opening={}
    try:
        h=setup(req,opt,root,opening)
        domain=prepare(h)
    except ClockStop:
        fresh=opening['fresh'];end=dict(identity=fresh.id,exact_next=fresh.next,
                     new_units=fresh.new,new_exclusive_seconds=fresh.cost,clock_limit=True)
        save_json(root/'partial-readout.json',end);return end
    inputs=[Candidate(h,domain,m,s,opt['cone_radial_cells'],opt['angular_control_nodes'],opt['positive_length_nodes'],w,opt['radius'],c)
            for m,s in opt['shoulder_constructions'] for w,c in opt['transition_widths_and_six_start_offsets']]
    book=h.book;path=root/'checkpoint.json'
    st=json.loads(path.read_bytes()) if path.exists() else dict(identity=book.fresh.id,seeds=[],branches={},
         complete=False,active=None,next=None)
    if st['identity']!=book.fresh.id:raise ValueError('different paid right-strip identity')
    save=lambda:save_json(path,st)
    def record_next(value):st['next']=value;save()
    end=dict(identity=book.fresh.id,stationary_body="R910 stationary shell, widened R906 S=1/8 h=1/16 Delta=61/64 radial increase=3/10",active_metric=IDENTITY,actual_R893=book.r893['source'],actual_R893_identity=book.r893['identity'],
          parent_exact_frontier=book.r893.get('next'),actual_R884=book.previous['official_whole'],
          material=IDENTITY,original_spatial_directions=336,
          retained_source_material=h.law.terminal['new_material'],
          new_central_length=domain['target'].law.length.pack(),
          new_outgoing_radius=domain['target'].law.d0.pack(),
          new_outgoing_height=domain['reference']['nodes'][0]['z'],
          retained_R893_amplitude_and_insertion=True,continuous_isometry=False,
          certificate_scope='exact all-angle unit speed for the analytic one-tenth-width zero-control bridge; all finite width fields and complete shells are measured independently')
    exc=(ValueError,ArithmeticError,FloatingPointError,np.linalg.LinAlgError)
    try:
        reference=domain['reference']
        end['stationary_and_conditional_whole_metric_proof']=reference['revised_entire_static_and_conditional_active_proof']
        end['circular_outgoing_proof']=reference['continuous_outgoing_proof']
        end['finite_reference_turn_nodes']=len(reference['nodes'])
        end['conditional_whole_geometry_requires_the_actual_active_shapes']=True
        save_json(root/'R924-original-metric-and-historical-short-insert-proofs.json',reference)
        seeds=sorted(h.seeds,key=lambda x:(x[0]!='893',x[0]!='884',x[0]!='879',x[0]))
        if not seeds:raise ValueError('missing all real retained parents')
        settings=[opt['levels'][0][x] for x in ('work','independent')];models=make_models(h,opt,opt['levels'][0])
        # Screen each distinct initial full first-shoulder field once.
        grades={}
        for port in inputs:
            w=(port.world.widths,tuple(port.start_pulses.tolist()))
            if w in grades:continue
            try:
                probe=port.transition_geometry(np.r_[np.zeros(30),port.start_pulses])
                grades[w]=max(opt['radius']*probe['maximum_absolute_principal'],
                              *(row[0] for row in probe['ordered_ball_worst']))
            except exc as problem:
                grades[w]=None
                st.setdefault('width_screen_errors',{})[str(w)]=repr(problem)
            save()
        order=sorted(range(len(inputs)),key=lambda i:(
            grades[(inputs[i].world.widths,tuple(inputs[i].start_pulses.tolist()))] is None,grades[(inputs[i].world.widths,tuple(inputs[i].start_pulses.tolist()))] or 0.,i))
        end['finite_width_screens']=[dict(widths=list(w[0]),initial_offsets=list(w[1]),maximum_ratio=v) for w,v in grades.items()]
        def fitted_seed(port):
            c=np.r_[np.zeros(30),port.start_pulses]
            key=[port.world.widths,port.world.order,port.tau,IDENTITY,aid(c),
                 opt['check_seeds'],opt['check_step'],opt['operator_tolerance'],opt['damping'],opt['trust'],opt['backtracks']]
            stem=str(key)
            if stem not in st.setdefault('first_shoulder_prefits',{}):
                record_next(['bounded physical first-shoulder fit at fixed arclength',key])
                try:
                    result=book.unit('R929_two_physical_grids_six_then_36_complete_spatial_corrections',
                                     key,lambda:fit(port,domain['target'].law,c,opt))
                    st['first_shoulder_prefits'][stem]=dict(warm=result['warm'].tolist(),stages=result['stages'])
                except exc as er:
                    st['first_shoulder_prefits'][stem]=dict(warm=c.tolist(),error=repr(er))
                save()
            port.fitted=np.asarray(st['first_shoulder_prefits'][stem]['warm'],float)
        # Interleave complete measured worlds across constructions. Preserve every trial and pure parent.
        for ia,(a,b) in enumerate(opt['positive_R917_A_and_insertion']):
            for case,oldq in seeds:
                old_a,old_b=h.seed_amplitudes.get(case,(0.,0.))
                for i in order:
                    port=inputs[i]
                    fitted_seed(port)
                    q=port.pack(oldq,old_a,old_b);state_key=[i,case,ia]
                    if any(z['key']==state_key for z in st['seeds']):continue
                    record_next(['four real chart/grid measurements',state_key,aid(q),a,b])
                    try:
                        w=assessment(h,models,settings,port,q,a,b,opt)
                        item=dict(key=state_key,available=True,rank=w['rank'],k=w['k'],scale=w['sc'],
                                  normalized_gram_peaks=w['eta'].tolist(),polar=w['polar_pair_certificate'],shape=aid(q),a=a,b=b)
                    except exc as error:item=dict(key=state_key,available=False,error=repr(error),shape=aid(q),a=a,b=b)
                    st['seeds'].append(item);save()
        for i,port in enumerate(inputs):
            choices=[v for v in st['seeds'] if v['key'][0]==i and v['available']]
            branch=st['branches'].setdefault(str(i),dict(accepts=[],backtracks=[],completed=[],level=0,it=0))
            if 'selected' not in branch:
                if not choices:branch['unavailable']=True;save();continue
                best=min(choices,key=lambda v:v['rank']);case=best['key'][1]
                q=port.pack(dict(seeds)[case],*h.seed_amplitudes.get(case,(0.,0.)))
                z=pack(q,best['a'],best['b'])
                branch.update(selected=case,z=z.tolist(),id=aid(z),seed=best['key']);save()
            lower,upper=port.limits();n=len(lower)
            for lev in range(branch['level'],len(opt['levels'])):
                stage=opt['levels'][lev];settings=[stage[x] for x in ('work','independent')]
                models=make_models(h,opt,stage);net=grid(models[0],port,settings[0])
                for iteration in range(branch['it'],stage['iterations']):
                    z=np.asarray(branch['z'],dtype='<f8')
                    if aid(z)!=branch['id'] or z.shape!=(n+10,):raise ValueError('different retained shape data')
                    q,a,b=unpack(z);ctx=[port.port_id,lev,iteration,aid(z)];st['active']=[i,lev,iteration]
                    record_next(['four entire material and geometry grids',ctx])
                    cur=assessment(h,models,settings,port,q,a,b,opt)
                    tags=cur['charts'][0]['tags'];k,sc=cur['k'],cur['sc']
                    if port.method in ('rounded','outgoing','independent_outgoing'):
                        _,_,_,values=port.split(q)
                        # Certify each rounded meridian present, retaining the outgoing turn and hard-cut debits on the mixed branch.
                        p=2*np.pi*np.arange(opt['meridian_certificate_angles'])/opt['meridian_certificate_angles']
                        record_next(['rational meridian measurement',ctx])
                        try:
                            cert=port.meridians(port.certificate_labels(),p,a,values,certification=opt['meridian_certificate'])
                            branch['meridian_certificates']=cert['shoulder_records']
                            save()
                        except exc as err:
                            branch['meridian_certificate_error']=repr(err);save()
                    def rows(vec,cols):return local_rows(h,models[0],port,vec,settings[0],net,opt,k,sc,tags,cols)
                    residual=rows(z,[])[0]
                    matrices=[]
                    for start in range(0,n,opt['column_block']):
                        span=list(range(start,min(n,start+opt['column_block'])))
                        record_next(['actual complete physical column block',ctx,span[0],span[-1]+1])
                        matrices.append(book.unit('R929_all_original_and_current_shoulder_columns_on_frozen_rows',ctx+[span],
                                  lambda span=span:rows(z,span)[1]))
                    J=book.unit('R929_whole_original_and_new_shoulder_matrix',ctx,lambda:np.column_stack(matrices))
                    fac=book.unit('R929_complete_Householder_and_full_spectrum',ctx,lambda:small_svd(J,residual))
                    branch['operator']={'columns':n,'rows':len(residual),'singular':fac['s'].tolist(),'ctx':ctx};save()
                    errs=[]
                    for seed in opt['check_seeds']:
                        def check():
                            d=np.random.default_rng(seed).normal(size=n);d/=np.linalg.norm(d)
                            base=z[:-10];hstep=opt['check_step']
                            to_lo=base-lower;to_hi=upper-base
                            if min(np.min(to_lo),np.min(to_hi))<-1.e-12:raise ValueError('current controls outside bounds')
                            near_lo=to_lo<2*hstep;near_hi=to_hi<2*hstep
                            d[near_lo]=abs(d[near_lo]);d[near_hi]=-abs(d[near_hi])
                            both=(not np.any(near_lo|near_hi));offsets=[-1,1] if both else [1,2]
                            bad=[]
                            for attempt in range(7):
                                moved=[np.r_[base+j*hstep*d,z[-10:]] for j in offsets]
                                try:ends=[rows(v,[])[0] for v in moved]
                                except exc as er:
                                    bad.append([hstep,repr(er)]);hstep*=.5;continue
                                fd=((ends[1]-ends[0]) if both else (-3*residual+4*ends[0]-ends[1]))/(2*hstep)
                                jd=J@d
                                return dict(feasible=True,step=hstep,offsets=offsets,centers=[aid(v) for v in moved],
                                    sides=ends,actual=fd,linear=jd,direction=d,failed=bad,
                                    error=float(np.linalg.norm(fd-jd)/max(1.e-12,np.linalg.norm(fd),np.linalg.norm(jd))))
                            return dict(feasible=False,failed=bad)
                        record_next(['independent true signed direction',ctx,seed])
                        checkval=book.unit('R929_independent_complete_two_sided_or_inward_direction',ctx+[seed],check)
                        errs.append(checkval.get('error') if checkval['feasible'] else None)
                    branch['checks']=errs;save()
                    if any(v is None or not np.isfinite(v) or v>opt['operator_tolerance'] for v in errs):
                        branch['directional_failure']=[lev,iteration,errs];save();break
                    def proposal():
                        s=fac['s'];A=np.vstack((s[:,None]*fac['Vh'],opt['damping']*np.eye(n)))
                        rhs=np.r_[-fac['rhs'],np.zeros(n)]
                        sol=lsq_linear(A,rhs,bounds=(lower-z[:-10],upper-z[:-10]),method='bvls')
                        if not sol.success:raise ArithmeticError(sol.message)
                        return sol.x*min(1.,opt['trust']/max(1.e-300,np.linalg.norm(sol.x)))
                    step=book.unit('R929_complete_bounded_physical_shape_proposal',ctx,proposal)
                    accepted=False
                    for back in range(opt['backtracks']):
                        key=ctx+[back]
                        if any(v['key']==key and not v['accepted'] for v in branch['backtracks']):continue
                        trial=np.r_[z[:-10]+step/(2**back),z[-10:]];q1,a1,b1=unpack(trial)
                        record_next(['four complete trial charts',key,aid(trial)])
                        try:
                            after=assessment(h,models,settings,port,q1,a1,b1,opt)
                            rr=rows(trial,[])[0]
                            accepted=bool(good(after,cur,opt) and np.linalg.norm(rr)<np.linalg.norm(residual))
                            line=dict(key=key,state=aid(trial),accepted=accepted,rank=after['rank'])
                        except exc as error:line=dict(key=key,state=aid(trial),accepted=False,reason=repr(error))
                        branch['backtracks'].append(line)
                        if accepted:
                            branch.update(z=trial.tolist(),id=aid(trial),it=iteration+1)
                            branch['accepts'].append(line);save();break
                        save()
                    if not accepted:break
                branch['completed'].append(lev);branch.update(level=lev+1,it=0);save()
        st.update(active=None,complete=True,next=None);save()
    except ClockStop:end['clock_limit']=True
    finally:
        end.update(new_units=book.fresh.new,new_exclusive_seconds=book.fresh.cost,exact_next=book.fresh.next,
                   completed=st['complete'],latest_checkpoint=st.get('next'),actual_R893_units_read=len(book.r893_hits),
                   actual_R884_units_read=len(book.active_hits),actual_R879_units_read=len(h.native.used))
        save_json(root/'partial-readout.json',end)
    return end


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--request-path',required=True,type=Path);p.add_argument('--config',required=True,type=Path)
    a=p.parse_args();req=json.loads(a.request_path.read_bytes())
    if digest_file(a.config)!=req['source_sha256'][str(a.config)]:raise ValueError('different schedule')
    opt=json.loads(a.config.read_bytes());root=Path('r929-broad-transition-whole-state');root.mkdir(exist_ok=True)
    out=run(req,opt,root);save_json(root/'final.json',out);print('R929_BROAD_DEPARTURE_AND_ARRIVAL_FULL_SHELL '+plain(out),flush=True)
