"""Measure wall response and up to three relaxed amplitudes starting from the actual 60-degree field."""
from contextlib import contextmanager
from pathlib import Path
import json
import time
from types import MethodType

import numpy as np

import amplitude_private_mapped_samples_4f20805d as transport
import fold_a60_actual_chord_wall_response_4f20805d as inputs

branch,fold,radial,require=inputs.branch,inputs.fold,inputs.radial,inputs.require


@contextmanager
def sampled_wall(a,model,h,contract,label):
    fold.wall(model,h)
    original=model.sample
    cache=None
    try:
        cache=transport.MappedSampleCache(model,dict(contract=contract,h_mm=h,frame=a.coordinates),
                audit_path=a.out/(label+'_mapped_samples.json'),parent=a.grid_dir)
        cache.original=original
        model.sample=MethodType(lambda owner,chart,q,u,side:cache.sample(owner,chart,q,u,side),model)
    except OSError as exc:
        radial.save(a.out/(label+'_cache_unavailable.json'),dict(reason=str(exc)))
    try:
        yield
    finally:
        model.sample=original
        if cache is not None:
            cache.close()


def anchor(a,setup,parent,order,chord,source):
    model,_,_,L,D,_,rules=setup
    q=radial.SplitQuadrature(model,rules[order],False)
    role='accepted_anchor'
    q.fold_output=a.out/'points'/role/('G'+str(order))
    q.fold_source_contract=source
    q.fold_external,q.fold_coverage,q.fold_skipped_indices,q.fold_cost_log={},{},[],[]
    def guard():
        if time.monotonic()>=a.deadline:
            raise TimeoutError('Saved the original physical field and completed source Hessian blocks')
    rec,_,vectors=fold.full_section(q,parent['x'],D,L[:,0],guard)
    if vectors is None:
        return None,dict(status='resolved chart has no certified positive fixed-amplitude tangent',
                         observation=rec,coverage=q.fold_coverage)
    state=dict(parent,m=dict(parent['m'],latest_observation=rec,source_block_coverage=q.fold_coverage.copy()))
    w,vh,diag=inputs.response(a,setup,state,role,order,chord,actual=parent,vectors=vectors)
    state.update(w=w,vh=vh)
    return state,dict(status='measured_at_original_field',x_sha256=state['m']['x_sha256'],
        observation=rec,response=diag,source_state_sha256=parent['sha'],source_state_member=parent['member'])


def chosen_wall(h,records,guard_min):
    fractions=[]
    by_rule={}
    for key,record in records.items():
        d=record['response']
        fm,fb=d['membrane_amplitude_work_N'],d['bending_amplitude_work_N']
        r=fm+fb
        rh=d['dr_dh_N_per_mm']
        ratio=-fm/fb if fb!=0 else None
        frozen=float(np.sqrt(ratio)) if ratio is not None and 0<ratio<1 else None
        newton=1.-r/(h*rh) if rh!=0 else None
        if frozen is not None:
            fractions.append(.90*frozen)
        elif newton is not None and 0.<newton<1.:
            fractions.append(.90*newton)
        else:
            fractions.append(.5)
        by_rule[key]=dict(frozen_nonzero_wall_ratio=frozen,linear_relaxed_wall_ratio=newton,
                          proposed_wall_ratio=fractions[-1],original_force_N=r,original_r_h_N_per_mm=rh)
    target=float(max(guard_min,h*min(.9,min(fractions))))
    require(guard_min<=target<h,'Invalid positive-wall trial from the sixty-degree source')
    return target,dict(original_h_mm=h,next_relaxed_h_mm=target,by_rule=by_rule,
          scope='Frozen split work and local relaxed derivatives select an initial wall only.')


def bounded_trial(c,delta,c0):
    lo,hi=.38*c0,1.03*c0
    step=float(np.clip(abs(delta),.035*c0,.15*c0))
    sign=1. if delta>0 else -1.
    target=float(np.clip(c+sign*step,lo,hi))
    if abs(target-c)<.015*c0:
        target=float(np.clip(c-sign*step,lo,hi))
    return target


def amplitude_trial(measurements,c0):
    last=measurements[-1]
    def observed(m):
        row=m['by_rule']['G5']
        return m['C_mm'],row['relaxed_force_N'],row['k_N_per_mm'],m['measured_reaction_sign']
    C,r,k,sgn=observed(last)
    if len(measurements)==1:
        delta=-1.5*r/k if k else -.09*c0
        return bounded_trial(C,delta,c0),'Measured force and relaxed radial stiffness at the new wall'
    C0,r0,k0,sgn0=observed(measurements[0])
    if sgn0*sgn==-1:
        neg,pos=(C,C0) if sgn<0 else (C0,C)
        target=bounded_trial(neg,1.35*(neg-pos),c0)
        why='Opposite side of the negative-force field after measuring a sign change'
    elif k*k0<0:
        target=float(C0-k0*(C-C0)/(k-k0))
        why='Interpolated zero of the two measured radial stiffnesses'
    elif r!=r0:
        best,rb=(C,r) if abs(r)<abs(r0) else (C0,r0)
        target=bounded_trial(best,-1.3*rb*(C-C0)/(r-r0),c0)
        why='Secant of the two relaxed radial reactions'
    else:
        target=bounded_trial(C0,C0-C,c0)
        why='Opposite amplitude flank after negligible measured reaction change'
    if min(abs(target-C),abs(target-C0))<.008*c0:
        target=bounded_trial(C0,C0-C,c0)
        if min(abs(target-C),abs(target-C0))<.008*c0:
            target=.5*(C+C0)
        why+='; distinct control inside the admissible range'
    return float(target),why


def run(a,p,tmp):
    require(all(radial.sha(a.base/n)==digest for n,digest in p['operators'].items()),'Changed physical wall operator')
    contract=branch.nested.signature([a.request_sha,radial.sha(Path(__file__)),p['accepted_receipt'],p['fold_plan']])
    branch.bound(branch.restore,__file__=__file__)(a,contract,tmp)
    radial.save(a.out/'identity.json',dict(contract=contract,request_sha256=a.request_sha))
    prior={}
    report_name='wall_and_sections.json'
    if a.resume:
        run_id,attempt,case,_,_=a.resume.split('/')
        manifest=json.loads((a.base/'results/runs'/run_id/('extension-'+attempt+'-'+case)/'run.json').read_bytes())
        if report_name in manifest['outputs']:
            folder,proof=branch.inputs.fetch.fetch_members(a,a.resume,[report_name],tmp)
            prior=json.loads((folder/report_name).read_bytes())
            require(prior['contract']==contract and proof['members'][report_name]==manifest['outputs'][report_name]['sha256'],
                    'Different saved physical control sequence')
    setup,parents,chord,info=inputs.initial(a,p,tmp)
    model,off,A,L,D,raw,rules=setup
    a.coordinates=info['coordinates']
    a.chord_coordinate=info['preserved_chord_coordinate']
    h,C=parents[5]['m']['h_mm'],parents[5]['m']['C_mm']
    base=dict(study=contract,coordinates=a.coordinates,material='M9/F15 plus measured 24 and an affine original chord',
              K=65,M=9,native_grid=raw,original_rules=a.source_kernels,
              fixed_section_D=radial.digest(D),radial_lift=radial.digest(L[:,0]))
    report=dict(contract=contract,angle_deg=60,K=65,M=9,original_h_mm=h,original_C_mm=C,
        registration=info,actual_parent=p['accepted_receipt'],anchor={},sources={},measured={},predictions={},
        opposite_sign_intervals_mm=[],measured_barrier_J=None,critical_h_mm=None)
    def save():
        radial.save(a.out/'wall_and_sections.json',report)
    save()
    with sampled_wall(a,model,h,contract,'anchor'):
        anchors={}
        for order in (3,5):
            state,record=anchor(a,setup,parents[order],order,chord,dict(base,physical_h_mm=h))
            report['anchor']['G'+str(order)]=record
            save()
            if state is None:
                return
            anchors[order]=state
    target,selection=chosen_wall(h,report['anchor'],p['minimum_physical_wall_mm'])
    if 'wall_selection' in prior:
        registered=prior['wall_selection']['next_relaxed_h_mm']
        require(abs(registered-target)<1e-9,'Previous positive-wall selection did not replay')
        target=registered
        selection['next_relaxed_h_mm']=target
    report['wall_selection']=selection
    a.target_h_mm=target
    a.preferred_inner_read_target=p['preferred_inner_read_target']
    source=dict(base,physical_h_mm=target)
    solve=inputs.solver()
    finished=[]
    with sampled_wall(a,model,target,contract,'new_wall'):
        for i in range(3):
            role=('same_amplitude','force_flank','adaptive_flank')[i]
            if i==0:
                c=C
                previous=anchors[5]
                displacement=(target-h)*previous['vh']
                trial=previous['x']+displacement
                trial=trial+L@([c,0.]-off-A@trial)
                finite=bool(np.isfinite(trial).all() and max(abs(off+A@trial-[c,0.]))<1e-8
                            and max(abs(model.gauge@trial))<1e-8 and
                            model.strains(trial)['registration_min_eigen_mm2']>0 and trial[-1]==a.chord_coordinate)
                incoming=dict(previous,x=trial if finite else previous['x'])
                reason='Own measured wall tangent at the same amplitude'
                report['predictions'][role]=dict(wall_tangent_used=finite)
            else:
                c,reason=amplitude_trial([q['summary'] for q in finished],model.natural_C)
                if role in prior.get('predictions',{}):
                    stored=prior['predictions'][role]['C_mm']
                    require(abs(stored-c)<1e-8,'Saved amplitude choice did not replay')
                    c=stored
                previous=min(finished,key=lambda q:abs(q['m']['C_mm']-c))
                displacement=(c-previous['m']['C_mm'])*previous['w']
                incoming=previous
                report['predictions'][role]={}
            report['predictions'][role].update(reason=reason,C_mm=c,actual_parent=previous['sha'],
                actual_parent_x=previous['m']['x_sha256'],actual_parent_h_mm=previous['m']['h_mm'],
                actual_parent_C_mm=previous['m']['C_mm'],physical_predictor_sha256=radial.digest(displacement))
            save()
            levels={}
            for order in (3,5):
                state=solve(a,setup,source,contract,role,order,'section',incoming,c)
                key=role+'-G'+str(order)
                if 'm' not in state:
                    report['sources'][key]=state
                    save()
                    return
                require(state['x'][-1]==a.chord_coordinate,'Physical chord coordinate changed during correction')
                levels[order]=state
                report['sources'][key]=dict(state=state['member'],sha256=state['sha'],parent=state['m']['parent'],
                    x_sha256=state['m']['x_sha256'],coverage=state['m']['source_block_coverage'])
                save()
                incoming=state
            fine=levels[5]
            cached=getattr(a,'last_sensitivities',None)
            vectors=cached[2] if cached and cached[:2]==(5,fine['m']['x_sha256']) else None
            w,vh,diag=inputs.response(a,setup,fine,role,5,chord,vectors=vectors)
            fine.update(w=w,vh=vh,summary=inputs.sections.comparison(levels))
            H0=model._reference
            actual=fine['x']-previous['x']
            difference=actual-displacement
            norm=lambda v:float(np.sqrt(max(0.,v@(H0@v))))
            fine['summary'].update(G5_response=diag,actual_parent=previous['sha'],actual_increment_norm=norm(actual),
                predictor_increment_norm=norm(displacement),predictor_correction_norm=norm(difference))
            finished.append(fine)
            report['measured'][role]=fine['summary']
            points=sorted(report['measured'].values(),key=lambda q:q['C_mm'])
            report['opposite_sign_intervals_mm']=[[u['C_mm'],v['C_mm']] for u,v in zip(points,points[1:])
                            if u['measured_reaction_sign']*v['measured_reaction_sign']==-1]
            save()


if __name__=='__main__':
    branch.bound(branch.main,__file__=__file__,run=run)()
